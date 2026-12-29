> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `METHOD / PROVENANCE CONTRACT`
> - **Role:** Current reproducibility contract: **Reproducibility**
> - **Authority:** Repository-native authority for separating Git revision, environment, store/database identity, fixture identity, snapshot digest, execution result and publication identity
> - **Current meaning:** Reproduction requires revision-matched execution and comparison evidence; addressability, stored bytes or a later successful run are supporting identities rather than substitutes
> - **Evidence / implementation boundary:** Digest equality, database presence, DOI, current path presence or later success cannot prove earlier execution, semantic equivalence or cross-run reproduction
> - **Cross-document relation:** Specification owns behavior; Methodology owns procedures; dated evidence owns observed runs; publication metadata identifies archives without inheriting runtime validity
> - **Update trigger:** Update when replay identity, store identity, comparison criteria or reproduction vocabulary materially changes
> - **Preservation rule:** Historical run states remain historical even when later revisions become more reproducible

# Reproducibility

> **Current bilingual reading note / 当前双语阅读说明（2026-11-13）**  
> **中文**：复现需固定修订、数据源、store、fixture、指令与对比结论，不得从成功字样推断可复现性；本文的旧结论与历史时间点均保持其原始证据边界  
> **English**: Reproduction requires pinned revision, sources, store, fixtures, commands, and comparison, not a success label. Original conclusions and historical cutoffs retain their own evidence limits


Record commit SHA, Python and SQLite versions, operating system, database schema version, sanitized fixture or digest, query/version/threshold, command array, UTC times, exit code, artifact digest, and untested boundary. Never retain credentials or unnecessary content.

The convergence drill is intentionally a repeatability test: a fixed local fixture is rebuilt and snapshot digests are compared. It does not test model sampling, distributed scheduling, production databases, semantic truth, or long-term convergence.

Database tests use temporary or in-memory files. Production reproductions should work on a copy, record `PRAGMA integrity_check`, foreign-key state, schema SQL, journal mode, and backup/restore procedure, and avoid uploading private content.

### 中文复现检查与长期状态边界 / Reproduction and longitudinal-state boundary

复现实验必须绑定特定 Git commit、Python 环境、graph/store 与 fixture、实际执行参数和可比较的结果；相同文件名或同一天的 R1/R2 不等于共享持久化存储；某次成功不代表 R3/R4/R5 自动结算，也不代表旧研究记录已独立复现；版本 DOI 只标识被归档的代码版本而不是实时状态

Reproduction is pinned to the exact Git commit, Python environment, graph/store and fixture, command parameters and comparable outcomes. Same-name or same-day R1/R2 records do not prove shared persistent state. One success does not settle R3/R4/R5 or independently replay history. Version DOI identifies archived software, not live state

## Archived software publication and exact replay identity

The repository has a public Zenodo software publication identified by DOI `10.5281/zenodo.22791141` and publication date 2026-09-16.

The DOI identifies an archived software publication. It does not replace the exact Git revision, Python/SQLite environment, database/store identity, fixture/query, thresholds, command, and observed result needed to reproduce a revision-specific claim.

Keep these identities distinct:

```text
Zenodo publication identity != current main revision
Git commit identity != database/store identity
snapshot digest != semantic equivalence
repeatability != long-horizon convergence
archive presence != reproduction
later main state != archived publication contents
```

When a result depends on exact implementation or database state, retain the Git revision and storage identity in addition to any publication citation. Do not infer an exact archive-to-commit mapping unless the repository or publication metadata explicitly records and verifies it.

Passing results are revision-specific. If reproduction differs, first separate environment drift, schema mismatch, fixture change, nondeterministic external dependency, storage-identity mismatch, and a contract regression. Mark skipped checks explicitly.

## Falsifiable projection/store/exception comparison

For graph metrics, retain both the full persisted edge relation triples and the simple source-target projection supplied to `compute_pagerank`. An edge-only change may alter `snapshot_digest` while producing no node-structural delta, and a relation-label change may leave the projected rank/entropy unchanged.

For a persistent-state claim, record the database URI or path, connection identity, graph version, selected node+edge tuples and digest. The digest excludes the version number from its hashed payload, so matching digest strings alone do not identify the same graph version. A fresh `:memory:` store with a reconstructed fixture remains a new object. The shared-memory URI mode can instead permit simultaneous connections to see the same state, but reopening that URI after the last connection closes is not durable readback. The exact same URI and equal digest must not replace an observed storage-lifetime check; see [ADR-010](ADR/ADR-010.md).

For rollback, distinguish `DB_POST_ROLLBACK_CONTENT` from `OBSERVER_POST_EXCEPTION_FIELDS`; the former is governed by SQLite savepoints and the latter depends on the observer exception handler. The existing tests cover limited successful and rejected paths, but do not by their **presence** establish these additional negative cases. This documentation revision records source hypotheses only; no new local command execution is claimed.

## Revision-bound memory-store controls / 内存存储复验条件

The current synthetic controls at `781a0470df086508e98b8fde212d04598380c165` obtained equal initial fixture digests in two independent in-memory connections and observed divergent node sets after a mutation to only one. A named shared-memory URI showed a sentinel across overlapping connections, then an empty store on reopening after the last close. These observations used CPython 3.12.16 with SQLite 3.55.0. Retain explicit storage mode (anonymous memory, named shared memory, file-backed), writer and reader lifetime overlap, and final transaction state when claiming repeatability or continuity. An observed 100-iteration `run_drill(100)` run returned one distinct snapshot and `repeatable=True` for its fixed local fixture; this does not add a persistent-store claim.

本次实验未接触真实生产数据库，内存夹具验证的是连接与生命周期的限定机制；复验报告须注明存储方式、实际读回条件和事务结果，不能把相同 URI、同日自动化任务或重复摘要直接合并为历史持久存储证据
