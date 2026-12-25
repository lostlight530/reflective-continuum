# R2 — 2026-12-25 / Identical store-health status does not identify retrieval ranking

Task: reflective/gas/R2
Producer: Relay / human-requested GPT Native prospective research
Logical date: 2026-12-25 Asia/Shanghai
Source main: `a3437218a1209682b3f7d71785b4ebc3e3b3391f`
Environment: CPython 3.12.16 and SQLite 3.55.0
Actual UTC: 2026-12-25T02:45:59.344570Z–02:45:59.355874Z

Pinned [selfcheck](https://github.com/lostlight530/reflective-continuum/blob/a3437218a1209682b3f7d71785b4ebc3e3b3391f/CODE/tasks/cortex_selfcheck.py). In independent method path using separate fixtures `file:dec25-health-control-{filler}?mode=memory&cache=shared`, prepare R1's three corpus conditions; invoke actual selfcheck before and after v2 insertion while writer remains open. Each invocation opens a new GraphDB in the same named process-local store.

| v2 filler | Before counts/checks_passed | After counts/checks_passed | After state_status | First v1 query result |
| ---: | --- | --- | --- | --- |
| 1 | 2/0, true | 14/0, true | OBSERVED_NONEMPTY_STATE | short |
| 30 | 2/0, true | 14/0, true | OBSERVED_NONEMPTY_STATE | short |
| 200 | 2/0, true | 14/0, true | OBSERVED_NONEMPTY_STATE | long |

All six actual selfchecks returned checks_passed=true; 33 baseline unit tests passed, scope guard passed. R1 and R2 use named but different fixtures; same-store evidence applies only within each invocation, not between tasks. Whole-store health cannot certify rank, version-local state identity or scientific correctness. R1's initial failed attempt and direct-insertion boundary stay retained. No operational database, external effect, historical drift or physical durability tested. W52 and December OPEN.

[R1](2026-12-25-dehydrated-report.md) retains exact setup and query controls; this repeats conditions via the selfcheck path, not independent third-party scientific replication.
