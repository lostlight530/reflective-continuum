# Reflective reference implementation

- [continuum_db.py](continuum_db.py): versioned SQLite graph, FTS5 and store identity
- [cortex_observer.py](cortex_observer.py): bounded observation and transactional rejection/rollback
- [drift_detector.py](drift_detector.py): structural, lexical-result and rank deltas
- [entropy_analyzer.py](entropy_analyzer.py): PageRank and Shannon entropy
- [reflective_validator.py](reflective_validator.py): explicit RuleConfig and RuleEngine validation
- [tasks](tasks/README.md): bounded caller/CLI wrappers

Change implementation only with a verified requirement and [tests](../tests/README.md), preserving the [specification](../SPECIFICATION.md) and [ADR boundaries](../ADR/INDEX.md). Graph entropy does not prove cognitive state; a savepoint does not compensate arbitrary external effects.
