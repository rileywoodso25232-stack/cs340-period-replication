# 结果图表

此目录存放根据处理后数据生成的图表。
每张图都应注明源 CSV、绘图脚本、单位、重复次数，以及误差或不确定性的表示方式。
重复测量结果优先使用误差条，调度数量与实际运行耗时应分别展示。

## 2026-11-18 生成的表一图表

- `table1-schedules.svg` / `.png`：三栏分别为首次触发、总调度、错误调度；
  柱为本地均值，误差条为样本标准差（n-1），虚线为论文值，柱下标明方法首字母与 n。
  数据源 `results/processed/summary.csv`；绘图脚本 `scripts/make_table1_figures.py`。
  Serial/CVE-2017-15265 未纳入，图中已注明。
- `table1-time.svg` / `.png`：工具耗时均值 ± 样本标准差，仅作描述；论文表一没有该指标，
  不同主机不可直接比较。
- 本机没有 matplotlib；SVG 由脚本用标准库生成，PNG 由 Edge headless 从同一 SVG 渲染，
  两者内容一致。图表中的“paper”值来自论文表一第 8 页 Period/Serial 合并列。

## 表二 reorder 系列

- `table2-schedules.svg` / `.png`：比较 PERIOD 与 Serial 候选在四个线程规模下的总调度数。
  纵轴为对数刻度，每组 3 次，点为均值，样本标准差均为 0，误差条与点重合。
  横向虚点线为 10,000 的配置预算，空心点表示 Serial 候选在 `reorder_10`
  的 3 次尝试均未检出，图中保留驱动记录的 10,001。
- 数据源为[正式批次摘要](../raw/local-table2-local-comparison-20261118/summary_by_case.csv)。
  安装 Matplotlib 后，在仓库根目录运行 `python scripts/make_table2_figure.py` 生成两种格式。

## 吴明阳深度上限实验

- [fig05-depth-schedules.png](fig05-depth-schedules.png)与[fig06-depth-errors.png](fig06-depth-errors.png)来自11月13日批次，12月3日随材料归档；分别展示深度与总调度、错误调度的关系。
- 来源：[extension-summary.csv](../processed/extension-summary.csv)和[逐轮结果](../processed/extension-per-run.csv)，按CVE和深度分组；每设置3次完成运行，另保留2次中止。不要将其替换为11月21日数据。
- [实验说明](../../docs/depth-extension-20261113.md)列明15265的异常、替补和重放限制。原绘图脚本尚未在此批归档中定位；不声称图片可由本仓库现有通用绘图脚本直接重新生成。
