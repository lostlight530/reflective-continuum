# R1 — 2026-12-16 / Transactional rejection and retained edges

## Identity and input
Task: reflective/gas/R1  
Producer: Relay / maintainer-requested native substitute  
Logical date: 2026-12-16 Asia/Shanghai  
Actual start: 2026-12-16T02:17:04.471328+00:00 (10:17:04.471328+08:00)  
Environment: CPython 3.12.16 / SQLite 3.55.0, local disposable files  
Latest main: `9e73f771b1014bc9be3be44d15d1c70d444f08d3`

- [Daily contract](https://github.com/lostlight530/reflective-continuum/blob/9e73f771b1014bc9be3be44d15d1c70d444f08d3/RESEARCH/daily/README.md), blob `29e0b9869fcbb7dab9dd0d0e7e45442633af4ac5`
- [Observer](https://github.com/lostlight530/reflective-continuum/blob/9e73f771b1014bc9be3be44d15d1c70d444f08d3/CODE/cortex_observer.py), blob `1f9f57e6f2995797cd884e6c025542b4cd924a54`; [GraphDB](https://github.com/lostlight530/reflective-continuum/blob/9e73f771b1014bc9be3be44d15d1c70d444f08d3/CODE/continuum_db.py), blob `d284ceba7313288c751762c74ce7f21bd407bcdd`
- [Convergence drill](https://github.com/lostlight530/reflective-continuum/blob/9e73f771b1014bc9be3be44d15d1c70d444f08d3/CODE/tasks/convergence_drill.py), blob `af18b9f5b6c6e6e601632a8c952f1b19c1b93ea5`
- Execution tree was exported from `d02444dfa99cdbfda0ef615fb516798c7abfb2b7`; [remote comparison](https://github.com/lostlight530/reflective-continuum/compare/d02444dfa99cdbfda0ef615fb516798c7abfb2b7...9e73f771b1014bc9be3be44d15d1c70d444f08d3) contains only two historical-audit Markdown additions. Implementation and tests therefore match the pinned current main; no current research text was substituted for executed code

## Results and counterevidence
The input is authored, not external evidence about the world. The fixed convergence fixture produced one distinct snapshot across 100 local iterations, not 100 independent replications. In the separate named admission fixture:

| Scenario | Actual result | Retained graph |
|---|---|---|
| alpha, then beta with alpha → beta | 2 accepted; local entropy -0.0 and 0.6479879653504061 nats; both LIQUID, depth 0 | 2 nodes / 1 edge |
| Empty content | `accepted=false`, `invalid_content`, no admitted write | No change |
| Dangling foreign key | `sqlite3.IntegrityError` propagated; snapshot unchanged and the attempted node absent | 2 nodes / 1 edge |

The empty-content rejection is a prewrite rule outcome; the dangling-edge failure was checked against invariant graph content after the attempted write. They are not two executions of the same rollback mechanism. `PRAGMA foreign_key_check` was empty for the retained store. No operational phase or deployed recovery follows from these fixtures. Cross-day drift and operational time-in-phase remain NOT_COMPUTED.

中文：本轮实测区分规则拒绝与外键异常后的写入回滚，图保持两个节点一条边；固定夹具重复不等于真实环境的独立复现

## Replay
Save the following as a temporary script and run `PYTHONPATH=. python replay.py <new-empty-absolute-directory>` from the repository root. The output is a request-specific receipt; execution times vary.

Script SHA-256: `e83a062068027c6762bf4d9ff6b7677151df954873b9831a497def8c6e209b69`  
Actual receipt SHA-256: `fe52dcafb1fe91163da9d2253ded71206770b1c48e74d0ad06bb42dc4f88924d` (retained as local execution evidence, not a Git attachment)

```python
from contextlib import closing
from dataclasses import asdict
from datetime import datetime, timezone
import json, platform, sqlite3, subprocess, sys
from pathlib import Path
from CODE.continuum_db import GraphDB
from CODE.cortex_observer import CortexObserver
from CODE.reflective_validator import RuleEngine
from CODE.tasks.convergence_drill import run_drill
from CODE.tasks.cortex_selfcheck import selfcheck

out = Path(sys.argv[1]).resolve()
store = out / "accepted.sqlite"
comparison = out / "fresh.sqlite"
assert not store.exists() and not comparison.exists()
start = datetime.now(timezone.utc).isoformat()
drill = run_drill(100)
assert drill["repeatable"] and drill["distinct_snapshots"] == 1
with GraphDB(str(store)) as db:
    observer = CortexObserver(db, RuleEngine())
    a = observer.process_input("alpha", "local authored anchor", [])
    b = observer.process_input("beta", "local authored edge", [("alpha", "beta", "depends_on")])
    accepted = db.snapshot_digest()
    bad = observer.process_input("blank", "", [])
    try:
        observer.process_input("dangling", "local authored dangling edge", [("missing", "dangling", "depends_on")])
    except sqlite3.IntegrityError as exc:
        failed_edge = type(exc).__name__
    else:
        raise AssertionError("missing foreign-key failure")
    assert a.accepted and b.accepted and not bad.accepted
    assert db.get_all_nodes() == ["alpha", "beta"]
    assert len(db.get_all_edges()) == 1 and db.snapshot_digest() == accepted
    assert db.conn.execute("PRAGMA foreign_key_check").fetchall() == []
with GraphDB(str(store)) as db:
    reopened = db.snapshot_digest()
    assert reopened == accepted
with GraphDB(str(comparison)) as db:
    empty = db.snapshot_digest()
    assert empty != reopened
cli = {}
for p in (store, comparison):
    run = subprocess.run([sys.executable, "-m", "CODE.tasks.cortex_selfcheck", "--database", str(p)], check=True, capture_output=True, text=True)
    body = json.loads(run.stdout)
    body["database"] = p.name
    cli[p.name] = {"exit": run.returncode, "body": body}
assert cli[store.name]["body"]["state_status"] == "OBSERVED_NONEMPTY_STATE"
assert cli[comparison.name]["body"]["state_status"] == "INDETERMINATE_EMPTY_STATE"
assert not cli[comparison.name]["body"]["healthy"]
print(json.dumps({"started_at":start,"finished_at":datetime.now(timezone.utc).isoformat(),"python":platform.python_version(),"sqlite":sqlite3.sqlite_version,"drill":drill,"admitted":[asdict(a),asdict(b)],"blank_rejected":asdict(bad),"dangling_error":failed_edge,"digests":{"accepted":accepted,"reopened":reopened,"empty":empty},"cli":cli},indent=2,sort_keys=True))
```

[R2 named-store check](2026-12-16-cortex-selfcheck.md)
