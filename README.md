# Electrode Lorentz (1 T) · 电极–溶液界面 1 T 磁场洛伦兹力与静电力对比研究

> **在线研究报告**：[https://yuxuan6426.github.io/electrode-lorentz-1t/](https://yuxuan6426.github.io/electrode-lorentz-1t/)  
> **快速直达**：[交互式 1 T 计算器](https://yuxuan6426.github.io/electrode-lorentz-1t/#calculator) · [中文打印版 HTML](https://yuxuan6426.github.io/electrode-lorentz-1t/report-zh-en.html) · [English HTML](https://yuxuan6426.github.io/electrode-lorentz-1t/report-en.html) · [中文 PDF](report-zh-en.pdf) · [English PDF](report-en.pdf)

本仓库围绕以下电化学与电磁学交叉基础问题，提供完整的**中英双语独立研究报告、交互式 1 T 受力计算器、8 组 PRL 出版级白底动/静态科学图组，以及 MATLAB / Wolfram / Python 三方交叉复核数据**：

> **研究原题**：电极溶液界面附近，如果磁场强度是 1 T（方向可以调整：垂直于电极表面、平行于电极表面、与电极呈任意角度），它对垂直于电极运动的荷电粒子（电子或一价的阴离子、阳离子）的洛伦兹力多大？它将如何改变电子或离子的运动方向？与荷电粒子感受到的静电力（电极本身荷电，周围的离子荷电）相比，方向与力的大小如何？

---

## 1. 核心结论速览

| 研究子问题                   | 核心定量结论（B = 1 T，法向入射）                                            | 代表数值                               | 对应图示  |
| :--------------------------- | :--------------------------------------------------------------------------- | :------------------------------------- | :-------: |
| ① 洛伦兹力多大、方向如何     | 恒在电极切平面内且垂直于 B 切向分量；法向磁场为零、切向最大；±e 反向         | 1.602×10⁻¹⁹ v sin α N                  | 图 1–图 2 |
| ② 如何改变粒子运动方向       | 无碰撞呈直线/螺旋/回旋圆；25 °C 水溶液强碰撞下仅极微弱同向横向霍尔偏转       | r_c = 3.37–97.2 μm；δ ~ 10⁻⁶ °         | 图 3–图 4 |
| ③ 与电极及周围离子静电力对比 | z = r = λ_D ≈ 0.961 nm 处静电力主导离子；仅 1 eV 自由电子磁力可达平均场 ~31% | F_E 10⁻¹³–10⁻¹² N vs 离子 F_B ~10⁻¹⁷ N | 图 5–图 8 |

---

## 2. AI-Native 入口（Agent 协作与二次复用协议）

本仓库采用**单一事实源（Single Source of Truth）+ 零依赖静态验收**架构，第三方开发者或 AI Coding Agent（如 Antigravity、Claude Code、Codex、Cursor）可直接按以下契约安全读写与复现：

### 2.1 修改—重建—验收契约

| 变更目标                       | 唯一事实源（Edit Here）   | 同步重建命令                                   | 验收门禁（Verification Gate）                     |
| :----------------------------- | :------------------------ | :--------------------------------------------- | :------------------------------------------------ |
| 修改正文、结论、表格或参考文献 | `src/report_content.py`   | `python -S src/report_html.py`                 | HTML 无报错；需要更新 PDF 时再跑 `src/report.py`  |
| 校验或重建补充对比 CSV         | `src/science.py`          | `python -S src/science.py --write-supplements` | 退出码 0，MATLAB/Wolfram/Python 容差 ≤ 2×10⁻⁹     |
| 调整前端交互/检索/计算器       | `atlas.js` / `pages.css`  | 直接刷新预览（保留 Agent Letters 样式变量）    | 控制台 0 报错、0 溢出、8/8 图加载、计算器实时更新 |
| 重绘 PRL 科学图组与动图        | `src/animate_electrode.m` | MATLAB 批处理 + `src/pack_animation.py`        | 白底纯黑四边内刻度、中宋西新罗马、文字零重叠      |

### 2.2 仓库机器可读结构

```text
electrode-lorentz-1t/
├── index.html                  # 主入口：双语独立研究报告 + 交互计算器 + 全文检索（由 report_html.py 生成）
├── report-zh-en.html / .pdf    # 中文独立打印版 HTML 与 A4 排版 PDF（由 report_html.py / report.py 生成）
├── report-en.html / .pdf       # 英文独立打印版 HTML 与 A4 排版 PDF
├── pages.css · pages.js        # Agent Letters 风格样式、暗色模式与目录联动脚本
├── atlas.js                    # 双语切换、1 T 矢量投影计算器与章节/图表检索脚本
├── .nojekyll                   # GitHub Pages 纯静态直出标记
├── src/
│   ├── report_content.py       # ★ 报告文本、公式、表 1–表 5 与参考文献的唯一事实源
│   ├── report_html.py          # 纯 Python 标准库生成 index.html 与双语 HTML 报告
│   ├── report.py               # ReportLab 生成双语 A4 排版 PDF（需 .conda 环境）
│   ├── science.py              # 纯 Python 标准库三方数值验收与补充表生成器
│   ├── model.m / model.wl      # MATLAB R2021b 与 Wolfram 15.0 原始物理求解脚本
│   └── animate_electrode.m     # PRL 白底出版级动/静态成图引擎（配合 pack_animation.py）
├── figures/{zh-en,en}/         # 8 组科学图（01..08，每组含 .webp / .gif / .png / .svg）
└── data/                       # MATLAB/Wolfram 原始力表、同点对照表、回旋尺度与验收 JSON
```

### 2.3 一句话 AI Agent 复用 Prompt

将下方提示词直接发送给任意 AI Coding Agent，即可在本仓库基础上完成参数扩展或二次定制：

```text
请先阅读本仓库 README.md 与 src/report_content.py，运行 `python -S src/science.py` 确认基准数据一致；随后按我的新参数/修改需求仅更新对应事实源（文本改 src/report_content.py，计算改 src/science.py 或 src/model.m），运行 `python -S src/report_html.py`（及需要时 `report.py`）重建输出，并在本地 HTTP 预览验证 0 报错与图数一致后再提交。
```

---

## 3. 交付产物与图谱索引

### 3.1 仓库核心产物

| 类别           | 在线访问 / 仓库路径                                                                                                                                                 | 核心用途                                                                              |
| :------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :------------------------------------------------------------------------------------ |
| 在线交互报告   | [GitHub Pages 主页](https://yuxuan6426.github.io/electrode-lorentz-1t/) · [index.html](index.html)                                                                  | 中英双语独立研究报告 + 2.3 节 1 T 交互计算器 + 全文检索                               |
| 打印版 HTML    | [中文 HTML](https://yuxuan6426.github.io/electrode-lorentz-1t/report-zh-en.html) · [English HTML](https://yuxuan6426.github.io/electrode-lorentz-1t/report-en.html) | 三栏学术阅读与浏览器 A4 直接打印（嵌入矢量 SVG）                                      |
| 排版 A4 PDF    | [report-zh-en.pdf](report-zh-en.pdf) · [report-en.pdf](report-en.pdf)                                                                                               | 宋体/Times New Roman 混排，内嵌 300 DPI 白底插图与三线表                              |
| PRL 科学图组   | [figures/zh-en/](figures/zh-en/) · [figures/en/](figures/en/)                                                                                                       | 8 组白底出版级图（2× 无损 WebP 动图 / GIF / 300 DPI PNG / SVG）                       |
| 双引擎与复核   | [src/model.m](src/model.m) · [src/model.wl](src/model.wl) · [src/science.py](src/science.py)                                                                        | MATLAB R2021b 与 Wolfram 15.0 独立求解 + Python 逐行交叉验收                          |
| 报告与制图代码 | [src/report_content.py](src/report_content.py) · [src/report_html.py](src/report_html.py) · [src/report.py](src/report.py)                                          | 单一事实源驱动 HTML/PDF 生成；[src/animate_electrode.m](src/animate_electrode.m) 制图 |

### 3.2 报告图号与文件映射（图 1–图 8）

> 前端默认播放 2× 24 位无损动态 `.webp`（减弱动态偏好自动回退 300 DPI `.png`）；打印版 HTML 引用纯矢量 `.svg`，A4 PDF 引用 300 DPI `.png`。

|   报告图号    | 文件前缀               | 主题内容                                             | 所在章节 |
| :-----------: | :--------------------- | :--------------------------------------------------- | :------: |
| 图 1 / Fig. 1 | `01-directions`        | 法向入射三维受力几何、xy 正交与法向分量对照          |   §2.1   |
| 图 2 / Fig. 2 | `02-angle`             | 1 T 磁力随夹角 θ 正弦规律与跨 9 数量级速度标度       |   §2.2   |
| 图 3 / Fig. 3 | `06-free-trajectories` | 无碰撞均匀 1 T 磁场直线 / 45° 螺旋 / 90° 回旋圆轨迹  |   §3.1   |
| 图 4 / Fig. 4 | `07-ion-drift`         | 25 °C 水溶液 Na⁺ / Cl⁻ 稳态低场横向霍尔漂移          |   §3.2   |
| 图 5 / Fig. 5 | `03-force-ratio`       | 1 T 磁力与局部静电力竞争相图（等力线 E = v B sin α） |   §4.1   |
| 图 6 / Fig. 6 | `04-magnitudes`        | 跨 14 个数量级代表粒子磁力与静电场力横评             |   §4.2   |
| 图 7 / Fig. 7 | `05-screening`         | 0.10 mol/L NaCl 双电层平均场与邻离子屏蔽库仑力衰减   |   §4.3   |
| 图 8 / Fig. 8 | `08-local-comparison`  | 同一位置 z = r = λ_D 处三力方向分解与量级终极对照    |   §4.4   |

---

## 4. 物理模型与关键公式速查

- **坐标系与洛伦兹力**：电极表面位于 $xy$ 平面，$+z$ 指向电解质溶液；粒子初速度 $\boldsymbol{v}_0 = \pm v \hat{\boldsymbol{z}}$，磁场 $\boldsymbol{B} = B(\sin\alpha\cos\varphi, \sin\alpha\sin\varphi, \cos\alpha)$（$B = 1\ \text{T}$）：

$$\boldsymbol{F}_B = q(\boldsymbol{v}_0 \times \boldsymbol{B}) = q(\pm v) B \sin\alpha\,(-\sin\varphi,\, \cos\varphi,\, 0), \qquad |\boldsymbol{F}_B| = e v B \sin\alpha$$

- **界面静电力两类来源**（25 °C、$0.10\ \text{mol/L}$ NaCl 水溶液，$\varepsilon_r = 78.3$，$\psi_d = +5\ \text{mV}$，德拜长度 $\lambda_D = \sqrt{\varepsilon k_B T / (2 e^2 n_0)} \approx 0.961\ \text{nm}$）：
  1. **扩散层法向平均静电力**（电极有效边界电荷与反离子云共同建立，$\mathrm{d}E_z/\mathrm{d}z = \rho_{\text{ion}}/\varepsilon$）：

$$|F_{\text{mean}}(z)| = e\,\frac{\psi_d}{\lambda_D}\exp\!\left(-\frac{z}{\lambda_D}\right)$$

  2. **指定邻近离子屏蔽库仑力**（沿两离子连线指向，同号相斥、异号相吸）：

$$|F_{\text{pair}}(r)| = \frac{e^2}{4\pi\varepsilon r^2}\left(1 + \frac{r}{\lambda_D}\right)\exp\!\left(-\frac{r}{\lambda_D}\right)$$

- **水溶液低场稳态霍尔漂移**（正迁移率 $\mu = e D / (k_B T)$，电荷符号 $s = q/e$，$\boldsymbol{E} \parallel +\hat{\boldsymbol{z}}$，$\boldsymbol{B} \parallel +\hat{\boldsymbol{x}}$）：

$$v_z = \frac{s \mu E_z}{1 + (\mu B)^2}, \qquad v_y = \frac{\mu^2 B E_z}{1 + (\mu B)^2}, \qquad \tan\delta = \left|\frac{v_y}{v_z}\right| = \mu B$$

---

## 5. 归档数据与字段说明

| 数据文件                          |  行数 |     来源引擎     | 核心字段与单位                                                    |
| :-------------------------------- | ----: | :--------------: | :---------------------------------------------------------------- |
| `data/matlab_forces.csv`          | 4,032 |  MATLAB R2021b   | 电荷、速度方向、α、φ、v (m/s)、E_z (V/m)、F_B (N)、F_E (N)、力比  |
| `data/wolfram_forces.csv`         | 4,032 |   Wolfram 15.0   | 与 matlab_forces.csv 同结构，用于交叉核对（≤ 2×10⁻⁹）             |
| `data/*_screening.csv`            |   161 | MATLAB / Wolfram | z/λ_D、z (m)、E_z (V/m)、平均场力 (N)、r (m)、屏蔽对力 (N)        |
| `data/*_trajectory.csv`           | 1,806 | MATLAB / Wolfram | 电荷、磁场极角 α、回旋相位 (rad)、无量纲位移 (v₀/ω_c)             |
| `data/*_ions.csv`                 |     2 | MATLAB / Wolfram | Na⁺ / Cl⁻ 扩散系数 D、迁移率 μ、热速度、1 T 法向有效迁移率        |
| `data/local_force_comparison.csv` |   222 | Python 复核生成  | z = r = λ_D 处 2 种邻离子 × 5° 倾角步进的三力有符号分量 (N)       |
| `data/motion_scales.csv`          |     9 | Python 复核生成  | 电子 / Na⁺ / Cl⁻ 在 3 个倾角下的磁力、加速度、r_c、T_c 与漂移角 δ |

> 约定：磁力非零而静电力为零时力比记为 `Inf`；两力同时为零时记为 `NaN`。

---

## 6. 快速上手与完整复现

### 6.1 零依赖本地预览（仅需 Python 3）

```bash
git clone https://github.com/yuxuan6426/electrode-lorentz-1t.git
cd electrode-lorentz-1t
python -m http.server 8765 --bind 127.0.0.1
# 浏览器打开 http://127.0.0.1:8765/index.html
```

### 6.2 数值复核与 HTML 报告重建（仅需 Python 3 标准库）

```bash
python -S src/science.py          # 校验 MATLAB / Wolfram 8 张归档表与 2 张补充表（容差 ≤ 2e-9）
python -S src/report_html.py      # 从 src/report_content.py 同步重建 index.html、report-zh-en.html 与 report-en.html
```

### 6.3 完整重算、重绘与导出 A4 PDF（可选）

> PDF 导出依赖 `SimSun`（`simsun.ttc`）与 `Times New Roman`（`times.ttf` / `timesbd.ttf` / `timesi.ttf`），默认读取 Windows 系统字体目录，亦可通过环境变量 `ELECTRODE_FONT_DIR` 指定自定义字体目录。

```powershell
conda env create --prefix .\.conda --file environment.yml
matlab -batch "addpath('src'); model"
wolframscript -local "C:\Program Files\Wolfram Research\Wolfram\15.0\WolframKernel.exe" -file src\model.wl
python -S src/science.py --write-supplements
matlab -batch "addpath('src'); animate_electrode"
conda run --prefix .\.conda python src\report.py
python -S src/report_html.py
```

### 6.4 一键复用到自有 GitHub Pages

Fork 本仓库后，在仓库 **Settings → Pages** 中将 Source 设为 **Deploy from a branch** → `main` → `/(root)` 即可直接发布（根目录已包含 `.nojekyll`）。

---

## 7. 参考文献

1. OpenStax, *University Physics Volume 2*, Section 11.3: [Motion of a Charged Particle in a Magnetic Field](https://openstax.org/books/university-physics-volume-2/pages/11-3-motion-of-a-charged-particle-in-a-magnetic-field)
2. OpenStax, *University Physics Volume 2*, Section 5.3: [Coulomb's Law](https://openstax.org/books/university-physics-volume-2/pages/5-3-coulombs-law)
3. J. N. Israelachvili, *Intermolecular and Surface Forces*, 3rd ed., Chapter 14: [Electrostatic Forces between Surfaces in Liquids](https://doi.org/10.1016/C2011-0-05119-0)
4. A. J. Bard & L. R. Faulkner, *Electrochemical Methods: Fundamentals and Applications*, 2nd ed., Chapter 13: [Double-Layer Structure](https://www.wiley.com/en-us/Electrochemical+Methods%3A+Fundamentals+and+Applications%2C+2nd+Edition-p-9780471043720)
5. aqion, [Diffusion Coefficients of Ions in Water (25 °C Infinite Dilution Values)](https://www.aqion.de/site/diffusion-coefficients)
