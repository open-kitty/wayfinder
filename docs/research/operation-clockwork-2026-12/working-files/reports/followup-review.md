# Opposed-lens and verification review: Clockwork follow-up (working tree on a5602fc)

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Reviewer: an agent session loaded as `reviewer-renata`, read-only. Findings inform judgement; they ratify nothing.

## Findings

### F1. The candidates page says a review happened that has not happened yet
- **Severity:** BLOCKING if the change is proposed as it stands. Once section 11's review subsection is filled in, this drops to nothing.
- **Passage:** candidate-relationships.md, "Dissent and limits": "An opposed lens read this page before it was proposed. What it found, and what was done about it, is in the record". README section 11, "Review of this addition": "*Pending: completed after an opposed lens has read the addition…*"
- **Argument:** In the current tree the link leads to a placeholder, so the sentence states something that is not yet true. The record's credibility depends on saying what was actually done.
- **Instead:** Fill in "Review of this addition" (findings, what changed, dissent kept) before proposing. Or reword the page sentence to "is to read" until that is done.

### F2. The candidates page brings in Muster evidence the evidence page does not hold
- **Severity:** SHOULD-FIX
- **Passage:** candidate-relationships.md, Candidates table, row "Muster, the behavioural research", Uncertainty: "Two committed live runs. Its behavioural rubric for profiles is not consumed by its adapter."
- **Argument:** The page says "This page adds no new evidence". external-systems.md says nothing about "two committed live runs". I searched the whole Clockwork folder: "live runs" appears only in the Garrison row ("early live runs"). It also has no "behavioural rubric for profiles". It says the opposite, that the behavioural half "does not exist for profiles" (§ Muster, "Static only"). So both claims are either new evidence with no citation or label, or a misreading.
- **Instead:** Remove them, or add them to external-systems.md with a path, commit and label. If the second claim is kept, reconcile it with "does not exist for profiles".

### F3. Treating Muster's adapter as interoperability: "It already is one" contradicts the page's own uncertainty
- **Severity:** SHOULD-FIX
- **Passage:** Candidates table, Muster adapter, Why: "It already is one: it validates profiles against Spec Kitty's profile schema, pinned by commit and digest." Uncertainty: "Which schema is the intended contract is Keystone's open decision D1".
- **Argument:** The page's own reading of the relationship needs "a published contract". Nobody has offered the profile schema as one. That is D1, which is open, and Muster pins a schema RC9 no longer ships. What exists is a one-sided dependency, not contractual interoperability. Saying the relationship already exists turns an open decision into a present fact. external-systems.md listed this case as option 2, "supported external instrument", and said "supported" would first need Muster to follow our schema.
- **Instead:** Use "Architectural reference now; independent contractual interoperability if, and only if, D1 makes a profile schema a contract". Studio has the same structure (F4), so treat the two the same way.

### F4. Studio's candidate depends on a contract that does not exist
- **Severity:** SHOULD-FIX (or record as DISSENT)
- **Passage:** Studio row: candidate "Independent contractual interoperability, with Studio as an independent status consumer". Alternative: "Architectural reference only, until a contract for such consumers exists: today it pins a status contract … that is not on Core's main now".
- **Argument:** The "alternative" describes the situation today, and the candidate describes a hypothetical. The Why column quotes answer 3 ("Independent status consumers are intended") as if the Operator had named Studio. He spoke of status consumers in general. "Studio is one in kind" is this page's inference, and the opposed review's dissent ("what Spec Kitty owes its consumers"; closed lanes and phases) is not carried into the row.
- **Instead:** Swap them: make the candidate "architectural reference", with interoperability conditional on a contract for status consumers (README Q3). Mark "Studio is one in kind" as [Interpretation] in the cell.

### F5. "What it asks of us" writes obligations into the Operator's bare terms, close to a compatibility mechanism
- **Severity:** SHOULD-FIX
- **Passage:** "The three relationships, as read here", interoperability row: "That a contract of ours which others rely on is one someone has said will hold, and that changes to it are announced." "What the candidates have in common": "the work it implies is ours and already has a home." Muster Why: "What would make the relationship sound is on our side: … how a change to it is announced."
- **Argument:** The page admits "the Operator gave the names only". A stability promise plus change announcements is a compatibility mechanism in all but name, and the Operator wrote "No new implementation, compatibility mechanism or release prerequisite is authorised" and "No external integration commitment is made by this research". The disclaimer "Neither is commissioned by this page" does not cancel this. A candidate whose definition carries an obligation, recommended for two systems, works as a recommendation to take that obligation on.
- **Instead:** Leave "what it asks of us" out of the definition, or phrase it as an open question for the contract owner or the Architect (as Q4 did: "who says when they change"). Do not phrase it as something the relationship requires. Remove "the work it implies is ours".

### F6. Kestra's alternative is a choice of instrument, not "independent contractual interoperability"
- **Severity:** SHOULD-FIX
- **Passage:** Kestra row, Alternatives: "*Independent contractual interoperability*, chosen by one environment's operator: Kestra starts and watches work through our existing commands and its own public interface … That is the operator's choice of instrument for an environment." The definition was widened to fit: "or an environment of ours that uses a system through that system's public interface".
- **Argument:** external-systems.md filed this exact option as "Supported external instrument … the realisation choice ADR-0009 leaves open, made by one environment". That is an environment's realisation choice (an operator's ruling, as the glossary's Operator entry puts it). It is not two independently developed products meeting at a published contract. Our CLI commands have not been said to be a published contract. The widened definition lets every tool an environment shells out to count as "interoperability", which empties the Operator's distinction. The row also drops the conditions the evidence page set: "It needs a stated boundary … an answer on correlation".
- **Instead:** Call it what it is: "an environment's choice of instrument (ADR-0009), outside the three relationships, or under interoperability only if our commands are offered as a contract". Restore the boundary and correlation conditions. Remove the second clause of the definition, or say openly that it is a stretch.

### F7. Dissent is not kept per system
- **Severity:** SHOULD-FIX
- **Passage:** Candidates table columns: Why / Alternatives / Uncertainty. "Dissent and limits" covers only the framing.
- **Argument:** The Operator asked for candidates "preserving alternatives, dissent and uncertainty". The table has no dissent column. The opposed review's dissent on Studio's closed status contract ("The strongest conclusion the evidence supports…", README §9) and on Muster and Studio as consumers is not attached to those rows. For Garrison and Muster's research, "None proposed" under Alternatives discards options 2 and 3 of external-systems.md instead of keeping them as alternatives considered and set aside.
- **Instead:** Add a Dissent column, writing "none recorded" where that is true. Under Alternatives, list the options set aside, with the one-line reason from external-systems.md.

### F8. The Q2 mapping "this is the second" is more exact than the answer
- **Severity:** SHOULD-FIX
- **Passage:** README §11, five questions, Q2: "Of the two readings in section 4.2, this is the second: a delegated pursuit is an Undertaking where one was separately established."
- **Argument:** The answer rules out UKR-11 ("what a Work Package delegates to is a further Undertaking") and fits the second reading's core. It differs in three ways:
  - It speaks of "delegation of an activity", not of a Work Package.
  - It names "identity, objective and applicable authority", not "someone entitled to establish".
  - It adds a constraint neither reading had: "Preserve the possibility of recursive composition without imposing it universally".
  Q2 also asked whether either reading "is the direction for the worklist item … or does it stay with solution design". The answer does not say, and the open question the second reading leaves ("who is authorised to establish an Undertaking") stays open. Even under an [Interpretation] header, "this is the second" reads like a settled classification.
- **Instead:** "Closest to the second reading, and it excludes UKR-11's. It does not say who may establish an Undertaking, nor whether it is direction for the worklist item; it adds that recursive composition stays possible and is not imposed."

### F9. "Determine whether these are already being investigated by another session" was answered with documents only
- **Severity:** SHOULD-FIX
- **Passage:** README §11, "What the record does not cover": "A first check of that was made, of documents only."
- **Argument:** The Operator asked about live work ("being investigated by another session") so as to avoid duplication. The table records what *finished* records cover. It does not say whether any session or branch is investigating these questions now. Saving Grace is in flight: its planning branch has review cycles for WP01–WP04 and is not merged into main (I checked `merge-base`). The section's limits do not say that live sessions were not checked.
- **Instead:** State plainly: "Whether another session is investigating these now was not checked; the dispatcher, who can list sessions, is better placed". Or check it and record the result.

### F10. The coverage table goes beyond "exists" in places
- **Severity:** SHOULD-FIX (minor)
- **Passage:** Row 1, What is missing: "What exists describes the path Saving Grace removes." Row 5: "Partly; the best covered" and "What exists is at the level of guarantees."
- **Argument:** M2.md and M6.md are marked "[Verified] that they exist". These sentences are claims about their content and about Saving Grace's effect, made by delegates or by nobody. The intro's blanket "The rest is [Delegate]" leaves it unclear which cells are delegate readings and which are the author's inference. This is the small edge of starting the archaeology: it characterises Core's code paths at second hand. Not every external source has a path and commit: "Keystone's own findings on Core (K11, K12, K13)", "Hidden Treasure", and "`open-kitty/spec-kitty-orchestrator` at `55df93b1`, only its README". The last is not cited anywhere else in Wayfinder, so I could not check it (AGENTS.md: evidence from other repositories is cited by path and commit).
- **Instead:** Put [Delegate] on the cells that characterise content. Cite Keystone as in §7 (branch `op/keystone-charter-coherence` at `64f2002da`, path) and Hidden Treasure by its Wayfinder record. Say who read the orchestrator README.

### F11. Filing and filename place an unroled text among the Architect's rulings
- **Severity:** SHOULD-FIX (or DISSENT)
- **Passage:** File name `architect-answers-2026-12-20-clockwork.md`. Row added under docs/context/README.md "The Architect's rulings and directions after the inception". Sidebar group "Architect's direction".
- **Argument:** The Standing note is accurate and well balanced: no role named, glossary quoted, "does not settle in which role". The filing, though, files it as Architect's direction. The 20 December Forward Bearings precedent carried the heading "Authority: Operator / Architect". This text carries none. A reader who goes by the index sees an architectural ruling, which inflates the text's authority on Q2, Q3 and Q4.
- **Instead:** Keep the filing if hub convention requires it, but begin the hub row with "The Operator; no role named". Or use an `operator-answers-…` file name. The founding-sources row already handles this correctly ("The Operator; the texts name no role").

### F12. Answer 5 is treated as a pointer for later, though it may be an instruction to this research
- **Severity:** DISSENT / SHOULD-FIX
- **Passage:** README §11, Q5: "Not done here. 'Operation' and 'R-1' remain raised, for whoever reconciles the reference." Changelog: "reconciling those pages waits for the Architect's instruction."
- **Argument:** "Reconcile terminology and ambiguous decision references through existing material" reads naturally as an instruction to the research: reconcile using existing glossary and roadmap material, instead of coining terms. The research record itself, not the reference, could map "Operation" and the two "R-1"s to existing entries without touching a reference page. The README and the changelog also name different owners ("whoever reconciles the reference" against "the Architect's instruction").
- **Instead:** Either do the mapping in §11 (two short entries, no reference page touched), or state why the answer was read as not addressed to this research. Use one owner phrase in both places.

### F13. Q4 says the Operator's distinction "replaces" the addendum's
- **Severity:** NIT
- **Passage:** README §11 Q4: "A three-way distinction that replaces the addendum's." candidate-relationships.md: "The Operator's three-way distinction replaces the addendum's".
- **Argument:** The Operator wrote "Distinguish…", not "replace". "Future implementation" is gone from the new distinction, and with it the addendum's third column, which external-systems.md still uses. Calling it a replacement is an inference.
- **Instead:** "is read here as superseding the addendum's", marked [Interpretation].

### F14. Small accuracy points
- **Severity:** NIT
  - candidate-relationships.md, "What the candidates have in common": "Complete and reconcile the architectural research, …" The source has lower-case "complete" mid-sentence. Use "[C]omplete" or quote from "complete".
  - README §11 intro: "Everything quoted in this section is from that record". §11 also quotes Event Horizon findings. Use "Every quotation of the Operator".
  - README §11: "The dispatcher is recovering the original commission." There is no source or label; this is not in the Operator's text.
  - debrief.md note: "asked for more" could be read as commissioning the archaeology. "said the reading covers only part of the commission" is safer.
  - The changelog does not mention the note added to debrief.md or the updated row in docs/research/README.md.

## Checked and fine
- Both texts between the markers differ from the reference copy only by "[a designation]" → "[the navigator]" (answers) and one blank line before "Preserve the qualification…" (scoping). No other change.
- Recomputed SHA-256 (text between the markers, UTF-8, one trailing newline) gives e6ef1a30…200a9 and d3be3abc…406df. Both match the page.
- Every Operator quotation in §11, the README head note, the candidates page and the changelog is verbatim apart from line wrapping, except the capitalisation in F14.
- Opposed-review quotations ("consumers of Spec Kitty's own schema and contract", "what Spec Kitty owes its consumers", "Reading is implied by the others") are in README §9.
- The Event Horizon findings quotations ("a generic step-graph interpreter…", "from one hard-coded machine of 11 state classes with no Mission Type input") are verbatim in findings.md, which pins Core `23278d89`.
- The glossary Operator entry ("confers no architectural authority") and commission.md ("the Operator (the Architect when ruling on architecture)") support the Standing note as written.
- Core paths all exist: M2.md, M3.md and M6.md at main `0a610f50`; forward-bearings-core.md at `dfec8ae3`; spec.md, plan.md and research.md under kitty-specs/core-consumes-only-01MA3P9W at `fce2d8fe`.
- The short hashes match `origin/<branch>`: main 0a610f50, ops/forward-bearings-core dfec8ae3, kitty/mission-core-consumes-only fce2d8fe, research/unshackled-kitty 0c5f0de8.
- The Saving Grace branch is not an ancestor of main, so "It had not landed" holds.
- Sections 1–10 of the README are unchanged apart from the head-note addition and the new table row, as §11 declares.
- No reference page changed. All new or changed pages are `doc_status: draft`, with no `verified:` key. No model name or identifier, and no personal name, in the changed files.
- All relative links and #fragments in the nine changed files resolve (GitHub slugs, script check).
- Descriptions are 161, 164 and 159 characters.
- The three index edits agree with one another and are newest-first, Clockwork answers (~13:05) above Forward Bearings (~09:10). The frontmatter `related` entry is placed consistently with the existing list.
- Muster's adapter and research are treated separately. The qualification on the unavailable commission is kept on the candidates page, the README head and the debrief. No supported integration is a candidate. The scoping answers 1, 3 and 4 are mapped accurately.
- Garrison's and Kestra's "Why" and "Uncertainty" cells are supported by external-systems.md.

## Dissent to record verbatim
The reviewer holds that the candidates page, by giving "independent contractual interoperability" a definition that includes what it asks of Spec Kitty (contracts said to hold, changes announced), and by recommending it for Muster and Studio, moves from candidate toward commitment. The Operator excluded any integration commitment and any new compatibility mechanism. A candidate should name a relationship, not the obligations it would bring.

The reviewer holds that the Kestra case is an environment's choice of instrument under ADR-0009, not interoperability between independently developed products. Filing it under the Operator's second term widens that term until it no longer distinguishes anything.

The reviewer holds that for Muster's adapter and Studio, the evidence supports "architectural reference now, interoperability conditional on a contract that does not yet exist", not the reverse. Both depend on a contract the record could not find or that is undecided (Keystone D1; the missing Mission Status contract).

The reviewer holds that "determine whether these are already being investigated by another session" was a question about live work, and a check of finished documents does not answer it.

## What I did not check
- The contents of Core's M2, M3 and M6, the Forward Bearings return and the Saving Grace files. I listed paths only and fetched no blobs, so the coverage judgements ("Partly", "six code sites", "level of guarantees") are unchecked.
- The claim "revisions between 5 and 22 days old", the RC9 release date against 28 November, and `open-kitty/spec-kitty-orchestrator` at `55df93b1`.
- Keystone K11–K13 and Hidden Treasure content.
- Whether the relayed texts match what the Operator actually typed. I had only the author's reference copy, so a relay or transcription error before that copy would be invisible to me. The claim that "the relay's indentation [was] removed" is also unverifiable, because the reference copy has no indentation.
- External sources (Kestra, Garrison, Muster, Studio) were not re-read. I relied on external-systems.md.
- I did not build the site.

## Independence
The author commissioned and briefed me and supplied the reference copy of the relayed text. My byte-level and path checks are therefore independent of the author's reasoning, but not of the author's copy of the source or of the framing of my brief. I share the author's setup and have no first-hand contact with the Operator, so this review is a second reading by a related agent, not independent corroboration.
