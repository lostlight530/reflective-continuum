# R1 — 2026-12-18 / Shared-memory identity is not durable identity

Task: reflective/gas/R1  
Producer: Relay / HUMAN_AUTHORIZED_SUBSTITUTE  
Logical date: 2026-12-18 Asia/Shanghai  
Actual start: 2026-12-18T02:41:44.606594Z  
Source main: `b98be51add09233704b27ef909c58bdd1fa2e0ca`  
Environment: CPython 3.12.16, SQLite 3.55.0, process-local disposable memory stores

## Sources and fixture
[SQLite upstream](https://sqlite.org/inmemorydb.html#in_memory_databases_and_shared_cache), read 2026-12-18 UTC, describes sharing by exact name within one process and reclamation when its last connection closes. One official source and one local behavior check, not multiple independent sources. [Observer](https://github.com/lostlight530/reflective-continuum/blob/b98be51add09233704b27ef909c58bdd1fa2e0ca/CODE/cortex_observer.py) blob `1f9f57e6f2995797cd884e6c025542b4cd924a54`; [GraphDB](https://github.com/lostlight530/reflective-continuum/blob/b98be51add09233704b27ef909c58bdd1fa2e0ca/CODE/continuum_db.py) blob `d284ceba7313288c751762c74ce7f21bd407bcdd`. Normalized source/test/workflow diff against the pinned main was empty; raw checkout differences in two tested paths were line endings

The actual convergence entrypoint ran 100 iterations, produced one distinct snapshot and exited 0. Open `file:gas-dec18-shared?mode=memory&cache=shared`. Ingest `named-shared` and `last-connection`, with a version-1 `bounds` edge between the two. Both admitted with LIQUID and depth 0; entropies were negative zero and 0.6479879653504061 nats

## HARD_ROLLBACK and retained state
A third input requested a version-2 edge endpoint that did not exist at that version. Actual exception: `sqlite3.IntegrityError: FOREIGN KEY constraint failed`. Attempted node absent, foreign-key check empty, and pre/post digest identical: `80c00d62ecd155eca2f083f3ec5815e1ba15f1fafef3e3469490417c058fd28a`. This verifies local transaction behavior, not source truth. Two nodes and one edge remained while the anchor was alive. [R2](2026-12-18-cortex-selfcheck.md) distinguishes live exposure and extinction on close. No production, cross-day or peer-validated claim. W51 and December stay OPEN
