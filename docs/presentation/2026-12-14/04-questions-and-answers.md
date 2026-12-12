# 04 · Anticipated questions and answers

Short answers first; a follow-up line if pressed. Keep every answer inside what was measured.

## About what RITA is
**Q1. Is this an AI chatbot?**
No. Today RITA is a search and evidence tool. It uses a small AI model to understand the *meaning* of questions and passages, but it does not write answers. *If pressed:* the original design did generate answers; we tested them against the reports and none of six were acceptable, so we turned that off until it can be proven.

**Q2. Where does the data come from?**
1,699 public NTSB aviation accident and incident report PDFs, archived in October. Every file is checked against its SHA-256 fingerprint from the backup manifest.

**Q3. Does it need the internet? Does anything leave the laptop?**
No and no. The server only accepts connections from the laptop itself, makes no outside requests, and runs with the network off. *(Caveat until Sunday's rehearsal: the physical Wi-Fi-off run has not yet been performed on the current builds; it was socket-blocked offline on the original evidence demo.)*

**Q4. What does it cost to run?**
Nothing per question: no cloud, subscription or paid AI service. It ran on an ordinary 8 GB Windows laptop.

## About accuracy and trust
**Q5. How accurate is it?**
On 25 labelled test questions, hybrid search put the correct report first 23 times and in the top five every time. That is a small, team-built benchmark, not a general accuracy rate. The larger point is that every result shows its page, so you never have to take accuracy on trust.

**Q6. How do I know a result is right?**
Open the original page; RITA links straight to it. For saved quotations, RITA re-reads the PDF page and reports Exact, Partial, Ambiguous or No match. That confirms the words are on the page; whether the finding is correct remains the NTSB's determination.

**Q7. What happens if I ask something the reports can't answer?**
RITA will still show its nearest matches. It cannot yet say "no evidence found" reliably; we tested this, and similarity scores overlapped for in-scope and out-of-scope questions. A person must judge relevance.

**Q8. Can it tell me the top causes of accidents?**
No. Search returns the closest passages, not a census. The Compare view counts reports by stated fields with "Not stated" shown separately, but counts are not accident rates because there is no flight-hours data.

**Q9. Why did the AI answers fail?**
Two measured reasons: retrieval was using the instruction text instead of the user's question (fixed in a draft change for our test cases), and the model's 2,048-token working memory overflowed and cut off evidence. A larger window fixed the cut-off but then the model took longer than its 60-second limit on this laptop.

**Q10. What is the hierarchy for, if it didn't improve ranking?**
It shows context: from a matching paragraph it brings up the related page of the same report, often the Probable Cause page. On 15 of 25 test reports it surfaced an extra directly cited page. We report it as an evidence tool rather than claim an accuracy gain.

## About the features
**Q11. How precise is the map?**
Positions come from the latitude/longitude printed in each report. 1,540 are mapped; some are marked as estimates; 159 are not mapped, each with the reason. We don't geocode or guess.

**Q12. The timeline: is that a flight reconstruction?**
No. It is an ordered list of sentences printed in the report, each linked to its page. No trajectories, telemetry or invented times. Three timelines were checked by hand step by step; the rest are labelled "parsed from report text".

**Q13. What are "discrepancies"?** *(Unified II)*
Places where a report states two different values for the same thing, such as two times for the event. RITA flags 29 such pairs for a person to review; it doesn't decide which value is correct, and an absence of flags doesn't prove consistency.

**Q14. Can I keep notes and export a report?**
Yes. The Black Box notebook keeps quotations, bookmarks and notes in workspaces with full revision history. The report builder *(Unified II)* exports HTML, CSV or print-to-PDF, with official NTSB text and researcher notes visually separate.

## About military use
**Q15. Could this work on Air Force mishap reports?**
The design is local and offline, which suits controlled data, but it has only been tested on public NTSB reports. Using it with military safety or privileged data would need the owning organisation's authorisation, data-handling rules, security review and accreditation before any data is loaded. We make no claim beyond the public NTSB corpus.

**Q16. Is it secure? Is it accredited?**
It accepts connections only from the same laptop and checks the origin and a token on every save request; those were tested locally. It has had no penetration test, no multi-user access control and no accreditation. Notes are stored unencrypted on the local account.

**Q17. Could it scale to more reports or more users?**
Not demonstrated. The current build serves one user on one laptop with 1,699 reports; memory (about 830 MB per server) is the main constraint. Scaling would need new measurement.

## About the project
**Q18. Who built this?**
The founder directed the project and made every acceptance decision. Engineering was done by two AI coding agents, Claude (Anthropic) and Codex (OpenAI), working in separate copies, with ChatGPT reviewing architecture and acceptance criteria. Contributions are recorded in the innovation ledger.

**Q19. Why LlamaIndex? What about LangChain?**
LlamaIndex was already the library RITA's original index used, so the hierarchy reuses its passages and meaning vectors without re-computing anything. The founder decided LangChain was no longer necessary because generation was paused.

**Q20. What would you do next?**
A larger human-judged benchmark (50–100 questions); a reliable "no evidence" signal; removing duplicate text copies; then a tightly tested return of AI summaries in which every claim links to its page.

**Q21. Is it NTSB- or Air Force-endorsed?**
No. It is an independent research prototype that uses public NTSB reports.

## If a question can't be answered
"I don't want to guess; I'll check the record and follow up." Note it and move on.
