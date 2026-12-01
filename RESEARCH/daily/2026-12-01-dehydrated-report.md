# GAS Native Daily R1 — 2026-12-01 / actual fixture ingestion with rejection retained

## Identity and boundary
- Canonical task: reflective/gas/R1; Daily 2026-12-01 Asia/Shanghai.
- Producer: Codex / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY.
- Exact base main: c142c282d251b76c602328f3328957a07cb1f2c1.
- Run identity: reflective/gas/R1/20261201/local-native-fixture.
- Owning contract: RESEARCH/daily/README.md and GOVERNANCE/MAINTENANCE.md, read at base.
- Status: NATIVE_CODE_EXECUTED_ON_CONSTRUCTED_INPUT / PRODUCTION_INGESTION_NOT_OBSERVED.
- This new execution does not change November 30's NOT_EXECUTED record.

## Input and actual command
Python 3.12.14, SQLite 3.53.1, Windows sandbox. Existing CODE.tasks.insight_morpher.InsightMorpher called through python -B -X utf8 -c.
Exact constructed signals:
```json
[
  {"id":"Node_A","content":"Deterministic fixture A","edges":[]},
  {"id":"Node_B","content":"Deterministic fixture B","edges":[["Node_A","Node_B","depends_on"]]},
  {"id":"Rejected","content":"","edges":[]}
]
```
The first two mirror the repository fixed-fixture shape; the third is an explicit invalid-content control. Not harvested scientific facts or a real production feed.
Reproduction:
```python
import tempfile
from pathlib import Path
from CODE.tasks.insight_morpher import InsightMorpher
from CODE.tasks.cortex_selfcheck import selfcheck
with tempfile.TemporaryDirectory(prefix="gas-native-20261201-") as directory:
    path = Path(directory) / "fixture.db"
    morpher = InsightMorpher(str(path))
    result = morpher.morph_signals(signals)  # exact JSON array above
    print(result, morpher.db.snapshot_digest())
    morpher.db.close()
    print(selfcheck(str(path)))
    print(selfcheck())
```
Actual wrapper also emitted Python/SQLite versions, timestamp and JSON records. Exit 0; stderr empty.
Observed R1 result time: 2026-12-01T03:07:15.587026+00:00.
Private sandbox absolute prefix is redacted; stable store role is this invocation's TemporaryDirectory/fixture.db.

## Accepted, rejected and persistence evidence
- Total 3, accepted 2, rejected 1.
- Node_A accepted, no reasons; Node_B accepted, no reasons.
- Rejected input returned accepted=false, reasons=["invalid_content"].
- Snapshot digest before close: 9a13a10da3c8f4ce7da995e2d7f3dde4ecd442d80debb78b75355b2976006e13.
- Reopened exact same path after R1 connection close using the repository selfcheck function: 2 nodes, 1 edge. R2 records that separate observation.
- Rejection is validation-before-write for invalid_content, not a tested savepoint rollback or crash recovery.
- No dangling-edge rejection, reflection callback, production rollback or durable operational continuity was tested.
- Actual per-input phase/entropy were not emitted by morph_signals: phase NOT_RETAINED, entropy NOT_COMPUTED_FOR_THIS_RECEIPT. Do not invent them from accepted=true.

## Existing repeatability task
python -B -X utf8 -m CODE.tasks.convergence_drill --iterations 100 exited 0.
Actual JSON: {"distinct_snapshots":1,"iterations":100,"repeatable":true,"scope":"fixed local SQLite fixture"}.
These are 100 internal iterations of one drill, not 100 independent observations or a convergence theorem.

## EVIDENCE_DELTA
- NEW_EVIDENCE: native ingestion code actually ran on explicit constructed inputs, with invalid content rejected and same-path reopen.
- CORRECTED_INTERPRETATION: local worktree exists now; earlier acquisition failure is not silently repaired retroactively.
- UNCHANGED_BOUNDARY: INGESTION_ACCEPTED != SOURCE_TRUE; fixture persistence != production persistence.
- NEW_COUNTEREVIDENCE: one input rejected despite overall wrapper exit 0.
- UNKNOWN_RETAINED: authentic production inputs, real production store, rollback coverage and comparable longitudinal snapshots.
- NEXT_RETEST_CONDITION: separately authorized real input and named retained store with source/version identity and permitted custody.

## Delivery and cleanup
New R1/R2 documents only; no runtime, database, historical record, Actions or dependency change.
Disposable fixture.db was deleted by TemporaryDirectory exit after R2. Private paths are not published.
No whole test suite executed. W49 OPEN; monthly closure remains separate.
