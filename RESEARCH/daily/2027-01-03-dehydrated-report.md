# Dehydrated Report — 2027-01-03 / Commit versus rolled-back mutation

Logical date 2027-01-03 Asia/Shanghai. Fixed source `44aa53cd79bcdd9c98de7816344a00322e749eb7`; same executed local isolated in-memory GraphDB probe as [R1](2027-01-03-cortex-selfcheck.md), 2027-01-02T16:04:00Z; one experimental lineage, not independent replication.

## R2 bounded versioned comparison

After R1 rollback, compute_structural_delta(version1, version2) was {"added":[],"removed":[],"modified":[]}. Then commit a='other' version2, leaving version1 as a='amber'. The observed results:

| Observable | After failed transaction | After committed update |
|---|---|---|
| Version1 digest | 833d07d38ab1c52141a20b0487edb7ae2101047da83cb8903ab374f379c13f3d | same |
| Version2 digest | same as version1 | bd8f16152d4d80092607e3e7cbb7aa0cfa6af61861546bd53c45e3881fb437c1 |
| Node delta | added=[], removed=[], modified=[] | added=[], removed=[], modified=[a] |
| FTS version2 query amber | a, one hit | no hit (top result differs from v1) |

compute_semantic_delta(g.conn,'amber',1,2) returned true only after committed update comparison in this probe. The label 'semantic' refers to the actual FTS5 lexical top-result comparator, not semantic truth or broad model drift. The unchanged version1 denominator separates update scope from cross-version evidence custody.

## Limitations and disposition

All assertions passed process exit 0. No actual cross-day production database, longitudinal source comparison, or independent external science validation. Preserve previous R1/R2 records; no monthly or weekly closure. Native R2 is not an independent A2 audit. No software change proposed because these narrowly constructed outcomes agree with present contract.
