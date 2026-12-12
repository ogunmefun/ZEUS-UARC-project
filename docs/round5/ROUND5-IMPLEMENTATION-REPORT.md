# RITA Round 5: website refinements, implementation report (Claude, 2026-12-12)

**Status:** an isolated candidate is built and checked in a browser. It has no merge and no promotion. It awaits founder review.

- **Folder:** `Documents\RITA\candidates\round5-claude`
- **Launcher:** `Run RITA Research.bat`, at **http://127.0.0.1:8775**
- **Base:** a copy of Codex's Round 4.5 candidate `round45-codex`. All 61 entries of its `review.sha256` verified after the copy. `private/` and `proof/` were not copied.
- **Manifest:** `backups\round5-claude-manifest-2026-12-12.sha256`. It lists 81 files and has SHA-256 `ebe4228f…0fff7b`. The candidate is 37 MB.
- **Codex's files:** `round45-codex` is untouched, and its manifest still verifies after this work. No other candidate was opened for writing.
- **Plan followed:** [ROUND5-REFINEMENT-PLAN.md](ROUND5-REFINEMENT-PLAN.md). Ownership follows the #3/#5 reconciliation: Claude owns the frontend CSS, components and atmosphere; Codex owns the backend pieces (13, 15 and 17).

## What changed, exactly
Compared with `round45-codex`, `diff -rq` shows only the following:
- **New folder** `site/assets/round5/`, holding three files:
  - `polish.css`: 8.5 KB.
  - `polish.js`: 9.8 KB.
  - `favicon.svg`: 0.5 KB as written. The laptop copy is 8.3 KB because the file transfer added a C2PA content-credentials `<metadata>` block. I left that block in place.
- **`site/index.html`:** 5 edits, made by `tools/merge_round5.py`:
  1. the favicon link;
  2. the Round 5 CSS and JS, loaded after `research.js`;
  3. the footer edition line;
  4. the Help version line;
  5. a new **Display and keyboard** section in Help.

  The script is idempotent. `--revert` restores the Round 4.5 file byte for byte (tested).
- **`server.py`:** the port changed from 18774 to 8775. Nothing else changed.
- **`Run RITA Research.bat`:** only the window title and the port text changed.
- **Also added:** `tests/round5/` (the browser checks), `tools/merge_round5.py` and `README-round5.md`.

**Not changed:**
- every backend module, store, data file, the notebook and session schemas, retrieval and ranking, and all Codex and earlier JS and CSS files;
- the six index files and the PDFs. They were never opened for writing.

Copies of the three source files, the merge script and the test are in [`source/`](source/), [`merge_round5.py`](merge_round5.py) and [`r5test.js`](r5test.js) for review.

## Status of each approved item
| ID | Refinement | Result |
|---|---|---|
| 1 | Radar sweep | **Done.** A faint gold wedge is added to the existing decorative Home SVG (`aria-hidden`, `pointer-events:none`). It makes two sweeps of 2.2 s each, then rests. With reduced motion it is static. |
| 2 | Technical grid | **Verified; already present in 4.5.** It is a static CSS grid on the hero and page headers. Round 5 calms it slightly on reading pages and hides it in Windows contrast themes and print. |
| 4 | Statistics | **Done.** A Home strip shows 1,699 reports, 824 final, 868 preliminary, 1,540 mapped events and 2016–2022. Each value is computed at load from `reports.js` and `atlas.js`. Screen readers get the real number from the first paint. The 600 ms count-up affects only the visible digits and is skipped under reduced motion. The strip carries the note "not accident rates". |
| 5 | Aircraft silhouettes | **Done, by reuse.** The CL07 `RITA_AIRCRAFT.figure()` with its existing SVGs and captions ("Generic illustration · not to scale · not the accident aircraft") now appears in the library report card, inside a closed "Aircraft type" disclosure. No new art. |
| 6 | Gold navigation indicator | **Done.** The current link gets a 3 px gold bar plus a lighter gold text colour. It is drawn as a box-shadow, so nothing moves between routes. In Windows contrast themes it falls back to a thick underline. |
| 7 | Hover effects | **Done.** Hover and keyboard focus share one treatment: colour, border and an inset bar. There are no size or transform changes. |
| 8 | Page transitions | **Done.** A 140 ms fade-in from 40% opacity applies to the view being shown, in CSS only. Navigation and focus are never delayed. There is none under reduced motion. |
| 9 | Collapsible navigation | **Done for narrow windows only (≤ 600 px).** A text "Menu" button with `aria-expanded` appears. Escape closes the menu and returns focus, and so does following a link. At 640×400, 683×467 (150%) and wider, the full Round 4.5 navigation is unchanged. |
| 10 | Loading sequence | **Verified in 4.5** (its Home status reads the real Pulse state). Round 5 adds only a status dot (ready, loading, failed; the failed dot is square) beside the same text. No percentages or phases. |
| 11 | `/` shortcut | **Verified in 4.5.** It opens All tools and is ignored in fields and dialogs. For WCAG 2.1.4, Help now has a switch, **"Let the / key open All tools"**, which is on by default, so behaviour is unchanged. Ctrl+K always works. |
| 12 | Back to top | **Done.** It appears after two screen heights, moves focus to the page heading, and is hidden while a dialog or presentation is open. |
| 13 | Verified source indicators | **Not done (Codex-owned backend).** No file-integrity badge was added. Existing quote-check states are unchanged. |
| 14 | Breadcrumbs | **Done.** They follow the same route groups 4.5 uses for its active link, for example *Home › Explore findings › Event map › CEN19FA323* on a deep link. |
| 15 | Recent research activity | **Not done (Codex-owned).** The existing opt-in search history is unchanged. |
| 16 / 18 | Quick preview / expandable report cards | **Partial.** The library report card gains a "Preliminary · findings may change" badge and the expandable aircraft section. In-list previews in Find reports and Compare reports were **not** built, because they would mean editing the 4.5 result renderers (`search.js`, `observatory.js`). Round 5 leaves those to a coordinated pass. |
| 17 | Reading progress | **Not done (Codex-owned).** |
| 19 | Favicon | **Done.** An original SVG mark: radar rings, a sweep and a swept-wing silhouette. |
| 20 | Scrollbars | **Done.** Standard `scrollbar-color` only; the width and hit target are unchanged. |
| 21 | Edition signature | **Done.** The footer and Help read "Round 5 review candidate · built on Round 4.5 · Dec 12, 2026". No release claim. |
| 22 | Compact / comfortable | **Done.** A Help setting changes spacing only and is kept in this browser (`localStorage`, which fails safe). Targets stay ≥ 24 px. |
| 23 | Empty states | **Verified in 4.5.** Its messages are kept, with one consistent style. |
| — | Present button | **Verified.** It is not in the navigation; it is in Help and still opens the classic presentation. |
| 3 / 24 | Clock / reduced-motion toggle | Not built (declined / undecided). The system reduced-motion setting is honoured. |

**Also fixed:** a pre-existing 7 px horizontal overflow on *Related reports* at 640×400, which is also present in Round 4.5. It is a CSS-only fix: the single column may shrink.

## Tests
I ran them in a cloud browser (Chromium, Playwright) against a copy of the site, served with a mock `/api/status` that reports ready. This kept memory-heavy work off the 8 GB laptop while Codex works. Full log: [r5test.log](r5test.log).

**Result: 57 of 57 Round 5 checks pass.** The one line marked FAIL is the Round 4.5 *before* baseline: its Nexus overflow at 640×400 is the bug that Round 5 fixes.

| Area | Result |
|---|---|
| Layout | 14 routes × 6 viewports (1440×900, 1333×830, 1024×700, 683×467, 640×400, 390×800): **0 px horizontal overflow** after Round 5, and exactly one view per route (84/84). |
| Errors and network | No JavaScript errors. Requests go to 127.0.0.1 only. |
| Radar | 2.2 s × 2, so ≤ 5 s. Decorative and never takes input. Off under reduced motion. |
| Statistics | Screen-reader values equal the values computed from the data; the visible digits settle on the same numbers. |
| Navigation and breadcrumbs | One current link with the gold bar on 8 routes. Breadcrumbs are correct, including a report deep link. Focus still moves to the page heading, as in 4.5. |
| Hover and focus | No layout shift on 5 control types. The focus ring is 3 px solid. |
| `/` shortcut | Opens All tools by default and types normally in fields. With the switch off it is ignored, and Ctrl+K still works. |
| Density | Compact survives a reload. All targets stay ≥ 24×24 px. |
| Back to top | Hidden at the top; shown after 2 screens; returns to the top with focus on the heading; hidden while a dialog is open. |
| Library card | The preliminary badge shows. The CL07 illustration and its honest alt text appear. The PDF link and the 4.5 related tools are kept. |
| Other checks | The classic presentation still opens from Help. The favicon is served locally. The edition line makes no release claim. |
| Accessibility modes | Reduced motion: no radar, fade or count-up. Windows forced colours: the active link is still marked. Menu at 390 px opens and closes as described. |

Contrast, measured as WCAG ratios:

| Pair | Ratio |
|---|---|
| Gold bar on the header | 8.1:1 |
| Current link text | 13.0:1 |
| Breadcrumb links | 11.7:1 |
| Statistics labels | 11.9:1 |
| Preliminary badge | 5.2:1 |
| Aircraft summary | 8.6:1 |
| Scrollbar thumb on track | 3.6:1 |

Added payload: about 19 KB uncompressed, against the 30 KB budget, plus the favicon metadata noted above.

## Not run (and why)
- **The real server on the laptop:** not started, to avoid a second ~830 MB process while Codex is engineering. As a result:
  - backend suites were not re-run: smoke 61/61, report 68/68 and 27/27, Codex two-start, and 111/111 parity;
  - none of them was affected, because the only backend change is the port number;
  - the 6 task journeys were not repeated against the real backend.
- **Founder-only checks:** Explorer double-click, physical offline run, screen reader, projector, real print dialog and a human usability check.
- **Screenshots:** the "Error response" box in the library-card screenshots is the PDF frame. The cloud test server has no PDFs; on the laptop the original PDF loads there.
- **WCAG:** no formal audit. The checks above cover the listed criteria only.

## Screenshots (cloud browser, public NTSB data only)
- **Home, before → after (1440):** [before](screenshots/home-1440-before.png) → [after](screenshots/home-1440-after.png)
- **Explore at the founder's 1333×830:** [after](screenshots/explore-1333-after.png)
- **Compare reports at 1024×700:** [after](screenshots/observatory-1024-after.png)
- **Library card, preliminary report with the aircraft illustration:** [1440](screenshots/library-card-preliminary-1440.png) · [683 (150%)](screenshots/research-683-after.png)
- **Help, display and keyboard settings:** [settings](screenshots/help-display-keyboard-1440.png)
- **Narrow-window menu:** [390 px](screenshots/menu-390.png)
- **Accessibility modes:** [reduced motion](screenshots/home-reduced-motion-1440.png) · [Windows forced colours](screenshots/explore-forced-colors-1440.png)

## Rollback
1. Stop the server with Ctrl+C.
2. If research was saved in this candidate, use **Back up all** and copy its whole `private/` folder elsewhere.
3. Return to `round45-codex` (18774), which is unchanged.

Alternatively, revert in place with `python tools\merge_round5.py site\index.html --revert` and delete `site\assets\round5`. There are no data or schema changes to undo.

## Suggested next steps (founder decides)
1. Try the candidate: Home, then Find reports, then Help › Display and keyboard. Compare it with 4.5.
2. Codex: items 13 (integrity badge), 15 (recent activity) and 17 (cited page of total), against a small shared contract.
3. Run Round 5 tests on the laptop sequentially, once Codex's runs have stopped.
4. Integration III, only on explicit direction.
