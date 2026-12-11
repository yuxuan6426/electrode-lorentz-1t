function animate_electrode(root, e, electronSpeed, lambda, screening, trajectory, ions, varargin)
% ANIMATE_ELECTRODE  Render PRL / APS publication-grade white-background
% scientific figures directly from MATLAB:
%   - Lossless 24-bit TrueColor animated WebP (.webp) for crisp 2x frontend playback
%   - Compatible animated GIF (.gif)
%   - Archival 300 DPI PNG (.png) and pure vector SVG (.svg)
%
% Typography contract:
%   - zh-en: Chinese glyphs in SimSun (宋体), Western/digits/math in Times New Roman
%   - en:    100% pure Times New Roman
%
% Palette contract (PRL minimal blue-red-black on pure white):
%   - Pure White #FFFFFF canvas, Pure Black #000000 ink & closed inward-tick boxes
%   - Navy #1F4E79 | Physics Blue #0072B2 | Vermilion Red #D62728 | Amber Orange #E69F00

if nargin < 1 || isempty(root)
    root = fileparts(fileparts(mfilename('fullpath')));
end
if nargin < 7 || isempty(e)
    e = 1.602176634e-19;
    m_e = 9.1093837139e-31;
    electronSpeed = sqrt(2*e/m_e);
    screening  = readmatrix(fullfile(root, 'data', 'matlab_screening.csv'));
    trajectory = readmatrix(fullfile(root, 'data', 'matlab_trajectory.csv'));
    ions       = readmatrix(fullfile(root, 'data', 'matlab_ions.csv'));
    lambda     = screening(21, 2);
end

p = inputParser;
addParameter(p, 'Charts', 1:8);
addParameter(p, 'Langs', ["zh-en", "en"]);
addParameter(p, 'ExportAnim', true);
parse(p, varargin{:});
selectedCharts = p.Results.Charts;
selectedLangs  = string(p.Results.Langs);
exportAnimFlag = p.Results.ExportAnim;

% PRL / Physical Review minimal palette (pure white ground, crisp pure black ink)
C.bg        = [1.000 1.000 1.000]; % #FFFFFF Pure white
C.black     = [0.000 0.000 0.000]; % #000000 Pure black ink, axes, ticks, callout borders
C.navy      = [0.122 0.306 0.475]; % #1F4E79 Navy blue (B field, equality boundary, 1 m/s)
C.blue      = [0.000 0.447 0.698]; % #0072B2 Bright physics blue (+e, Na+, F_B)
C.red       = [0.839 0.153 0.157]; % #D62728 Vermilion red (-e, Cl-, F_pair, active cursor)
C.orange    = [0.902 0.624 0.000]; % #E69F00 Crisp amber-orange (E field, F_E)
C.orangeTxt = [0.760 0.440 0.000]; % Slightly deeper orange for razor-sharp small text on white
C.grid      = [0.886 0.902 0.918]; % #E2E6EA Whisper-light major gridline
C.rule      = [0.780 0.805 0.830]; % Clean subtle rule
C.slab1     = [0.955 0.968 0.982]; % Crisp electrode slab top face
C.slab2     = [0.890 0.915 0.942]; % Front slab edge
C.slab3     = [0.830 0.865 0.902]; % Side slab edge

% Shared electrochemistry physics constants for Chart 08
epsWater = 78.3 * 8.8541878128e-12;
Fmean0   = e * (0.005 / lambda);
FmeanLam = Fmean0 * exp(-1);
FpairLam = (e^2 / (4*pi*epsWater*lambda^2)) * exp(-1) * 2; % r = lambda_D

chartNames = { ...
    '01-directions', ...
    '02-angle', ...
    '03-force-ratio', ...
    '04-magnitudes', ...
    '05-screening', ...
    '06-free-trajectories', ...
    '07-ion-drift', ...
    '08-local-comparison' ...
};

builders = { ...
    @chart01_directions, ...
    @chart02_angle, ...
    @chart03_forceRatio, ...
    @chart04_magnitudes, ...
    @chart05_screening, ...
    @chart06_trajectories, ...
    @chart07_ionDrift, ...
    @chart08_localComparison ...
};

% Exact Unicode symbols rendered cleanly in Times New Roman
SYM.minus = char(8722); % true math minus
SYM.deg   = char(176);  % crisp degree sign
SYM.times = char(215);  % crisp multiplication sign

pyExe      = fullfile(root, '.conda', 'python.exe');
packScript = fullfile(root, 'src', 'pack_animation.py');

for li = 1:numel(selectedLangs)
    lang = selectedLangs(li);
    folder = fullfile(root, 'figures', char(lang));
    if ~isfolder(folder), mkdir(folder); end
    tr = @(zh, en) fmtText(zh, en, lang);

    for chart = selectedCharts
        fig = initFigure(C);
        cleanup = onCleanup(@() closeIfValid(fig)); %#ok<NASGU>

        [update, steps, staticStep, frameDelayMs] = builders{chart}(fig, tr, lang);

        base = fullfile(folder, chartNames{chart});

        % 1) Archival 300 DPI PNG + Pure Vector SVG at representative state
        update(staticStep);
        drawnow;
        print(fig, [base '.png'], '-dpng', '-r300', '-painters');
        print(fig, [base '.svg'], '-dsvg', '-painters');

        % 2) Lossless 24-bit TrueColor WebP + Compatible GIF animations
        if exportAnimFlag
            saveAnimations(fig, [base '.webp'], [base '.gif'], update, steps, frameDelayMs, pyExe, packScript);
        end

        % 3) Keep native/matlab-angle.{gif,png} synchronized
        if chart == 2 && lang == "en"
            nativeDir = fullfile(root, 'native');
            if ~isfolder(nativeDir), mkdir(nativeDir); end
            copyfile([base '.png'], fullfile(nativeDir, 'matlab-angle.png'), 'f');
            if exportAnimFlag
                copyfile([base '.gif'], fullfile(nativeDir, 'matlab-angle.gif'), 'f');
            end
        end

        fprintf('[MATLAB-PRL] %-5s | %-21s | %2d frames | PNG(300) + SVG%s\n', ...
            lang, chartNames{chart}, numel(steps), ternary(exportAnimFlag, ' + WebP(lossless) + GIF', ''));
        clear cleanup
    end
end

%% ========================================================================
%  CHART 01: 3D Electrode Interface + xy-Plane & Normal Force Decomposition
% =========================================================================
    function [update, steps, staticStep, delayMs] = chart01_directions(fig, tr, lang)
        addHeader(fig, C, ...
            tr('法向初速度下的洛伦兹力与静电力方向', ...
               'Lorentz and Electrostatic Force Directions at Normal Incidence'));
        state = addStateLine(fig, C, '');
        addFooter(fig, C, tr( ...
            ['{\bfv} 与平均 {\bfE} 沿 +{\itz}；初始磁力 {\bfF}_{B} = {\itq}({\bfv} ' SYM.times ' {\bfB}) 恒在电极面 {\itxy} 内，+{\ite} 与 ' SYM.minus '{\ite}（电子/阴离子）反向；各矢量分开归一化。'], ...
            ['{\bfv} and mean {\bfE} point along +{\itz}. Initial {\bfF}_{B} = {\itq}({\bfv} ' SYM.times ' {\bfB}) lies in the {\itxy} plane, opposite for +{\ite} vs. ' SYM.minus '{\ite}. Normalized arrows.']));

        % --- Panel (a): 3D isometric electrode-solution interface ---
        ax3 = axes(fig, 'Position', [0.025 0.110 0.455 0.695], ...
            'Color', C.bg, 'Visible', 'off', 'XLim', [-1.85 1.98], 'YLim', [-1.18 1.56]);
        axis(ax3, 'equal'); hold(ax3, 'on');
        panelTitle(ax3, -1.78, 1.48, tr('(a) 电极–溶液界面三维几何', '(a) 3D Electrode-Solution Geometry'), C);

        % Right-handed orthographic projection separating +z, +x, +y, -y cleanly
        P = [ 0.36,  0.90,  0.00;
             -0.38,  0.10,  0.94];
        proj = @(v3) P * v3(:);

        % Electrode slab (compact enough that v and F_E stay cleanly clear of rotating F_B)
        sx = 0.92; sy = 0.92; dz = 0.14;
        cTop = [-sx -sy 0; sx -sy 0; sx sy 0; -sx sy 0].';
        cBot = cTop; cBot(3,:) = -dz;
        top2 = P * cTop; bot2 = P * cBot;
        patch(ax3, top2(1,:), top2(2,:), C.slab1, 'EdgeColor', C.black, 'LineWidth', 0.95);
        f1 = [top2(:,2), top2(:,3), bot2(:,3), bot2(:,2)];
        f2 = [top2(:,1), top2(:,2), bot2(:,2), bot2(:,1)];
        patch(ax3, f1(1,:), f1(2,:), C.slab2, 'EdgeColor', C.black, 'LineWidth', 0.85);
        patch(ax3, f2(1,:), f2(2,:), C.slab3, 'EdgeColor', C.black, 'LineWidth', 0.85);

        % Light grid on electrode surface
        for g = [-0.46 0 0.46]
            pA = proj([g; -sy; 0]); pB = proj([g; sy; 0]);
            plot(ax3, [pA(1) pB(1)], [pA(2) pB(2)], '-', 'Color', [0.76 0.81 0.86], 'LineWidth', 0.65);
            pC = proj([-sx; g; 0]); pD = proj([sx; g; 0]);
            plot(ax3, [pC(1) pD(1)], [pC(2) pD(2)], '-', 'Color', [0.76 0.81 0.86], 'LineWidth', 0.65);
        end
        % Electrode label strictly BELOW the entire slab in pure white space
        pBotMid = 0.5 * (bot2(:,2) + bot2(:,3));
        text(ax3, pBotMid(1)+0.15, pBotMid(2)-0.17, tr('电极表面 ({\itxy})', 'Electrode ({\itxy})'), ...
            'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.black, ...
            'Interpreter', 'tex', 'HorizontalAlignment', 'center');

        % Coordinate triad strictly OUTSIDE bottom-left of slab in pure white space
        triO = [1.05; -1.38; -0.20];
        pTriO = proj(triO);
        triSpecs = {[0.38;0;0], '{\itx}'; [0;0.38;0], '{\ity}'; [0;0;0.38], '{\itz}'};
        for k = 1:3
            pTip = proj(triO + triSpecs{k,1});
            makeArrow2D(ax3, pTriO(1), pTriO(2), pTip(1)-pTriO(1), pTip(2)-pTriO(2), C.black, 1.1, 0.075, 0.038);
            d = pTip - pTriO; d = d / norm(d);
            text(ax3, pTip(1)+0.11*d(1), pTip(2)+0.11*d(2), triSpecs{k,2}, ...
                'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.black, 'Interpreter', 'tex', ...
                'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle');
        end

        % Particle launch point above slab
        orig3 = [0; 0; 0.54];
        pO = proj(orig3);
        pFoot = proj([0; 0; 0]);
        plot(ax3, [pFoot(1) pO(1)], [pFoot(2) pO(2)], ':', 'Color', C.black, 'LineWidth', 1.0);
        plot(ax3, pFoot(1), pFoot(2), 'o', 'MarkerSize', 4.0, 'MarkerFaceColor', C.black, 'MarkerEdgeColor', 'none');

        % Dashed normal reference above particle & compact xy reference circle (r = 0.56)
        pZtop = proj(orig3 + [0; 0; 0.68]);
        plot(ax3, [pO(1) pZtop(1)], [pO(2) pZtop(2)], ':', 'Color', [0.45 0.45 0.45], 'LineWidth', 0.9);
        thRing = linspace(0, 2*pi, 90);
        ring3 = [0.56*cos(thRing); 0.56*sin(thRing); repmat(orig3(3), 1, numel(thRing))];
        ring2 = P * ring3;
        plot(ax3, ring2(1,:), ring2(2,:), '--', 'Color', [0.55 0.58 0.62], 'LineWidth', 0.9);

        % Fixed far-left velocity arrow v (+z) — strictly clear of rotating F_B ring
        pV0 = proj([-0.10; -1.42; 0.28]);
        pV1 = proj([-0.10; -1.42; 1.02]);
        makeArrow2D(ax3, pV0(1), pV0(2), pV1(1)-pV0(1), pV1(2)-pV0(2), C.black, 2.3, 0.12, 0.062);
        text(ax3, pV1(1), pV1(2)+0.12, '{\bfv} (+{\itz})', 'FontName', 'Times New Roman', ...
            'FontSize', 12, 'Color', C.black, 'Interpreter', 'tex', 'HorizontalAlignment', 'center');

        % Fixed far-right electrostatic force arrows F_E(+e) / F_E(-e) — strictly clear of F_B ring
        pE0 = proj([-0.10; 1.48; 0.54]);
        pEp = proj([-0.10; 1.48; 1.08]);
        pEm = proj([-0.10; 1.48; 0.00]);
        makeArrow2D(ax3, pE0(1), pE0(2)+0.04, pEp(1)-pE0(1), pEp(2)-pE0(2)-0.04, C.orange, 2.3, 0.115, 0.060);
        makeArrow2D(ax3, pE0(1), pE0(2)-0.04, pEm(1)-pE0(1), pEm(2)-pE0(2)+0.04, C.orange, 2.3, 0.115, 0.060);
        text(ax3, pEp(1)+0.02, pEp(2)+0.12, '{\bfF}_{E}(+{\ite})', 'FontName', 'Times New Roman', ...
            'FontSize', 11.5, 'Color', C.orangeTxt, 'Interpreter', 'tex', 'HorizontalAlignment', 'center');
        text(ax3, pEm(1)+0.02, pEm(2)-0.13, ['{\bfF}_{E}(' SYM.minus '{\ite})'], 'FontName', 'Times New Roman', ...
            'FontSize', 11.5, 'Color', C.orangeTxt, 'Interpreter', 'tex', 'HorizontalAlignment', 'center');

        % Dynamic 3D projection guides: B_parallel dashed line, drop line, alpha arc
        hBpar  = plot(ax3, [NaN NaN], [NaN NaN], '--', 'Color', C.navy, 'LineWidth', 1.2);
        hDrop  = plot(ax3, [NaN NaN], [NaN NaN], ':',  'Color', C.navy, 'LineWidth', 1.0);
        hArcA  = plot(ax3, NaN, NaN, '-', 'Color', C.navy, 'LineWidth', 1.3);
        hLblA  = text(ax3, NaN, NaN, '\alpha', 'FontName', 'Times New Roman', 'FontSize', 12, ...
            'Color', C.navy, 'Interpreter', 'tex', 'HorizontalAlignment', 'center', ...
            'BackgroundColor', C.bg, 'Margin', 0.5);

        % Dynamic 3D arrows: B (navy), F_B(+e) (blue), F_B(-e) (red)
        arrB3  = makeArrow2D(ax3, pO(1), pO(2), 0, 0, C.navy, 2.6, 0.12, 0.062);
        arrFp3 = makeArrow2D(ax3, pO(1), pO(2), 0, 0, C.blue, 2.6, 0.12, 0.062);
        arrFm3 = makeArrow2D(ax3, pO(1), pO(2), 0, 0, C.red,  2.6, 0.12, 0.062);

        lblB3  = text(ax3, NaN, NaN, '{\bfB}', 'FontName', 'Times New Roman', 'FontSize', 12.5, ...
            'Color', C.navy, 'Interpreter', 'tex', 'FontWeight', 'bold', ...
            'BackgroundColor', C.bg, 'Margin', 0.8);
        lblFp3 = text(ax3, NaN, NaN, '{\bfF}_{B}(+{\ite})', 'FontName', 'Times New Roman', 'FontSize', 11.2, ...
            'Color', C.blue, 'Interpreter', 'tex', 'BackgroundColor', C.bg, 'Margin', 0.8);
        lblFm3 = text(ax3, NaN, NaN, ['{\bfF}_{B}(' SYM.minus '{\ite})'], 'FontName', 'Times New Roman', 'FontSize', 11.2, ...
            'Color', C.red, 'Interpreter', 'tex', 'BackgroundColor', C.bg, 'Margin', 0.8);
        lblZero3 = text(ax3, pO(1)-0.62, pO(2)+0.22, '{\bfF}_{B} = 0', 'FontName', 'Times New Roman', ...
            'FontSize', 12, 'Color', C.red, 'Interpreter', 'tex', ...
            'BackgroundColor', C.bg, 'EdgeColor', C.black, 'LineWidth', 0.7, 'Margin', 2.5, 'Visible', 'off');

        plot(ax3, pO(1), pO(2), 'o', 'MarkerSize', 7.0, 'MarkerFaceColor', C.black, 'MarkerEdgeColor', C.bg, 'LineWidth', 1.1);

        % --- Panel (b): Top-down electrode plane (xy) projection (closed PRL square box) ---
        axXY = axes(fig, 'Position', [0.502 0.175 0.232 0.560], ...
            'Color', C.bg, 'XLim', [-1.52 1.52], 'YLim', [-1.52 1.52]);
        stylePRLAxes(axXY, C); axis(axXY, 'square');
        xticks(axXY, [-1 0 1]); yticks(axXY, [-1 0 1]);
        xlabel(axXY, '{\itx}', 'FontSize', 13, 'Color', C.black, 'Interpreter', 'tex');
        ylabel(axXY, '{\ity}', 'FontSize', 13, 'Color', C.black, 'Interpreter', 'tex');
        title(axXY, tr('(b) 电极平面 {\itxy} 俯视', '(b) Electrode Plane ({\itxy})'), ...
            'FontName', 'Times New Roman', 'FontSize', 13.5, 'FontWeight', 'normal', 'Color', C.black, 'Interpreter', 'tex');
        plot(axXY, cos(thRing), sin(thRing), ':', 'Color', [0.60 0.62 0.65], 'LineWidth', 1.0);
        plot(axXY, [-1.52 1.52], [0 0], '-', 'Color', C.grid, 'LineWidth', 0.8);
        plot(axXY, [0 0], [-1.52 1.52], '-', 'Color', C.grid, 'LineWidth', 0.8);
        hOrtho = plot(axXY, NaN, NaN, '-', 'Color', C.black, 'LineWidth', 1.0);
        arrBxy  = makeArrow2D(axXY, 0, 0, 0, 0, C.navy, 2.5, 0.16, 0.085);
        arrFpxy = makeArrow2D(axXY, 0, 0, 0, 0, C.blue, 2.5, 0.16, 0.085);
        arrFmxy = makeArrow2D(axXY, 0, 0, 0, 0, C.red,  2.5, 0.16, 0.085);
        % Labels strictly OUTSIDE the unit circle (r = 1.24 > 1.0) so zero overlap at ALL phi!
        lblBxy  = text(axXY, NaN, NaN, '{\bfB}_{||}', 'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.navy, 'Interpreter', 'tex', 'HorizontalAlignment', 'center', 'BackgroundColor', C.bg, 'Margin', 0.5);
        lblFpxy = text(axXY, NaN, NaN, '+{\ite}', 'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.blue, 'Interpreter', 'tex', 'HorizontalAlignment', 'center', 'BackgroundColor', C.bg, 'Margin', 0.5);
        lblFmxy = text(axXY, NaN, NaN, [SYM.minus '{\ite}'], 'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.red, 'Interpreter', 'tex', 'HorizontalAlignment', 'center', 'BackgroundColor', C.bg, 'Margin', 0.5);
        lblZeroXY = text(axXY, 0, 0.42, '{\bfB}_{||} = 0,  {\bfF}_{B} = 0', 'FontName', 'Times New Roman', ...
            'FontSize', 11.2, 'Color', C.black, 'Interpreter', 'tex', 'HorizontalAlignment', 'center', ...
            'BackgroundColor', C.bg, 'EdgeColor', C.black, 'LineWidth', 0.7, 'Margin', 2.5, 'Visible', 'off');
        plot(axXY, 0, 0, 'o', 'MarkerSize', 5.5, 'MarkerFaceColor', C.black, 'MarkerEdgeColor', C.bg, 'LineWidth', 0.9);

        % --- Panel (c): Normal z-components (closed PRL box) ---
        axZ = axes(fig, 'Position', [0.792 0.175 0.172 0.560], ...
            'Color', C.bg, 'XLim', [0.25 4.75], 'YLim', [-1.30 1.30]);
        stylePRLAxes(axZ, C);
        xticks(axZ, [1 2 3 4]);
        xticklabels(axZ, {'{\itB}_{z}', '{\itv}_{z}', '{\itF}_{E+}', ['{\itF}_{E' SYM.minus '}']});
        axZ.XTickLabelRotation = 0;
        yticks(axZ, [-1 0 1]);
        ylabel(axZ, tr('法向分量 ({\itz})', 'Normal ({\itz})'), 'FontSize', 12.5, 'Color', C.black, 'Interpreter', 'tex');
        title(axZ, tr('(c) 法向分量', '(c) Normal'), ...
            'FontName', 'Times New Roman', 'FontSize', 13.5, 'FontWeight', 'normal', 'Color', C.black, 'Interpreter', 'tex');
        plot(axZ, [0.25 4.75], [0 0], '-', 'Color', C.black, 'LineWidth', 0.8);
        arrBz = makeArrow2D(axZ, 1, 0, 0,  1.00, C.navy,   2.7, 0.14, 0.17);
        makeArrow2D(axZ, 2, 0, 0,  0.94, C.black,  2.7, 0.14, 0.17);
        makeArrow2D(axZ, 3, 0, 0,  0.94, C.orange, 2.7, 0.14, 0.17);
        makeArrow2D(axZ, 4, 0, 0, -0.94, C.orange, 2.7, 0.14, 0.17);
        plot(axZ, [1 2 3 4], [0 0 0 0], 'o', 'MarkerSize', 4.5, 'MarkerFaceColor', C.black, 'MarkerEdgeColor', 'none');

        orientations = [ ...
            0 0; 15 0; 30 0; 45 0; 60 0; 75 0; ...
            repmat(90, 19, 1), (0:20:360).'; ...
            105 360; 120 360; 135 360; 150 360; 165 360; 180 360 ...
        ];
        steps = 1:size(orientations, 1);
        staticStep = 4; % alpha = 45 deg, phi = 0 deg
        delayMs = 130;
        update = @setOrientation;

        function setOrientation(idx)
            a  = orientations(idx, 1);
            az = orientations(idx, 2);
            sa = sind(a); ca = cosd(a);
            cp = cosd(az); sp = sind(az);
            bx = sa * cp; by = sa * sp; bz = ca;

            scaleB = 0.62;
            pB_end = proj(orig3 + scaleB * [bx; by; bz]);
            pB_par = proj(orig3 + scaleB * [bx; by; 0]);
            updateArrow2D(arrB3, pO(1), pO(2), pB_end(1)-pO(1), pB_end(2)-pO(2));
            dB = pB_end - pO;
            if norm(dB) > 1e-4, dB = dB / norm(dB); end
            if a < 20
                set(lblB3, 'Position', [pB_end(1)+0.16, pB_end(2)-0.02, 0], 'HorizontalAlignment', 'left');
            elseif a > 160
                set(lblB3, 'Position', [pB_end(1)+0.16, pB_end(2)+0.02, 0], 'HorizontalAlignment', 'left');
            else
                set(lblB3, 'Position', [pB_end(1)+0.18*dB(1), pB_end(2)+0.18*dB(2), 0], 'HorizontalAlignment', 'center');
            end

            if sa > 1e-4
                set(hBpar, 'XData', [pO(1) pB_par(1)], 'YData', [pO(2) pB_par(2)], 'Visible', 'on');
                set(hDrop, 'XData', [pB_par(1) pB_end(1)], 'YData', [pB_par(2) pB_end(2)], 'Visible', 'on');
                tArc = linspace(0, a, 24);
                arc3 = orig3 + 0.27 * [sind(tArc)*cp; sind(tArc)*sp; cosd(tArc)];
                arc2 = P * arc3;
                set(hArcA, 'XData', arc2(1,:), 'YData', arc2(2,:), 'Visible', 'on');
                mid3 = orig3 + 0.40 * [sind(a/2)*cp; sind(a/2)*sp; cosd(a/2)];
                mid2 = proj(mid3);
                set(hLblA, 'Position', [mid2(1) mid2(2) 0], 'Visible', ternary(a >= 20 && a <= 160, 'on', 'off'));

                fLen = 0.56 * sa;
                fxp = -sp; fyp = cp;
                pFp = proj(orig3 + fLen * [fxp; fyp; 0]);
                pFm = proj(orig3 - fLen * [fxp; fyp; 0]);
                updateArrow2D(arrFp3, pO(1), pO(2), pFp(1)-pO(1), pFp(2)-pO(2));
                updateArrow2D(arrFm3, pO(1), pO(2), pFm(1)-pO(1), pFm(2)-pO(2));
                dFp = pFp - pO; dFp = dFp / max(norm(dFp), 1e-6);
                dFm = pFm - pO; dFm = dFm / max(norm(dFm), 1e-6);
                set(lblFp3, 'Position', [pFp(1)+0.22*dFp(1), pFp(2)+0.18*dFp(2)+0.06, 0], 'HorizontalAlignment', 'center', 'Visible', 'on');
                set(lblFm3, 'Position', [pFm(1)+0.22*dFm(1), pFm(2)+0.18*dFm(2)+0.06, 0], 'HorizontalAlignment', 'center', 'Visible', 'on');
                set(lblZero3, 'Visible', 'off');

                % Panel (b): arrows inside unit circle, labels strictly outside (r = 1.24)
                updateArrow2D(arrBxy,  0, 0, bx,  by);
                updateArrow2D(arrFpxy, 0, 0, -by, bx);
                updateArrow2D(arrFmxy, 0, 0,  by, -bx);
                sSq = 0.16 * min(1, sa/0.4);
                uB = [cp; sp]; uF = [-sp; cp];
                sq = [sSq*uB, sSq*(uB+uF), sSq*uF];
                set(hOrtho, 'XData', sq(1,:), 'YData', sq(2,:), 'Visible', 'on');
                rLbl = 1.25;
                set(lblBxy,  'Position', [ rLbl*cp,  rLbl*sp, 0], 'Visible', 'on');
                set(lblFpxy, 'Position', [-rLbl*sp,  rLbl*cp, 0], 'Visible', 'on');
                set(lblFmxy, 'Position', [ rLbl*sp, -rLbl*cp, 0], 'Visible', 'on');
                set(lblZeroXY, 'Visible', 'off');
            else
                set([hBpar hDrop hArcA hLblA lblFp3 lblFm3 hOrtho lblBxy lblFpxy lblFmxy], 'Visible', 'off');
                updateArrow2D(arrFp3, pO(1), pO(2), 0, 0);
                updateArrow2D(arrFm3, pO(1), pO(2), 0, 0);
                updateArrow2D(arrBxy,  0, 0, 0, 0);
                updateArrow2D(arrFpxy, 0, 0, 0, 0);
                updateArrow2D(arrFmxy, 0, 0, 0, 0);
                set([lblZero3 lblZeroXY], 'Visible', 'on');
            end

            updateArrow2D(arrBz, 1, 0, 0, 0.96*bz);

            if a == 0 || a == 180
                regZh = '法向磁场 (磁力为零)';
                regEn = 'Normal field (zero magnetic force)';
            elseif a == 90
                regZh = '切向磁场 (磁力最大)';
                regEn = 'Tangential field (maximum magnetic force)';
            else
                regZh = '斜向磁场';
                regEn = 'Oblique field';
            end
            azDisp = mod(az, 360);
            state.String = fmtText( ...
                sprintf('{\\itB} = 1 T   |   \\alpha = %3.0f%s   |   \\phi = %3.0f%s   |   |{\\itF}_{B}| / ({\\ite v B}) = %.3f   |   %s', ...
                    a, SYM.deg, azDisp, SYM.deg, sa, regZh), ...
                sprintf('{\\itB} = 1 T   |   \\alpha = %3.0f%s   |   \\phi = %3.0f%s   |   |{\\itF}_{B}| / ({\\ite v B}) = %.3f   |   %s', ...
                    a, SYM.deg, azDisp, SYM.deg, sa, regEn), lang);
        end
    end

%% ========================================================================
%  CHART 02: Angular Dependence (PRL Clean Curves + Zero-Overlap Callouts)
% =========================================================================
    function [update, steps, staticStep, delayMs] = chart02_angle(fig, tr, lang)
        addHeader(fig, C, ...
            tr('磁场夹角决定洛伦兹力大小', ...
               'Angular Dependence of the 1 T Lorentz Force'));
        state = addStateLine(fig, C, '');
        addFooter(fig, C, tr( ...
            ['|{\itF}_{B}| = {\ite v B} sin\theta ({\itB} = 1 T，|{\itq}| = {\ite} = 1.602 ' SYM.times ' 10^{' SYM.minus '19} C)。相同速率与夹角下，电子、一价阳离子与一价阴离子所受磁力大小相等。'], ...
            ['|{\itF}_{B}| = {\ite v B} sin\theta ({\itB} = 1 T, |{\itq}| = {\ite} = 1.602 ' SYM.times ' 10^{' SYM.minus '19} C). Electrons and monovalent ions share identical magnetic force magnitude at equal speed and angle.']));

        % --- Panel (a): Normalized sin(theta) ---
        axL = axes(fig, 'Position', [0.088 0.175 0.382 0.580]);
        stylePRLAxes(axL, C);
        th = linspace(0, 180, 361);
        st = sind(th);
        plot(axL, th, st, '-', 'Color', C.blue, 'LineWidth', 2.7);
        % Subtle reference point at 45 deg + crisp white-box leader callouts strictly outside curve interior
        plot(axL, 45, sind(45), 'o', 'MarkerSize', 6, 'MarkerFaceColor', C.bg, 'MarkerEdgeColor', C.black, 'LineWidth', 1.4);
        drawLeaderCallout(axL, 45, sind(45), 25, 1.07, ['45' SYM.deg ': 0.707'], C, 'center');
        drawLeaderCallout(axL, 90, 1.00, 146, 1.13, tr(['切向最大 (90' SYM.deg ')'], ['Tangential max (90' SYM.deg ')']), C, 'center');

        hDropL = plot(axL, [NaN NaN], [0 NaN], '--', 'Color', C.red, 'LineWidth', 1.2);
        hCurL  = plot(axL, NaN, NaN, 'o', 'MarkerSize', 9.0, 'MarkerFaceColor', C.red, 'MarkerEdgeColor', C.bg, 'LineWidth', 1.4);

        xlim(axL, [0 180]); ylim(axL, [0 1.26]);
        xticks(axL, 0:30:180); yticks(axL, 0:0.2:1.2);
        grid(axL, 'on');
        xlabel(axL, tr(['速度与磁场夹角 \theta (' SYM.deg ')'], ['Angle between {\bfv} and {\bfB}, \theta (' SYM.deg ')']), 'FontSize', 13, 'Color', C.black, 'Interpreter', 'tex');
        ylabel(axL, '|{\itF}_{B}| / ({\ite v B})', 'FontSize', 13, 'Color', C.black, 'Interpreter', 'tex');
        title(axL, tr('(a) 归一化角分布 sin\theta', '(a) Normalized Factor sin\theta'), ...
            'FontName', 'Times New Roman', 'FontSize', 13.5, 'FontWeight', 'normal', 'Color', C.black, 'Interpreter', 'tex');

        % --- Panel (b): Absolute |F_B| (N) with clean boxed legend below curves ---
        axR = axes(fig, 'Position', [0.575 0.175 0.390 0.580]);
        stylePRLAxes(axR, C);
        thIn = linspace(1, 179, 357);
        speeds = [1e6, 100, 1, 1e-3];
        spCols = {C.red, C.orange, C.navy, C.blue};
        spLbls = {'10^{6} m/s', '10^{2} m/s', '1 m/s', ['10^{' SYM.minus '3} m/s']};
        % Sweep line strictly spans curve range [4e-24, 1.8e-12] so it NEVER touches bottom legend box!
        hSweepR = plot(axR, [NaN NaN], [4e-24 1.8e-12], '--', 'Color', [0.45 0.45 0.45], 'LineWidth', 1.1);
        hDotsR  = gobjects(numel(speeds), 1);
        hLinesR = gobjects(numel(speeds), 1);
        for k = 1:numel(speeds)
            yVal = e * speeds(k) * sind(thIn);
            hLinesR(k) = plot(axR, thIn, yVal, '-', 'Color', spCols{k}, 'LineWidth', 2.4);
            hDotsR(k)  = plot(axR, NaN, NaN, 'o', 'MarkerSize', 7.5, 'MarkerFaceColor', spCols{k}, ...
                'MarkerEdgeColor', C.bg, 'LineWidth', 1.2);
        end
        set(axR, 'YScale', 'log', 'XLim', [0 180], 'YLim', [1e-27 3e-11], ...
            'XTick', 0:30:180, 'YTick', 10.^(-26:3:-11));
        grid(axR, 'on'); axR.YMinorGrid = 'off';
        xlabel(axR, tr(['速度与磁场夹角 \theta (' SYM.deg ')'], ['Angle between {\bfv} and {\bfB}, \theta (' SYM.deg ')']), 'FontSize', 13, 'Color', C.black, 'Interpreter', 'tex');
        ylabel(axR, '|{\itF}_{B}| (N)', 'FontSize', 13, 'Color', C.black, 'Interpreter', 'tex');
        title(axR, tr('(b) 不同速度下的绝对磁力', '(b) Absolute Force across Speeds'), ...
            'FontName', 'Times New Roman', 'FontSize', 13.5, 'FontWeight', 'normal', 'Color', C.black, 'Interpreter', 'tex');
        % Clean white-boxed black-framed legend strictly in bottom clear band (< 1e-24)
        lg = legend(axR, hLinesR, spLbls, 'NumColumns', 2, 'Location', 'south', ...
            'Color', C.bg, 'EdgeColor', C.black, 'LineWidth', 0.75, ...
            'FontName', 'Times New Roman', 'FontSize', 11.2, 'Interpreter', 'tex'); %#ok<NASGU>

        steps = 0:6:180;
        staticStep = 90;
        delayMs = 110;
        update = @setAngle;

        function setAngle(a)
            sa = sind(a);
            set(hDropL, 'XData', [a a], 'YData', [0 sa]);
            set(hCurL,  'XData', a, 'YData', sa);
            set(hSweepR, 'XData', [a a]);
            for j = 1:numel(speeds)
                fv = e * speeds(j) * sa;
                if fv > 1e-24
                    set(hDotsR(j), 'XData', a, 'YData', fv, 'Visible', 'on');
                else
                    set(hDotsR(j), 'Visible', 'off');
                end
            end
            f100 = e * 100 * sa;
            fStr = sciTex(f100, 2, SYM.minus, SYM.times);
            state.String = fmtText( ...
                sprintf('{\\itB} = 1 T   |   \\theta = %3.0f%s   |   sin\\theta = %.3f   |   {\\itv} = 100 m/s 时 |{\\itF}_{B}| = %s N', ...
                    a, SYM.deg, sa, fStr), ...
                sprintf('{\\itB} = 1 T   |   \\theta = %3.0f%s   |   sin\\theta = %.3f   |   At {\\itv} = 100 m/s: |{\\itF}_{B}| = %s N', ...
                    a, SYM.deg, sa, fStr), lang);
        end
    end

%% ========================================================================
%  CHART 03: PRL Force-Ratio Phase Diagram (Pure White + Exterior Markers)
% =========================================================================
    function [update, steps, staticStep, delayMs] = chart03_forceRatio(fig, tr, lang)
        addHeader(fig, C, ...
            tr('磁力与静电力的竞争相图', ...
               'Competition Regime Map: Magnetic vs. Electrostatic Force'));
        state = addStateLine(fig, C, '');
        addFooter(fig, C, tr( ...
            '等力线 |{\itE}| = {\itv B} sin\alpha (1 T)。粗虚线以上静电力占优，以下磁力占优；橙色水平虚线标出典型双电层场强下限 10^{5} V/m。', ...
            'Equality boundary |{\itE}| = {\itv B} sin\alpha at 1 T. Electric force dominates above and magnetic force below; the dashed orange line marks typical double-layer fields (10^{5} V/m).'));

        ax = axes(fig, 'Position', [0.095 0.165 0.865 0.570]);
        stylePRLAxes(ax, C);
        xL = [-3 8]; yL = [0 8];
        xlim(ax, xL); ylim(ax, yL);

        % Ultra-light major gridlines on pure white (ZERO muddy background fills!)
        xticks(ax, -3:1:8);
        xticklabels(ax, arrayfun(@(k) sprintf('10^{%s}', numMinus(k, SYM.minus)), -3:1:8, 'UniformOutput', false));
        yticks(ax, 0:2:8);
        yticklabels(ax, arrayfun(@(k) sprintf('10^{%d}', k), 0:2:8, 'UniformOutput', false));
        grid(ax, 'on');

        % Horizontal orange dashed line for typical interfacial electric fields >= 10^5 V/m
        plot(ax, xL, [5 5], '--', 'Color', C.orange, 'LineWidth', 1.6);

        % Vertical speed markers for physical species (labeled OUTSIDE ABOVE top axis spine!)
        vIon = log10(ions(1,4));          % Na+ thermal ~ 328 m/s -> 2.52
        vEl  = log10(electronSpeed);      % 1 eV electron ~ 5.93e5 m/s -> 5.77
        plot(ax, [vIon vIon], [0 8], '-.', 'Color', C.blue, 'LineWidth', 1.15);
        plot(ax, [vEl vEl],   [0 8], '-.', 'Color', C.red,  'LineWidth', 1.15);
        % Outside top-axis species callouts (Clipping = 'off' -> ZERO overlap with ANY plot line!)
        text(ax, vIon, 8.42, tr('Na^{+} 热速度 (~328 m/s)', 'Na^{+} thermal (~328 m/s)'), ...
            'FontName', 'Times New Roman', 'FontSize', 11.2, 'Color', C.blue, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', 'Clipping', 'off');
        text(ax, vEl, 8.42, tr(['1 eV 电子 (~5.9 ' SYM.times ' 10^{5} m/s)'], ['1 eV electron (~5.9 ' SYM.times ' 10^{5} m/s)']), ...
            'FontName', 'Times New Roman', 'FontSize', 11.2, 'Color', C.red, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', 'Clipping', 'off');

        % Iso-ratio dotted contours (10^-6, 10^-3, 10^3)
        isoLevels = [-6, -3, 3];
        isoLines  = gobjects(numel(isoLevels), 1);
        isoLabels = gobjects(numel(isoLevels), 1);
        for k = 1:numel(isoLevels)
            isoLines(k)  = plot(ax, [NaN NaN], [NaN NaN], ':', 'Color', [0.42 0.45 0.48], 'LineWidth', 1.1);
            isoLabels(k) = text(ax, NaN, NaN, '', 'FontName', 'Times New Roman', 'FontSize', 10.8, ...
                'Color', C.black, 'Interpreter', 'tex', 'BackgroundColor', C.bg, ...
                'EdgeColor', [0.55 0.55 0.55], 'LineWidth', 0.6, 'Margin', 1.8, 'HorizontalAlignment', 'center');
        end

        % Navy dashed equality line |F_B| = |F_E|
        hEqLine = plot(ax, [NaN NaN], [NaN NaN], '--', 'Color', C.navy, 'LineWidth', 2.8);
        hEqLbl  = text(ax, NaN, NaN, tr('两力等大  |{\itF}_{B}| = |{\itF}_{E}|', 'Equal force  |{\itF}_{B}| = |{\itF}_{E}|'), ...
            'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.navy, 'Interpreter', 'tex', ...
            'BackgroundColor', C.bg, 'EdgeColor', C.navy, 'LineWidth', 0.9, 'Margin', 2.8, 'HorizontalAlignment', 'center');

        % Fixed corner white-box black-border callouts strictly in guaranteed-clear corners
        text(ax, -2.72, 6.95, tr('典型界面双电层场强 \geq 10^{5} V/m', 'Typical double-layer fields \geq 10^{5} V/m'), ...
            'FontName', 'Times New Roman', 'FontSize', 11.2, 'Color', C.orangeTxt, 'Interpreter', 'tex', ...
            'BackgroundColor', C.bg, 'EdgeColor', C.black, 'LineWidth', 0.75, 'Margin', 3.2);
        text(ax, -2.72, 2.30, tr('静电力主导区 (|{\itF}_{E}| > |{\itF}_{B}|)', 'Electric-force dominated (|{\itF}_{E}| > |{\itF}_{B}|)'), ...
            'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.black, 'Interpreter', 'tex', ...
            'BackgroundColor', C.bg, 'EdgeColor', C.black, 'LineWidth', 0.8, 'Margin', 3.5);
        hMagReg = text(ax, 7.72, 0.85, tr('磁力主导区 (|{\itF}_{B}| > |{\itF}_{E}|)', 'Magnetic-force dominated (|{\itF}_{B}| > |{\itF}_{E}|)'), ...
            'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.navy, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'right', 'BackgroundColor', C.bg, 'EdgeColor', C.navy, 'LineWidth', 0.8, 'Margin', 3.5);

        % Benchmark point (v = 100 m/s, |E| = 10^6 V/m) with clean leader into wide-open upper-middle window
        plot(ax, 2, 6, 'o', 'MarkerSize', 8.5, 'MarkerFaceColor', C.black, 'MarkerEdgeColor', C.bg, 'LineWidth', 1.3);
        drawLeaderCallout(ax, 2.0, 6.0, 2.82, 6.95, '{\itv} = 100 m/s, |{\itE}| = 10^{6} V/m', C, 'left');

        xlabel(ax, tr('粒子法向速度 {\itv} (m/s)', 'Particle Normal Speed {\itv} (m/s)'), 'FontSize', 13, 'Color', C.black, 'Interpreter', 'tex');
        ylabel(ax, tr('局部静电场强 |{\itE}| (V/m)', 'Local Electric Field |{\itE}| (V/m)'), 'FontSize', 13, 'Color', C.black, 'Interpreter', 'tex');

        steps = [0 0 1 2 3 5 7 10 15 20 25 30 35 40 45 50 55 60 65 70 75 80 85 90 90];
        staticStep = 90;
        delayMs = 120;
        update = @setRatio;

        function setRatio(a)
            sa = sind(a);
            if sa <= 0
                set([hEqLine hEqLbl hMagReg], 'Visible', 'off');
                set([isoLines; isoLabels], 'Visible', 'off');
                ratioStr = '0';
            else
                shift = log10(sa);
                xStart = max(xL(1), yL(1) - shift);
                xEnd   = min(xL(2), yL(2) - shift);
                yStart = xStart + shift;
                yEnd   = xEnd + shift;
                set(hEqLine, 'XData', [xStart xEnd], 'YData', [yStart yEnd], 'Visible', 'on');

                % Place equality badge cleanly above the navy dashed line
                xm = min(max(4.05, xStart + 1.2), xEnd - 1.2);
                ym = xm + shift;
                if xEnd - xStart > 2.0 && ym < 6.4
                    set(hEqLbl, 'Position', [xm, ym + 1.15, 0], 'Visible', 'on');
                else
                    set(hEqLbl, 'Visible', 'off');
                end
                set(hMagReg, 'Visible', ternary((7.72 + shift) > 1.75, 'on', 'off'));

                % Iso-ratio lines & white-boxed tags placed away from vertical markers
                isoPosX = [-0.6, 1.15, 6.85];
                for j = 1:numel(isoLevels)
                    L = isoLevels(j);
                    xs = max(xL(1), yL(1) - shift + L);
                    xe = min(xL(2), yL(2) - shift + L);
                    if xe > xs + 0.6
                        ys = xs + shift - L;
                        ye = xe + shift - L;
                        set(isoLines(j), 'XData', [xs xe], 'YData', [ys ye], 'Visible', 'on');
                        lx = min(max(isoPosX(j), xs + 0.55), xe - 0.55);
                        ly = lx + shift - L;
                        if ly > 1.5 && ly < 7.4
                            set(isoLabels(j), 'Position', [lx, ly, 0], ...
                                'String', sprintf('10^{%s}', numMinus(L, SYM.minus)), 'Visible', 'on');
                        else
                            set(isoLabels(j), 'Visible', 'off');
                        end
                    else
                        set([isoLines(j) isoLabels(j)], 'Visible', 'off');
                    end
                end
                ratioStr = sciTex(1e-4 * sa, 2, SYM.minus, SYM.times);
            end
            state.String = fmtText( ...
                sprintf('{\\itB} = 1 T   |   \\alpha = %2.0f%s   |   参考点 ({\\itv} = 100 m/s, |{\\itE}| = 10^{6} V/m):  |{\\itF}_{B}| / |{\\itF}_{E}| = %s', ...
                    a, SYM.deg, ratioStr), ...
                sprintf('{\\itB} = 1 T   |   \\alpha = %2.0f%s   |   Benchmark ({\\itv} = 100 m/s, |{\\itE}| = 10^{6} V/m):  |{\\itF}_{B}| / |{\\itF}_{E}| = %s', ...
                    a, SYM.deg, ratioStr), lang);
        end
    end

%% ========================================================================
%  CHART 04: Representative Force Magnitudes (Pure White PRL Log Lollipop)
% =========================================================================
    function [update, steps, staticStep, delayMs] = chart04_magnitudes(fig, tr, lang)
        addHeader(fig, C, ...
            tr('不同速度与电场下的洛伦兹力与静电力数量级', ...
               'Representative Lorentz and Electrostatic Force Magnitudes'));
        state = addStateLine(fig, C, '');
        addFooter(fig, C, tr( ...
            ['蓝点为 1 T 磁力（空心圆为 \alpha = 90' SYM.deg ' 峰值参考），橙色方块为静电力；离子热速度取 25' SYM.deg 'C 单分量均方根，自由电子动能取 1 eV。'], ...
            ['Blue circles: 1 T magnetic force (open circles mark the \alpha = 90' SYM.deg ' peak). Orange squares: electric force. Ion speeds: 25 ' SYM.deg 'C 1D rms; electron: 1 eV.']));

        ax = axes(fig, 'Position', [0.245 0.175 0.715 0.590]);
        stylePRLAxes(ax, C);
        xMin = 1e-24; xMax = 6e-8;

        magPeak  = e * [1e-3; ions(1,4); ions(2,4); electronSpeed];
        elecVals = e * [1e5; 1e6; 1e7; 1e8];
        yMag  = [8.0, 7.0, 6.0, 5.0];
        yElec = [3.6, 2.6, 1.6, 0.6];
        yAll  = [yMag, yElec];

        % Crisp dashed category divider on pure white ground
        plot(ax, [xMin xMax], [4.30 4.30], '--', 'Color', C.black, 'LineWidth', 0.9);

        % White-box black-border group badges cleanly inset from right ticks
        text(ax, 2.0e-8, 8.05, tr('1 T 磁力 |{\itF}_{B}|', '1 T Magnetic |{\itF}_{B}|'), ...
            'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.blue, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'right', 'BackgroundColor', C.bg, 'EdgeColor', C.blue, 'LineWidth', 0.8, 'Margin', 3);
        text(ax, 2.0e-8, 3.65, tr('静电力 |{\itF}_{E}|', 'Electric |{\itF}_{E}|'), ...
            'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.orangeTxt, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'right', 'BackgroundColor', C.bg, 'EdgeColor', C.orange, 'LineWidth', 0.8, 'Margin', 3);

        % Static electric stems + squares + pure black numeric readouts
        for k = 1:4
            plot(ax, [xMin elecVals(k)], [yElec(k) yElec(k)], '-', 'Color', C.orange, 'LineWidth', 2.6);
            plot(ax, elecVals(k), yElec(k), 's', 'MarkerSize', 8.5, 'MarkerFaceColor', C.orange, ...
                'MarkerEdgeColor', C.black, 'LineWidth', 0.8);
            text(ax, elecVals(k)*1.80, yElec(k), [sciTex(elecVals(k), 2, SYM.minus, SYM.times) ' N'], ...
                'FontName', 'Times New Roman', 'FontSize', 11.2, 'Color', C.black, 'Interpreter', 'tex', ...
                'VerticalAlignment', 'middle', 'BackgroundColor', C.bg, 'Margin', 0.8);
        end

        % Static peak open circles + dynamic magnetic stems, markers, and value readouts
        hMagStems = gobjects(4, 1);
        hMagDots  = gobjects(4, 1);
        hMagLbls  = gobjects(4, 1);
        for k = 1:4
            plot(ax, magPeak(k), yMag(k), 'o', 'MarkerSize', 8.0, 'MarkerFaceColor', C.bg, ...
                'MarkerEdgeColor', C.navy, 'LineWidth', 1.2);
            hMagStems(k) = plot(ax, [xMin magPeak(k)], [yMag(k) yMag(k)], '-', 'Color', C.blue, 'LineWidth', 2.6);
            hMagDots(k)  = plot(ax, magPeak(k), yMag(k), 'o', 'MarkerSize', 8.8, 'MarkerFaceColor', C.blue, ...
                'MarkerEdgeColor', C.black, 'LineWidth', 0.8);
            hMagLbls(k)  = text(ax, magPeak(k)*1.80, yMag(k), '', 'FontName', 'Times New Roman', ...
                'FontSize', 11.2, 'Color', C.black, 'Interpreter', 'tex', ...
                'VerticalAlignment', 'middle', 'BackgroundColor', C.bg, 'Margin', 0.8);
        end

        rowLabels = { ...
            tr(['示例漂移 (10^{' SYM.minus '3} m/s)'], ['Example drift (10^{' SYM.minus '3} m/s)']), ...
            tr('Na^{+} 热运动 (328 m/s)', 'Na^{+} thermal (328 m/s)'), ...
            tr(['Cl^{' SYM.minus '} 热运动 (264 m/s)'], ['Cl^{' SYM.minus '} thermal (264 m/s)']), ...
            tr('自由电子 (1 eV)', 'Free electron (1 eV)'), ...
            '{\itE} = 0.1 MV/m', ...
            '{\itE} = 1 MV/m', ...
            '{\itE} = 10 MV/m', ...
            '{\itE} = 100 MV/m' ...
        };
        [ySorted, ord] = sort(yAll);
        set(ax, 'XScale', 'log', 'XLim', [xMin xMax], 'YLim', [0.05 8.65], ...
            'XTick', 10.^(-24:3:-9), 'YTick', ySorted, 'YTickLabel', rowLabels(ord));
        ax.XGrid = 'on'; ax.YGrid = 'off'; ax.XMinorGrid = 'off';
        xlabel(ax, tr('受力大小 |{\itF}| (N)', 'Force Magnitude |{\itF}| (N)'), 'FontSize', 13, 'Color', C.black, 'Interpreter', 'tex');

        steps = 0:6:180;
        staticStep = 90;
        delayMs = 110;
        update = @setMagnitudes;

        function setMagnitudes(a)
            sa = sind(a);
            for j = 1:4
                fv = magPeak(j) * sa;
                if fv > xMin
                    set(hMagStems(j), 'XData', [xMin fv], 'Visible', 'on');
                    set(hMagDots(j),  'XData', fv, 'Visible', 'on');
                    lblX = max(fv, magPeak(j)) * 1.85;
                    set(hMagLbls(j),  'Position', [lblX, yMag(j), 0], ...
                        'String', [sciTex(fv, 2, SYM.minus, SYM.times) ' N'], 'Visible', 'on');
                else
                    set([hMagStems(j) hMagDots(j)], 'Visible', 'off');
                    set(hMagLbls(j), 'Position', [magPeak(j)*1.85, yMag(j), 0], ...
                        'String', '0 N', 'Visible', 'on');
                end
            end
            state.String = fmtText( ...
                sprintf('{\\itB} = 1 T   |   \\alpha = %3.0f%s   |   1 eV 自由电子 |{\\itF}_{B}| = %s N   |   Na^{+} 热运动 |{\\itF}_{B}| = %s N', ...
                    a, SYM.deg, sciTex(magPeak(4)*sa, 2, SYM.minus, SYM.times), sciTex(magPeak(2)*sa, 2, SYM.minus, SYM.times)), ...
                sprintf('{\\itB} = 1 T   |   \\alpha = %3.0f%s   |   1 eV electron |{\\itF}_{B}| = %s N   |   Na^{+} thermal |{\\itF}_{B}| = %s N', ...
                    a, SYM.deg, sciTex(magPeak(4)*sa, 2, SYM.minus, SYM.times), sciTex(magPeak(2)*sa, 2, SYM.minus, SYM.times)), lang);
        end
    end

%% ========================================================================
%  CHART 05: Electric Double Layer Mean Field & Screened Ion-Pair Force
% =========================================================================
    function [update, steps, staticStep, delayMs] = chart05_screening(fig, tr, lang)
        addHeader(fig, C, ...
            tr('双电层平均静电力与邻近离子屏蔽作用', ...
               'Electric Double-Layer Mean Force and Screened Ion-Pair Force'));
        state = addStateLine(fig, C, '');
        addFooter(fig, C, tr( ...
            ['25' SYM.deg 'C、0.10 mol/L NaCl (\epsilon_{r} = 78.3，\lambda_{D} = 0.961 nm)。左：电极与离子云平均法向场；右：邻离子屏蔽库仑力（沿连线方向）。'], ...
            ['Aqueous 0.10 mol/L NaCl at 25 ' SYM.deg 'C (\epsilon_{r} = 78.3, \lambda_{D} = 0.961 nm). Left: electrode + diffuse cloud mean field. Right: screened pair force.']));

        z_nm  = screening(:, 2) * 1e9;
        r_nm  = screening(:, 5) * 1e9;
        fMean = screening(:, 4);
        fPair = screening(:, 6);
        lamNm = lambda * 1e9;

        % --- Panel (a): Mean EDL force (pure white, upper-right leader callout -> ZERO overlap!) ---
        axL = axes(fig, 'Position', [0.092 0.175 0.378 0.580]);
        stylePRLAxes(axL, C);
        yLowL = 1.5e-16; yHighL = 3.5e-12;
        plot(axL, z_nm, fMean, '-', 'Color', C.blue, 'LineWidth', 2.7);
        plot(axL, [lamNm lamNm], [yLowL FmeanLam], '--', 'Color', C.orange, 'LineWidth', 1.3);
        plot(axL, lamNm, FmeanLam, 's', 'MarkerSize', 7.0, 'MarkerFaceColor', C.orange, 'MarkerEdgeColor', C.black, 'LineWidth', 0.9);
        % Leader callout strictly in upper-right empty space (curve is < 1e-14 there!)
        drawLeaderCalloutLogY(axL, lamNm, FmeanLam, 4.35, 7.5e-13, ...
            sprintf('\\lambda_{D} = %.3f nm\n|{\\itF}_{mean}| = %s N', lamNm, sciTex(FmeanLam, 2, SYM.minus, SYM.times)), ...
            C, 'left');

        hDropL = plot(axL, [NaN NaN], [yLowL NaN], ':', 'Color', C.blue, 'LineWidth', 1.2);
        hDotL  = plot(axL, NaN, NaN, 'o', 'MarkerSize', 8.5, 'MarkerFaceColor', C.blue, 'MarkerEdgeColor', C.bg, 'LineWidth', 1.3);

        set(axL, 'YScale', 'log', 'XLim', [0 z_nm(end)], 'YLim', [yLowL yHighL], ...
            'XTick', 0:2:8, 'YTick', 10.^(-16:-12));
        grid(axL, 'on'); axL.YMinorGrid = 'off';
        xlabel(axL, tr('距扩散层起点距离 {\itz} (nm)', 'Distance from Diffuse Plane {\itz} (nm)'), 'FontSize', 12.5, 'Color', C.black, 'Interpreter', 'tex');
        ylabel(axL, '|{\itF}_{mean}| (N)', 'FontSize', 12.5, 'Color', C.black, 'Interpreter', 'tex');
        title(axL, tr('(a) 扩散层平均场 (\psi_{d} = +5 mV)', '(a) Diffuse-Layer Mean Field (\psi_{d} = +5 mV)'), ...
            'FontName', 'Times New Roman', 'FontSize', 13.2, 'FontWeight', 'normal', 'Color', C.black, 'Interpreter', 'tex');

        % --- Panel (b): Screened ion-pair force ---
        axR = axes(fig, 'Position', [0.578 0.175 0.382 0.580]);
        stylePRLAxes(axR, C);
        yLowR = 2.5e-17; yHighR = 1.0e-11;
        plot(axR, r_nm, fPair, '-', 'Color', C.red, 'LineWidth', 2.7);
        plot(axR, r_nm(1), fPair(1), 'd', 'MarkerSize', 7.5, 'MarkerFaceColor', C.red, 'MarkerEdgeColor', C.black, 'LineWidth', 0.9);
        % Leader callout strictly above curve in upper-middle open zone
        drawLeaderCalloutLogY(axR, r_nm(1), fPair(1), 2.35, 3.6e-12, ...
            sprintf('{\\itr} = \\lambda_{D}: %s N', sciTex(fPair(1), 2, SYM.minus, SYM.times)), ...
            C, 'left');

        hDropR = plot(axR, [NaN NaN], [yLowR NaN], ':', 'Color', C.red, 'LineWidth', 1.2);
        hDotR  = plot(axR, NaN, NaN, 'o', 'MarkerSize', 8.5, 'MarkerFaceColor', C.red, 'MarkerEdgeColor', C.bg, 'LineWidth', 1.3);

        set(axR, 'YScale', 'log', 'XLim', [r_nm(1)*0.88 r_nm(end)], 'YLim', [yLowR yHighR], ...
            'XTick', 1:1:9, 'YTick', 10.^(-16:-11));
        grid(axR, 'on'); axR.YMinorGrid = 'off';
        xlabel(axR, tr('离子间距 {\itr} (nm)', 'Inter-Ion Separation {\itr} (nm)'), 'FontSize', 12.5, 'Color', C.black, 'Interpreter', 'tex');
        ylabel(axR, '|{\itF}_{pair}| (N)', 'FontSize', 12.5, 'Color', C.black, 'Interpreter', 'tex');
        title(axR, tr('(b) 指定邻近离子屏蔽库仑力', '(b) Screened Pair Force from a Neighbor'), ...
            'FontName', 'Times New Roman', 'FontSize', 13.2, 'FontWeight', 'normal', 'Color', C.black, 'Interpreter', 'tex');

        % Pure-white black-framed Repel / Attract schematic inset strictly clear of red curve
        axIn = axes(fig, 'Position', [0.745 0.492 0.202 0.184], ...
            'Color', C.bg, 'XLim', [-0.75 2.85], 'YLim', [-0.45 1.45]);
        hold(axIn, 'on');
        patch(axIn, [-0.72 2.82 2.82 -0.72], [-0.42 -0.42 1.42 1.42], C.bg, 'EdgeColor', C.black, 'LineWidth', 0.85);
        axis(axIn, 'off');
        makeArrow2D(axIn, -0.05, 0.92, -0.50, 0, C.red, 1.8, 0.16, 0.14);
        makeArrow2D(axIn,  1.05, 0.92,  0.50, 0, C.red, 1.8, 0.16, 0.14);
        plot(axIn, [0 1], [0.92 0.92], 'o', 'MarkerSize', 14, 'MarkerFaceColor', C.orange, 'MarkerEdgeColor', C.black, 'LineWidth', 0.8);
        text(axIn, 0, 0.92, '+', 'FontName', 'Times New Roman', 'FontSize', 11.5, 'FontWeight', 'bold', 'Color', C.black, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle');
        text(axIn, 1, 0.92, '+', 'FontName', 'Times New Roman', 'FontSize', 11.5, 'FontWeight', 'bold', 'Color', C.black, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle');
        text(axIn, 1.72, 0.92, tr('同号相斥', 'Repel'), 'FontName', 'Times New Roman', 'FontSize', 11.0, 'Color', C.black, 'Interpreter', 'tex', 'VerticalAlignment', 'middle');
        makeArrow2D(axIn, 0.14, 0.08,  0.34, 0, C.red, 1.8, 0.14, 0.12);
        makeArrow2D(axIn, 0.86, 0.08, -0.34, 0, C.red, 1.8, 0.14, 0.12);
        plot(axIn, 0, 0.08, 'o', 'MarkerSize', 14, 'MarkerFaceColor', C.orange, 'MarkerEdgeColor', C.black, 'LineWidth', 0.8);
        plot(axIn, 1, 0.08, 'o', 'MarkerSize', 14, 'MarkerFaceColor', C.blue,   'MarkerEdgeColor', C.black, 'LineWidth', 0.8);
        text(axIn, 0, 0.08, '+',       'FontName', 'Times New Roman', 'FontSize', 11.5, 'FontWeight', 'bold', 'Color', C.black, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle');
        text(axIn, 1, 0.08, SYM.minus, 'FontName', 'Times New Roman', 'FontSize', 11.5, 'FontWeight', 'bold', 'Color', C.bg,    'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle');
        text(axIn, 1.72, 0.08, tr('异号相吸', 'Attract'), 'FontName', 'Times New Roman', 'FontSize', 11.0, 'Color', C.black, 'Interpreter', 'tex', 'VerticalAlignment', 'middle');

        steps = round(linspace(1, numel(z_nm), 31));
        staticStep = 21; % z = lambda_D
        delayMs = 120;
        update = @setSeparation;

        function setSeparation(i)
            set(hDropL, 'XData', [z_nm(i) z_nm(i)], 'YData', [yLowL fMean(i)]);
            set(hDotL,  'XData', z_nm(i), 'YData', fMean(i));
            set(hDropR, 'XData', [r_nm(i) r_nm(i)], 'YData', [yLowR fPair(i)]);
            set(hDotR,  'XData', r_nm(i), 'YData', fPair(i));
            state.String = fmtText( ...
                sprintf('\\lambda_{D} = %.3f nm   |   {\\itz} = %.2f nm 时 |{\\itF}_{mean}| = %s N   |   {\\itr} = %.2f nm 时 |{\\itF}_{pair}| = %s N', ...
                    lamNm, z_nm(i), sciTex(fMean(i), 2, SYM.minus, SYM.times), r_nm(i), sciTex(fPair(i), 2, SYM.minus, SYM.times)), ...
                sprintf('\\lambda_{D} = %.3f nm   |   At {\\itz} = %.2f nm: |{\\itF}_{mean}| = %s N   |   At {\\itr} = %.2f nm: |{\\itF}_{pair}| = %s N', ...
                    lamNm, z_nm(i), sciTex(fMean(i), 2, SYM.minus, SYM.times), r_nm(i), sciTex(fPair(i), 2, SYM.minus, SYM.times)), lang);
        end
    end

%% ========================================================================
%  CHART 06: 3D Ideal Collisionless Free-Particle Trajectories (PRL Clean)
% =========================================================================
    function [update, steps, staticStep, delayMs] = chart06_trajectories(fig, tr, lang)
        addHeader(fig, C, ...
            tr('均匀 1 T 磁场中的理想自由粒子轨迹', ...
               'Ideal Free-Particle Trajectories in a Uniform 1 T Field'));
        state = addStateLine(fig, C, '');
        addFooter(fig, C, tr( ...
            ['{\itE} = 0、无碰撞理想模型，展示一个回旋周期 (0–2\pi)。三轴位移单位为 {\itv}_{0}/\omega_{c}；蓝线 +{\ite}，红线 ' SYM.minus '{\ite}，深蓝箭头示意 {\bfB} 方向。'], ...
            ['Collisionless ideal model ({\itE} = 0) over one period (0–2\pi). Units: {\itv}_{0}/\omega_{c}. Blue: +{\ite}; red: ' SYM.minus '{\ite}; navy arrow: {\bfB} direction.']));

        angles = [0, 45, 90];
        subZh  = {['(a) 法向 \alpha = 0' SYM.deg '（直线）'], ...
                  ['(b) 斜向 \alpha = 45' SYM.deg '（螺旋线）'], ...
                  ['(c) 切向 \alpha = 90' SYM.deg '（回旋圆）']};
        subEn  = {['(a) Normal \alpha = 0' SYM.deg ' (Line)'], ...
                  ['(b) Oblique \alpha = 45' SYM.deg ' (Helix)'], ...
                  ['(c) Tangential \alpha = 90' SYM.deg ' (Circle)']};

        pts    = gobjects(3, 2);
        trails = gobjects(3, 2);
        paths  = cell(3, 2);
        spCols = {C.blue, C.red};

        for col = 1:3
            ax = axes(fig, 'Position', [0.055 + 0.312*(col-1), 0.205, 0.275, 0.550], ...
                'Color', C.bg, 'FontName', 'Times New Roman', 'FontSize', 11.2, ...
                'XColor', C.black, 'YColor', C.black, 'ZColor', C.black, ...
                'LineWidth', 1.0, 'GridColor', C.grid, 'GridAlpha', 1.0, ...
                'Box', 'off', 'TickDir', 'in');
            hold(ax, 'on'); grid(ax, 'on');

            if col == 1
                xl = [-1.5 1.5]; yl = [-1.5 1.5]; zl = [0 6.5];
                zBase = 0; bScale = 2.0; bBase = [0.95, 0.85, 1.8];
            elseif col == 2
                xl = [-0.6 3.5]; yl = [-1.8 1.9]; zl = [0 3.6];
                zBase = 0; bScale = 1.25; bBase = [-0.35, 1.50, 1.75]; % Strictly clear of helices!
            else
                xl = [-1.2 1.2]; yl = [-2.2 2.2]; zl = [-1.35 1.35];
                zBase = -1.35; bScale = 0.78; bBase = [-1.05, 1.75, -1.08]; % Strictly clear of circles!
            end

            % Clean crisp base projection plane
            patch(ax, [xl(1) xl(2) xl(2) xl(1)], [yl(1) yl(1) yl(2) yl(2)], ...
                [zBase zBase zBase zBase], C.slab1, 'EdgeColor', [0.55 0.60 0.65], 'LineWidth', 0.75);

            for sIdx = 1:2
                q = 3 - 2*sIdx;
                trc = trajectory(trajectory(:,1)==q & trajectory(:,2)==angles(col), 4:6);
                paths{col, sIdx} = trc;
                plot3(ax, trc(:,1), trc(:,2), repmat(zBase, size(trc,1), 1), ...
                    ':', 'Color', tint(spCols{sIdx}, 0.35), 'LineWidth', 1.0);
                plot3(ax, trc(:,1), trc(:,2), trc(:,3), '-', 'Color', tint(spCols{sIdx}, 0.25), 'LineWidth', 1.2);
                ls = '-';
                if col == 1 && sIdx == 2, ls = '--'; end
                trails(col, sIdx) = plot3(ax, NaN, NaN, NaN, ls, 'Color', spCols{sIdx}, 'LineWidth', 2.6);
                pts(col, sIdx)    = plot3(ax, NaN, NaN, NaN, 'o', ...
                    'MarkerFaceColor', spCols{sIdx}, 'MarkerEdgeColor', C.bg, ...
                    'MarkerSize', 8.0 - 1.5*(sIdx-1), 'LineWidth', 1.1);
            end

            % Launch dot & strictly non-overlapping B arrow
            plot3(ax, 0, 0, 0, 'o', 'MarkerSize', 5.0, 'MarkerFaceColor', C.black, 'MarkerEdgeColor', C.bg);
            aDeg = angles(col);
            bVec = bScale * [sind(aDeg), 0, cosd(aDeg)];
            plot3(ax, [bBase(1) bBase(1)+bVec(1)], [bBase(2) bBase(2)+bVec(2)], [bBase(3) bBase(3)+bVec(3)], ...
                '-', 'Color', C.navy, 'LineWidth', 2.4);
            plot3(ax, bBase(1)+bVec(1), bBase(2)+bVec(2), bBase(3)+bVec(3), '^', ...
                'MarkerSize', 6.5, 'MarkerFaceColor', C.navy, 'MarkerEdgeColor', 'none');
            text(ax, bBase(1)+1.20*bVec(1), bBase(2)+1.20*bVec(2), bBase(3)+1.20*bVec(3), '{\bfB}', ...
                'FontName', 'Times New Roman', 'FontSize', 12, 'FontWeight', 'bold', 'Color', C.navy, ...
                'Interpreter', 'tex', 'BackgroundColor', C.bg, 'Margin', 0.8);

            % Initial velocity indicator in guaranteed-clear space
            if col == 3
                plot3(ax, [0 0], [0 0], [0 0.68], '-', 'Color', C.black, 'LineWidth', 1.7);
                plot3(ax, 0, 0, 0.68, '^', 'MarkerSize', 5.5, 'MarkerFaceColor', C.black, 'MarkerEdgeColor', 'none');
                text(ax, 0, 0, 0.96, '{\bfv}_{0}', 'FontName', 'Times New Roman', 'FontSize', 11.2, ...
                    'Color', C.black, 'Interpreter', 'tex', 'HorizontalAlignment', 'center', ...
                    'BackgroundColor', C.bg, 'Margin', 0.8);
            end

            xlim(ax, xl); ylim(ax, yl); zlim(ax, zl);
            view(ax, -44, 22);
            xlabel(ax, '{\itx}', 'FontSize', 12, 'Color', C.black, 'Interpreter', 'tex');
            ylabel(ax, '{\ity}', 'FontSize', 12, 'Color', C.black, 'Interpreter', 'tex');
            zlabel(ax, '{\itz}', 'FontSize', 12, 'Color', C.black, 'Interpreter', 'tex');
            title(ax, tr(subZh{col}, subEn{col}), 'FontName', 'Times New Roman', ...
                'FontSize', 13, 'FontWeight', 'normal', 'Color', C.black, 'Interpreter', 'tex');

            if col == 3
                lg = legend(ax, [trails(col,1), trails(col,2)], ...
                    {tr('+{\ite} 阳离子', '+{\ite} cation'), tr([SYM.minus '{\ite} 电子 / 阴离子'], [SYM.minus '{\ite} electron / anion'])}, ...
                    'Orientation', 'horizontal', 'Color', C.bg, 'EdgeColor', C.black, 'LineWidth', 0.75, ...
                    'FontName', 'Times New Roman', 'FontSize', 11.5, 'Interpreter', 'tex');
                lg.Position = [0.305 0.088 0.390 0.048];
            end
        end

        nPts = size(paths{1,1}, 1);
        steps = unique([1:8:nPts, nPts]);
        staticStep = nPts;
        delayMs = 95;
        update = @setPhase;

        function setPhase(i)
            for cIdx = 1:3
                for sIdx = 1:2
                    xyz = paths{cIdx, sIdx};
                    set(trails(cIdx, sIdx), 'XData', xyz(1:i,1), 'YData', xyz(1:i,2), 'ZData', xyz(1:i,3));
                    set(pts(cIdx, sIdx),    'XData', xyz(i,1),   'YData', xyz(i,2),   'ZData', xyz(i,3));
                end
            end
            phiRad = (i - 1) * 2 * pi / (nPts - 1);
            state.String = fmtText( ...
                sprintf('{\\itB} = 1 T   |   回旋相位 \\omega_{c}{\\itt} = %.2f / 6.28 rad (%.2f \\pi)   |   速率恒定，洛伦兹力仅改变运动方向', ...
                    phiRad, phiRad/pi), ...
                sprintf('{\\itB} = 1 T   |   Cyclotron phase \\omega_{c}{\\itt} = %.2f / 6.28 rad (%.2f \\pi)   |   Speed is conserved; only direction rotates', ...
                    phiRad, phiRad/pi), lang);
        end
    end

%% ========================================================================
%  CHART 07: Low-Field Average Ionic Drift in Water (PRL 2-Panel)
% =========================================================================
    function [update, steps, staticStep, delayMs] = chart07_ionDrift(fig, tr, lang)
        addHeader(fig, C, ...
            tr('水溶液中 Na^{+} 与 Cl^{-} 的低场平均磁偏转漂移', ...
               'Low-Field Mean Ionic Drift and Hall Deflection in Water'));
        state = addStateLine(fig, C, '');
        addFooter(fig, C, tr( ...
            ['{\bfE} 沿 +{\itz}，{\bfB} = 1 T 沿 +{\itx}，低场线性迁移率模型 (\mu = {\ite D}/{\itk}_{B}{\itT})。正负离子沿法向反向迁移却同向偏往 +{\ity}；横向位移放大 10^{8} 倍。'], ...
            ['{\bfE} along +{\itz}, {\bfB} = 1 T along +{\itx}, linear low-field mobility (\mu = {\ite D}/{\itk}_{B}{\itT}). Opposite ions drift oppositely along {\itz} yet both deflect toward +{\ity}; transverse axis ' SYM.times '10^{8}.']));

        mu = ions(:, 3);
        vz = ions(:, 1) .* ions(:, 5) / ions(2, 5);
        vy = 1e8 * mu .* ions(:, 5) / ions(2, 5);
        prog = linspace(0, 1, 101);

        % --- Panel (a): Magnified transverse drift paths ---
        axL = axes(fig, 'Position', [0.088 0.175 0.492 0.580]);
        stylePRLAxes(axL, C);
        plot(axL, [0 0], [0 10.4], '-', 'Color', C.black, 'LineWidth', 0.85);
        plot(axL, vz(1)*prog, vy(1)*prog, '--', 'Color', tint(C.blue, 0.40), 'LineWidth', 1.3);
        plot(axL, vz(2)*prog, vy(2)*prog, '--', 'Color', tint(C.red,  0.40), 'LineWidth', 1.3);

        hTrail1 = plot(axL, NaN, NaN, '-', 'Color', C.blue, 'LineWidth', 2.8);
        hTrail2 = plot(axL, NaN, NaN, '-', 'Color', C.red,  'LineWidth', 2.8);
        hDot1   = plot(axL, NaN, NaN, 'o', 'MarkerSize', 9.0, 'MarkerFaceColor', C.blue, 'MarkerEdgeColor', C.bg, 'LineWidth', 1.3);
        hDot2   = plot(axL, NaN, NaN, 'o', 'MarkerSize', 9.0, 'MarkerFaceColor', C.red,  'MarkerEdgeColor', C.bg, 'LineWidth', 1.3);
        plot(axL, 0, 0, 'o', 'MarkerSize', 5.5, 'MarkerFaceColor', C.black, 'MarkerEdgeColor', C.bg);

        % White-box callouts strictly ABOVE endpoints (ZERO contact with rays!)
        text(axL, vz(1), vy(1)+1.10, 'Na^{+} (+{\itz}, +{\ity})', ...
            'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.blue, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'center', 'BackgroundColor', C.bg, 'EdgeColor', C.blue, 'LineWidth', 0.75, 'Margin', 2.2);
        text(axL, vz(2)+0.16, vy(2)+1.15, ['Cl^{' SYM.minus '} (' SYM.minus '{\itz}, +{\ity})'], ...
            'FontName', 'Times New Roman', 'FontSize', 11.5, 'Color', C.red, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'center', 'BackgroundColor', C.bg, 'EdgeColor', C.red, 'LineWidth', 0.75, 'Margin', 2.2);
        text(axL, 0.60, 9.20, '{\bfE} || +{\itz},   {\bfB} = 1 T || +{\itx}', ...
            'FontName', 'Times New Roman', 'FontSize', 11.2, 'Color', C.black, 'Interpreter', 'tex', ...
            'BackgroundColor', C.bg, 'EdgeColor', C.black, 'LineWidth', 0.8, 'Margin', 3.2, 'HorizontalAlignment', 'center');

        xlim(axL, [-1.22 1.22]); ylim(axL, [0 10.4]);
        xticks(axL, -1:0.5:1); yticks(axL, 0:2:10);
        grid(axL, 'on');
        xlabel(axL, '{\itz} / {\itL}', 'FontSize', 13, 'Color', C.black, 'Interpreter', 'tex');
        ylabel(axL, '10^{8} {\ity} / {\itL}', 'FontSize', 13, 'Color', C.black, 'Interpreter', 'tex');
        title(axL, tr('(a) 放大后的离子平均漂移轨迹', '(a) Magnified Transverse Drift Trajectories'), ...
            'FontName', 'Times New Roman', 'FontSize', 13.2, 'FontWeight', 'normal', 'Color', C.black, 'Interpreter', 'tex');

        % --- Panel (b): Hall deflection angle bars ---
        axR = axes(fig, 'Position', [0.668 0.175 0.292 0.580]);
        stylePRLAxes(axR, C);
        vals = mu * 1e8;
        degs = atand(mu);
        bW = 0.44;
        patch(axR, [1-bW/2, 1+bW/2, 1+bW/2, 1-bW/2], [0 0 vals(1) vals(1)], C.blue, 'EdgeColor', C.black, 'LineWidth', 0.9);
        patch(axR, [2-bW/2, 2+bW/2, 2+bW/2, 2-bW/2], [0 0 vals(2) vals(2)], C.red,  'EdgeColor', C.black, 'LineWidth', 0.9);
        text(axR, 1, vals(1)+0.35, sprintf('5.18 %s 10^{%s8}\n(\\delta = %.2f %s 10^{%s6} %s)', ...
            SYM.times, SYM.minus, degs(1)*1e6, SYM.times, SYM.minus, SYM.deg), ...
            'FontName', 'Times New Roman', 'FontSize', 10.8, 'Color', C.black, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', 'BackgroundColor', C.bg, 'Margin', 1.2);
        text(axR, 2, vals(2)+0.35, sprintf('7.90 %s 10^{%s8}\n(\\delta = %.2f %s 10^{%s6} %s)', ...
            SYM.times, SYM.minus, degs(2)*1e6, SYM.times, SYM.minus, SYM.deg), ...
            'FontName', 'Times New Roman', 'FontSize', 10.8, 'Color', C.black, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', 'BackgroundColor', C.bg, 'Margin', 1.2);

        xlim(axR, [0.35 2.65]); ylim(axR, [0 11.4]);
        xticks(axR, [1 2]);
        xticklabels(axR, {'Na^{+}', ['Cl^{' SYM.minus '}']});
        yticks(axR, 0:2:10);
        axR.YGrid = 'on'; axR.XGrid = 'off';
        ylabel(axR, '10^{8} tan\delta  (= 10^{8} \mu{\itB})', 'FontSize', 12.5, 'Color', C.black, 'Interpreter', 'tex');
        title(axR, tr('(b) 相对电场漂移的偏转角', '(b) Hall Deflection Angle'), ...
            'FontName', 'Times New Roman', 'FontSize', 13.2, 'FontWeight', 'normal', 'Color', C.black, 'Interpreter', 'tex');

        steps = linspace(0, 1, 31);
        staticStep = 1.0;
        delayMs = 110;
        update = @setDrift;

        function setDrift(t)
            set(hTrail1, 'XData', [0, t*vz(1)], 'YData', [0, t*vy(1)]);
            set(hTrail2, 'XData', [0, t*vz(2)], 'YData', [0, t*vy(2)]);
            set(hDot1,   'XData', t*vz(1), 'YData', t*vy(1));
            set(hDot2,   'XData', t*vz(2), 'YData', t*vy(2));
            state.String = fmtText( ...
                sprintf('{\\itB} = 1 T   |   {\\itt} / {\\itt}_{end} = %.2f   |   tan\\delta(Na^{+}) = 5.18 %s 10^{%s8}   |   tan\\delta(Cl^{%s}) = 7.90 %s 10^{%s8}', ...
                    t, SYM.times, SYM.minus, SYM.minus, SYM.times, SYM.minus), ...
                sprintf('{\\itB} = 1 T   |   {\\itt} / {\\itt}_{end} = %.2f   |   tan\\delta(Na^{+}) = 5.18 %s 10^{%s8}   |   tan\\delta(Cl^{%s}) = 7.90 %s 10^{%s8}', ...
                    t, SYM.times, SYM.minus, SYM.minus, SYM.times, SYM.minus), lang);
        end
    end

%% ========================================================================
%  CHART 08: Same-Point Comparison of All Three Forces at z = r = lambda_D
% =========================================================================
    function [update, steps, staticStep, delayMs] = chart08_localComparison(fig, tr, lang)
        addHeader(fig, C, ...
            tr('同一界面位置处的三种受力方向与大小对照', ...
               'Same-Point Comparison of All Three Forces at {\itz} = {\itr} = \lambda_{D}'));
        state = addStateLine(fig, C, '');
        addFooter(fig, C, tr( ...
            ['条件：25' SYM.deg 'C、0.10 mol/L NaCl，{\itz} = {\itr} = \lambda_{D} = 0.961 nm，+{\ite} 邻离子在 +{\ity}，{\bfv} 沿 +{\itz}，{\bfB} 在 {\itxz} 面。负电荷三力反向；负邻离子仅使邻离子力反向。'], ...
            ['25 ' SYM.deg 'C, 0.10 mol/L NaCl, {\itz} = {\itr} = \lambda_{D} = 0.961 nm, +{\ite} neighbor at +{\ity}, {\bfv} along +{\itz}, {\bfB} in {\itxz}. Negative charge reverses all three arrows.']));

        % --- Panel (a): Force direction schematic in y-z plane ---
        axL = axes(fig, 'Position', [0.035 0.165 0.395 0.600], ...
            'Color', C.bg, 'Visible', 'off', 'XLim', [-1.52 1.56], 'YLim', [-0.62 1.42]);
        axis(axL, 'equal'); hold(axL, 'on');
        panelTitle(axL, -1.46, 1.34, tr('(a) Na^{+} 在 {\ityz} 平面内的三力方向', '(a) Force Directions on Na^{+} ({\ityz} Plane)'), C);

        % Crisp electrode surface bar
        patch(axL, [-1.42 1.44 1.44 -1.42], [-0.54 -0.54 -0.38 -0.38], C.slab1, 'EdgeColor', C.black, 'LineWidth', 0.95);
        text(axL, -1.32, -0.46, tr('电极表面 ({\itz} = 0)', 'Electrode ({\itz} = 0)'), ...
            'FontName', 'Times New Roman', 'FontSize', 10.8, 'Color', C.black, 'Interpreter', 'tex', 'VerticalAlignment', 'middle');

        % y-z axes
        plot(axL, [-1.40 1.44], [0 0], '-', 'Color', [0.55 0.58 0.62], 'LineWidth', 1.0);
        plot(axL, [0 0], [-0.38 1.22], '-', 'Color', [0.55 0.58 0.62], 'LineWidth', 1.0);
        text(axL, 1.46, -0.11, '+{\ity}', 'FontName', 'Times New Roman', 'FontSize', 11.8, 'Color', C.black, 'Interpreter', 'tex', 'HorizontalAlignment', 'right');
        text(axL, 0.08, 1.18, '+{\itz}', 'FontName', 'Times New Roman', 'FontSize', 11.8, 'Color', C.black, 'Interpreter', 'tex');
        text(axL, -0.10, -0.21, '{\itz} = \lambda_{D}', 'FontName', 'Times New Roman', ...
            'FontSize', 11.0, 'Color', C.black, 'Interpreter', 'tex', 'HorizontalAlignment', 'right');

        % Mean electric (+z, orange) and neighbor repulsion (-y, red)
        makeArrow2D(axL, 0, 0, 0, 1.00, C.orange, 2.8, 0.15, 0.082);
        makeArrow2D(axL, 0, 0, -1.04, 0, C.red,   2.8, 0.15, 0.082);

        % Boxed non-overlapping decomposition callout in upper-right quadrant
        text(axL, 0.14, 0.86, tr(['平均静电力 {\bfF}_{E,mean}' newline '边界 +8.34, 离子云 ' SYM.minus '5.27' newline '(' SYM.times '10^{' SYM.minus '13} N)'], ...
                                 ['Mean electric {\bfF}_{E,mean}' newline 'boundary +8.34, cloud ' SYM.minus '5.27' newline '(' SYM.times '10^{' SYM.minus '13} N)']), ...
            'FontName', 'Times New Roman', 'FontSize', 10.5, 'Color', C.black, 'Interpreter', 'tex', ...
            'BackgroundColor', C.bg, 'EdgeColor', C.orange, 'LineWidth', 0.85, 'Margin', 3.0);

        text(axL, -0.82, 0.22, tr('邻离子斥力 {\bfF}_{pair}', 'Neighbor {\bfF}_{pair}'), ...
            'FontName', 'Times New Roman', 'FontSize', 11.2, 'Color', C.red, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'center', 'BackgroundColor', C.bg, 'Margin', 1.2);

        % Dynamic magnetic force (+y, blue)
        arrMagL = makeArrow2D(axL, 0, 0, 0.94, 0, C.blue, 2.8, 0.15, 0.082);
        lblMagL = text(axL, 0.56, 0.22, tr('磁力 {\bfF}_{B}', 'Magnetic {\bfF}_{B}'), ...
            'FontName', 'Times New Roman', 'FontSize', 11.2, 'Color', C.blue, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'center', 'BackgroundColor', C.bg, 'Margin', 1.2);
        lblMagZero = text(axL, 0.62, 0.22, tr('{\bfF}_{B} = 0 (法向)', '{\bfF}_{B} = 0 (normal)'), ...
            'FontName', 'Times New Roman', 'FontSize', 10.8, 'Color', C.black, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'center', 'BackgroundColor', C.bg, 'EdgeColor', C.black, 'LineWidth', 0.7, 'Margin', 2, 'Visible', 'off');

        plot(axL, 0, 0, 'o', 'MarkerSize', 8.0, 'MarkerFaceColor', C.black, 'MarkerEdgeColor', C.bg, 'LineWidth', 1.1);
        plot(axL, 1.22, 0, 'o', 'MarkerSize', 10.0, 'MarkerFaceColor', C.orange, 'MarkerEdgeColor', C.black, 'LineWidth', 0.9);
        text(axL, 1.22, 0, '+', 'FontName', 'Times New Roman', 'FontSize', 10.5, 'FontWeight', 'bold', ...
            'Color', C.black, 'HorizontalAlignment', 'center', 'VerticalAlignment', 'middle');
        text(axL, 1.12, -0.24, tr('+{\ite} 邻离子 ({\itr} = \lambda_{D})', '+{\ite} neighbor ({\itr} = \lambda_{D})'), ...
            'FontName', 'Times New Roman', 'FontSize', 10.5, 'Color', C.black, 'Interpreter', 'tex', 'HorizontalAlignment', 'center');

        % --- Panel (b): Shared log-scale magnitude comparison ---
        axR = axes(fig, 'Position', [0.540 0.255 0.425 0.500]);
        stylePRLAxes(axR, C);
        xMinR = 1e-18; xMaxR = 3.0e-10;
        ys = [3, 2, 1];
        fMagPeak = e * [electronSpeed, ions(1,4), ions(2,4)];

        for k = 1:3
            plot(axR, [xMinR xMaxR], [ys(k) ys(k)], '-', 'Color', C.grid, 'LineWidth', 0.9);
        end

        plot(axR, [FmeanLam FmeanLam], [0.42 3.85], ':', 'Color', C.orange, 'LineWidth', 1.2);
        plot(axR, [FpairLam FpairLam], [0.42 3.85], ':', 'Color', C.red,    'LineWidth', 1.2);
        hElecPts = plot(axR, repmat(FmeanLam, 1, 3), ys, 's', 'MarkerSize', 8.5, ...
            'MarkerFaceColor', C.orange, 'MarkerEdgeColor', C.black, 'LineWidth', 0.85);
        hPairPts = plot(axR, repmat(FpairLam, 1, 3), ys, 'd', 'MarkerSize', 9.0, ...
            'MarkerFaceColor', C.red, 'MarkerEdgeColor', C.black, 'LineWidth', 0.85);

        plot(axR, fMagPeak, ys, 'o', 'MarkerSize', 7.8, 'MarkerFaceColor', C.bg, ...
            'MarkerEdgeColor', C.navy, 'LineWidth', 1.2);
        hGapLines = gobjects(3, 1);
        for k = 1:3
            hGapLines(k) = plot(axR, [fMagPeak(k) FmeanLam], [ys(k) ys(k)], '-', 'Color', C.blue, 'LineWidth', 2.2);
        end
        hMagPts = plot(axR, fMagPeak, ys, 'o', 'MarkerSize', 9.0, ...
            'MarkerFaceColor', C.blue, 'MarkerEdgeColor', C.black, 'LineWidth', 0.85);

        % White-box black-framed electrostatic benchmarks cleanly separated at top
        text(axR, FmeanLam*0.70, 3.55, [sciTex(FmeanLam, 2, SYM.minus, SYM.times) ' N'], ...
            'FontName', 'Times New Roman', 'FontSize', 10.5, 'Color', C.orangeTxt, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'right', 'BackgroundColor', C.bg, 'EdgeColor', C.orange, 'LineWidth', 0.7, 'Margin', 2);
        text(axR, FpairLam*1.32, 3.55, [sciTex(FpairLam, 2, SYM.minus, SYM.times) ' N'], ...
            'FontName', 'Times New Roman', 'FontSize', 10.5, 'Color', C.red, 'Interpreter', 'tex', ...
            'HorizontalAlignment', 'left', 'BackgroundColor', C.bg, 'EdgeColor', C.red, 'LineWidth', 0.7, 'Margin', 2);

        hMagValLbl = gobjects(3, 1);
        for k = 1:3
            hMagValLbl(k) = text(axR, fMagPeak(k), ys(k)-0.32, '', 'FontName', 'Times New Roman', ...
                'FontSize', 10.2, 'Color', C.black, 'Interpreter', 'tex', ...
                'BackgroundColor', C.bg, 'Margin', 0.8);
        end

        set(axR, 'XScale', 'log', 'XLim', [xMinR xMaxR], 'YLim', [0.42 3.92], ...
            'XTick', 10.^(-18:2:-10), 'YTick', [1 2 3], ...
            'YTickLabel', {['Cl^{' SYM.minus '}'], 'Na^{+}', tr('1 eV 自由电子', '1 eV electron')});
        axR.XGrid = 'on'; axR.YGrid = 'off'; axR.XMinorGrid = 'off';
        xlabel(axR, tr('力的大小 |{\itF}| (N)', 'Force Magnitude |{\itF}| (N)'), 'FontSize', 12.5, 'Color', C.black, 'Interpreter', 'tex');
        title(axR, tr('(b) 同一对数标度下的三力大小', '(b) Three Forces on a Shared Log Scale'), ...
            'FontName', 'Times New Roman', 'FontSize', 13.2, 'FontWeight', 'normal', 'Color', C.black, 'Interpreter', 'tex');

        lg = legend(axR, [hMagPts, hElecPts, hPairPts], ...
            {tr('磁力 |{\itF}_{B}|', 'Magnetic |{\itF}_{B}|'), ...
             tr('平均静电力 |{\itF}_{E,mean}|', 'Mean electric |{\itF}_{E,mean}|'), ...
             tr('邻离子力 |{\itF}_{pair}|', 'Ion pair |{\itF}_{pair}|')}, ...
            'Orientation', 'horizontal', 'Color', C.bg, 'EdgeColor', C.black, 'LineWidth', 0.75, ...
            'FontName', 'Times New Roman', 'FontSize', 10.8, 'Interpreter', 'tex');
        lg.Position = [0.470 0.088 0.500 0.048];

        steps = 0:5:180;
        staticStep = 90;
        delayMs = 110;
        update = @setLocalAngle;

        function setLocalAngle(a)
            sa = sind(a);
            if sa > 1e-4
                updateArrow2D(arrMagL, 0, 0, 0.94*max(sa, 0.30), 0);
                set(lblMagL, 'Visible', 'on');
                set(lblMagZero, 'Visible', 'off');
            else
                updateArrow2D(arrMagL, 0, 0, 0, 0);
                set(lblMagL, 'Visible', 'off');
                set(lblMagZero, 'Visible', 'on');
            end

            cur = fMagPeak * sa;
            curPlot = cur; curPlot(curPlot < xMinR) = NaN;
            set(hMagPts, 'XData', curPlot);
            for j = 1:3
                if ~isnan(curPlot(j))
                    set(hGapLines(j), 'XData', [curPlot(j) FmeanLam], 'Visible', 'on');
                    % Clamp dynamic text away from left y-axis spine at small alpha!
                    if curPlot(j) < 2.2e-17
                        set(hMagValLbl(j), 'Position', [curPlot(j)*1.45, ys(j)-0.32, 0], ...
                            'HorizontalAlignment', 'left', ...
                            'String', sciTex(cur(j), 2, SYM.minus, SYM.times), 'Visible', 'on');
                    else
                        set(hMagValLbl(j), 'Position', [curPlot(j), ys(j)-0.32, 0], ...
                            'HorizontalAlignment', 'center', ...
                            'String', sciTex(cur(j), 2, SYM.minus, SYM.times), 'Visible', 'on');
                    end
                else
                    set(hGapLines(j), 'Visible', 'off');
                    set(hMagValLbl(j), 'Visible', 'off');
                end
            end

            state.String = fmtText( ...
                sprintf('{\\itB} = 1 T   |   \\alpha = %3.0f%s   |   |{\\itF}_{E,mean}| = 3.07 %s 10^{%s13} N   |   |{\\itF}_{pair}| = 2.35 %s 10^{%s12} N   |   Na^{+} |{\\itF}_{B}| = %s N', ...
                    a, SYM.deg, SYM.times, SYM.minus, SYM.times, SYM.minus, sciTex(fMagPeak(2)*sa, 2, SYM.minus, SYM.times)), ...
                sprintf('{\\itB} = 1 T   |   \\alpha = %3.0f%s   |   |{\\itF}_{E,mean}| = 3.07 %s 10^{%s13} N   |   |{\\itF}_{pair}| = 2.35 %s 10^{%s12} N   |   Na^{+} |{\\itF}_{B}| = %s N', ...
                    a, SYM.deg, SYM.times, SYM.minus, SYM.times, SYM.minus, sciTex(fMagPeak(2)*sa, 2, SYM.minus, SYM.times)), lang);
        end
    end

end

%% ========================================================================
%  HELPER UTILITIES: PRL Styling, Mixed Typography, Callouts, Lossless Export
% =========================================================================

function fig = initFigure(C)
fig = figure('Visible', 'off', 'Color', C.bg, 'InvertHardcopy', 'off', ...
    'Units', 'pixels', 'Position', [60 60 1080 560], ...
    'Renderer', 'painters', 'GraphicsSmoothing', 'on', ...
    'DefaultAxesFontName', 'Times New Roman', ...
    'DefaultAxesFontSize', 12.2, ...
    'DefaultAxesTickLabelInterpreter', 'tex', ...
    'DefaultTextFontName', 'Times New Roman', ...
    'DefaultTextInterpreter', 'tex', ...
    'DefaultLegendFontName', 'Times New Roman', ...
    'DefaultLegendInterpreter', 'tex');
fig.PaperPositionMode = 'auto';
end

function stylePRLAxes(ax, C)
% Classic PRL / Origin closed pure-black box with inward ticks and ultra-light major grid
set(ax, 'Color', C.bg, 'Box', 'on', 'Layer', 'bottom', ...
    'LineWidth', 1.2, 'TickDir', 'in', 'TickLength', [0.014 0.014], ...
    'XColor', C.black, 'YColor', C.black, 'ZColor', C.black, ...
    'GridColor', C.grid, 'GridAlpha', 1.0, 'GridLineStyle', '-', ...
    'MinorGridLineStyle', 'none', ...
    'FontName', 'Times New Roman', 'FontSize', 12.2, 'TickLabelInterpreter', 'tex');
hold(ax, 'on');
end

function addHeader(fig, C, titleStr)
annotation(fig, 'textbox', [0.045 0.905 0.915 0.075], ...
    'String', titleStr, 'EdgeColor', 'none', 'BackgroundColor', 'none', ...
    'FontName', 'Times New Roman', 'FontSize', 18.5, 'FontWeight', 'normal', ...
    'Interpreter', 'tex', 'Color', C.black, 'Margin', 0, ...
    'VerticalAlignment', 'middle', 'HorizontalAlignment', 'left');
annotation(fig, 'line', [0.045 0.960], [0.836 0.836], 'Color', C.black, 'LineWidth', 0.75);
end

function h = addStateLine(fig, C, initStr)
% Pure white background, pure black crisp typography (NO gray bar!)
h = annotation(fig, 'textbox', [0.045 0.846 0.915 0.052], ...
    'String', initStr, 'EdgeColor', 'none', 'BackgroundColor', 'none', ...
    'FontName', 'Times New Roman', 'FontSize', 12.2, 'FontWeight', 'normal', ...
    'Interpreter', 'tex', 'Color', C.black, 'Margin', 0, ...
    'VerticalAlignment', 'middle', 'HorizontalAlignment', 'left');
end

function addFooter(fig, C, footStr)
annotation(fig, 'textbox', [0.045 0.012 0.915 0.064], ...
    'String', footStr, 'EdgeColor', 'none', 'BackgroundColor', 'none', ...
    'FontName', 'Times New Roman', 'FontSize', 11.0, 'FontWeight', 'normal', ...
    'Interpreter', 'tex', 'Color', C.black, 'Margin', 0, ...
    'VerticalAlignment', 'middle', 'HorizontalAlignment', 'left');
end

function panelTitle(ax, x, y, str, C)
text(ax, x, y, str, 'FontName', 'Times New Roman', 'FontSize', 13.5, ...
    'FontWeight', 'normal', 'Color', C.black, 'Interpreter', 'tex', ...
    'HorizontalAlignment', 'left', 'VerticalAlignment', 'middle');
end

function drawLeaderCallout(ax, xTarget, yTarget, xBox, yBox, labelStr, C, hAlign)
% Clean straight black leader line from target point to a white-box black-framed callout
plot(ax, [xTarget xBox], [yTarget yBox], '-', 'Color', C.black, 'LineWidth', 0.85);
text(ax, xBox, yBox, labelStr, 'FontName', 'Times New Roman', 'FontSize', 11.2, ...
    'Color', C.black, 'Interpreter', 'tex', 'HorizontalAlignment', hAlign, ...
    'VerticalAlignment', 'middle', 'BackgroundColor', C.bg, ...
    'EdgeColor', C.black, 'LineWidth', 0.75, 'Margin', 3.0);
end

function drawLeaderCalloutLogY(ax, xTarget, yTarget, xBox, yBox, labelStr, C, hAlign)
plot(ax, [xTarget xBox], [yTarget yBox], '-', 'Color', C.black, 'LineWidth', 0.85);
text(ax, xBox, yBox, labelStr, 'FontName', 'Times New Roman', 'FontSize', 10.8, ...
    'Color', C.black, 'Interpreter', 'tex', 'HorizontalAlignment', hAlign, ...
    'VerticalAlignment', 'middle', 'BackgroundColor', C.bg, ...
    'EdgeColor', C.black, 'LineWidth', 0.75, 'Margin', 3.0);
end

function c = tint(col, alpha)
c = alpha * col + (1 - alpha) * [1 1 1];
end

function out = fmtText(zhStr, enStr, lang)
if lang == "en"
    out = enStr;
    return;
end
str = zhStr;
codes = double(str);
isCJK = (codes >= 12288 & codes <= 12351) | ... % CJK symbols & punctuation
        (codes >= 19968 & codes <= 40959) | ... % CJK unified ideographs
        (codes >= 65280 & codes <= 65519);      % Fullwidth punctuation
if ~any(isCJK)
    out = str;
    return;
end
parts = {};
n = numel(str);
i = 1;
while i <= n
    if isCJK(i)
        j = i;
        while j < n && isCJK(j+1), j = j + 1; end
        parts{end+1} = ['{\fontname{宋体}' str(i:j) '}']; %#ok<AGROW>
        i = j + 1;
    else
        j = i;
        while j < n && ~isCJK(j+1), j = j + 1; end
        parts{end+1} = str(i:j); %#ok<AGROW>
        i = j + 1;
    end
end
out = [parts{:}];
end

function s = sciTex(val, dec, minusChar, timesChar)
if val == 0 || isnan(val)
    s = '0';
    return;
end
sgn = '';
if val < 0
    sgn = minusChar;
    val = abs(val);
end
ex = floor(log10(val));
mant = val / 10^ex;
if abs(ex) <= 2 && val >= 0.01
    s = sprintf('%s%.*g', sgn, dec + 1, val);
else
    s = sprintf('%s%.*f %s 10^{%s}', sgn, dec, mant, timesChar, numMinus(ex, minusChar));
end
end

function s = numMinus(k, minusChar)
if k < 0
    s = [minusChar num2str(abs(k))];
else
    s = num2str(k);
end
end

function out = ternary(cond, a, b)
if cond, out = a; else, out = b; end
end

function h = makeArrow2D(ax, x0, y0, dx, dy, color, lw, headLen, headWid)
h.shaft   = plot(ax, [NaN NaN], [NaN NaN], '-', 'Color', color, 'LineWidth', lw);
h.head    = patch(ax, [NaN NaN NaN], [NaN NaN NaN], color, 'EdgeColor', 'none');
h.headLen = headLen;
h.headWid = headWid;
updateArrow2D(h, x0, y0, dx, dy);
end

function updateArrow2D(h, x0, y0, dx, dy)
L = hypot(dx, dy);
if L < 1e-6
    set([h.shaft h.head], 'Visible', 'off');
    return;
end
ux = dx / L; uy = dy / L;
px = -uy;    py = ux;
hl = min(h.headLen, 0.42 * L);
hw = h.headWid * (hl / h.headLen);
xTip = x0 + dx; yTip = y0 + dy;
xBase = xTip - hl * ux; yBase = yTip - hl * uy;
xStop = xTip - 0.85 * hl * ux; yStop = yTip - 0.85 * hl * uy;
set(h.shaft, 'XData', [x0 xStop], 'YData', [y0 yStop], 'Visible', 'on');
set(h.head,  'XData', [xTip, xBase + hw*px, xBase - hw*px], ...
             'YData', [yTip, yBase + hw*py, yBase - hw*py], 'Visible', 'on');
end

function saveAnimations(fig, webpFile, gifFile, update, steps, delayMs, pyExe, packScript)
% Render crisp 2x TrueColor PNG frames at -r200 -painters and pack into
% lossless 24-bit animated WebP + compatible adaptive GIF.
frameDir = tempname;
mkdir(frameDir);
cleanup = onCleanup(@() removeDirSafe(frameDir)); %#ok<NASGU>

for idx = 1:numel(steps)
    update(steps(idx));
    drawnow;
    framePath = fullfile(frameDir, sprintf('frame_%04d.png', idx));
    print(fig, framePath, '-dpng', '-r200', '-painters');
end

if isfile(pyExe) && isfile(packScript)
    cmd = sprintf('"%s" "%s" "%s" "%s" "%s" %d 650', ...
        pyExe, packScript, frameDir, webpFile, gifFile, round(delayMs));
    [status, msg] = system(cmd);
    if status ~= 0
        error('pack_animation failed: %s', msg);
    end
else
    % Fallback if Python packer unavailable: write compatible GIF directly
    saveGifFallback(frameDir, gifFile, numel(steps), delayMs / 1000);
end
end

function saveGifFallback(frameDir, gifFile, nFrames, baseDelay)
temporary = [tempname(fileparts(gifFile)) '.gif'];
cleanup = onCleanup(@() removeTemporary(temporary)); %#ok<NASGU>
for idx = 1:nFrames
    rgb = imread(fullfile(frameDir, sprintf('frame_%04d.png', idx)));
    [indexed, map] = rgb2ind(rgb, 256, 'nodither');
    map(double(indexed(1, 1)) + 1, :) = [1 1 1];
    d = baseDelay;
    if idx == 1 || idx == nFrames, d = 0.65; end
    if idx == 1
        imwrite(indexed, map, temporary, 'gif', 'LoopCount', Inf, 'DelayTime', d);
    else
        imwrite(indexed, map, temporary, 'gif', 'WriteMode', 'append', 'DelayTime', d);
    end
end
movefile(temporary, gifFile, 'f');
end

function removeDirSafe(d)
if isfolder(d), rmdir(d, 's'); end
end

function removeTemporary(file)
if isfile(file), delete(file); end
end

function closeIfValid(fig)
if isgraphics(fig), close(fig); end
end
