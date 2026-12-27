# R2 — 2026-12-28 / Healthy named readback does not establish the fate of an attempted input

- Producer: Relay, human-authorized same-day prospective Native substitute; separate actual check from R1, not scheduled GPT Native
- Logical Asia/Shanghai 2026-12-28; actual UTC 2026-12-27T17:04:35Z; main `783cc87196c9255891796c17745cd664bf7b190e`; tree `18fd5d55a7616328aba3b92dcad03df3fced86ec`
- CPython 3.12.16 / SQLite 3.55.0; source [cortex_selfcheck.py](https://github.com/lostlight530/reflective-continuum/blob/783cc87196c9255891796c17745cd664bf7b190e/CODE/tasks/cortex_selfcheck.py) blob `51b6322923cca67a782cb0ae0ac059a8f78d0dbb`

## Independent selfcheck path

Create two fresh named-memory fixtures retaining each anchor connection. Both admit anchor. One forces reflection via threshold .1 then raises a fixture RuntimeError in reflector. Comparator uses threshold 100 and admits later node. Call native selfcheck and separately open a reader on the respective live named store to compare pre-attempt graph digest and search laterword.

| Local fixture | Actual observation UTC | Node/edge counts | Five checks / healthy | Store condition | Digest unchanged | Query laterword |
|---|---|---|---|---|---|---|
| file:dec28-raise?mode=memory&cache=shared | 2026-12-27T17:04:35.897612Z | 1 / 0 | true / true | OBSERVED_NONEMPTY_STATE | true | 0 |
| file:dec28-accept?mode=memory&cache=shared | 2026-12-27T17:04:35.899002Z | 2 / 0 | true / true | OBSERVED_NONEMPTY_STATE | false | 1 |

All ten check booleans true (foreign_keys, fts5, integrity, rule_engine, initialization per store), no selfcheck error. Both control assertions passed. A healthy store report can coexist with a failed attempt or a successful subsequent mutation; scoped selfcheck is not evidence of attempt completion, observer phase reset, external effect, physical durability or source truth. Same-store readback holds only within each anchored fixture. No direct R1 store sharing, cross-day continuity, operational drift, or independent scientific replication. Full repository suite NOT_EXECUTED, December MONTH_OPEN.
