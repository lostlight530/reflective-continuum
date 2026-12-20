# R1 — 2026-12-20 / Count-preserving replacement is not a no-op

Task: reflective/gas/R1
Producer: Relay / local research candidate
Logical date: 2026-12-20 Asia/Shanghai
Source main: `aa413cef6230a26b150dbbeb69b1b9fcc719a642`
Environment: CPython 3.12.16, SQLite 3.55.0; local named shared-memory database, no external data

[Native observer](https://github.com/lostlight530/reflective-continuum/blob/aa413cef6230a26b150dbbeb69b1b9fcc719a642/CODE/cortex_observer.py) executed four fixture inputs with node ID `node20`, no edges, and one keeper connection to `file:relay-dec20-role-check?mode=memory&cache=shared`. Separate `python -m CODE.tasks.convergence_drill --iterations 100` observed one distinct snapshot on its own fixed fixture, not on this observation sequence.

| Step | Version | Text | Result | Version-1 digest | FTS hits amber v1 / cobalt v1 / amber v2 |
| --- | ---: | --- | --- | --- | --- |
| First | 1 | amberfixture | ACCEPTED / LIQUID / depth 0 | `78359eb5…` | 1 / 0 / 0 |
| Same replay | 1 | amberfixture | ACCEPTED / LIQUID / depth 0 | `78359eb5…` | 1 / 0 / 0 |
| Replacement | 1 | cobaltfixture | ACCEPTED / LIQUID / depth 0 | `404c9413…` | 0 / 1 / 0 |
| Other version | 2 | amberfixture | ACCEPTED / LIQUID / depth 0 | `404c9413…` | 0 / 1 / 1 |

All four one-vertex projections returned negative zero entropy. The first and replaced v1 digests were `78359eb522cf431295965c58ace8cc222c83ccb17aaf35ec2c359ec2918bab66` and `404c9413a4129a3c3f10b90f7dbe6e3e8bd808ce2eec3bb9ea4c127ea1d6c594`. These identify projected content, not database-file bytes or durable history. The v2 projection after the fourth event had the first v1 digest; they are still separate version identities. The [separate selfcheck connection](2026-12-20-cortex-selfcheck.md) observed whole-store counts. No rejected transaction was exercised in this fixture. Stable cardinality and local entropy do not exclude content drift. No external source truth, production durability or formal convergence inferred.
