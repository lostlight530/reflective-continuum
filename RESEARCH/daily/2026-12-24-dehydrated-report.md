# R1 — 2026-12-24 / Version-filtered retrieval does not isolate ranking corpus

Task: reflective/gas/R1
Producer: Relay / human-requested GPT Native prospective research
Logical date: 2026-12-24 Asia/Shanghai
Source main: `bdfa3022859366618d6582d9a85d1d954da4c784`
Actual UTC: 2026-12-24T04:26:57.865321Z–04:26:57.903687Z
Environment: CPython 3.12.16, SQLite 3.55.0, process-local named shared-memory fixture

## Research question and source
Pinned [observer](https://github.com/lostlight530/reflective-continuum/blob/bdfa3022859366618d6582d9a85d1d954da4c784/CODE/cortex_observer.py) blob `1f9f57e6f2995797cd884e6c025542b4cd924a54`; [GraphDB](https://github.com/lostlight530/reflective-continuum/blob/bdfa3022859366618d6582d9a85d1d954da4c784/CODE/continuum_db.py) blob `d284ceba7313288c751762c74ce7f21bd407bcdd`. GraphDB joins one FTS5 table and applies the version predicate to nodes; ranking uses bm25(semantic_idx).

Hypothesis: adding only version 2 nodes preserves version 1 digest, result identities, ordering and BM25 scores for the same version-restricted query. This is different from Dec20's version-local payload replacement and Dec23's transaction boundary.

## Executed control
Use `file:dec24-version-scope?mode=memory&cache=shared`, GraphDB, CortexObserver(db,RuleEngine(),entropy_threshold=100) with deliberately loose fixture threshold. Process alpha "shared query token" and beta "query token query" at version 1 without edges; snapshot and search query "query", version 1. Then for i=0..11 process node `v2-{i}`, content `"query query query "+("extra "*i)`, version 2, no edges, and repeat snapshot/search of v1.

| Phase | Accepted | Ranked query results (id / score) |
| --- | --- | --- |
| Initial v1 | 2/2 | beta / -1.375e-06; alpha / -1e-06 |
| After v2 ingestion | 12/12 | beta / -1.6603773584905662e-06; alpha / -1.3333333333333334e-06 |

Version 1 digest before and after: `cf603c63c08653ab9c366389eefdb168a690aa537affd1f605f83a9f4fd00567`. All 14 accepted, LIQUID, depth 0; v2 entropy range -0.0..2.4849066497880004 nats. Asserted unchanged v1 digest and result content/identity set, changed scores. Order remained beta then alpha; hypothesis falsified on score criterion. Result supports corpus dependence rather than a version-local structural mutation; no claim of all-version ranking instability.

Initial script failed before observation due to shadowing datetime with wildcard import; a second attempt at the default entropy threshold failed the all-accepted assertion after the initial two v1 results at 04:26:52.342703Z, so it cannot be counted as the 14-item control. Explicitly changing threshold to 100 defines a new bounded fixture, not evidence that default acceptance is wrong. Independently `python -m CODE.tasks.convergence_drill --iterations 100` exited 0 and emitted distinct_snapshots=1, iterations=100, repeatable=true, fixed local SQLite fixture.

## Boundary and retest
A version identity, version-filtered result set and the corpus used to calculate scores are independently recordable. If citing scores longitudinally, pin the full corpus snapshot or test isolated-index comparability. Snapshot identity alone does not prove ranking identity. Repeat with rank-order-changing and negative no-insertion controls before claiming score changes imply order changes. No production store, physical durability, source truth, historical semantic drift or code change claimed; independent global counts in [R2](2026-12-24-cortex-selfcheck.md).
