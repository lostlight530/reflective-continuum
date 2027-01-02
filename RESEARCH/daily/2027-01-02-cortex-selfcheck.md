# R2 — 2027-01-02 / Named store checks are distinct from versioned lexical change

- Logical date Asia/Shanghai 2027-01-02; actual execution 2027-01-02T09:22:15Z–09:22:16Z UTC; fixed main `f60668aaf940f0a9d4384a21a599904ea8b35f27`; Git tree `4a416ad5281f737f03f8505850fc8dd2c58bca64`
- CPython 3.12.16, SQLite 3.55.0; human-authorized prospective temporary local observation, not persistent operational state or scheduled producer.

- [CODE/continuum_db.py](https://github.com/lostlight530/reflective-continuum/blob/f60668aaf940f0a9d4384a21a599904ea8b35f27/CODE/continuum_db.py) — blob `7177e758248597a5f56033cd0480143ed5a10de1`
- [CODE/cortex_observer.py](https://github.com/lostlight530/reflective-continuum/blob/f60668aaf940f0a9d4384a21a599904ea8b35f27/CODE/cortex_observer.py) — blob `7c637d60fac9538b28ee8e827f32b013503224de`
- [CODE/reflective_validator.py](https://github.com/lostlight530/reflective-continuum/blob/f60668aaf940f0a9d4384a21a599904ea8b35f27/CODE/reflective_validator.py) — blob `e3cf8e5cd53ee438f60056ed1af50955f9607a0d`
- [CODE/drift_detector.py](https://github.com/lostlight530/reflective-continuum/blob/f60668aaf940f0a9d4384a21a599904ea8b35f27/CODE/drift_detector.py) — blob `39ccd4a4b9c22a5a093a0e907c27501b1c1d230f`
- [CODE/tasks/convergence_drill.py](https://github.com/lostlight530/reflective-continuum/blob/f60668aaf940f0a9d4384a21a599904ea8b35f27/CODE/tasks/convergence_drill.py) — blob `af18b9f5b6c6e6e601632a8c952f1b19c1b93ea5`
- [CODE/tasks/cortex_selfcheck.py](https://github.com/lostlight530/reflective-continuum/blob/f60668aaf940f0a9d4384a21a599904ea8b35f27/CODE/tasks/cortex_selfcheck.py) — blob `51b6322923cca67a782cb0ae0ac059a8f78d0dbb`
- [CODE/tasks/semantic_drift_audit.py](https://github.com/lostlight530/reflective-continuum/blob/f60668aaf940f0a9d4384a21a599904ea8b35f27/CODE/tasks/semantic_drift_audit.py) — blob `c569b642a8c06cae08877b2014f015694e133426`


## Actual opened store and checks

R1 closed its connection before calling the existing `selfcheck()` against the same named temporary file. The transient file pathname is replaced by its public alias, with other result fields retained.

```json
{"checks": {"foreign_keys": true, "fts5": true, "initialization": true, "integrity": true, "rule_engine": true}, "checks_passed": true, "counts": {"edges": 2, "nodes": 4}, "database": "temporary/named.sqlite", "error_type": null, "health_scope": "named local database checks; not source truth or cross-task continuity", "healthy": true, "observed_at": "2027-01-02T09:22:16.439412+00:00", "state_status": "OBSERVED_NONEMPTY_STATE"}
```

The full-store counts 4 nodes / 2 edges span v1 and v2, each with 2 nodes / 1 edge. The resulting positive local health predicate is not an assessment of external truth or persistent operations.

The existing `run_audit()` function separately checked the same two fixture versions and caller-selected queries `selfcheck`, `run_audit`; actual output (same path redaction):

```json
{"database": "temporary/named.sqlite", "limitations": ["FTS5 lexical ranking", "caller-selected queries"], "observed_at": "2027-01-02T09:22:16.440696+00:00", "semantic": [{"query": "selfcheck", "top_result_changed": true}, {"query": "run_audit", "top_result_changed": true}], "structural": {"added": [], "modified": ["task"], "removed": []}, "versions": [1, 2]}
```

The node ID `task` has modified content without additions or removals, and both selected top lexical results change. This is scoped FTS5 lexical behavior and the selected version pair, not semantic meaning, a cross-day change, or a production drift claim. Operational drift NOT_COMPUTED.

Reopened the same file again following R2 and drift audit:

```json
{"snapshots": ["71173ad90a141e02fa0172737014dea2cbf53cd9a9ed69477931ce6affdfdab6", "62073ff16f4b5e5539a02ce2ef50bbea9c405618c2bc98e4c75b09de66057e22"], "matches_r1": true}
```

Both snapshots matched R1, despite differing from each other. Probe assertions exit 0; temporary database removed at context exit. `python -B -m unittest discover -s tests -v`: 38 passed / 0 errors; exit 0. See R1 for the separately executed 100-iteration repeatability drill and precise source inputs. No R3/R4 weekly or R5 monthly execution; W53 remains WEEK_IN_PROGRESS, January MONTH_OPEN; previous records unchanged.
