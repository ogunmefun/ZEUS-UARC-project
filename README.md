# RITA — Aviation Research Intelligence

**Evidence-centered aviation research, built for the people who investigate flight safety.**

RITA is a local research application for searching, comparing and examining aviation accident and incident reports. It brings original NTSB documents, structured evidence, geographic exploration and persistent research workspaces into a conventional website designed for nontechnical aviation personnel.

**December 2026 | Integrated research prototype | Final presentation candidate**

> Development and integration are reported complete. Final presenter acceptance, physical offline testing and rehearsal remain pending. This is an academic research prototype, not an accredited Air Force operational system.

## Research at a glance

| Corpus and evaluation | Result |
|---|---:|
| Original public NTSB PDFs | 1,699 |
| Reports represented in LlamaIndex hierarchy | 1,699 |
| Report passages linked into the hierarchy | 7,849 / 7,933 |
| Reports mapped from printed coordinates | 1,540 / 1,699 |
| Original research innovations integrated | 15 |
| Approved website refinements integrated | 22 |

## What RITA does

- **Find reports:** keyword and meaning-based search, with optional hierarchical evidence exploration and direct links to original PDF pages.
- **Explore findings:** side-by-side report comparisons, incident maps, related reports, source-supported event timelines and documented discrepancy flags.
- **My research:** save evidence, verify quotations against original pages, organize workspaces, record opt-in search history and export reviewed research as HTML, CSV or printable PDF.
- **Help:** straightforward navigation, optional advanced controls, system status and accessible reading preferences.

All results remain linked to their source. RITA separates researcher observations, preliminary findings, official report text, file integrity and quotation verification.

## Research results

The original research objective evolved into building and evaluating a persistent LlamaIndex hierarchy for the report collection. LangChain and generated summaries were removed from the current scope.

| Retrieval method | First correct report (25 labelled queries) | Within top five | MRR@5 |
|---|---:|---:|---:|
| Semantic | 13/25 | 21/25 | 0.648 |
| Hybrid | 23/25 | 25/25 | 0.960 |
| Hierarchical | 23/25 | 25/25 | 0.960 |

Hierarchy exposed an additional directly cited evidence page for 15 of 25 target reports compared with hybrid's top five, without improving report ranking in this small evaluation.

[Research benchmark](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7653738018) · [Final integration report](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7661876391)

## Final candidate

The tested local build is `candidates/unified-iii`. Launch `Run RITA Research.bat` from that directory. The browser opens the loopback website when ready. The candidate uses the shared local runtime, PDF library and indexes; the 37 MB candidate is **not a standalone distribution**.

Reported integrated checks: 6/6 usability journeys, 22/22 refinements, 192/192 layout checks, 68/68 report tests, 27/27 report HTTP tests, all 1,699 original PDF hashes and six original index hashes preserved. Warm search medians were 161–179 ms on 12 locked queries per mode; startup was 22.4 seconds with about 834 MiB private memory. These are team-reported local measurements, not independent certification.

**Repository scope:** this repository is a private source-backup and project documentation record. The original source in `source/` is historical. The latest integrated executable candidate is on the project laptop, not a downloadable release from this repository.

## Presentation and documentation

| Document | Purpose |
|---|---|
| [Final presentation overview](docs/PRESENTATION.md) | Current results, demonstration order and readiness checklist |
| [Research findings and limitations](https://github.com/ogunmefun/rita-full-backup-2026-10-31/blob/784e50bfe9e0fb46d2098b9ba89d1a4a3b15bf19/docs/presentation/2026-12-14/03-objectives-achievements-findings-limitations.md) | Detailed research history (pre-final-integration snapshot) |
| [Plain-language explanations](https://github.com/ogunmefun/rita-full-backup-2026-10-31/blob/784e50bfe9e0fb46d2098b9ba89d1a4a3b15bf19/docs/presentation/2026-12-14/02-plain-language-explainers.md) | Search and hierarchy |
| [Presentation Q&A](https://github.com/ogunmefun/rita-full-backup-2026-10-31/blob/784e50bfe9e0fb46d2098b9ba89d1a4a3b15bf19/docs/presentation/2026-12-14/04-questions-and-answers.md) | Anticipated audience questions |
| [Development and recovery archive](docs/archive/original-backup-readme.md) | Original backup instructions and supplemental index archive |
| [Innovation history](https://github.com/ogunmefun/rita-full-backup-2026-10-31/blob/784e50bfe9e0fb46d2098b9ba89d1a4a3b15bf19/docs/development/2026-12-12-innovation-ledger.md) | Historical contributor record (through Integration II) |

## Limitations and responsible use

The 25 labelled retrieval cases were evaluated by the project team; results are not a general accuracy rate. Nearest-match search can return unrelated evidence; similarity is not confidence. The hierarchy is page-granular, 84 report passages remain outside it, and 159 reports lack usable or consistent printed map coordinates. Counts are not accident rates. Generated answers are not validated and are excluded from the demonstration. Local research databases are plaintext within the Windows-account trust boundary. No military data evaluation, security accreditation or independent human usability study is claimed.

---

Original recovery assets, immutable source snapshots and historical development records remain available for reproducibility. See [presentation readiness](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/1) for the remaining owner checks.
