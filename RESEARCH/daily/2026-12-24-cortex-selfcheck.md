# R2 — 2026-12-24 / Whole-store health count is not version-local state

Task: reflective/gas/R2
Producer: Relay / human-requested GPT Native prospective research
Logical date: 2026-12-24 Asia/Shanghai
Source main: `bdfa3022859366618d6582d9a85d1d954da4c784`
Environment: CPython 3.12.16 and SQLite 3.55.0

Pinned [selfcheck](https://github.com/lostlight530/reflective-continuum/blob/bdfa3022859366618d6582d9a85d1d954da4c784/CODE/tasks/cortex_selfcheck.py) blob `51b6322923cca67a782cb0ae0ac059a8f78d0dbb`. Independently instantiate selfcheck GraphDB before and after v2 fixture additions on `file:dec24-version-scope?mode=memory&cache=shared`; owning fixture and interventions in [R1](2026-12-24-dehydrated-report.md).

| UTC | Reader timing | Nodes / edges | State | checks_passed / healthy |
| --- | --- | --- | --- | --- |
| 2026-12-24T04:26:57.874433Z | v1 two nodes | 2 / 0 | OBSERVED_NONEMPTY_STATE | true / true |
| 2026-12-24T04:26:57.903463Z | after 12 v2 additions | 14 / 0 | OBSERVED_NONEMPTY_STATE | true / true |

All checks (foreign_keys, fts5, initialization, integrity, rule_engine) returned true; error_type null twice. Native selfcheck SQL counts all node versions rather than one version. The version-1 content digest and two query result identities remain unchanged in R1, but scores changed and the store count increased. This is evidence of a scope mismatch between whole-store health and version-local snapshot, not evidence of a bug, source truth, production health or cross-day durability.

Actual `python -m unittest discover -s tests -q` separately executed 33 tests and exit 0; scope guard reported passed. The 100-iteration fixed fixture and selfchecks are not independent studies or independent authority. First R1 script and default-threshold attempts failed as retained in R1; later run does not erase failures. No historical drift metric computed. W52 and December OPEN.
