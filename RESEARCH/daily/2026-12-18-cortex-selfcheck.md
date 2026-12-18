# R2 — 2026-12-18 / The same URI does not prove persistence

Task: reflective/gas/R2  
Producer: Relay / HUMAN_AUTHORIZED_SUBSTITUTE  
Logical date: 2026-12-18 Asia/Shanghai  
Source main: `b98be51add09233704b27ef909c58bdd1fa2e0ca`

The pinned [cortex self-check](https://github.com/lostlight530/reflective-continuum/blob/b98be51add09233704b27ef909c58bdd1fa2e0ca/CODE/tasks/cortex_selfcheck.py), blob `51b6322923cca67a782cb0ae0ac059a8f78d0dbb`, ran through its actual `selfcheck()` function on independent connections opened in the same Python process. [R1](2026-12-18-dehydrated-report.md) identifies the live anchor. These function calls returned normally; there is no CLI exit code for them

| Observation UTC | Database identity | Nodes/edges | Recorded state |
| --- | --- | ---: | --- |
| 02:41:44.661252Z | named `gas-dec18-shared` URI, anchor open | 2/1 | OBSERVED_NONEMPTY_STATE; healthy true in this assessment |
| 02:41:44.662122Z | private `:memory:`, control | 0/0 | INDETERMINATE_EMPTY_STATE; healthy false |
| 02:41:44.662711Z | identical named URI after closing last connection | 0/0 | INDETERMINATE_EMPTY_STATE; healthy false |

All three calls reported initialization, foreign keys, integrity, FTS5 and RuleEngine true. A reused URI alone does not prove persisted state. Selected suite: 31/31 passed. The disk-fixture tests `test_selfcheck_reopens_named_persistent_store` and `test_selfcheck_failed_open_is_not_an_empty_success` were NOT_EXECUTED in the read-only test context. Drift NOT_COMPUTED; no comparable persistent operational store, and no on-disk or cross-process persistence was tested
