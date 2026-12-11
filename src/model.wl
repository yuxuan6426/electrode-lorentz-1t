root = DirectoryName[DirectoryName[$InputFileName]];
out = FileNameJoin[{root, "data"}];
If[!DirectoryQ[out], CreateDirectory[out]];
e = 1.602176634*10^-19;
k = 1.380649*10^-23;
m = 9.1093837139*10^-31;
temp = 298.15;
epsWater = 78.3*8.8541878128*10^-12;
lambda = Sqrt[epsWater*k*temp/(2 e^2 100 6.02214076*10^23)];
speeds = {0, 10^-3, 1, 100, Sqrt[2 e/m], 10^6};
rows = Reap[Do[
    b = {Sin[alpha Degree] Cos[phi Degree], Sin[alpha Degree] Sin[phi Degree], Cos[alpha Degree]};
    magnetic = s e Cross[{0, 0, incidence speed}, b];
    electric = s e ez;
    ratio = If[ez == 0, If[Norm[magnetic] == 0, "NaN", "Inf"], Norm[magnetic]/Abs[electric]];
    Sow[Join[{s, incidence, alpha, phi, N[speed], ez}, N[magnetic], {N[Norm[magnetic]], electric, ratio}]],
  {s, {-1, 1}}, {incidence, {-1, 1}}, {alpha, {0, 30, 45, 60, 90, 135, 180}},
  {phi, {0, 90, 180, 270}}, {speed, speeds}, {ez, {-10^6, 0, 10^5, 10^6, 10^7, 10^8}}]][[2, 1]];
headers = {"charge_e","incidence","alpha_deg","phi_deg","speed_m_s","Ez_V_m","FBx_N","FBy_N","FBz_N","FB_N","FEz_N","ratio"};
Export[FileNameJoin[{out, "wolfram_forces.csv"}], Prepend[rows, headers], "CSV"];

screen = Table[
  localField = .005/lambda Exp[-u];
  v = u+1;
  pair = e^2/(4 Pi epsWater lambda^2) Exp[-v] (1+v)/v^2;
  {u, u lambda, localField, e localField, v lambda, pair}, {u, 0., 8., .05}];
Export[FileNameJoin[{out, "wolfram_screening.csv"}], screen, "CSV"];

(* Signed gyrophase rotation from Rodrigues' formula integrated over time. *)
curve = Reap[Do[
  b = {Sin[alpha Degree], 0, Cos[alpha Degree]};
  par = ({0, 0, 1}.b) b;
  perp = {0, 0, 1}-par;
  delta = u par + Sin[u] perp - s (1-Cos[u]) Cross[b, perp];
  Sow[Join[{s, alpha, u}, N[delta]]],
  {s, {-1, 1}}, {alpha, {0, 45, 90}}, {u, N[Subdivide[0, 2 Pi, 300]]} ]][[2, 1]];
Export[FileNameJoin[{out, "wolfram_trajectory.csv"}], curve, "CSV"];

ions = Map[Function[item, With[{mu = e item[[2]]/(k temp)},
    {item[[1]], item[[2]], mu, Sqrt[k temp/(item[[3]] 1.66053906660*10^-27)], mu/(1+mu^2)}]],
    {{1,1.33*10^-9,22.98976928},{-1,2.03*10^-9,35.45}}];
Export[FileNameJoin[{out, "wolfram_ions.csv"}], ions, "CSV"];
Export[FileNameJoin[{out, "wolfram_runtime.txt"}], $Version, "Text"];
native = DirectoryName[out];
native = FileNameJoin[{native, "native"}];
If[!DirectoryQ[native], CreateDirectory[native]];
comparison = Plot[Sin[x Degree], {x, 0, 180}, PlotRange -> {0, 1.1},
  PlotStyle -> Directive[RGBColor[0.18, 0.31, 0.68], Thick], Frame -> True,
  FrameLabel -> {"Angle between velocity and field (deg)", "Normalized magnetic force"},
  BaseStyle -> {FontFamily -> "Times New Roman", FontSize -> 14}, ImageSize -> 640];
Export[FileNameJoin[{native, "wolfram-angle.svg"}], comparison, "SVG"];
