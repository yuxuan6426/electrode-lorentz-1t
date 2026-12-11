"""Structured bilingual content for the independent research report on 1 T
Lorentz and electrostatic forces at an electrode-electrolyte interface.

Shared single source of truth for report-zh-en.html, report-en.html,
report-zh-en.pdf, and report-en.pdf (with aligned narrative on index.html).
"""

META = {
    "zh-en": {
        "kicker": "Independent Study · 课题研究报告",
        "title": "1 T 可调磁场下电极–溶液界面荷电粒子的洛伦兹力与静电力对比研究",
        "short_title": "电极界面附近的磁力与静电力",
        "subtitle": "方向规律、运动轨迹改变机制与界面静电力（电极荷电及周围离子荷电）的定量对照",
        "abstract_label": "Abstract · 摘要",
        "abstract": (
            "针对电极–电解质溶液界面附近外加 1 T 可调方向磁场（垂直于电极表面、平行于电极表面及任意夹角）的物理场景，"
            "本文建立了包含法向入射一价荷电粒子（自由电子、一价阳离子 Na⁺ 与一价阴离子 Cl⁻）、电极双电层扩散平均场及周围离子屏蔽库仑作用的定量分析模型，"
            "并通过 MATLAB R2021b、Wolfram 15.0 与 Python 三方数值复核。结果表明："
            "（1）法向运动粒子在 1 T 磁场中受到的初始洛伦兹力大小为 |F_B| = e v B sin α = 1.602 × 10⁻¹⁹ v sin α N，恒沿电极切平面且垂直于磁场切向分量，"
            "法向磁场为零、切向磁场最大，电子与阴离子受力方向与阳离子相反；"
            "（2）磁力不做功、仅改变运动方向，在无碰撞极限下形成直线、螺旋线或微米级回旋圆（切向 1 T 下 1 eV 自由电子、Na⁺、Cl⁻ 回旋半径分别为 3.37、78.2 与 97.2 μm），"
            "而在 25 °C 水溶液强碰撞阻尼下仅引起 10⁻⁸ rad 量级的极微弱横向霍尔偏转（Na⁺ 与 Cl⁻ 偏转角分别约 2.97 × 10⁻⁶ ° 与 4.53 × 10⁻⁶ °）；"
            "（3）在 0.10 mol/L NaCl 扩散层典型位置 z = r = λ_D ≈ 0.961 nm 处，平均静电力（3.07 × 10⁻¹³ N，沿法向）与单个邻近离子屏蔽库仑力（2.35 × 10⁻¹² N，沿离子连线）"
            "较热运动离子的最大 1 T 磁力（4.24–5.26 × 10⁻¹⁷ N）高出 4–5 个数量级；仅对 1 eV 级高速自由电子（最大磁力 9.50 × 10⁻¹⁴ N），磁力才进入与双电层平均静电力可比拟的同一量级（约 31%）。"
        ),
        "question_label": "Research Question · 研究原题",
        "question": (
            "电极溶液界面附近，如果磁场强度是 1 T（方向可以调整：垂直于电极表面、平行于电极表面、与电极呈任意角度），"
            "它对垂直于电极运动的荷电粒子（电子或一价的阴离子、阳离子）的洛伦兹力多大？它将如何改变电子或离子的运动方向？"
            "与荷电粒子感受到的静电力（电极本身荷电，周围的离子荷电）相比，方向与力的大小如何？"
        ),
    },
    "en": {
        "kicker": "Independent Study · Research Report",
        "title": "Lorentz vs. Electrostatic Forces on Charged Particles Near an Electrode–Electrolyte Interface in a 1 T Tunable Magnetic Field",
        "short_title": "Magnetic and electric forces at an electrode",
        "subtitle": "Directional laws, trajectory deflection mechanisms, and quantitative comparison with electrode-induced and neighboring-ion electrostatic forces",
        "abstract_label": "Abstract",
        "abstract": (
            "This study analyzes a charged particle (a free electron, monovalent cation Na⁺, or monovalent anion Cl⁻) moving normal to an electrode–electrolyte interface "
            "under a uniform 1 T magnetic field of tunable orientation (normal, tangential, or oblique to the surface), cross-checked independently across MATLAB R2021b, Wolfram 15.0, and Python. "
            "Three quantitative conclusions emerge: "
            "(1) The initial magnetic Lorentz force has magnitude |F_B| = e v B sin α = 1.602 × 10⁻¹⁹ v sin α N, lies strictly within the electrode plane perpendicular to the tangential component of B, vanishes for a normal field, peaks for a tangential field, and acts in opposite directions for cations versus electrons/anions. "
            "(2) Because F_B does no work, it alters only the velocity direction—yielding a straight line, helix, or micron-scale cyclotron circle in the collisionless limit (gyroradii of 3.37, 78.2, and 97.2 μm for a 1 eV electron, Na⁺, and Cl⁻ at tangential 1 T)—while dense solvent collisions in 25 °C water suppress single-ion deflection to a Hall drift tilt of order 10⁻⁸ rad (2.97 × 10⁻⁶ ° for Na⁺ and 4.53 × 10⁻⁶ ° for Cl⁻). "
            "(3) At the benchmark diffuse-layer position z = r = λ_D ≈ 0.961 nm in 0.10 mol/L NaCl, the mean electric double-layer force (3.07 × 10⁻¹³ N, normal) and screened Coulomb force from one neighboring ion (2.35 × 10⁻¹² N, along the pair axis) exceed the maximum 1 T magnetic force on thermally moving ions (4.24–5.26 × 10⁻¹⁷ N) by 4–5 orders of magnitude; only for a fast 1 eV free electron (9.50 × 10⁻¹⁴ N) does the magnetic force become comparable to the mean diffuse-layer electric force (~31%)."
        ),
        "question_label": "Research Question",
        "question": (
            "Near an electrode–solution interface under a 1 T magnetic field of adjustable orientation (perpendicular, parallel, or at an arbitrary angle to the electrode surface), "
            "how large is the Lorentz force on a normally moving charged particle (an electron, monovalent cation, or monovalent anion)? "
            "How does it alter the particle's direction of motion? "
            "And how do its direction and magnitude compare with the electrostatic forces arising from the charged electrode and surrounding ions?"
        ),
    },
}


def key_findings_rows(zh):
    if zh:
        return [
            ["原题核心子问题", "定量结论与物理规律", "对应图示"],
            [
                "① 1 T 磁场下的洛伦兹力多大、方向如何？",
                "|F_B| = e v B sin α = 1.602 × 10⁻¹⁹ v sin α N；恒位于电极切平面内且垂直于 B 的切向投影。法向磁场 (α = 0°/180°) 为零，切向磁场 (α = 90°) 最大；电子/阴离子与阳离子受力反向。",
                "图 1、图 2",
            ],
            [
                "② 如何改变电子或离子的运动方向？",
                "无碰撞理想极限下按 α = 0° / 45° / 90° 分别作直线、螺旋线与圆周运动（r_c 约 3.37–97.2 μm），正负电荷旋向相反；真实水溶液中强碰撞将单离子偏转压制至 tan δ = μ B ~ 10⁻⁸（仅 10⁻⁶ 度量级），且 Na⁺ 与 Cl⁻ 法向反向迁移却同向侧偏。",
                "图 3、图 4",
            ],
            [
                "③ 与界面静电力（电极 + 周围离子）相比如何？",
                "典型双电层电场 (10⁵–10⁸ V/m) 与邻离子屏蔽库仑力处于 10⁻¹⁴–10⁻¹¹ N 量级。在 z = r = λ_D ≈ 0.961 nm 处，热运动离子磁力 (~10⁻¹⁷ N) 比平均静电力 (3.07 × 10⁻¹³ N) 和邻离子力 (2.35 × 10⁻¹² N) 小 4–5 个数量级；仅 1 eV 自由电子磁力 (9.50 × 10⁻¹⁴ N) 可与平均静电力比肩（约 31%）。",
                "图 5–图 8",
            ],
        ]
    return [
        ["Core Research Question", "Quantitative Answer & Mechanism", "Figures"],
        [
            "1. Magnitude & direction of the 1 T Lorentz force",
            "|F_B| = e v B sin α = 1.602 × 10⁻¹⁹ v sin α N, strictly in the electrode xy plane perpendicular to B_∥. Zero at α = 0°/180° (normal B), peak at α = 90° (tangential B); opposite sign for +e vs. −e.",
            "Figs. 1–2",
        ],
        [
            "2. How particle direction of motion changes",
            "Collisionless limit yields a line (0°), helix (45°), or circle (90°) with r_c = 3.37–97.2 μm and opposite chirality by charge sign. In 25 °C water, rapid collisions suppress single-ion drift deflection to tan δ = μ B ~ 10⁻⁸ (10⁻⁶ deg), deflecting both Na⁺ and Cl⁻ toward +y despite opposite normal drift.",
            "Figs. 3–4",
        ],
        [
            "3. Comparison with electrode & ionic electrostatic forces",
            "Typical double-layer (10⁵–10⁸ V/m) and neighbor-ion forces span 10⁻¹⁴–10⁻¹¹ N. At z = r = λ_D ≈ 0.961 nm, thermal-ion magnetic forces (~10⁻¹⁷ N) are 4–5 decades smaller than mean EDL (3.07 × 10⁻¹³ N) and pair forces (2.35 × 10⁻¹² N); only a 1 eV free electron (9.50 × 10⁻¹⁴ N) reaches ~31% of the mean EDL force.",
            "Figs. 5–8",
        ],
    ]


def orientation_rows(zh):
    if zh:
        return [
            ["磁场取向", "极角 α", "初始磁力大小 |F_B|", "初始磁力方向（v 沿 +z，φ = 0°）", "理想无碰撞轨迹"],
            ["垂直于电极表面（法向）", "0° 或 180°", "0", "无磁力作用", "沿法向匀速直线"],
            ["与电极呈任意斜角", "0° < α < 180°", "e v B sin α（45° 时为 0.707 e v B）", "+e 沿 +y；−e（电子/阴离子）沿 −y", "绕 B 轴作等螺距螺旋线"],
            ["平行于电极表面（切向）", "90°", "e v B（最大值）", "+e 沿 +y；−e（电子/阴离子）沿 −y（在电极面内与 B 正交）", "在垂直于 B 的平面内作回旋圆"],
        ]
    return [
        ["Field Orientation", "Polar Angle α", "Initial |F_B|", "Direction (v along +z, φ = 0°)", "Collisionless Trajectory"],
        ["Normal to electrode", "0° or 180°", "0", "Zero magnetic force", "Straight line along z"],
        ["Oblique angle", "0° < α < 180°", "e v B sin α (0.707 e v B at 45°)", "+e toward +y; −e (electron/anion) toward −y", "Helix winding around B"],
        ["Tangential to electrode", "90°", "e v B (maximum)", "+e toward +y; −e toward −y (in xy plane, ⊥ B)", "Cyclotron circle in plane ⊥ B"],
    ]


def motion_scale_rows(zh):
    if zh:
        return [
            ["粒子类型", "代表速度 v (m/s)", "切向 1 T 磁力 |F_B| (N)", "磁加速度 a_B (m/s²)", "回旋半径 r_c (μm)", "回旋周期 T_c", "水溶液漂移偏角 δ"],
            ["自由电子 (1 eV)", "5.93 × 10⁵", "9.50 × 10⁻¹⁴", "1.04 × 10¹⁷", "3.37", "35.7 ps", "—（非水合自由模型）"],
            ["Na⁺ (25 °C 热运动)", "328", "5.26 × 10⁻¹⁷", "1.38 × 10⁹", "78.2", "1.50 μs", "2.97 × 10⁻⁶ ° (tan δ = 5.18 × 10⁻⁸)"],
            ["Cl⁻ (25 °C 热运动)", "264", "4.24 × 10⁻¹⁷", "7.20 × 10⁸", "97.2", "2.31 μs", "4.53 × 10⁻⁶ ° (tan δ = 7.90 × 10⁻⁸)"],
        ]
    return [
        ["Species", "Speed v (m/s)", "Tangential 1 T |F_B| (N)", "Accel. a_B (m/s²)", "Gyroradius r_c (μm)", "Gyroperiod T_c", "Aqueous Drift Tilt δ"],
        ["Free electron (1 eV)", "5.93 × 10⁵", "9.50 × 10⁻¹⁴", "1.04 × 10¹⁷", "3.37", "35.7 ps", "— (free-particle idealization)"],
        ["Na⁺ (25 °C thermal)", "328", "5.26 × 10⁻¹⁷", "1.38 × 10⁹", "78.2", "1.50 μs", "2.97 × 10⁻⁶ ° (tan δ = 5.18 × 10⁻⁸)"],
        ["Cl⁻ (25 °C thermal)", "264", "4.24 × 10⁻¹⁷", "7.20 × 10⁸", "97.2", "2.31 μs", "4.53 × 10⁻⁶ ° (tan δ = 7.90 × 10⁻⁸)"],
    ]


def magnitude_rows(zh):
    if zh:
        return [
            ["代表工况", "输入条件", "力的大小 |F| (N)", "相对 1 MV/m 静电力比值 |F_B|/|F_E|"],
            ["低速离子漂移示例（磁力）", "v = 10⁻³ m/s，α = 90°", "1.60 × 10⁻²²", "1.00 × 10⁻⁹"],
            ["Na⁺ 单分量热运动（磁力）", "v = 328 m/s，α = 90°", "5.26 × 10⁻¹⁷", "3.28 × 10⁻⁴"],
            ["Cl⁻ 单分量热运动（磁力）", "v = 264 m/s，α = 90°", "4.24 × 10⁻¹⁷", "2.64 × 10⁻⁴"],
            ["1 eV 自由电子（磁力）", "v = 5.93 × 10⁵ m/s，α = 90°", "9.50 × 10⁻¹⁴", "0.593"],
            ["宏观静电场力（参考区间）", "E = 0.1 / 1 / 10 / 100 MV/m", "1.60 × 10⁻¹⁴ 至 1.60 × 10⁻¹¹", "—"],
        ]
    return [
        ["Representative Case", "Input", "|Force| (N)", "|F_B|/|F_E| at 1 MV/m"],
        ["Slow ionic drift (magnetic)", "v = 10⁻³ m/s, α = 90°", "1.60 × 10⁻²²", "1.00 × 10⁻⁹"],
        ["Na⁺ 1D thermal (magnetic)", "v = 328 m/s, α = 90°", "5.26 × 10⁻¹⁷", "3.28 × 10⁻⁴"],
        ["Cl⁻ 1D thermal (magnetic)", "v = 264 m/s, α = 90°", "4.24 × 10⁻¹⁷", "2.64 × 10⁻⁴"],
        ["1 eV free electron (magnetic)", "v = 5.93 × 10⁵ m/s, α = 90°", "9.50 × 10⁻¹⁴", "0.593"],
        ["Electrostatic field reference", "E = 0.1 / 1 / 10 / 100 MV/m", "1.60 × 10⁻¹⁴ to 1.60 × 10⁻¹¹", "—"],
    ]


def local_comparison_rows(zh):
    if zh:
        return [
            ["受试粒子", "切向 1 T 磁力 F_B (N)", "平均静电力 F_E,mean (N)", "邻近 +e 离子力 F_pair (N)", "|F_B| / |F_E,mean|", "|F_B| / |F_pair|"],
            ["Na⁺ (+e)", "+5.26 × 10⁻¹⁷ (沿 +y)", "+3.07 × 10⁻¹³ (沿 +z)*", "−2.35 × 10⁻¹² (沿 −y)", "1.72 × 10⁻⁴", "2.24 × 10⁻⁵"],
            ["Cl⁻ (−e)", "−4.24 × 10⁻¹⁷ (沿 −y)", "−3.07 × 10⁻¹³ (沿 −z)*", "+2.35 × 10⁻¹² (沿 +y)", "1.38 × 10⁻⁴", "1.80 × 10⁻⁵"],
            ["1 eV 自由电子 (−e)", "−9.50 × 10⁻¹⁴ (沿 −y)", "−3.07 × 10⁻¹³ (沿 −z)*", "+2.35 × 10⁻¹² (沿 +y)", "0.310", "4.05 × 10⁻²"],
        ]
    return [
        ["Test Species", "Tangential 1 T F_B (N)", "Mean EDL F_E,mean (N)", "+e Neighbor F_pair (N)", "|F_B| / |F_E,mean|", "|F_B| / |F_pair|"],
        ["Na⁺ (+e)", "+5.26 × 10⁻¹⁷ (+y)", "+3.07 × 10⁻¹³ (+z)*", "−2.35 × 10⁻¹² (−y)", "1.72 × 10⁻⁴", "2.24 × 10⁻⁵"],
        ["Cl⁻ (−e)", "−4.24 × 10⁻¹⁷ (−y)", "−3.07 × 10⁻¹³ (−z)*", "+2.35 × 10⁻¹² (+y)", "1.38 × 10⁻⁴", "1.80 × 10⁻⁵"],
        ["1 eV free electron (−e)", "−9.50 × 10⁻¹⁴ (−y)", "−3.07 × 10⁻¹³ (−z)*", "+2.35 × 10⁻¹² (+y)", "0.310", "4.05 × 10⁻²"],
    ]


# Structured research-report sections in true scientific narrative order
# (mapping all 8 PRL figures cleanly as Fig. 1 .. Fig. 8 without renaming files on disk)
SECTIONS = [
    {
        "id": "sec-1-model",
        "num": "1",
        "title_zh": "研究问题、物理模型与核心结论速览",
        "title_en": "Research Problem, Physical Model, and Key Findings",
        "page_break_pdf": False,
        "blocks": [
            {
                "type": "p",
                "zh": (
                    "在磁电化学与界面输运研究中，外加 1 T 级稳恒磁场能否直接偏转电极–溶液界面附近的单个电子或电解质离子，以及磁力与界面原有静电力孰轻孰重，"
                    "是判断磁场作用机制（单粒子轨道偏转 vs 宏观磁流体对流）的物理起点。为此，本文建立右手直角坐标系：令电极表面位于 xy 平面，+z 轴沿界面外法线指向电解质溶液。"
                    "荷电粒子（电荷量 q = ±e，其中 e = 1.602176634 × 10⁻¹⁹ C）以垂直于电极表面的初速度 v₀ = ±v ẑ 运动；"
                    "磁感应强度 B = 1 T，其相对 +z 轴的极角为 α ∈ [0°, 180°]，在电极平面内的投影相对 +x 轴的方位角为 φ ∈ [0°, 360°)，即 "
                    "B = B (sin α cos φ, sin α sin φ, cos α)。"
                ),
                "en": (
                    "Understanding whether a 1 T steady magnetic field directly deflects individual electrons or ions near an electrode–solution interface—"
                    "and how that force compares with intrinsic interfacial electrostatics—is foundational to separating single-particle dynamics from macroscopic magnetohydrodynamic effects. "
                    "We define a right-handed frame with the electrode surface in the xy plane and +z pointing into the electrolyte. "
                    "A monovalent particle (q = ±e, e = 1.602176634 × 10⁻¹⁹ C) moves normal to the surface with initial velocity v₀ = ±v ẑ, "
                    "while the uniform magnetic field B = 1 T has polar angle α ∈ [0°, 180°] from +z and in-plane azimuth φ ∈ [0°, 360°) from +x: "
                    "B = B (sin α cos φ, sin α sin φ, cos α)."
                ),
            },
            {
                "type": "equation",
                "zh": "F_B = q (v₀ × B) = q (±v) B sin α (−sin φ, cos φ, 0),    F_E = q E_total",
                "en": "F_B = q (v₀ × B) = q (±v) B sin α (−sin φ, cos φ, 0),    F_E = q E_total",
                "html": "<b><i>F</i></b><sub>B</sub> = <i>q</i> (<b><i>v</i></b><sub>0</sub> × <b><i>B</i></b>) = <i>q</i> (±<i>v</i>) <i>B</i> sin <i>α</i> (−sin <i>φ</i>, cos <i>φ</i>, 0), &nbsp;&nbsp;&nbsp; <b><i>F</i></b><sub>E</sub> = <i>q</i> <b><i>E</i></b><sub>total</sub>",
            },
            {
                "type": "p",
                "zh": (
                    "界面静电力按物理来源严格区分为两类：其一是由电极有效边界电荷与扩散离子云共同建立的宏观法向平均场 E_z(z)，"
                    "在 25 °C、0.10 mol/L NaCl 水溶液（ε_r = 78.3、扩散层起点电势 ψ_d = +5 mV）的线性 Debye–Hückel 近似下，德拜屏蔽长度 λ_D = √(ε k_B T / (2 e² n₀)) ≈ 0.961 nm，"
                    "平均电势呈 ψ(z) = ψ_d exp(−z/λ_D) 衰减；其二是由某一个指定邻近离子产生的局域屏蔽库仑作用 F_pair(r)，沿两离子连线指向，同号相斥、异号相吸。"
                    "下表先以总览形式直接回应原题三问，随后各节给出逐项推导与图谱证据。"
                ),
                "en": (
                    "Interfacial electrostatics are explicitly separated into two physical contributions: (i) the macroscopic normal mean field E_z(z) sustained by the electrode's effective diffuse-plane charge and counter-ion cloud—"
                    "modeled in 25 °C, 0.10 mol/L aqueous NaCl (ε_r = 78.3, ψ_d = +5 mV) with Debye length λ_D = √(ε k_B T / (2 e² n₀)) ≈ 0.961 nm and potential ψ(z) = ψ_d exp(−z/λ_D)—"
                    "and (ii) the local screened Coulomb force F_pair(r) from a specified neighboring ion acting along the inter-ion axis. "
                    "Table 1 summarizes the direct answers to all three questions before detailed derivations and figures follow."
                ),
            },
            {
                "type": "table",
                "caption_zh": "表 1  核心研究问题定量结论总览（B = 1 T，法向入射一价荷电粒子）",
                "caption_en": "Table 1. Summary of Quantitative Findings (B = 1 T, Normally Incident Monovalent Particles)",
                "fn": key_findings_rows,
                "col_widths": [125, 295, 65],
            },
        ],
    },
    {
        "id": "sec-2-lorentz",
        "num": "2",
        "title_zh": "1 T 可调方向磁场下的洛伦兹力：方向与大小规律",
        "title_en": "Lorentz Force in a 1 T Tunable Field: Direction and Magnitude",
        "page_break_pdf": True,
        "blocks": [
            {
                "type": "h3",
                "zh": "2.1 三维受力方向与磁场取向的各向异性",
                "en": "2.1 Three-Dimensional Force Geometry and Orientation Anisotropy",
            },
            {
                "type": "p",
                "zh": (
                    "因为粒子初速度严格沿电极法向（±z），叉乘 v₀ × B 自动滤去磁场的法向分量 B_z = B cos α，仅由平行于电极表面的切向分量 B_∥ = B sin α 贡献磁力。"
                    "因此，无论磁场与电极呈何种倾角 α，初始洛伦兹力恒平行于电极表面（F_B,z ≡ 0），且在 xy 平面内与 B_∥ 严格正交（图 1）。"
                    "当粒子朝向溶液运动（+z）且磁场位于 xz 平面（φ = 0°）时，一价阳离子（+e）所受初始磁力沿 +y 方向，电子与一价阴离子（−e）同属负电荷分支、受力沿 −y 方向。"
                    "若粒子改为朝向电极入射（−z）或把磁场反向，全部磁力矢量同步翻转 180°；而沿法向的平均静电力始终只沿 +z 或 −z 作用，与初始磁力在空间上正交。"
                ),
                "en": (
                    "Because the initial velocity is strictly normal to the electrode (±z), the cross product v₀ × B eliminates the normal field component B_z = B cos α and depends solely on the tangential component B_∥ = B sin α. "
                    "Consequently, for any polar tilt α, the initial Lorentz force lies purely within the electrode plane (F_B,z ≡ 0) perpendicular to B_∥ (Fig. 1). "
                    "For +z motion and φ = 0°, a monovalent cation (+e) experiences an initial force along +y, whereas an electron or monovalent anion (−e) experiences an equal and opposite force along −y. "
                    "Reversing either the incidence direction (−z) or B flips every magnetic-force arrow by 180°, while a purely normal mean electric force always acts along ±z—orthogonal to F_B."
                ),
            },
            {
                "type": "figure",
                "key": "01-directions",
                "fig_num": 1,
                "compact": False,
                "caption_zh": "图 1  法向初速度（+z）下电极–溶液界面三维受力几何、电极平面 xy 俯视正交关系与法向分量对照（B = 1 T，静态示出 α = 45°、φ = 0°；网页版为全角度连续扫描动图）。",
                "caption_en": "Fig. 1. 3D force geometry at the electrode–solution interface, top-down xy-plane orthogonality, and normal z-components for +z incidence at B = 1 T (static snapshot at α = 45°, φ = 0°; animated full sweep in web edition).",
            },
            {
                "type": "table",
                "caption_zh": "表 2  磁场取向（垂直、斜向、平行于电极）对初始磁力与无碰撞轨迹的影响",
                "caption_en": "Table 2. Effect of Field Orientation (Normal, Oblique, Tangential) on Initial Lorentz Force and Ideal Motion",
                "fn": orientation_rows,
                "col_widths": [95, 58, 102, 130, 100],
            },
            {
                "type": "h3",
                "zh": "2.2 磁力大小随夹角与粒子速度的定量标度",
                "en": "2.2 Quantitative Scaling with Field Angle and Particle Speed",
            },
            {
                "type": "p",
                "zh": (
                    "对电子与任意一价离子，电荷量绝对值均为元电荷 e = 1.602176634 × 10⁻¹⁹ C。在 B = 1 T 下，洛伦兹力模长满足正弦规律："
                ),
                "en": (
                    "For an electron or any monovalent ion, |q| = e = 1.602176634 × 10⁻¹⁹ C. At B = 1 T, the Lorentz force magnitude obeys a pure sine dependence on the angle θ between v and B:"
                ),
            },
            {
                "type": "equation",
                "zh": "|F_B| = e v B sin θ = (1.602176634 × 10⁻¹⁹) · v · sin θ  [N]    (v 以 m/s 计)",
                "en": "|F_B| = e v B sin θ = (1.602176634 × 10⁻¹⁹) · v · sin θ  [N]    (v in m/s)",
                "html": "|<i>F</i><sub>B</sub>| = <i>e v B</i> sin <i>θ</i> = (1.602176634 × 10<sup>−19</sup>) · <i>v</i> · sin <i>θ</i> &nbsp;[N] &nbsp;&nbsp;(<i>v</i> in m/s)",
            },
            {
                "type": "p",
                "zh": (
                    "如图 2(a) 所示，磁场垂直于电极表面（θ = 0° 或 180°）时磁力严格为零；斜向 45° 时达到最大值的 √2/2 ≈ 0.707 倍；"
                    "磁场平行于电极表面（θ = 90°）时取得最大值 e v B。图 2(b) 进一步在对数坐标下展示速度跨越 9 个数量级（10⁻³ 至 10⁶ m/s）时的绝对磁力："
                    "以 v = 100 m/s 为例，切向最大磁力为 1.602 × 10⁻¹⁷ N。必须强调，在相同速度与夹角下，电子、Na⁺ 与 Cl⁻ 所受磁力大小完全一致，"
                    "但因电子质量比 Na⁺ 轻约 4.2 × 10⁴ 倍，其磁加速度和曲率半径与离子存在显著量级分化。"
                ),
                "en": (
                    "As shown in Fig. 2(a), the force vanishes for a normal field (θ = 0° or 180°), equals √2/2 ≈ 0.707 of its peak at 45°, and reaches its maximum e v B for a tangential field (θ = 90°). "
                    "Fig. 2(b) plots the absolute magnitude across nine decades of speed (10⁻³ to 10⁶ m/s): at v = 100 m/s, the peak force is 1.602 × 10⁻¹⁷ N. "
                    "Notably, electrons, Na⁺, and Cl⁻ share the exact same force magnitude at equal speed and angle, yet their ~10⁴–10⁵ mass ratio creates drastically different accelerations and trajectory curvatures."
                ),
            },
            {
                "type": "figure",
                "key": "02-angle",
                "fig_num": 2,
                "compact": False,
                "caption_zh": "图 2  1 T 磁场中洛伦兹力大小随夹角 θ 的变化：（a）归一化正弦因子 sin θ；（b）四档代表速度（10⁻³ 至 10⁶ m/s）下的对数绝对磁力 |F_B|。",
                "caption_en": "Fig. 2. Angular dependence of the 1 T Lorentz force: (a) normalized factor sin θ; (b) absolute force |F_B| on a log scale across four speeds from 10⁻³ to 10⁶ m/s.",
            },
        ],
    },
    {
        "id": "sec-3-motion",
        "num": "3",
        "title_zh": "洛伦兹力如何改变电子与离子的运动方向",
        "title_en": "How the Lorentz Force Alters Electron and Ion Trajectories",
        "page_break_pdf": True,
        "blocks": [
            {
                "type": "h3",
                "zh": "3.1 理想无碰撞极限：直线、螺旋线与回旋圆",
                "en": "3.1 Collisionless Limit: Straight Line, Helix, and Cyclotron Circle",
            },
            {
                "type": "p",
                "zh": (
                    "因为磁力 F_B 始终垂直于瞬时速度 v，磁场对粒子不做功，粒子速率 |v| 与动能保持守恒，仅速度矢量绕磁场方向以回旋角频率 ω_c = e B / m 连续旋转。"
                    "将初速度分解为平行于 B 的分量 v_∥ = v₀ cos α（保持恒定）和垂直于 B 的分量 v_⊥ = v₀ sin α（作圆周旋转），在无电场、无碰撞的均匀 1 T 磁场中呈现三类典型轨迹（图 3）："
                    "法向磁场（α = 0°）下无偏转，粒子沿 +z 作直线运动；斜向磁场（α = 45°）下粒子一边沿 B 方向漂移、一边绕 B 旋转，形成螺旋线；"
                    "切向磁场（α = 90°）下粒子在垂直于 B 的平面内作半径 r_c = m v₀ / (e B) 的完整圆周回旋。正电荷（+e）与负电荷（−e）的回旋方向严格相反（图 3 中蓝红对称支）。"
                ),
                "en": (
                    "Because F_B is always perpendicular to the instantaneous velocity v, a static magnetic field performs zero work: particle speed |v| is conserved while the perpendicular velocity component v_⊥ = v₀ sin α rotates around B at the cyclotron frequency ω_c = e B / m, and the parallel component v_∥ = v₀ cos α remains constant. "
                    "In a uniform, collisionless, field-free (E = 0) 1 T region, three trajectory families emerge (Fig. 3): a straight line at α = 0°, a helix winding along B at α = 45°, and a closed cyclotron circle of radius r_c = m v₀ / (e B) at α = 90°, with opposite rotation sense for +e and −e."
                ),
            },
            {
                "type": "figure",
                "key": "06-free-trajectories",
                "fig_num": 3,
                "compact": False,
                "caption_zh": "图 3  均匀 1 T 磁场（E = 0、无碰撞）中一个回旋周期（0–2π）的自由粒子三维轨迹（坐标单位 v₀/ω_c）：（a）法向直线；（b）斜向 45° 螺旋线；（c）切向 90° 回旋圆。",
                "caption_en": "Fig. 3. Ideal collisionless 3D trajectories over one cyclotron period (0–2π, units of v₀/ω_c) in a uniform 1 T field: (a) normal line; (b) 45° helix; (c) 90° cyclotron circle.",
            },
            {
                "type": "table",
                "caption_zh": "表 3  三类代表荷电粒子在切向 1 T 磁场下的瞬时磁力、无碰撞回旋尺度与水溶液漂移偏角",
                "caption_en": "Table 3. Instantaneous Force, Collisionless Gyration Scales, and Aqueous Drift Tilt at Tangential 1 T",
                "fn": motion_scale_rows,
                "col_widths": [76, 56, 70, 62, 58, 56, 107],
            },
            {
                "type": "h3",
                "zh": "3.2 真实水溶液强碰撞环境：极微弱横向霍尔漂移",
                "en": "3.2 Dense Solvent Collisions in Water: Tiny Transverse Hall Drift",
            },
            {
                "type": "p",
                "zh": (
                    "在真实电解质水溶液中，水合离子与水分子的碰撞时间尺度约为 10⁻¹³ s，比表 3 中 1 T 下的离子回旋周期（1.50–2.31 μs）短 7 个数量级，"
                    "且回旋半径（78–97 μm）远大于双电层厚度（~1 nm）与分子平均自由程。因此，水溶液中的离子不可能完成完整的自由回旋，而应采用低场线性阻尼迁移率模型描述其平均运动。"
                    "令正迁移率 μ = e D / (k_B T)、电荷符号 s = q/e，对 25 °C 无限稀释扩散系数 D(Na⁺) = 1.33 × 10⁻⁹ m²/s、D(Cl⁻) = 2.03 × 10⁻⁹ m²/s，"
                    "当法向电场 E 沿 +z、切向磁场 B = 1 T 沿 +x 时，稳态平均漂移速度满足："
                ),
                "en": (
                    "In liquid water, ion–solvent momentum relaxation occurs on a ~10⁻¹³ s timescale—seven orders of magnitude shorter than the 1 T ionic gyroperiod (1.50–2.31 μs)—"
                    "while the free gyroradius (78–97 μm) vastly exceeds both the ~1 nm double layer and the molecular mean free path. "
                    "Consequently, aqueous ions never complete free cyclotron orbits; instead, their ensemble-averaged drift follows a linear low-field drag model with mobility μ = e D / (k_B T) and charge sign s = q/e. "
                    "Using limiting aqueous diffusivities D(Na⁺) = 1.33 × 10⁻⁹ m²/s and D(Cl⁻) = 2.03 × 10⁻⁹ m²/s with E along +z and B = 1 T along +x, the steady drift components are:"
                ),
            },
            {
                "type": "equation",
                "zh": "v_z = s μ E_z / [1 + (μ B)²],    v_y = μ² B E_z / [1 + (μ B)²],    tan δ = |v_y / v_z| = μ B",
                "en": "v_z = s μ E_z / [1 + (μ B)²],    v_y = μ² B E_z / [1 + (μ B)²],    tan δ = |v_y / v_z| = μ B",
                "html": "<i>v</i><sub>z</sub> = <i>s μ E</i><sub>z</sub> / [1 + (<i>μB</i>)<sup>2</sup>], &nbsp;&nbsp; <i>v</i><sub>y</sub> = <i>μ</i><sup>2</sup><i>B E</i><sub>z</sub> / [1 + (<i>μB</i>)<sup>2</sup>], &nbsp;&nbsp; tan <i>δ</i> = |<i>v</i><sub>y</sub> / <i>v</i><sub>z</sub>| = <i>μB</i>",
            },
            {
                "type": "p",
                "zh": (
                    "计算给出切向 1 T 下 Na⁺ 与 Cl⁻ 的无量纲霍尔参数 μ B 分别为 5.18 × 10⁻⁸ 与 7.90 × 10⁻⁸（偏转角 δ 仅为 2.97 × 10⁻⁶ ° 与 4.53 × 10⁻⁶ °），"
                    "法向有效迁移率的磁场衰减项 (μ B)² ~ 10⁻¹⁵ 可完全忽略。值得注意的方向特征是（图 4）："
                    "虽然 Na⁺ 与 Cl⁻ 在电场下沿法向反向迁移（分别朝向 +z 与 −z），但由于 q 与 v_z 同时反号，q (v_z ẑ × B x̂) 对二者均指向 +y，"
                    "从而使正负离子产生同向的极微弱横向漂移。"
                ),
                "en": (
                    "At B = 1 T, the dimensionless Hall parameter μ B evaluates to 5.18 × 10⁻⁸ for Na⁺ and 7.90 × 10⁻⁸ for Cl⁻ (deflection angles of just 2.97 × 10⁻⁶ ° and 4.53 × 10⁻⁶ °), "
                    "and the normal mobility suppression (μ B)² ~ 10⁻¹⁵ is negligible. A striking directional feature appears in Fig. 4: "
                    "although Na⁺ and Cl⁻ migrate in opposite normal directions (+z vs. −z), the double sign reversal in q and v_z causes q (v_z ẑ × B x̂) to point toward +y for both species, yielding co-directional transverse Hall drift."
                ),
            },
            {
                "type": "figure",
                "key": "07-ion-drift",
                "fig_num": 4,
                "compact": False,
                "caption_zh": "图 4  25 °C 水溶液中 Na⁺ 与 Cl⁻ 在 E ∥ +z、B = 1 T ∥ +x 下的低场稳态平均漂移：（a）横向位移放大 10⁸ 倍后的轨迹方向；（b）霍尔偏转角 tan δ 定量对照。",
                "caption_en": "Fig. 4. Low-field steady-state ionic drift in 25 °C water (E ∥ +z, B = 1 T ∥ +x): (a) drift paths with transverse displacement magnified by 10⁸; (b) quantitative Hall deflection tan δ.",
            },
        ],
    },
    {
        "id": "sec-4-comparison",
        "num": "4",
        "title_zh": "与界面静电力（电极荷电与周围离子荷电）的方向及大小对比",
        "title_en": "Comparison with Interfacial Electrostatic Forces (Electrode and Surrounding Ions)",
        "page_break_pdf": True,
        "blocks": [
            {
                "type": "h3",
                "zh": "4.1 磁力与局部静电力的竞争相图及等力临界条件",
                "en": "4.1 Competition Regime Map and Force-Equality Criterion",
            },
            {
                "type": "p",
                "zh": (
                    "记荷电粒子所处位置的局部总静电场为 E，则静电力大小为 |F_E| = e |E|，磁力与静电力之比为 |F_B| / |F_E| = v B sin θ / |E|。"
                    "当电场纯粹沿法向且两力均非零时，合力相对静电力方向的偏角为 arctan(|F_B| / |F_E|)。"
                    "两力相等的临界条件为 v_⊥ = v sin θ = |E| / B。在 B = 1 T 下，这对应极其直观的数值判据：速度（m/s）须在数值上等于场强（V/m）。"
                    "如图 5 相图所示，电极–溶液界面典型双电层电场位于 10⁵–10⁸ V/m 区间，对应等力临界法向速度高达 10⁵–10⁸ m/s。"
                    "室温下水合离子的热速度仅 ~300 m/s，深处静电力主导区（|F_B| / |F_E| ≪ 1）；只有动能达 eV 量级的高速自由电子（~5.9 × 10⁵ m/s）才可逼近等力边界。"
                ),
                "en": (
                    "For a local total electric field E, the electrostatic force is |F_E| = e |E|, giving a force ratio |F_B| / |F_E| = v B sin θ / |E| and—for a purely normal electric field—a net-force tilt of arctan(|F_B| / |F_E|). "
                    "Equality requires v_⊥ = v sin θ = |E| / B; at B = 1 T, the required normal speed in m/s numerically equals the electric field in V/m. "
                    "In the phase map of Fig. 5, typical double-layer fields (10⁵–10⁸ V/m) demand speeds of 10⁵–10⁸ m/s for parity. "
                    "Thermally moving ions (~300 m/s) lie deep in the electric-dominated regime, whereas a 1 eV free electron (~5.9 × 10⁵ m/s) approaches the lower edge of the interfacial-field band."
                ),
            },
            {
                "type": "figure",
                "key": "03-force-ratio",
                "fig_num": 5,
                "compact": True,
                "caption_zh": "图 5  1 T 磁场下洛伦兹力与局部静电力的竞争相图（等力边界 |E| = v B sin α），标注典型界面双电层场强下限（10⁵ V/m）、Na⁺ 热速度与 1 eV 自由电子特征速度。",
                "caption_en": "Fig. 5. Regime map comparing 1 T Lorentz force and local electrostatic force across speed v and field |E|, marking typical double-layer fields (≥ 10⁵ V/m), Na⁺ thermal speed, and 1 eV electron speed.",
            },
            {
                "type": "h3",
                "zh": "4.2 跨 14 个数量级的代表力值横评",
                "en": "4.2 Representative Force Magnitudes Across 14 Orders of Magnitude",
            },
            {
                "type": "p",
                "zh": (
                    "为直观把握绝对力值差异，图 6 与表 4 汇总了四档代表性粒子运动（缓慢漂移 10⁻³ m/s、25 °C 下 Na⁺ 与 Cl⁻ 的单分量热均方根速度 √(k_B T / m) 约 328 与 264 m/s、"
                    "以及 1 eV 自由电子 5.93 × 10⁵ m/s）的切向 1 T 磁力，与四档界面电场（0.1、1、10、100 MV/m）静电力在同一对数轴上的分布。"
                    "可见离子稳态漂移磁力微弱至 10⁻²² N，热运动瞬时磁力为 4–5 × 10⁻¹⁷ N，较 1 MV/m 静电力（1.60 × 10⁻¹³ N）低约 3,000–4,000 倍；"
                    "而 1 eV 自由电子瞬时磁力达 9.50 × 10⁻¹⁴ N，达到 1 MV/m 静电力的 59.3%。"
                ),
                "en": (
                    "Fig. 6 and Table 4 place four tangential 1 T magnetic cases—slow drift (10⁻³ m/s), 25 °C one-component thermal rms speeds √(k_B T / m) for Na⁺ (328 m/s) and Cl⁻ (264 m/s), "
                    "and a 1 eV free electron (5.93 × 10⁵ m/s)—directly alongside electrostatic forces from 0.1 to 100 MV/m. "
                    "Thermal-ion magnetic forces (4–5 × 10⁻¹⁷ N) sit ~3,000–4,000× below a 1 MV/m electric force (1.60 × 10⁻¹³ N), whereas a 1 eV free electron reaches 9.50 × 10⁻¹⁴ N (59.3% of 1 MV/m)."
                ),
            },
            {
                "type": "figure",
                "key": "04-magnitudes",
                "fig_num": 6,
                "compact": True,
                "caption_zh": "图 6  不同速度下的 1 T 磁力与典型界面电场静电力的数量级分布（空心圆标注 α = 90° 磁力峰值参考）。",
                "caption_en": "Fig. 6. Representative 1 T magnetic forces versus electrostatic forces across 14 orders of magnitude (open circles indicate α = 90° magnetic peaks).",
            },
            {
                "type": "table",
                "caption_zh": "表 4  不同粒子运动状态（α = 90°、B = 1 T）与典型界面电场的受力大小对照",
                "caption_en": "Table 4. Representative Force Magnitudes (α = 90°, B = 1 T) and Ratios to a 1 MV/m Field",
                "fn": magnitude_rows,
                "col_widths": [128, 128, 122, 107],
            },
            {
                "type": "h3",
                "zh": "4.3 电极荷电产生的双电层平均场与周围离子屏蔽库仑力",
                "en": "4.3 Mean Double-Layer Field vs. Screened Neighboring-Ion Force",
            },
            {
                "type": "p",
                "zh": (
                    "原题明确要求同时考察“电极本身荷电”与“周围的离子荷电”两类静电来源。在连续介质双电层理论中，二者的空间角色需要严格区分："
                    "（1）电极表面的有效边界电荷决定扩散层起点的边界电场 E_z(0) = ψ_d / λ_D，而扩散层内周围反离子云的净空间电荷密度 ρ_ion(z) 通过高斯定律 dE_z/dz = ρ_ion/ε "
                    "逐层屏蔽该边界场，两者共同合成沿法向指数衰减的宏观平均静电力 |F_mean(z)| = e (ψ_d / λ_D) exp(−z / λ_D)（图 7a）。"
                    "在 0.10 mol/L NaCl、ψ_d = +5 mV 算例中，扩散层起点 z = 0 处 E_z ≈ 5.20 MV/m、|F_mean(0)| ≈ 8.34 × 10⁻¹³ N，衰减至 z = λ_D ≈ 0.961 nm 处仍达 3.07 × 10⁻¹³ N。"
                    "（2）若考察某一个具体的近邻离散离子（位于距受试粒子距离 r 处）造成的局域涨落作用，则需采用介电连续体中的屏蔽库仑力模型（图 7b）："
                ),
                "en": (
                    "Addressing both electrode charge and surrounding ionic charge requires distinguishing their roles cleanly in continuum electrostatics: "
                    "(1) The electrode's effective diffuse-plane charge sets the boundary field E_z(0) = ψ_d / λ_D, which the diffuse counter-ion cloud screens via dE_z/dz = ρ_ion/ε to yield the exponentially decaying normal mean force |F_mean(z)| = e (ψ_d / λ_D) exp(−z / λ_D) (Fig. 7a). "
                    "For 0.10 mol/L NaCl with ψ_d = +5 mV, E_z(0) ≈ 5.20 MV/m gives |F_mean(0)| ≈ 8.34 × 10⁻¹³ N, remaining 3.07 × 10⁻¹³ N at z = λ_D ≈ 0.961 nm. "
                    "(2) The local discrete interaction with one specified neighboring ion at separation r follows the screened Coulomb law along the pair axis (Fig. 7b):"
                ),
            },
            {
                "type": "equation",
                "zh": "|F_pair(r)| = [ e² / (4 π ε r²) ] · (1 + r / λ_D) · exp(−r / λ_D)",
                "en": "|F_pair(r)| = [ e² / (4 π ε r²) ] · (1 + r / λ_D) · exp(−r / λ_D)",
                "html": "|<i>F</i><sub>pair</sub>(<i>r</i>)| = [ <i>e</i><sup>2</sup> / (4<i>π ε r</i><sup>2</sup>) ] · (1 + <i>r</i> / <i>λ</i><sub>D</sub>) · exp(−<i>r</i> / <i>λ</i><sub>D</sub>)",
            },
            {
                "type": "p",
                "zh": (
                    "在典型离子间距 r = λ_D ≈ 0.961 nm 处，单个邻近离子的屏蔽库仑力高达 2.35 × 10⁻¹² N，不仅在方向上可具有任意切向分量（沿两离子连线，同号相斥、异号相吸），"
                    "其瞬时局域量级亦超过温和扩散层电势（+5 mV）下的平均法向场力。计算总瞬时力时，两类静电力应在同一微观或平均场统计框架下处理，避免重复计入同一离子的平均场贡献。"
                ),
                "en": (
                    "At r = λ_D ≈ 0.961 nm, this screened pair force reaches 2.35 × 10⁻¹² N—acting along the inter-ion vector (with arbitrary in-plane components, repelling like charges and attracting unlike charges) and exceeding the modest +5 mV mean field locally. "
                    "When evaluating total forces, mean-field and discrete-ion contributions must be treated consistently to avoid double-counting the same neighbor."
                ),
            },
            {
                "type": "figure",
                "key": "05-screening",
                "fig_num": 7,
                "compact": False,
                "caption_zh": "图 7  25 °C、0.10 mol/L NaCl 水溶液中的界面静电力空间衰减：（a）扩散层平均静电力 |F_mean(z)|（ψ_d = +5 mV）；（b）指定邻近离子屏蔽库仑力 |F_pair(r)| 与同号相斥/异号相吸方向示意。",
                "caption_en": "Fig. 7. Spatial decay of interfacial electrostatics in 25 °C, 0.10 mol/L aqueous NaCl: (a) diffuse-layer mean force |F_mean(z)| (ψ_d = +5 mV); (b) screened pair force |F_pair(r)| with repulsion/attraction inset.",
            },
            {
                "type": "h3",
                "zh": "4.4 同一界面位置（z = r = λ_D）的三力方向与量级终极对照",
                "en": "4.4 Same-Point Comparison of All Three Forces at z = r = λ_D",
            },
            {
                "type": "p",
                "zh": (
                    "为将磁场与两类静电力的方向和大小纳入同一空间基准直接对照，图 8 与表 5 固定受试粒子位于 z = λ_D ≈ 0.961 nm、一个 +e 邻近离子位于同高度 +y 方向间距 r = λ_D 处，"
                    "取粒子初速度沿 +z、1 T 磁场位于 xz 平面（φ = 0°）。以 Na⁺ 为例：平均静电力沿 +z 为 +3.07 × 10⁻¹³ N（可精确分解为扩散层边界场贡献 +8.34 × 10⁻¹³ N 与扩散离子云屏蔽贡献 −5.27 × 10⁻¹³ N），"
                    "邻离子排斥力沿 −y 为 −2.35 × 10⁻¹² N，而切向 1 T 磁力沿 +y 仅为 +5.26 × 10⁻¹⁷ N——恰与邻离子斥力反向且低 4.5 × 10⁴ 倍。"
                    "若受试粒子换为 Cl⁻ 或 1 eV 自由电子，三支力矢量全部反向；若仅将邻离子换成 −e，则只有邻离子力由斥力翻转为引力。在同一对数标度下（图 8b），"
                    "水合离子的磁力与界面静电力之间横亘着 4–5 个数量级的鸿沟，而 1 eV 自由电子的切向磁力（9.50 × 10⁻¹⁴ N）已达平均静电力的 31.0%。"
                ),
                "en": (
                    "To compare directions and magnitudes on one unified footing, Fig. 8 and Table 5 place the test particle at z = λ_D ≈ 0.961 nm with a +e neighbor at +λ_D along y, initial velocity along +z, and B = 1 T in the xz plane (φ = 0°). "
                    "For Na⁺, the mean diffuse-layer force is +3.07 × 10⁻¹³ N along +z (decomposed into +8.34 × 10⁻¹³ N from the diffuse-plane boundary and −5.27 × 10⁻¹³ N from the counter-ion cloud), "
                    "the neighbor repulsion is −2.35 × 10⁻¹² N along −y, and the maximum tangential magnetic force is only +5.26 × 10⁻¹⁷ N along +y—smaller by ~4.5 × 10⁴. "
                    "For Cl⁻ or a 1 eV free electron, all three force vectors invert; replacing the neighbor with −e reverses only the pair force. "
                    "On the shared log scale of Fig. 8(b), a 4–5 decade gap separates thermal-ion magnetic forces from interfacial electrostatics, whereas a 1 eV free electron reaches 31.0% of the mean electric force."
                ),
            },
            {
                "type": "figure",
                "key": "08-local-comparison",
                "fig_num": 8,
                "compact": True,
                "caption_zh": "图 8  同一基准点（z = r = λ_D = 0.961 nm，+e 邻离子位于 +y，v 沿 +z，B 位于 xz 面）处的三力对照：（a）Na⁺ 在 yz 平面内的方向与平均场分解；（b）三类粒子在同一对数标度下的力值对照。",
                "caption_en": "Fig. 8. Same-point comparison at z = r = λ_D = 0.961 nm (+e neighbor at +y, v along +z, B in xz): (a) yz-plane directions and mean-field decomposition for Na⁺; (b) three forces on a shared log scale.",
            },
            {
                "type": "table",
                "caption_zh": "表 5  同一位置（z = r = λ_D ≈ 0.961 nm，α = 90°、φ = 0°、+e 邻离子位于 +y）三力定量对照表",
                "caption_en": "Table 5. Same-Point Force Comparison at z = r = λ_D ≈ 0.961 nm (α = 90°, φ = 0°, +e Neighbor at +y)",
                "fn": local_comparison_rows,
                "col_widths": [82, 92, 92, 92, 64, 63],
                "footnote_zh": "* 注：平均静电力 F_E,mean 为扩散层边界电荷场（±8.34 × 10⁻¹³ N）与扩散离子云屏蔽场（∓5.27 × 10⁻¹³ N）的矢量和；更换邻离子符号仅使 F_pair 反向。",
                "footnote_en": "* Note: F_E,mean is the vector sum of the diffuse-plane boundary contribution (±8.34 × 10⁻¹³ N) and diffuse counter-ion cloud contribution (∓5.27 × 10⁻¹³ N); reversing neighbor charge flips F_pair only.",
            },
        ],
    },
    {
        "id": "sec-5-conclusions",
        "num": "5",
        "title_zh": "主要研究结论、模型边界与数值复核",
        "title_en": "Conclusions, Model Boundaries, and Numerical Verification",
        "page_break_pdf": True,
        "blocks": [
            {
                "type": "h3",
                "zh": "5.1 核心研究结论",
                "en": "5.1 Principal Conclusions",
            },
            {
                "type": "bullets",
                "zh": [
                    "洛伦兹力大小与取向规律：对垂直于电极运动的电子或一价离子，1 T 磁场产生的初始洛伦兹力为 |F_B| = 1.602 × 10⁻¹⁹ v sin α N，恒平行于电极表面且垂直于磁场切向分量；法向磁场为零、切向磁场最大，正负电荷受力反向。",
                    "运动方向改变机制：无碰撞极限下按磁场倾角分别给出直线、螺旋线与微米级回旋圆（3.37–97.2 μm）；但在真实水溶液密集分子碰撞下，单离子仅出现 tan δ = μ B ~ 10⁻⁸ 的极微弱侧向霍尔偏转，正负离子沿法向反向迁移却朝同一切向偏斜。",
                    "与界面静电力的量级悬殊：电极双电层平均静电力与邻近离子屏蔽库仑力（10⁻¹³–10⁻¹² N）远超水合热运动离子的 1 T 磁力（~10⁻¹⁷ N）达 4–5 个数量级；在单粒子尺度上，界面静电力占据绝对主导，唯有 eV 级高速自由电子的磁力（~10⁻¹³ N）可与温和扩散层平均静电力相匹敌。",
                ],
                "en": [
                    "Lorentz force magnitude and orientation: For a normally moving electron or monovalent ion at 1 T, |F_B| = 1.602 × 10⁻¹⁹ v sin α N, strictly in the electrode plane perpendicular to B_∥—zero for normal B, maximum for tangential B, and opposite in sign for +e versus −e.",
                    "Trajectory deflection regimes: Collisionless dynamics yield straight lines, helices, or micron-scale circles (3.37–97.2 μm), whereas dense collisions in aqueous solution suppress single-ion drift deflection to tan δ = μ B ~ 10⁻⁸ with co-directional transverse tilt for cations and anions.",
                    "Dominance of interfacial electrostatics: Double-layer mean forces and screened neighbor-ion forces (10⁻¹³–10⁻¹² N) exceed 1 T thermal-ion magnetic forces (~10⁻¹⁷ N) by 4–5 orders of magnitude; only eV-scale free electrons (~10⁻¹³ N) experience magnetic forces comparable to moderate diffuse-layer electric fields.",
                ],
            },
            {
                "type": "h3",
                "zh": "5.2 物理模型适用边界与实验推论",
                "en": "5.2 Physical Boundaries and Experimental Implications",
            },
            {
                "type": "p",
                "zh": (
                    "上述定量结果基于若干明确边界：第一，扩散层采用线性化 Debye–Hückel 连续介质近似（ψ_d = +5 mV），省略了紧密 Stern 层、溶剂偶极取向饱和及高电位非线性增强，"
                    "实际高过电位电极紧密层内局部电场可达 10⁸–10⁹ V/m，静电力相对磁力的优势将进一步扩大；第二，1 eV 自由电子示例刻画的是理想自由电荷瞬时受力，"
                    "普通水溶液电极界面的电荷转移涉及量子隧穿与水合电子局域态，需专门量子电化学模型；第三，单粒子水平上 1 T 磁场对单个水合离子轨道偏转微乎其微，"
                    "这恰说明实验中常观测到的磁场对电沉积或极限电流的显著影响，主要源自高电流密度下宏观洛伦兹体积力 J × B 驱动的磁流体（MHD）对流传质，而非单离子轨道的直接弯曲。"
                ),
                "en": (
                    "Three scope boundaries merit explicit note. First, the continuum diffuse-layer model (ψ_d = +5 mV) omits the compact Stern layer, dielectric saturation, and high-overpotential nonlinearity; real compact-layer fields (10⁸–10⁹ V/m) make electrostatics even more dominant. "
                    "Second, the 1 eV free-electron benchmark represents an idealized free particle, whereas aqueous interfacial electron transfer involves quantum tunneling and solvated states. "
                    "Third, the tiny single-ion deflection (10⁻⁸ rad) confirms why experimentally observed 1 T magnetoelectrochemical effects stem primarily from macroscopic magnetohydrodynamic (MHD) convection driven by the collective body force J × B rather than direct curving of individual ionic trajectories."
                ),
            },
            {
                "type": "h3",
                "zh": "5.3 双引擎交叉数值复核口径",
                "en": "5.3 Cross-Engine Numerical Verification",
            },
            {
                "type": "p",
                "zh": (
                    "本文全部数据均由 MATLAB R2021b 与 Wolfram 15.0 独立计算生成，并由 Python 标准库脚本（src/science.py）逐行复核一致（相对容差 ≤ 2 × 10⁻⁹），"
                    "涵盖 4,032 组力场扫描工况（matlab_forces.csv / wolfram_forces.csv）、161 组双电层与屏蔽对力曲线点、1,806 组三维轨迹采样点、222 组同点三力对照工况（local_force_comparison.csv）及 9 组回旋尺度参数（motion_scales.csv）。"
                ),
                "en": (
                    "Every tabulated and plotted quantity was computed independently in MATLAB R2021b and Wolfram 15.0 and cross-verified by a standard-library Python checker (src/science.py, relative tolerance ≤ 2 × 10⁻⁹) across "
                    "4,032 force-sweep rows, 161 screening points, 1,806 3D trajectory samples, 222 same-point comparison rows (local_force_comparison.csv), and 9 gyration-scale rows (motion_scales.csv)."
                ),
            },
        ],
    },
]

SOURCES = [
    (
        "OpenStax, University Physics Volume 2, Section 11.3: Motion of a Charged Particle in a Magnetic Field",
        "https://openstax.org/books/university-physics-volume-2/pages/11-3-motion-of-a-charged-particle-in-a-magnetic-field",
    ),
    (
        "OpenStax, University Physics Volume 2, Section 5.3: Coulomb's Law",
        "https://openstax.org/books/university-physics-volume-2/pages/5-3-coulombs-law",
    ),
    (
        "J. N. Israelachvili, Intermolecular and Surface Forces, 3rd ed., Chapter 14: Electrostatic Forces between Surfaces in Liquids",
        "https://doi.org/10.1016/C2011-0-05119-0",
    ),
    (
        "A. J. Bard & L. R. Faulkner, Electrochemical Methods: Fundamentals and Applications, 2nd ed., Chapter 13: Double-Layer Structure",
        "https://www.wiley.com/en-us/Electrochemical+Methods%3A+Fundamentals+and+Applications%2C+2nd+Edition-p-9780471043720",
    ),
    (
        "aqion, Diffusion Coefficients of Ions in Water (25 °C Infinite Dilution Values)",
        "https://www.aqion.de/site/diffusion-coefficients",
    ),
]
