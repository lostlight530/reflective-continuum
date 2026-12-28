# R1 — 2026-12-29 / Equal graph entropy does not establish relation identity

- Logical Asia/Shanghai 2026-12-29; actual UTC 2026-12-28T16:17:30.594384+00:00 to 16:17:30.638393+00:00; current-day bounded local research, not scheduled producer
- Pinned main `69d33c845e5ddefa6685833548ce4006c566795a`; tree `afab35fac326820a8d166a118579f77ce0e58ba1`; CPython 3.12.16 / SQLite 3.55.0, temporary in-memory fixtures; all 11 CODE files obtained and exact Git blob SHA/byte-size verified
- Sources: [CODE/cortex_observer.py](https://github.com/lostlight530/reflective-continuum/blob/69d33c845e5ddefa6685833548ce4006c566795a/CODE/cortex_observer.py) blob `7c637d60fac9538b28ee8e827f32b013503224de`; [CODE/continuum_db.py](https://github.com/lostlight530/reflective-continuum/blob/69d33c845e5ddefa6685833548ce4006c566795a/CODE/continuum_db.py) blob `d284ceba7313288c751762c74ce7f21bd407bcdd`; [CODE/entropy_analyzer.py](https://github.com/lostlight530/reflective-continuum/blob/69d33c845e5ddefa6685833548ce4006c566795a/CODE/entropy_analyzer.py) blob `16a22defc7d6c2ff85efbd1b7edeb880e0828632`

## Question and actual observation

Dec28 separated observer phase and reflector effects from SQLite rollback. Today examine whether a topology score and entropy identify the same relation semantics. Each fresh fixture admits anchor a, then b at entropy threshold 1.0: one labeled directed edge; two labels on the same endpoints; an exact duplicate edge; and reversed direction. All use accepted observer input rather than raw graph writes. Compare PageRank, entropy, persisted labeled edge tuples, version-local digest and FTS query beta.

| Case | Edge rows / distinct endpoint pairs | PageRank a / b | Entropy nats | Digest relative to one-label |
|---|---|---|---:|---|
| one label x | 1 / 1 | 0.3508771929060256 / 0.6491228070939745 | 0.6479879653504061 | same |
| two labels x,y | 2 / 1 | 0.3508771929060256 / 0.6491228070939745 | 0.6479879653504061 | different |
| exact duplicate x,x | 1 / 1 | 0.3508771929060256 / 0.6491228070939745 | 0.6479879653504061 | same |
| reversed edge | 1 / 1 | 0.6491228070939745 / 0.3508771929060256 | 0.6479879653504061 | different |

All four cases admitted anchors and second inputs with LIQUID/depth0; beta query returned b in every case. Four diagnostic assertions passed. Digests: one label and exact duplicate `2b134a9c4069c9a86dc22a23da94ac9b288b5527e8e4a19d53560dd4aad3256f`; two different labels `33755c591281fbd96e2f9314efdcdcb2f567ab327a788245ebd63fadb3dba113`; reversed edge `f681f50bab53e62f6ee97fbcbdd0480f3061112040f55db815fa0b878bfd0725`.

Distinct labels are retained in SQLite and digest; the PageRank computation projects unique endpoint pairs, not edge labels. Reversing direction changes rank assignment without changing entropy in this symmetric two-node fixture. Therefore the native score does not identify full labeled/version-local payload; successful local admission does not prove external relation truth or operational graph continuity. R1 stores are separate fixtures, not paired with R2 by time. No external source, operational drift, durable or independent scientific replication. Full repository unit suite NOT_EXECUTED; December MONTH_OPEN.
