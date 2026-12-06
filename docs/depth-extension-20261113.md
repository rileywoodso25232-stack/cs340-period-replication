# Depth-limit extension experiment

Documentation date: 2026-12-03
Experiment date: 2026-11-13
Experimenter: 1240014957 吴明阳

## Research question

How does PERIOD's search depth limit affect bug detection
and the number of explored schedules?

## Experimental setup

The varied parameter was the -d option of run_PDS.py,
with values 1, 2, 3, 4 and 5.

Three benchmarks were evaluated:

- CVE-2016-7911
- CVE-2016-9806
- CVE-2017-15265

The batch README records the same Docker environment and
three completed runs for each benchmark and depth setting.
Aborted attempts were retained separately.

This historical batch is separate from the November 21
formal Table 1 experiments. Its observations are not pooled
with those later results.

## Evidence and statistics

The original archive contains 127 files, including build logs,
search logs, summaries, exception notes and replay logs.

- [Original logs and batch notes](../results/raw/ext-depth-2026-11-13/)
- [Original extracted records](../results/processed/extension-original-records.csv)
- [Per-run results](../results/processed/extension-per-run.csv)
- [Summary statistics](../results/processed/extension-summary.csv)

The summary CSV reports the sample size, mean and sample
standard deviation for each benchmark, depth and metric.
Missing first-error values at settings with no detected bug
must not be interpreted as zero.

## Figures

### Explored schedules by depth

![Explored schedules by depth](../results/figures/fig05-depth-schedules.png)

### Observed errors by depth

![Observed errors by depth](../results/figures/fig06-depth-errors.png)

## Main observations

- Depth 1 did not detect the bugs in the three selected benchmarks.
- The original batch notes report detection beginning at depth 2.
- First-error indices were generally stable, except for
  CVE-2017-15265 at depth 2/run4, which recorded its first error
  at schedule 9 rather than 11. The schedule-9 observation was
  not confirmed in ten replay attempts. Search-recorded errors
  and replay-confirmed failures are distinguished here.
- From depth 3 onward, total explored schedules saturated at
  19 for CVE-2016-7911, 42 for CVE-2016-9806 and
  96 for CVE-2017-15265.

Within this selected benchmark set and recorded configuration,
increasing the depth beyond 3 did not increase the reported
total number of explored schedules.

These observations do not establish that depth 3 is sufficient
for other programs or that increasing the depth never helps.

## Aborted attempts and replacements

Two attempts stopped during the dry run, before the controlled
search completed:

- CVE-2016-7911: depth 5, run3.
- CVE-2017-15265: depth 2, run3.

The original logs and NOTE files were retained.
In each setting, run4 supplied the replacement completed run.

Aborted attempts must remain identifiable and must not be
counted as completed searches.

## Additional observations and replay checks

Additional heap-use-after-free observations occurred for
CVE-2017-15265:

- Depth 5, run3: schedule 50.
- Depth 2, run4: schedule 9.

According to the original batch README, neither observation
reproduced in ten individual replay attempts.

The control schedule 11 reproduced in five replay attempts.

These additional observations should not be presented as
independently confirmed new bugs. Their interpretation remains
limited by the unsuccessful replay checks.

See the original README, NOTE files and replay logs for details.

## Reproducibility limitations

The original batch README identifies the execution script as:

    /workdir/runs/run_depth.sh

This path refers to the original experiment container.
The script itself has not yet been located in the uploaded backup.

The archived logs preserve the observed results, but the current
archive does not establish a complete procedure for reproducing
the experiment from a clean environment.

Driver compatibility and environment differences must be
considered when comparing this historical batch with later runs.

The repository's separate CPU-count extension proposal describes
a different experiment and should not be treated as the protocol
for this depth-limit batch.

## Attribution and documentation

Experiment execution is attributed to 1240014957 吴明阳,
as recorded in the original batch README.

This document was prepared on 2026-12-03 to organize the
historical evidence and explain its results and limitations.
The documentation date does not change the experiment date.

AI assistance was used to locate and organize the archived files,
verify upload completeness against the local backup, and draft
this explanatory document.
