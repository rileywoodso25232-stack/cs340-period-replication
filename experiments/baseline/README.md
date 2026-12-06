# 主复现实验：批次与运行入口

本仓库保留独立的表一和表二批次。先选择要复核的批次，不把同名指标跨环境合并。

| 批次 | 配置与结果 | 运行入口 |
| --- | --- | --- |
| 11月18日scoped表一：PERIOD三个CVE，Serial候选两个CVE | [配置](../../config/table1-local-runs.json)、[证据与协议](../../results/raw/local-table1-local-runs-20261118-scoped/README.md) | scripts/linux/run_stage7_formal.sh |
| 表二reorder_3/4/5/10，两方法各3次 | [配置](../../config/table2-local-comparison.json)、[证据与协议](../../results/raw/local-table2-local-comparison-20261118/README.md) | scripts/linux/run_stage_table2.sh |
| 11月21日正式表一归档及Native补充 | [范围与单位](../../docs/table1-final/README.md)、[Serial协议](../../results/raw/table1-serial-formal-20261121/PROTOCOL.txt) | 按归档中的原始脚本与对应环境复核，不用11月18日配置替代 |

## 已配置Linux环境中的入口

先阅读[环境说明](../../environment/README.md)，确认固定源码、工具链、root/调度权限、Python 3.6、System V IPC及隔离命名空间可用。仓库统计工具使用Python 3.10及以上，和实验运行环境不是同一要求。

在Linux仓库根目录，按本机实际路径设置环境变量后执行以下一条（不要同时运行）：

```bash
PERIOD_ROOT=/path/to/PERIOD PERIOD_WORK_DIR=/path/to/work bash scripts/linux/run_stage7_formal.sh
# 或
PERIOD_ROOT=/path/to/PERIOD PERIOD_WORK_DIR=/path/to/work bash scripts/linux/run_stage_table2.sh
```

两个入口会预检、prepare、run并导出证据，打印日志和新运行目录。所有 `scripts/linux/` 脚本已移除早期本机路径硬编码，统一通过 `PERIOD_ROOT`（或 `ROOT_DIR`，默认指向仓库内 `third_party/PERIOD`）和 `PERIOD_WORK_DIR`（默认指向 `tmp/period-runs`，已被 `.gitignore` 忽略）配置目录。

上述是已归档批次的代码入口说明；本轮收尾调整未在新环境重跑，也未完成干净环境验收。任何失败应保存原始输出和状态，不用论文预期数字替代实测值。

## 结果验收

- 明确深度、调度预算、子进程超时和整轮超时；run_PDS.py的 -t 不代替调度预算。
- 保存每次尝试、完整命令、驱动和目标哈希、环境、原始日志和失败调度。
- 检出、未检出、dry-run中止、无效重放与工具错误分别记录。未检出的首次发现指标留空，不填0。
- 先核对日志与逐次摘要，再按[对应数据格式](../../results/processed/README.md)生成统计。
- 主张、差值和证据见[表一分析](../../docs/analysis.md)与[表二分析](../../docs/table2-analysis.md)。数字一致不代表全部实现等价。
