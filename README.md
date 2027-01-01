# Reflective Continuum | 反射连续体

> **Current bilingual reading note / 当前双语阅读说明（2026-11-13）**  
> **中文**：CODE 实现与实际 RESEARCH 产物决定可核实行为，反思系统名称、页面展示和旧累计日志均不是自行验证；本文的旧结论与历史时间点均保持其原始证据边界  
> **English**: CODE and actual RESEARCH artifacts bound verifiable behavior; names, visual pages, and accumulated legacy logs are not self-certifying. Original conclusions and historical cutoffs retain their own evidence limits


[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22791141.svg)](https://doi.org/10.5281/zenodo.22791141)

Latest registered checkpoint identified on 2026-12-31 UTC: [v2026.12-20-d20-as-of-evidence-checkpoint](https://github.com/lostlight530/reflective-continuum/releases/tag/v2026.12-20-d20-as-of-evidence-checkpoint) · [Version DOI](https://doi.org/10.5281/zenodo.25440808). The DOI badge above identifies the software-family concept; see [Release and Archival Policy](RELEASE_POLICY.md) for the version lineage.

Current archival continuation (verified 2027-01-01): [2026 year-end snapshot](https://github.com/lostlight530/reflective-continuum/releases/tag/v2026.12-31-evidence-snapshot) · [Version DOI](https://doi.org/10.5281/zenodo.25826964). The preceding December 20 pointer retains its dated observation scope.

[Public reference map / 双仓参考阅读图](https://lostlight530.github.io/reflective-continuum/) · [Open Research / 开放科研](./OPEN_RESEARCH.md) · [Research Template / 科研模板](./RESEARCH_TEMPLATE.md)

The public homepage presents two independently expandable schematic readers: controlled transitions in Axiom-0 and versioned graph observations in Reflective Continuum. Each links to its own implementation and sources; these schematic graphics are not measured traces or a cross-repository runtime.

公开主页以两个独立可展开的示意阅读区呈现 Axiom-0 受约束转换与 Reflective 版本图谱观测，各自链接实现与来源；示意图不是测量轨迹或跨仓运行时

Reflective Continuum is a standard-library Python reference for versioned graph storage and bounded analysis. It provides SQLite graph storage (durability requires an identified persistent store and observed commit/readback; the default `:memory:` is connection-local and a named shared-memory URI remains lifetime-scoped), synchronized FTS5 lexical search, node-version deltas, PageRank-derived Shannon entropy, explicit validation, savepoint-scoped ingestion, and optional bounded reflection hooks.

Reflective Continuum 是一个基于 Python 标准库的版本化图存储与有界分析参考实现；它提供 SQLite 图存储（持久化要求已识别的持久库及实际提交/readback，默认 `:memory:` 仅属于当前连接，而命名共享内存 URI 受连接生命周期限制）、同步的 FTS5 词法搜索、节点版本差异、由 PageRank 派生的 Shannon 熵、显式校验、保存点作用域内的写入，以及可选的有界反射钩子；

## Governing knowledge and evidence | 长期知识、规范与证据

- [Engineering specification](SPECIFICATION.md) | 工程规范
- [Project manifesto](MANIFESTO.md) | 持久研究愿景，非运行时能力或证据权威
- [AI use disclosure](AI_USE_DISCLOSURE.md) | AI 辅助研究、执行溯源与人工验收边界
- [ADR index](ADR/INDEX.md) | 长期架构决策与实现边界
- [Methodology index](METHODOLOGY/INDEX.md) | 测量、解释与证据连续性方法
- [Evidence baseline](EVIDENCE_BASELINE.md) | 有日期边界的证据基线，不是实时周期状态页
- [Reproducibility](REPRODUCIBILITY.md) | Git revision / environment / store / fixture / command / result 边界
- [Release policy](RELEASE_POLICY.md) | 软件出版、归档对象与 later `main` 的边界
- [Security policy](SECURITY.md) | 安全策略
- [Long-term maintenance contract](GOVERNANCE/MAINTENANCE.md) | 当前维护规则；不定义图运行时语义
- [Daily](RESEARCH/daily/) · [Weekly](RESEARCH/weekly/) · [Monthly](RESEARCH/monthly/) | 原生记录（日度／周度／月度）
- [Historical research and maintenance index](historical-audits/RESEARCH_MAINTENANCE_HISTORY_INDEX.md) | 历史阶段、周期与归属
- [Historical audit and current retained-period index](historical-audits/INDEX.md) | 独立 A1/A2、D 系列、原目录迁移定位及十二月 AS_OF 记录 · [January 2027 retained-record route / 一月记录导航](historical-audits/2027-01/README.md)

The ADR and Methodology indexes are durable current navigation surfaces. Dated evidence/audit records remain point-in-time evidence for their own cutoffs and are not silently promoted into current runtime state.

## Executable contracts | 可执行合同

### Storage and search | 存储与搜索

Nodes are keyed by `(node_id, version)`. Edges are keyed by `(source_id, target_id, relationship, version)`, with both endpoints required at the same version. Every connection enables and verifies SQLite foreign keys. Insert, update, and delete triggers synchronize node content to an external-content FTS5 index. Node upserts use `ON CONFLICT DO UPDATE`, not `REPLACE`.

节点以 `(node_id, version)` 为键；边以 `(source_id, target_id, relationship, version)` 为键，两个端点必须位于同一版本；每个连接都会启用并验证 SQLite 外键；插入、更新和删除触发器把节点内容同步到外部内容 FTS5 索引；节点更新使用 `ON CONFLICT DO UPDATE`，不使用 `REPLACE`；

Search is quoted lexical phrase matching, optionally scoped to a version, limited to 1–100 results, and ordered deterministically by BM25 score and identifiers. It is lexical retrieval, not semantic equivalence.

搜索采用带引号的词法短语匹配，可限定版本和 1–100 条结果，并按 BM25 分数与标识符确定性排序；它是词法检索，不代表语义等价；

### Deltas and analysis | 差异与分析

The bounded comparison APIs are:

- Structural delta: sorted added, removed, and content-modified **node** identifiers between versions; the current `compute_structural_delta` does **not** compare edge rows, so an edge-only graph change can be invisible.
- Search-result delta: whether the top lexical result changes for the same caller-declared query. Version filtering restricts candidate rows, not the shared FTS index's BM25 corpus statistics.
- Rank delta: nodes whose absolute PageRank score shift exceeds a caller-declared non-negative threshold.

有界比较 API 包括：结构差异返回版本间新增、删除和内容修改的节点；搜索结果差异报告同一指定查询的首个词法结果是否变化，版本筛选只限制候选行而不隔离共享 FTS 索引的 BM25 语料统计；排名差异返回 PageRank 分数绝对变化超过调用者所设非负阈值的节点；

PageRank validates nodes, edges, and configuration, collapses duplicate source-target pairs (relationship labels have already been omitted by `get_all_edges`), and normalizes output. This rank is not a multigraph/relationship-aware measure. Shannon entropy is computed from normalized finite non-negative PageRank scores and reported in nats. Empty score mass and a singleton normalized distribution can both yield zero entropy; neither scalar nor a threshold result establishes graph identity, intelligence, instability, truth, or safety.

PageRank 校验节点、边和配置，并对来源/目标相同的边对去重；`get_all_edges` 已丢弃 relationship 标签，因此该排名不刻画多重关系边的语义；Shannon 熵由有限非负分数归一化计算，单位为 nat；空质量和单节点归一化分布均可能得到零熵，单一阈值结果不能证明图身份、智能、不稳定性、真理或安全性；

### Validation, transactions, and hooks | 校验、事务与钩子

`RuleConfig` is executable policy. Content and identifiers are validated explicitly; Python source checks use the AST and the current interpreter's standard-library module set. ADR prose is documentation, not runtime configuration.

`RuleConfig` 是可执行策略；内容和标识符会被显式校验；Python 源码检查使用 AST 与当前解释器的标准库模块集合；ADR 文本是文档，不是运行时配置；

`CortexObserver.process_input` validates caller data and performs accepted database ingestion inside one SQLite savepoint. Policy rejection returns a structured `ProcessResult`; unexpected database, reflector and programming exceptions propagate after attempted rollback. A valid active savepoint is required for rollback; caller hooks must avoid connection-level commits/rollbacks and use noncommitting tentative writes. Releasing an inner savepoint does not commit an enclosing transaction. **SQLite rollback does not guarantee restoration of the observer object's `phase/current_depth` fields on unexpected exceptions, or compensation of reflector side effects.** Above the configured entropy threshold, an optional reflection hook runs at most once per depth before recomputation. Exhausting the bound rejects; rollback of tentative local database changes requires the still-active savepoint.

`CortexObserver.process_input` 校验调用者数据，并在 SQLite 保存点作用域内写入；策略拒绝返回结构化 `ProcessResult`，意外的数据库、反射回调与程序错误会在尝试回滚后继续抛出；回滚必须依赖实际有效的保存点，回调须避免连接级提交或回滚，并通过非提交方式写入暂态数据；内层保存点释放不代表外层事务已提交；**这不保证异常路径上的 `phase/current_depth` 对象字段被恢复，也不会补偿回调已产生的外部副作用**；超过配置熵阈值后每层最多调用一次反射钩子，耗尽深度则拒绝，本地暂态修改的回滚仍依赖有效保存点；

## Task entrypoints | 任务入口

Tasks are importable libraries with bounded CLIs. Default report output is structured JSON on stdout. `semantic_drift_audit` and `cortex_selfcheck` write a report file only when an explicit `--output` path is supplied. Opening a database still initializes the `GraphDB` schema and commits; it is not a read-only database inspection. Use an isolated copy when examining a retained database.

任务既可作为库导入，也提供有界 CLI；默认在标准输出打印结构化 JSON；`semantic_drift_audit` 与 `cortex_selfcheck` 仅在显式提供 `--output` 路径时写报告文件；打开数据库仍会初始化 `GraphDB` 结构并提交，因此不是只读数据库检查；核查留存库时使用隔离副本；

```text
python -m CODE.tasks.insight_morpher signals.json
python -m CODE.tasks.semantic_drift_audit graph.db "declared query" --from-version 1 --to-version 2
python -m CODE.tasks.cortex_selfcheck --database graph.db
python -m CODE.tasks.convergence_drill --iterations 100
```

The convergence drill rebuilds a fixed local fixture and compares snapshot digests. It is a repeatability check, not a general convergence claim.

收敛演练会重建固定本地夹具并比较快照摘要；它是重复性检查，不是一般性的收敛证明；

## Migration warning | 迁移警告

Databases created with the earlier edge schema require an explicit migration before this revision is used. Do not silently reinterpret or overwrite rows. Back up the database, record schema and environment, migrate a copy, verify foreign keys and `PRAGMA integrity_check`, and test restore procedures before replacing an operational file.

使用旧版边结构创建的数据库必须先显式迁移；不要静默重释或覆盖数据；请先备份并记录结构与环境，在副本上迁移，验证外键和 `PRAGMA integrity_check`，并在替换运行文件前测试恢复流程；

## Verification | 验证

Selfcheck separates `checks_passed` (named database/rule checks) from `state_status` and the compatibility `healthy` flag. Empty stores return `INDETERMINATE_EMPTY_STATE` with `healthy=false`, even when checks pass. Nonempty stores with passing checks return `OBSERVED_NONEMPTY_STATE`; this is not a semantic, source-truth or continuity guarantee. CLI exit zero means checks passed, not that the store is populated. The named FTS5 check counts rows without MATCH and is not a posting-list integrity or known-token retrieval test. Failed opening/checks return `CHECK_FAILED` and nonzero exit.

自检输出区分检查结果与被检查状态，空库不再以 `healthy=true` 表达；退出码零只代表具名检查通过，不证明已摄入、来源可信、共享持久化或系统整体健康；FTS5 具名检查采用无 MATCH 的行计数，不验证倒排项完整性或指定词能否实际检索

The commands below are local verification entry points and require SQLite with FTS5. No GitHub Actions workflow runs the Python runtime suite; the Pages build runs a targeted static reader regression before publishing. A Pages deployment is not evidence for runtime behavior, research claims, or document semantics. From the repository root, run:

以下命令是本地验证入口，并要求 SQLite 支持 FTS5；仓库当前没有运行 Python runtime 测试套件的 GitHub Actions 工作流；Pages 构建在部署前执行静态阅读区的针对性回归检查；Pages 发布不能作为 runtime、研究结论或文档语义的验证证据；在仓库根目录执行：

```text
python -m compileall -q CODE tests scope_guard.py
python -m unittest discover -s tests -v
python -m CODE.tasks.cortex_selfcheck
python -m CODE.tasks.convergence_drill --iterations 100
```

Record the commit SHA, Python and SQLite versions, fixture or digest, query/version/threshold, commands, exit codes, and untested boundaries. Passing results apply only to the tested revision and configuration.

请记录提交 SHA、Python 与 SQLite 版本、夹具或摘要、查询/版本/阈值、命令、退出码和未测试边界；通过结果只适用于被测试的版本与配置；

## Non-goals and ownership | 非目标与责任边界

This repository is not a cognitive system, semantic embedding model, truth engine, safety proof, autonomous researcher, distributed database, authentication or authorization service, or production service. Callers own database permissions, isolation, backups, encryption, retention, quotas, untrusted-input controls, and incident response.

本仓库不是认知系统、语义嵌入模型、真理引擎、安全证明、自主研究者、分布式数据库、认证授权服务或生产服务；数据库权限、隔离、备份、加密、保留策略、配额、不可信输入控制与事件响应均由调用者负责；

### Versioned longitudinal evidence / 分版本长期研究证据

**中文**：R1／R2 Daily、R3／R4 Weekly 与 R5 Monthly 的身份继续由各自 canonical `RESEARCH/` 记录负责；当前 GPT Native 生产者和历史 Jules 运行不能混合计算成一个执行序列；Graph/store 身份、输入、固定 fixture、Git SHA、实际检查、时间窗口和 BLOCKED／NOT_EXECUTED／PARTIAL 均须跟随阶段展示；历史累计 trace `ingestion.log` 与 `semantic_drift_audit.log` 已由 [合并的 PR #611](https://github.com/lostlight530/reflective-continuum/pull/611) 归档到 `RESEARCH/legacy-logs/`；根目录另有 12 月 11 日的独立 stdout 镜像（任务局部夹具记录），并非旧累计日志；两类记录均不能证明现时 Daily 成功或语义连续性

**English**: R1/R2 Daily, R3/R4 Weekly and R5 Monthly identities remain with their canonical `RESEARCH/` records. Current GPT Native production and historical Jules runs are not one verified execution sequence. Stage displays need graph/store identity, inputs, fixtures, Git SHA, actual checks, observation window and BLOCKED/NOT_EXECUTED/PARTIAL state. The legacy cumulative traces are retained in [RESEARCH/legacy-logs/](RESEARCH/legacy-logs/); neither they nor the separate [December 11 stdout mirror at the root](ingestion.log), which records a task-local fixture, establish present-day Daily success or semantic continuity

## Dated periodic evidence routing — 2026-10-28 (historical cutoff)

- **Historical as-of 2026-10-28, not today's live state:** October's [month-to-date cognitive architecture review](RESEARCH/monthly/2026-10-cognitive-architecture-review.md) remains `OPEN`, and the natural-month final R5 is `NOT_DUE`
- The dated [R1 report](RESEARCH/daily/2026-10-28-dehydrated-report.md) and [R2 selfcheck](RESEARCH/daily/2026-10-28-cortex-selfcheck.md) are retained on current `main` through [native delivery PR #532](https://github.com/lostlight530/reflective-continuum/pull/532), but each records `BLOCKED / NOT_EXECUTED`; this is not successful ingestion or selfcheck
- Same-date records do not prove a named shared persistent store, valid graph continuity, measured drift, nonzero nodes or a passing current-day test suite
- The [October 28 A1](https://github.com/lostlight530/reflective-continuum/pull/533), [A2](https://github.com/lostlight530/reflective-continuum/pull/534) and [post-merge audit](https://github.com/lostlight530/reflective-continuum/pull/536) have Git-delivery and inheritance evidence, while the per-artifact semantic review and full-month relationship acceptance remain `PARTIAL`
- D30 is `NOT_DUE` until October 30; October natural close is distinct

The earlier dated `Current periodic evidence note` sections below are **historical point-in-time checkpoints**, not assertions about the current October 28 run or store. They are kept intact to preserve their original cutoffs.

## Preserved historical periodic checkpoints

### Current periodic evidence note — 2026-09-23

The repository currently retains September R1/R2 Daily evidence through 2026-09-23 and open month-to-date R5 interpretation surfaces.

These periodic artifacts do not change the executable contracts described above.

```text
DAILY_RESEARCH_PRESENT
!= NEW_RUNTIME_CAPABILITY

MONTH_TO_DATE_R5
!= NATURAL_MONTH_FINAL

EMPTY_GRAPH_OBSERVED
!= HEALTHY
!= DATA_LOSS
```

Current behavior remains governed by implementation and explicit repository contracts.
### Current periodic evidence note — 2026-09-24

The merged A1 review preserves the complete September R1/R2 and Weekly/Monthly evidence history through 2026-09-23. Current main now also retains the 2026-09-24 R1/R2 pair.

```text
DAILY_PAIR_PRESENT
!= NEW_RUNTIME_CAPABILITY
R1_LOCAL_ACCEPTANCE
!= EXTERNAL_TRUTH
R2_EMPTY_TASK_LOCAL_STORE
!= HEALTHY
!= DATA_LOSS
26_PASSED_PLUS_1_FAILED
!= ALL_GREEN
```

Current behavior remains governed by implementation and explicit contracts, not by the existence of periodic reports.


### Current periodic evidence note — 2026-10-04 special closeout

The 2026-W40 R1/R2/R3/R4 sequence supplies a new repository-native calibration for evidence identity without changing executable contracts.

```text
SIBLING_BRANCH_PATH_PRESENT
!= OBSERVED_BRANCH_INPUT_VISIBLE

EVENTUAL_MAIN_PATH_PRESENT
!= EARLIER_BRANCH_SNAPSHOT_COMPLETE

SAME_LOGICAL_DATE
!= SAME_GIT_SNAPSHOT
!= SAME_PERSISTENT_STORE

R1_ACCEPTED_SIGNAL
!= EXTERNAL_TRUTH

R2_INDETERMINATE_EMPTY_STATE
!= HEALTHY
!= DATA_LOSS

26_PASSED_PLUS_1_FAILED
!= ALL_GREEN
```

The durable ADR/Methodology update records the identity boundary. It does not add runtime capability, establish shared persistence, or erase the 2026-10-04 rejected-signal/test-failure evidence.

## Archived checkpoint — 2026-10-14

[v2026.10-fourteen-day-evidence-checkpoint](https://github.com/lostlight530/reflective-continuum/releases/tag/v2026.10-fourteen-day-evidence-checkpoint) is archived as [10.5281/zenodo.23365567](https://doi.org/10.5281/zenodo.23365567). For the software-family concept DOI, earlier versions and exact-checkpoint citation, see [Release and Archival Policy](RELEASE_POLICY.md).

## Dated commemorative records / 一次性纪念记录

- [2026-10-28 disciplinary study](RESEARCH/CS_COMMEMORATION_2026-10-28_REFLECTIVE_VERIFICATION.md) — independent bilingual static research note
- [2026-11-30 ChatGPT anniversary reflection](CHATGPT_4TH_ANNIVERSARY.md) — dated commemorative narrative

The references remain point-in-time, non-operative historical context; neither is an R1–R5 execution, a new verification or a recurring maintenance obligation
