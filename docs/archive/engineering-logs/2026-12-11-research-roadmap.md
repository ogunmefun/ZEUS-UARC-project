# RITA — research-backed next-session roadmap
Research reviewed December 11, 2026. Proposals, not implemented or approved. Keep V3 and Monday build frozen today. No paid infrastructure. Measure on actual hardware.

| Priority | Proposal | Rationale / acceptance |
|---|---|---|
| P0 | Physical offline rehearsal, Explorer launch, playback and backup | Current release blocker; approved build only. Use V3 as separate trial, no promotion without founder. |
| P1 | Local hybrid lexical + semantic retrieval | SQLite FTS5 BM25 for exact phrases, accident IDs and aircraft terms; combine ranks with reciprocal rank fusion (RRF), not raw incomparable scores. Separate sidecar index, no mutation to original. Compare against V3 on fixed held-out cases including H4, measure unique-report recall@5/MRR, page accuracy, memory and latency. Do not assume better until tested. |
| P1 | Human-labeled evaluation set | NIST TREC approach: fixed versioned corpus, separate tuning/held-out questions, human judgments, record document and page relevance; include in-corpus, ambiguous, absent, paraphrase, exact ID and aggregate questions; 50–100 initially proposed. Measure recall@k, MRR, nDCG where judgments support it; abstention false positives/negatives; no claim from selected examples. |
| P1 | Structured aviation filters | CAROL-style accident ID, date, aircraft, location, report status; validate metadata coverage and distinguish unknown vs missing. Exact lookup before vector search. For aggregate counts, use an explicit structured dataset with denominators, dedup and scope; no top-k pseudo-statistics. |
| P2 | Research notebook and reproducible exports | Zotero-inspired PDF-linked notes, versioned edits, export with document hash, source page, selected quote, human notes, query and timestamp. Keep originals immutable and notes separate. |
| P2 | Provenance events | W3C PROV entity/activity/agent pattern: document, retrieval, human verification, derived note, author and date; PREMIS-informed checksum/fixity history. Hash proves byte consistency with a reference, not truth/authenticity. |
| P3 | Evidence-first generation | Later, isolate model adapter; compact page-bounded context budget using actual tokenizer, clear retry state, streaming/cancellation only if measured helpful, every material claim traceable, human score and abstention. NIST AI RMF GenAI guidance motivates risk testing; no automation of accident conclusions. No live generation until qualification, no larger model on current laptop without memory evidence. |

Suggested implementation order after rehearsal: benchmark first, then hybrid search, then filters, then notebooks and exports. Candidate acceptance: no regressions to V3, correct source linkage, bounded latency and memory, offline/restart tests, immutable index hashes, explicit uncertainty. No paid tools or services. 
Sources checked:
- SQLite FTS5/BM25: https://www.sqlite.org/fts5.html
- OpenSearch RRF: https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/rrf/
- NIST TREC relevance judgments: https://trec.nist.gov/data/reljudge_eng.html ; https://trec.nist.gov/howto.html
- NTSB CAROL help: https://www.ntsb.gov/pages/CAROL.aspx
- Zotero PDF annotations/source links: https://www.zotero.org/support/pdf_reader
- W3C PROV data model: https://www.w3.org/TR/prov-dm/
- Library of Congress PREMIS: https://www.loc.gov/standards/premis/
- NIST GenAI risk profile: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
These sources motivate design patterns, not evidence that RITA implemented or passed them.