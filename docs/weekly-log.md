# 正式进度日志

本文件汇总全组工作，按日期倒序排列，同日按主题分条。本机详细执行历史见[本地推进日志](worklog.zh-CN.md)。

- 日期使用北京时间（UTC+8）。实验日期来自实验记录；Git 提交及合并日期来自仓库历史，两者分别记录。
- Git 的提交时间不单独证明实际推送时间；合并提交可确认材料在该时点已进入目标分支。日志补记不替代按时上传，也不代表助教检查通过。
- 历史条目的状态、计数和下一步反映当时情况。当前实验范围见[首页](../README.md)、[结论边界](claims.md)；根测量表当前为 429 行、77 组，11 月 18 日 scoped 批次为 50 次尝试、48 次纳入统计。
- 11 月 21 日旧表一条目的提交引用有更正说明；实际材料入库记录见 11 月 29 日。报告另行于 12 月 15 日提交，仓库最终检查日期为 12 月 6 日。

## 2026-12-06：交付首页与提交署名勘误

- 首页集中展示两套已验证的环境、已归档的实验结果，以及周报、贡献记录和 AI 使用记录的入口。
- [4f902e0](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/4f902e0c3564efbcc3af8c72b65d88194c10b101) 为吴明阳（`MarkWu1218`）的周报修订。该提交标题的学号多写了一位，正确学号和姓名为 **1240014957 吴明阳**。
- [2cd89c1](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/2cd89c10a96a941f532aa051f3c4b51a50feb39b) 的实际合并人为 **1240014957 吴明阳**。江贶恒是教学示例的原始作者，详见本页 PR #6 勘误。

## 2026-12-06：文档收尾与已知错误更正

- 1240014957 吴明阳集中核对已有归档，补实验入口、个人贡献与历史归档记录，更正深度实验首次错误例外、补丁声明和按批次区分的实验范围。
- 旧试跑对照表的样本口径更正见 docs/analysis.md；不改写原始实验日志、CSV或历史归档校验清单。
- 本轮补齐结果格式、生成脚本入口和历史状态标识，修复成员表格与残留身份状态；教学示例说明收紧为串行手写调度演示，不宣称与论文完整机制等价。
- 独立复算根测量表429行对应的77组统计、深度拓展45组统计，以及正式表一69条记录对应的9组统计，按保存精度核对均值、样本标准差和相关计数，未发现差异；检查本轮修改文档的169处相对链接，未发现缺失目标。
- 本轮为文档与归档数据检查，没有重新运行基准实验或完成干净环境构建验收。刘竞辰独立拓展的原始证据入口仍缺，按当前上传范围如实记录。

- 已完成的收尾提交：[72214bd](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/72214bdf18b41c1e041f1fdd74552bb20781cb0f)、[77d262d](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/77d262df2ca9042e31275c943cc1f6d42962f919)。本轮进一步核对正式日志的日期、遗漏阶段和历史提交引用，只更新收尾分支；未合并收尾分支、未创建版本标签。

## 2026-12-06：PR #6 合并署名更正

- PR #6 的合并提交 `2cd89c10a96a941f532aa051f3c4b51a50feb39b` 实际由 1240014957 吴明阳（MarkWu1218）操作，提交标题误写为 1240014507 罗力汗，现予以更正。
- L1 教学示例的原始代码贡献归 1240013815 江贶恒（jiangkuangheng-sudo），原始提交 `bf9216ab76459b84731011ceabec86afc23012a9` 已保留在 main 的合并历史中。
- 吴明阳本次处理 AI 使用记录冲突并执行合并；本更正不改变原始代码归属，也不改写现有 Git 历史。

## 2026-12-06：刘竞辰交付核对材料入库

- 刘竞辰提交表一、表二和独立拓展的交付核对文档 [7140f2b](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/7140f2b73891f5ab90b9cb61e0db50a7a2c800b4)，吴明阳合并 PR #12，见 [01133e9](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/01133e95ee776937f0cc9dcfe410b0d866a8db93)。
- 刘竞辰另记录了 11 月 20 日的工作负载与搜索深度拓展。12 月 6 日入库的是文字摘要，原始证据路径待补。见[拓展入口](../experiments/extension/README.md)及[交付复核中的 Extension 一行](replication-submission-review.md)。
- 同日江贶恒 L1 示例通过 PR #6 合并 [2cd89c1](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/2cd89c10a96a941f532aa051f3c4b51a50feb39b)；冲突处理提交为 [4a71f6f](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/4a71f6f373ff58005da6f74e97c29aa2fe910f41)、[c022aa1](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/c022aa1e1b639111fbdd6b015b07e3d3e490871d)。署名更正经 PR #13 合并 [349d432](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/349d432b776769b4ad727f9f4389ebcc98fb8cab)，详见同日更正条目。

## 2026-12-03：吴明阳深度拓展实验归档

- 实验执行者：1240014957 吴明阳。实验实际执行日期为 2026 年 11 月 13 日，本次工作为历史材料整理、上传和核对，没有重新运行实验。
- 范围：三个 CVE 的深度 1–5 对照实验，逐轮表保留 45 次完成和 2 次中止记录，中止与替补情况单独说明。
- 新增材料共 133 个文件：127 个原始证据文件、3 份统计 CSV、2 张图和1份实验说明。
- 完整性核对：127 个远端原始文件与本机备份逐文件哈希一致；3 份统计 CSV 和2张图也与本机备份一致。
- 根据逐轮表重新计算统计汇总的样本数、均值和样本标准差，未发现差异。本次核对不等同于重新执行实验或验证全部原始观测。
- 吴明阳通过自己的 GitHub 账号分批提交材料，罗力汗（1240014507）完成合并。
- [实验设置、结果与局限](depth-extension-20261113.md)
- [合并记录](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/df2ba464f16b1177c6bea97b297140dc108a5239)
- 限制：原始 run_depth.sh 尚未在备份中找到；异常观察、重放限制及干净环境复现边界已在实验说明中记录。本批次不与11月21日正式表一实验合并统计。
- AI 辅助范围：定位备份、整理上传批次、文件完整性与统计核对、说明文档草拟。实验执行与本次归档工作分别记录。

## 2026-11-29：表一正式材料入库及表二图表合并

- 吴明阳分批提交 Native、PERIOD、Serial 原始记录、归档清单与驱动来源材料；提交范围 [6695198](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/6695198c3d0e3c84da92bc7fae3121c3c55cfbe6) 至 [483e949](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/483e949419860afe3536624283501a94fcb97d77)，PR #9 由罗力汗合并，见 [a53748a](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/a53748ac67d272e8417dd92b882cc314a04153c6)。
- 罗力汗提交表一处理结果、深度 5 审计、分析和首页入口：[bc115c7](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/bc115c70a5a1650a9300766f8bbb6ab8da4f521b)、[3d05aed](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/3d05aed60697e95695110d97c3a441be93aca52b)、[fd2430c](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/fd2430c984caeaf91a1d63dcd9842a5df763d1ee)、[6527944](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/6527944e242db518930924478344ce6cf9b668ee)；吴明阳合并 PR #10，见 [fc17936](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/fc179363fd272be57acbaadda455d782984aff95)。
- 罗力汗提交表二图表和英文结果草稿 [991cdb6](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/991cdb6ccacd838c98c296d7ee61900236fd46a7)；吴明阳合并 PR #7，见 [249bfc1](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/249bfc16952588fcfa2b18be0324284e61fce65b)。
- 以上日期为提交与合并日期，实验批次日期仍以配置、逐轮表和原始记录为准。11 月 18 日 scoped 批次与 11 月 21 日正式表一批次分别保留，不合并统计。

## 2026-11-22：江贶恒提交 L1 教学示例

- 江贶恒提交 L1 手写周期调度教学示例，原始提交 [bf9216a](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/bf9216ab76459b84731011ceabec86afc23012a9)；此日期为提交日期，不推断实验实际执行日期。
- 该材料于 12 月 6 日通过 PR #6 合入主线。代码归属与合并操作人分别记录；示例的适用范围和验证限制见[示例说明](../experiments/l1-period-minimal/README.md)。

## 2026-11-21：Table 1 最终归档与完整性验收

> 日期与提交号更正（2026-12-06）：本条保留当时的整理记录；正式材料实际入库与合并记录见上方 2026-11-29 条目。原文的 `8c9d1b0`、`82c26c4`、`9e78249` 未在本分支可达的提交历史中找到，不作为本次交付的可核验证据。785 项哈希通过是当时的检查记录，本轮未重新执行该整包校验。

- 完成 Table 1 最终实验材料的分批归档，保留 PERIOD、Serial、Native 的原始实验数据、处理结果及审计证据。
- 吴明阳（1240014957）负责整理并上传 Table 1 实验证据，采用分批提交方式保留原始材料和 Git 历史。
- 罗力汗（1240014507，GitHub：Luolihan663）完成两批材料的 GitHub 提交：
  - Batch-01：3 个 depth-5 审计 CSV，提交 `8c9d1b0`。
  - Batch-02：5 个 Table 1 处理结果及审计文件，提交 `82c26c4`。
- Batch-02 初次上传路径不正确，随后通过补充提交将文件放入 `results/processed/table1-final/`，并清理仓库根目录的重复副本。
- 吴明阳恢复缺失的 `docs/table1-final/README.md`，提交 `9e78249`。
- 使用 `results/audit/table1-final/PACKAGE-SHA256.txt` 核对 GitHub `table1-integration` 分支中的文件：785 条清单记录全部通过 SHA256 验证，失败数为 0。
- 本次完成的是归档完整性验证，不代表所有实验结果均与论文完全一致。实验结论及限制仍以 `docs/claims.md` 和 `docs/analysis.md` 为准。
- 后续工作：完善文档索引、检查实验偏差记录、准备 Presentation 和 Final Report。

## 2026-11-21：表二提交摘要复核

- [PR #5](https://github.com/rileywoodso25232-stack/cs340-period-replication/pull/5) 已发起，目标为 `main`。主线同步提交为 [b16e2e0](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/b16e2e007df7e5acc6fa3e45eb0622602e85be82)，README、AI 使用记录和周报三处冲突已解决，双方记录与原始证据已核对保留。开立记录属当时状态，吴明阳于同日合并，见 [1c038f8](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/1c038f8adfbdccf83435be5cad288032f98a3b58)。
- 摘要与贡献更正已于本日推送，提交为 [0e98854](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/0e9885498246df2abd89ed3a4d19f104a826608c)，已从 GitHub 回读核验。
- 本次按用户要求把主线 9287fe4 合入表二分支，解决 README、AI 使用记录和周报冲突，双方原始证据按来源保留。PR 的说明覆盖本分支累计的 IPC、表一、分析和表二工作。

- 成员为 1240013942 刘竞辰，OpenAI Codex 辅助核查提交正文及归档数据。
- 更正 `e0e63d7` 正文中“Serial reorder_3/5 一致”的表述。reorder_5 的首次与总调度一致，错误调度均值为 816.67，论文为 816，详情见[提交摘要与更正](table2-submission-summary.zh-CN.md)。
- 统一最终批次为 24 次搜索、21 次检出并重放确认、3 次未检出、零超时。C2 保持部分支持，候选驱动和缩小范围的局限保留。
- 补充吴明阳的 IPC 兼容补丁与早期验证基础，以及刘竞辰本机重复对照、统计和差异分析的增量。
- 本周安排发布表二累计分支，拓展与交付整理留待下周。此条为发布安排，实际提交和推送以 Git 历史为准。
- 发布入口为 [experiments/table2-local-comparison](https://github.com/rileywoodso25232-stack/cs340-period-replication/tree/experiments/table2-local-comparison)，主要实验提交为 [e0e63d7](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/e0e63d777b96e534611fd2fd7721326c64cf83b1)。[成员贡献表](team.md)记录组员基础与本机增量，摘要更正在后续提交中明确保留。

## 2026-11-19：表二 reorder 子集（C2）

- 成员：1240013942 刘竞辰；DeepSeek Harness 执行整理，人工复核待完成。
- 范围：CS.reorder_3/4/5/10，Period/Serial 各 3 次（论文 10 次，声明性缩小），
  深度 3、预算 10000、整轮 600 秒；24/24 完成，0 超时。
- 结果：Period reorder_3/4/5 三项与论文完全一致，reorder_10 仅错误 90 vs 89；
  Serial reorder_3 一致、reorder_4 首次 47 vs 37、reorder_5 错误 816.67 vs 816、
  reorder_10 三次未找到（与论文 `%/L/0` 一致）。
- 核心现象复现：线程数增加时 Serial 需要的调度远多于 Period（27→30、100→384、
  225→5040、2350→10000+未找到）。
- C2 判定：partially supported（scoped）；证据
  [表二批次](../results/raw/local-table2-local-comparison-20261118/README.md)、
  [对比表](../results/processed/table2-paper-vs-ours.md)、
  [差异分析](table2-analysis.md)。
- 阶段提交为 `e0e63d7`，日志提交为 `140115b`、`a45a514`。11 月 19 日记录时均为本地状态，后续发布安排见上方 11 月 21 日记录。

## 2026-11-18：阶段 9 控制变量检查

- 成员：1240013942 刘竞辰；DeepSeek Harness 执行整理，人工复核待完成。
- CC1（单独跑 15265，改变是否交错）：9 完成、1 dry-run 中止、0 invalid replay，
  完成轮全部 96/1/首次 11；正式交错批次有 1 invalid replay 和一次错误 3。
  交错可能是因素但 n=10 不定论；dry-run 中止仍出现。
- CC2（同/新 IPC 命名空间重放，改变状态隔离）：4 次可比较，同命名空间确认 3/4，
  新命名空间确认 4/4；这组小样本无法判定状态隔离是否影响罕见早触发，原因仍未确认。
- 首次 CC2 脚本 rc=126 的失败证据已归档，不用于结论。
- 结论写入 `docs/analysis.md`；C1 仍为 partially supported（scoped）。
- 证据：[solo](../results/raw/local-table1-15265-solo-20261118/README.md)、
  [namespace](../results/raw/local-table1-15265-namespace-20261118/README.md)。
- 阶段 8–9 提交为 `2d36326`，日志提交为 `66f32f5`、`60a35e2`，随表二累计分支发布。

## 2026-11-18：阶段 8 统计与 Paper vs Ours

- 成员：1240013942 刘竞辰；DeepSeek Harness 执行整理，人工复核待完成。
- 由 `summary.csv` 生成 `paper_vs_ours.csv`（增加 mode 列）与可读表 `table1-paper-vs-ours.md`：
  18 行中 12 supported、3 partially supported、3 excluded（Serial 15265）。
- 关键差值：Period 7911/9806 三项精确一致；Period 15265 错误调度 1.22（+22.2%）；
  Serial 7911/9806 错误调度 7.9（-1.25%）/4.1（+2.5%）；首次与总调度全部一致。
- C1 判定为 partially supported（scoped）；差异分析写入 `docs/analysis.md`，
  15265 早触发随后完成阶段 9 控制变量检查，具体机制仍未定位。
- 图表：`results/figures/table1-schedules.svg/.png`、`table1-time.svg/.png`。
- 阶段 8 的统计与随后完成的阶段 9 控制检查已一并提交于 `2d36326`。

## 2026-11-18：正式表一 scoped 批次（阶段 7）

- 成员：1240013942 刘竞辰；DeepSeek Harness 执行命令并辅助整理，人工复核待完成。
- 正式配置：深度 5、预算 10000、每组固定 10 次尝试，覆盖 PERIOD 三例及 Serial 的 7911/9806，共 50 次尝试、48 次纳入统计。
- 结果（首次 / 总调度 / 错误调度）：PERIOD 7911 3/19/8（n=9）、9806 6/42/4（n=10）、
  15265 11/96/1.22（n=9，1 次 invalid replay）；Serial 7911 3/19/7.9（n=10）、
  9806 6/42/4.1（n=10）。无超时，深度 5 全部确认。
- 差异：论文称 Period/Serial 在 CVE 基准完全相同；本机 7911/9806 的首次与总调度一致，
  错误调度有 ±1 波动；15265 的 Period 错误数在 1/3 间波动，Serial 候选不可靠故不纳入正式对比。
- 数据：`results/raw/measurements.csv`（288 行）、`results/processed/summary.csv`（30 组）；
  证据：[主批次](../results/raw/local-table1-local-runs-20261118-scoped/README.md)、
  [停止批次 1](../results/raw/local-table1-local-runs-20261118-attempt1-stopped/README.md)、
  [停止批次 2](../results/raw/local-table1-local-runs-20261118-scoped-attempt1-stopped/README.md)。
- 阶段 7 提交为 `a1933be`，随表二累计分支发布。

## 2026-11-17：表一 CVE 本机试跑（阶段 6）

- 成员：1240013942 刘竞辰；DeepSeek Harness 执行命令并辅助整理，人工复核待完成。
- 预建后续阶段分支（table1-local-runs、table2-local-comparison、analysis/local-reproduction、local-extension、report/final-delivery），当前仍在 experiments/table1-cve-pilot。
- 审查并修正试跑脚本：dry-run 的 ASan 中止记为 aborted_at_dry_run 并继续；新增阶段 6 运行、导出、诊断与补充重放脚本。
- 完成表一三个 CVE 的有界试跑：每例 3 次、深度 5、预算 10000、非交互；9/9 搜索完成，8 次批次内重放 + 1 次补充重放确认。
  - CVE-2016-7911：3 / 19 / 8（3 次一致）；CVE-2016-9806：6 / 42 / 4（3 次一致）；CVE-2017-15265：11 / 96 / 1（3 次一致）。
- 15265 的 dry-run UAF 单独诊断：完整搜索 10 次中 4 次 dry-run 中止，完成 6 次均为 96/1/11；最小预算探针 0/10。
- 证据：[主批次](../results/raw/local-table1-cve-pilot-20261117/README.md)、[attempt1](../results/raw/local-table1-cve-pilot-20261117-attempt1-stopped/README.md)、[诊断](../results/raw/local-table1-15265-diagnostic-20261117/README.md)、[补充重放](../results/raw/local-table1-cve-pilot-20261117-replay-supplement/README.md)。
- 这是试跑，不是正式复现：每例 3 次（论文 10 次）、只有 PERIOD、尚无 Serial；正式配置未冻结。
- 阶段 6 提交为 `290f618`，随表二累计分支发布。

## 2026-11-15：本机 IPC 兼容候选验收

- 成员：1240013942 刘竞辰；Codex 执行命令并辅助整理，人工复核待完成。
- 创建 experiments/local-ipc-validation，保留并备份交接改动；本轮 GitHub fetch 超时，尚未同步最新 main。
- 复用吴明阳 IPC 补丁，在独立 Linux 目录与 IPC 命名空间验证。PERIOD 单次搜索 27 调度/6 失败，Serial 候选单次 30/10，均无超时；各首条失败重放确认 reorder_bad.c:80 断言，目标退出 -6，驱动退出 0。
- 保存命令、日志、全部 16 条失败调度、驱动副本、哈希及原文件前后不变检查。[证据](../results/raw/local-ipc-validation-20261115/README.md)。
- 此轮是兼容性验收，不计为新漏洞或正式多次复现；CVE 预实验、组员补证据和正式 Serial 对应关系仍待完成。
- 本机 IPC 验证提交为 `a246883`，随表二累计分支发布。日期核对：本条工作日期按原记录保留为 11 月 15 日；该提交的北京时间为 11 月 16 日 22:20，两者不混写。

## 2026-11-14：Table 1 子集复核与深度 5 检查

- 执行和材料提交人为吴明阳。PR #4 的部分补充提交及刘竞辰的合并发生在北京时间 11 月 15 日凌晨，见 [65c2712](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/65c2712aae568e374a4f98d93d98d4967a000580)、[9287fe4](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/9287fe43e351c650e6d48311e9368062b07f07e6)。
- Table 1 深度 3 复核：三个用例各三轮，九轮全部完成，零超时。逐轮数据见 [复核说明和统计](../results/raw/table1-verification/README.md)。
- 深度 5 检查：十轮尝试，九轮完成，完成轮次零超时。15265 第 2 轮因 ASan 报错中止，保留在逐轮表中，排除出完成轮次统计。十份原始日志已在本地核对 SHA-256，具体驱动版本待核实。见 [深度 5 说明、统计和校验记录](../results/raw/depth5-verification/README.md)。
- 计时口径：7911 的 11 月 13 日原始第 1 轮墙钟时间包含等待按键，排除出耗时比较。原始日志和调度计数保留。组员独立复核待完成。

## 2026-11-13：表 1 子集进展

- 吴明阳已将三个选定用例的 PERIOD 运行记录推送到实验分支，每个用例独立运行三次。
- 已更新根目录 README。统计汇总、论文原值对照和组员复核待完成。

## 2026-11-05：reorder_3 兼容候选驱动对照与失败重放

<!-- reorder3-compat-20261105 -->

- 执行成员：1240014957 吴明阳；容器命令由本人执行，AI 辅助及复核状态见 ai-usage.md。
- 排查旧串行驱动退出码 139；核验目标二进制 DWARF 布局，将双方独立副本的共享内存布局统一为 100/3964/uint16，原文件与失败记录保留。
- 在相同目标、深度参数、运行预算和超时配置下，交替执行双方各三轮：Serial 每轮 30 个调度、10 个失败调度、0 超时；PERIOD 每轮 27 个调度、6 个失败调度、0 超时。
- 双方各重放首轮第一条保存失败调度，均重现 reorder_bad.c:80 的断言，目标退出码 -6；重放驱动退出码均为 0。
- 修正汇总脚本未处理颜色控制码而误记 schedules=0 的问题；原始搜索日志未改变，未为汇总修正重跑实验，原表及修正表均保留。
- 入库材料保留日志、配置、失败调度、源码快照、补丁、许可证与哈希；二进制和缓存保留于完整本地备份。
- 结果及原始证据：[本轮说明](../results/raw/reorder3-compat-20261105/README.md)。
- 限制：本轮为单用例候选驱动验证；双方实际周期范围与初始化逻辑仍不同，不计算加速比，不宣称完整论文 Serial 基线或整体复现完成。多条失败调度不计为多个缺陷。
- 验证：本轮材料复制后仓库检查已通过；本条写入后应再次运行检查。组员独立复核待完成。
- 提交/PR（补记）：11 月 5 日分批材料和收录规则提交已列于下方索引；后通过 PR #3 于 11 月 7 日合并。原文的待提交状态已过时，实际提交与合并分别按历史记录。

### 同日此前完成的预实验与 Native 补充对照

- Docker 单次验证：reorder_3 搜索 27 个调度、6 个失败调度、0 超时，保存失败调度并重放确认第 80 行断言。
- Native 补充对照：三组各 1000 次原生执行，均 0 断言、0 超时、0 其他运行错误；对应旧 PERIOD 三组各 27 个调度、6 个失败调度、0 超时。
- 后续发现旧 Python 驱动数组布局与目标运行时不一致，上述 PERIOD 数据留作历史预实验，不与修复后结果合并。Native 是本次自定义配置，未宣称复现论文全部基线。
- 证据：[Docker 预实验](../results/raw/docker-reorder3-20261105/README.md)、[Native 补充对照](../results/raw/reorder3-native-period-20261105/README.md)。
- 今日提交采用 GitHub 网页分批上传并创建同一个 PR；本地 Git 暂存状态不作为已上传证明。合并记录见下方 11 月 7 日补记。
### 2026-11-07 后续更新

- 11 月 5 日的实验材料已通过 [PR #3](https://github.com/rileywoodso25232-stack/cs340-period-replication/pull/3) 合并至 `main`，罗力汗完成了 PR 审核。

## 2026-11-01：明确分支贡献与材料归属

- 根据组员建议，核对主分支 Docker 环境说明和实际 ASAN 重放日志，区分两条环境路线与两位成员的贡献。
- 将环境 README 改为全组入口，将本机操作说明移入刘竞辰的环境记录；保留全部原始预实验数据，修正过时的“尚未验证”状态。
- 本次为文档澄清，没有新增实验，也没有合并或改写组员的材料。

## 2026-10-28：环境配置与初步运行验收

- 成员：1240013942 刘竞辰；AI 辅助范围见 `docs/ai-usage.md`，组员复核待完成。
- 完成 Windows 组件修复、WSL2/Ubuntu 启动、固定版本工具链构建及 SCHED_DEADLINE 探测。
- 重复验证：刘竞辰在本机 WSL2 直接构建环境完成 doubleFree 搜索与重放：6 个调度、4 个失败调度、0 超时，ASAN 确认 double-free。与吴明阳 Docker 路线形成另一环境的验证证据，不计为新增缺陷。
- 新增预实验：reorder_3 三次独立运行均为 27 个调度、6 个失败调度、0 超时；首轮保存的失败调度重放确认预期断言失败。
- 补充产出：工具链构建日志、依赖版本、SCHED_DEADLINE 探测及 CRLF 换行修改记录。
- 解决 CRLF 脚本错误；保留修改清单、版本及真实观测。试错临时文件留本机归档，提交整理后的最终说明。
- 下一步：固定研究范围并验证 Serial；本轮不作为正式论文结果。
- 提交与推送（补记）：环境成果提交为 [`1855a7c`](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/1855a7cdd85e96803a6c8fcc7f20f70378f0cad3)。随后通过 PR #2 于 11 月 1 日合并，见下方提交索引；不再视为待提交材料。

## 2026-10-27：吴明阳环境与 smoke-test 材料入库

- 吴明阳提交 PERIOD 环境证据 [f09df25](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/f09df25b96f813660139d531c94be3c0e0da62e7)、编码修正 [6f782dd](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/6f782dda33858b6aa825c623a9a9b68571543fcc)、doubleFree 重放日志与调度 [e38562f](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/e38562fec33a44bb41e7d48c83a84a2439e8d323)；随后合入环境和 smoke-test 材料 [675334a](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/675334afe6be33004b60b5e4a9ea7664632204c7)，更新上传状态 [a505129](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/a50512908570d2019b9ce317d39f0e99655ee6b9)。
- 刘竞辰提交本机环境检查与 WSL 前置配置 [646866e](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/646866e6bd9d9f4f5fca0c7709807954bb643f74)；当时仍等待重启，后续构建和运行结果另见 10 月 28 日条目。

## Initial setup - 2026-10-23

- Prepared a project layout, scoped claims, evidence templates and collaboration guide.
- Recorded a fixed upstream commit and preserved the original MIT license.
- Prepared helpers for environment capture, source retrieval and statistical summaries.
- AI assistance: scaffold preparation; see `docs/ai-usage.md`.
- Verification: repository structure/configuration/link checks and helper smoke checks passed;
  see `docs/scaffold-verification.md`. GitHub commits provide the push evidence.
- No PERIOD environment, benchmark run, reproduction result or extension is complete.

## 提交索引（截至本轮核对前）

以下索引覆盖本轮读取的收尾分支全部 88 个可达提交，从建库到 `5726ec0`，用于核对日期与内容是否遗漏。时间取 Git committer 字段并转换为北京时间，不等同于实验执行时间或推送时间。合并标题中的 PR #6 操作人误署名，按上方更正条目解释；原始提交标题不改写。本次交叉核对的提交由 GitHub 历史继续记录。

<details>
<summary>展开完整提交日期、标题和链接</summary>

| 提交时间（北京时间） | 提交 | 原始提交标题 |
| --- | --- | --- |
| 2026-10-23 17:10 | [8f23464](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/8f2346461b2b7eac1e1730b8904c0c38157c9976) | 1240013942 刘竞辰: define PERIOD replication scope and repository entry point |
| 2026-10-23 17:11 | [84dfb8f](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/84dfb8f341dcbbb808ec746947b362d4c0b848e1) | 1240013942 刘竞辰: add experiment workspace, evidence templates and verified helper scripts |
| 2026-10-23 17:35 | [4eedd21](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/4eedd2125e62bd7c3f122dd2f366d90b7292979d) | 1240013942 刘竞辰: 将全部 README 改为中文并细化日常协作指南 |
| 2026-10-27 18:09 | [f09df25](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/f09df25b96f813660139d531c94be3c0e0da62e7) | 1240014957 吴明阳: add PERIOD environment setup evidence |
| 2026-10-27 18:12 | [6f782dd](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/6f782dda33858b6aa825c623a9a9b68571543fcc) | 1240014957 吴明阳: fix setup README encoding |
| 2026-10-27 18:15 | [e38562f](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/e38562fec33a44bb41e7d48c83a84a2439e8d323) | 1240014957 吴明阳: add doubleFree replay log and schedules |
| 2026-10-27 18:22 | [675334a](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/675334afe6be33004b60b5e4a9ea7664632204c7) | 1240014957 吴明阳: merge PERIOD setup and smoke-test evidence |
| 2026-10-27 18:27 | [a505129](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/a50512908570d2019b9ce317d39f0e99655ee6b9) | 1240014957 吴明阳: update evidence upload status |
| 2026-10-27 20:23 | [646866e](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/646866e6bd9d9f4f5fca0c7709807954bb643f74) | 1240013942 刘竞辰: 记录本机环境检查及 WSL 前置配置，等待重启 |
| 2026-10-28 13:57 | [1855a7c](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/1855a7cdd85e96803a6c8fcc7f20f70378f0cad3) | 1240013942 刘竞辰: 完成本机PERIOD环境配置与小实验验证 |
| 2026-11-01 19:13 | [b3e9fca](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/b3e9fcaacbb0347480837ee17030e9a5f5f95407) | 1240013942 刘竞辰: 明确两套环境验证材料、成员贡献及预实验范围 |
| 2026-11-01 19:26 | [f619615](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/f61961571e7d842f0ed5e93bee1dbf486da8e60f) | Merge pull request #2 from rileywoodso25232-stack/环境搭建 |
| 2026-11-05 18:49 | [ee87c8e](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/ee87c8e3cc03a4b0fadd8cdf8a1885b4d3f1de86) | 1240014957 吴明阳: 上传今日实验材料（1/3） |
| 2026-11-05 18:52 | [32936fe](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/32936fee1924e6d897ef4375b7e665d6c2a88467) | 1240014957 吴明阳: 上传今日实验材料（2/3） |
| 2026-11-05 18:54 | [5d14fee](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/5d14fee01a2b21a5ffee169beff2611eaefb8027) | 1240014957 吴明阳: 上传今日实验材料（3/3） |
| 2026-11-05 18:59 | [3409135](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/3409135b2392c9cafba4e43af4ed92f6b45d3e5f) | 1240014957 吴明阳: 补齐实验材料换行属性 |
| 2026-11-05 19:00 | [0cb6d34](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/0cb6d34d603f1feca10e8be6c3400fd4941fa0af) | 1240014957 吴明阳: 补齐实验材料换行属性 |
| 2026-11-05 19:00 | [76bab65](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/76bab6599865627a8b889a1f3e08ea1f8328f8b8) | 1240014957 吴明阳: 补齐实验材料换行属性 |
| 2026-11-05 19:01 | [1631b18](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/1631b18ed88122dc77d60caa2dad99678a541a3f) | 1240014957 吴明阳: 补齐失败调度收录规则 |
| 2026-11-07 18:33 | [ade4787](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/ade47875e03e524b99c45b8c9b0531c2a8fcc5fe) | Merge pull request #3 from rileywoodso25232-stack/experiments/reorder3-docker-validation |
| 2026-11-13 18:57 | [61baa7a](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/61baa7a01be99a7ec3824be0876ef99ceb744b79) | 1240014957 吴明阳: add Table 1 CVE PERIOD runs (3 subjects x 3 runs) |
| 2026-11-13 19:36 | [d115e66](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/d115e66f39ca46e8d6142788fe13cf9dd0ae4469) | 1240014957 吴明阳: 更新表 1 子集实验进度 |
| 2026-11-13 19:43 | [f819964](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/f8199640a272fc678a0a52953d6ebae02c2ec2ee) | 1240014957 吴明阳: 更新中文上手指南的实验进度 |
| 2026-11-13 19:44 | [53c5634](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/53c56349bbcbdfa7c23374bce1c110e1326c5d56) | 1240014957 吴明阳: 补充表 1 子集周报 |
| 2026-11-13 19:47 | [c5e4745](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/c5e47455a118be3cf95d1e3a9e4a2d4567299050) | 1240014957 吴明阳: 更新 README 的环境验证状态 |
| 2026-11-14 23:19 | [1fa3ea6](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/1fa3ea63365117f8466de7ac1a3b99cae53f667b) | 1240014957 吴明阳:补充 Table 1 与深度 5 复核材料 |
| 2026-11-14 23:25 | [a56500c](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/a56500cecb71f7ae8f565006841f42c6e9201c3f) | 1240014957 吴明阳：Revise README with latest testing updates and references |
| 2026-11-14 23:26 | [4f902e0](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/4f902e0c3564efbcc3af8c72b65d88194c10b101) | 11240014957 吴明阳:Revise weekly log for clarity and new updates |
| 2026-11-14 23:43 | [aacefd4](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/aacefd4de07fe59d14ac3621aa51f20a1fe36d9c) | 1240014957 吴明阳:Update README with driver details and execution clarification |
| 2026-11-14 23:45 | [0164c8a](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/0164c8a78a1ff43aa3ec5c69544d95cc01e1c3d2) | 1240014957 吴明阳:Document original timing for CVE-2016-7911 |
| 2026-11-15 01:06 | [43f98db](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/43f98db3e9e4d5af62a400e0ac618ae4dcf62fc3) | 1240014957 吴明阳：update run3.sh |
| 2026-11-15 01:07 | [b49854a](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/b49854a7453fd6e388f60e39fe5be7f8b28f96a2) | 1240014957 吴明阳:Enhance error checking and cleanup in run3.sh |
| 2026-11-15 01:12 | [a00d59c](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/a00d59cb5c5966a25a658b45aff0de6d4da527a2) | 1240014957 吴明阳:Improve safety checks and archiving in run3.sh |
| 2026-11-15 02:38 | [65c2712](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/65c2712aae568e374a4f98d93d98d4967a000580) | 1240014957 吴明阳:Revise README for depth-5 verification details |
| 2026-11-15 02:43 | [9287fe4](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/9287fe43e351c650e6d48311e9368062b07f07e6) | Merge pull request #4 from rileywoodso25232-stack/data/table1-cve-2026-11-13 |
| 2026-11-16 22:20 | [a246883](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/a2468838ffbfc88da9ba0c001c8738a5f918445c) | 1240013942 刘竞辰: 保存交接核验与本机IPC兼容搜索重放证据 |
| 2026-11-17 23:44 | [290f618](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/290f618ae2cc20e44738c691f91186d4af2c955a) | 1240013942 刘竞辰: 完成表一CVE本机试跑与15265稳定性诊断 |
| 2026-11-18 22:42 | [a1933be](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/a1933be58cb57f7b55cfe187833d4dac83787693) | 1240013942 刘竞辰: 完成表一正式scoped复现与统计 |
| 2026-11-18 22:57 | [2d36326](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/2d36326b64177596d529f40c2b75a481c948f211) | 1240013942 刘竞辰: 完成表一Paper对比与15265控制变量分析 |
| 2026-11-18 22:57 | [66f32f5](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/66f32f523e67028a85ab58fa89199da50003a132) | 1240013942 刘竞辰: 记录分析分支已提交状态 |
| 2026-11-18 22:57 | [60a35e2](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/60a35e23ec2ed0d763367e1cbb440eb0ab2ac07a) | 1240013942 刘竞辰: 记录分析分支控制变量与提交状态 |
| 2026-11-19 00:29 | [e0e63d7](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/e0e63d777b96e534611fd2fd7721326c64cf83b1) | 1240013942 刘竞辰: 完成表二reorder子集复现与C2分析 |
| 2026-11-19 00:29 | [140115b](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/140115bc178c471d3c9f0c4122abe0a380ea2e68) | 1240013942 刘竞辰: 记录表二已提交状态 |
| 2026-11-19 00:29 | [a45a514](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/a45a51407de358d0afc9dab5b8082441ecbe7720) | 1240013942 刘竞辰: 补充表二日志提交状态 |
| 2026-11-21 20:05 | [0e98854](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/0e9885498246df2abd89ed3a4d19f104a826608c) | 1240013942 刘竞辰: 更正表二摘要并补充贡献与复核记录 |
| 2026-11-21 20:21 | [b16e2e0](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/b16e2e007df7e5acc6fa3e45eb0622602e85be82) | 1240013942 刘竞辰: 同步主线并整理表二 PR 的双方记录 |
| 2026-11-21 20:24 | [f53bc9a](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/f53bc9a42735f8f0e90b8862c867bcd1cd746ba1) | 1240013942 刘竞辰: 记录表二 PR 与主线同步结果 |
| 2026-11-21 20:52 | [1c038f8](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/1c038f8adfbdccf83435be5cad288032f98a3b58) | 1240014957 吴明阳: 合并刘竞辰表二复现与分析成果（PR #5） |
| 2026-11-22 21:38 | [bf9216a](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/bf9216ab76459b84731011ceabec86afc23012a9) | 1240013815 江贶恒: add L1 periodical-scheduling minimal reproduction |
| 2026-11-29 14:14 | [991cdb6](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/991cdb6ccacd838c98c296d7ee61900236fd46a7) | 1240014507 罗力汗: add Table 2 figure and English results |
| 2026-11-29 17:03 | [249bfc1](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/249bfc16952588fcfa2b18be0324284e61fce65b) | 1240014957 吴明阳: 合并表二图表与英文结果草稿（PR #7） |
| 2026-11-29 18:37 | [6695198](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/6695198c3d0e3c84da92bc7fae3121c3c55cfbe6) | 1240014957 吴明阳: Add Table 1 archive documentation and driver provenance |
| 2026-11-29 18:39 | [c5a9df0](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/c5a9df0e3eaedf93c074bbc18253563a47874702) | 1240014957 吴明阳: Add Table 1 archive checksum manifests |
| 2026-11-29 18:41 | [e06b137](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/e06b137aacbf861ecebc7d0a8800a98513acdc38) | 1240014957 吴明阳: Add Native Table 1 records for 9806 and 15265 |
| 2026-11-29 18:44 | [4fac1a4](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/4fac1a43c217841dd7ebaffd44ec2cf23f6eab36) | 1240014957 吴明阳: Add Native Table 1 records for 7911 groups 1 and 2 |
| 2026-11-29 18:47 | [8b1109b](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/8b1109bea8bbe56212451e3f24d790df3cba58d8) | 1240014957 吴明阳: Add Native Table 1 records for 7911 group 3 and probe |
| 2026-11-29 18:50 | [ff657fa](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/ff657fafcf9aa963147989d5aa42c61350f014fe) | 1240014957 吴明阳: Add PERIOD Table 1 setup and trial records |
| 2026-11-29 18:56 | [b287ae5](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/b287ae5cdef0a4434d7f4185aa8af21cd16a8c65) | 1240014957 吴明阳: Add formal PERIOD Table 1 records for 15265 |
| 2026-11-29 18:59 | [730f1ee](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/730f1eef85710d9b1abe2bc605f40b7e49875d31) | 1240014957 吴明阳: Add formal PERIOD Table 1 records for 9806 runs 1 to 5 |
| 2026-11-29 19:01 | [c076f53](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/c076f53eef831e7044c081d8be3cb25e6ef2780a) | 1240014957 吴明阳: Add formal PERIOD Table 1 records for 9806 runs 6 to 10 |
| 2026-11-29 19:04 | [f8268b6](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/f8268b697aaa7f912cf5884c2fab333a6446f5d4) | 1240014957 吴明阳: Add formal PERIOD Table 1 records for 7911 runs 1 to 5 |
| 2026-11-29 19:07 | [3cc147e](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/3cc147e37b594d675b5470a6db5ac5c401ac817f) | 1240014957 吴明阳: Add formal PERIOD Table 1 records for 7911 runs 6 to 10 |
| 2026-11-29 19:10 | [3aba71f](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/3aba71fa4aea5369493ef5080b41e98c99670dfc) | 1240014957 吴明阳: Add Serial Table 1 drivers and 15265 records |
| 2026-11-29 19:15 | [cb6e231](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/cb6e23134e03d537edf657569ad5d2ddcf4841e3) | 1240014957 吴明阳: Add Serial container records for 9806 and 7911 attempts 1 to 3 |
| 2026-11-29 19:18 | [483e949](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/483e949419860afe3536624283501a94fcb97d77) | 1240014957 吴明阳: Add Serial container records for 7911 attempts 4 to 10 |
| 2026-11-29 19:25 | [a53748a](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/a53748ac67d272e8417dd92b882cc314a04153c6) | 1240014507 罗力汗: Merge Table 1 replication evidence archive (#9) |
| 2026-11-29 19:29 | [bc115c7](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/bc115c70a5a1650a9300766f8bbb6ab8da4f521b) | 1240014507 罗力汗: Add Table 1 processed results |
| 2026-11-29 19:30 | [3d05aed](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/3d05aed60697e95695110d97c3a441be93aca52b) | 1240014507 罗力汗: Add PERIOD Table 1 depth-5 audit results |
| 2026-11-29 19:31 | [fd2430c](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/fd2430c984caeaf91a1d63dcd9842a5df763d1ee) | 1240014507 罗力汗: Update Table 1 analysis and documentation |
| 2026-11-29 19:31 | [6527944](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/6527944e242db518930924478344ce6cf9b668ee) | 1240014507 罗力汗: Link the Table 1 results and archive in README |
| 2026-11-29 19:36 | [fc17936](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/fc179363fd272be57acbaadda455d782984aff95) | 1240014957 吴明阳: Merge Table 1 results and analysis (#10) |
| 2026-12-03 12:23 | [d527bca](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/d527bca75ddaf88b1b52e548479281175d6525e1) | 1240014957 吴明阳: add depth extension evidence (batch 1/2) |
| 2026-12-03 12:26 | [022fd7a](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/022fd7a6a817c2bd5890d39b4a69554577fff015) | 1240014957 吴明阳: add depth extension evidence (batch 2/2) |
| 2026-12-03 12:30 | [db0d21c](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/db0d21c40a9e07cf0b9bf95fe5d02059a7b4da97) | 1240014957 吴明阳: add depth extension statistics |
| 2026-12-03 12:31 | [ab864fa](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/ab864fa0297218330ea4171905c292a512ac99ca) | 1240014957 吴明阳: add depth extension figures |
| 2026-12-03 12:34 | [09a6699](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/09a66993944250970490914e55384d6be9984ad8) | 1240014957 吴明阳: document depth extension results and limitations |
| 2026-12-03 12:39 | [df2ba46](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/df2ba464f16b1177c6bea97b297140dc108a5239) | 1240014507 罗力汗: merge depth extension experiment archive by 吴明阳 |
| 2026-12-06 12:46 | [7140f2b](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/7140f2b73891f5ab90b9cb61e0db50a7a2c800b4) | 1240013942 刘竞辰: 核对表一、表二和拓展实验的交付记录 |
| 2026-12-06 13:53 | [01133e9](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/01133e95ee776937f0cc9dcfe410b0d866a8db93) | 1240014957 吴明阳: merge 刘竞辰's replication submission review |
| 2026-12-06 13:55 | [4a71f6f](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/4a71f6f373ff58005da6f74e97c29aa2fe910f41) | 1240014957 吴明阳: reconcile AI records for L1 demo merge |
| 2026-12-06 13:56 | [c022aa1](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/c022aa1e1b639111fbdd6b015b07e3d3e490871d) | 1240014957 吴明阳: merge main into L1 demo and preserve both AI records |
| 2026-12-06 13:58 | [2cd89c1](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/2cd89c10a96a941f532aa051f3c4b51a50feb39b) | 1240014507 罗力汗: merge 江贶恒's L1 periodical-scheduling demo |
| 2026-12-06 14:03 | [e46b2cb](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/e46b2cb9071c346cacf28d0364485fd40770d627) | 1240014957 吴明阳: correct PR 6 merge attribution and preserve original authorship |
| 2026-12-06 14:07 | [349d432](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/349d432b776769b4ad727f9f4389ebcc98fb8cab) | 1240014507 罗力汗: merge PR 6 attribution correction |
| 2026-12-06 14:12 | [72214bd](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/72214bdf18b41c1e041f1fdd74552bb20781cb0f) | 1240014957 吴明阳: reconcile final documentation and correct archived result descriptions |
| 2026-12-06 14:21 | [77d262d](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/77d262df2ca9042e31275c943cc1f6d42962f919) | 1240014957 吴明阳: complete branch documentation cleanup and verify archived statistics |
| 2026-12-06 14:29 | [507b1be](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/507b1be1d74f15672e9ed221cd124f726d055d8b) | 1240014957 吴明阳: reconcile official log dates and complete commit index |
| 2026-12-06 14:29 | [5726ec0](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/5726ec0300629256570eaff37ebe4933072a098f) | 1240014957 吴明阳: clarify historical log submission status and IPC date |

</details>
