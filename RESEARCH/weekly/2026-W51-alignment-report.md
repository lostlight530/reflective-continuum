# GAS R3 — 2026-W51 alignment and comparability

- Logical window: 2026-12-14 00:00 to 2026-12-21 00:00 Asia/Shanghai, end exclusive
- Source main: `0941fd4c0db5d8321a7da3250477cffef9ae2c43`; review cut: 2026-12-21 Asia/Shanghai
- Producer: Relay, author of the current evidence reconciliation, not the historical source producer; logical dates kept independent of actual run/capture dates

## Pinned R1/R2 pairs

| December day | Native source | Current blob |
|---|---|---|
| 14 | [R2 — 2026-12-14 / Same-store identity and input completeness](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-14-cortex-selfcheck.md) | `564df5590714cc0d1541bb6b0797d840d62d4e28` |
| 14 | [R1 — 2026-12-14 / Explicit schema before ingestion](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-14-dehydrated-report.md) | `ff51134689a434a6c405ea91811aaa9ba7480d05` |
| 15 | [R2 — 2026-12-15 / Named-store checks preserve scope](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-15-cortex-selfcheck.md) | `fce7b9ae7a4cf11f31a773e4f9988dd10f6ddc71` |
| 15 | [R1 — 2026-12-15 / Admission is not source truth](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-15-dehydrated-report.md) | `287e15d5787a23a5596394f0ba0353be43e4b904` |
| 16 | [R2 — 2026-12-16 / An exit-zero empty store is not a healthy observed graph](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-16-cortex-selfcheck.md) | `7a3eb2600028bfe21f946b0e95e62cf82ae65ef1` |
| 16 | [R1 — 2026-12-16 / Transactional rejection and retained edges](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-16-dehydrated-report.md) | `aa85a718a5653faf7bef34ce9d3b3f2243e28e64` |
| 17 | [R2 — 2026-12-17 / Named-store readback, not cross-day health](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-17-cortex-selfcheck.md) | `cd563cf8742825fe833eccc3872765fad27ec34b` |
| 17 | [R1 — 2026-12-17 / Source projections and admission limits](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-17-dehydrated-report.md) | `4a63c14c7cbfa7f1fa45268aa453a7834329a39e` |
| 18 | [R2 — 2026-12-18 / The same URI does not prove persistence](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-18-cortex-selfcheck.md) | `bc3ce85eb1cd588a752f8e785ce1ba92a405515c` |
| 18 | [R1 — 2026-12-18 / Shared-memory identity is not durable identity](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-18-dehydrated-report.md) | `a929fa8548b89594aa378bb8f0c11ac8c9350cb1` |
| 19 | [R2 — 2026-12-19 / Reopen, copied content, empty, and failed open](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-19-cortex-selfcheck.md) | `18f86a26fcf3e04f18bfd263d70210f8838b79b9` |
| 19 | [R1 — 2026-12-19 / Retained graph state is not physical store identity](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-19-dehydrated-report.md) | `daeaee9d80e74141dfdb3db17308f29f076e495e` |
| 20 | [R2 — 2026-12-20 / Count-only health cannot identify a payload replacement](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-20-cortex-selfcheck.md) | `7c29f0669a7ca990b6cebbffbe801a77b87d1744` |
| 20 | [R1 — 2026-12-20 / Count-preserving replacement is not a no-op](https://github.com/lostlight530/reflective-continuum/blob/0941fd4c0db5d8321a7da3250477cffef9ae2c43/RESEARCH/daily/2026-12-20-dehydrated-report.md) | `698bf903be9ce7a1068b10d41d4eaf4a6c419bf3` |

All 14 canonical paths are present on the pin, with distinct source blob identities. Calendar coverage does not prove an uninterrupted process, identical producer or operating store.

## Drift disposition

`NOT_COMPUTED`: reviewed seven logical dates but did not find a comparison series with a retained common operational storage identity, stable test inputs, frozen configuration and an authoritative transition timeline. R1 tests ingress and transaction decisions, R2 checks named opened storage and local fixture scope; neither can fill the other's missing run or infer source truth. Two local rows with equal counts can represent different content (Dec20), and two local copies can exhibit equal projected graph content yet different physical identity (Dec19).

Retain prewrite rejection and later transactional failures as different events (Dec16); no cross-day population movement or cognition inferred. Comparison is a content/alignment review only; no rewrite of Daily data. December `MONTH_OPEN`.
