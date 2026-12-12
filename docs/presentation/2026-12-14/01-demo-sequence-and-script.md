# 01 · Demonstration sequence and script

**Audience:** Air Force personnel who work in aviation and research, not necessarily software specialists (founder directive, #1 "Round 4.5").
**Delivery:** screen sharing (founder, #1 "Founder UI direction"). No projector-only effects, no auto-advancing screens.
**Length:** core script about 14 minutes plus questions. A 7-minute cut is at the end.

## What to show, and why it matters to this audience
Ranked by scientific weight first, then by how clearly it reads on screen.

| Rank | Capability | Why it is meaningful | Evidence |
|---|---|---|---|
| 1 | **Every result traces to the original report page.** Open the NTSB PDF at the cited page; check a quotation against it (Exact / Partial / Ambiguous / No match). | This is the property an investigator needs before trusting any tool. Integrity check by SHA-256 is separate from factual checking, and the UI says so. | Unified I: 2,153/2,153 single-page quotations exact, 4 page-crossing as expected ([#4 7655603791](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7655603791)) |
| 2 | **Hybrid search measurably beats meaning-only search.** | A controlled before/after on fixed questions, not a selected example. First-place hits 13 → 23 of 25 labelled questions. | Codex benchmark ([#3 7653738018](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7653738018)) |
| 3 | **Hierarchical index: every one of 1,699 reports organised as report → page/section → passage.** It brings up the related Probable Cause page that flat search left out. | This was the founder's original research objective (LlamaIndex hierarchy). Honest result: it adds access to evidence (extra cited page for 15/25 targets) but did **not** improve report ranking over hybrid. | Same Codex report |
| 4 | **Compare reports with honest denominators** (Observatory). "Not stated" is shown separately, never counted as zero; counts are not rates. | Speaks directly to safety analysts who know the trap of missing-data bias. | [#4 7653448011](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7653448011) |
| 5 | **Event timeline built only from printed text** (Reconstruction), with event time and report time kept separate and gaps shown. | No invented trajectories; 3 timelines checked by hand step by step. | [#4 7654556736](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7654556736) |
| 6 | **Map from official coordinates** (Atlas): 1,540 mapped, 159 listed with the reason they are not. | Shows coverage limits instead of hiding them. | [#4 7653900241](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7653900241) |
| 7 | **Documented discrepancies** inside reports (29 pairs) — *Unified II only* | Shows that the source documents themselves contain inconsistencies a researcher must review. | [#3 7656279321](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7656279321) |
| 8 | **Saved evidence and report export** (Black Box, Report builder) — export is *Unified II only* | Turns a search session into a citable, reviewable product with official text and researcher notes kept apart. | [#4 7660467953](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7660467953) |

**Deliberately left out:** AI-generated answers (not validated), cinematic/presentation mode (the founder wants a conventional website feel), Nexus graph unless asked (it is easy to misread shared characteristics as causes), keyboard shortcuts as the main way of driving the demo.

## Pre-show (start at 2:35 PM ET at the latest)
1. Laptop already rebooted, charger in, notifications off (Focus assist), other apps closed. Only **one** RITA server may run (8 GB RAM; about 830 MiB per server).
2. Double-click the chosen launcher in File Explorer and wait until RITA Pulse shows search, keywords and hierarchy **ready** (reported 21.7–24.4 s on a quiet machine; one 77 s start occurred under memory pressure). Allow 2 minutes.
3. Run one warm-up search (question A below) so the first live search is not the slowest.
4. Pre-open in Edge tabs: Home; the original PDF of `ntsb_103164.pdf` (question B report) as a backup tab.
5. Recording and stills folder open in a minimized Explorer window (see file 05).
6. Start screen sharing of the **Edge window only**, not the desktop, so local paths and other windows are not shown. Browser zoom 100–125%.

## Script (about 14 minutes)
Step labels use the plain names; Unified I names are in brackets because Round 4.5 renames are not in either build.

### 1 · Opening (1 min)
> "RITA is a research assistant for NTSB aviation accident reports. It holds 1,699 original NTSB report PDFs. It runs entirely on this laptop: no cloud service, no internet connection needed, and no cost per question. Today I'll show how it finds evidence, how every result leads back to the original report page, and what our testing found, including what does not work yet."

### 2 · The problem (45 s)
> "Investigators and researchers usually have two options: a keyword search that misses reports which use different words, or a general AI chatbot that writes a fluent answer you can't easily check. We wanted a third option: find the right report quickly, and always show the page it came from."

### 3 · Find a specific report (2 min) — [Research / Live search]
- Search method: **Hybrid** (the default; "Recommended").
- Type question B: *"Why did American Airlines flight 1005, a Boeing 737-800, strike a light pole while taxiing at Dallas Fort Worth?"*
> "The top result is NTSB report DCA21LA137. RITA shows the passage, the page, and a link to the original document. The number beside it is a ranking score, not a probability that it's correct."
- Click the original-PDF link and show page 1.
> "This is the actual NTSB PDF, not a copy we retyped. RITA checks the file's digital fingerprint, its SHA-256 hash, against the archive. That tells us the file is unchanged. It does not tell us the report is right; that remains the investigators' finding."

### 4 · Hierarchical index (2 min) — same question, method **Hierarchical**
- Switch the method to Hierarchical and search again. Open the result's related page.
> "Behind this mode, every report is organised like a book: report, then page and section, then passage. When a passage matches, RITA can climb to its report and look across the report's other pages for the most relevant one. Here it brings up page 2, where the NTSB states the probable cause: the captain's decision to adjust his flight instruments while taxiing."
> "We measured this carefully. It gave researchers an extra directly cited page for 15 of 25 test reports. It did **not** rank reports better than hybrid search, so hybrid stays the default and the hierarchy is an inspection tool."
- **Rehearse this step on Sunday.** Codex reported that hierarchy reached the page-2 finding for B ([#3 7653738018](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7653738018)). If the related page shown on the chosen build is not page 2, say "RITA found the report; I'll open the Probable Cause page directly" and open p.2 from the PDF tab. Never claim RITA selected a page it did not.

### 5 · Exact identifiers (1 min) — method **Hybrid**
- Type `ERA21LA098`.
> "Investigators often know the case number. Meaning-based search alone is weak at exact codes; the keyword half of hybrid search finds it immediately and puts the exact match first."
- Open the result: Cessna 421B, fuel exhaustion; read the probable cause from page 1: the pilot's inadequate preflight fuel planning, leading to total loss of engine power from fuel exhaustion and a forced landing.

### 6 · Check and save evidence (2 min) — [Black Box]
- On the ERA21LA098 probable-cause sentence (Compare reports or the search result), choose **Save to Black Box**, pick a demo workspace, then **Verify**.
> "Before anything is saved, RITA re-opens the original page and checks the quotation word for word. This one is an Exact match on page 1. Notes I write go in a separate field and are always labelled as my interpretation, never as an NTSB finding."
- Use a **demo workspace created on Sunday** with synthetic or public content only. Never open a real research workspace on a shared screen.

### 7 · Explore across reports (3 min) — [Observatory] → [Reconstruction] → [Atlas]
- **Compare reports:** filter, for example, phase of flight = Taxi or Final reports only. Point to a "Not stated" bucket and the coverage panel.
> "Notice 'Not stated'. If a report doesn't record a field, RITA counts it as unknown, not as zero, and the counts are numbers of reports, not accident rates, because we have no flight-hours denominator."
- **Event timeline:** open CEN19FA323 (a hand-checked case).
> "Every step on this timeline is a sentence printed in the report, linked to its page. Event time and report publication time are kept apart. Where the report gives no time, RITA shows a gap; it doesn't guess."
- **Map:** show the map, then the unmapped list.
> "1,540 reports are placed using coordinates printed in the reports themselves. 159 are not mapped, and each one lists why."

### 8 · Unified II only (1.5 min) — [Check discrepancies] and [Reports]
- Open **Check discrepancies**, search `ntsb_100307`.
> "Reports sometimes disagree with themselves. Here page 1 says 19:50 local and page 3 says about 1940 central daylight time. RITA flags it for a person to review; it doesn't decide which is right."
- Open **Reports**, select the demo workspace, preview the export.
> "A researcher can turn saved evidence into a report: each quotation carries its case number, page, file fingerprint and verification state, and official text is visually separate from the researcher's notes."
- On Unified I, skip this step and say one sentence: "The next build adds a discrepancy review list and report export."

### 9 · What testing found (1.5 min)
> "Three findings matter most.
> First, combining keyword and meaning search raised first-place hits on our labelled questions from 13 to 23 out of 25.
> Second, the hierarchy gives better access to supporting pages but didn't improve ranking, so we report it as an evidence tool, not an accuracy gain.
> Third, we tested RITA's original AI-written answers against the reports, claim by claim. None of six were acceptable, and one stated a cause the NTSB did not find. So today RITA shows evidence, not generated answers."

### 10 · Limitations and next steps (1 min)
> "This is a research prototype. Our accuracy figures come from 25 labelled questions, not a large independent evaluation. RITA always returns its nearest matches, even for questions the reports can't answer, so a person still judges relevance. It hasn't been security-accredited or tested with any non-public data. Next: a larger human-judged benchmark, a reliable 'no evidence found' signal, and only then a carefully tested return of AI-written summaries with every claim linked to its page."

### 11 · Close (15 s)
> "RITA recovered and verified 1,699 reports, finds the right report quickly, and never asks you to trust it without showing the page. Thank you; I'm happy to take questions."

## 7-minute cut
Steps 1, 3, 4, 6, 9, 11. Mention the map and comparison in one sentence.

## Do not say
- "RITA is accurate" or any percentage beyond the stated 25-question benchmark.
- "Verified" about a fact. Say "the quotation matches the original page" or "the file is unchanged".
- "AI found the cause." The NTSB found the cause; RITA located the page.
- "It's secure" or "approved for government use." It is loopback-only and has passed limited local tests; no accreditation.
- Anything implying the founder's or the agents' work is endorsed by NTSB or the Air Force.
