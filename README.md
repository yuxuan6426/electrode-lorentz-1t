# 电极界面附近的磁力与静电力

[交互图谱](index.html)可调整电荷、法向速度、法向电场和磁场方位。可本地打开，也可将网页、PDF、图组和数据连同相对目录结构上传到 Pages。

| 成果 | 文件 |
| --- | --- |
| A4 学术报告 | [中文 HTML](report-zh-en.html) · [English HTML](report-en.html) · [中文 PDF](report-zh-en.pdf) · [English PDF](report-en.pdf) |
| 白底图组 | [中英混合 GIF](figures/zh-en/01-directions.gif) · [纯英文 GIF](figures/en/01-directions.gif) · [交互图库](index.html#figures) |
| 双引擎 | [MATLAB](src/model.m) · [Wolfram Language](src/model.wl) |
| 数值与验收 | [MATLAB 力表](data/matlab_forces.csv) · [Wolfram 力表](data/wolfram_forces.csv) · [局部受力](data/local_force_comparison.csv) · [回旋尺度](data/motion_scales.csv) · [三方复核](data/portable-verification.json) |

## 换设备发布与编辑

解压移交 ZIP 后，打开 index.html 即可查看图谱和文档。发布 GitHub Pages 时，保留文件的相对目录结构，把 .nojekyll、index.html、pages.css、pages.js 和 atlas.js 放在同一个发布根目录。在仓库的 **Settings → Pages** 选择 **Deploy from a branch** 及对应分支和目录。由分支根发布选 **/(root)**，文件放在 docs 时选 **/docs**。[GitHub Pages 官方说明](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

本地 HTTP 预览可在项目根目录运行 `python -m http.server 8765 --bind 127.0.0.1`，然后打开 [本地预览](http://127.0.0.1:8765/)。

在解压目录运行以下命令。只需要 Python 3 标准库。Windows 也可用 py -3，macOS 和 Linux 可用 python3。

    python -S src/science.py
    python -S src/report_html.py

第一条重新计算并核对 MATLAB 和 Wolfram 的八张归档表以及两张补充表。加上 --write-supplements 可重建两张补充表和核对记录。第二条从 src/report_content.py 和归档 SVG 重建中英 HTML，可从浏览器打印为 A4 PDF。打印中文文档需要设备有可用的中文字体。包中已有嵌入字体的 PDF，可直接使用。

移交包的 MANIFEST.sha256 用于核对文件哈希。以下重跑命令适用于需要重新生成原始数据或制图的设备。

## 模型

电极面为 xy 平面，+z 指向溶液。初速度为 ±v ẑ。α 为 B 与 +z 的夹角，φ 为磁场切向分量从 +x 朝 +y 量取的方位角。初始磁力为 q(±v) B sin(α)(−sin(φ), cos(φ), 0)，法向电场力为 qE_z ẑ。局部离子分布有横向不均匀时，静电力也可有切向分量，按 qE_total 计算。

水溶液示例取 25 °C、0.10 mol/L NaCl、εr = 78.3、扩散层起点 ψd = +5 mV。对 1:1 电解质，λD = √(εkBT/(2e²n₀))，n₀ 是每种离子的体相数密度。平均电场的边界条件由电极决定，其空间变化来自离子云，且满足 dE_z/dz = ρ_ion/ε。邻离子力用于估计一个指定离子的局部影响。

同点对照取 z = λD，邻离子位于粒子的 +y 方向、间距 λD，初速度沿 +z，磁场方位角 φ = 0°。平均场由扩散层边界场与 ∫₀ᶻ ρ_ion(z′)/ε dz′ 相加得到。这里的边界场对应扩散层的有效边界电荷，紧密层与裸电极表面电荷取决于实际界面。邻离子采用屏蔽库仑模型并独立列示。若要计算具体实验的总受力，还需实际电势或表面电荷、溶液组成、粒子速度和局部离子配置，并按同一模型处理平均场与局部涨落。

在低场线性阻力模型中，令 μ = eD/(kBT) 为正迁移率、s = q/e。对于 B = B x̂ 和 E = E_z ẑ，稳态漂移为 v_z = sμE_z/(1 + (μB)²)，v_y = μ²BE_z/(1 + (μB)²)。无限稀释扩散系数用于此处的数量级示例。

## 数据字段

| 文件后缀 | 字段顺序 |
| --- | --- |
| _forces.csv | 电荷数、法向速度符号、磁场极角、方位角、速度 m/s、E_z V/m、三轴磁力 N、磁力模 N、法向静电力 N、磁力模/静电力模 |
| _screening.csv | z/λD、z (m)、E_z (V/m)、平均电场力模 (N)、离子间距 (m)、离子对力模 (N) |
| _trajectory.csv | 电荷数、磁场极角、回旋相位 rad、三轴位移 (v₀/ωc) |
| _ions.csv | 电荷数、扩散系数 (m²/s)、迁移率 (m²/(V·s))、单分量热速度 (m/s)、切向 1 T 下法向有效迁移率 (m²/(V·s)) |
| local_force_comparison.csv | 两种邻离子电荷和每隔 5° 的倾角，共 222 个工况。力列为带符号的 y 或 z 分量，单位 N。边界项与扩散离子云项相加得到平均静电力。 |
| motion_scales.csv | 三个倾角下的磁力、加速度、无碰撞回旋半径与周期。漂移偏角只适用于水溶液离子的切向 1 T 低场稳态，单位为度。 |

磁力非零而静电力为零时力比记录为 Inf，两力均零时记录为 NaN。

## 重跑原有计算和制图

在项目根目录运行下列 PowerShell 命令。更换设备时按实际安装位置修改 Wolfram 内核路径。

    conda env create --prefix .\.conda --file environment.yml
    matlab -batch "addpath('src'); model"
    wolframscript -local "C:\Program Files\Wolfram Research\Wolfram\15.0\WolframKernel.exe" -file src\model.wl
    python -S src/science.py --write-supplements
    conda run --prefix .\.conda python src\figures.py
    conda run --prefix .\.conda python src\report.py
    python -S src/report_html.py

原有四类数据来自 MATLAB R2021b 与 Wolfram 15.0。MATLAB（`src/animate_electrode.m` 配合 `src/pack_animation.py`）统一生成中英两套全部八组 PRL 极简蓝红黑系白底科学图（2× 24 位无损 WebP 动图、兼容 GIF、300 DPI PNG 与纯矢量 SVG），中文图采用宋体配西文/数字 Times New Roman，英文图采用纯 Times New Roman；前端默认播放 2× 无损 WebP 动图，PDF 与 HTML 报告直接引用静态插图。

重建需要宋体（simsun.ttc）和 Times New Roman（times.ttf）。脚本默认从 Windows Fonts 加载，也可用 ELECTRODE_FONT_DIR 指向同名文件。PDF 嵌入字体，SVG 以字形路径保存，PNG 与 SVG 共用版面与数据。发布时保留 index.html、pages.css、pages.js、atlas.js、两份 HTML 报告、两份 PDF、figures、data 与本说明的相对位置。环境依赖定义在 environment.yml。
