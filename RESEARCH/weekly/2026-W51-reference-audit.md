# GAS R4 — 2026-W51 reference and topology audit

- Logical window: 2026-12-14 00:00 to 2026-12-21 00:00 Asia/Shanghai, end exclusive
- Source main: `0941fd4c0db5d8321a7da3250477cffef9ae2c43`; review cut: 2026-12-21 Asia/Shanghai
- Producer: Relay, author of the current evidence reconciliation, not the historical source producer; logical dates kept independent of actual run/capture dates

- Review universe: paired R1/R2 [exact custody register](2026-W51-alignment-report.md). Paths, exact frozen bodies/Blob identities and direct R1/R2 role headings were read. Revision-specific links retain origin; a weekly reference is not an additional source or execution.
- Dec14 schema versus ingest control, Dec15 bounded admission and named storage, Dec16 separate transactional rejection and selfcheck, Dec17 projection/local store, Dec18 shared-memory scope, Dec19 reopen-versus-copy, and Dec20 count-preserving payload mutation form a chain of different tests, not one runtime evidence series.
- Reference-topology decision: R2 passing checks do not certify nonempty state, durable correlation, or source truth; the corrected interpretation may link R1 and R2 without conflating their identities. A documented empty/new/read-failed path remains distinct from no-data confidence or normal state.
- This audit ran no operational graph-topology inference or reindexer. It keeps the positive links and counterexamples in their owning sources; no new provenance claims outside the pin. Dec21 lies outside W51; December final R5 not yet due.
