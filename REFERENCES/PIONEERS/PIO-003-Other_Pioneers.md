> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `EXTENSION / NON-NORMATIVE REFERENCE`
> - **Role:** Active external reference map: **Foundational mechanisms and their boundaries**
> - **Authority:** Non-normative research context for the external mechanisms and interpretations actually cited here; not local implementation authority
> - **Current meaning:** Use this file to recover external conceptual pressure and comparison boundaries. Similarity, inspiration or shared vocabulary must not be promoted into a claim that Reflective Continuum implements the external system
> - **Evidence / implementation boundary:** External papers, vendor statements and source prestige do not establish local semantic search, reflection, persistence, rollback, convergence, alignment or safety
> - **Cross-document relation:** Current Specification/code and ADR/Methodology outrank this reference map for repository facts; external factual claims remain proposition-specific and source-bounded
> - **Update trigger:** Update for source-identity correction, materially changed interpretation, broken current reference or a deliberate new comparison—not routine prose modernization
> - **Preservation rule:** Existing source history and interpretation remain in place; later narrowing does not erase the earlier reference record

# Foundational mechanisms and their boundaries

## 中文专业内容定位 / Chinese technical counterpart

**研究或方法的真实对象 / Object:** Shannon entropy、PageRank、SQLite 和 FTS5 是技术基础，其数学与数据库语义不得延伸为认知能力

**Original English title:** Foundational mechanisms and their boundaries

**可执行证明 / Execution evidence:** 只以已发生的精确版本与 Store/输入/命令收据支持运行声明，外部论文与 references 属于非规范上下文，历史记录不得由后来 main 自动覆盖 / Only exact revision, store, input and command receipts support execution, while external references stay non-normative and historic artifacts retain their original cutoffs

| English section / 原章 | 中文对应说明 / Chinese section |
| --- | --- |
| Shannon entropy | Shannon 熵及其适用范围 |
| PageRank | PageRank 图排名 |
| SQLite and FTS5 | SQLite 事务存储与 FTS5 词法索引 |

**审查规则 / Review:** 本节提供中文阅读而不新增方法运行、Graph 测试或跨存储持久化证据 / This bilingual layer adds no method execution, graph test or cross-store continuity proof


- Reviewed: 2026-08-05

## Shannon entropy

Shannon entropy quantifies uncertainty of a probability distribution. In this repository it is calculated over normalized PageRank scores and reported in nats. That choice does not measure meaning, consciousness, truth, or safety. Source: C. E. Shannon, [A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf) (1948).

## PageRank

PageRank provides a graph-ranking mechanism based on link structure and damping. This implementation is a small validated reference, not a web-scale reproduction. Source: Page, Brin, Motwani, Winograd, [The PageRank Citation Ranking](https://ilpubs.stanford.edu:8090/422/) (Stanford technical report, 1999).

## SQLite and FTS5

SQLite supplies transactional storage; FTS5 supplies lexical full-text indexing and BM25 ranking. Applications must enable foreign keys and synchronize external-content indexes. Sources: [SQLite foreign keys](https://www.sqlite.org/foreignkeys.html) and [FTS5 external-content tables](https://www.sqlite.org/fts5.html#external_content_tables).

These mechanisms are composable engineering tools. Combining them does not create an independent cognitive architecture. Their failure modes—schema mismatch, disabled constraints, malformed queries, stale indexes, threshold misuse—remain explicit test targets.

## 2026-12-30 historical reference recovery / 历史先驱引文复核

The original [2026-05-19 Other_Pioneers.md](https://github.com/lostlight530/reflective-continuum/blob/5a6f3292b63c79236733aebf08ca11f0d7ffd5a6/REFERENCES/PIONEERS/Other_Pioneers.md) (blob `4cb9773efab36ad0b9a350d5f598f12505ef773c`) already named the Gödel Machine, OpenAI o1 and formal methods without stable references. The [2026-06-13 numbered successor](https://github.com/lostlight530/reflective-continuum/blob/8e906c58032003bbb9cdd8cb47015c8d22bb1370/REFERENCES/PIONEERS/PIO-003-Other_Pioneers.md) (blob `6370b038848e8582c966f77e193ca806f4b4b2a9`) preserves and expands those names. Matching these historical names now recovers two precise sources, not new topics or retrieval claims:

- [Schmidhuber, Goedel Machines, arXiv:cs/0309048v5](https://arxiv.org/abs/cs/0309048v5), last revised 2006-12-17: proof-conditioned self-rewriting of program code under a specified axiomatic utility model. The local observer changes stored graph content under rules; it neither searches for proofs of improved utility nor rewrites its source code
- [OpenAI, Learning to reason with LLMs](https://openai.com/index/learning-to-reason-with-llms/), 2024-09-12: author-reported gains from both training and test-time computation in specified reasoning evaluations. This supports a model-level reasoning comparison, not a general proof that every system must separate execution and reflection phases. Local [observer tests](https://github.com/lostlight530/reflective-continuum/blob/781a0470df086508e98b8fde212d04598380c165/tests/test_observer.py) test database/control-flow behavior, not o1's private reasoning or benchmark results

**中文：** 哥德尔机的程序自修改与本仓 SQLite 图状态变更是两个对象；o1 的训练及推理算力实验与本仓有限深度事务验证也不可互换；原始文本没有指定形式化验证或抽象解释论文的标题及版本，不人为补配 SMT、TLA+ 等文献为原始采集记录；2026-12-30 的识别不能证明当时获取了哪一份论文
