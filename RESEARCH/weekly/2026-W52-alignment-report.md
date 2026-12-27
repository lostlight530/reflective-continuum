# GAS R3 — 2026-W52 alignment and comparability

- Logical window: 2026-12-21 00:00 to 2026-12-28 00:00 Asia/Shanghai, end exclusive
- Source main: `e5011e12eaa1639debfab4c5c786af185d4388bd`; tree `cb04a418e64b98b7a1a2d7a3c43670a6417b0824`; observed source review cutoff 2026-12-27T16:25:37Z UTC; 14/14 source identities independently rechecked unchanged on post-A2 main `a9ff013f4bc9b2adf18fc974bb8184bcdfa50703` tree `610328354526232f92d069f961cc94b5e9ce226e`
- Producer: Relay, current documentary evidence reconciliation candidate; not historical source producer and not scheduled native execution

## Pinned R1/R2 pairs

| December day | Native source | Current blob |
|---|---|---|
| 21 | [R2 — 2026-12-21 / Two healthy fixture reads do not establish a shared store](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-21-cortex-selfcheck.md) | `2a19d85ae0a13dcefea59ba7f722c0ece233dcaf` |
| 21 | [R1 — 2026-12-21 / Initial content equality is not shared-store identity](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-21-dehydrated-report.md) | `0d0949f35c9ca9a0721bc6ce14149c672987d764` |
| 22 | [R2 — 2026-12-22 / Named file readback before and after writer closure](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-22-cortex-selfcheck.md) | `384369565516287f5ac66856ebc487e3e7a6cf88` |
| 22 | [R1 — 2026-12-22 / Rejected empty content need not mutate a persisted fixture](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-22-dehydrated-report.md) | `2f9e7dcf329c5238a671b33059cc2dc65dafe7ab` |
| 23 | [R2 — 2026-12-23 / Independent reader distinguishes outer rollback, release and final connection closure](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-23-cortex-selfcheck.md) | `25261f79b9a299936a4a7e75df23dad116736fbd` |
| 23 | [R1 — 2026-12-23 / Observer acceptance is not outer-transaction persistence](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-23-dehydrated-report.md) | `1ac05327607f6a3f9d556612e0ec9d186010e3a2` |
| 24 | [R2 — 2026-12-24 / Whole-store health count is not version-local state](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-24-cortex-selfcheck.md) | `5503a8a56bbc9c71029d0fef2ceffb4b0f33e39d` |
| 24 | [R1 — 2026-12-24 / Version-filtered retrieval does not isolate ranking corpus](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-24-dehydrated-report.md) | `931e6c017955922184f607abd3d99f37939e3c06` |
| 25 | [R2 — 2026-12-25 / Identical store-health status does not identify retrieval ranking](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-25-cortex-selfcheck.md) | `c30b9aae6b5e9761d404c535f65e86148bcf3ab7` |
| 25 | [R1 — 2026-12-25 / Version-local ranking can reverse without a version-local state change](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-25-dehydrated-report.md) | `b3dc739246572ab2cd2d407584d268249512a6a8` |
| 26 | [R2 — 2026-12-26 / Named-memory identity does not survive the final connection](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-26-cortex-selfcheck.md) | `1bfa345f94c4cbdbd732b6bb2809cc1e9c867801` |
| 26 | [R1 — 2026-12-26 / Foreign-key rejection preserves the prior version-local snapshot](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-26-dehydrated-report.md) | `16f54d190edde5342b5a5492bd93977015b76278` |
| 27 | [R2 — 2026-12-27 / Identical selfcheck counts cannot identify distinct stored content](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-27-cortex-selfcheck.md) | `de71ae9536605216ed3c2fdfab9a2a7553244392` |
| 27 | [R1 — 2026-12-27 / Bounded entropy rejection retains the prior admitted snapshot](https://github.com/lostlight530/reflective-continuum/blob/e5011e12eaa1639debfab4c5c786af185d4388bd/RESEARCH/daily/2026-12-27-dehydrated-report.md) | `4c8443a4e22a3befa531b9a72e0e68e59dba915e` |

All 14 canonical paths were individually read at the pin and matched unique exact Git blob identities. Seven complete documentary date pairs do not establish a shared store, a single run or uninterrupted runtime.

## Drift disposition

`NOT_COMPUTED`: no retained operational-store comparison series, stable test inputs, common frozen configuration and authoritative transition timeline were established.

- Dec21 equal initial snapshots can diverge in distinct stores. Dec22 named temporary file continuity held after writer closure under local conditions, unlike named-memory URI recreation. Neither implies durable production storage.
- Dec23 inner observer acceptance did not establish outer transaction commit. The read-only suite attempt had two environment errors; later writable rerun passed 33 tests, preserving both observations. Dec24 version-filtered lookup maintained v1 snapshot while scores changed due to the v2 corpus. Dec25 rank reversed in one of three constructed corpus conditions without v1 state change; direct inserts bypassed observer admission, initial failed invocation retained.
- Dec26 failed foreign-key insertion preserved prior version-local snapshot; named-memory identity did not survive final connection. Dec27 bounded entropy rejection retained admitted snapshot in two fixtures; R2 equal counts and all checks true coexisted with distinct digest/query behavior. First test suite had two directory errors; separate writable rerun passed 34/34, not independent replication.
- Full-store counts, version-local digest, ranking, admission, shared-store identity, physical durability and source truth are separate observables. R1 and R2 roles do not fill one another's missing execution evidence. No cross-day operational drift, cognitive-state evolution or production health inferred.

Calendar W52 closed; evidence coverage reviewed with limits. December `MONTH_OPEN`. No source rewritten or new execution attributed.
