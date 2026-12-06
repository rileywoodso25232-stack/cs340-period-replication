# CS340：PERIOD 论文复现

本仓库用于小组复现 Cheng Wen 等人在 ICSE 2022 发表的论文
**Controlled Concurrency Testing via Periodical Scheduling**（基于周期调度的受控并发测试）。

**当前归档包含表一、表二子集、深度上限实验及独立教学示例。Docker 与 WSL2 两条环境路线、表一正式 scoped 批次、表二 reorder 子集、统计和差异分析已有证据，整体为部分复现。**

刘竞辰的正式表一共 **50 次尝试、48 次纳入统计**，一次 dry-run 中止与一次无效重放均留存。
表二覆盖 reorder_3/4/5/10，PERIOD 与 Serial 候选各 3 次，共 24 次搜索，21 次检出并重放确认、3 次未检出。
C1/C2 均为 partially supported（scoped）。Serial reorder_5 的错误调度均值为 816.67，论文值为 816。
仓库按批次保存表一、表二与深度上限实验的结果、日志和差异分析。各批次分别统计，独立教学示例单独归档。

**交付记录**　[正式进度日志](docs/weekly-log.md) · [成员贡献与署名勘误](docs/team.md) · [AI 使用记录](docs/ai-usage.md)

- [表二结果与对照](results/processed/table2-paper-vs-ours.md) · [提交摘要与更正](docs/table2-submission-summary.zh-CN.md)
- [本机正式表一](results/raw/local-table1-local-runs-20261118-scoped/README.md) · [成员贡献](docs/team.md)

### 吴明阳的早期表一记录

11 月 13 日的运行记录保留为原始观测。原驱动与插桩程序的共享内存布局存在差异。11 月 14 日使用兼容驱动，以深度上限 3 对 Table 1 的三个选定用例各复核三轮，九轮均完成且无超时。三个用例每轮的总调度数／错误交错数分别为 19／8、42／4、96／1。

吴明阳的这一批对照覆盖 Table 1 中三个用例的 PERIOD 列。每例三轮、深度上限 3，与论文第 4.1.3 节所述的每个程序运行十次、CVE 基准深度上限 5 有差异。另有一批深度 5 检查，十轮尝试中九轮完成、一轮中止。该批的具体驱动版本待核实，结果单独汇总。

- [Table 1 深度 3 复核](results/raw/table1-verification/README.md)
- [深度 5 检查](results/raw/depth5-verification/README.md)

- 论文：https://wcventure.github.io/pdf/ICSE2022_PERIOD.pdf
- 原作者实现：https://github.com/wcventure/PERIOD
- 固定的上游起始提交：`cb8deb9a176e5bb292d70d46557dd61dc0e98069`
- 小组仓库：https://github.com/rileywoodso25232-stack/cs340-period-replication
- 初次使用 GitHub，请先阅读[中文上手指南](GETTING_STARTED.zh-CN.md)。

### Table 1 最终实验归档（2026-11-21）

在已有的 scoped Table 1 实验基础上，仓库进一步归档了三项 CVE 的 PERIOD、Serial-compatible 和 Native 实验材料。

本次归档包括：

- **PERIOD**：深度 5、搜索上限 10,000，三个 CVE 共 30 次完成运行，另保留一次中止记录。
- **Serial-compatible**：深度 5、搜索上限 10,000，三个 CVE 共 30 次完成运行。候选驱动经过共享内存兼容性修复，尚不能认定与论文原始实现完全等价。
- **Native**：三个 CVE，每例三组、每组 10,000 次执行，共 90,000 条执行记录。ASan 确认错误与未分类退出分别统计，不将两者混为一谈。

**归档文件导航：**

- [Table 1 完整说明](docs/table1-final/README.md)
- [最终统计、论文对照及审计结果](results/processed/table1-final/)
- [PERIOD 正式实验与 depth-5 审计](results/raw/table1-period-formal-20261121/)
- [Serial-compatible 正式实验](results/raw/table1-serial-formal-20261121/)
- [Native 原始实验记录](results/raw/native-cve-2026-11-14/)
- [Serial 驱动来源与兼容性修改](docs/table1-final/driver-provenance/README.md)
- [SHA256 完整性清单](results/audit/table1-final/PACKAGE-SHA256.txt)
- [归档与校验日志](docs/weekly-log.md)

**完整性验收：** 2026 年 11 月 21 日，对 `table1-integration` 分支执行归档核验。清单记录 785 个文件，785 个 SHA256 全部匹配，失败数为 0。

该结果证明归档文件与校验清单一致，不代表所有实验指标与论文完全一致。实验结论必须结合对应批次、实验配置、候选驱动和已记录的偏差分别解释。

### 深度上限拓展实验

吴明阳于 2026 年 11 月 13 日对三个 CVE 开展深度 1–5 的对照实验，每个设置保留三次完成运行，中止与替补记录单独保留。材料于 2026 年 12 月 3 日归档。

- [实验设置、结果与局限](docs/depth-extension-20261113.md)
- [原始日志与重放记录](results/raw/ext-depth-2026-11-13/)
- [逐轮结果](results/processed/extension-per-run.csv)
- [统计汇总](results/processed/extension-summary.csv)

本批次与 11 月 21 日正式表一实验分别保存，不合并统计。原始运行脚本尚未在备份中找到，完整的干净环境复现流程仍待验证。


## 实验批次与阅读入口

下列批次的环境、尝试规则和数据格式不同，请分别引用。

| 批次 | 范围与统计单位 | 结果与证据 |
| --- | --- | --- |
| 2026-11-18 scoped 表一 | 50次尝试，48次纳入；PERIOD三个CVE，Serial候选两个CVE | [批次说明](results/raw/local-table1-local-runs-20261118-scoped/README.md)、[对照表](results/processed/table1-paper-vs-ours.md) |
| 2026-11-21 正式表一归档 | 61次受控尝试、60次完成；PERIOD与Serial-compatible各30次完成 | [归档说明](docs/table1-final/README.md)、[统计](results/processed/table1-final/summary.csv) |
| Native补充基线 | 三个CVE各3组、每组10000次，共90000次非受控执行；与受控调度分开计量 | [原始记录](results/raw/native-cve-2026-11-14/README.md)、[退出分类](results/processed/table1-final/native-exit-audit.md) |
| 表二reorder系列 | 四个工作负载×两种方法×3次，共24次搜索 | [批次说明](results/raw/local-table2-local-comparison-20261118/README.md)、[对照表](results/processed/table2-paper-vs-ours.md) |
| 吴明阳深度上限实验 | 三个CVE×深度1–5；45次完成、另保留2次中止 | [设置、结果与局限](docs/depth-extension-20261113.md) |
| 江贶恒L1教学示例 | 手写调度演示，不进入表一／表二测量统计 | [示例说明](experiments/l1-period-minimal/README.md) |

其他成员的拓展工作以其实际上传材料为准；[交付核查摘要](docs/replication-submission-review.md)记录了刘竞辰的本地实验概况，对应证据路径仍需补齐。

## 复现范围

已按声明的缩减范围复现论文表1和表2的选定子集。测量指标包括：
首次发现缺陷所需的调度数量、总调度数量、触发缺陷的调度数量；实际运行耗时另行记录。
各批次的用例、方法、重复次数和排除规则见上方入口及对应配置；不同批次不合并统计。

本机已使用 IPC 兼容 Serial 候选开展限定子集对照，驱动与论文基线的完整对应关系仍待证明。
Native 补充记录按组员独立批次引用，主张和差异分析覆盖已声明的配置及用例范围。
具体研究主张见[复现主张清单](docs/claims.md)。

## 目录说明

```text
config/                 固定上游版本、正式批次配置及示例草案
docs/                   研究主张、分工、计划、环境、偏差记录与分析
environment/            实际环境记录与环境搭建说明
experiments/smoke/      安装验证流程
experiments/baseline/   主要复现与基线对比实验方案
experiments/extension/  已归档拓展入口与独立候选方案
scripts/                源码获取、环境采集、仓库检查与统计脚本
src/                    小组自行编写的适配代码与插桩代码（按需添加）
third_party/            本地下载的上游源码，不纳入小组 Git 历史
licenses/               保留的 PERIOD 原始许可证
results/raw/            原始测量数据与被直接引用的小型运行日志
results/processed/      重新计算的统计结果与论文／本组结果对比表
results/figures/        根据处理后数据生成的图表
report/                 英文报告提纲与参考文献
presentation/           展示要求与相关材料说明
.github/                任务和合并请求模板
```

## 仓库辅助脚本

辅助脚本使用 **Python 3.10 及以上版本和标准库**；获取源码还需要 Git。
这些是运行仓库辅助工具的要求，并不代表 PERIOD 实验环境已经验证完成。
在仓库根目录执行：

```sh
python scripts/check_repository.py
python scripts/capture_environment.py
python scripts/fetch_upstream.py
```

预期输出如下：

- 仓库检查：报告文件缺失、配置错误或文件过大的问题。
- 环境采集：在 `environment/records/` 中生成带时间戳的 JSON 记录。
- 源码获取：在 `third_party/PERIOD/` 中检出指定的上游提交。

获取源码需要联网，所需时间取决于下载速度，目前没有实测耗时。
此步骤不会安装 LLVM、编译 PERIOD 或运行测试用例。
上游代码的来源说明见[第三方代码声明](THIRD_PARTY_NOTICES.md)。

### 常用命令、预期输出与实测耗时

| 场景 | 命令（在仓库根目录执行） | 预期输出 | 实测耗时（宿主机相关） |
| --- | --- | --- | --- |
| 仓库完整性与链接检查 | `python scripts/check_repository.py` | 校验必备文件、Python 语法、相对链接与 50 MB 上限 | < 2 s |
| 统计复算 | `python scripts/summarize.py` | 由 `results/raw/measurements.csv` 输出 77 组统计至 `results/processed/summary.csv` | < 1 s |
| 生成图表（表一 / 表二 / 深度拓展） | `python scripts/make_table1_figures.py`；`python scripts/make_table2_figure.py`；`python scripts/make_extension_figures.py` | 在 `results/figures/` 输出对应 SVG/PNG（表二与拓展脚本需 Matplotlib） | 各 < 2 s |
| L1 周期调度教学示例 | `make -C experiments/l1-period-minimal && ./experiments/l1-period-minimal/period_l1` | 5 个手写调度中 4 个触发 NPD/UAF/DF，`safe` 安全退出 | < 1 s（macOS / Linux） |
| 主实验：表一正式 scoped 批次（Linux） | `PERIOD_ROOT=... PERIOD_WORK_DIR=... bash scripts/linux/run_stage7_formal.sh` | 预检、构建、执行 50 次尝试并导出原始证据 | 单次工具均值：PERIOD 7911 7.27 s、9806 4.59 s、15265 4.01 s；Serial 7911 8.21 s、9806 4.75 s |
| 主实验：表二 reorder 子集（Linux） | `PERIOD_ROOT=... PERIOD_WORK_DIR=... bash scripts/linux/run_stage_table2.sh` | 执行 4 个 reorder × 2 方法 × 3 次（共 24 次搜索）并导出证据 | 单次工具均值：PERIOD 1.72–120.85 s；Serial `reorder_3/4/5/10` 3.11 / 32.58 / 349.78 / 125.05 s |

> 以上主实验耗时来自已归档的本机 WSL2 实测均值（详见[表一分析](docs/analysis.md)与[表二分析](docs/table2-analysis.md)），不同主机、内核与容器环境会有差异。`scripts/linux/` 中所有脚本默认读取 `PERIOD_ROOT`（默认 `third_party/PERIOD`）与 `PERIOD_WORK_DIR`（默认 `tmp/period-runs`），不包含硬编码的本机绝对路径。

## PERIOD 环境搭建与安装验证

尽量选择接近原作者实验条件的 Linux 环境。先按[环境搭建说明](environment/README.md)配置，
再执行[安装验证流程](experiments/smoke/README.md)。
仅使用 Docker 不能固定宿主机内核；还需记录宿主机／虚拟机内核和容器镜像摘要。

小组已在实际使用的 WSL2 + Docker 和 WSL2 直接构建环境中完成安装验证。两条路线的配置记录与运行证据分别归档。表一正式批次和表二子集已完成运行、统计与论文对照。各批次的预期输出及实测耗时见上文。

## 测量与分析

1. 在 `config/` 中固定用例、运行模式、预算、重复次数及错误判定标准。
2. 按[主实验方案](experiments/baseline/README.md)执行。
3. 为每次测量保留原始日志和对应的环境记录。
4. 根据对应批次格式保存测量值；根目录 measurements.csv、table1-final和深度拓展CSV不是同一张总表。
5. 执行 `python scripts/summarize.py` 计算统计结果。
6. 按对应批次的生成脚本更新论文对照表，并完成[差异分析](docs/analysis.md)。

通用统计脚本要求每组至少包含三次独立运行；各批次格式、生成命令和安全的临时输出方法见[处理结果说明](results/processed/README.md)。根summary.csv只覆盖采用其长表格式的批次。
初始数据为空时，脚本会明确提示没有数据并退出；研究数据中不混入示例观测值。

## 小组协作与提交

请阅读[协作规范](CONTRIBUTING.md)。每位成员使用自己的 GitHub 账号贡献代码与文档。
每条项目提交信息（包括合并提交）都应包含实际提交者的学号和全名。
每周日 23:59 老师检查之前，需将本周的实质进展推送到 GitHub；之后补推不能补回错过的周记录。

在[成员贡献表](docs/team.md)、[每周工作记录](docs/weekly-log.md)和[项目计划](docs/project-plan.md)
中记录实际工作。最终报告使用英文，以 PDF 提交，并包含贡献说明和 AI 使用声明。
最终交付时，为完成的版本创建 `v1.0` 标签。

报告、展示和Git历史分别评分。仓库最终检查为2026年12月6日，最终版本需标记v1.0；报告按后续通知于12月15日单独提交。展示要求见[说明](presentation/README.md)。

## 许可证

小组自行编写的仓库骨架文件采用 [MIT 许可证](LICENSE)。
PERIOD 保留其[原始许可证](licenses/PERIOD-MIT.txt)。
