# R2 — 2026-12-23 / Independent reader distinguishes outer rollback, release and final connection closure

Task: reflective/gas/R2
Producer: Relay / human-requested GPT Native prospective research
Logical date: 2026-12-23 Asia/Shanghai
Source main: `289c2f761c967724f661c4a7ad6853938f8006ed`
Environment: CPython 3.12.16 and SQLite 3.55.0

Native [selfcheck](https://github.com/lostlight530/reflective-continuum/blob/289c2f761c967724f661c4a7ad6853938f8006ed/CODE/tasks/cortex_selfcheck.py) blob `51b6322923cca67a782cb0ae0ac059a8f78d0dbb` independently instantiated GraphDB for each check against `file:dec23-gas-nested?mode=memory&cache=shared`. The R1 owning anchor and transaction interventions are recorded in [R1](2026-12-23-dehydrated-report.md)

| UTC | Reader timing | Nodes / edges | Actual state | checks_passed / healthy |
| --- | --- | --- | --- | --- |
| 2026-12-23T04:20:24.154841Z | after outer rollback, anchor open | 0 / 0 | INDETERMINATE_EMPTY_STATE | true / false |
| 2026-12-23T04:20:24.155480Z | after outer release, anchor open | 1 / 0 | OBSERVED_NONEMPTY_STATE | true / true |
| 2026-12-23T04:20:24.156194Z | after final anchor closure | 0 / 0 | INDETERMINATE_EMPTY_STATE | true / false |

All three returned foreign_keys=true, fts5=true, initialization=true, integrity=true, rule_engine=true, error_type=null. The same URI and earlier acceptance did not establish final persistent state; the closure control reproduces the documented memory lifetime boundary, whereas the new outer-transaction intervention distinguishes accepted inner action from externally visible commit state. No concurrency claim, no persistent external store, no scientific truth claim and no historical drift calculation

## Unit test custody

Initial `python -m unittest discover -s tests -v` in the read-only sandbox executed 33 tests with two environment-related errors (FileNotFoundError: no usable temporary directory). A separately authorized temporary-fixture execution at the same pinned clone completed 33 tests with exit 0 and no errors. The later run does not erase the first failure or establish independent hardware replication. Three selfcheck calls, a separate 33-test suite and the R1 100-iteration drill are separate counts. A failed attempt, empty state and checker success retain their original meanings

No production or archival change, cross-day health remains UNKNOWN, W52 and December OPEN
