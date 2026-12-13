# ZEUS | USAF UARC research prototype — December 2026

**Status:** Feature-complete final candidate, locally tested. Presenter acceptance and rehearsal are pending. Developed through UARC for a United States Air Force research audience, this is a research prototype, not a public or independently installable release.

## Local launch

The project is now named ZEUS. The verified local build still uses its historical folder and launcher names; those exact paths below are intentional until the local rebrand is tested.

On the configured project Windows workstation:

1. Open Documents → RITA.
2. Double-click `RITA Final.bat`.
3. Keep the console open. The browser opens when the service reports readiness; if needed, open `http://127.0.0.1:8776/`.
4. Stop normally with Ctrl+C before running a different candidate.

The root wrapper launches `candidates\unified-iii\Run RITA Research.bat` without moving the application or altering dependency paths. Post-cleanup startup was 68.9 seconds on the first run and 24.5 seconds on the second; allow time for model initialization.

## Components retained locally

| Component | Purpose |
| --- | --- |
| Unified III | Final integrated web application and derived retrieval stores |
| Original library | 1,699 immutable NTSB PDFs |
| Shared index and runtime | Six original index files, Python environment and cached MiniLM model |
| Private research | Workspace and session databases; browser-local drafts |
| Round 4.5 candidate | Immediate live fallback on port 18774 |
| Corrected original site and evidence demo | Protected independent presentation fallback |
| Presentation materials | `Presentation\START HERE.txt` |
| Recovery archive | Verified superseded builds and inventory; retained separately |

## Verification summary

Final integration: 22/22 approved refinements, 6/6 research journeys, 192/192 responsive layout checks, 68/68 report tests and 27/27 report HTTP tests. The final 12-query-per-mode warm medians were 179 ms semantic, 161 ms hybrid and 170 ms hierarchical. Post-cleanup checks verified 82/82 final manifest entries, 1,699/1,699 source PDFs and six original index files. All three retrieval modes and original document access were exercised on the final and immediate fallback builds. See [evaluation](EVALUATION.md) for limitations and measurement conditions.

The final application's 37 MB candidate size excludes the required shared runtime, indexes and document library. Total local logical storage after cleanup was approximately 3.26 GB; net reduction was 124.68 MB. Seventeen previous candidate trees remain recoverable from the verified local archive rather than loose directories.

## Source availability and distribution

The GitHub repository retains the original source snapshot and documentation. It does **not** yet contain the final Unified III implementation, a verified clean-machine installer or a public downloadable executable. Do not use the legacy source manual to launch the integrated application.

The next distribution milestone is a reviewed source snapshot, accurate dependency manifest, portable path configuration, representative tests and clean-machine reproduction instructions. Exclude private research, credentials, personal machine paths, model caches and recovery archives from any public distribution. Publication and licensing require separate review.

## Remaining acceptance checks

Physical offline operation, Windows Explorer launch by the presenter, screen-sharing readability, real print/export, representative human usability and the backup recording remain unverified. No operational Air Force approval or security accreditation is implied. See [presentation readiness](PRESENTATION.md).

## Evidence

[Final integration](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7661876391) · [Post-cleanup verification](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/1#issuecomment-7662306046) · [Approved fallback manifest](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/4#issuecomment-7661886142)
