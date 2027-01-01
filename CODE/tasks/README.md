# Bounded task entrypoints

- [convergence_drill.py](convergence_drill.py): repeatability under a fixed local fixture, not a convergence proof
- [cortex_selfcheck.py](cortex_selfcheck.py): checks named/opened database state without recursive test execution
- [insight_morpher.py](insight_morpher.py): validates caller-provided JSON signal ingestion
- [semantic_drift_audit.py](semantic_drift_audit.py): audits selected versions and writes only when explicitly supplied an output path

Update on a changed caller contract or verified defect; [task tests](../../tests/test_tasks.py) and [implementation specification](../../SPECIFICATION.md) govern validation. These entrypoints are not the historical R1/R2 records, and invocation does not itself imply healthy state, conformance or complete evidence.
