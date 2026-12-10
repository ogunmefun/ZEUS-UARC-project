# RITA low-storage deployment decision (presentation sprint)

## Facts verified from GitHub release metadata
- October 31 full backup: six archive parts total 5,839,757,053 bytes (~5.84 GB decimal). Restoring with the existing script also creates a joined ZIP of the same size, before extraction. Keeping both requires ~11.68 GB plus extracted content and dependencies.
- November 1 supplemental RITA-index-storage.zip: 63,641,281 bytes (~63.64 MB compressed); backup README states it contains 2,116 files, including documents and indexes. Uncompressed size and compatibility not yet verified.
- Claude's archive inspection (#4) reports 117,017,595 bytes unpacked, 2,116 entries, extracted text and saved index but **no original PDFs**; 1,699 PDFs are reported in the full portable package. The supplemental alone cannot verify PDF pages. Original embedding weights/cache and Ollama runtime/model are outside the backups per Claude. Verify independently on target hardware.
- Full restoration was estimated by Claude at ~19.2 GB including split parts, joined ZIP and extracted content. Free-space reports conflict; remeasure. Do not run full restoration by default.
- Browsable source is small; a source checkout is not a working environment. Dependencies, model cache and actual dataset/index may still take multiple GB.
- Existing API is loopback-only, permissive CORS, no authentication, and exposes runtime paths/diagnostics. Do not expose directly to the Internet.
- The full packaging rebuild script force-stops portable processes and removes build/distribution directories; never run it against the original installation.

## Preferred order of decisions
1. Find an existing known-good installation or an authorized RITA-team machine; preserve it unchanged. Use remote desktop or private access if available, with owner permission.
2. If absent, evaluate a lean isolated recovery using source + supplemental archive, existing compatible environment/model cache, and the prebuilt index. Do NOT assume this works until validated. Do not download the entire archive unless essential and adequate space is confirmed (or use separate authorized storage).
3. If laptop resources are inadequate, evaluate private remote compute with a browser or encrypted tunnel. Keep service private, authenticate access, restrict network exposure and diagnostics, get approval before moving any corpus/index or using cloud inference. Use synthetic public fixtures until approval.
4. Do not replace Ollama or change the model, embedding model, retrieval index or dependency versions solely to move to the cloud. Compare against the verified baseline. Cloud model APIs transmit retrieved text; explicit permission required. No public deployment; budget is strictly zero. No paid services, API inference, billing-enabled trials or purchases.
5. The demo must include a verified live baseline and a clearly labeled backup recording. Internet-dependent candidate must pass network/reconnect and rehearsal checks.

## Read-only disk preflight
Run from the source folder, using existing Python:
```
python tools/storage_preflight.py .
python tools/storage_preflight.py . --zip "path/to/RITA-index-storage.zip"
```
Reports free bytes and optional archive uncompressed size without extracting it. Does not include dependency/model/install overhead. Does not verify checksums or file integrity. Use an approved location with adequate spare space.

## Decision record
No hosting provider selected, no infrastructure purchased, no private data uploaded, and no runtime deployed. Codex should report disk, RAM, existing environment, and recovery route on #3. Claude reviews deployment/security on #4. Founder approves any authorized zero-incremental-cost remote resource and data movement; no costs are permitted.

## Readiness gates
- Use an existing compatible interpreter directly, not the launcher that upgrades pip and installs packages.
- Verify embedding cache, tokenizer, Ollama model digest, installed versions, available disk and RAM. Existing index must load without rebuild.
- Require an actual generated offline answer and a verified original document/page for demonstration claims. If originals are unavailable, disclose extracted-text-only evidence and do not claim PDF verification.
- Do not use the broken NTSB keyword tally or corpus-wide causal rankings in Monday's demo.
- Selective ranged extraction is a conditional option only if safe, authenticated access, HTTP Range support, matching checksum manifests and adequate space are demonstrated. No full download fallback or credentials in logs. Prefer existing authorized copies of reports.
