# 处理结果与数据格式

不同批次分别保存，不跨机器、协议或运行规则合并均值。

| 结果 | 来源／格式 | 生成或核对方法 |
| --- | --- | --- |
| summary.csv、paper_vs_ours.csv、table1-paper-vs-ours.md | 11月18日scoped表一，根measurements.csv采用每指标一行的长表 | scripts/build_table1_measurements.py、scripts/summarize.py、scripts/build_paper_vs_ours.py |
| table2-paper-vs-ours.csv / .md | [表二逐次与分组证据](../raw/local-table2-local-comparison-20261118/README.md) | scripts/build_table2_measurements.py、scripts/summarize.py、scripts/build_table2_paper_vs_ours.py |
| [table1-final](table1-final/) | 11月21日独立表一归档；measurements.csv含60次受控完成运行及9个Native组记录，不是69次同单位的执行 | [批次说明](../../docs/table1-final/README.md)、[原始PERIOD审计](../raw/table1-period-formal-20261121/audit-depth5/all-attempts.csv) |
| extension-original-records.csv、extension-per-run.csv、extension-summary.csv | 11月13日吴明阳深度实验；原摘要提取、含替补的逐轮表、按设置和指标统计 | [说明与例外](../../docs/depth-extension-20261113.md)、[原始证据](../raw/ext-depth-2026-11-13/)；本批处理脚本未完整归档，不推定通用summarize.py适用 |

## 复算现有长表

在仓库根目录使用Python 3.10或以上。先写入忽略的临时目录，避免覆盖归档结果：

```bash
python scripts/summarize.py --input results/raw/measurements.csv --output tmp/review-summary.csv
```

该脚本检查日志和环境引用，按experiment_id、用例、方法、指标和单位分组，计算均值与样本标准差（n-1），每组至少三条独立运行观测。复算后再与results/processed/summary.csv逐项比较；成功写出文件本身不等于比较通过。

measurements构建脚本为追加模式：同一experiment_id已存在时会拒绝重复导入。不要在已有根表上重复运行并为消除错误删除原记录。新实验使用独立输出并审查差异。

根summary.csv覆盖根长表内的批次；它不自动包含table1-final或深度拓展。表二的未检出首次指标留空，另报3/3未检出；错误调度数0则是实际计数。各图表来源见[图表说明](../figures/README.md)。

论文值、差值与verdict必须保持相同指标和单位，不填造缺失值，也不从文件完整性核对推断实验正确性。
