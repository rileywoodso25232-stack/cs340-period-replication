# AI 使用记录

按主题日期倒序排列。日期取对应工作的记录日期，入库日期和提交人以[正式进度日志](weekly-log.md)中的 Git 引用为准。人工复核状态按各条已记录的情况保留。

## 2026-12-06：交付首页与署名勘误

- OpenAI Codex 根据 GitHub 提交记录核对两处署名，整理 README 首页导航，并按已归档的材料说明环境验证及实验成果。
- 核验范围为 GitHub 记录与文档差异。此次没有新增实验测量，组员审阅待完成。

## 2026-12-06：v1.0 封板前脚本去硬编码、图表重绘与 README 耗时补充

- 工具：Google Antigravity（Gemini）。
- 协助范围：
  - 将 `scripts/linux/` 下 15 个脚本中的本机绝对路径 `/root/cs340-period/...` 参数化为 `PERIOD_ROOT` / `PERIOD_WORK_DIR` 等环境变量（默认回退至仓库内 `third_party/PERIOD` 与 `tmp/period-runs`），未改动任何原始实验日志或 `PACKAGE-SHA256.txt` 归档文件；
  - 新增 `scripts/make_extension_figures.py`，直接从已归档的 `results/processed/extension-summary.csv` 重新生成 `fig05-depth-schedules.{svg,png}` 与 `fig06-depth-errors.{svg,png}`（消除标签重叠、补齐误差棒）；
  - 在 `README.md` 补充常用命令、预期输出与已归档实测耗时表，并同步更新 `experiments/baseline/README.md` 与 `results/figures/README.md`。
- 核验与局限：已运行 `python scripts/check_repository.py`、`python scripts/summarize.py` 及 Python AST 检查，并对生成图像做了人工可视化核对；未在干净 Linux 环境重跑基准实验，人工复核待小组成员确认签字。

## 2026-12-06：吴明阳文档收尾

- Codex 核对正式周报、成员贡献、本机记录与 AI 使用说明，依据 Git 历史补正可确认的提交日期和操作人。
- OpenAI Codex对照远端文档、已有配置与归档记录整理修改，吴明阳发起本轮收尾。内容包括纠正过时状态、批次范围和文字与数据不一致之处，并保留已有成员记录。
- 本轮未重新运行基准实验或干净环境构建；文件引用和文档一致性检查不等于运行验收。修改供组员审核后合并。后续继续完善同一分支的成员记录、结果格式、历史标识和示例范围说明；不新增PR，不自动合并或打标签。独立复算根表77组、深度拓展45组、正式表一9组统计并检查169处相对链接，未发现差异或缺失目标；这是归档数据与文档检查，不是运行验收。

## 2026-12-06：刘竞辰交付核对

提交人为刘竞辰，合并人为吴明阳。[7140f2b](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/7140f2b73891f5ab90b9cb61e0db50a7a2c800b4)、[01133e9](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/01133e95ee776937f0cc9dcfe410b0d866a8db93)。

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-12-06 | OpenAI Codex | Checked commit subjects, file references, and archived counts and prepared the submission review summary | Pending team review | No experiment rerun or new measurements |

## 2026-12-03：吴明阳深度实验材料入库

11 月 13 日执行实验，12 月 3 日提交材料并合并。以下记录归档与后续整理中的 AI 协助。

- 成员：1240014957 吴明阳。
- 工具：OpenAI Codex。
- AI 辅助定位本机历史实验备份，将127个原始文件整理为网页上传批次，并提供分步上传指导。
- AI 通过 GitHub 接口核对上传路径和文件数量，对127个原始文件、3份统计CSV及2张图与本机备份进行逐文件哈希比对，未发现差异。
- AI 根据逐轮CSV重新计算汇总的样本数、均值和样本标准差，未发现差异。
- [实验说明](depth-extension-20261113.md)
- [归档周报](weekly-log.md)
- [原始归档合并记录](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/df2ba464f16b1177c6bea97b297140dc108a5239)

## 2026-11-29：罗力汗提交表二图表与英文结果草稿

- 原提交为 [991cdb6](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/991cdb6ccacd838c98c296d7ee61900236fd46a7)，由吴明阳通过 PR #7 合并。
- OpenAI Codex 根据已归档的表一、表二结果编写英文 Results 和 Threats to Validity 草稿，
  从正式表二摘要生成总调度数图和绘图脚本。
- 图表与正文的数字由 Codex 对照归档数据核验。本次未运行新的基准实验。
  英文正文和图表待成员审阅后纳入最终报告。

## 2026-11-22：L1 周期调度最小示例

江贶恒的示例于 11 月 22 日提交，以下为随提交保留的 AI 使用记录及本机验证。DeepSeek Harness（deepseek-flash）在 macOS 上协助编写和运行
`experiments/l1-period-minimal`：用 pthread 条件变量模拟论文 §3.3 的周期执行，
以手写调度演示受该案例启发的空指针解引用、释放后使用和重复释放，并用 AddressSanitizer 复核三类错误。
该示例用于教学与机制理解，不产生表一／表二的测量数据，也不进入 claim 证据链。
人工复核待完成。

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-11-22 | DeepSeek Harness (deepseek-flash) | L1 periodical-execution demo, five hand-written schedules, ASan cross-check, README | Pending human review | macOS teaching demo; no benchmark measurements or baseline comparison |

## 2026-11-21：表二 PR 主线同步

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-11-21 | OpenAI Codex | Merged main into the Table 2 branch, reconciled both members' records, checked evidence integrity and statistics, and prepared the pull request | Human review pending | Based on archived experiments, clean-machine rebuild remains pending |

## 2026-11-21：表二提交摘要核查

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-11-21 | OpenAI Codex | Compared commit messages with archived results, corrected the Serial reorder_5 summary, and drafted provenance, member contributions and publication records | Human review pending | Uses archived experiments and existing statistics, summary and documentation correction only |

核对发现 `e0e63d7` 把 Serial reorder_5 简写为与论文一致，现补充其错误调度均值
816.67 对论文 816 的差异，并记录 21 次检出和 3 次未检出。
相关说明见[提交摘要与更正](table2-submission-summary.zh-CN.md)。

## 2026-11-19：表二 reorder 子集（C2）

DeepSeek Harness（deepseek-flash）编写表二配置、运行/导出脚本与测量/对比脚本，
执行 24 次尝试（4 个 reorder × Period/Serial × 3 次），处理一次 300 秒整轮超时
（提高到 600 秒后重跑），并生成表二统计与差异分析。人工复核待完成。见
[表二批次](../results/raw/local-table2-local-comparison-20261118/README.md) 与
[表二差异分析](table2-analysis.md)。

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-11-19 | DeepSeek Harness (deepseek-flash) | Table 2 reorder subset runner, 24 attempts, timeout fix, measurements and comparison | Pending human review | 4 programs, 3 attempts, candidate Serial; not full SCTBench |

## 2026-11-18：阶段 9 控制变量检查

DeepSeek Harness（deepseek-flash）编写并执行两个单因素控制实验：15265 单独重复
（改变交错因素）与同/新 IPC 命名空间重放（改变状态隔离因素），并整理证据与差异分析。
第一次命名空间脚本因 rc=126 失败，已归档失败证据并修正后重跑。人工复核待完成。见
[solo](../results/raw/local-table1-15265-solo-20261118/README.md) 与
[namespace](../results/raw/local-table1-15265-namespace-20261118/README.md)。

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-11-18 | DeepSeek Harness (deepseek-flash) | Two single-factor checks; evidence export; analysis update | Pending human review | n=10 and n=4; environment and driver identity not isolated |

## 2026-11-18：阶段 8 统计与差异分析

DeepSeek Harness（deepseek-flash）根据正式数据生成 Paper vs Ours 表、差异分析与图表，
并更新 claims；没有产生新的实验观测。数值来自 `results/processed/summary.csv`，
判断与局限写入 `docs/analysis.md`；人工复核待完成。见
[Paper vs Ours](../results/processed/table1-paper-vs-ours.md) 与
[差异分析](analysis.md)。

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-11-18 | DeepSeek Harness (deepseek-flash) | Paper vs Ours table, discrepancy analysis, SVG figures, claims verdict | Pending human review | Based on the scoped formal data; no new experiments; 15265 mechanism unresolved |

## 2026-11-18：阶段 7 正式表一 scoped 批次

DeepSeek Harness（deepseek-flash）编写正式配置与 prepare/run/export 脚本，执行 50 次正式尝试
（PERIOD 三例 + Serial 两例，各 10 次尝试，48 次纳入统计），处理 dry-run 中止、`invalid_replay`、证据导出与
`measurements.csv`/`summary.csv` 生成，并整理日志与文档。实验在本机 WSL2（root）执行，
两套驱动与目标哈希、逐次命令和日志均已保存；人工复核待完成。见[正式批次](../results/raw/local-table1-local-runs-20261118-scoped/README.md)。

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-11-18 | DeepSeek Harness (deepseek-flash) | Formal scoped Table 1 runs; 50 attempts and 48 included; invalid-replay handling; evidence export; measurements and descriptive summary | Pending human review | Serial covers 2 of 3 CVEs; 15265 instability documented |

## 2026-11-17：阶段 6 表一 CVE 试跑

DeepSeek Harness（deepseek-flash）审查并修正试跑脚本，执行三个 CVE × 3 次有界试跑、
15265 dry-run 稳定性诊断（10 次最小预算 + 10 次完整搜索）与 1 次补充重放，导出并校验证据、
整理日志与文档。实验在本机 WSL2（root）执行，驱动与目标二进制哈希、逐次命令和日志均已保存；
人工复核待完成。这是试跑，不是正式复现，尚无 Serial 基线。见[主批次](../results/raw/local-table1-cve-pilot-20261117/README.md)。

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-11-17 | DeepSeek Harness (deepseek-flash) | Stage 6 pilot script fixes; 3 CVE × 3 bounded runs; 15265 dry-run diagnostic; bounded supplementary replay; evidence export and logs | Pending human review | 3 attempts per case, PERIOD only, no formal statistics or Serial comparison |

## 2026-11-15：交接核验

阶段记录（刘竞辰）：Codex 创建 experiments/local-ipc-validation，备份并保留当前改动；在独立 Linux 目录与 IPC 命名空间应用组员补丁，实际执行 PERIOD/Serial 候选各一次 reorder_3 搜索和重放。新增观察包装器记录目标退出状态，完整日志/驱动/失败调度及哈希已导出，原文件哈希不变。Git fetch 超时，尚未同步 main。此次实验人工复核待完成；每方法一次，不作正式统计或速度结论。见[验收证据](../results/raw/local-ipc-validation-20261115/README.md)。以下为此前只读检查记录。

Codex 辅助读取 GitHub 固定提交、核对论文与日志、编写交接清单及只读 IPC 检查脚本，并导入署名组员的兼容补丁。实际读取本机 ELF DWARF 并执行补丁 dry-run；未运行新实验、未应用补丁、未代发消息或提交。检查脚本初次编码错误已修复；仓库结构检查通过，人工复核待完成。具体证据见 [阶段 5—6 交接核验](stage5-6-handoff.zh-CN.md)。

## 2026-11-05：更新

<!-- reorder3-compat-20261105 -->

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-11-05 | OpenAI Codex / ChatGPT | Diagnosed IPC layout mismatch; inspected archived ELF DWARF; wrote candidate adaptation, six-run comparison, summary repair and replay helpers; curated evidence and drafted documentation | User executed container commands and backups; six searches completed, both sampled failures replayed with target exit -6; local evidence hashes and repository checks passed; independent team review pending | Single reorder_3 case; candidate Serial correspondence unverified; different period ranges and initialization remain; no speedup or full-paper replication claim |

The initial summary parser missed ANSI-prefixed lines and reported zero schedules. It was corrected using final Round footers without rerunning experiments. Original summaries, logs, correction audit and failed tool attempts were retained in their respective evidence/backup locations.

Same-day scope also includes the earlier Docker reorder_3 search/replay and three native execution batches: ChatGPT assisted with scripts, output interpretation and write-up; the user executed commands and retained evidence. Earlier PERIOD logs remain historical pre-experiments after the IPC mismatch was identified. Final packaging also reviewed the original conversation, preserved failure excerpts, and prepared browser-upload batches; independent team review is still pending.

## 2026-10-28：更新

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-10-28 | OpenAI Codex | Diagnosed Windows servicing; configured WSL2/LLVM/SVF; executed and archived real bounded smoke runs and replays; organized commit candidates | Team review pending; diagnostics and raw observations retained | Initial environment validation only; no formal replication or Serial comparison |

## 2026-10-23 至 2026-10-27：建库与前置检查

| Date | Tool | Assistance | Human verification | Scope limitation |
| --- | --- | --- | --- | --- |
| 2026-10-23 | OpenAI Codex | Paper-selection discussion; initial repository layout, documentation and helper scripts | Pending team review; check outputs are recorded separately | No experimental findings were generated |
| 2026-10-27 | OpenAI Codex | Expanded research workflow; local Windows host preflight, WSL prerequisites, pinned source retrieval and a Linux scheduler probe | Pending team review; observed setup states are saved in environment/records/windows-setup/ | No PERIOD build, smoke-test result or research observation has been produced at this stage |
