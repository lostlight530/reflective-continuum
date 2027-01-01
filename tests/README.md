# Reflective executable checks

[Analysis](test_analysis.py), [architecture](test_architecture.py), [core](test_core.py), [database](test_database.py), [observer](test_observer.py), [repository contracts](test_repository.py), [scope guard](test_scope_guard.py), [task wrappers](test_tasks.py) and [validator](test_validator.py) each verify distinct local boundaries.

Run python -m unittest discover from repository root. Update the relevant case on a verified implementation or contract change, retaining negative inputs. Revision-scoped tests do not establish scientific reproduction, persistent store continuity, or source truth. [Reproducibility](../REPRODUCIBILITY.md).
