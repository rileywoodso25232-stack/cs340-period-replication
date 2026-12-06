# Project plan and rubric mapping

Dates are taken from the supplied tentative course handout; follow later teaching
team announcements if they change. This file is a plan, not a progress claim.

| Milestone | Handout date | Planned evidence |
| --- | --- | --- |
| Team formation | 2026-10-25 | Four members and submitted repository URL |
| Last paper change | 2026-11-01 | Go/no-go based on reproducible smoke runs |
| Presentation | 2026-12-01 (tentative handout date) | English presentation and Q&A |
| Final repository check | 2026-12-06 (later teaching-team email) | Final code and remote `v1.0` tag; weekly check time 23:59 |
| Separate final report | 2026-12-15 (later deadline confirmed by the group) | English PDF submitted separately |
| Weekly repository check | Every Sunday, 23:59 | Meaningful work pushed during that week |

The original handout did not specify a separate report deadline. The final
repository check date follows Xuan Xie's later email (checks on November 29 and
December 6; finalize code and add v1.0 at the last check). The separate report
deadline is recorded from the group's later course information; it is not inferred
from the presentation date. See presentation/README.md for the supplied format.

## Suggested work sequence

1. Complete membership, inspect the paper, validate the Linux/Docker route.
2. Run smoke cases; record build commands, versions, failures and fixes.
3. Freeze the claims, baseline, representative subset and measurement protocol.
4. Collect at least three independent runs per setting, including failed attempts.
5. Quantify discrepancies and conduct controlled checks of explanations.
6. Run one single-factor extension; write the English report and prepare delivery.

## Assessment mapping

| Report criterion | Weight | Repository evidence |
| --- | --- | --- |
| Reproduction results | 30% | `results/raw/`, summary, Paper vs. Ours table, figures |
| Critical analysis | 30% | `docs/analysis.md`, controlled checks and claim verdicts |
| Setup | 15% | claims, upstream commit, environment records, deviations |
| Extension | 15% | `experiments/extension/`, logs and interpretation |
| Writing | 10% | `report/`, references, contributions and AI statement |

| Git-history criterion | Weight within Git assessment | Repository evidence |
| --- | --- | --- |
| Weekly commits | 30% | Actual timely pushes and substantive commits |
| Reproducibility/environment | 25% | Validated README, pinned setup, source/input scripts |
| README/code quality | 25% | Clear commands, measured runtimes, licenses and provenance |
| Individual contributions | 10% | Four independent accounts and substantive work |
| Repository management | 10% | Descriptive identity-bearing commits, ignore rules, final tag |

The report, presentation and Git assessment each have their own grading. Their
relative course weights are not given in the supplied document.
