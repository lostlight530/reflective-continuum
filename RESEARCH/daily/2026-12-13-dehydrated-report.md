# R1 — 2026-12-13 / Authored two-version admission and invariants

## Identity
Task: reflective/gas/R1
Actual execution UTC: 2026-12-13T12:24:15.648938+00:00
Producer: Relay / HUMAN_AUTHORIZED_SUBSTITUTE; actual manual local operation, not a scheduler receipt.
Logical date: 2026-12-13, Asia/Shanghai.
Source main at execution: [`5f61aecfd9eeb3260335a8630d5e2876de8ea28d`](https://github.com/lostlight530/reflective-continuum/tree/5f61aecfd9eeb3260335a8630d5e2876de8ea28d). Local input tree unpacked from that exact Git archive.
Python 3.12.16 / SQLite 3.53.1 / Linux x86_64.
Input: a new, isolated and named `GasStore.sqlite`, not a production store or the December 12 file. No on-disk database is published.

## Source and input
- Pinned [observer](https://github.com/lostlight530/reflective-continuum/blob/5f61aecfd9eeb3260335a8630d5e2876de8ea28d/CODE/cortex_observer.py), [graph store](https://github.com/lostlight530/reflective-continuum/blob/5f61aecfd9eeb3260335a8630d5e2876de8ea28d/CODE/continuum_db.py), [rule engine](https://github.com/lostlight530/reflective-continuum/blob/5f61aecfd9eeb3260335a8630d5e2876de8ea28d/CODE/reflective_validator.py), [convergence drill](https://github.com/lostlight530/reflective-continuum/blob/5f61aecfd9eeb3260335a8630d5e2876de8ea28d/CODE/tasks/convergence_drill.py).
- Input origin: authored fixture; no source truth or outside research claim is transferred. Each row is `[node id, text, edges, version]`; apply `CortexObserver(db, RuleEngine()).process_input(*row)` in order. Fixture JSON, compact UTF-8 SHA-256 `1ed1a17b7ffee710f088c00dea5c86d39259539baa84691549ecc44da3234cb5`:
```json
[["fixture_a","orchard ledger",[],1],["fixture_a","orchard ledger",[],2],["fixture_b","citrus ledger",[["fixture_a","fixture_b","paired"]],2],["fixture_empty","",[],2]]
```
## Executed observations
- `python -B -m CODE.tasks.convergence_drill --iterations 100` exit 0:
```json
{"distinct_snapshots": 1, "iterations": 100, "repeatable": true, "scope": "fixed local SQLite fixture"}
```
- Observer results, in original input order:
```json
[{"accepted":true,"entropy_nats":-0.0,"phase":"LIQUID","reasons":[],"reflection_depth":0},{"accepted":true,"entropy_nats":-0.0,"phase":"LIQUID","reasons":[],"reflection_depth":0},{"accepted":true,"entropy_nats":0.6479879653504061,"phase":"LIQUID","reasons":[],"reflection_depth":0},{"accepted":false,"entropy_nats":0.0,"phase":"LIQUID","reasons":["invalid_content"],"reflection_depth":0}]
```
- 3 accepted, 1 rejected from ingestion with `invalid_content`. The rejection occurred before mutation; it is not a test of a savepoint or hard rollback. Snapshot digest before and after rejection matched: `4a6745bb9a03a5e68ccf68d3bcb1a00f3738745d76726bd791a218d94227eca1`.
- Local fixture phase was LIQUID; the accepted version-2 connected graph yielded 0.6479879653504061 nats. Rejected result's numeric zero is the returned payload, not a measured production state.
- Version readback: `{"1":{"edges":[],"nodes":["fixture_a"]},"2":{"edges":[["fixture_a","fixture_b"]],"nodes":["fixture_a","fixture_b"]}}`. Reopen and lexical scope are described in the [R2 companion](2026-12-13-cortex-selfcheck.md).
- No cross-day convergence, causal interpretation, live source validation, or production health inferred. The fixed-fixture convergence drill and the paired observation are distinct from 100 independent deployments.
