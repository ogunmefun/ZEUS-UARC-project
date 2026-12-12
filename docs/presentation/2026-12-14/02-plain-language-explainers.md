# 02 · Plain-language explainers

Written for listeners who know aviation and research but not software. Each explainer has a 20-second version for the talk and a longer version for questions.

## Hybrid search

**20-second version**
> "RITA searches two ways at once. One way looks for the exact words you typed, like a case number or 'light pole'. The other looks for the same *meaning* even when the report uses different words, so 'ran out of fuel' finds 'fuel exhaustion'. RITA then merges the two ranked lists, giving credit to reports that rank well in either. That's hybrid search."

**Longer version**
- **Keyword search** is like the index at the back of a manual. It is precise for exact terms — case numbers such as ERA21LA098, registrations, aircraft models — but it misses a report that describes the same event in other words.
- **Meaning search** (also called semantic search) is like asking an experienced colleague who remembers *what reports were about*. RITA turns each passage of every report into a list of 384 numbers that captures its meaning, using a small language model that runs on the laptop. A question is turned into numbers the same way, and RITA finds the passages whose numbers are closest. It handles paraphrase well but is weak at exact codes.
- **Combining them:** RITA takes the top 12 from each method and merges them with a standard, well-studied rule called *reciprocal rank fusion*. Plainly: a report gets points for being near the top of either list, and more points for being near the top of both. It does not compare the two methods' raw scores, which are on different scales.
- **Result on our tests:** on 25 labelled questions, meaning-only search put the right report first 13 times; hybrid did so 23 times. On every question, hybrid had the right report in the top five ([Codex benchmark, #3 7653738018](https://github.com/ogunmefun/rita-full-backup-2026-10-31/issues/3#issuecomment-7653738018)).
- **What it does not do:** it doesn't know whether a question *can* be answered from the reports. It always returns the nearest matches, so a person judges relevance.

**Analogy for a flight-safety audience:** two independent sensors, each with known blind spots, fused into one track. Neither score alone is trusted; agreement and rank are.

## Hierarchical indexing

**20-second version**
> "Most search tools chop documents into loose paragraphs and forget where they came from. RITA keeps every report organised like a book — report, then page and section, then paragraph — for all 1,699 reports. When a paragraph matches, RITA can step up to its report and look across that report's other pages, for example to bring up the Probable Cause page next to the narrative."

**Longer version**
- **The structure:** three levels. Report (one per PDF, identified by its file fingerprint and case number) → page/section (6,770 page nodes, labelled with the headings printed on that page, such as "Analysis" or "Probable Cause and Findings") → passage (the 7,849 paragraphs the original RITA index already had).
- **Built with LlamaIndex**, the open-source library named in the founder's original research objective. Each passage records its parent and each parent its children, so the tree can be walked up and down. It reused the existing passages and their numeric meaning vectors; nothing was re-computed and the original index files were not modified.
- **How it is used in search:** a normal search finds matching passages; RITA climbs from each one to its report, then looks across that report's pages for the most related page, giving priority to a verified "Probable Cause and Findings" heading when the question asks why something happened.
- **Coverage, stated honestly:** all 1,699 reports are in the tree; 98.9% of passages are linked (7,849 of 7,933). The others are text copies that could not be anchored to a unique place in a PDF; they stay searchable the normal way. "Sections" are per page, because the reports don't mark section boundaries inside a page; 1,359 pages have no recognisable heading.
- **What it achieved:** for 15 of 25 test reports it surfaced an extra directly cited page that the hybrid top five did not show. It did **not** improve which report ranks first (23 of 25, the same as hybrid), and it adds about 11 ms per search. So it is offered as an evidence-inspection mode, with hybrid as the default.

**Analogy:** a technical order with a table of contents. Finding one paragraph is useful; knowing which chapter and page it belongs to lets you check the surrounding findings without leafing through the whole document.

## Three terms to use carefully on Monday
| Term | Say | Avoid |
|---|---|---|
| Score | "a ranking score; higher means closer" | "confidence", "probability" |
| SHA-256 / fingerprint | "proves the file is byte-for-byte the archived original" | "verified", "authentic", "true" |
| Exact match | "the quotation appears word for word on that page" | "the statement is correct" |
