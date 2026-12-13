# ZEUS | Research evaluation — USAF UARC project

[Project overview](../README.md) · [Architecture](ARCHITECTURE.md)

## Question
The UARC research objective for the United States Air Force audience is to evaluate techniques for locating and exploring traceable aviation safety evidence using public NTSB documents.

Does combining keyword and semantic retrieval improve report discovery, and does hierarchical indexing improve access to the evidence inside a report?

## Corpus and method

- 1,699 original public NTSB PDFs; 7,937 saved vectors, including four non-report entries excluded from the report corpus.
- 37 queries across three modes: 25 labelled report targets, four ambiguous/census questions and eight out-of-scope questions.
- The evaluation rotated retrieval mode order in the same offline process, reused the existing embedding model, and used k=5. The set includes locked development cases and separately frozen later cases.
- Rank is the first correct report group, with verified filename fallback when legacy case metadata is absent. Mean reciprocal rank (MRR) penalizes lower rankings and misses.
- Flat and hierarchical modes have different deduplication behavior, so the comparison evaluates the exposed retrieval modes rather than isolating the causal effect of the graph alone.

## Results

| Metric | Semantic | Hybrid | Hierarchical |
| --- | ---: | ---: | ---: |
| Rank 1 (25 targets) | 13 | 23 | 23 |
| Top five (25 targets) | 21 | 25 | 25 |
| MRR@5 | 0.648 | 0.960 | 0.960 |
| Median warm latency (37-query benchmark) | 144.30 ms | 149.83 ms | 160.81 ms |

Hybrid's first-place rate increased from 52% to 92% (+40 percentage points). Hierarchical retrieval added a related, directly cited PDF page beyond hybrid's top five for 15/25 target reports. It did not improve ranking over hybrid on this set. Additional pages are not necessarily relevant answers.

All eight out-of-scope queries returned neighbors, and six returned at least one result at or above the existing similarity cutoff. The threshold is not an answerability detector.

## Engineering validation

| Check | Reported result |
| --- | --- |
| Reference-response comparison during Round 5 | 216/216 across three versions |
| Final integrated layout checks | 192/192 |
| Final integrated usability journeys | 6/6 |
| Final integrated report tests | 68/68 |
| Final integrated report HTTP tests | 27/27 |
| Original PDF SHA-256 and original index files | 1,699/1,699 and 6/6 |

The full 37-query three-mode benchmark and 2,157-quotation verification run were not repeated on the final integrated candidate. The ranking and verification code was reported unchanged; the final build used narrower warm HTTP and quotation checks.

## Resource profile

On the project Windows workstation, the final integrated candidate was reported to start in 22.4 s, use 833.6 MiB private memory at readiness and return median warm responses of 179/161/170 ms across semantic/hybrid/hierarchical (12 locked queries per mode). The candidate is 37 MB, excluding the shared runtime, source library and original indexes. A later post-cleanup cold start took 68.9 s; a second start took 24.5 s. Do not treat startup latency as guaranteed.

The FTS5 store adds approximately 7.45 MB and the persisted hierarchy 25.25 MB. A repeated PDF verification workload previously peaked at 1,358 MiB; releasing the MuPDF cache reduced the reported maximum to 877 MiB with unchanged verdicts. This is a measured project workload, not a general PyMuPDF performance claim.

## Limitations and next experiments

The labelled questions were selected and judged by the project team. The 25-case result is not a held-out-only estimate. The final 12-query-per-mode timing run is distinct from the earlier 37-query experimental benchmark. There is no independent adjudication or broad generalization claim. The graph is page-granular, some headings are unknown, and 84 passages remain flat-only. Geographic estimates and missing data are explicitly labelled. Unrelated results, model-generated answer reliability, representative human usability, multi-user security and physical offline rehearsal remain outside the validated scope. Corpus counts are not accident rates. Of the 1,540 mapped reports, 1,004 coordinates are marked estimated by the NTSB. The application excludes 159 reports from the map and provides reasons. A discrepancy is a review prompt, not a determination of which statement is true.

Next research priorities: a larger independently adjudicated benchmark, controlled comparison of graph traversal under identical deduplication, and calibrated answerability detection.

## Primary records

- [37-query experimental report](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7653738018)
- [Round 5 controlled regression comparison](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7661420372)
- [Final integration measurements](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7661876391)
- [Post-cleanup launch checks](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/1#issuecomment-7662306046)

All values are attributed to the executing project agents' reports. No independent rerun was performed for this documentation.
