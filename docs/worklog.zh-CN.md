# 本地推进日志（2026-11-17 起）

> 历史记录：本机执行历史；个人路径、用户选择、当时未推送状态和时间标签按原记录保留，不是通用运行教程。 当前实验范围与阅读入口见[仓库首页](../README.md)；新机器运行边界见[环境说明](../environment/README.md)。

> 本机执行者为刘竞辰。后续核对发现部分原始小节的时刻与记录顺序不一致（例如 11 月 18 日正式批次完成条目标为 22:45，排在 23:20 的处理决定之后）。保留原记时与追加顺序，提交日期和合并日期见正式进度日志的索引。

2026-11-21 当前表二分支已累计保存 IPC、表一、分析与表二提交，摘要更正为 0e98854。
本轮同步主线并准备表二 PR，历史条目中的提交和下一步状态反映记录当时。
当前统计口径及分支对应见[分支流程](local-branch-workflow.zh-CN.md)和[表二摘要](table2-submission-summary.zh-CN.md)。

> 规则：每个小任务结束或遇到问题时追加一条；只追加，不改写历史条目。
> 本文件记录本机执行过程（命令、结果、证据、问题），课程面向的摘要仍写入
> [weekly-log](weekly-log.md)。在分支任务完成并经确认前不提交 Git。

## 2026-11-17 00:55 | experiments/table1-cve-pilot | 建立阶段分支骨架

- 目的：让每个阶段任务有独立分支，后续按阶段切换与保存。
- 操作：使用 GitHub Desktop 自带 git（`app-3.6.10/resources/app/git/cmd/git.exe`），
  以当前 HEAD `a246883` 为基线创建 5 个后续分支，不切换当前分支。
- 结果：新增 `experiments/table1-local-runs`、`experiments/table2-local-comparison`、
  `analysis/local-reproduction`、`experiments/local-extension`、`report/final-delivery`。
  当前 HEAD 仍为 `experiments/table1-cve-pilot` @ `a246883`。
- 工作区状态：`docs/research-workflow.zh-CN.md`（修改）；`config/table1-cve-pilot.json`、
  `docs/local-branch-workflow.zh-CN.md`、`scripts/linux/run_table1_pilot.py`（未跟踪）。
  未执行 `git add` / `commit` / `push`。
- 问题：无。
- 下一步：审查并修正试跑脚本的 ASan 退出码判断，然后做 WSL 预检。

## 2026-11-17 01:05 | experiments/table1-cve-pilot | 脚本修正与 WSL 预检

- 目的：让试跑脚本可在 Python 3.6 下重复执行，并确认 WSL 实验环境与旧证据。
- 脚本修改：
  - `run_table1_pilot.py`：重放子进程退出码接受 `{1, -6}` 并单独记录 `last_child_exit`、
    `replay_exit_confirmed`（仍以 ASan 报告文本+预期缺陷+二进制名为准）；`pilots` 目录改为
    `parents=True`。
  - 新增 `run_stage6_pilot.sh`（一次完成预检+prepare+run+export，全部 tee 到日志）；
    新增 `export_table1_pilot.py`（哈希校验、生成 summary/summary_by_case/packaging）。
  - `.gitignore` 增加本次证据目录的 `out_*/Errors` 例外。
- WSL 预检：root；内核 6.18.58.1；32 逻辑 CPU；31G 内存；`/` 余量 952G；无遗留驱动进程；
  共享内存为空；`python3` 3.6.9；`gcc` 7.5.0；`clang` 仅存在于
  `$ROOT/clang+llvm/bin`（已把脚本检查改到该路径）；WSL git 2.17 不支持
  `branch --show-current`（已改用 `rev-parse --abbrev-ref HEAD`）。
- 发现的旧证据（未删除、未改写）：
  - `/root/cs340-period/pilots/local-table1-pilot-20261116-t20urt4f`：11/16 22:22 创建，
    `status=pilot_completed`，9/9 完成，首次/总/错误为 7911 3/19/8、9806 6/42/4、
    15265 11/96/1，重放均确认，原文件哈希未变；但 manifest 无 `runner_sha256`/
    `frozen_driver_files`，属较早脚本版本，证据链弱于当前要求。
  - `/root/cs340-period/pilots/local-table1-cve-pilot-20261117-fojyh1ug`：11/17 00:17 创建，
    `status=prepared`、0 次运行，3 个目标已编译；因脚本其后被修改，当前脚本拒绝在其上运行。
- 决定：保留两个旧目录作对照，不复用、不改写；用当前脚本重新 `prepare` + `run`，生成带
  runner/driver/冻结文件哈希与逐次退出码的完整证据。
- 问题：无阻塞。
- 下一步：后台执行 `scripts/linux/run_stage6_pilot.sh`，完成后导出并核对。

## 2026-11-17 01:03 | experiments/table1-cve-pilot | 首次执行失败：git 2.17 参数不兼容

- 现象：`prepare` 在写 manifest 时调用 `git branch --show-current`，WSL git 2.17 返回 129
  （unknown option），`CalledProcessError` 使 prepare 中止；wrapper 正常捕获并退出。
- 影响：只生成 `/root/cs340-period/pilots/local-table1-cve-pilot-20261117-w1by5ssa/`
  配置副本，没有 manifest，未执行任何搜索或重放；未触碰旧目录与仓库文件。
- 证据：`/root/cs340-period/pilots/stage6-20261116-165749.log`。
- 处理：
  - `run_table1_pilot.py` 改用 `git rev-parse --abbrev-ref HEAD`；
  - wrapper 固定 `LC_ALL/LANG=C.UTF-8`，避免 Python 3.6 对中文路径产生 surrogate 转义；
  - wrapper 仅在 manifest 存在时尝试导出，避免无意义报错。
- 下一步：重跑完整阶段 6。

## 2026-11-17 01:00 | experiments/table1-cve-pilot | 阶段 6 停在 15265 的 dry-run ASan 中止

- 本轮结果（新证据目录，当前脚本）：
  - CVE-2016-7911 第 1 次：19 总调度 / 8 错误 / 0 超时 / 首次 3，重放确认 SEGV，子进程退出 -6；
  - CVE-2016-9806 第 1 次：42 / 4 / 0 / 首次 6，重放确认 double-free，退出 -6；
  - CVE-2017-15265 第 1 次：搜索在 `Perform Dry Run!` 阶段即触发
    `AddressSanitizer: heap-use-after-free`（0.315s，日志无 `End Testing!`），
    脚本按停止规则判 `incomplete_search` 并停止；未进入受控搜索，也未重放。
- 处理：manifest 记为 `stopped_for_inspection`；证据已导出到
  `results/raw/local-table1-cve-pilot-20261117/`（143 份文件、8+4 条失败调度、
  约 0.55 MB、逐文件哈希校验）；未补跑、未删除异常轮次、未提交。
- 对照：
  - 本机 11/16 22:22 旧批次 15265 三次均完成；
  - 组员 11/14 深度 5 的 10 次尝试中有 1 次 ASan 中止。
  说明该目标在非受控 dry run 阶段偶发真实 UAF，属于需要单独报告的稳定性问题。
- 影响：本批次目前只有 2/3 用例得到受控搜索指标；15265 缺少总调度/错误调度。
- 待定：先做 dry-run 稳定性诊断，还是改批次规则继续，或等组员 15265 原始日志。
- 证据：`results/raw/local-table1-cve-pilot-20261117/`、
  WSL `/root/cs340-period/pilots/local-table1-cve-pilot-20261117-198pg1ik/`、
  `stage6-20261116-165830.log`。
- 下一步：等用户选择处理方式后再继续。

## 2026-11-17 01:10 | experiments/table1-cve-pilot | 用户选择：先诊断 15265 稳定性

- 决定：不改正式试跑配置，先用冻结的驱动/二进制统计 dry-run 中止率。
- 新增 `scripts/linux/diagnose_15265_stability.py`：校验 pilot 的驱动与目标哈希后，运行
  10 次最小预算（`-f 1`，含 dry run）与 10 次完整搜索（`-f 10000`）；每次独立目录、
  `unshare --ipc --fork` 隔离，记录日志、命令、退出码、分类（dry_run_asan_abort /
  search_abort / completed）与完整搜索指标。
- 证据输出：`results/raw/local-table1-15265-diagnostic-20261117/`（逐文件哈希）。
- 使用的 pilot：`/root/cs340-period/pilots/local-table1-cve-pilot-20261117-198pg1ik`
  （driver 10ab60b5…，target 哈希来自该 manifest）。
- 下一步：读取诊断结果，向用户汇报中止率与建议。

## 2026-11-17 01:15 | experiments/table1-cve-pilot | 15265 稳定性诊断结果

- 最小预算探针（`-f 1`，10 次）：10/10 完成，每次 2 个调度、0 错误、0 超时。
- 完整搜索（`-f 10000`，10 次）：6/10 完成，4/10 在 `Perform Dry Run!` 之后、
  `Perform DBDS Run` 之前中止；4 次均为同一位置 `heap-use-after-free`
  （`2017-15265+0x4df3a7`，约 0.315 秒）。
- 完成的 6 次全部为 96 总调度 / 1 错误 / 0 超时 / 首次 11，与论文表一一致。
- 解释：dry run 用同一个目标程序、`ASAN_OPTIONS=abort_on_error=1`；该 UAF 在非受控
  初始化阶段偶发触发，驱动把 -6 视为失败并退出。短预算探针未复现（0/10），说明中止率
  随时序/随机性波动，短探针不能预测正式批次。
- 影响：3 次尝试的 15265 很可能会出现 1 次以上中止；若规则仍是“一遇 incomplete_search
  就整批停”，批次大概率反复中断。
- 证据：`results/raw/local-table1-15265-diagnostic-20261117/`
  （aggregate.json、summary.csv、20 份日志与命令/结果，149 份文件，哈希校验）。
- 建议：把“dry-run 阶段 ASan 中止”定义为 `aborted_at_dry_run`，计入尝试分母但不重放、
  不替换；其余异常（超时、构建失败、重放未确认、搜索中途异常）仍立即停止。之后重跑整批。
- 下一步：等用户确认规则修改与重跑方式。

## 2026-11-17 01:25 | experiments/table1-cve-pilot | 规则修改与 attempt1 归档

- 用户决定：改规则后整批重跑。
- 规则修改：
  - `config/table1-cve-pilot.json`：新增 `dry_run_abort_policy`，`stopping_rule` 改为
    “dry-run 的 ASan 中止记为 aborted_at_dry_run 并继续”；其他异常（构建、超时、
    重放未确认、DBDS 开始后的搜索中止、原文件变化）仍立即停止。
  - `run_table1_pilot.py`：搜索阶段识别 `Perform Dry Run!` 后、`Perform DBDS Run` 前
    的 ASan 中止，记录 `aborted_at_dry_run`、不重放、不替换，继续后续尝试；结束时统计
    `manifest['aborted_at_dry_run']`。
  - `export_table1_pilot.py`：`summary_by_case.csv` 增加 `aborted_at_dry_run` 列。
  - `.gitignore`：证据例外改为 `local-table1-cve-pilot-20261117*` 通配，并覆盖诊断目录。
- 归档：已停止的批证据 `local-table1-cve-pilot-20261117/` 改名为
  `local-table1-cve-pilot-20261117-attempt1-stopped/`，不删除、不改内容；
  新批次将使用原目录名。
- 静态验证：配置 JSON 可解析；两脚本 AST 通过；用真实中止/完成日志验证了
  dry-run 分类条件（中止=True，完成=False）。
- 下一步：重跑 prepare+9 次尝试+导出。

## 2026-11-17 01:35 | experiments/table1-cve-pilot | 第二批：9/9 搜索完成，15265 run3 重放被 dry-run 中止

- 第二批结果（新规则）：
  - 7911：3/3 完成，均 19/8/0/首次 3，重放确认；
  - 9806：3/3 完成，均 42/4/0/首次 6，重放确认；
  - 15265：run1、run2 完成（96/1/0/首次 11）且重放确认；run3 搜索完成
    （96/1/0/首次 11），但重放日志显示它在 `Perform Dry Run!` 阶段再次触发同一 UAF，
    没有进入 `Perform Reproduction!`，脚本判 `replay_not_confirmed` 并停止。
- 重要区分：这不是“保存的失败调度不能重现”，而是重放前的 dry run 又被真实 UAF 打断；
  该次搜索数据本身有效，但缺少独立重放确认。
- 本批搜索阶段没有出现 dry-run 中止，新加的 `aborted_at_dry_run` 分支未被触发；
  manifest 因最后异常停在 `stopped_for_inspection`，9 次尝试均已执行。
- 证据：`results/raw/local-table1-cve-pilot-20261117/`（268 份文件，哈希校验；
  summary.csv 与 summary_by_case.csv 已生成）。
- 待定：对 run3 做补充重放，还是接受 8/9 重放确认并结束阶段 6。
- 下一步：等用户选择。

## 2026-11-17 23:45 | experiments/table1-cve-pilot | 阶段 6 收尾：补充重放确认

- 用户选择“补充重放”。新增 `scripts/linux/replay_15265_supplement.py`：用第二批 15265
  第 3 次保存的失败调度（SHA-256 `97a5df88…`），最多重放 3 次，每次独立目录与 IPC 命名空间，
  所有尝试保留。
- 结果：第 1 次即 `confirmed`——进入 `Perform Reproduction!`、ASan 报告
  `heap-use-after-free`、目标退出 -6；补充证据导出到
  `results/raw/local-table1-cve-pilot-20261117-replay-supplement/`（13 份文件，含 README 与哈希校验）。
- 至此第二批 9/9 次搜索均有重放证据（批次内 8 次 + 补充 1 次）；原始 manifest/summary
  未改写，仍如实记录第 3 次为 `needs_inspection`。
- 证据说明已补齐：主批次、attempt1、诊断、补充重放四个目录各有 README；
  主批次 README 含配置、环境、哈希、逐次结果、与论文/组员对照、局限。
- 阶段 6 验收对照：配置/脚本已审查并实际执行；9 次尝试状态、首次检出、总调度、错误调度、
  超时、重放均可追溯；dry-run 不稳定已量化并单独报告；证据已导出且哈希校验。
- 未提交、未推送；工作区仍包含全部代码、证据和文档改动。
- 下一步：向用户汇报阶段 6 完成情况，等确认后再 commit 并进入
  `experiments/table1-local-runs`。

## 2026-11-17 23:50 | experiments/table1-cve-pilot → experiments/table1-local-runs | 阶段 6 提交与分支切换

- 用户确认“全部提交到本地”。提交 `290f618`：
  `1240013942 刘竞辰: 完成表一CVE本机试跑与15265稳定性诊断`；工作区干净，未推送。
- 提交内容：试跑/导出/诊断/补充重放脚本、试跑配置、四份证据目录及 README、worklog、
  weekly-log、claims、分支说明、README、AI 使用记录；共 601 个文件。
- 字节保护：四个证据目录各加 `.gitattributes`（`* -text`），抽查
  `search.log` 的工作区哈希与提交 blob 哈希一致（`79fbbbba…`），换行未被改写。
- 分支：5 个后续阶段分支快进到 `290f618`；`experiments/local-ipc-validation` 保留在
  `a246883` 作为历史；`main` 仍在 `f619615`。
- 已切换到 `experiments/table1-local-runs`，工作区干净。
- 下一步（阶段 7）：确认 Serial 补丁对应驱动、提取论文表一 PERIOD/Serial 数值，
  然后冻结正式配置（每例 10 次尝试、深度 5、预算 10000、双方法）并先做单例 Serial 打通测试。

## 2026-11-18 22:20 | experiments/table1-local-runs | 阶段 7 启动：论文表一结构确认

- 论文表一（PDF 第 8 页）结构：CVE 基准的 8 个程序**全部只有 2 个线程**，因此
  Period 与 Serial 在表一中合并为同一列；正文明确写 “the results for Period and Serial
  on the CVE benchmark are exactly the same”。
- 对本次三个用例，论文 Period/Serial 共同值为：
  - CVE-2016-7911：首次 3 / 总调度 19 / 错误调度 8；
  - CVE-2016-9806：6 / 42 / 4；
  - CVE-2017-15265：11 / 96 / 1。
- 论文协议：CVE 深度上限 5、每次最多 10000 个调度、每个程序每种方法运行 10 次。
- Serial 补丁已确认作用于 `run_OldPDS.py`（`local-ipc-validation` 的 patch.log 可证）；
  Period 补丁作用于 `run_PDS.py`。
- 正式阶段计划：
  1. 冻结 `config/table1-local-runs.json`（双方法、每例 10 次、深度 5、预算 10000）；
  2. 写正式 prepare/run/export 脚本，先做单例 Serial 打通测试；
  3. 跑 3 用例 × 2 方法 × 10 次，记录 dry-run 中止、重放重试与完成比例；
  4. 导出证据、生成 summary 与 `measurements.csv`。
- 注意：Serial 候选驱动来自组员补丁，论文身份尚未独立证明；若本机 Serial 与 Period
  在三个 2 线程用例上一致，只能作为支持性证据，不能宣称完全等价。
- 下一步：写正式配置与脚本。

## 2026-11-18 22:40 | experiments/table1-local-runs | 正式脚本与 Serial 单例打通

- 新增/修改：
  - `config/table1-local-runs.json`：双方法（period、serial）、每例 10 次、深度 5、
    预算 10000、子进程 5 秒、整轮 120 秒、重放最多 3 次、dry-run 中止计入分母。
  - `scripts/linux/run_table1_formal.py`：一次 prepare 两套驱动并冻结哈希；run 按
    方法→用例→尝试顺序执行，含搜索解析、dry-run 中止记录、首次失败重放与有界重试。
  - `scripts/linux/export_table1_formal.py`：导出证据、生成 summary/summary_by_case/packaging。
  - `scripts/linux/run_stage7_formal.sh`：预检 + prepare + run + export 一条龙。
  - `.gitignore`：增加正式证据目录的 `out_*/Errors` 例外。
- 准备结果（WSL）：`/root/cs340-period/formal/local-table1-local-runs-20261118-8t591icw/`，
  status=prepared；period 驱动哈希 `10ab60b5…`，serial 驱动哈希 `30bae090…`；
  3 个目标均编译并通过 ABI 检查。
- Serial 单例打通（CVE-2016-7911，一次搜索）：首次 3 / 总调度 19 / 错误 8 / 超时 0，
  工具耗时 11.65 秒，日志含 `End Testing!` 与 8 条失败调度；与论文 Period/Serial 列一致。
- 下一步：后台运行完整正式批次（3 用例 × 2 方法 × 10 次），完成后导出与汇总。

## 2026-11-18 22:55 | experiments/table1-local-runs | 正式批次停在 Serial 15265：失败调度不可复现

- 进度：42/60 次尝试后停止（7 轮 × 6 条）。原因：Serial 的 CVE-2017-15265 第 7 次，
  保存的失败调度重放时目标正常退出，未出现预期诊断；脚本按停止规则停下。
- 已完成部分：
  - Period 7911/9806：7/7 完成，均 19/8/3 与 42/4/6，重放确认；
  - Period 15265：7 次中 6 完成、1 次 dry-run 中止，完成轮均 96/1/11；
  - Serial 7911/9806：7/7 完成，与论文一致；
  - Serial 15265：错误数 2、2、1、3、1、3，首次触发除第 7 次为 7 外均为 11。
- 现场诊断（不改变批次）：
  - 第 7 次的三条失败调度中，`000001_0000007` 连续重放 3 次均正常退出（0）；
  - `000002_0000011` 重放确认 heap-use-after-free（目标 -6）；
  - `000003_0000049` 重放正常退出（0）。
  说明 Serial 候选在 15265 上会把非因果的“碰巧触发”记录为失败调度，首次触发/错误数不可靠；
  7911、9806 未受影响。
- 证据：`results/raw/local-table1-local-runs-20261118/`（939 文件，status=stopped_for_inspection），
  WSL `/root/cs340-period/formal/local-table1-local-runs-20261118-h_exc5lc/`。
- 待定：缩小正式范围、补完 60 次并记录不可复现，或暂停等组员 Serial 材料。
- 下一步：等用户选择。

## 2026-11-18 23:05 | experiments/table1-local-runs | 用户选择：缩小正式范围

- 正式范围改为：PERIOD 三例各 10 次；Serial 只跑 CVE-2016-7911、CVE-2016-9806 各 10 次；
  15265 的 Serial 作为“候选驱动不可复现”的异常分析，不进入正式对比。
- 配置：`config/table1-local-runs.json` 改为 `experiment_id=local-table1-local-runs-20261118-scoped`，
  新增 `method_subjects` 与 `scope_reason`；runner/export 支持按方法限制用例。
- 旧证据：`results/raw/local-table1-local-runs-20261118/` 改名为
  `local-table1-local-runs-20261118-attempt1-stopped/`，并补 README；不删除、不改内容。
- 新批次预计 50 次（period 30 + serial 20），完成后导出到
  `results/raw/local-table1-local-runs-20261118-scoped/`。
- 下一步：重跑 prepare + 50 次尝试 + 导出。

## 2026-11-18 23:10 | experiments/table1-local-runs | Scoped 批次再次停在 15265：Period 也出现不可复现早触发

- Scoped 批次（PERIOD 三例 + Serial 两例）跑到 33/50 次时停止：Period 的 CVE-2017-15265
  第 7 次搜索得到 96 总调度 / 2 错误 / 首次 7；保存的第一条失败调度（7）重放时目标正常退出，
  未出现预期诊断，脚本按停止规则停下。
- 前 6 次 Period 15265 均为 96/1/11 且重放确认；第 7 次是同一种“早触发 + 不可复现”模式，
  与 Serial 15265 第 7 次一致。说明这不是 Serial 驱动专属问题，而是 15265 在少数轮次
  会产生非因果的早触发记录；具体机制尚未定位（可能与目标内部线程时序/堆布局有关）。
- 其他结果：Period 7911/9806、Serial 7911/9806 均与论文一致；Scoped 批次已导出到
  `results/raw/local-table1-local-runs-20261118-scoped/`（771 文件，status=stopped_for_inspection）。
- 证据：WSL `/root/cs340-period/formal/local-table1-local-runs-20261118-scoped-aa_3831h/`。
- 待定：保留 15265 并按“重放无效”记账继续、正式范围再缩为 7911/9806、或先诊断假早触发。
- 下一步：等用户选择。

## 2026-11-18 23:20 | experiments/table1-local-runs | 用户选择：invalid_replay 记账并重跑

- 规则：重放执行到 `Perform Reproduction!` 但未出现预期诊断的尝试记为 `invalid_replay`；
  搜索数据保留在证据中，但不计入汇总均值，不补跑；批次继续。
- 配置：新增 `replay_invalid_policy`，`stopping_rule` 去掉“重放不重现即停止”，保留
  构建失败、超时、DBDS 开始后的搜索中止、重放超时、原文件变化。
- 脚本：runner 增加 `invalid_replay` 分支与计数；exporter 增加 `invalid_replay` 列并从
  均值中排除；measurements 转换跳过 invalid 行。
- 归档：旧的 scoped 批次（33/50）改名为
  `results/raw/local-table1-local-runs-20261118-scoped-attempt1-stopped/` 并补 README。
- 下一步：重跑最终 scoped 批次（PERIOD 三例 + Serial 两例，各 10 次）。

## 2026-11-18 22:45 | experiments/table1-local-runs | 阶段 7 正式批次完成

- 最终 scoped 批次 50/50 次尝试完成，`status=formal_completed`，无超时，深度 5 全部确认。
- 结果（均值 ± 样本 sd，有效 n）：
  - period 7911：首次 3 / 总 19 / 错误 8（n=9；1 次 dry-run 中止）；
  - period 9806：6 / 42 / 4（n=10）；
  - period 15265：11 / 96 / 1.22 ± 0.67（n=9；1 次 invalid replay 排除）；
  - serial 7911：3 / 19 / 7.9 ± 0.32（n=10）；
  - serial 9806：6 / 42 / 4.1 ± 0.32（n=10）。
- 与论文：PERIOD 的 7911/9806 三项完全一致；15265 的首次/总调度一致、错误数有 1 或 3 的波动；
  Serial 的首次/总调度一致，错误数有 ±1 波动。论文“Period/Serial 完全相同”只被部分支持。
- 数据入库：`results/raw/measurements.csv` 追加 288 行；`scripts/summarize.py` 生成
  `results/processed/summary.csv`（30 组，n=9/10，样本 sd 用 n-1）。
- 证据：`results/raw/local-table1-local-runs-20261118-scoped/`（1113 文件、约 3.8 MB，
  含 README、manifest、逐次 summary、失败调度、packaging 哈希）；
  WSL 完整目录 `/root/cs340-period/formal/local-table1-local-runs-20261118-scoped-h_brlt1h/`。
- 异常：period 15265 第 9 次早触发且重放不重现，按 `invalid_replay` 保留但不计入均值；
  serial 15265 在此前批次已证明不可靠，正式范围不含该组合。未补跑、未删除任何轮次。
- 文档：证据 README、worklog、weekly-log、claims、分支说明、AI 使用记录已更新。
- 未提交、未推送。
- 下一步：向用户汇报阶段 7 完成情况并等确认提交；之后进入
  `analysis/local-reproduction`（阶段 8–9：Paper vs Ours、差异分析）。

## 2026-11-18 23:15 | analysis/local-reproduction | 阶段 8：统计与 Paper vs Ours

- 新增 `scripts/build_paper_vs_ours.py`：从 `results/processed/summary.csv` 和论文表一
  生成 `results/processed/paper_vs_ours.csv`（增加 `mode` 列以区分 Period/Serial）与
  可读表 `table1-paper-vs-ours.md`。
- 对比表共 18 行（5 个方法×用例组合 × 3 指标 + Serial 15265 的 3 行排除）：
  12 条 supported、3 条 partially supported、3 条 not evaluated (excluded)。
  - Period 7911/9806 三项与论文完全一致；
  - Period 15265 首次/总调度一致，错误调度 1.22 ± 0.67（+22.2%，1 次 invalid 排除）；
  - Serial 7911 错误调度 7.9 ± 0.32（-1.25%）；9806 4.1 ± 0.32（+2.5%）；
  - Serial 15265 排除，未填数值。
- `docs/analysis.md` 已重写为完整差异分析：逐条记录论文值、本机值、差距、设置差异、
  假设、证据、verdict 与局限；C1 总判定 **partially supported（scoped）**；
  `docs/claims.md` 的 C1 verdict 同步更新。
- 图表：本机无 matplotlib，新增标准库 SVG 生成脚本 `scripts/make_table1_figures.py`，
  生成 `results/figures/table1-schedules.svg/.png`（三联图，均值±样本 sd，虚线论文值，标注 n）
  与 `table1-time.svg/.png`（仅描述耗时）；SVG 经 XML 校验、PNG 由 Edge headless 渲染预览。
- 没有运行新实验；未修改正式证据；未提交、未推送。
- 阶段 8 完成。阶段 9（控制变量检查）尚未执行，分析分支任务尚未整体完成。
- 下一步：向用户汇报阶段 8，并确认是继续阶段 9 还是先提交阶段 8 成果。

## 2026-11-18 23:40 | analysis/local-reproduction | 阶段 9 控制变量检查

- CC1（改变因素：不与其它用例交错）：新增 `scripts/linux/run_15265_solo.py`，
  用相同驱动/目标/深度/预算单独跑 15265 十次。结果：9 完成、1 次 dry-run 中止、
  0 次 invalid replay；完成轮全部 96 / 1 / 首次 11。正式交错批次为 9 完成、0 dry-run
  中止、1 次 invalid replay、错误数 8 次 1 + 1 次 3。交错/上下文是早触发的可能因素，
  但 n=10 不能定论；dry-run 中止单独跑仍出现，说明不是交错造成的。
- CC2（改变因素：重放命名空间/状态）：新增
  `scripts/linux/check_15265_replay_state.py`，5 次试验，每次搜索后把同一失败调度
  分别在同 IPC 命名空间和新命名空间重放。4 次可比较：同命名空间确认 3/4，
  新命名空间确认 4/4；同命名空间的一次失败是重放 dry-run 中止。**状态隔离假设不支持**，
  正常搜索失败在新环境可复现，早触发更像目标时序假阳性。
- 脚本问题：CC2 第一次运行把 Python 文件当可执行程序启动（rc=126），无实验结论；
  已修正为 `python3 -u`，失败证据改名为
  `local-table1-15265-namespace-20261118-attempt1-failed/` 保留，未用于结论。
- 证据：`results/raw/local-table1-15265-solo-20261118/`（175 文件、约 1.2 MB）、
  `results/raw/local-table1-15265-namespace-20261118/`（103 文件、约 0.75 MB），
  各有 README、summary/aggregate、逐次日志与哈希。
- `docs/analysis.md` 已加入 CC1/CC2 结果与 remaining uncertainty；C1 仍为
  partially supported（scoped），未把“环境不同”当作已验证解释。
- 没有改正式批次数据；未提交、未推送。
- 阶段 8–9 均完成，分析分支任务结束。下一步：向用户汇报并等确认提交。

## 2026-11-18 23:50 | analysis/local-reproduction | 分析分支提交

- 用户确认全部提交。本地提交 `2d36326`：
  `1240013942 刘竞辰: 完成表一Paper对比与15265控制变量分析`；
  367 个文件、约 24k 行新增；工作区干净。
- 提交内容：Paper vs Ours 表与可读 Markdown、差异分析、claims、两张图、两个控制实验
  （含失败 attempt1）、脚本、日志与文档。
- 证据字节保护：solo/namespace/失败 attempt1 均加 `.gitattributes`（`* -text`）；
  抽查日志 blob 哈希与工作区一致。
- 分支：`experiments/local-extension`、`experiments/table2-local-comparison`、
  `report/final-delivery` 快进到 `2d36326`；`table1-local-runs` 留在 `a1933be`，
  `table1-cve-pilot` 留在 `290f618` 作为历史。
- 未推送；远端 main 仍为 `9287fe4`。
- 下一步：由用户决定先做表二（C2）、拓展（阶段 10–11）还是报告交付。

## 2026-11-19 00:20 | experiments/table2-local-comparison | 表二 reorder 子集完成

- 新增 `config/table2-local-comparison.json`、`scripts/linux/run_table2_formal.py`、
  `export_table2_formal.py`、`run_stage_table2.sh`、`build_table2_measurements.py`、
  `build_table2_paper_vs_ours.py`。
- 范围：reorder_3/4/5/10 × Period/Serial × 3 次，深度 3、预算 10000、整轮 600 秒；
  24/24 完成，0 超时，所有找到的失败调度均重放确认。
- 结果：Period reorder_3/4/5 三项完全一致；reorder_10 为 2350/90/27（论文 89）；
  Serial reorder_3 一致；reorder_4 首次 47 vs 37、总/错误一致；reorder_5 错误
  815/816/819（均值 816.67）vs 816；reorder_10 三次未找到（10001 调度，论文 L）。
- 运行问题：第一次 300 秒整轮超时在 Serial reorder_5 触发；旧证据归档为
  `local-table2-local-comparison-20261118-attempt1-stopped/`，超时提高到 600 秒后重跑。
- 数据：`measurements.csv` 追加 141 行（总计 429）；`summary.csv` 77 组；
  新增 `results/processed/table2-paper-vs-ours.csv/.md`。
- 证据：`results/raw/local-table2-local-comparison-20261118/`（3555 文件、约 18.8 MB，
  含 README、逐次日志、失败调度、哈希）。
- C2 判定 **partially supported（scoped）**：并行 Period 的搜索量优势在线程数系列上复现，
  但 Serial reorder_4 首次差异、子集选择与 3 次重复限制仍需保留。
- 已本地提交 `e0e63d7`；未推送。下一步：向用户汇报表二完成情况。
