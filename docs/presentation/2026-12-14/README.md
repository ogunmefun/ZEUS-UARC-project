# RITA: Monday presentation package (Dec 14, 2026, 3 PM ET)

Prepared by Claude on Saturday Dec 12, 2026 (ET), as a documentation-only task while the founder is away and Codex works on Round 4.5 simplification.

**How this was made:** I read the GitHub record (Issues #1, #3, #4, #5, draft PR #8). I did not run RITA, open the laptop, start a server, run tests or touch any candidate folder. Every number here is copied from an agent's posted report and is labelled with its source. Nothing here is a new measurement.

## Contents
| File | What it is for |
|---|---|
| [01-demo-sequence-and-script.md](01-demo-sequence-and-script.md) | Which build to show, the demonstration order, and a word-for-word script with timings |
| [02-plain-language-explainers.md](02-plain-language-explainers.md) | Nontechnical explanations of hybrid search and hierarchical indexing |
| [03-objectives-achievements-findings-limitations.md](03-objectives-achievements-findings-limitations.md) | The original objective, what was achieved, research findings and limitations |
| [04-questions-and-answers.md](04-questions-and-answers.md) | Anticipated audience questions with short, accurate answers |
| [05-offline-fallback-plan.md](05-offline-fallback-plan.md) | Sunday rehearsal checklist, Monday preflight, failure triggers and fallback tiers |
| [../../development/2026-12-12-innovation-ledger.md](../../development/2026-12-12-innovation-ledger.md) | Innovation ledger I14–I32 with contributor attribution (continues the Dec 11 ledger in draft PR #8) |

## The builds that exist (as reported on GitHub)
| Build | Location / port | Status | Contains |
|---|---|---|---|
| **Approved Monday build** | `Documents\RITA\site` + `Run Evidence Demo.bat` | **Founder-approved for presentation.** Protected. | Evidence-only demo of questions A and B, research library, PDF pane, presentation mode |
| **Unified I** | `candidates\unified-i`, 8771 | **Founder-accepted development candidate**, not promoted to Monday | All 15 original features except Round 4 items (see ledger), plus hierarchy and the shared Black Box save workflow |
| **Unified II** | `candidates\unified-ii`, 8773 | Reported built and tested by Claude ([#4 7660651002](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7660651002)); **founder acceptance pending**; not independently verified | Unified I + session replay + discrepancy flags + report builder |
| Round 4.5 simplification | Codex, in progress | Not for Monday unless the founder decides otherwise | Plain-language navigation over the same features |

**Unified II caveat.** Two Claude sessions worked on `unified-ii` at the same time on Dec 12. The executing session reports that `candidates\unified-ii` is its tested build and that the other session's build is kept as `candidates\unified-ii-other-session-2026-12-12`. Before anyone accepts or presents Unified II, check `candidates\unified-ii` against `backups\unified-ii-manifest-2026-12-12.sha256` (95 files). That is a light file-hash check, not a server run.

## Founder decision needed on Sunday
**Which build does Monday's live demonstration run on?** The P0 rule in #1 says: if a candidate fails any essential gate, present the verified baseline. My recommendation:

1. **Primary: Unified I (8771)**, if the Sunday rehearsal passes on it (Explorer double-click, cold start, Wi-Fi off run, screen share, recording). It is the newest founder-accepted build and shows the most scientifically meaningful features.
2. **Use Unified II instead** only if the founder accepts it on Sunday after the manifest check and the same rehearsal. It adds three features (replay, discrepancies, report export); it does not change search.
3. **Always keep the approved Monday build ready as the fallback**, and record both.

The script in file 01 marks the Unified II-only steps so the same script works on either build.

## Verified vs not verified (as of Dec 12, 5 PM ET)
| Item | State |
|---|---|
| 1,699 original PDFs hash-matched; 6 index files unchanged | Reported measured repeatedly by Claude and Codex |
| Search benchmark (37 questions × 3 modes) | Reported measured by Codex; reproduced on Unified I by Claude |
| Unified I integrated tests (61/61 smoke, 2,153/2,153 quotations, 24/24 parity) | Reported measured by Claude |
| Unified II integrated tests (68/68 report, 27/27 HTTP security, 61/61 smoke, Codex two-start smoke) | Reported measured by Claude; full 37×3 benchmark and full quotation run **not rerun** on Unified II |
| Explorer double-click launch by the presenter | **NOT RUN** on any build |
| Physically offline run (Wi-Fi off) | **NOT RUN** on any build |
| Screen share / projector | **NOT RUN** |
| Labelled backup recording and stills, played back offline | **NOT RUN** (essential, Sunday) |
| Screen reader | **NOT RUN** |
| Generated (AI-written) answers | **Not validated; not shown Monday.** 0 of 6 acceptable in Dec 11 scoring |
