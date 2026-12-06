> Working draft: this chapter uses the November 18 scoped Table 1 batch and the Table 2 reorder subset. It does not yet integrate the separate November 21 Table 1 archive or all extensions. It is not a final group report. The final English report is submitted separately.

## 3. Results

We evaluated the two claims on the subsets described below. Throughout this
section, first detection is the schedule index at which a failure was first
reported in a valid run, total schedules is the work explored by the search,
and buggy schedules counts schedules reported as failures. Multiple failing
schedules can correspond to the same defect. Paper values are from Wen et al.
(2022), Tables 1 and 2 [1].

### 3.1 Table 1: Selected CVE benchmark programs (C1)

The formal batch comprised 50 attempts across five settings, of which 48
entered the schedule statistics. One dry-run abort and one invalid replay are
retained in the archive. The first-detection and total-schedule counts matched
the paper in all five included settings. Table R1 shows where the counts of
buggy schedules agreed and where they varied.

| Program | Method | Valid n | Paper (first / total / buggy) | Ours (first / total / buggy) |
| --- | --- | ---: | ---: | ---: |
| CVE-2016-7911 | PERIOD | 9 | 3 / 19 / 8 | 3 / 19 / 8 |
| CVE-2016-7911 | Serial candidate | 10 | 3 / 19 / 8 | 3 / 19 / (7.90 ± 0.32) |
| CVE-2016-9806 | PERIOD | 10 | 6 / 42 / 4 | 6 / 42 / 4 |
| CVE-2016-9806 | Serial candidate | 10 | 6 / 42 / 4 | 6 / 42 / (4.10 ± 0.32) |
| CVE-2017-15265 | PERIOD | 9 | 11 / 96 / 1 | 11 / 96 / (1.22 ± 0.67) |

**Table R1.** Selected Table 1 comparisons. Local values are means. Where the
sample standard deviation is nonzero, it is shown after ±. The paper places
PERIOD and Serial in a combined column. We excluded the Serial candidate
setting for CVE-2017-15265 because early reported failures did not reproduce
on replay.

C1 was **partially supported on the tested subset**. The agreement in
first-detection and total counts was consistent across the included settings,
while the buggy counts and replay exclusions limit the evidence for the
paper's exact PERIOD–Serial agreement on this benchmark. See the
[archived attempts][table1-runs], [paper comparison][table1-comparison] and
[discrepancy analysis][table1-analysis].

### 3.2 Table 2: SCTBench reorder series (C2)

We compared PERIOD and the compatible Serial candidate on four reorder
programs with 3, 4, 5 and 10 threads. Each setting had three attempts at a
depth limit of 3 and a configured budget of 10,000 schedules. Across the 24
attempts, we observed 21 detections confirmed by replay and three instances
of no detection, all with the Serial candidate on `reorder_10`. The final
batch recorded zero timeouts.

![Figure R1. Mean total schedules explored by PERIOD and the Serial candidate on four SCTBench reorder programs.](../results/figures/table2-schedules.svg)

**Figure R1.** Mean total schedule count on a logarithmic scale. Sample
standard deviation was zero in all eight settings. For Serial on
`reorder_10`, the driver reported 10,001 explored schedules in each attempt
against the configured budget of 10,000, with no detection in any attempt.
The plotted point uses the recorded count.

The gap in total schedules increased across the four settings. At five
threads, PERIOD explored 225 schedules and the Serial candidate explored
5,040, approximately 22.4 times as many. At ten threads, PERIOD first
detected the assertion failure at schedule 27 and explored 2,350 schedules
in total. The Serial candidate reached the configured budget without a
detection in all three attempts, consistent with the budget-limited outcome
in the paper.

All three schedule metrics matched the paper for PERIOD on the 3-, 4- and
5-thread cases. At ten threads, PERIOD reported 90 buggy schedules against
89 in the paper. The Serial candidate first detected the failure on
`reorder_4` at schedule 47, compared with 37 in the paper. On
`reorder_5`, the Serial candidate reported a mean of 816.67 buggy
schedules (sample SD 2.08), compared with 816 in the paper.

C2 was **partially supported on the tested subset**. The reorder series
reproduced the direction and growth of PERIOD's schedule-count advantage
over the Serial candidate. See the [archived attempts][table2-runs],
[paper comparison][table2-comparison] and [discrepancy analysis][table2-analysis].

## Threats to Validity

- **Workload coverage.** The paper evaluated 10 CVE benchmark programs and
  36 SCTBench programs. We evaluated three CVE programs and four SCTBench
  programs from a single assertion-failure family. The thread-count trend
  therefore applies to this reorder series. Generalization to other
  workloads and failure types requires broader coverage.
- **Baseline and environment.** We used an IPC-compatible Serial candidate
  whose full equivalence to the paper's Serial implementation remains
  unverified. The local WSL2 environment also differed from the paper's
  workstation. Differences in instrumentation, driver behavior or target
  execution could affect some observations. The comparison covers the two
  tested drivers, and the schedule totals do not answer the paper's
  Native-relative runtime-overhead question.
- **Repeat counts and exclusions.** Table 2 uses three attempts per setting,
  compared with ten in the paper. Zero sample standard deviation for the
  observed totals describes those three attempts. Table 1 reports 48 of
  50 attempts in its schedule statistics and preserves the two excluded
  attempts in the evidence trail. Reported means and standard deviations
  describe the included observations.
- **Budget and failure measurement.** The Serial candidate's three
  `reorder_10` attempts were budget-limited. Whether a larger budget would
  yield a detection remains unknown. Each detected attempt in the Table 2
  batch has a confirmed replay of its saved failure schedule, while the
  buggy-schedule counts summarize the search results.

[1] Cheng Wen, Mengda He, Bohao Wu, Zhiwu Xu, and Shengchao Qin.
*Controlled Concurrency Testing via Periodical Scheduling*. ICSE 2022.
[Paper](https://wcventure.github.io/pdf/ICSE2022_PERIOD.pdf).

[table1-runs]: https://github.com/rileywoodso25232-stack/cs340-period-replication/blob/1c038f8adfbdccf83435be5cad288032f98a3b58/results/raw/local-table1-local-runs-20261118-scoped/README.md
[table1-comparison]: https://github.com/rileywoodso25232-stack/cs340-period-replication/blob/1c038f8adfbdccf83435be5cad288032f98a3b58/results/processed/table1-paper-vs-ours.md
[table1-analysis]: https://github.com/rileywoodso25232-stack/cs340-period-replication/blob/1c038f8adfbdccf83435be5cad288032f98a3b58/docs/analysis.md
[table2-runs]: https://github.com/rileywoodso25232-stack/cs340-period-replication/blob/1c038f8adfbdccf83435be5cad288032f98a3b58/results/raw/local-table2-local-comparison-20261118/README.md
[table2-comparison]: https://github.com/rileywoodso25232-stack/cs340-period-replication/blob/1c038f8adfbdccf83435be5cad288032f98a3b58/results/processed/table2-paper-vs-ours.md
[table2-analysis]: https://github.com/rileywoodso25232-stack/cs340-period-replication/blob/1c038f8adfbdccf83435be5cad288032f98a3b58/docs/table2-analysis.md
