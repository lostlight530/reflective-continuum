# R1 — 2026-12-26 / Foreign-key rejection preserves the prior version-local snapshot

Task: reflective/gas/R1
Producer: Relay / human-requested GPT Native prospective research
Logical date: 2026-12-26 Asia/Shanghai
Source main: `8214e96feb43259c355f5114a3d758eed05bd4bb`
Actual UTC: 2026-12-26T02:25:43.280195Z–02:25:43.284874Z; SQLite 3.55.0, CPython memory execution of pinned [GraphDB](https://github.com/lostlight530/reflective-continuum/blob/8214e96feb43259c355f5114a3d758eed05bd4bb/CODE/continuum_db.py)

Hypothesis: an edge failure after an uncommitted node insert leaves the new node searchable. Three independent memory stores at versions 1, 2, 3 each receive node a with baseline content and a snapshot digest. In savepoint control, insert b with transient content and commit=False; then insert b→missing edge with commit=False. Catch SQLite IntegrityError outside the context. Assert equal digest and empty FTS result for transient.

| Version | FK rejection | Before/after digest | Nodes | Transient search |
|---|---|---|---|---|
| 1 | yes | a0f9c1b51ca3c4dd32359f88221cc0aba7dabdabeddffba1dbb90cfc62434970 | a | empty |
| 2 | yes | same | a | empty |
| 3 | yes | same | a | empty |

All three assertions passed. The version-specific digest is equal across these fixtures because the digest payload omits the numeric version; equal hashes do not establish equal version identities. The result falsifies the stated hypothesis only for these fixtures. Direct SQL-facing GraphDB calls bypass source admission. No actual operational storage, CortexObserver policy, external truth, drift/entropy, or physical durability tested. Original fixture repeatability and full test suite NOT_EXECUTED here; W52 and December OPEN.
