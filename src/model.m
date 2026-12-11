function model(animate)
root = fileparts(fileparts(mfilename('fullpath')));
out = fullfile(root,'data');
if ~isfolder(out), mkdir(out); end
e = 1.602176634e-19;
k = 1.380649e-23;
m = 9.1093837139e-31;
T = 298.15;
epsWater = 78.3*8.8541878128e-12;
lambda = sqrt(epsWater*k*T/(2*e^2*100*6.02214076e23));
speeds = [0, 1e-3, 1, 1e2, sqrt(2*e/m), 1e6];
rows = [];
for signQ = [-1 1]
    for incidence = [-1 1]
        for alpha = [0 30 45 60 90 135 180]
            for phi = [0 90 180 270]
                B = [sind(alpha)*cosd(phi), sind(alpha)*sind(phi), cosd(alpha)];
                for speed = speeds
                    magnetic = signQ*e*cross([0 0 incidence*speed],B);
                    for Ez = [-1e6 0 1e5 1e6 1e7 1e8]
                        rows(end+1,:) = [signQ incidence alpha phi speed Ez magnetic ...
                            norm(magnetic) signQ*e*Ez norm(magnetic)/(e*abs(Ez))]; %#ok<AGROW>
                    end
                end
            end
        end
    end
end
fid = fopen(fullfile(out,'matlab_forces.csv'),'w');
fprintf(fid,'charge_e,incidence,alpha_deg,phi_deg,speed_m_s,Ez_V_m,FBx_N,FBy_N,FBz_N,FB_N,FEz_N,ratio\n');
fprintf(fid,[repmat('%.16e,',1,11),'%.16e\n'],rows.');
fclose(fid);

distance = (0:0.05:8).';
field = (0.005/lambda)*exp(-distance);
otherDistance = distance + 1;
pair = (e^2/(4*pi*epsWater*lambda^2))*exp(-otherDistance).*(1+otherDistance)./otherDistance.^2;
screening = [distance distance*lambda field e*field otherDistance*lambda pair];
writematrix(screening,fullfile(out,'matlab_screening.csv'));

% Uniform B in the x-z plane. Coordinates are offsets from the launch point.
phase = linspace(0,2*pi,301).';
trajectory = [];
for signQ = [-1 1]
    for alpha = [0 45 90]
        b = [sind(alpha) 0 cosd(alpha)];
        parallel = dot([0 0 1],b)*b;
        normal = [0 0 1]-parallel;
        turn = cross(normal,b);
        delta = phase*parallel + sin(phase)*normal + signQ*(1-cos(phase))*turn;
        trajectory = [trajectory; repmat([signQ alpha],numel(phase),1), phase, delta]; %#ok<AGROW>
    end
end
writematrix(trajectory,fullfile(out,'matlab_trajectory.csv'));

% Low-field mobilities use illustrative infinite-dilution diffusion inputs.
D = [1.33e-9; 2.03e-9];
mu = e*D/(k*T);
qsign = [1;-1];
mass = [22.98976928;35.45]*1.66053906660e-27;
ions = [qsign D mu sqrt(k*T./mass) mu./(1+mu.^2)];
writematrix(ions,fullfile(out,'matlab_ions.csv'));
fprintf('MATLAB %s | %d force rows | lambda = %.9g nm\n',version,size(rows,1),lambda*1e9);

if nargin == 0 || animate
    native = fullfile(root,'native');
    if ~isfolder(native), mkdir(native); end
    animate_electrode(root,e,speeds(5),lambda,screening,trajectory,ions);
end
end
