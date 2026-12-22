# electrode-lorentz-1t · 检索与复用

[English](agent.en.md) · [README](../README.md) · [Pages](https://yuxuan6426.github.io/electrode-lorentz-1t/guide/) · [JSON](../agent.json)

计算器以电极法线为 z 轴，磁场极角为 α，方位角为 φ。电荷 q、速度和磁场的方向共同确定磁力方向。数据对应两套计算引擎的归档输出。

在仓库根目录运行以下命令。检索只读取任务元数据和选中的文件，不执行示例中的命令。 Python 3.9+

```sh
python src/reuse.py list
python src/reuse.py search force
python src/reuse.py show force
```

成功时返回一行 JSON，退出码 0。空搜索结果有效。未知任务或空查询返回 2，文件缺失或来源变化返回 1。错误写入标准错误流。用 `source.path` 和 `source.line` 标注本地出处。

## force · 核对磁力分量的正负

从叉乘核对 Fx、Fy 和 Fz，并说明变换电荷后哪个分量变号。

```sh
python src/reuse.py show force
```

图 2 的正弦因子来自 v × B。取 +e、沿 +z 方向速度 100 m/s，α=90°，φ=0°。 [`src/science.py`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L57)

Fx=Fz=0，Fy≈+1.6022×10⁻¹⁷ N。换成 −e 后 Fy 变负。


## table · 对照两套受力表

用标准库复算四类归档表，说明每类行数与零电场时的比值。

```sh
python src/reuse.py show table
```

检查两份 forces.csv 的 12 列。磁力单位 N，速度 m/s，场强 V/m。 [`data/matlab_forces.csv`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/data/matlab_forces.csv#L1)

每个引擎 4,032 行受力、161 行屏蔽、1,806 行轨迹及 2 行离子记录。分母为零时按分子取 ∞ 或未定义。

在根目录复核

```sh
python -S src/science.py
```


## debye · 复核德拜长度

说明温度和浓度怎样进入德拜长度，核对单位换算。

```sh
python src/reuse.py show debye
```

图 7（05-screening）使用 298.15 K 和 0.10 mol/L NaCl。屏蔽表中的距离采用米，汇总转换为纳米。 [`src/science.py`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L13)

debye_nm 约为 0.960757。

在根目录复核

```sh
python -S src/science.py
```


## motion · 区分轨迹与溶液漂移

解释电子行的漂移角为何留空，核对两个离子在切向场的漂移角。

```sh
python src/reuse.py show motion
```

图 3 与图 4 对应 06-free-trajectories 和 07-ion-drift。运动尺度表单列回旋半径、周期和漂移角。 [`src/science.py`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L96)

motion_scales.csv 有 9 行。空白表示模型未给出该值。


## zero-field · 检查零电场的合力方向

令电场为零，对比有磁力与无磁力时显示的角度。

```sh
python src/reuse.py show zero-field
```

合力与法线轴的夹角在 0° 至 90° 之间。 [`atlas.js`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/atlas.js#L79)

非零切向磁力给出 90°，两力均为零时角度未定义。

## 使用范围与维护

先只读核对，保留原表和单位。区分复算结果、归档记录与实测数据。 这里只讨论指定参数下的模型。碰撞、扩散和局域电场会影响离子运动，不能把瞬时磁力直接当作溶液中的稳定漂移。

修改模型后运行 python -S src/science.py 和 python -S -m unittest discover -s tests，改报告模板后重建页面。

请注明报告、图号、源码版本与原始数据表。仓库未附独立许可，转载图件或分发改编材料前请确认授权。
