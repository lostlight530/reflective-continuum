> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `METHOD`
> - **Role:** Current methodology: **Transactional bounded observer loop**
> - **Authority:** Repository-native method authority for the exact procedure, observation rule, assumptions and limits stated by this file
> - **Current meaning:** Treat the named method as a repeatable interpretation/checking contract. Method definition does not imply execution on the current revision, and historical examples do not become current state by proximity
> - **Evidence / implementation boundary:** FTS lexical change is not semantic truth; reflector callback behavior is not autonomous cognition; SQLite savepoint rollback is local transaction rollback; persistence and convergence require explicit store/run evidence rather than terminology alone
> - **Cross-document relation:** Specification/runtime code bound mechanics; ADRs explain durable choices; dated evidence records observations; Reproducibility owns revision/store/replay identity
> - **Update trigger:** Update when procedure, threshold, implementation mapping, historical evidence range or failure/reconciliation semantics materially changes
> - **Preservation rule:** Existing method procedure and examples remain in place; current clarification does not rewrite earlier execution evidence

# Transactional bounded observer loop

## 中文专业内容定位 / Chinese technical counterpart

**研究或方法的真实对象 / Object:** 反思观察者一次 savepoint 的提议、核验、提交与回退不自动覆盖所有 Python 字段

**Original English title:** Transactional bounded observer loop

**可执行证明 / Execution evidence:** 只以已发生的精确版本与 Store/输入/命令收据支持运行声明，外部论文与 references 属于非规范上下文，历史记录不得由后来 main 自动覆盖 / Only exact revision, store, input and command receipts support execution, while external references stay non-normative and historic artifacts retain their original cutoffs

| English section / 原章 | 中文对应说明 / Chinese section |
| --- | --- |
| Objective | 目标 |
| Inputs | 输入 |
| Procedure | 方法步骤 |
| Outputs | 输出 |
| Failure conditions | 失败条件 |
| Evidence boundary | 证据边界 |
| Cross-surface rollback counterexample | 主题的具体条件与非声明 |

**审查规则 / Review:** 本节提供中文阅读而不新增方法运行、Graph 测试或跨存储持久化证据 / This bilingual layer adds no method execution, graph test or cross-store continuity proof


- Method version: 2026-08-24
- Implementation anchors: `CODE/cortex_observer.py`, `CODE/continuum_db.py`, `CODE/reflective_validator.py`

## Objective

Observe how one caller-provided graph update is validated, tentatively written, measured, optionally reflected, accepted, or rolled back under the implemented local rules.

## Inputs

- `GraphDB` store identity
- `RuleEngine` / `RuleConfig`
- node ID and content
- version
- list of `(source, target, relationship)` edges
- optional reflector hook

## Procedure

1. Validate the incoming node/content.
2. Validate edge list structure.
3. Open one uniquely named savepoint.
4. Insert/update the node and edges without committing outside that savepoint.
5. Validate the full version snapshot.
6. Compute PageRank and entropy.
7. If the entropy boundary is not exceeded, accept and release the savepoint.
8. Otherwise invoke the optional reflector at each bounded depth.
9. Revalidate and recompute after every reflector call.
10. If the boundary clears, accept; if validation fails or maximum depth is exhausted, reject and roll back.
11. Preserve unexpected database/programming exceptions, including rollback failure if the active savepoint was invalidated.
12. If the observer was called within an existing transaction, distinguish its inner release from the caller's eventual outer commit/rollback; a successful result alone is not durable acceptance.

## Outputs

`ProcessResult` containing:

- `accepted`
- local phase label
- reflection depth
- graph-derived entropy
- rejection reasons when applicable

plus the resulting database state only within the identity/lifetime of the store used.

## Failure conditions

A rejected `ProcessResult` is not a source-falsification result. An exception is not silently converted to rejection success. A default in-memory store does not support cross-run persistence claims.

## Evidence boundary

This method measures one local transaction/observer path. It does not establish semantic improvement, reflector quality, durable memory, safety, or convergence.

## Cross-surface rollback counterexample

`CortexObserver.process_input` places node/edge writes inside `GraphDB.savepoint`. On expected `_RejectedInput`, it resets `phase` and `current_depth` and returns a rejected `ProcessResult`. On a different exception (for example from a caller-supplied `reflector`), the savepoint context rolls back database changes, but the outer function **only catches `_RejectedInput`**, so the in-memory observer fields are not necessarily reset.

Thus test two independent postconditions: (1) database rows match the pre-savepoint snapshot, and (2) observer fields match the pre-attempt values. Only the first follows when the savepoint remains active and its rollback succeeds; a callback that commits the connection can invalidate that premise. A third postcondition, compensating effects executed by a reflector, is not implemented at all. Do not convert local transaction rollback into an atomic cognitive-state transition or external-effect guarantee.

### Transaction-aware reflector comparison / 事务边界对照

Use a pre-state containing one base node and set the threshold to zero so a second unlinked node enters `GASEOUS`. Compare a reflector that writes with `commit=False` before raising an intentional exception against one that uses the default committing insert. Retain node IDs, digest, observer phase/depth, exception type and actual transaction state. Also test a normal acceptance nested inside a caller-controlled outer savepoint, then roll back the outer savepoint.

The observed cases at `781a0470df086508e98b8fde212d04598380c165` are recorded in [ADR-002](../ADR/ADR-002.md) and [ADR-004](../ADR/ADR-004.md); they distinguish normal rollback, rollback failure and acceptance without final outer commit. Batch interruption has its separate wrapper case in [ADR-006](../ADR/ADR-006.md).

复验时应把回调是否终止事务与外层事务是否存在作为独立条件；前后对照保留节点、摘要、异常及对象字段，不以单一通过值替代真实回滚结果；批次包装器还需区分单信号接受和整体汇总
