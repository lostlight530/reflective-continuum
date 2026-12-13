# R2 — 2026-12-13 / Same-store reopen and version-local lexical difference

## Identity
Task: reflective/gas/R2
Actual selfcheck observation UTC: 2026-12-13T12:24:15.653021+00:00
Producer: Relay / HUMAN_AUTHORIZED_SUBSTITUTE; actual manual local operation, not a scheduler receipt.
Logical date: 2026-12-13, Asia/Shanghai.
Source main at execution: [`5f61aecfd9eeb3260335a8630d5e2876de8ea28d`](https://github.com/lostlight530/reflective-continuum/tree/5f61aecfd9eeb3260335a8630d5e2876de8ea28d). Local input tree unpacked from that exact Git archive.
Python 3.12.16 / SQLite 3.53.1 / Linux x86_64.
Input: a new, isolated and named `GasStore.sqlite`, not a production store or the December 12 file. No on-disk database is published.

## Execution and retained state
- [R1 input and admission protocol](2026-12-13-dehydrated-report.md), input SHA-256 `1ed1a17b7ffee710f088c00dea5c86d39259539baa84691549ecc44da3234cb5`. R2 used a distinct open after closing R1 on the same named path; different logical dates never imply persisted state identity.
- Snapshot before close `4a6745bb9a03a5e68ccf68d3bcb1a00f3738745d76726bd791a218d94227eca1`; after reopening `4a6745bb9a03a5e68ccf68d3bcb1a00f3738745d76726bd791a218d94227eca1`, with empty `PRAGMA foreign_key_check` output.
- [Repository selfcheck](https://github.com/lostlight530/reflective-continuum/blob/5f61aecfd9eeb3260335a8630d5e2876de8ea28d/CODE/tasks/cortex_selfcheck.py) `selfcheck("GasStore.sqlite")` result:
```json
{"checks":{"foreign_keys":true,"fts5":true,"initialization":true,"integrity":true,"rule_engine":true},"checks_passed":true,"counts":{"edges":1,"nodes":3},"database":"GasStore.sqlite","error_type":null,"health_scope":"named local database checks; not source truth or cross-task continuity","healthy":true,"observed_at":"2026-12-13T12:24:15.653021+00:00","state_status":"OBSERVED_NONEMPTY_STATE"}
```
- The three node rows count two versions of `fixture_a` plus one `fixture_b`; they are not three unique entity IDs. One edge. This is named local state, not crash recovery or operational health.

## Comparative control
- [Version-only lexical audit](https://github.com/lostlight530/reflective-continuum/blob/5f61aecfd9eeb3260335a8630d5e2876de8ea28d/CODE/tasks/semantic_drift_audit.py): `run_audit("GasStore.sqlite", ["orchard","citrus"], 1, 2)` on those stored versions:
```json
{"database":"GasStore.sqlite","limitations":["FTS5 lexical ranking","caller-selected queries"],"observed_at":"2026-12-13T12:24:15.653767+00:00","semantic":[{"query":"orchard","top_result_changed":false},{"query":"citrus","top_result_changed":true}],"structural":{"added":["fixture_b"],"modified":[],"removed":[]},"versions":[1,2]}
```
- Within this fixture, the structural addition is `fixture_b`; `orchard` kept the same top lexical result and `citrus` changed from no match. These are query-conditioned checks, not semantic validity or cross-run drift.
- Cross-day Incremental Drift: NOT_COMPUTED; the Dec12 store and Dec13 authored versions are not comparable transition inputs. A strong interpretation would require a separately retained common source and comparable state universe.

## Test evidence
- `python -B -m unittest discover -s tests` exit 0, 33 tests. No code, test, workflow or public runtime changed. The suite and this paired observation are not organizationally independent verification.
- W50 and December remain open at this cutoff.
