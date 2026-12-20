# R2 — 2026-12-20 / Count-only health cannot identify a payload replacement

Task: reflective/gas/R2
Producer: Relay / local research candidate
Logical date: 2026-12-20 Asia/Shanghai
Source main: `aa413cef6230a26b150dbbeb69b1b9fcc719a642`

The pinned [selfcheck function](https://github.com/lostlight530/reflective-continuum/blob/aa413cef6230a26b150dbbeb69b1b9fcc719a642/CODE/tasks/cortex_selfcheck.py), blob `51b6322923cca67a782cb0ae0ac059a8f78d0dbb`, opened a separate connection per row in the same process as [R1](2026-12-20-dehydrated-report.md). Direct function calls returned normally, not separate CLI process exit codes. Foreign keys, FTS5 access, integrity, rule-engine fixture and initialization returned true in all six rows.

| UTC | Connection and R1 condition | Nodes / edges | State |
| --- | --- | ---: | --- |
| 01:28:40.447602Z | Named memory, first input | 1 / 0 | OBSERVED_NONEMPTY_STATE |
| 01:28:40.448155Z | Same URI while keeper open, identical replay | 1 / 0 | OBSERVED_NONEMPTY_STATE |
| 01:28:40.448645Z | Same URI while keeper open, changed content | 1 / 0 | OBSERVED_NONEMPTY_STATE |
| 01:28:40.449129Z | Same URI while keeper open, second version | 2 / 0 | OBSERVED_NONEMPTY_STATE |
| 01:28:40.449577Z | Private memory comparator | 0 / 0 | INDETERMINATE_EMPTY_STATE |
| 01:28:40.449999Z | Named URI reopened after last close | 0 / 0 | INDETERMINATE_EMPTY_STATE |

The nonempty checker and equal rows cannot identify the content replacement; R1's FTS and digest observations do. Counts are whole-store row counts rather than version-1 node count. `python -m unittest discover -s tests`: 33 passed on the pin. Drift NOT_COMPUTED; no comparable operational series. W51 and December remain OPEN.
