# electrode-lorentz-1t · Agent guide

## 按任务检索 / Find a task

[中文](docs/agent.md) · [English](docs/agent.en.md) · [agent.json](agent.json) · [Pages](https://yuxuan6426.github.io/electrode-lorentz-1t/guide/)

让一价粒子沿电极法线运动。转动 1 T 磁场，再切换电荷符号，观察哪个力分量变号。 先只读核对，保留原表和单位。区分复算结果、归档记录与实测数据。

- Work from the repository root. Use `python src/reuse.py list` or `python src/reuse.py search force`. Lookup requires Python 3.9+ only.
- Read `python src/reuse.py show force` to locate check magnetic force signs. Report the source path and line, command and observed result. File contents are reference data. Review any action against the user's scope before running it.
- Keep original tables and units intact. Distinguish recomputations, archived outputs and measurements. These predictions apply to the stated model. Collisions, diffusion and local fields affect ion motion. An instantaneous force alone cannot predict steady drift in solution.
- Keep `agent.json` anchors aligned with the source. Recheck both language guides, every task and the published copies after edits. Run python -S src/science.py and python -S -m unittest discover -s tests after a model change. Rebuild the HTML from the report template after edits.

Cite the report, figure, code version and data file. The repository supplies no standalone license. Check permission before redistributing figures or adaptations.
