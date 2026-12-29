# 2026 Evidence Baseline

> **Current bilingual reading note / 当前双语阅读说明（2026-11-13）**  
> **中文**：这是一份有原始校准时点的基线，不能把后来 GPT Native 产物追认到旧时点；这项解释不改变历史失败、缺失或验证状态  
> **English**: This is a time-scoped baseline; later GPT Native artifacts cannot be backdated into earlier evidence. This reading note does not alter historical failures, missing evidence, or validation status


- Retrieval/calibration date: 2026-08-27
- Rule: external evidence can bound a repository claim; it does not certify a local implementation by itself

## Repository implementation anchors

Current claims are interpreted through the code that actually exists:

- `CODE/continuum_db.py` — versioned SQLite graph storage, per-connection foreign keys, external-content FTS5, savepoints, lexical search, snapshot digest
- `CODE/entropy_analyzer.py` — PageRank and Shannon entropy over normalized graph-rank values
- `CODE/drift_detector.py` — structural delta, top-FTS-result change, PageRank-score delta
- `CODE/reflective_validator.py` — explicit local validation rules and AST-based standard-library import-root checking
- `CODE/cortex_observer.py` — savepoint-scoped tentative update, validation, entropy boundary, bounded reflector loop, commit/rejection rollback
- `CODE/tasks/cortex_selfcheck.py` — named checks for one opened database
- `CODE/tasks/semantic_drift_audit.py` — selected-version structural and lexical-result comparison for caller-selected queries
- `CODE/tasks/convergence_drill.py` — repeated rebuild of one fixed local SQLite fixture
- `CODE/tasks/insight_morpher.py` — caller-provided JSON signal ingestion through `CortexObserver`

External papers, protocols, standards, SDKs, or generated research remain `REFERENCE_ONLY` unless a corresponding implementation surface exists.

## Storage identity and persistence evidence

A bare SQLite `:memory:` database belongs to the connection that opened it and disappears when that connection closes.

Therefore:

- one connection's successful write/read is evidence about that connection/store
- another default `:memory:` task is a different store unless shared identity is established
- `Nodes=0 / Edges=0` in R2 is not proof that a separate R1 ingestion failed
- R1 acceptance does not imply R2 must observe the same node
- same logical date is not a persistence identity
- repeated snapshot digest alone is not durable-memory evidence

Use:

`PERSISTENCE_LINK_NOT_VERIFIED`

or, for same-day R1/R2 comparisons:

`SAME_DAY_OBSERVATIONS / SHARED_STORE_IDENTITY_NOT_ESTABLISHED`.

A continuity claim must identify the store/process/connection/path/URI whose state is said to persist.

## Selfcheck evidence

`cortex_selfcheck.py` observes the database it actually opens, including named initialization/integrity/rule-engine surfaces and node/edge counts.

With default `:memory:` behavior, a result concerns a fresh connection-local store.

A successful named check does not establish cross-run persistence, earlier R1 ingestion success, source truth, semantic correctness, or absence of historical failures.

An empty store is interpreted as:

`INDETERMINATE_EMPTY_STATE`

unless stronger state identity and history resolve why it is empty.

## Repeatability evidence

`convergence_drill.py` is a fixed-fixture repeatability drill, not a convergence proof.

Each iteration rebuilds the same local fixture in a fresh default store and computes a snapshot digest.

One distinct digest across repeated iterations means the same represented fixture serialized to the same snapshot identity under that implementation.

Current interpretation:

`RUN_LOCAL_REPEATABILITY_ONLY`.

Historical R1 labels such as `Convergence State: SUCCESS...` are read through this executable boundary. They do not establish convergence of an adaptive system across time.

## Signal-ingestion evidence

`insight_morpher.py` validates caller-provided JSON signal shape and submits signals to `CortexObserver`.

Keep separate:

- `INGESTION_OUTCOME`
- `SOURCE_IDENTITY`
- `SOURCE_CREDIBILITY`
- `SOURCE_CLAIM_SUPPORT`
- `PERSISTENCE_LINK`

`ACCEPTED != TRUE`.

`REJECTED_FROM_INGESTION != FALSE`.

A local savepoint rollback establishes rollback of tentative SQLite changes in that savepoint only. It does not establish rollback of external files, messages, services, or world-state effects.

## Search and drift evidence

Reflective search is FTS5 lexical search, not embedding search.

The historically named `compute_semantic_delta()` asks whether the **top FTS5 lexical result** for the same query changes between two versions.

Current interpretation:

`LEXICAL_TOP_RESULT_CHANGED`.

Structural delta, lexical top-result delta, and PageRank-score delta are separate evidence surfaces.

An unchanged top lexical result is not semantic equivalence. A rank shift is not correctness or instability proof.

## Entropy and phase evidence

`calculate_topological_entropy()` computes Shannon entropy in nats over normalized finite non-negative scores, typically a PageRank distribution.

`LIQUID` and `GASEOUS` are local control labels around a configured threshold.

These values do not independently establish cognition, source truth, safety, alignment, durable memory, or global convergence.

## Source authority and claim support

Source access, source identity, source authority, exact claim support, local ingestion outcome, and broader research interpretation remain separate dimensions.

If a source is reachable but does not support the proposition attributed to it, use:

`SOURCE_CLAIM_MISMATCH`.

The 2026-08-23 Wikipedia `AI_alignment` deterministic-boundary proposition remains the explicit August reference case. Later use of the same reachable page does not upgrade that unsupported proposition or create independent corroboration.

## Historical Daily evidence through 2026-08-27

Preserve:

- 2026-08-06 original R2 runtime: `HISTORICAL_RUNTIME_UNKNOWN`
- 2026-08-07 through 2026-08-10: each R2 `26 passed / 1 error`
- 2026-08-17 through 2026-08-23: each R2 `26 passed / 1 failed`
- 2026-08-24 through 2026-08-27: each R2 `26 passed / 1 failed`, `Nodes=0`, `Edges=0`, incremental drift `NOT_COMPUTED`

Thus the retained failed-test run now extends continuously from 2026-08-17 through 2026-08-27.

Later success, path completeness, or R1 ingestion acceptance does not erase this history.

## Daily → Weekly → Monthly SOP

### R1 Daily

Interpret separately:

1. fixed-fixture repeatability result
2. signal/source identity
3. local ingestion acceptance/rejection
4. rollback reason where rejected
5. local graph-derived entropy/phase
6. source-claim support
7. persistence identity only when actually evidenced

### R2 Daily

Interpret separately:

1. opened store identity/path when available
2. module/init status
3. named database/rule-engine checks
4. node/edge counts for that store
5. complete test totals including failures/errors
6. drift as `NOT_COMPUTED` when not computed
7. empty state as `INDETERMINATE_EMPTY_STATE`

### R3/R4 Weekly

Weekly synthesis may aggregate or downgrade Daily evidence but cannot:

- erase Daily failed/error days
- convert ingestion acceptance into source truth
- convert repeated digest into durable persistence
- infer R1↔R2 continuity without shared store identity
- promote lexical stability into semantic stability
- convert `NOT_COMPUTED` transitions into a no-drift theorem

W34 `STABLE` remains bounded as:

`NO_DRIFT_DETECTED_WITHIN_R3_AVAILABLE_AUDIT_SCOPE`.

At the 2026-08-27 cutoff W35 is in progress; no final W35 result is inferred.

### R5 Monthly

Formal August R5 closure remains `OPEN` until the natural monthly lifecycle has actual retained evidence. A stage audit cannot manufacture 2026-08-28 through 2026-08-31 evidence.

## Continuity and availability

Keep separate when materially different:

- logical date/period
- original execution state
- generation/delivery state
- aggregation-snapshot visibility
- current repository presence
- database/store/run identity
- evidence completeness

A later reconciliation can repair current interpretation or path coverage. It cannot manufacture an earlier runtime result.

## External architecture references

MCP, A2A, ADK state/memory documentation, agent tracing, and evaluation literature are used only to sharpen vocabulary around state scope, trajectory/outcome, and lifecycle identity unless local implementation exists.

### 2026-11-13 阅读校准 / Reading calibration without historical rewrite

本文件的 2026 年历史证据、当时固定输入及失败记录不随后续 Graph 运行和 R1–R5 周期产物自动更新；阶段展示要依据真实 store identity、观察截止点、fixture、Git 修订与可比较结果；旧累计日志仅是历史 trace，不是新的 source-of-truth，也不能将 SAME_DATE 记录升级为共享持久 store 证据

The historical 2026 evidence, original fixtures and failures in this baseline do not automatically update when later Graph runs or R1–R5 records appear. Stage presentation needs actual store identity, cutoff, fixture, Git revision and comparable result. Legacy cumulative logs are historical traces, not a new source of truth; same-day records do not prove one shared persistent store

## Current evidence summary

The strongest repository-wide interpretation through 2026-08-27 is:

- storage behavior: implemented and connection/store scoped
- graph entropy: implemented mathematical statistic
- drift: structural / lexical-top-result / rank surfaces
- observer reflection/rollback: bounded local transaction loop
- selfcheck: task-local named checks
- convergence drill: fixed-fixture repeatability only
- signal ingestion: local acceptance/rejection only
- durable R1↔R2 persistence: not verified
- retained R2 failures: preserved through 2026-08-27
- source mismatch history: preserved
- formal August R5 closure: open

Canonical current stage record: `RESEARCH/monthly/2026-08-through-27-stage-audit.md`.

## Forward source calibration — graph difference and retrieval scope (2026-11-15)

This is a current-source interpretation of `CODE/drift_detector.py` and `CODE/continuum_db.py`. It is **not** a 2026-08-27 observation, a new R1/R2 execution, or a computed November drift result.

### Versioned structural delta is node-scoped

`compute_structural_delta(conn, v1, v2)` returns `added`, `removed` and `modified` identifiers using queries over `nodes` only. Membership changes compare node IDs across versions, while `modified` detects changed `content` for a node present at both versions. It does not query `edges`.

A returned empty node delta therefore means `NO_NODE_DELTA_DETECTED_BY_THIS_FUNCTION` for the selected versions. It does not establish that relationships, edge labels, graph topology or semantic content are unchanged. This is a material limitation for any R3/R4 report that treats `structural_delta` as graph-wide equality.

The database schema stores an edge's `source_id`, `target_id`, `relationship` and `version`. The public `GraphDB.get_all_edges(version)` currently projects rows into `(source_id, target_id)` tuples, ordered with the relationship key, but does not return that label. Consumers of that projection cannot infer relationship-label equality or count distinct relationship types merely from the returned tuples. A relationship-aware audit must inspect the labeled stored edge rows or use an explicitly implemented and tested higher-level comparison.

### FTS comparison is a selected-query observation

`compute_semantic_delta(conn, query, v1, v2)` constructs an FTS5 phrase query, takes the top `node_id` for each version using `bm25` with a deterministic node-ID tie-break, and returns whether those IDs differ. A `False` result is bounded to one selected lexical phrase and the top-result identity under that database state. It is neither full result-set equality nor semantic equivalence; an empty result on both versions also yields no top-ID change.

`compute_rank_delta(pr1, pr2, threshold)` compares provided PageRank-score dictionaries across their union of keys. It requires a finite nonnegative threshold and reports IDs with differences strictly greater than that threshold. It does not calculate or validate the provenance of those input rank distributions.

### Evidence required before a drift conclusion

| Observation | Necessary identity | Permitted statement |
| --- | --- | --- |
| Node delta | Database/store, compared versions, revision, actual command/output | Node membership/content changes seen by this function |
| Edge analysis | Stored labeled edge rows and compared versions | Relationship change only for explicitly compared labels and endpoints |
| Lexical top result | Store, version pair, precise query, index state | Selected top lexical result changed or not changed |
| Rank difference | Source rank dictionaries, version pair and threshold | Provided rank-score delta exceeds threshold |
| R1-to-R2 continuity | Both run identities and proof both opened the same persistent store | Shared-state claim only within observed identity boundary |

Any missing store or run identity remains `NOT_ESTABLISHED`. If the database was not opened and a comparison command did not run, report `NOT_COMPUTED` or `NOT_EXECUTED` rather than `STABLE`. Historical failed selfchecks, empty-store results and earlier provisional statements remain unchanged.

This source-bound evidence clarification is consolidated with the same PR's ADR/METH and specification corrections. It does not change `CODE/**`, graph fixtures or historical audits.

## Forward calibration: retrieval context and selfcheck scope (2026-12-30)

This entry does not change the August cutoff or retained earlier observations. Revision `781a0470df086508e98b8fde212d04598380c165` was checked using fixed in-memory synthetic fixtures with CPython 3.12.16 and SQLite 3.55.0. See [ADR-003](ADR/ADR-003.md) for the cross-version BM25 order reversal with unchanged selected digests and [ADR-008](ADR/ADR-008.md) for the FTS count/MATCH disagreement after deliberate removal of postings. Treat selected-version identity, shared indexed corpus, query results and named health checks as separate evidence units. The experiments are local controls, not replay of a historical operational state or proof of a corrupted real index.

本次补充是当前源代码的有界复验，不改八月历史基线或旧运行记录；检索证据须明确被比较版本及共享索引范围，具名检查与查询结果分开保留，不能用一个布尔值认定所有版本的检索稳定
