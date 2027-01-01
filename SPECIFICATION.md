> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `DEFINITION / IMPLEMENTATION CONTRACT`
> - **Role:** Current implementation specification: **Reflective Continuum Engineering Specification**
> - **Authority:** Highest repository-native prose authority for current Reflective Continuum implementation semantics, subordinate to directly observed current code/machine behavior
> - **Current meaning:** Use this file to recover the real mechanics behind graph/state storage, FTS retrieval, reflection hooks, drift reporting, rollback scope, persistence identity and task wrappers
> - **Evidence / implementation boundary:** Specification presence does not prove a run occurred, semantic understanding exists, persistence spans sessions by default, rollback covers external side effects, or historical artifacts consumed current code
> - **Cross-document relation:** ADRs explain durable decisions; Methodology defines procedures; Reproducibility defines revision/store/replay identity; Pioneers files remain external context
> - **Update trigger:** Update whenever implementation or machine contracts materially change, or prose ceases to match current mechanics
> - **Preservation rule:** Existing specification history remains in place; current correction moves interpretation forward without backdating execution

# Reflective Continuum Engineering Specification

## Selfcheck output contract

`selfcheck(database)` exposes independent `checks_passed`, `state_status`, row `counts`, and the compatibility `healthy` boolean. The FTS5 named check uses `SELECT count(*) FROM semantic_idx`, without MATCH or a posting-list consistency test; it establishes table accessibility, not retrieval integrity (see [ADR-008](ADR/ADR-008.md)). A passing empty database has `state_status=INDETERMINATE_EMPTY_STATE` and `healthy=false`; passing checks on a populated store produce `OBSERVED_NONEMPTY_STATE`. Failed opening/checks produce `CHECK_FAILED`. `error_type` names an exception only when one is caught; a completed check returning false can produce `CHECK_FAILED` with `error_type=null`. `healthy=true` is limited to passing named checks on nonempty local state, not source truth, semantic validity or cross-task persistence. CLI exit status is based on `checks_passed`, preserving successful checker execution as distinct from the observed data state.

自检将检查是否通过与被检查数据状态分开，空库保持不确定，非空不自动证明来源可信、跨任务共享或系统整体健康

> **Current bilingual reading note / 当前双语阅读说明（2026-11-13）**  
> **中文**：本规范描述实际有界图状态、持久化、漂移量测与失败处理，不将意图升级为已观测能力；本文的旧结论与历史时间点均保持其原始证据边界  
> **English**: This specification describes bounded graph state, persistence, drift metrics and failure handling, not unobserved capabilities. Original conclusions and historical cutoffs retain their own evidence limits


- Version: 2026.08-r2
- Review calibration: 2026-08-27
- Status: implemented reference contract with evidence-scoped interpretation

## Purpose and non-goals

Reflective Continuum is a standard-library Python reference for versioned SQLite graph storage, FTS5 lexical search, savepoint-scoped updates, graph-derived metrics, explicit validation, bounded reflection hooks, and small task wrappers.

It is not a cognitive system, semantic embedding model, truth engine, safety proof, autonomous researcher, distributed database, or production service.

“Liquid”, “gaseous”, “cortex”, “reflection”, “entropy”, “semantic drift”, and “convergence” are project labels whose meaning is limited by the concrete implementation below.

## Machine-readable contract ownership

| Contract | Subject and owner | Evidence boundary |
| --- | --- | --- |
| [Signal](schemas/signal.schema.json) | Default JSON input shape consumed by [InsightMorpher](CODE/tasks/insight_morpher.py), with content validation owned by [RuleEngine](CODE/reflective_validator.py) | The schema is a documentary input representation; the runtime rules, configurable content limit, graph version and database checks remain separate |
| [Process result](schemas/process-result.schema.json) | Public serialized representation of the [CortexObserver ProcessResult](CODE/cortex_observer.py), including acceptance, phase, reflection depth, entropy and reasons | A described result shape is not a persisted-store receipt or proof of rollback |
| [Drift report](schemas/drift-report.schema.json) | [Version-scoped audit](CODE/tasks/semantic_drift_audit.py) emits an ordered pair of positive version integers `[v1, v2]` and structural/lexical observations | Exactly two version positions are required; shape alone cannot establish measured drift, source truth or query semantics |

The drift-report schema requires both version positions with `minItems: 2` and prohibits extra entries with `items: false`. This describes the existing report shape; no runtime code or database contract changes. The standard-library [repository tests](tests/test_repository.py) check declaration structure and the exact-pair keywords, not general JSON Schema instance conformance. Runtime tasks do not execute a JSON Schema validator. Update a schema when its owning interface materially changes or a verified mismatch requires correction; when asserting instance conformance, record the exact independent validator, schema, input and result.

## Repository realization map

### `CODE/continuum_db.py`

`GraphDB` implements versioned SQLite storage.

- default database argument: `:memory:`
- foreign keys: enabled and verified per connection
- node key: `(node_id, version)`
- edge key: `(source_id, target_id, relationship, version)`
- FTS5: external-content index with synchronization triggers
- explicit savepoints: fork/commit/rollback behavior
- snapshot digest: sorted content identity selected by the declared version; the version value is **not** hashed inside the payload and must be retained separately

A bare `:memory:` database is connection-local. A default task observation cannot prove cross-task, cross-process, or cross-day persistence.

### `CODE/entropy_analyzer.py`

Implements PageRank, normalized rank output, Shannon entropy in nats, and a configured entropy-threshold comparison.

The resulting entropy is a graph statistic, not semantic truth, cognition, safety, or global system disorder.

### `CODE/drift_detector.py`

Keeps three comparisons separate:

- structural node delta
- historically named `compute_semantic_delta()` = **top FTS5 lexical-result identity change** for the same query
- PageRank-score delta above a supplied threshold

The lexical result is not an embedding/general semantic-equivalence measure.

### `CODE/reflective_validator.py`

`RuleConfig` and `RuleEngine` define executable local validation policy. ADR prose does not become runtime configuration. The entropy threshold has explicit finite/nonnegative validation; the separate depth/count range predicates are not comprehensive strict integer schema checks. Observer construction applies its own depth type check (see [ADR-007](ADR/ADR-007.md)).

The standard-library import-root check is not a sandbox or behavioral proof.

### `CODE/cortex_observer.py`

`CortexObserver.process_input()` validates an input, opens a savepoint, mutates the local graph tentatively, recomputes validation/metrics, optionally invokes a bounded reflector, and commits or rolls back the local savepoint.

`ProcessResult.accepted` means only that this local control-flow/transaction path accepted the input under the current rules and opened store.

It does not establish external truth, source authority, safety, durable persistence, or convergence.

### `CODE/tasks/**`

Current bounded wrappers include:

- `cortex_selfcheck.py`
- `semantic_drift_audit.py`
- `convergence_drill.py`
- `insight_morpher.py`

A task result is evidence about its declared inputs/store and checked properties only. `InsightMorpher.morph_signals` submits a batch sequentially, with no enclosing batch-wide savepoint; an unexpected exception can leave earlier accepted signals in the selected store and prevent creation of its ordinary aggregate result (see [ADR-006](ADR/ADR-006.md)).

## Task input, output and termination contract

The wrappers' CLI dispositions differ; a normal JSON return and exit zero are not interchangeable across tasks.

| Task | Input and store | Normal return and CLI exit predicate |
|---|---|---|
| `insight_morpher` | Nonempty JSON list; each signal has `id`, `content`, optional `edges` and `version`; the CLI creates its default in-memory store | `total`, `accepted`, per-signal IDs and rejection reasons; exit zero iff all counted signals are accepted; malformed input or an unexpected exception can prevent the report |
| `semantic_drift_audit` | Database path, one or more nonblank queries and integer from/to version flags | Structural node delta and per-query top-result change; exit one iff any lexical top result changed, not merely when structural differences exist |
| `cortex_selfcheck` | Optional database path, default in-memory | Exit zero iff named checks pass; a passing empty store still has `healthy=false` |
| `convergence_drill` | Integer iteration count 1..1000; fresh local store per iteration | `iterations`, `distinct_snapshots`, `repeatable` and scope; exit zero iff fixed-fixture digests match |

`GraphDB.__init__` opens the database, executes schema initialization and commits. The audit and selfcheck `--output` flags control report-file emission, not SQLite open mode; the absence of an output flag does not guarantee that a named database is unchanged. The existing test `tests/test_tasks.py::TaskTests.test_audit_does_not_write_implicitly` checks the working-directory entries for its shared-memory fixture, not byte equality of a file-backed store or CLI exit behavior. Its other cases check repeatability scope, empty-state observation, reopening a named store, and failed opening. These tests are narrower than the full CLI contract described above.

四个任务的退出判据不同：摄入要求正常返回的全部信号被接受，漂移审计按词法首项是否变化确定退出码，自检按具名检查结果确定退出码，重复性演练按固定夹具摘要是否一致确定退出码；没有报告文件不代表数据库只读，现有测试也未验证所有 CLI 路径或文件库字节不变

## Runtime and persistence contract

Runtime code uses the Python standard library. SQLite must provide FTS5.

A continuity claim MUST identify the store whose state is said to persist. Useful identity evidence may include:

- filesystem DB path
- explicit SQLite URI/shared-memory identity
- connection/process/run/task identity
- graph version
- snapshot digest together with the store/revision that produced it

A repeated digest without shared durable-store identity demonstrates represented-content repeatability, not persistence through time.

## Transaction contract

Savepoints are local SQLite transaction boundaries. Rejection/rollback applies to tentative graph changes inside an active savepoint when the rollback operation succeeds. The observer supplies the actual GraphDB to the reflector; callbacks must preserve that savepoint, including using `commit=False` for tentative mutations and not committing/rolling back the enclosing connection. The API does not constrain arbitrary hook behavior. An inner release within a caller-owned outer transaction is not an outer commit (see [ADR-002](ADR/ADR-002.md) and [ADR-004](ADR/ADR-004.md)). The observer explicitly resets its `phase/current_depth` fields when handling internal `_RejectedInput`, but **does not reset them in the unexpected-exception branch**. Therefore a rolled-back SQLite graph and an in-memory observer still labelled `GASEOUS` may coexist after a failed caller reflector.

It does not establish atomic rollback of observer-object fields, caller hook state, external services, messages, files, or world-state side effects.

Unexpected database/programming failures propagate rather than becoming successful `ProcessResult` states; rollback failure may itself raise an error, and database readback then determines what actually survived.

## Search and delta contracts

FTS5 search is lexical and caller-query scoped. The external-content `semantic_idx` index covers the shared nodes table; `version` limits matching candidate rows but does not partition BM25 corpus statistics. Thus rank order for selected versions can change when other versions enter the corpus, even with unchanged selected-version digests. Preserve the indexed corpus identity/population as part of a rank-sensitive retrieval comparison (see [ADR-003](ADR/ADR-003.md)).

- structural delta → added/removed/content-modified **node** IDs only; edge-only changes are not measured by `compute_structural_delta`
- lexical top-result delta → whether top FTS5 result identity changes
- rank delta → PageRank score shifts above caller threshold

Synthetic/test transitions and operational transitions are distinct evidence classes. An unresolved transition origin is not promoted into an operational-transition claim.

## Analysis contract

PageRank requires a declared valid graph. `GraphDB.get_all_edges` exposes only source/target pairs; distinct relationship labels between the same endpoints are indistinguishable for `compute_pagerank` and duplicate pairs are collapsed. The iteration loop stops on the declared tolerance or after `max_iterations`; it does not report an independent convergence certificate. Entropy normalizes finite non-negative scores and reports nats, and zero entropy alone cannot distinguish an empty score collection from a singleton normalized distribution.

A phase threshold is a local policy condition, not a physical/cognitive phase theorem.

`convergence_drill.py` rebuilds a fixed local fixture and compares snapshot digests. Its strongest supported interpretation is:

`FIXED_FIXTURE_REPEATABILITY_OBSERVED`.

Not:

`SYSTEM_CONVERGENCE_PROVED`.

## Validation and source contract

Keep these states separate:

- module import/init success
- database initialization/integrity
- local validation acceptance
- transaction commit/rollback
- source identity/authority
- exact source-claim support
- durable persistence continuity
- higher-level research conclusion

`ACCEPTED != TRUE`.

`REJECTED_FROM_INGESTION != FALSE`.

If a reachable source does not support the proposition attributed to it, current interpretation uses `SOURCE_CLAIM_MISMATCH` regardless of ingestion outcome.

### 长期状态、失败与研究阶段 / Longitudinal state, failure and research stages

本工程规范定义同一 store／事务／索引的有界语义，但 R1/R2 同日记录不能推定共享数据库，R3/R4 的一致性判断需要真实复查，R5 的月度阶段必须尊重自然月结束与缺口；任何阶段展示都必须附 source revision、store identity、fixture、已执行检查和显式失败，不能把已发布 DOI 或过时日志当作实时运行凭证

This specification defines bounded store, transaction and index semantics, not automatic identity across same-day R1/R2 records. R3/R4 alignment requires observed checks; R5 monthly stages respect natural closure and gaps. Stage views require source revision, store identity, fixture, actually executed checks and explicit failures; DOI publication or old logs are not live runtime receipts

## State continuity contract

A continuity claim names the object whose state is said to continue and evidence linking both observations.

Same logical date is not enough.

In particular, if R1 reports accepted signals and R2 reports `Nodes=0 / Edges=0`, do not infer either persistence or data loss until a shared database/store identity is established.

Current required label:

`SAME_DAY_OBSERVATIONS / SHARED_STORE_IDENTITY_NOT_ESTABLISHED`.

When linkage is absent, use states such as:

- `PERSISTENCE_LINK_NOT_VERIFIED`
- `TRANSITION_ORIGIN_NOT_COMPUTED`
- `HISTORICAL_RUNTIME_UNKNOWN`

## Daily / Weekly / Monthly research SOP

Historical research artifacts remain point-in-time records. This SOP governs current interpretation and future canonical reconciliation; it does not rewrite old artifacts.

### R1 Daily

A current R1 interpretation records separately:

1. fixed-fixture repeatability result
2. signal and source identity
3. local ingestion acceptance/rejection
4. rollback reason where rejected
5. graph-derived entropy/phase as local metrics
6. exact source-claim support as a separate evidence judgment
7. persistence identity only when actually evidenced

Do not use `Convergence State` as a global convergence claim.

### R2 Daily

A current R2 interpretation records separately:

1. opened-store identity/path when available
2. module/init status
3. named DB/rule checks actually performed
4. node/edge counts for that store
5. complete test totals including failed/errors
6. drift as `NOT_COMPUTED` when not computed
7. empty DB as `INDETERMINATE_EMPTY_STATE`

A selfcheck with 26 passing and 1 failed check is not an all-pass selfcheck.

### R3/R4 Weekly

Weekly synthesis may aggregate, preserve, or downgrade Daily evidence but cannot:

- erase Daily failed/error days
- convert R1 acceptance into source truth
- convert repeated digest into durable memory
- infer R1↔R2 persistence without shared store identity
- promote lexical stability into semantic stability
- convert `NOT_COMPUTED` operational transitions into a no-drift theorem

Historical W34 `STABLE` remains bounded as:

`NO_DRIFT_DETECTED_WITHIN_R3_AVAILABLE_AUDIT_SCOPE`.

At the 2026-08-27 cutoff W35 is still in progress; no final W35 result is inferred.

### R5 Monthly

A partial stage audit may reconcile evidence to its cutoff. Formal monthly closure requires actual natural-month evidence and must not create future-day history.

Formal August R5 status at 2026-08-27: `OPEN`.

## Historical August evidence boundary

Preserve at minimum:

- 2026-08-06 original R2 runtime unknown
- 2026-08-07 through 2026-08-10: `26 passed / 1 error`
- 2026-08-17 through 2026-08-27: `26 passed / 1 failed`
- R1↔R2 persistence link not verified
- 2026-08-23 source-claim mismatch

Later successful tasks or complete path inventory do not erase these records.

Dated stage authority: [2026-08-27 August-through-27 stage audit](historical-audits/03-stage-and-period-audits/2026-08-27--august-through-27--stage-audit.md). The former `RESEARCH/monthly/2026-08-through-27-stage-audit.md` path was archived on 2026-09-15 (same blob `81e02ef9ffa9a1c14a3ab16eed7d914ecb452460`); the baseline's former path remains its historical citation. The 2026-12-30 [recovered original R2 report](METHODOLOGY/METH-005-evidence-continuity-reconciliation.md#2026-08-06-r2) adds report-body custody, not raw runtime verification.

## Security and ownership

Callers own database-file permissions, authentication, authorization, isolation, backups, encryption, retention, quotas, and incident response.

FTS query limits and standard-library-only import checks do not provide a security sandbox.

This specification changes no runtime implementation, dependency set, presentation behavior, deployment state, or private automation/control strategy.

## 2026-11-15 source-grounded measurement and transaction corrections

The statements below follow the source path at `0abc7321f17853fcd6874ad81ee98f6ffb48e899`. This revision of the prose does **not** claim a newly executed test.

**Structural comparison:** `CODE/drift_detector.py::compute_structural_delta` compares rows of the `nodes` table, returning added/removed node IDs and changed node contents. It does not inspect the `edges` table. An edge-only change can therefore produce empty `added`, `removed`, and `modified` lists even though the represented graph changed. A structural-zero result is **node-structure-only**; it cannot certify complete graph equality.

**Lexical comparison:** `compute_semantic_delta` compares only one top FTS5 result ID per version for the quoted caller query. Both sides missing a match return `False` (not changed) despite having no retrieved evidence of semantic equivalence. `compute_rank_delta` compares input mappings with missing keys interpreted as score zero; these scores must already belong to identified comparable graph versions.

**Graph entropy:** `calculate_topological_entropy` returns `0.0` if total score mass is zero; a one-node normalized distribution also has zero Shannon entropy. Such equal scalar outcomes do not mean equivalent graph state. `check_phase_boundary` uses `>`, not `>=`, for its configured threshold.

**Snapshot identity:** `GraphDB.snapshot_digest(version)` hashes sorted node and edge tuples selected *by* version, but the version number is not included inside the serialized payload. If two versions have identical selected content, they can have identical digests; a digest alone cannot identify which version or persisted database supplied it.

**Rollback scope:** `GraphDB.savepoint` rolls back SQLite changes on any propagated `BaseException`, but it cannot automatically roll back `CortexObserver.phase`, `current_depth`, external actions performed by a supplied `reflector`, or a caller's state. `CortexObserver` explicitly resets phase/depth when catching its internal `_RejectedInput`; unexpected exceptions propagate and do not pass through that reset branch. Consequently a failed reflector can leave observer object fields reflecting a pre-failure phase despite database rollback. Never interpret SQLite rollback as an atomic state transition across object + database + external world.

**Forward qualification (2026-12-30):** the earlier rollback statement assumes a live savepoint and successful rollback; the current callback interface allows connection-level commits to invalidate that savepoint. The current transaction contract above and ADR-002 specify the applicable boundary. This does not replace the November observation.

**Falsification fixtures (not run here):** compare identical nodes with only an edge relation changed; compare two absent-result FTS5 searches; compare equal-content versions and their digests; inject an exception from a reflector after entering `GASEOUS`, then inspect database and object phase separately. Retain DB URI/path, version, fixture, source SHA, Python/SQLite/FTS5 environment, command and exact output before reporting observed results.

## Directory reading boundaries

[CODE](CODE/) is the Python implementation package; see the directory-local guide for module responsibilities. [Schemas](schemas/) contains machine-readable JSON Schema contracts, with schema-specific roles above. [Tests](tests/) contains executable checks whose names identify their exercised surface. Directory-local guides describe responsibilities without becoming runtime, schema or validation inputs. Use this specification and [reproducibility](REPRODUCIBILITY.md) as their owning reading routes.

[Task wrappers](CODE/tasks/) are caller-oriented adapters for selfcheck, drift audit, fixed-fixture convergence and signal morphing. Their authority remains the exact invocation contract.
