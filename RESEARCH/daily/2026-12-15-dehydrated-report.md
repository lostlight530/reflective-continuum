# R1 — 2026-12-15 / Admission is not source truth

## Identity
Task: reflective/gas/R1
Producer: Codex / HUMAN_AUTHORIZED_SUBSTITUTE
Logical date: 2026-12-15 Asia/Shanghai
Actual retry UTC: 2026-12-15T02:02:51.476813+00:00
Source main: 1fec62f19fd053f55e4c4e5a1563a36831fa1427
Input: three authored narrow paraphrases of inspected upstream code patches, no installed SDK run.

## Input provenance
- source-observation-20261215-1: https://github.com/openai/openai-agents-python/commit/27255a638b5075005cc2ce20d6256202713b693a | source time 2026-12-15T01:39:29Z
- source-observation-20261215-2: https://github.com/openai/openai-agents-python/commit/00133bb9649738545f0a2454813a272b9c2d5c18 | source time 2026-12-14T23:31:40Z
- source-observation-20261215-3: https://github.com/openai/openai-agents-python/commit/400255031e6318040376e424e0aeed50ab3f6554 | source time 2026-12-14T23:31:36Z
Sources share one publisher. Ingestion admission does not independently confirm their propositions.
Sources and checked-at metadata remain outside the strict id/content/edges/version payload projection.

## Actual admission
Total 3, accepted 2, rejected 1.
Signal1 accepted; Signal2 accepted; Signal3 rejected: reflection_depth_exhausted.
Two nodes, zero edges; relationship ingestion NOT_COVERED.
Convergence retry command exit0, one distinct snapshot across100 internal fixture iterations.
An earlier preparation attempt also invoked convergence before a schema exception; those two invocations are separate, not100 independent tests.

## HARD_ROLLBACK
Signal ID: source-observation-20261215-3
Observer outcome: rejected / reflection_depth_exhausted
Graph write: rejected node absent, two accepted nodes retained
Action: no signal rewrite or retry after Observer rejection. This is rejection custody, not a database rollback claim.

## Preparation failure custody
Initial source/checked_at payload fields caused ValueError at strict schema parsing.
Original GasSignals.json and first database retained. Separate valid projection and a new named retry database were used.
This was an author preparation error, not repository defect or expected successful negative test.

## Bilingual synthesis
中文：两条准入与一条拒绝分别留证，预算拒绝不能解释为来源错误或全系统失效
English: retain the admission/rejection distinction; a depth-budget refusal is neither source falsification nor universal failure.
Phase State: NOT_INFERRED_FROM_FIXTURE
Cross-day semantic drift: NOT_COMPUTED.
[R2 same-store check](2026-12-15-cortex-selfcheck.md).
