# R1 — 2026-12-17 / Source projections and admission limits

Task: reflective/gas/R1
Producer: Codex / HUMAN_AUTHORIZED_SUBSTITUTE
Logical date: 2026-12-17 Asia/Shanghai
Actual execution UTC: 2026-12-16T17:11:39.280154+00:00
Source main: aa28dfb9aea7b94732c2b6a9c2f2a2df9ba41a14
Environment: CPython3.12.16 / Windows; new named local store
Convergence: python CODE/tasks/convergence_drill.py exit0;100 internal iterations,1 distinct fixed-fixture snapshot
Input class: authored narrow projections of currently read primary sources, not independent scientific facts

## Three signals and provenance
| ID | Source | Checked | Projection |
|---|---|---|---|
| cancel-finally | https://github.com/openai/openai-agents-python/commit/f7ac2cad8e334d781edc43ec7e1b7362093242f1 | Dec17 | later cleanup attempted via finally |
| memory-finally | https://github.com/openai/openai-agents-python/commit/9d839c474599dfd4b2490a527f99c4126fe80bff | Dec17 | memory enqueue interruption can precede cleanup |
| cancel-baseexception | https://docs.python.org/3.12/library/asyncio-task.html#task-cancellation | Dec17 | cancellation propagation and awaited cleanup remain distinct |
The first two share one publisher lineage. Schema projection retains only id/content/edges; source metadata stays in this evidence table, not unrecognized runtime fields
Actual InsightMorpher.morph_signals applied three inputs once. 2 accepted, third rejected with reflection_depth_exhausted; no modification/retry of the rejected signal

## HARD_ROLLBACK
Rejected ID: cancel-baseexception
Reason: reflection_depth_exhausted
Graph injection: REJECTED_FROM_INGESTION, savepoint not admitted
Retained graph:2 nodes/1 edge; PRAGMA foreign_key_check empty
Reopen digest: 7276c4c2be021058362354904ef7243336b00792216996aaafb06516dc097593; before and after same-file close/reopen equal
The rejection describes configured local entropy/depth admission, not falsification of the Python source
No current-day record is promoted to source truth by ingestion

## Synthesis
中文：三条有来源投影中两条被接纳，一条触发深度上限并回滚；不得为凑齐成功而修改后重试
English: admission and truth are separate; the rejected projection remains valid source evidence outside the admitted graph
Phase State: scoped local control only
Operational time in phase: NOT_COMPUTED
Cross-day drift: NOT_COMPUTED / no comparable persistent operational states
Initial input-export test preparation was incomplete; subsequent33-test result is a new execution, not backfilled success

## Linked selfcheck
[Same named-store R2](2026-12-17-cortex-selfcheck.md)
No production graph or historical archive changed. W51/December OPEN
