# R1 — 2026-12-08 / exact-source bounded ingestion

## Identity and input
Task: reflective/gas/R1
Producer: Codex / GPT_NATIVE / HUMAN_REQUESTED
Base main: ed39a0d46594ab0398c4eafb707ccd48f55055e4
Observed at: 2026-12-08T01:33:45.290342+00:00
Store identity: file:gpt_dec08_reflective?mode=memory&cache=shared
Execution: Python 3.12.16, SQLite 3.53.1; 11 current source blobs checked
This repeats a known synthetic fixture as a regression observation; no novelty or independent experiment count is awarded.

## Actual outcomes
- Valid A/alpha ingestion: true
- Empty B content accepted: false
- Foreign-key violations: 0
- Version 1: one node, zero edges
- Version 2: two nodes, one edge
- Empty B was rejected; the original exception or rollback reason is not retained in this report.
- The companion [R2 selfcheck](2026-12-08-cortex-selfcheck.md) records the nonempty and empty controls from the same bounded fixture.

## Interpretation
R1 records acceptance/rejection in this invocation's synthetic input only. It is not an ingestion of the external research corpus or a production history update.
An exact-source helper copy is used to preserve the original GraphDB implementation while supporting a named in-memory store; source identity is separate from invocation identity.
Same date does not establish durable cross-task storage or cross-day comparable snapshots.

## Drift and counterevidence
Within this one fixture, added C, modified A and changed lexical top result are observed.
Historical cross-day semantic drift remains NOT_COMPUTED, not zero.
This invocation rechecks yesterday's control; it cannot supply independent empirical support or file durability.
No archive, retained production DB, external project, FTS ranking methodology or historical run is changed.

## Period handoff
The original Dec07 artifacts keep their own provenance.
W50 and December remain OPEN; no repeat W49 settlement or D7 credit.
