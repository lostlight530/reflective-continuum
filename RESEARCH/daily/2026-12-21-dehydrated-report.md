# R1 — 2026-12-21 / Initial content equality is not shared-store identity

Task: reflective/gas/R1
Producer: Relay / maintainer-requested prospective local candidate
Logical date: 2026-12-21 Asia/Shanghai
Source main: `0941fd4c0db5d8321a7da3250477cffef9ae2c43`
Environment: CPython 3.12.16; SQLite 3.55.0; same process, separate URI-scoped shared-memory stores; fixed-source modules loaded in memory

[Observer](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/CODE/cortex_observer.py), GraphDB, rules and entropy modules were loaded from exact matched blobs. The experiment used two different named memory URIs, for left and right, with a keeper connection per URI. Both directly accepted `node21 / x = 1` with no edges. Their initial native snapshot digests were equal. A left-only accepted marker `marker / x = 2` produced counts 2 / 0 on left and 1 / 0 on right on a separate-checker path. Four reader observations span 2026-12-21T03:22:26.454319Z–03:22:26.455222Z. Compare [R2](2026-12-21-cortex-selfcheck.md).

An earlier local control at 2026-12-21T03:21:37Z reproduced the Dec20 same-URI close/reopen observation, separately: when all handles closed, reopening the same named URI produced an empty store and a different digest. That is replication of a named-memory condition, not the new distinct-URI result.

Retained repeatability: the separate same-URI close/reopen control reproduced the earlier observation. The new two-store discrimination used one fixture pair; a separate rerun of that pair was `NOT_EXECUTED`. Rejected-ingest and rollback controls were not exercised; native entropy and phase values were `NOT_RETAINED` for this fixture.

Initial digest equality is evidence about state bytes in the named snapshot scope, not instance continuity. No rejected ingestion, rollback, external authority, cross-process retention or production transition was exercised by the new fixture. Drift is `NOT_COMPUTED`; independent replication by another environment is unclaimed. No production state was changed.
