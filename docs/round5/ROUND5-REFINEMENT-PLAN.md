# RITA Round 5: website refinement implementation plan

**Author:** Claude (planning only) · **Date:** 2026-12-12 · **Status:** proposal for founder and ChatGPT review

**Nothing in this document has been implemented.** No code, candidate folder, server or test was touched to write it. This plan is meant to start only after the founder accepts Codex's Round 4.5 simplification candidate, as the sequence in #3/#5 requires (Integration II, then Round 4.5, then Round 5, then Integration III, then final verification).

## 0. Summary

- **What is approved:** 22 refinements (IDs 1, 2 and 4–23), plus the separate founder direction to take the redundant **Present** button out of normal navigation. **Declined:** 3 (live clock). **Undecided:** 24 (reduced-motion toggle). The operating system's reduced-motion setting must still be honoured either way.
- **Overlap with Round 4.5:** 7 of the 22 items, plus the Present button, are already partly or wholly inside Codex's simplification contract: navigation, loading, empty states, breadcrumbs and page titles, the `/` shortcut, the version footer, and density/progressive disclosure. Round 5 should **verify and style** those, not rebuild them (section 3).
- **Recommended design direction:** a calm, conventional, professional site. That means consistent spacing, type and colour tokens, clear focus states, honest status labels and reusable report components. The four "presentation-style" effects (radar sweep, grid background, animated statistics, page transitions) go last. Each one runs in its most restrained form and can be dropped without loss (section 4, Batch D).
- **Lightweight build:** about 8 frontend files (one CSS file, one JS file, one SVG favicon, plus merge and test tools), no new dependencies, no external assets, no backend change for 19 of the 22 items. Proposed total added payload: **≤ 30 KB** uncompressed (section 5).
- **Accessibility:** WCAG 2.2 AA is the bar. Three approved items need specific care to pass it: the radar sweep (2.2.2 Pause, Stop, Hide), the `/` shortcut (2.1.4 Character Key Shortcuts) and quick preview (1.4.13 Content on Hover or Focus). See section 6.
- **Timing recommendation:** Round 5 is not needed for Monday's presentation. The protected Monday build and Sunday's offline rehearsal come first. If any Round 5 work happens before Monday, limit it to Batch A in an isolated candidate, never in the presentation build.

## 1. Sources

- Founder-approved polish backlog, Dec 12 (Issue #3 and #5 bodies: "Founder-approved website polish backlog").
- Founder UI direction on the Present button (same bodies: "Founder UI direction — deferred polish queue").
- Round 4.5 usability simplification directive and its acceptance proposal (#3/#5: "Founder directive — Round 4.5 usability simplification").
- Ownership updates (#5: "Founder decision — tea break and revised ownership", "Founder out-of-house parallel handoff").
- Integration I and II reports (#4) for the current structure: `index.html` built by merge scripts, namespaced module folders (`wave-a/`, `round2/`, `round3/`, `round4/`, `unified/`), the existing keyboard guard, and the existing layout matrix.
- Wave A report (#4) for the command center (Ctrl+K), cinema and Observatory data (`obs-1`), and the Round 3 report for the generic aircraft illustrations (`aircraft-1`).

**Not seen:** the Round 4.5 candidate itself. Codex has not yet posted a Round 4.5 handoff, so the overlap analysis below is against its *contract*. Section 3 says what to re-check once its report lands.

## 2. Inventory of approved refinements

| ID | Refinement (founder's condition, condensed) | Category | Backend? |
|---|---|---|---|
| 1 | Radar sweep: Home only, subtle CSS/SVG, decorative, never over controls | Atmosphere | No |
| 2 | Technical grid background: restrained, no contrast loss | Atmosphere | No |
| 4 | Animated statistics: real verified data; final values immediately available to assistive tech | Atmosphere | No (existing data) |
| 5 | Aircraft silhouettes: generic, labelled non-scale, **reuse CL07 work** | Content | No |
| 6 | Gold navigation indicator: active route, not colour alone | Shell | No |
| 7 | Hover effects: also keyboard focus; no layout shift | Shell | No |
| 8 | Page transitions: short, nonblocking fades; no delayed navigation | Atmosphere | No |
| 9 | Collapsible navigation: keep all routes, keyboard, responsive | Shell | No |
| 10 | Loading sequence: real backend status only; loading / ready / failed | Status | Existing Pulse/ready |
| 11 | `/` search shortcut: not in editable fields, dialogs or existing shortcuts | Shell | No |
| 12 | Back-to-top: long pages only; never over PDF or controls | Shell | No |
| 13 | Verified source indicators: real SHA-256 match; file integrity ≠ factual verification; honest unknown / unchecked / mismatch | Evidence | **Yes (small)** |
| 14 | Breadcrumbs: real route/report hierarchy, keyboard accessible | Shell | No |
| 15 | Recent research activity: optional, local only, clearable; **reuse session replay / Black Box storage** | Research | Existing sessions API |
| 16 | Report quick preview: verified metadata, missing/conflict/preliminary shown, no invented fields | Content | No (obs-1) |
| 17 | Reading progress: only real page/total; otherwise selected page or "unknown" | Evidence | Maybe (page totals) |
| 18 | Expandable report cards: progressive disclosure; source links and keyboard kept | Content | No |
| 19 | Favicon: local original lightweight SVG, aviation-inspired | Branding | No |
| 20 | Refined scrollbars: usable hit targets; scroll affordance kept | Shell | No |
| 21 | Edition signature: actual build version and branding, no release claim | Branding | Existing version |
| 22 | Compact / comfortable layouts: local preference if safe; readable at 150% and 1024×700 | Shell | No |
| 23 | Empty states: no matches / missing data / loading / error, with a next action; no fake results | Status | No |
| — | Remove the visible redundant **Present** button from normal navigation; keep the capability and the protected Monday build | Shell | No |
| 3 | Live local clock | **Declined: do not build** | — |
| 24 | Explicit reduced-motion toggle | **Undecided: do not build** without founder approval. OS `prefers-reduced-motion` remains mandatory. | — |

## 3. Overlap with Codex Round 4.5 (avoid duplicate engineering)

Round 4.5 owns *how features are found and operated*: the header and navigation, page titles, plain-language labels, start / loading / empty / error states, Help, the version in footer or Help, and moving Present out of primary navigation. Round 5 owns *how it looks and feels*, on top of whatever Round 4.5 ships.

| Item | What Round 4.5 already covers (contract) | Round 5 action | Duplicate risk |
|---|---|---|---|
| 9 Collapsible nav | Persistent conventional header: Home, Find reports, Explore findings, My research, Help | **Only if 4.5 has no narrow-width behaviour:** add a labelled "Menu" disclosure below the breakpoint. Otherwise style only. | High |
| 10 Loading sequence | "Clear start/empty/loading/error states (actual server state)" | Visual treatment of 4.5's states: spinner-free progress text, status region. No new phases. | High |
| 23 Empty states | Same clause | Shared visual component and wording review for views 4.5 left without a state | High |
| 14 Breadcrumbs | Meaningful page titles; Explore / My research hierarchy; deep links kept | Breadcrumb trail generated **from 4.5's route map**, so it can't drift | Medium |
| 11 `/` shortcut | "Preserve actual Ctrl+K and / keyboard paths and visible equivalent buttons" | **Audit only:** confirm `/` exists and obeys the guards. Build only if missing. | High |
| 21 Edition signature | "Retain actual version in footer/help" | Typography and placement only; value from the same source 4.5 uses | High |
| 22 Density | "Density and optional technical details only on demand" (progressive disclosure of *content*) | Compact/comfortable *spacing* switch. Agree with Codex that this is spacing only and doesn't hide 4.5's details. | Medium |
| Present button | "No prominent Present button … coordinate this once" | **Nothing**, if 4.5 moved it to secondary tools. Verify the classic and cinema modes still open from the command center and context actions. | High |
| 18 / 16 Cards and preview | 4.5 relabels actions ("Open original PDF", "Save evidence", …) | Build on 4.5's labels; don't rename again | Low |
| 15 Recent activity | 4.5 puts History/replay under My research | Home card **reads Codex's existing opt-in session history**; no new store | Medium |

**Overlaps inside Round 5 itself:** 16 (quick preview) and 18 (expandable cards) should be **one report-summary component**, used inline (expand) and from result lists (preview). 10 and 23 should share one status component. 6 and 9 share the nav styles.

**When Codex's Round 4.5 report arrives,** re-check these before starting:
1. Which header and nav markup and route map it uses.
2. Whether it already collapses the nav, renders breadcrumbs or adds a density setting.
3. Where the version string and the Present action now live.
4. Its list of states per view.

Any item 4.5 has already delivered drops to **verify only**.

## 4. Implementation plan, in priority order

Professional aesthetics first; presentation-style effects last and optional. Each batch is small and separately reversible, with screenshots before and after and its own regression gate (section 7). A batch that harms function, accessibility or performance is simplified or deferred and reported, not forced through.

### Batch 0: baseline capture (no changes)
- Snapshot the accepted Round 4.5 candidate: manifest, screenshots at the layout matrix (section 7.2) and the six 4.5 journeys. This becomes the "before" for every batch.
- Write down the CSS custom properties 4.5 already defines so Round 5 extends them rather than adding a second token set.

### Batch A: foundation (shell, tokens, focus). Highest value, lowest risk.
| ID | Method |
|---|---|
| 7 Hover + focus | One rule set: `:hover, :focus-visible` share the same treatment (background tint plus a 2 px outline or underline). Use only `outline`, `box-shadow`, `background-color` and `text-decoration`, never width, padding or `transform: scale`, so there is **no layout shift**. |
| 6 Gold nav indicator | Active link gets `aria-current="page"`, a 3 px gold underline **and** a bold weight, so it is never colour alone. Gold must reach 3:1 against the header background (1.4.11). |
| 20 Scrollbars | Standard `scrollbar-color` only (supported in current Edge/Chromium); keep `scrollbar-width: auto`. No `::-webkit-scrollbar` thinning, no hidden or overlay-only bars. |
| 19 Favicon | One original hand-written SVG (simple swept-wing or radar-ring mark, under 2 KB), `<link rel="icon" type="image/svg+xml">`. No raster set and no manifest needed for a local tool. |
| 21 Edition signature | Footer line such as "RITA · Unified build <manifest date> · local, offline". It is read from the existing version/config value, never typed by hand, and never says "release" or "v1.0". |
| 22 Compact / comfortable | `data-density` on `<html>` switches a few spacing tokens only. Default comfortable. The choice is kept in `localStorage['rita.density']` inside `try/catch`, so it falls back silently to comfortable. The control sits in Help or the footer, not the main nav. Compact keeps 24×24 px minimum targets and 1.4 line height. |
| 9 Collapsible nav | Only if 4.5 lacks it. A `<button aria-expanded aria-controls>` with the visible text "Menu", below a breakpoint chosen so the **full nav stays visible at the founder's 1333×830 (150%) screen**. It collapses only below roughly 900 CSS px. Escape closes and returns focus to the button. |

### Batch B: content and navigation components
| ID | Method |
|---|---|
| 18 + 16 Report summary | One component: a card showing ID, date, status (**Preliminary / Final / Unknown** as text), aircraft and location. "Show details" uses a `<button aria-expanded>` disclosure for more `obs-1` fields, **with "Not stated" for missing fields and the existing conflict flag**. The quick preview in result lists is the same panel opened by click or Enter, **not hover-only**; Escape closes it. "Open original PDF" and "Save evidence" stay visible on the collapsed card. |
| 14 Breadcrumbs | `<nav aria-label="Breadcrumb"><ol>…` generated from 4.5's route table, last item `aria-current="page"`. Report IDs come from the shared identity contract (case ID, else filename). |
| 23 + 10 Status component | One `r5-status` block with four distinct variants. **No matches:** suggest broadening the search or switching mode. **Missing data:** "Not stated in this report". **Loading:** text plus the real Pulse/readiness value. **Error:** what failed and how to retry. Rendered in a `role="status"` region (4.1.3). No percentages, no invented phases, no skeleton rows dressed up as results. |
| 12 Back-to-top | A real `<button>` that appears only after the page has scrolled past twice the viewport height. It is hidden while any `<dialog>` is open and never sits over a PDF frame. Bottom-right, outside content columns. It moves focus to the page `<h1>` as well as scrolling. |
| 11 `/` shortcut | Audit 4.5. If missing, add it to the **existing** keyboard guard: ignored when focus is in `input`, `textarea`, `select` or `[contenteditable]`, when a dialog is open, or when a modifier key is held; it never pre-empts Ctrl+K, cinema or Reconstruction keys. See section 6 for the 2.1.4 decision. |
| Present button | Verify 4.5 removed it from primary nav and that the classic and cinema modes remain reachable. No Round 5 change expected. |

### Batch C: evidence, integrity and research (Codex-owned backend pieces)
| ID | Method | Owner |
|---|---|---|
| 13 Source indicators | Four text-labelled states. **File matches recorded SHA-256 (checked HH:MM)**; **Not checked yet**; **Mismatch: do not cite**; **No recorded hash**. Hashing is **lazy, one file at a time, when a report is opened**, using Python `hashlib` (no dependency), cached in memory for the session. It runs in the same guarded GET namespace. The label always says *file integrity*, never "verified" alone. It sits beside, and is visually distinct from, the quote-check states (Exact / Partial / Ambiguous / Unverified). Bookmarks with no quote read **"Not checked: no quotation"**, per 4.5. | Codex: endpoint. Claude: badge UI. |
| 17 Reading progress | The original PDF opens in the browser's built-in viewer via `#page=N`, and the site **cannot read the viewer's current page**. So the indicator shows **"Opened at cited page N of M"**, where M is the stored page count, or **"page N (total unknown)"**. No scroll-based progress bar. | Codex if page totals need adding to existing derived data; Claude for the label |
| 15 Recent activity | Home card listing the last 5 entries of Codex's **existing opt-in session history** for the current workspace, with "Clear history" linking to the existing control. When recording is off it shows "History is off" with a link to turn it on. **No new storage, no free-text previews, no telemetry.** | Claude UI on Codex's existing read API; Codex only if a read endpoint is missing |
| 5 Aircraft silhouettes | **Reuse `aircraft-1` SVGs from CL07** (no new art) in the report summary card and Reconstruction header. Always captioned "Generic illustration, not to scale, not the accident aircraft"; `alt` text names the category. | Claude |

### Batch D: atmosphere (restrained, optional, droppable)
These were approved before the founder's "conventional professional website, not PowerPoint/Prezi" directive. That directive tells Round 5 to *re-evaluate conflicting effects*. The proposal is each effect in its quietest form, built last, and dropped if any gate fails.

| ID | Restrained form |
|---|---|
| 2 Grid | A static CSS `linear-gradient` grid at very low opacity, **Home hero only** (not reading pages). Contrast is measured at the grid's darkest line under body text. Removed in print and in `forced-colors` mode. |
| 1 Radar sweep | A small SVG emblem in the Home hero, behind nothing interactive, `aria-hidden="true"`. **Runs 2 sweeps (about 4 s) and stops on a static frame**, which satisfies WCAG 2.2.2 without the undecided toggle. No animation under `prefers-reduced-motion`. CSS only, `transform: rotate` (compositor-only). |
| 4 Statistics | The real numbers (for example 1,699 reports, 824 final) are **in the DOM text from the first paint**. An optional one-time count-up of at most 600 ms is drawn on an `aria-hidden` duplicate, so screen readers, copy and screenshots always see the true value. Skipped under reduced motion. Every figure links to the view it counts. |
| 8 Page transitions | A 120 ms opacity fade-in on the newly shown view only. Navigation, focus move and content are **never delayed**; there is no fade-out. Not applied under reduced motion. The route tests ("exactly one view visible") must still pass. |

### Effort and ownership (estimate, not quota)
Approximate effort points: Batch A 9, Batch B 12, Batch C 8 (Codex about 4), Batch D 5, verification 6, for about 40 in total. That is roughly Claude 85% and Codex 15% for this round, which fits "Claude owns shell/visual polish; Codex owns backend-dependent status/integrity/history/page-tracking". It also offsets Codex's larger Round 4.5 share, so the cumulative 55/45 estimate is kept.

## 5. Lightweight implementation rules

1. **Separate candidate:** `candidates/round5-claude`, copied from the *accepted* Round 4.5 snapshot (never from `unified-ii` or Codex's working folder). Use its own free loopback port; check that it is free first. Codex's backend pieces go in its own `candidates/round5-codex`. Integration III happens later, as one deliberate pass.
2. **New files only, where possible:** `site/assets/round5/polish.css`, `site/assets/round5/polish.js`, `site/assets/round5/favicon.svg`, plus `tools/merge_round5.py` (idempotent, reproducible `index.html` edits, the same pattern as `merge_index.py` and `merge_round4.py`) and `tests/round5_check.py`.
3. **Budget:** polish.css ≤ 15 KB, polish.js ≤ 10 KB, favicon ≤ 2 KB, all uncompressed. No web fonts (system font stack), no images except inline SVG and the reused CL07 SVGs, no external URLs (the existing smoke test already checks this).
4. **No dependencies, no frameworks, no build step.** Plain CSS custom properties and vanilla JS. Namespaced `r5-` classes and `data-r5-*` attributes. No global keyboard listeners outside the existing guard.
5. **Motion:** `opacity` and `transform` only. No perpetual `requestAnimationFrame` loops. Everything nonessential sits inside `@media (prefers-reduced-motion: no-preference)`, so reduced motion is the default code path.
6. **Windows specifics:** `@media (forced-colors: active)` keeps focus outlines, the nav indicator and badges visible (Windows contrast themes in Edge). Print CSS hides decorative layers and keeps source links legible.
7. **No backend change** for Batches A, B and D. Batch C endpoints, if any, are read-only GETs in Codex's module, behind the existing Host and loopback checks. No writes, no change to the notebook or session schema.
8. **Untouchable:** the protected Monday build, the original RITA, `unified-ii`, Codex's Round 4.5 folder, private research databases, the six index files and the original PDFs.

## 6. Accessibility requirements (WCAG 2.2 AA)

| Requirement | Applies to | Pass condition |
|---|---|---|
| 1.4.3 / 1.4.11 Contrast | All; especially 2 (grid), 6 (gold) | Text ≥ 4.5:1 (large ≥ 3:1); focus ring, active indicator and badge borders ≥ 3:1, measured over the grid where it applies |
| 1.4.1 Use of colour | 6, 13, status states | Every state also has text or weight or shape |
| 2.4.7 / 2.4.11 Focus visible, not obscured | 7, 12, sticky header | A visible ring on every control; the sticky header and back-to-top never cover the focused element (`scroll-padding-top`) |
| 2.5.8 Target size (minimum) | 20, 22 compact, 12 | Targets ≥ 24×24 CSS px in both densities |
| 2.2.2 Pause, Stop, Hide | 1, 4, 8 | No automatic motion longer than 5 s (radar stops after about 4 s) |
| 2.3.3 / `prefers-reduced-motion` | 1, 4, 8, cinema | Nonessential motion off under the OS setting; this is mandatory whatever is decided on item 24 |
| 2.1.1 / 2.1.2 Keyboard, no trap | 9, 16, 18, 12 | All operable by keyboard; Escape closes menus and previews and returns focus |
| 2.1.4 Character key shortcuts | 11 | A single-key `/` needs to be **able to be turned off or remapped**, or active only on focus. **Founder decision needed** (section 8). Until decided, `/` works only outside editable fields and dialogs, and the visible Search button is always equivalent. |
| 1.4.13 Content on hover or focus | 16 | Preview opens on click or Enter (not hover-only), is dismissible with Escape, and stays while pointed at |
| 1.4.10 Reflow / 1.4.4 Resize | All | No horizontal overflow at 1024×700, 683×467 (150%) and 640×400; text readable at 200% |
| 2.4.8 / 1.3.1 Structure | 14, 21 | Breadcrumb `nav` with label, `ol`, `aria-current`; a single `h1` per view |
| 4.1.3 Status messages | 10, 23, 13 | Loading, empty and error states and integrity results are announced through `role="status"` |
| 1.1.1 Text alternatives | 5, 1, 19 | Silhouettes have category alt text plus the visible "not to scale" caption; the radar is `aria-hidden` |

References: https://www.w3.org/TR/WCAG22/ and the Understanding pages for each criterion (https://www.w3.org/WAI/WCAG22/Understanding/).

## 7. Acceptance tests

### 7.1 Per item (pass = all bullets)
| ID | Test |
|---|---|
| 1 | Hero emblem animates ≤ 5 s then rests; with reduced motion forced it renders static at 0 ms; it never sits above a focusable element (hit-test at the emblem's bounding box). |
| 2 | Contrast of body text measured over the grid is ≥ 4.5:1; the grid is absent in print and in forced-colors. |
| 4 | Each statistic's DOM text equals the value computed from the data file before any animation frame; the count-up node is `aria-hidden`; with reduced motion it is not animated. |
| 5 | Only `aircraft-1` assets are used (hash match to CL07); every instance has the caption and alt text; no silhouette on reports whose category is unmapped. |
| 6 | Exactly one nav link has `aria-current="page"` per route; the indicator is visible in forced-colors; contrast ≥ 3:1. |
| 7 | Hovering or focusing every nav, button and card control changes no element's bounding box (layout-shift check = 0). |
| 8 | On each of the route transitions, the target view is visible and focused in the same task (no `setTimeout` delay); with reduced motion there is no transition. |
| 9 | All routes are reachable from the collapsed menu by keyboard; Escape closes; the full nav is visible at 1333×830. |
| 10 | Real states only: stop or unreachable server shows Failed; starting shows Loading with real Pulse readiness; ready shows Ready. No percentage appears. |
| 11 | `/` focuses search from the page body; typing `/` in every input, textarea and dialog inserts the character; Ctrl+K, cinema and Reconstruction keys are unaffected. |
| 12 | Hidden on short pages; shown after 2 viewport heights; hidden when a dialog is open; never overlaps a PDF frame; focus lands on `h1`. |
| 13 | A known-good PDF shows the match state; a synthetic altered copy (in a temporary test folder, never the library) shows Mismatch; an unopened report shows Not checked; the wording never says "verified" without "file"; quote states are unchanged. |
| 14 | The trail matches the route for every 4.5 route and a deep link to a report; back and forward keep the trail in sync. |
| 15 | With recording off it shows "History is off"; on, it lists only this workspace's entries; Clear removes them from the card and storage; no other workspace leaks; no network beyond loopback. |
| 16 / 18 | For a preliminary report, a final report, a report with missing fields and a conflict case: fields equal `obs-1` exactly; missing shows "Not stated"; Escape closes; the PDF link resolves to the right page. |
| 17 | The label shows the cited page and stored total, or "total unknown"; no element listens to scroll for progress. |
| 19 | Favicon is served from loopback, ≤ 2 KB, and renders in Edge's tab. |
| 20 | Scrollbars are visible at rest in Edge on Windows; no `::-webkit-scrollbar` overrides. |
| 21 | Footer text equals the build's real version value; the strings "release" and "v1.0" do not appear. |
| 22 | Toggle persists across reload; with `localStorage` blocked it falls back without error; both densities pass layout and target-size checks. |
| 23 | Each view reaches each of its applicable states with a forced condition (nonsense query, report with missing field, server stopped); each shows a next action. |
| Present | Not in primary nav; the classic and cinema modes open from the command center; the protected Monday build manifest is unchanged. |

### 7.2 Regression gate (run per batch, sequentially, never while Codex is running heavy work)
- **Existing suites, unchanged results:** Claude smoke `--server` 61/61, `report_test.py` 68/68, `report_http.py` 27/27, Codex `smoke.py` two-start PASS, 24-question V3 parity 24/24. The 37×3 benchmark is needed only if a Batch C endpoint touches the search process.
- **Preservation:** the six index hashes, 1,699 PDF SHA-256 values, Round 4.5 and `unified-ii` manifests, the protected Monday build manifest, no `private/` copied.
- **Layout matrix:** 1440×900, 1333×830 (founder 150%), 1024×700, 683×467, 640×400. 0 px horizontal overflow on every view, header behaviour recorded.
- **Modes:** reduced motion forced, forced-colors, print preview of a report page.
- **Usability:** the six Round 4.5 journeys repeated from a clean launch, mouse-only and keyboard-only, with actions, time and errors recorded against Batch 0.
- **Network and console:** requests to 127.0.0.1 only; 0 JS errors.
- **Performance:** startup and warm search within the noise of Batch 0 (the frontend should add none); added CSS+JS ≤ 30 KB; a radar or fade frame costs no layout (checked in the Performance panel).
- **Not run is reported as NOT RUN:** screen reader, projector, Explorer double-click and physical offline run stay founder checks.

## 8. Open decisions for the founder

1. **`/` shortcut and WCAG 2.1.4.** Option A: add a small "Keyboard shortcuts on/off" switch in Help, separate from item 24. Option B: keep `/` without a switch and accept a known Level A gap, documented. **Recommendation: A.**
2. **Atmosphere items (1, 2, 4, 8).** Confirm the restrained forms in Batch D, or defer them until after Monday's audience feedback.
3. **Item 24** (reduced-motion toggle) remains undecided; nothing in this plan depends on it.
4. **Timing.** Confirm Round 5 starts after founder acceptance of Round 4.5 and after the Monday presentation, unless the founder chooses Batch A earlier in an isolated candidate.

## 9. Rollback

Every batch is additive. To undo a batch, re-run `merge_round5.py --revert <batch>`, or restore the batch's `index.html` from the Batch 0 manifest and remove the `round5/` files for that batch. No data, schema or index changes are involved. Batch C's integrity cache is in memory only. Research databases are never touched, so the rollback needs no data step.
