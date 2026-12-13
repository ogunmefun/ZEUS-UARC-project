# ZEUS | System architecture — USAF UARC research

[Project overview](../README.md) · [Evaluation](EVALUATION.md)

## Design goal

Support United States Air Force aviation research personnel through the UARC project by making source-grounded aviation analysis usable on a constrained Windows workstation while keeping original evidence immutable. The architecture below describes the reported final local implementation, not the historical source snapshot in `source/`.

```mermaid
flowchart TD
  P[1699 original NTSB PDFs] --> X[Existing extracted passages and embeddings]
  P --> M[Derived metadata and SHA-256 inventory]
  X --> S[Semantic search]
  X --> F[SQLite FTS5 keyword search]
  S --> R[Reciprocal rank fusion]
  F --> R
  R --> H[Optional parent-child traversal]
  X --> H
  M --> H
  R --> U[Evidence-first browser interface]
  H --> U
  M --> U
  U --> O[Original PDF and page-level quote check]
  U --> N[Local notebook and revisions]
  N --> T[Read-only report export]
  U --> L[Opt-in session history]
```

## Retrieval
The existing 384-dimensional MiniLM embeddings are reused. Hybrid retrieval combines semantic and BM25 keyword pools (12 candidates per channel), using reciprocal rank fusion with constant 60 and exact indexed case-ID priority. The two scores retain distinct meanings. Hierarchy traverses persisted LlamaIndex TextNode relationships from report to page-granular section, page and linked passage. Parent expansion is bounded; it can expose a related source page without changing the initial hybrid report order.

The full graph covers all 1,699 report identities and 7,849 of 7,933 valid report passages. It excludes 84 unverified copies rather than assigning unsupported citations. 1,029 linked text copies have verified opening anchors only, not complete passage verification. See [construction and evaluation](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7653738018).

## Data integrity and persistence

| Component | Contract |
| --- | --- |
| Original documents | Immutable PDF bytes; canonical identity is filename + SHA-256 |
| Source references | One-based cited page; missing data and partial anchors explicit |
| Search | Existing embeddings, FTS5 sidecar and separate serialized LlamaIndex node store |
| Notebook | SQLite, transactions, append-only revisions, archive/restore |
| Sessions | Separate SQLite history, opt-in and workspace scoped, latest 100 events |
| Exports | Read-only notebook access; selected entries, citations, revision and verification status |

## Local API and application modules

| Interface | Purpose |
| --- | --- |
| `GET /api/search` | Semantic, hybrid or hierarchical retrieval |
| `GET /api/status` | Actual service readiness and resource status |
| `GET /api/integrity` | On-demand comparison to the pinned original-file inventory |
| `POST /api/notebook` | Research workspace, revisions and quotation verification |
| `POST /api/session` | Opt-in history, recorded searches and discrepancy review |
| `POST /api/report` | Scoped read-only report snapshot and rendering |

The final build uses a Python loopback HTTP service and a lightweight JavaScript browser interface. HTML/CSS/SVG components provide comparisons, offline maps, documented timelines and evidence navigation without remote runtime assets. Shared interface contracts and module ownership were preserved across three integrations.

## Trust boundaries

The reported implementation uses loopback binding, Host and exact Origin validation, CSRF tokens, payload limits, parameterized SQLite operations and path restrictions. PDF integrity checks are distinct from quotation matching and factual correctness. The native PDF viewer's scroll position is not inferred from the cited page. Local research is plaintext within the Windows user account; the system is not a multi-user service or a certified security boundary.

## Integration and deployment

The current executable is the locally maintained Unified III candidate, sharing an existing runtime and original document/index directories. The root launcher `RITA Final.bat` forwards to that candidate, serving port 8776 after readiness. The active fallback is the accepted Round 4.5 build; superseded candidate trees were archived locally after verified extraction. See [release record](RELEASE.md) for dependency and distribution boundaries. The repository's `source/` directory is an earlier baseline, not the final implementation. Final code publication and a clean-machine installation procedure remain outstanding.

**Evidence:** [Final integration report](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7661876391), [PDF correction](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7661565816), [security and persistence handoff](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7654158476), [local packaging and preservation](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/1#issuecomment-7662306046).
