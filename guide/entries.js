window.ENTRIES = [
  {
    "id": "force",
    "title": "核对磁力分量的正负",
    "en": "Check magnetic force signs",
    "path": "src/science.py",
    "anchor": "signed = q*incidence*mag",
    "tags": [
      "磁力",
      "法线",
      "分量",
      "电荷",
      "force",
      "component"
    ],
    "evidence": [
      "图 2 的正弦因子来自 v × B。取 +e、沿 +z 方向速度 100 m/s，α=90°，φ=0°。",
      "The sine term in Fig. 2 follows from v × B. Set +e, 100 m/s along +z, α=90° and φ=0°."
    ],
    "request": [
      "从叉乘核对 Fx、Fy 和 Fz，并说明变换电荷后哪个分量变号。",
      "Derive Fx, Fy and Fz. Which component flips when the charge changes?"
    ],
    "expected": [
      "Fx=Fz=0，Fy≈+1.6022×10⁻¹⁷ N。换成 −e 后 Fy 变负。",
      "Fx=Fz=0. Fy is about +1.6022×10⁻¹⁷ N and becomes negative for −e."
    ],
    "url": "https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L57",
    "lookup": "python src/reuse.py show force",
    "command": "python src/reuse.py show force"
  },
  {
    "id": "table",
    "title": "对照两套受力表",
    "en": "Compare the two force tables",
    "path": "data/matlab_forces.csv",
    "anchor": "FBx_N,FBy_N,FBz_N,FB_N,FEz_N,ratio",
    "tags": [
      "MATLAB",
      "Wolfram",
      "csv",
      "对照",
      "电场",
      "单位"
    ],
    "evidence": [
      "检查两份 forces.csv 的 12 列。磁力单位 N，速度 m/s，场强 V/m。",
      "Inspect the 12 columns in both force tables. Units are N, m/s and V/m."
    ],
    "request": [
      "用标准库复算四类归档表，说明每类行数与零电场时的比值。",
      "Recompute the four archived tables, give row counts and explain the zero-field ratio."
    ],
    "expected": [
      "每个引擎 4,032 行受力、161 行屏蔽、1,806 行轨迹及 2 行离子记录。分母为零时按分子取 ∞ 或未定义。",
      "Each engine has 4,032 force, 161 screening, 1,806 trajectory and 2 ion records. A zero denominator gives infinity or an undefined ratio."
    ],
    "command": "python -S src/science.py",
    "url": "https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/data/matlab_forces.csv#L1",
    "lookup": "python src/reuse.py show table"
  },
  {
    "id": "debye",
    "title": "复核德拜长度",
    "en": "Check the Debye length",
    "path": "src/science.py",
    "anchor": "DEBYE = sqrt(",
    "tags": [
      "德拜",
      "屏蔽",
      "长度",
      "screening",
      "debye"
    ],
    "evidence": [
      "图 7（05-screening）使用 298.15 K 和 0.10 mol/L NaCl。屏蔽表中的距离采用米，汇总转换为纳米。",
      "Fig. 7 (05-screening) uses 298.15 K and 0.10 mol/L NaCl. Table distances in metres are reported in nanometres."
    ],
    "request": [
      "说明温度和浓度怎样进入德拜长度，核对单位换算。",
      "Trace temperature and concentration in the Debye length. Check the unit conversion."
    ],
    "expected": [
      "debye_nm 约为 0.960757。",
      "Expect debye_nm near 0.960757."
    ],
    "command": "python -S src/science.py",
    "url": "https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L13",
    "lookup": "python src/reuse.py show debye"
  },
  {
    "id": "motion",
    "title": "区分轨迹与溶液漂移",
    "en": "Distinguish trajectories and drift",
    "path": "src/science.py",
    "anchor": "def motion_scales():",
    "tags": [
      "轨迹",
      "离子",
      "漂移",
      "运动尺度",
      "drift",
      "screening",
      "ions"
    ],
    "evidence": [
      "图 3 与图 4 对应 06-free-trajectories 和 07-ion-drift。运动尺度表单列回旋半径、周期和漂移角。",
      "Figs. 3 and 4 correspond to 06-free-trajectories and 07-ion-drift. The motion table separates gyroradius, period and drift angle."
    ],
    "request": [
      "解释电子行的漂移角为何留空，核对两个离子在切向场的漂移角。",
      "Explain blank electron drift angles and check the two ion angles at 90°."
    ],
    "expected": [
      "motion_scales.csv 有 9 行。空白表示模型未给出该值。",
      "motion_scales.csv contains 9 records. A blank denotes a value outside the stated calculation."
    ],
    "url": "https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L96",
    "lookup": "python src/reuse.py show motion",
    "command": "python src/reuse.py show motion"
  },
  {
    "id": "zero-field",
    "title": "检查零电场的合力方向",
    "en": "Check tilt at zero electric field",
    "path": "atlas.js",
    "anchor": "Math.atan2(mag, Math.abs(fe))",
    "tags": [
      "法线",
      "角度",
      "电场",
      "tilt",
      "zero",
      "calculator"
    ],
    "evidence": [
      "合力与法线轴的夹角在 0° 至 90° 之间。",
      "The angle to the normal axis ranges from 0° to 90°."
    ],
    "request": [
      "令电场为零，对比有磁力与无磁力时显示的角度。",
      "Set the electric field to zero and compare results with and without magnetic force."
    ],
    "expected": [
      "非零切向磁力给出 90°，两力均为零时角度未定义。",
      "A nonzero transverse force gives 90°. No net force means no angle."
    ],
    "url": "https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/atlas.js#L79",
    "lookup": "python src/reuse.py show zero-field",
    "command": "python src/reuse.py show zero-field"
  }
];
