# R2 — 2026-12-21 / Two healthy fixture reads do not establish a shared store

Task: reflective/gas/R2
Producer: Relay / maintainer-requested prospective local candidate
Logical date: 2026-12-21 Asia/Shanghai
Source main: `0941fd4c0db5d8321a7da3250477cffef9ae2c43`

The fixed [selfcheck function](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/CODE/tasks/cortex_selfcheck.py) opened four separate reader connections while the two distinct R1 keeper connections were live. The two URIs were `file:relay21-identity-left?mode=memory&cache=shared` and `file:relay21-identity-right?mode=memory&cache=shared`. Source modules were loaded in memory after exact Git blob checks. These are direct function calls, not a standalone CLI or Actions execution.

| UTC | Target and point | Nodes / edges | Native result |
| --- | --- | ---: | --- |
| 03:22:26.454319 | Left before marker | 1 / 0 | OBSERVED_NONEMPTY_STATE |
| 03:22:26.454586 | Right before marker | 1 / 0 | OBSERVED_NONEMPTY_STATE |
| 03:22:26.454995 | Left after left-only marker | 2 / 0 | OBSERVED_NONEMPTY_STATE |
| 03:22:26.455222 | Right after left-only marker | 1 / 0 | OBSERVED_NONEMPTY_STATE |

Bounded selfcheck calls: 4/4 returned `checks_passed=true` (four calls, not four repository tests). The comprehensive repository test suite was `NOT_EXECUTED`; no suite test total or pass count is reported. The test separately asserted counts, fixture states and divergence after the left-only marker. The result is a control comparison with [R1](2026-12-21-dehydrated-report.md), demonstrating distinct stores despite matching initial digest. It is not an independent operator, cross-process or durable-store replication. Drift: `NOT_COMPUTED`; full repository suite and native CI: not executed for this local candidate.
