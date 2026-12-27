# R2 — 2026-12-27 / Identical selfcheck counts cannot identify distinct stored content

Task: reflective/gas/R2
Producer: Relay / human-requested GPT Native prospective research
Logical date: 2026-12-27 Asia/Shanghai
Source main: `e95fb7f7e1be04da4174dce04b0b7d959a2aac15`
Environment: CPython 3.12.16 / SQLite 3.55.0, pinned source imports loaded into process memory
Actual UTC: `2026-12-27T11:54:34.755454Z–11:54:34.757713Z`

## Independent selfcheck path

Pinned [selfcheck](https://github.com/lostlight530/reflective-continuum/blob/e95fb7f7e1be04da4174dce04b0b7d959a2aac15/CODE/tasks/cortex_selfcheck.py) and [GraphDB](https://github.com/lostlight530/reflective-continuum/blob/e95fb7f7e1be04da4174dce04b0b7d959a2aac15/CODE/continuum_db.py). Construct two distinct named shared-memory stores with the anchor connection open, directly insert one committed version-1 node a containing `alpha reference` or `beta reference`. Invoke selfcheck, then open a separate reader connection against the same URI while the anchor remains open; assert reader digest equals its own anchor digest and compare the lexical query `alpha` and payload digest between stores

| Store URI | Observed UTC | Counts nodes/edges | Checks passed / healthy | State | Query alpha |
| --- | --- | --- | --- | --- | --- |
| `file:dec27-r2-alpha?mode=memory&cache=shared` | `11:54:34.756370Z` | 1/0 | true / true | OBSERVED_NONEMPTY_STATE | a |
| `file:dec27-r2-beta?mode=memory&cache=shared` | `11:54:34.757472Z` | 1/0 | true / true | OBSERVED_NONEMPTY_STATE | none |

All ten check results true (foreign_keys, fts5, integrity, rule_engine, initialization for each store); error_type null. Alpha graph-payload digest `143df35bcd9ad40a6105987e8f249542ebe6739571d28ea1f118f38b45f07290`; beta `0735c2756071316f1fac56bbbad9be3875a50fedf3c786d5a38f4688f00c70e9`. Separate reader checks confirmed matching digest within each open store and different digest/query across stores. Full baseline `python -B -m unittest discover -v` on the same pinned revision: first run 32 passed, 2 errors from read-only executor rejecting TemporaryDirectory creation (`test_selfcheck_failed_open_is_not_an_empty_success`, `test_selfcheck_reopens_named_persistent_store`); separate writable parent executor rerun 34/34 passed. These are current checks, not replacement of historical results

## Limits

Same counts and local selfcheck booleans do not establish state identity or search evidence equality. Direct fixture insertion bypasses observer admission; it proves no external truth. Same-store evidence pertains only to the simultaneously open named connections within each R2 fixture, not R1, another date, a production store or disk durability. No operational drift computed, no independent scientific replication. [R1](2026-12-27-dehydrated-report.md) records separate observer controls. W52 and December OPEN
