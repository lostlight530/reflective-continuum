# GAS Weekly R4 — 2026-W49 / reference custody is not graph truth

Canonical Task: reflective/gas/R4; closed Nov30–Dec06 Asia/Shanghai
Actual review Dec07; producer Codex; base 499027b6d8e88fe9f43636a20fb7a221f64c30f2
Task Status: BOUNDED_REFERENCE_REVIEW_COMPLETED_WITH_GRAPH_PROVENANCE_GAPS

## Coverage
The same 14 R1/R2 records and exact blobs in the paired R3 inventory were read
R1/R2 pair is a pair of task identities, not two independent replications
Link and source identity, accepted graph edges, version membership and external source truth are separate predicates

## Reference and topology findings
Nov30's same projected state cannot identify a common store
Dec01's constructed reopen is a local persistence observation only
Dec03–04 source mismatch/framing warnings are retained, not silently upgraded by current code availability
Dec05–06 explicitly identify LF-normalized remote module execution; this does not add source authenticity
No retained production edge/citation dataset exists in this reviewed evidence population for an exhaustive historical orphan/citation count
Historical graph-wide dangling/citation totals: NOT_COMPUTED, not zero
Today's separate fixture foreign-key query returned no violations; it is W50 and not a W49 reference audit numerator

## Decision and counterevidence
Do not infer reference entailment from a valid node ID or SQLite foreign key
A relation can resolve structurally while citing an incorrect source or unrelated version
No citation rewrite or archive reingestion justified
Retest requires a named retained graph export, source/version mapping and a comparable snapshot
No dependency, credential, permission, workflow, frontend, formal data or sealed archive change. Existing historical failures remain unchanged.
