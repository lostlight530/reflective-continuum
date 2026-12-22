# R2 — 2026-12-22 / Named file readback before and after writer closure

Task: reflective/gas/R2
Producer: Relay / human-requested prospective local candidate
Logical date: 2026-12-22 Asia/Shanghai
Source main: `b2a10795d54fd6109754469244adfce2846288bc`

Actual native selfcheck function [cortex_selfcheck.py](https://github.com/lostlight530/reflective-continuum/blob/b2a10795d54fd6109754469244adfce2846288bc/CODE/tasks/cortex_selfcheck.py) blob `51b6322923cca67a782cb0ae0ac059a8f78d0dbb`; temporary file fixture shared with [R1](2026-12-22-dehydrated-report.md), one writer and distinct reader connections, both same pinned revision. File removed after the actual tests.

| UTC | Point | Nodes/edges | Result |
| --- | --- | --- | --- |
| 2026-12-22T03:56:28.447816+00:00 | writer live, independent reader handle | 1 / 0 | OBSERVED_NONEMPTY_STATE |
| 2026-12-22T03:56:28.448347+00:00 | after writer closure, reopened file | 1 / 0 | OBSERVED_NONEMPTY_STATE |

Both calls reported foreign_keys, fts5, integrity, rule_engine and initialization true. Two of two checker calls returned checks_passed, not two repository tests or independent scientific replications. Compare Dec21 two distinct named-memory URIs and Dec20 close-reopen loss; the new file fixture remains across closure in this observed process. No separate process, crash recovery, independent authority, drift or full suite executed.
