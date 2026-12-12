# 03 · Objectives, achievements, research findings and limitations

All figures are agent-reported measurements from the linked GitHub comments. "Reported" means an agent ran it on the founder's laptop and posted the result; ChatGPT and this document did not re-execute anything.

## 1. Original objectives

**Original research topic (founder, verbatim, #1 Dec 12):**
> "LLM analysis: Install LangChain and use it for summarizing text extracted from reports, and then based on Llama Index to build an indexing hierarchy for all the reports."

**How the objective evolved (founder decisions, #1):**
- **Dec 12, scope correction:** LangChain is no longer necessary; the **LlamaIndex hierarchy for all reports** becomes the primary technical deliverable. No new language-model summarisation before the presentation.
- **Sprint objective (Dec 10):** a reliable, evidence-grounded local RITA demonstration by Monday Dec 14, 3 PM ET, preserving the Oct 31 backup and original data, at zero cost.
- **Innovation weekend (Dec 11–12):** 15 website research features (7 Claude, 8 Codex) plus the hierarchy, each built in isolation and self-tested.
- **Audience directive (Dec 12):** a conventional professional website that Air Force aviation researchers can use without technical training; keep every feature, simplify how it is found.

## 2. Achievements

| Area | Achievement | Status / evidence |
|---|---|---|
| Recovery | RITA restored without the 5.8 GB full restore: 1,699 original PDFs found locally and hash-matched to the backup manifest; original 7,937-passage index confirmed byte-identical; original code ran | Reported; [#4 7595847366](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7595847366), [#3 7596561242](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7596561242) |
| Scientific core | **LlamaIndex report → page/section → passage hierarchy for 1,699/1,699 reports**; 6,770 page nodes; 7,849/7,933 passages linked; reloaded and integrity-checked through LlamaIndex | Reported; Codex [#3 7653738018](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7653738018) |
| Retrieval | Hybrid keyword + meaning search with a locked benchmark; three selectable modes (semantic, hybrid, hierarchical) | Reported; same |
| Evidence integrity | Every result links to the original page; quotation check against the PDF (Exact / Partial / Ambiguous / No match); SHA-256 file check labelled as integrity, not truth | Reported; Codex Round 3, Claude Integration I |
| Research features | Compare reports (Observatory), map (Atlas), related reports (Nexus), event timelines (Reconstruction), generic aircraft illustrations, command menu, Black Box notebook with workspaces and revisions, session replay, discrepancy flags, report builder | All 15 reported built and tested in isolation; 12 + hierarchy integrated in founder-accepted Unified I; all 15 in Unified II (acceptance pending) |
| Engineering | Loopback-only server with Host/Origin/CSRF checks on all write routes; memory leak found and fixed (1,358 → 836–877 MiB under 2,157 verifications) | Reported; Claude [#4 7655603791](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7655603791) |
| Cost | No purchases, paid APIs, cloud hosting or new runtime dependencies | Reported by each agent; billing not audited |
| Preservation | Original archive, index (6 hashes), 1,699 PDFs, approved Monday build and every candidate kept | Reported at every round |

## 3. Research findings

1. **Hybrid search is a large, measured improvement over meaning-only search.** First-place hits 13 → 23 of 25 labelled questions; top five 21 → 25 of 25; MRR .648 → .960. Latency about 150 ms per search. *(Codex, 37-question benchmark.)*
2. **Hierarchy improves access to evidence, not ranking.** Extra directly cited page for 15/25 target reports; first-place hits unchanged at 23/25; about 11 ms slower. *(Codex.)* This is the honest scientific answer to the original objective: structure helps a researcher see context, but it is not by itself a ranking gain on this corpus.
3. **Similarity thresholds cannot detect unanswerable questions.** All three modes returned results for all 8 out-of-scope questions, and 6 of 8 had a result at or above the cutoff. *(Codex.)*
4. **The original AI-written answers were not reliable.** 0 of 6 acceptable when checked claim by claim against the original page; one stated a cause the NTSB did not find. Two causes were measured: retrieval searched with instruction text instead of the question (a one-line fix in draft PR #7 corrected report selection 2/2 vs 1/2), and the 2,048-token context window overflowed. Doubling the window stopped truncation but exceeded the 60 s limit on this 8 GB laptop. *(Claude scoring, Codex execution, Dec 11.)*
5. **The reports themselves contain inconsistencies.** 26 header/narrative time or date conflicts found during timeline building; 29 documented discrepancy pairs (19 clock, 7 date, 3 location) flagged for human review. *(Claude Round 3; Codex Round 4.)*
6. **Coverage is incomplete and must be shown.** 159 of 1,699 reports cannot be mapped from printed coordinates (each with a reason); 444 have no orderable time source; 420 preliminary reports of events abroad have no narrative. *(Claude.)*
7. **Corpus is not one-report-one-file.** The 7,937 indexed passages include extracted text copies of many reports and 4 stray non-report nodes; duplicates use up result slots. *(Claude Round 1 audit.)*
8. **Memory is the binding constraint on an 8 GB laptop.** One server ≈ 830 MiB; a PDF-library cache grew to 1.36 GB until fixed; with two servers running, one start took 77 s instead of ≈ 24 s. *(Claude.)*

## 4. Limitations (say these plainly)
- **Small evaluation.** 25 labelled questions, chosen and judged by the project team; no independent human adjudication; not a general accuracy rate.
- **No "no answer" signal.** RITA always shows nearest matches.
- **No generated answers.** AI summarisation is not validated and is not part of the presentation.
- **Counts are not rates.** No exposure data (flight hours, departures); top results are not a census of causes.
- **Hierarchy sections are page-level.** No within-page section boundaries; 1,359 pages have no recognised heading; 84 passages are outside the tree.
- **Security.** Local, loopback-only, limited tests; no penetration test, accreditation or multi-user access control. Research notes are plaintext on the local Windows account.
- **Platform.** Tested only on the founder's Windows laptop (8 GB). Explorer launch, physical offline run, screen share, projector and screen reader **not yet run** (Sunday).
- **Data.** 1,699 public NTSB reports only. Not tested with any military, controlled or privileged safety data.
- **Development record.** Features are reported by the agents that built them; most were not independently re-run by a second party. Integration II acceptance is pending.
