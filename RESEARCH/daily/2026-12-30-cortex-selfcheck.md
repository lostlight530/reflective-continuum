# R2 — 2026-12-30 / Snapshot content equality does not identify version

- Logical Asia/Shanghai 2026-12-30; actual observation 2026-12-29T16:05:45.604742+00:00 UTC; pinned main `c5209c7eb53931c2be879c6ad870ad13111a4c2d`; Tree `162fc1a35fbfae256a36244cb94aae5a1bf2e1b8`; current bounded local named-memory fixture independent of R1, not scheduled producer
- Actual fixed source: [CODE/continuum_db.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/continuum_db.py) blob `d284ceba7313288c751762c74ce7f21bd407bcdd`; [CODE/cortex_observer.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/cortex_observer.py) blob `7c637d60fac9538b28ee8e827f32b013503224de`; [CODE/drift_detector.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/drift_detector.py) blob `39ccd4a4b9c22a5a093a0e907c27501b1c1d230f`; [CODE/entropy_analyzer.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/entropy_analyzer.py) blob `16a22defc7d6c2ff85efbd1b7edeb880e0828632`; [CODE/reflective_validator.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/reflective_validator.py) blob `e3cf8e5cd53ee438f60056ed1af50955f9607a0d`; [CODE/tasks/cortex_selfcheck.py](https://github.com/lostlight530/reflective-continuum/blob/c5209c7eb53931c2be879c6ad870ad13111a4c2d/CODE/tasks/cortex_selfcheck.py) blob `51b6322923cca67a782cb0ae0ac059a8f78d0dbb`

## Independent selfcheck path

A live anchor in a fresh shared-memory named store holds the same node ID/content at versions 1 and 2; native selfcheck opens its own connection while the anchor remains live. Three assertions passed: equal version-local digest, two observed node rows and zero edge rows, and native checks_passed true. Native checker receipt follows:

```json
{
  "observed_at": "2026-12-29T16:05:45.604742+00:00",
  "database": "file:d30gas-control?mode=memory&cache=shared",
  "checks": {
    "foreign_keys": true,
    "fts5": true,
    "integrity": true,
    "rule_engine": true,
    "initialization": true
  },
  "counts": {
    "nodes": 2,
    "edges": 0
  },
  "checks_passed": true,
  "state_status": "OBSERVED_NONEMPTY_STATE",
  "healthy": true,
  "error_type": null,
  "health_scope": "named local database checks; not source truth or cross-task continuity"
}
```

Version 1 digest `5d8a6ba0dd5c02e9fb0e5e217fc3e69ea0ee975910a517284c0c7486c4071826` equals version 2 digest `5d8a6ba0dd5c02e9fb0e5e217fc3e69ea0ee975910a517284c0c7486c4071826`. Snapshot_digest intentionally selects node ID/content and labeled edges scoped to a version but does not serialize the version number. Equal digests establish content equality within these constructed inputs, not identical version identity or durable cross-task continuity. Downstream custody should retain both explicit version and digest. Native check counts rows across versions and is not a version-specific graph identity. Five individual checks passed, no error; no claim of physical storage after the anchor closes. Operational drift NOT_COMPUTED; full suite and independent scientific replication NOT_EXECUTED. W53 in progress, December MONTH_OPEN.
