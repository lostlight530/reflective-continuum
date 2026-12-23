# R1 — 2026-12-23 / Observer acceptance is not outer-transaction persistence

Task: reflective/gas/R1
Producer: Relay / human-requested GPT Native prospective research
Logical date: 2026-12-23 Asia/Shanghai
Source main: `289c2f761c967724f661c4a7ad6853938f8006ed`
Actual UTC: 2026-12-23T04:20:24.152990Z–2026-12-23T04:20:24.156194Z
Environment: CPython 3.12.16, SQLite 3.55.0, temporary process-local shared-memory URI

## Source and hypothesis

Pinned [observer](https://github.com/lostlight530/reflective-continuum/blob/289c2f761c967724f661c4a7ad6853938f8006ed/CODE/cortex_observer.py) blob `1f9f57e6f2995797cd884e6c025542b4cd924a54` and [GraphDB](https://github.com/lostlight530/reflective-continuum/blob/289c2f761c967724f661c4a7ad6853938f8006ed/CODE/continuum_db.py) blob `d284ceba7313288c751762c74ce7f21bd407bcdd`

Research hypothesis: acceptance by the native observer inside a caller-owned savepoint describes the inner operation, not the final transaction disposition. Hold the node ID, version, URI and rule engine fixed; choose outer rollback versus outer release, using distinct content labels to distinguish the retained state. No external source claim or production store is implicated

## Actual controlled observation

Open `file:dec23-gas-nested?mode=memory&cache=shared` with GraphDB and construct CortexObserver(db,RuleEngine()). Start from empty version 1. Call db.fork('outer_abort'); process_input('test','abort token',[]); inspect transaction and digest; then rollback_fork. Repeat using outer_commit and 'commit token', then commit_fork

| Stage | Accepted / transaction state | Snapshot digest | Graph / FTS readback |
| --- | --- | --- | --- |
| Inner result, outer_abort still active | true / in_transaction=true | cb59c2c888263f2e98b68e92a667e762b0ec382d1d847486a6046e537ab7b5de | provisional |
| After outer rollback | original acceptance unchanged | 57501e5c6808b3e14852a4ea21dc7873abf9409032a06f9b740c973e83f62cf7 | nodes=[], query abort=[] |
| Inner result, outer_commit still active | true / in_transaction=true | be2499ec3bf8d95ede6d5b38fd4cc9106f0aafc0259c35607e9abaa469da4bac | provisional |
| After outer release | original acceptance unchanged | be2499ec3bf8d95ede6d5b38fd4cc9106f0aafc0259c35607e9abaa469da4bac | nodes=['test'], query commit returns version 1, content commit token, score -1e-06 |

Both ProcessResults were accepted=true, phase LIQUID, reflection_depth=0, entropy_nats=-0.0, reasons=(). No ingestion rejection occurred; outer caller rollback is a different mechanism from the validation-before-mutation case on Dec22 and the internal failed-edge and reflection exhaustion controls retained earlier. Assertion verified rolled-back digest equals the initial empty digest; second assertion verified only the intended node persisted while the anchor remained live

Actual `python -m CODE.tasks.convergence_drill --iterations 100` exit 0, JSON output {"distinct_snapshots":1,"iterations":100,"repeatable":true,"scope":"fixed local SQLite fixture"}. This is a fixed-fixture repeatability check distinct from the two transaction controls, not 100 independent studies

## Boundary

Record the scope of an acceptance receipt and the enclosing transaction outcome separately. A receipt cannot retrospectively certify a rolled-back effect. Reader-check observations are retained independently in [R2](2026-12-23-cortex-selfcheck.md), not inferred from R1 acceptance. Cross-process durability, physical crash, independent authority, and historical drift NOT_EXECUTED. No implementation or previous record is changed
