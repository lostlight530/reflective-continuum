# Reflective machine-readable contracts

- [Signal](signal.schema.json) defines required ID/content and optional version/edges for caller-provided ingestion data
- [Process result](process-result.schema.json) defines accepted state, phase, reflection depth, entropy and reasons; it does not prove source truth or persistence
- [Drift report](drift-report.schema.json) defines observation time, database, exactly two positive-integer versions in from/to order, structural and lexical change fields and limitations

Draft 2020-12 closed top-level schemas specify shapes, not live validation results. Modify only when the owned contract changes and synchronize [specification](../SPECIFICATION.md) with [repository tests](../tests/test_repository.py); schema JSON loading and structural assertions do not establish runtime instance conformance. A missing computation or unknown store remains distinct from measured results.

The schema `$id` values are canonical resource identifiers, not promises that the URI is served: the present Pages workflow publishes index.html only. Use the tracked JSON files for local validation.
