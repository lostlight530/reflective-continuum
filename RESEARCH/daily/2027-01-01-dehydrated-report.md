# R1 — 2027-01-01 / Version-scoped ingestion versus whole-store readback

- Logical date Asia/Shanghai 2027-01-01; actual acquisition/execution 2026-12-31T16:17:27Z–16:17:52Z UTC; fixed main `ae5223cd47f93b38f00b4406c9a81843df567bbd`; tree `cf9aa6218a29a0f34eac621f0dca20b77109ef3d`
- CPython 3.12.16, SQLite 3.55.0; human-authorized prospective bounded local execution, not scheduled producer, persistent operations or external experiment
- Source references below are pinned Git objects; the checkout normalized line endings of continuum_db.py, so source input is explicitly UTF-8 normalized checkout text rather than a claim of identical raw blob bytes

- [CODE/continuum_db.py](https://github.com/lostlight530/reflective-continuum/blob/ae5223cd47f93b38f00b4406c9a81843df567bbd/CODE/continuum_db.py) — blob `d284ceba7313288c751762c74ce7f21bd407bcdd`
- [CODE/cortex_observer.py](https://github.com/lostlight530/reflective-continuum/blob/ae5223cd47f93b38f00b4406c9a81843df567bbd/CODE/cortex_observer.py) — blob `7c637d60fac9538b28ee8e827f32b013503224de`
- [CODE/entropy_analyzer.py](https://github.com/lostlight530/reflective-continuum/blob/ae5223cd47f93b38f00b4406c9a81843df567bbd/CODE/entropy_analyzer.py) — blob `16a22defc7d6c2ff85efbd1b7edeb880e0828632`
- [CODE/reflective_validator.py](https://github.com/lostlight530/reflective-continuum/blob/ae5223cd47f93b38f00b4406c9a81843df567bbd/CODE/reflective_validator.py) — blob `e3cf8e5cd53ee438f60056ed1af50955f9607a0d` (metadata completed by later pinned-source readback on 2027-01-01; no new execution or change to the original observations)
- [CODE/tasks/convergence_drill.py](https://github.com/lostlight530/reflective-continuum/blob/ae5223cd47f93b38f00b4406c9a81843df567bbd/CODE/tasks/convergence_drill.py) — blob `af18b9f5b6c6e6e601632a8c952f1b19c1b93ea5`
- [CODE/tasks/cortex_selfcheck.py](https://github.com/lostlight530/reflective-continuum/blob/ae5223cd47f93b38f00b4406c9a81843df567bbd/CODE/tasks/cortex_selfcheck.py) — blob `51b6322923cca67a782cb0ae0ac059a8f78d0dbb`

## Actual source-derived fixture

The source text of `CODE/continuum_db.py` (normalized-text SHA-256 `5218493986afcea911c3e392957bb44223aa94616601f8fa85a660035c3c7d96`) and `CODE/tasks/cortex_selfcheck.py` (`97c9e67ff13e9ea54cece68b75dd9448e5523f33845515f324faf08704e1ad6a`) was read from the pinned checkout. The latter contains the actual GraphDB import; the only local edge is `selfcheck -> graphdb / imports`. This represents a source relation, not an external proposition or production topology.

Used one temporary named SQLite file (public receipt alias `temporary/source_versions.sqlite`), default RuleEngine and CortexObserver, version 1 admitted both source-text nodes and edge; version 2 admitted only graphdb. A deliberately empty-content control in version 2 was rejected. Actual assertions observed:

| Fixture | Actual result |
| --- | --- |
| Version 1 | 2 nodes, 1 directed endpoint pair, entropy 0.6479879653504061 nats; two admissions accepted |
| Version 2 | 1 node, 0 edges, entropy -0.0 nats; admission accepted |
| Rejected control | invalid_content; version 2 snapshot unchanged |
| Version 1 snapshot | `6562b984b4eb1a4c2d544e56411a27fa913e156aaea98e99b8f916f54b98e0da` |
| Version 2 snapshot | `d8c14203edf16964cedc003c8c2d4c46e244af99fca8c6d7a92199453b6adb1f` |
| Source relation | verified actual import in inspected file |

Separate existing native command `python -B -m CODE.tasks.convergence_drill --iterations 100`, exit 0, actual output `{"distinct_snapshots":1,"iterations":100,"repeatable":true,"scope":"fixed local SQLite fixture"}`. This is repeatability of its separate fixed fixture, not semantic or general convergence proof.

The source-derived versioned experiment closed R1's connection before named-path readback in the distinct R2 function; both digest identities were then re-read unchanged after R2. The matching path is proved only for this one temporary experiment and removed at completion. Historical cross-day store continuity and operational drift remain NOT_COMPUTED. January MONTH_OPEN; ISO 2026-W53 remains WEEK_IN_PROGRESS.
