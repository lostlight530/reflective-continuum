# R1 — 2026-12-14 / Explicit schema before ingestion

## Identity
Task: reflective/gas/R1
Producer: Codex / HUMAN_AUTHORIZED_SUBSTITUTE
Logical date: 2026-12-14 Asia/Shanghai
Actual execution UTC: 2026-12-14T02:41:36.616807+00:00
Source main: 33143490d970d1b73e2d76d357a1d526920e4b7b
Environment: Python 3.12.16 / Windows 11
Input is an authored local control, not a harvested source or production store.

## Input and result
```json
[{"id":"authored-custody-control-20261214","content":"Repeatable inputs do not establish independent replication","edges":[],"version":1}]
```
Raw input SHA-256: aff3d4756ae9f289ef743c4c1c6c09a3402dbbfaedbc2da94ede19763ccfb4f9
morph_from_file: total 1, accepted 1, reasons [].
One node, no edges. This empty edge case is not relationship ingestion coverage.

## Failure custody
Initial authored input incorrectly used title/source fields. The strict parser raised ValueError before valid ingestion.
The first local database was preserved; retry used a distinct named database.
This was an operator fixture error, not a repository defect or a successful negative-control assertion.
No code or rule was weakened to admit it.
The corrected signal uses only id/content/edges/version, matching the current parser contract.

## Bounded evidence
Convergence drill exit 0: 100 fixed internal iterations, one distinct snapshot.
This is not 100 independent experiments.
External acquisition, source truth and production effects: NOT_EXECUTED.
Cross-day semantic drift: NOT_COMPUTED.
[R2 same-store verification](2026-12-14-cortex-selfcheck.md).
