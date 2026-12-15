# ZEUS
### Aviation Evidence Intelligence System

**United States Air Force (USAF) · UARC Research Project**

ZEUS is an evidence-centered aviation safety research platform developed as part of a University Affiliated Research Center (UARC) research project for the United States Air Force (USAF). Its intended users are Air Force aviation and safety research personnel, including those without a technical software background. It combines information retrieval, hierarchical document indexing and investigative analysis in a locally hosted web application.

**Ademide Ogunmefun · Computer Science · UARC Research Project Lead · December 2026**

[Architecture](docs/ARCHITECTURE.md) · [Research evaluation](docs/EVALUATION.md) · [Engineering case study](docs/CASE-STUDY.md) · [Demonstration](docs/PRESENTATION.md)

---

![Application homepage, captured during the usability milestone](docs/media/rita-home.png)
*Actual application capture from the usability milestone, before the ZEUS rebrand. The final integrated candidate retains this workflow and adds the subsequent refinements.*

| Research corpus | Retrieval benchmark | Final candidate |
| :--- | :--- | :--- |
| **1,699** original NTSB reports | **92%** first-place report retrieval (23/25 labelled queries) | **161 ms** median warm hybrid retrieval |
| **7,849** linked evidence passages | **+40 percentage points** over semantic baseline (13/25 → 23/25) | **~834 MiB** private process memory at readiness |

Measurements are from the project team's documented local tests, not independent certification. Retrieval scores measure report ranking, not generated-answer accuracy.

## The problem

Aviation investigation reports contain valuable safety findings, but the information is spread across long documents, inconsistent metadata and different report formats. Finding the right report is only the first step: a researcher must also locate the actual supporting passage, understand its context and retain the source for later review.

For the USAF research audience, ZEUS addresses that workflow as a whole rather than treating it as a generic document chatbot. The research uses public civil aviation investigation records to evaluate evidence discovery and analysis techniques; it does not claim validation on military accident records.

## The solution

| Capability | Implementation |
| --- | --- |
| **Find evidence** | Semantic retrieval, SQLite FTS5/BM25 keyword search, reciprocal rank fusion and a persistent LlamaIndex parent–child graph. |
| **Investigate** | Source-linked comparisons, incident geography, related reports, documented timelines and discrepancy review. |
| **Verify** | Page-level source attribution, quotation matching with explicit uncertainty, SHA-256 file-integrity checks. |
| **Preserve** | Local workspaces, versioned evidence notes, opt-in research history and reviewed HTML/CSV/print exports. |

![Application search results and supporting source viewer](docs/media/rita-results.png)
*Source-first search interface at the usability milestone.*

## System design

```mermaid
flowchart LR
  Q[Research question] --> H[Hybrid retrieval]
  K[FTS5 / BM25] --> H
  V[Local embeddings] --> H
  H --> G[Optional LlamaIndex hierarchy]
  H --> E[Page-linked evidence]
  G --> E
  E --> P[Original NTSB PDF]
  E --> N[Research workspace]
  N --> R[Reviewed report export]
```

**Stack:** Python · LlamaIndex · Sentence Transformers / MiniLM · SQLite / FTS5 · PyMuPDF · JavaScript · HTML/CSS · SVG · SHA-256.

[Explore the architecture and data contracts →](docs/ARCHITECTURE.md)

## Experimental results

| Method | Correct report first | Correct report in top five | MRR@5 |
| --- | ---: | ---: | ---: |
| Semantic baseline | 13/25 (52%) | 21/25 (84%) | 0.648 |
| **Hybrid** | **23/25 (92%)** | **25/25 (100%)** | **0.960** |
| Hierarchical | 23/25 (92%) | 25/25 (100%) | 0.960 |

The hierarchy yielded additional directly cited pages for **15 of 25** target reports. Its value was evidence exploration rather than a further ranking improvement. This distinction informed the decision to make hybrid search the default and hierarchy optional.

[Evaluation methodology, limitations and measured trade-offs →](docs/EVALUATION.md)

## Engineering decisions

- **Evidence over generation:** the initial local language-model approach did not meet source-grounded acceptance criteria. The release candidate uses retrieval and explicit source inspection rather than presenting unsupported synthesized answers.
- **Resource-conscious design:** reused existing embeddings, introduced compact derived indexes, and isolated mutable research from original report files.
- **Reliability by construction:** staged integrations, checksum-based preservation, guarded loopback endpoints, regression comparisons and recoverable snapshots.
- **Design for the audience:** reorganized technical features into five familiar research sections without removing the underlying capabilities.

[Read the engineering case study →](docs/CASE-STUDY.md)

## Project status

**Feature-complete integrated USAF UARC research prototype.** The final local candidate passed reported integrated usability, layout, export and security smoke tests. Presenter-led offline rehearsal and acceptance remain pending. ZEUS is not an accredited military system and has been evaluated on public NTSB records only.

The current local demonstration starts with the existing verified launcher on the configured Windows workstation; see the [release record](docs/RELEASE.md). The local interface and launcher rebrand are pending. This repository currently contains historical source and project documentation; the latest integrated executable is maintained locally, not published here as a reproducible distribution.

## Documentation

| Resource | Description |
| --- | --- |
| [Architecture](docs/ARCHITECTURE.md) | Retrieval pipeline, persistence and trust boundaries |
| [Evaluation](docs/EVALUATION.md) | Benchmark, resource usage, limitations |
| [Case study](docs/CASE-STUDY.md) | Technical problem-solving and project leadership |
| [Presentation](docs/PRESENTATION.md) | Live demonstration and readiness |
| [Release record](docs/RELEASE.md) | Current application, validation and distribution status |
| [Development history](docs/development/README.md) | Research milestones, project lead and tools used |
| [Historical backup](docs/archive/original-backup-readme.md) | Recovery and source history |

## Project lead

**Ademide Ogunmefun** led ZEUS from start to finish: research direction, scope and requirements, design and architecture decisions, testing priorities and acceptance of every milestone.

## Tools used

- **Claude** (Anthropic) and **Codex** (OpenAI): AI coding assistants used to help write and test code changes, each built as an isolated candidate and reviewed before integration.
- **ChatGPT** (OpenAI): architecture review and integration planning.
- Python, LlamaIndex, Sentence Transformers, SQLite FTS5, PyMuPDF and the rest of the stack listed above.

The [development record](docs/development/README.md) and [engineering log archive](docs/archive/engineering-logs/README.md) keep the detailed history.
