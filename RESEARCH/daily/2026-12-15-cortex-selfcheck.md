# R2 — 2026-12-15 / Named-store checks preserve scope

## Identity
Task: reflective/gas/R2
Producer: Codex / HUMAN_AUTHORIZED_SUBSTITUTE
Logical date: 2026-12-15 Asia/Shanghai
Source main: 1fec62f19fd053f55e4c4e5a1563a36831fa1427
Actual selfcheck UTC: 2026-12-15T02:02:52.320165+00:00
Named store: dated authored retry store, not production or yesterday's database.

## Actual state
Before-close and after-reopen digest: 4a9544f0a5910e946859724e3874c7e122cdd1c5e38c30012ad8fc412402dd96
foreign_key_check: []
Selfcheck foreign_keys, fts5, integrity, rule_engine, initialization: true within this named store
Nodes: 2; edges: 0
State: OBSERVED_NONEMPTY_STATE
Same-file reopen is not crash durability, cross-day continuity or semantic source truth.
The source output's healthy=true is restricted to its explicit named-store health_scope, not global health.

## Tests
33 current materialized tests passed, exit0.
Existing pinned workflow input was included before this suite; no repository workflow modified.
Module imports and named database checks completed.
Raw stdout/stderr are retained in the actual dated receipt.
The prior invalid-schema attempt remains separate; no failed observation rewritten.

## Limits
Cross-day semantic drift NOT_COMPUTED.
Operational transition counts and time-in-phase NOT_COMPUTED; authored fixture events are not operational cognition.
W50 R3/R4 separate and unresolved by this daily selfcheck; natural December OPEN.
[R1 acceptance/rejection](2026-12-15-dehydrated-report.md).
