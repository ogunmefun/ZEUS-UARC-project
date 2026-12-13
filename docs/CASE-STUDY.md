# ZEUS | Engineering case study — United States Air Force UARC research

[Project overview](../README.md) · [Architecture](ARCHITECTURE.md) · [Evaluation](EVALUATION.md)

**Project lead: Ademide Ogunmefun | Computer Science research · USAF UARC project | December 2026**

## Challenge
The research began with an existing local document-questioning system and a hierarchical indexing objective. The practical constraints were limited workstation memory, an existing large corpus, unreliable generated summaries and the need for a usable research demonstration for United States Air Force aviation personnel without specialist software knowledge.

## Decisions and outcomes

| Engineering challenge | Project decision | Demonstrated outcome |
| --- | --- | --- |
| Exact identifiers and technical language were poorly served by meaning-only search | Evaluate a hybrid keyword/embedding approach instead of replacing the existing index | 13 → 23 first-place target matches out of 25 |
| Hierarchical indexing was a research objective, not a proven ranking improvement | Build actual persisted parent–child links, test as a separate retrieval mode | All 1,699 report identities represented; additional cited page in 15/25 targets |
| Generated summaries could be unsupported | Exclude unvalidated generated answers from the demonstration; make original sources central | Traceable retrieval and explicit quote-check states rather than unsupported answer claims |
| Repeated PDF checks consumed too much RAM | Investigate cache behavior and release the MuPDF store after verification | Reported maximum 1,358 → 877 MiB in repeated checks |
| A native PDF viewer could scroll away from the cited page | Separate cited page from viewing position; preserve permission warnings and original bytes | Reproduced page 2 versus 6 discrepancy; corrected citation wording and repeat jumps |
| Feature-rich prototype was difficult for nontechnical users | Prioritize familiar website navigation and progressive disclosure without removing features | Six scripted research journeys completed in the simplified candidate |
| Independent changes introduced integration risk | Preserve snapshots, specify shared interfaces, stage integrations and validate original hashes | Final candidate reports 15 features integrated with 1,699 PDFs and six index files unchanged |

These are project-level achievements, not a claim that the project lead individually wrote all implementation code.

## Project leadership and engineering process
Ademide established the research direction, prioritized evidence integrity, approved scope and design decisions, directed the shift toward a nontechnical interface, identified the PDF-viewer defect during use, and authorized development milestones. AI coding assistants executed and documented much of the implementation, while AI-assisted architecture work established interfaces and acceptance gates. The historical record distinguishes the contributions.

Development was organized around bounded candidate builds, measurable acceptance criteria, regression tests and recoverable fallbacks. Final integration retained one owner for each shared UI control, avoiding duplicate shortcuts, breadcrumbs and preferences. The final cleanup archived 17 superseded candidate trees and recovered 124.68 MB of logical storage, with verified archive extraction and successful post-cleanup launch checks. Failed experiments and incomplete validations are retained rather than omitted from the research record.

## What the project demonstrates
Information retrieval, hierarchical data modeling, evidence provenance, local API design, transactional persistence, constrained-resource engineering, usability-oriented product decisions, experiment design and integration management.

## Evidence and provenance
[Development history and contributor record](https://github.com/ogunmefun/rita-full-backup-2026-10-31/blob/784e50bfe9e0fb46d2098b9ba89d1a4a3b15bf19/docs/development/2026-12-12-innovation-ledger.md) (historical snapshot), [simplification](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7661004702), [PDF correction](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7661565816), [final integration](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7661876391).
