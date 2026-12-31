# Release and Archival Policy

> **Current bilingual reading note / 当前双语阅读说明（2026-11-13）**  
> **中文**：发布版本、当前 Git main 与确切测量／回放证据属于不同语义层；本文的旧结论与历史时间点均保持其原始证据边界  
> **English**: A release tag, current Git main, and specific measurement or replay receipts have separate meanings. Original conclusions and historical cutoffs retain their own evidence limits


This repository treats `main` as the current repository state and release tags as immutable point-in-time snapshots.

## Policy

- Create a release or tag only from a reviewed and merged `main` revision.
- A release records a historical snapshot; it does not override later repository state, governance, contracts, or evidence.
- Release identifiers may be repository-specific. Do not invent a semantic version where the repository has not established one.
- Add `version`, `date-released`, DOI, SWHID, or other archival identifiers to citation metadata only after those identifiers actually exist.
- Do not rewrite historical tags or releases to reflect later corrections; publish a new release or correction record instead.
- Archive externally only after the release snapshot and its metadata have been validated.

For current repository truth, follow the repository's native implementation, evidence, governance, and recovery surfaces rather than citation or archival metadata.

## Initial archived software publication — 2026-09-16

The repository has a public Zenodo software publication dated **2026-09-16**.

- Software-family concept DOI: [10.5281/zenodo.22791141](https://doi.org/10.5281/zenodo.22791141)
- Initial immutable version DOI: [10.5281/zenodo.22791142](https://doi.org/10.5281/zenodo.22791142)
- Code repository: `https://github.com/lostlight530/reflective-continuum`

The concept DOI identifies the publication family, not the exact contents of any later `main` revision; the version DOI identifies the initial archival publication. Later repository changes must not be represented as part of the archived publication unless a new archival release explicitly includes them.

A future archived release should preserve this record as point-in-time publication history and use its own confirmed release metadata. DOI presence, citation metadata, or archival availability does not by itself establish runtime execution, scientific validity, or reproduction.

## Verified archived version lineage (2026-10-10)

The September 16 publication described above is the **initial archival snapshot**; it is not the only release now registered under this software concept. The citation/CodeMeta DOI `10.5281/zenodo.22791141` is the **concept DOI**, not the DOI for the latest specific release.

| Archived release | Published/release date | Immutable version DOI |
| --- | --- | --- |
| `v2026.09-open-research-baseline` | 2026-09-16 | [`10.5281/zenodo.22791142`](https://doi.org/10.5281/zenodo.22791142) |
| `v2026.09-natural-month-close` | 2026-09-30 | [`10.5281/zenodo.23068260`](https://doi.org/10.5281/zenodo.23068260) |
| `v2026.10-open-research-production-framework` | 2026-10-04 | [`10.5281/zenodo.23137206`](https://doi.org/10.5281/zenodo.23137206) |

The October GitHub release [`v2026.10-open-research-production-framework`](https://github.com/lostlight530/reflective-continuum/releases/tag/v2026.10-open-research-production-framework) reports `published_at=2026-10-04T13:00:21Z`. These identifiers are confirmed public release/DOI records, **not a claim that present `main` was frozen in that snapshot**. The existing `CITATION.cff` September 16 date remains a recorded archival baseline; do not silently rewrite it into a present-day retrieval or publication date. This documentation note creates **no new software release, DOI, prospective observation, or evidence of external research adoption**. The [independent identity audit](https://github.com/lostlight530/research-software-identity-audit) observes ten fixed software objects and remains an external control repository, not an eleventh research sample.

## Archived checkpoint — 2026-10-14

The fourth archived version is [v2026.10-fourteen-day-evidence-checkpoint](https://github.com/lostlight530/reflective-continuum/releases/tag/v2026.10-fourteen-day-evidence-checkpoint).

- Version DOI: [10.5281/zenodo.23365567](https://doi.org/10.5281/zenodo.23365567)
- GitHub `published_at`: `2026-10-14T11:16:33Z`
- Tagged source commit: [`8359fc1fda8c80d94512007b493dec5c9f3945a5`](https://github.com/lostlight530/reflective-continuum/tree/8359fc1fda8c80d94512007b493dec5c9f3945a5)
- Software-family concept DOI: [10.5281/zenodo.22791141](https://doi.org/10.5281/zenodo.22791141)

Use the version DOI for this exact checkpoint and the concept DOI for the software family. `CITATION.cff` and CodeMeta retain the family identifier and recorded September 16 baseline date. Later changes to `main` belong to subsequent repository state; the checkpoint tag remains unchanged.

### Fixed archive versus ongoing R1–R5 research / 冻结版本与持续科研

**中文**：软件 concept DOI `10.5281/zenodo.22791141` 标识 Reflective 软件家族，version DOI 和 Git tag 标识具体冻结版本；后续 R1–R5 报告、失败记录和 `main` 改动不随旧版本自动归档；复现必须附确切源码、store、fixture、指令、环境与对比结果，软件出版不能代替稳定记忆、持续运行或科学可信性的实际证据

**English**: Concept DOI `10.5281/zenodo.22791141` identifies the Reflective software family, while version DOI and Git tag identify a fixed archived revision. Later R1–R5 reports, failures and `main` changes are not incorporated into an older version. Replay needs exact source, store, fixture, command, environment and comparison. Publication does not prove durable memory, continuous execution or scientific trustworthiness

## Open-science reuse and research records

- Cite the software family through [CITATION.cff](CITATION.cff) or [CodeMeta](codemeta.json); cite the version DOI above when a result depends on this checkpoint.
- Use the linked tagged source commit for code inspection and retrieval, and record the revision, environment, procedure and observed result when performing a rerun.
- Follow [OPEN_RESEARCH.md](OPEN_RESEARCH.md) and the repository-native research contracts; use [RESEARCH_TEMPLATE.md](RESEARCH_TEMPLATE.md) for a new bounded research record where a more specific native template does not apply.
- Reuse repository-owned material under [LICENSE](LICENSE), preserve [authorship attribution](AUTHORS), and submit changes through [CONTRIBUTING.md](CONTRIBUTING.md).
- Keep later findings and corrections in new dated records so the archived checkpoint remains recoverable.


## Archived checkpoint — 2026-11-10

The November 10 archived repository snapshot is `v2026.11-ten-day-evidence-checkpoint`. See [current GitHub Releases](https://github.com/lostlight530/reflective-continuum/releases) for newer tags; the GitHub release list does not by itself verify a Zenodo archive or version DOI.

- GitHub Release: [v2026.11-ten-day-evidence-checkpoint](https://github.com/lostlight530/reflective-continuum/releases/tag/v2026.11-ten-day-evidence-checkpoint)
- GitHub release published: `2026-11-10T14:40:26Z`
- Tagged source commit: [`efa4900e6c82c2971a11e57045dedd1e1a0cdd5b`](https://github.com/lostlight530/reflective-continuum/commit/efa4900e6c82c2971a11e57045dedd1e1a0cdd5b)
- Zenodo exact-version record: [10.5281/zenodo.24112458](https://doi.org/10.5281/zenodo.24112458)
- Software-family concept DOI: [10.5281/zenodo.22791141](https://doi.org/10.5281/zenodo.22791141)

The Zenodo version record identifies the exact GitHub tag as its source reference. This is an immutable 2026-11-10 snapshot; subsequent changes on `main` are not part of this archive. The concept DOI remains the software-family identifier and is intentionally distinct from the version DOI.

## Additional verified archived version lineage — public records read 2026-12-31 UTC

These five version identifiers complete the ten specific versions linked by the [software-family DataCite record](https://api.datacite.org/dois/10.5281/zenodo.22791141) at this retrieval. They supplement, rather than replace, the dated sections above.

| Exact GitHub tag | GitHub release `published_at` (UTC) | Tagged source commit | Immutable version DOI |
| --- | --- | --- | --- |
| `v2026.10-30-evidence-snapshot` | 2026-10-30T15:44:29Z | [`3bca52d196518bb66c7cafcabf212175ec160c2b`](https://github.com/lostlight530/reflective-continuum/commit/3bca52d196518bb66c7cafcabf212175ec160c2b) | [10.5281/zenodo.23811392](https://doi.org/10.5281/zenodo.23811392) |
| `v2026.11-twenty-day-evidence-checkpoint` | 2026-11-20T04:55:36Z | [`ca9e75d4513a5ace98e3cb28bc575a3e0fc34df2`](https://github.com/lostlight530/reflective-continuum/commit/ca9e75d4513a5ace98e3cb28bc575a3e0fc34df2) | [10.5281/zenodo.24387214](https://doi.org/10.5281/zenodo.24387214) |
| `v2026.11-30-evidence-checkpoint` | 2026-11-30T12:15:29Z | [`c142c282d251b76c602328f3328957a07cb1f2c1`](https://github.com/lostlight530/reflective-continuum/commit/c142c282d251b76c602328f3328957a07cb1f2c1) | [10.5281/zenodo.24683521](https://doi.org/10.5281/zenodo.24683521) |
| `v2026.12-10-d10-as-of-evidence-checkpoint` | 2026-12-10T07:51:18Z | [`a93b3b119e54369eaa4d8f9be3baf75dd4e0a106`](https://github.com/lostlight530/reflective-continuum/commit/a93b3b119e54369eaa4d8f9be3baf75dd4e0a106) | [10.5281/zenodo.25039114](https://doi.org/10.5281/zenodo.25039114) |
| `v2026.12-20-d20-as-of-evidence-checkpoint` | 2026-12-20T06:06:06Z | [`73fd67a2c4ea66e0e4b8e97ef5ce6bf34b1e2892`](https://github.com/lostlight530/reflective-continuum/commit/73fd67a2c4ea66e0e4b8e97ef5ce6bf34b1e2892) | [10.5281/zenodo.25440808](https://doi.org/10.5281/zenodo.25440808) |

Each individual DataCite record returned the exact tag as `version`, the family DOI as `IsVersionOf`, and the exact GitHub tag URL as `IsSupplementTo`; the corresponding GitHub tag refs are direct commit objects. The `published_at` field above is GitHub release publication time, not an execution or science-acceptance time. The metadata relationships do not verify byte-for-byte archive payloads or claim coverage beyond each dated checkpoint. The December tags are as-of checkpoints, not month/year closure. No new DOI or release is created by this documentation update.

## Verified year-end release continuation — 2027-01-01

The December 31 archival snapshot is separately identified by its published Git tag and version DOI. The earlier dated lineage above retains its original inspection cutoff; the existing software-family concept DOI and release tags are unchanged.

| Version | GitHub publication (UTC) | Tagged commit | Version DOI |
| --- | --- | --- | --- |
| [`v2026.12-31-evidence-snapshot`](https://github.com/lostlight530/reflective-continuum/releases/tag/v2026.12-31-evidence-snapshot) | `2026-12-31T08:16:42Z` | [`e9259170795f9fbd6c95e59c179fda92c5c7d4c9`](https://github.com/lostlight530/reflective-continuum/commit/e9259170795f9fbd6c95e59c179fda92c5c7d4c9) | [10.5281/zenodo.25826964](https://doi.org/10.5281/zenodo.25826964) ([DataCite](https://api.datacite.org/dois/10.5281/zenodo.25826964)) |

The DataCite record declares the exact version tag, the repository-tag URL as `IsSupplementTo`, and the existing concept DOI as `IsVersionOf`; the concept record independently lists this version in `HasVersion`. The snapshot does not establish a closed natural week or month, or a new research task.
