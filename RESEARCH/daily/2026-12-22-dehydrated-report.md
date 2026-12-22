# R1 — 2026-12-22 / Rejected empty content need not mutate a persisted fixture

Task: reflective/gas/R1
Producer: Relay / human-requested prospective local candidate
Logical date: 2026-12-22 Asia/Shanghai
Source main: `b2a10795d54fd6109754469244adfce2846288bc`
Actual UTC: 2026-12-22T03:56:28.366964+00:00–2026-12-22T03:56:28.448360+00:00
Environment: CPython 3.12.16; SQLite 3.55.0; temporary filesystem database, no production state

Pinned [observer](https://github.com/lostlight530/reflective-continuum/blob/b2a10795d54fd6109754469244adfce2846288bc/CODE/cortex_observer.py) blob `1f9f57e6f2995797cd884e6c025542b4cd924a54`. Native `CortexObserver.process_input` accepted node valid, content fixture value; phase LIQUID, reflection depth zero, entropy -0.0 nats. Second input bad with empty content returned accepted=false, reason invalid_content. Row count was 1 after rejection. The rejected input was caught before mutation, not a tested rollback of partially written edges.

A distinct file-backed store was used instead of the previous named-memory fixture. Separate selfcheck read before writer closed and then reopened after writer close, both reporting 1 node / 0 edges. This is continuity of a temporary file under these observed local conditions only, not shared production storage or provenance of source truth. Original receipt times are retained in [R2](2026-12-22-cortex-selfcheck.md). Independent environment, repeated run, production approval, drift and full repository suite are NOT_EXECUTED or NOT_COMPUTED.
