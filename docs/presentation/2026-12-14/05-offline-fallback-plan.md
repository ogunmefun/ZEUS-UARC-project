# 05 · Offline and fallback plan

**Principle (P0, #1):** RITA must demonstrably work on Monday; if a candidate fails an essential gate, present the verified baseline. No feature changes on Monday.

**Screen-share note:** sharing the screen needs the network, so Monday will not literally be offline. RITA itself needs no network; prove that on **Sunday** with Wi-Fi off, record it, and say on Monday: "We verified it runs with the network disconnected."

## Sunday rehearsal checklist (founder at the laptop)
Do these on the **build chosen for Monday**, then repeat items 1–4 on the approved Monday build. One RITA server at a time.

| # | Check | Pass condition | Record |
|---|---|---|---|
| 0 | Unified II only: check `candidates\unified-ii` against `backups\unified-ii-manifest-2026-12-12.sha256` | 95/95 match | result |
| 1 | Reboot; close all other RITA servers; Wi-Fi **and** Ethernet off | — | time |
| 2 | Double-click the launcher in **File Explorer** | Browser opens after Pulse shows ready, within 60 s | seconds to ready |
| 3 | Run script steps 3–8 (file 01) with the network off | Each result and PDF page appears; no error | pass/fail per step |
| 4 | Ctrl+C in the console; relaunch once | Ready again; demo workspace still there | pass/fail |
| 5 | Network on; start a test screen share (Teams/Zoom/Meet) of the Edge window to a second device | Text readable on the receiving side; RITA still responsive with the meeting app running | pass/fail, free RAM if visible |
| 6 | **Record** the full script with the network off (Win+Alt+R, Xbox Game Bar, or the meeting app's recorder), with a title card "Recorded Dec 13 rehearsal" | Recording plays back with the network off | file name |
| 7 | Take stills of each step (Win+Shift+S) | One image per script step | folder |
| 8 | Copy recording and stills to a USB drive and to a second folder | Both play/open | — |

Post PASS/FAIL for items 0–8 on #4 or #3. Anything not run stays "NOT RUN" in the presentation.

**Demo workspace.** Create it on Sunday with one or two saved items (e.g. the ERA21LA098 probable cause). Do not use or show a real research workspace. Follow the documented rollback rule: back up while the server runs, never copy over a live database.

## Monday preflight (2:30–2:50 PM ET)
1. Laptop on charger; notifications off; close every app except Edge, the meeting app and Explorer.
2. Launch the chosen build at **2:35 PM** at the latest; wait for Pulse ready; run the warm-up search.
3. Open the recording and stills folder in a minimized Explorer window; keep the approved build's launcher visible in Explorer.
4. Share **the Edge window**, not the whole desktop.
5. No updates, no new installs, no file changes.

## Fallback tiers
| Tier | When | Action | What to say |
|---|---|---|---|
| **A · Live, chosen build** | Default | Run the script | — |
| **B · Skip a step** | One feature errors or stalls > 15 s, search still works | Move to the next step | "I'll skip that view in the interest of time." |
| **C · Approved Monday build** | Chosen build won't reach ready by 2:55 PM, or search fails twice | Ctrl+C the chosen build; double-click `Run Evidence Demo.bat`; demo questions A and B with original PDF pages | "I'll use the stable evidence build; it shows the same retrieval on our two verified questions." |
| **D · Recording** | Tier C fails or the laptop is too slow | Share the recording | "This is our recorded rehearsal from Sunday, clearly labelled." |
| **E · Stills** | Video won't play or share | Share stills in order | Same |
| **F · Documents** | Laptop or sharing fails entirely | Present from file 03 and file 02 on any device; open an NTSB PDF directly | "Let me walk through the findings and the method." |

**Hard rules:** never restart Windows during the session; never run two RITA servers at once; never edit files live; never present a recording or still as live.

## Known risks and mitigations
| Risk | Reported evidence | Mitigation |
|---|---|---|
| Slow start under memory pressure | 77 s start with a second server running (Claude, Integration II) | One server; launch at 2:35 |
| First search slower than later ones | Cold vs warm measured throughout | Warm-up search |
| Hierarchy related page differs from rehearsal | Related page is computed, may be peripheral (Codex) | Rehearse step 4; fall back to opening p.2 directly and say so |
| Meeting app + RITA exceed RAM | 8 GB laptop; ≈ 830 MiB per server | Close other apps; item 5 of rehearsal |
| Exposing local paths or real notes on screen | Screenshots kept local by policy | Share Edge window only; demo workspace only |
| Command menu or keyboard shortcut fails | Not needed for the script | Use visible buttons and links only |
