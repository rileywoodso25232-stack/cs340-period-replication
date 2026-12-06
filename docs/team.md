# Team and contributions

## Membership

| Student ID | Full name | GitHub account | Recorded responsibility | Status |
| --- | --- | --- | --- | --- |
| 1240013942 | 刘竞辰 | rileywoodso25232-stack | Repository coordination, WSL2 replication, Table 2 experiments and analysis | Confirmed |
| 1240014957 | 吴明阳 | MarkWu1218 | Docker environment, IPC-compatible drivers, Table 1 archive and depth extension | GitHub author linked to e38562f, name and student ID recorded in commit subjects |
| 1240014507 | 罗力汗 | Luolihan663 | Results/analysis documentation, review and merge work | Recorded in PR #10, PR #11 and the weekly log; full individual scope to be confirmed |
| 1240013815 | 江贶恒 | jiangkuangheng-sudo | L1 periodical-scheduling teaching example | Original commit bf9216a and PR #6; separate from benchmark measurements |

Names are recorded from supplied identity and repository history. GitHub author
links for e38562f and ade4787 were checked through the official API on 2026-11-21.
The four account mappings are recorded below. Members should confirm the full scope of their individual contributions; commit titles alone do not prove experimental execution.

## Actual contribution record

| Member | Work actually completed | Commit / PR / file evidence | Review or verification |
| --- | --- | --- | --- |
| 1240014957 吴明阳 | Docker environment, doubleFree evidence, IPC-compatible PERIOD/Serial candidate drivers and reorder_3 comparison/replay | `e38562f`, `1631b18`, [PR #3](https://github.com/rileywoodso25232-stack/cs340-period-replication/pull/3) | Teammate foundation reused for local validation, candidate Serial correspondence remains scoped |
| 1240014957 吴明阳 | Early Table 1 observations and compatibility verification | `61baa7a`, `65c2712`, [PR #4](https://github.com/rileywoodso25232-stack/cs340-period-replication/pull/4) | Separate teammate batches retained and referenced |
| 1240013942 刘竞辰 | WSL2 environment, local IPC validation, CVE pilot/formal runs, Paper vs. Ours and controlled checks | `1855a7c`, `a246883`, `290f618`, `a1933be`, `2d36326` | The November 18 scoped Table 1 batch has 50 attempts and 48 included observations |
| 1240013942 刘竞辰 | Independent Table 2 subset on reorder_3/4/5/10, runner/export/measurement scripts, statistics and discrepancy analysis | `e0e63d7`, [Table 2 evidence](../results/raw/local-table2-local-comparison-20261118/README.md), [submission summary](table2-submission-summary.zh-CN.md) | 24 searches, 21 detections replayed and 3 not-found outcomes, 8 statistical groups recomputed, C2 partially supported |
| 1240014507 罗力汗 | PR #3 review/merge; Table 1 processed results and analysis; Table 2 figure and English results draft | `ade4787`, `bc115c70`, `fd2430c9`, `991cdb6c`, [PR #7](https://github.com/rileywoodso25232-stack/cs340-period-replication/pull/7), [PR #10](https://github.com/rileywoodso25232-stack/cs340-period-replication/pull/10) | Account and substantive documentation/result commits verified; original experiment execution remains attributed to the recorded experimenter |
| 1240014957 吴明阳 | November 21 formal PERIOD and Serial-compatible Table 1 evidence and earlier Native baseline records, submitted to the repository archive on November 29, 2026 | [Formal batch](table1-final/README.md), [PERIOD evidence](../results/raw/table1-period-formal-20261121/), [Serial evidence](../results/raw/table1-serial-formal-20261121/), [Native evidence](../results/raw/native-cve-2026-11-14/), [Driver provenance](table1-final/driver-provenance/README.md) | Independent batches retained; full equivalence of the Serial-compatible driver to the paper implementation remains unproven |
| 1240014957 吴明阳 | Depth-limit extension experiment on three CVEs at depths 1–5; historical evidence organized and uploaded on December 3, 2026 | [Experiment documentation](depth-extension-20261113.md), [Original evidence](../results/raw/ext-depth-2026-11-13/), [Per-run results](../results/processed/extension-per-run.csv), [Summary statistics](../results/processed/extension-summary.csv) | All 127 uploaded raw files matched the local backup; aborted attempts and replay limitations retained; original run_depth.sh not yet located |
| 1240013815 江贶恒 | L1 teaching example using five hand-written schedules; not part of Table 1/2 statistics | [PR #6](https://github.com/rileywoodso25232-stack/cs340-period-replication/pull/6), [example](../experiments/l1-period-minimal/README.md) | Original commit bf9216a retained; runtime and semantic limitations remain documented |
| 1240013942 刘竞辰 | December 6 submission review for Tables 1 and 2 and a written summary of the November 20 local extension | [7140f2b](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/7140f2b73891f5ab90b9cb61e0db50a7a2c800b4), [submission review](replication-submission-review.md) | The repository summary has no raw evidence path for that local extension. |
| 1240014957 吴明阳 | December 6 integration of the L1 teaching example and correction of the merge attribution | [2cd89c1](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/2cd89c10a96a941f532aa051f3c4b51a50feb39b), [e46b2cb](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/e46b2cb9071c346cacf28d0364485fd40770d627), [weekly log](weekly-log.md) | 江贶恒 authored the original example. 罗力汗 merged the attribution correction in [349d432](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/349d432b776769b4ad727f9f4389ebcc98fb8cab). |

## Historical commit attribution

- [4f902e0](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/4f902e0c3564efbcc3af8c72b65d88194c10b101) revises the weekly log. GitHub attributes it to `MarkWu1218`. The correct student ID and name are **1240014957 吴明阳**.
- [2cd89c1](https://github.com/rileywoodso25232-stack/cs340-period-replication/commit/2cd89c10a96a941f532aa051f3c4b51a50feb39b) merged PR #6. **1240014957 吴明阳** performed the merge and **1240013815 江贶恒** authored the teaching example. The [weekly log](weekly-log.md) records the attribution correction.

Each member should confirm their individual contribution and account mapping.
AI-assisted work and pending human review are recorded in [the AI record](ai-usage.md).
