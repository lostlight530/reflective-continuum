# R2 — 2026-12-09 / Exact GraphDB source, explicit rejection and rollback

## Identity and input
Task: reflective/gas/R2
Producer: Codex / GPT_NATIVE / HUMAN_REQUESTED
Base main: d89ba638f5ae99298df7d8e2be423d1a331339a4
Observed at: 2026-12-09T01:01:06.621037+00:00; Python 3.12.16, SQLite 3.53.1
Store identity: file:gpt_dec09_exact_source?mode=memory&cache=shared
Actual procedure: `python -B execute_today.py reflective`, one same-invocation synthetic store with an anchor connection
No helper source replacement: the unchanged current GraphDB implementation is imported directly

## Actual selfcheck outcomes
| Check | Actual result |
| --- | --- |
| foreign_keys | True |
| fts5 | True |
| integrity | True |
| rule_engine | True |
| initialization | True |

Nonempty store: OBSERVED_NONEMPTY_STATE, healthy True, nodes=1, edges=0.
Separate empty control: INDETERMINATE_EMPTY_STATE, healthy False; five configured checks can pass while the state remains indeterminate.

The returned `healthy` field is scoped to this named local database (`checks_passed and not empty`), not overall system health. The native selfcheck CLI exit status follows `checks_passed`, so it can exit `0` even for the indeterminate empty control. That is the native entry point's contract, not a recovered exit code for the original wrapper command or a unit-test tally.

## Exact source custody
- `CODE/continuum_db.py` — `d284ceba7313288c751762c74ce7f21bd407bcdd`
- `CODE/cortex_observer.py` — `1f9f57e6f2995797cd884e6c025542b4cd924a54`
- `CODE/drift_detector.py` — `39ccd4a4b9c22a5a093a0e907c27501b1c1d230f`
- `CODE/entropy_analyzer.py` — `16a22defc7d6c2ff85efbd1b7edeb880e0828632`
- `CODE/reflective_validator.py` — `546f530b68f29342db1eee3a00224de6172cad55`
- `CODE/__init__.py` — `14ac737c97ade25288d6a50693d4228cf9e4c77e`
- `CODE/tasks/convergence_drill.py` — `af18b9f5b6c6e6e601632a8c952f1b19c1b93ea5`
- `CODE/tasks/cortex_selfcheck.py` — `51b6322923cca67a782cb0ae0ac059a8f78d0dbb`
- `CODE/tasks/insight_morpher.py` — `62c4fec144c7d2e213bb3b3631aa38257c4b3ae4`
- `CODE/tasks/semantic_drift_audit.py` — `2ff955a97a82cd7b26274f7def7c5b1b5a955070`
- `CODE/tasks/__init__.py` — `58e079f1b3ad294aea663967f078573cef56a4d8`

## Continuity and limits
Companion [R1 ingestion](2026-12-09-dehydrated-report.md) names the same URI and anchor lifetime; shared date alone is not the evidence of a common store.
This does not establish file durability, persisted cross-day equivalence, production corpus ingestion or historical semantic drift. Historical drift remains NOT_COMPUTED, not zero.
Dec08 missing-reason/check-name fields remain historical limitations; today’s recovered detail belongs only to this actual invocation.
W50 and December OPEN; no independent scientific reproduction or new W49/D7 credit.
