# R1 — 2026-12-30 / Node and lexical drift do not identify changed edge labels

- Logical Asia/Shanghai 2026-12-30; actual local control UTC 2026-12-29T16:05:45Z; pinned main `c5209c7eb53931c2be879c6ad870ad13111a4c2d`; Tree `162fc1a35fbfae256a36244cb94aae5a1bf2e1b8`; CPython 3.12.16, SQLite 3.55.0
- Current-day bounded local research using actual fixed sources in memory, not scheduled producer. Six obtained source blobs independently recomputed before execution: [CODE/continuum_db.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/continuum_db.py) blob `d284ceba7313288c751762c74ce7f21bd407bcdd`; [CODE/cortex_observer.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/cortex_observer.py) blob `7c637d60fac9538b28ee8e827f32b013503224de`; [CODE/drift_detector.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/drift_detector.py) blob `39ccd4a4b9c22a5a093a0e907c27501b1c1d230f`; [CODE/entropy_analyzer.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/entropy_analyzer.py) blob `16a22defc7d6c2ff85efbd1b7edeb880e0828632`; [CODE/reflective_validator.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/reflective_validator.py) blob `e3cf8e5cd53ee438f60056ed1af50955f9607a0d`; [CODE/tasks/cortex_selfcheck.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/tasks/cortex_selfcheck.py) blob `51b6322923cca67a782cb0ae0ac059a8f78d0dbb`

## Question and observation

Dec29 established that matching entropy can hide different edge labels. Here one fresh database retains two versions with equal node contents and endpoints, but one labeled supports and the other contradicts. Each version admits two inputs through CortexObserver; all four accepted. The actual structural delta compares version-scoped node membership and text, while lexical delta compares the top result for the phrase same. Test both against the independently computed version-local snapshot digest.

| Observed surface | Result |
| --- | --- |
| Four admissions | true / true / true / true |
| Structural delta | `{"added":[],"removed":[],"modified":[]}` |
| Lexical top-result delta | false |
| Version 1 snapshot digest | `986ca46174e9879b260daaef32d35c1e9869e16a42742dee051a8f46a740a824` |
| Version 2 snapshot digest | `e36e5c55352f3a31e1e52a4d4b54890bc292f782e78b82656c4564d82bcd1d30` |

Four actual assertions passed. Fixed implementation stores relationship labels in digest but does not include them in node structural delta or lexical result delta. Thus these two drift observables do not imply unchanged relation semantics. The support/contradict labels are authored controls, not external truth. Operational cross-day drift NOT_COMPUTED; no external runtime, physical durability, full suite or scientific replication. December MONTH_OPEN.
