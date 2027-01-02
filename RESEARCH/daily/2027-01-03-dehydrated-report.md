# R1 — 2027-01-03 / Commit versus rolled-back mutation

Logical date 2027-01-03 Asia/Shanghai. Fixed source `44aa53cd79bcdd9c98de7816344a00322e749eb7`; same executed local isolated in-memory GraphDB probe as [R2](2027-01-03-cortex-selfcheck.md), 2027-01-02T16:04:00Z; one experimental lineage, not independent replication.

## R1 bounded versioned comparison

After the paired R2-documented rollback probe, compute_structural_delta(version1, version2) was {"added":[],"removed":[],"modified":[]}. Then commit a='other' version2, leaving version1 as a='amber'. The observed results:

| Observable | After failed transaction | After committed update |
|---|---|---|
| Version1 digest | 833d07d38ab1c52141a20b0487edb7ae2101047da83cb8903ab374f379c13f3d | same |
| Version2 digest | same as version1 | bd8f16152d4d80092607e3e7cbb7aa0cfa6af61861546bd53c45e3881fb437c1 |
| Node delta | added=[], removed=[], modified=[] | added=[], removed=[], modified=[a] |
| FTS version2 query amber | a, one hit | no hit (top result differs from v1) |

compute_semantic_delta(g.conn,'amber',1,2) returned true only after committed update comparison in this probe. The label 'semantic' refers to the actual FTS5 lexical top-result comparator, not semantic truth or broad model drift. The unchanged version1 denominator separates update scope from cross-version evidence custody.

## Limitations and disposition

All assertions passed process exit 0. No actual cross-day production database, longitudinal source comparison, or independent external science validation. Preserve previous R1/R2 records; no monthly or weekly closure. Native R1 is not an independent A1 audit. No software change proposed because these narrowly constructed outcomes agree with present contract.

## Forward role correction — 2027-01-03

Original [PR #854](https://github.com/lostlight530/reflective-continuum/pull/854) reversed the role labels relative to the canonical owner paths; this dehydrated ingestion/analysis owner is R1, and the paired cortex checker is R2. The experiment is unchanged and its shared lineage remains one controlled fixture. See exact original merge and prior dated pairs for historical custody.

The original [A2 #856](https://github.com/lostlight530/reflective-continuum/pull/856) remains at its original fixed acquisition: its shared-lineage assertion is unchanged, and its two source-path/blob rows identify the earlier accepted revision, not these corrected documentary blobs. No original A1/A2 record is rewritten.
