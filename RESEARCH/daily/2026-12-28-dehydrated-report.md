# R1 — 2026-12-28 / SQLite rollback does not establish observer-state or reflector-effect compensation

- Producer: Relay, human-authorized same-day prospective Native substitute, not scheduled GPT Native
- Logical Asia/Shanghai 2026-12-28; actual UTC 2026-12-27T17:04:35Z; main `783cc87196c9255891796c17745cd664bf7b190e`; tree `18fd5d55a7616328aba3b92dcad03df3fced86ec`
- CPython 3.12.16 / SQLite 3.55.0, temporary memory SQLite fixtures; fixed Git-byte-verified [observer](https://github.com/lostlight530/reflective-continuum/blob/783cc87196c9255891796c17745cd664bf7b190e/CODE/cortex_observer.py) `7c637d60fac9538b28ee8e827f32b013503224de`, [database](https://github.com/lostlight530/reflective-continuum/blob/783cc87196c9255891796c17745cd664bf7b190e/CODE/continuum_db.py) `d284ceba7313288c751762c74ce7f21bd407bcdd`

## Question and actual control

Dec27 compared bounded rejection and admitted snapshots. Today compare unexpected reflector exceptions, normal reflection exhaustion and positive acceptance as different paths. Hypothesis: when graph rollback succeeds, observer phase/depth and authored reflector's outer list marker also revert. Every fresh fixture admits anchor a; then proposes b. For two negative fixtures max_depth=1 and entropy_threshold=.1, reflector records depth; exception case inserts hook node inside the same savepoint before raising RuntimeError. Exhaustion hook does not change graph; acceptance case uses threshold=100. Query FTS and compare version-local digest to before.

| Condition | Outcome | Observer phase/depth | Digest unchanged | Hook marker | Final nodes | FTS hook / b |
|---|---|---|---|---|---|---|
| unexpected reflector error | RuntimeError | GASEOUS / 1 | true | [1] | a | 0 / 0 |
| bounded exhaustion | rejected/reflection_depth_exhausted | LIQUID / 0 | true | [1] | a | 0 / 0 |
| positive acceptance | accepted | LIQUID / 0 | false | [] | a,b | 0 / 1 |

Actual two control assertions passed, with separate initial anchor admissions checked. The hypothesis is falsified: both unsuccessful graph paths retain equivalent version-local payload but only structured rejection resets observer phase/depth, neither automatically removes the outside list marker. The unexpected exception rollback removed the tentative hook node and FTS entry. This is an executable local witness to the documented distinction, not a new production incident or fix. No external source truth, independent replication or physical durability inferred. Full suite NOT_EXECUTED; operational drift NOT_COMPUTED; December MONTH_OPEN. Separate current [R2](2026-12-28-cortex-selfcheck.md) uses independently instantiated fixtures, not this R1 store.
