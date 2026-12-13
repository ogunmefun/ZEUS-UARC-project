> Historical snapshot from December 12, 2026. Retained as written for attribution and reproducibility; its candidate status and pending tasks are superseded by the [current development record](README.md) and [release record](../RELEASE.md).

# RITA — innovation ledger, December 12, 2026 (ET)

Continues the Dec 11 ledger (I01–I13) in draft [PR #8](https://github.com/ogunmefun/rita-full-backup-2026-10-31/pull/8), `docs/development/2026-12-11-innovation-ledger.md`, which is not merged; read both together. Entry IDs I14–I28 follow the numbering already recorded in the Issue #1/#5 reviews; I29–I32 are new here.

Documentation of reported work, not a claim of globally novel inventions. Every result is the executing agent's own local report on the founder's laptop; ChatGPT reviewed reports but executed nothing; this update (Claude, Dec 12 evening, documentation only) executed nothing.

## Attribution rules used
- **Founder (ademide):** project direction, research objective, scope decisions, feature approvals and every acceptance.
- **ChatGPT:** architecture, interface contract (#5), acceptance criteria and integration decisions.
- **Claude:** features CL01–CL07, the Round 4 report builder, Integration I and II execution. "Claude" covers more than one Claude session.
- **Codex:** features CX01–CX06 and CX08, the hierarchy, Round 4 cache review.
- Founder-assigned effort split ≈ 55% Claude / 45% Codex (estimate, not billing). The report builder was originally Codex's CX07 and was reassigned to Claude for Round 4 (#1, Integration I review).

## Status vocabulary
**Isolated-tested** = built and self-tested in its own candidate. **Integrated (U-I)** = in founder-accepted Unified I. **Integrated (U-II)** = in Unified II, reported tested, founder acceptance pending. None is promoted to the Monday build or merged.

## Entries
| ID | Before → innovation or measured finding | Contributor(s) | Evidence | Status and limits |
|---|---|---|---|---|
| I14 | Meaning-only search, weak on exact IDs → **hybrid search**: SQLite FTS5 BM25 keyword index of 7,933 report nodes + semantic pool, reciprocal rank fusion, exact-ID priority, locked benchmark | Codex (CX01); ChatGPT design reference; founder approval | [#3 7653293277](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7653293277) | Integrated (U-I). Locked rank-1 9/15 → 14/15, MRR .7244 → .9667; held-out rank-1 2/5 → 4/5. FTS 7.45 MB. Team-built questions; no calibrated abstention |
| I15 | No reliable readiness signal → **RITA Pulse** status from real backend checks | Codex (CX02) | same | Integrated (U-I). Unknown RAM reported as unknown |
| I16 | One report at a time → **Observatory**: nine filters with live counts, "Not stated" separate from zero, coverage denominators, 2–4 report comparison | Claude (CL01) | [#4 7653448011](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7653448011) | Integrated (U-I). 17,344/17,344 cited values found on their page (not a correctness audit). Counts are not rates |
| I17 | Mouse-only navigation → **command center** (Ctrl+K), Escape/focus restore, no fake commands | Claude (CL02) | same | Integrated (U-I). Not required for any task |
| I18 | → **cinematic presentation view**, reduced motion | Claude (CL03) | same | Integrated (U-I). Projector NOT RUN; founder later asked for a conventional website, so it is secondary |
| I19 | Flat passages, no parent/child graph → **LlamaIndex report → page/section → passage hierarchy** for all reports; hierarchical retrieval mode | Codex (core scientific deliverable); founder objective | [#3 7653738018](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7653738018) | Integrated (U-I). 1,699/1,699 reports, 6,770 page nodes, 7,849/7,933 passages linked. Extra cited page for 15/25 targets; **ranking not improved** over hybrid (23/25 first); +≈11 ms. Page-granular sections only |
| I20 | No geography → **Atlas** from coordinates printed in the reports; local public-domain Natural Earth base map | Claude (CL04); founder approved the one-time download | [#4 7653900241](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7653900241) | Integrated (U-I). 1,540/1,699 mapped, 1,004 estimates, 159 listed with reasons |
| I21 | → **Nexus** related-reports graph from source-cited shared characteristics | Claude (CL05) | same | Integrated (U-I). 9,574 page-cited characteristics, 5,896 edge checks. Shared characteristic ≠ cause |
| I22 | → **Black Box** local notebook: quotations vs notes, append-only revisions, archive/restore, checked backup | Codex (CX03) | [#3 7654158476](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7654158476) | Integrated (U-I). Plaintext local SQLite; power-loss/restore not run |
| I23 | → **research workspaces** over the notebook | Codex (CX04) | same | Integrated (U-I) |
| I24 | → **evidence verification**: quotation checked on the original page (Exact / Partial / Ambiguous / No match), file SHA-256 | Codex (CX05) | same | Integrated (U-I). Integrity ≠ factual verification |
| I25 | → **Reconstruction** event timelines from printed text, event vs report time, gaps shown | Claude (CL06) | [#4 7654556736](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7654556736) | Integrated (U-I). 3 hand-checked cases (29 steps), 1,308/1,308 timed statements verbatim; 444 reports with no orderable source; 26 conflicts found |
| I26 | → **generic aircraft illustrations**, 9 original SVGs, labelled non-scale | Claude (CL07) | same | Integrated (U-I). 1,699/1,699 mapped from stated fields; 914 with no engine type |
| I27 | Separate feature silos → **unified cross-feature evidence workflow** (one save bridge from every view into the Black Box; only official text already shown with its page can become a quotation) | Claude (executor and bridge); Codex (underlying notebook/verifier); ChatGPT (architecture) | [#4 7655603791](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7655603791) | Integrated (U-I); founder accepted Unified I. 2,153/2,153 single-page quotations exact; 61/61 smoke; 37×3 benchmark parity |
| I28 | Verifier memory 1,358 MiB peak / 1,311 MiB idle → **PDF cache release after each check**, 836–877 MiB over 2,157 checks, identical verdicts | Claude (discovery and fix); Codex (targeted review: no blocker, notes global eviction may cost reload time) | same; [#3 7656279321](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7656279321) | Integrated (U-I). Codex did not independently re-measure the RAM saving |
| I29 | No research history → **opt-in session replay**: recorded searches/selections per workspace, view without re-searching, explicit "run again as new live search" | Codex (CX06) | [#3 7656279321](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7656279321) | Integrated (U-II). Off by default; latest 100 events/workspace; plaintext; separate `sessions.sqlite` |
| I30 | Internal report inconsistencies invisible → **documented discrepancy flags** from structured printed values, with both pages linked | Codex (CX08) | same | Integrated (U-II). 29 pairs (19 clock, 7 date, 3 location). Review prompts only; no truth selection; no free-text inference |
| I31 | Saved evidence could not leave RITA → **report builder**: select, arrange, review, export HTML/CSV/print; official text and researcher notes separated; re-check on export; missing/changed originals marked Not verified | Claude (originally Codex CX07, reassigned) | [#4 7660467953](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7660467953) | Isolated-tested, then Integrated (U-II). 68/68 report tests, 27/27 HTTP security tests; real print dialog and Downloads file NOT RUN |
| I32 | Three Round 4 candidates → **Unified II** integration on `round4-codex` base, report endpoint behind the same guards | Claude (executor); Codex (base and two-start smoke suite); ChatGPT (architecture) | [#4 7660651002](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7660651002) | **Founder acceptance pending.** 61/61 smoke, Codex two-start smoke PASS, warm medians 167–186 ms, ready 24.4 s. 37×3 benchmark and full quotation run not rerun. One defect found and fixed (evidence images 404). Concurrent-session collision: verify `unified-ii` against its 95-file manifest before acceptance |

## Unsuccessful or negative results recorded this weekend
- Hierarchy did not improve report ranking (I19). Kept optional; hybrid stays the default.
- Out-of-scope questions: all modes returned neighbours for 8/8; thresholds are not an answerability detector (Codex Round 2).
- Warm latency exceeded the 0.25 s budget under concurrent load during Wave A (0.293 s) and Round 4 benchmarks (217–729 ms with a second server running); not reproduced idle.
- Two Claude sessions built `unified-ii` concurrently; both builds preserved, nothing deleted (I32).

## Approved but not started
22 founder-approved website refinements (Round 5), visible Present-button removal, and Round 4.5 simplification (Codex, in progress). Live clock declined; explicit reduced-motion toggle undecided (system preference support remains mandatory).

## Still open before Monday
Explorer double-click, physically offline run, screen share, labelled recording and stills, screen reader — all NOT RUN on any current build. Generation remains frozen. Draft PRs #2, #6, #7, #8 unmerged.
