# R1 — 2026-12-27 / Bounded entropy rejection retains the prior admitted snapshot

Task: reflective/gas/R1
Producer: Relay / human-requested GPT Native prospective research
Logical date: 2026-12-27 Asia/Shanghai
Source main: `e95fb7f7e1be04da4174dce04b0b7d959a2aac15`
Actual UTC: `2026-12-27T11:54:34.683128Z–11:54:34.755440Z`
Environment: CPython 3.12.16 / SQLite 3.55.0, pinned source modules loaded directly from GitHub connector text into process memory

## Evidence and executed control

Pinned [CortexObserver](https://github.com/lostlight530/reflective-continuum/blob/e95fb7f7e1be04da4174dce04b0b7d959a2aac15/CODE/cortex_observer.py), [GraphDB](https://github.com/lostlight530/reflective-continuum/blob/e95fb7f7e1be04da4174dce04b0b7d959a2aac15/CODE/continuum_db.py), [RuleEngine](https://github.com/lostlight530/reflective-continuum/blob/e95fb7f7e1be04da4174dce04b0b7d959a2aac15/CODE/reflective_validator.py) and [entropy analyzer](https://github.com/lostlight530/reflective-continuum/blob/e95fb7f7e1be04da4174dce04b0b7d959a2aac15/CODE/entropy_analyzer.py) define local behavior, not external signal truth

Hypothesis: a second valid node rejected after the bounded entropy transition remains retrievable or changes the committed snapshot. Three independent connection-local `:memory:` fixtures; each runs `CortexObserver(db, RuleEngine(), max_depth=2, entropy_threshold=t)` without a reflector. Admit `('a','stable baseline',[],1)`, record digest, submit `('b','transient candidate',[],1)`, query `semantic_search('transient',version=1)`, inspect nodes and digest. Threshold 0.7 is positive admission control

| Threshold (nats) | First / second accepted | Second depth / entropy nats | Final nodes | FTS transient | Digest |
| ---: | --- | --- | --- | --- | --- |
| 0.0 | true / false | 2 / 0.6931471805599453 | a | none | unchanged |
| 0.1 | true / false | 2 / 0.6931471805599453 | a | none | unchanged |
| 0.7 | true / true | 0 / 0.6931471805599453 | a, b | b | changed |

All first admissions returned `LIQUID`, depth 0, entropy -0.0. Both rejected second inputs returned `LIQUID`, `reflection_depth_exhausted`; the accepted second input also returned `LIQUID` with empty reasons. All final edge lists empty. Six process-input calls: four accepted and two rejected; all three fixture assertions passed. Baseline snapshot digest in all fixtures `2fbcda02b7451e0449d5a123c60d1e274963ec3dda6ec196ff6f143c3ebf0acd`; positive-control after digest `36d5ba266d68ebe08d91f503ebe1cd85a1a1e1ba3c96720856d26c0fad5154c3`. These are computed graph-payload digests, not SQLite file digests

Executed pinned [convergence drill](https://github.com/lostlight530/reflective-continuum/blob/e95fb7f7e1be04da4174dce04b0b7d959a2aac15/CODE/tasks/convergence_drill.py) separately: 100 iterations, 1 distinct snapshot, repeatable=true, fixed local fixture only

## Boundary and retest

Two rollback controls falsified the hypothesis within this constructed fixture, complementing Dec26 direct foreign-key rollback with actual observer-level policy rejection. Caller-generated fixture text has no external source-authority assertion. No external operational ingestion, durable database, physical durability, reflection callback side effects, cross-day identity, independent scientific replication or operational drift computed. Local savepoint behavior does not certify global safety. R2 is independent and uses its own stores. W52 and December OPEN
