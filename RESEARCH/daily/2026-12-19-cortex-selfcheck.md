# R2 — 2026-12-19 / Reopen, copied content, empty, and failed open

Task: reflective/gas/R2  
Producer: Relay / HUMAN_AUTHORIZED_SUBSTITUTE  
Logical date: 2026-12-19 Asia/Shanghai  
Source main: `ee6b68332f56e3e5e77bac0d32363757759a1375`

Pinned [self-check CLI](https://github.com/lostlight530/reflective-continuum/blob/ee6b68332f56e3e5e77bac0d32363757759a1375/CODE/tasks/cortex_selfcheck.py) ran in four separate processes after [R1](2026-12-19-dehydrated-report.md) closed the writer. Filenames identify test roles; the disposable directory is not retained

| Checker UTC | Fixture | Nodes / edges | State | Exit |
|---|---|---:|---|---:|
| 03:28:28.029942Z | Original file reopened | 2 / 1 | OBSERVED_NONEMPTY_STATE | 0 |
| 03:28:28.090277Z | Copy, separate file | 2 / 1 | OBSERVED_NONEMPTY_STATE | 0 |
| 03:28:28.155080Z | New file with no fixture inputs | 0 / 0 | INDETERMINATE_EMPTY_STATE | 0 |
| 03:28:28.207426Z | Missing parent directory | Counts absent | CHECK_FAILED / OperationalError | 1 |

The original and copy had equal projected graph content but distinct physical identities. Zero exit reports checks passed, not nonempty state. Missing counts are not zeros. Local repository test suite passed all 33 tests, including the two disk fixtures not executed in the Dec18 context. This new result does not backfill Dec18 execution. Drift NOT_COMPUTED; there is no comparable operational time series
