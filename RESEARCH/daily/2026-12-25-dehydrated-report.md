# R1 — 2026-12-25 / Version-local ranking can reverse without a version-local state change

Task: reflective/gas/R1
Producer: Relay / human-requested GPT Native prospective research
Logical date: 2026-12-25 Asia/Shanghai
Source main: `a3437218a1209682b3f7d71785b4ebc3e3b3391f`
Actual UTC: 2026-12-25T02:45:53.049147Z–02:45:53.061318Z
Environment: CPython 3.12.16, SQLite 3.55.0, named shared-memory fixtures

## Research question and source

Pinned [GraphDB](https://github.com/lostlight530/reflective-continuum/blob/a3437218a1209682b3f7d71785b4ebc3e3b3391f/CODE/continuum_db.py): version filtering is applied after FTS5 MATCH; bm25 ranking uses the shared corpus. Dec24 showed score changes but not order changes. Hypothesis: stable version-1 node content implies stable version-1 order even with other-version corpus growth. Falsification requires same digest and set but reversed order.

## Executed control

For each filler length 0, 30, 200, independently create GraphDB `file:dec25-rank-control-{filler}?mode=memory&cache=shared`; insert short "query" and long "query query " + 15 "extra " tokens at version 1. Query "query" before intervention. Add 12 v2 nodes containing only "other" tokens (1, 30, or 200), then open another GraphDB against same named URI while writer is alive. Assert unchanged v1 digest.

```python
from CODE.continuum_db import GraphDB
for filler in (0,30,200):
    uri=f'file:dec25-rank-control-{filler}?mode=memory&cache=shared'
    db=GraphDB(uri)
    db.insert_node('short','query',1)
    db.insert_node('long','query query '+'extra '*15,1)
    before=db.semantic_search('query',version=1); digest=db.snapshot_digest(1)
    for i in range(12):
        db.insert_node(f'v2-{i}',('other '*filler).strip() or 'other',2)
    reader=GraphDB(uri)
    after=reader.semantic_search('query',version=1)
    assert reader.snapshot_digest(1)==digest
    print(filler,before,after,digest)
    reader.close(); db.close()
```

| Other-version token count per node | Before short / long | After short / long | After order |
| ---: | --- | --- | --- |
| 1 | -1.5714285714285714e-06 / -1.1e-06 | -2.058583376369198 / -0.7501617388464027 | short, long |
| 30 | same | -2.6555725555162657 / -2.470300051643038 | short, long |
| 200 | same | -2.712790215140824 / -2.9647364495409794 | long, short |

All three v1 digest reads: `245b2f586d6cf93b3ce26a25b49e0475e83a120db0fce65ef292e3bef2972c80`. All 42 direct inserts completed across three fresh fixtures; this bypasses CortexObserver admission and is an implementation-level storage/retrieval control only. Rule-admission count NOT_EXECUTED. First invocation failed before the rank experiment due to a wildcard import shadowing datetime; retained as failed attempt, second explicit-import invocation produced observations above. The separate convergence drill performed 100 fixed-fixture iterations and returned distinct_snapshots=1, repeatable=true.

## Boundary and retest

One of three constructed corpus conditions reverses rank with no v1 snapshot change. This is not a production ranking failure rate, semantic truth, graph-drift measurement or persistent memory beyond live shared-memory anchor. Future tests must pin the scoring corpus and query and distinguish ingestion model from direct insertion.
