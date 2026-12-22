---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: the standing and attribution review"
description: "A reviewer's check of the first draft of Operation Ancestral Debt against Wayfinder's ways of working and the commission's boundaries. Evidence, kept as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, review, standing, attribution]
related:
  - research/operation-ancestral-debt-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of a reviewer, asked to check the first draft against Wayfinder's ways of working and the commission's boundaries, 22 December
> 2026. Its text is unchanged; only the front matter and this note are
> added. The reviewer was started by the research session with a written
> task, on the same harness and model family, without the session's context
> or conclusions. It is a structured self-check, not independent review.
>
> It describes the **first draft**. The pages were rewritten afterwards, so
> its quotations, line numbers and headings no longer match them. What was
> done about each finding is in [reviews](./reviews.md). Paths that begin
> `/tmp/claude-0/s/180076782443/scratchpad/` are the session's scratch
> space, which no longer exists.

# Review of standing and conformance: Operation Ancestral Debt (draft)

Reviewed: `/home/user/wayfinder/docs/research/operation-ancestral-debt-2026-12/` and, because they appeared
while the review ran, the hub `README.md`, the changelog entry
`docs/changelog/2026-12-22-operation-ancestral-debt.md`, and the new row in `docs/research/README.md`.

**What this review is.** A check against Wayfinder's own ways of working (AGENTS.md, CONTRIBUTING.md,
ways of working, research README, Common Ground hub, glossary) and against the commission's own
boundaries. It is not a check of whether the conclusions are right. No file was edited.

**State reviewed.** The draft changed during the review (`README.md` created 17:24 UTC, `chains.md` chain 4
and `reproduction.md` edited 17:30). Line numbers below are as at a snapshot taken at 17:32 UTC on
22 December; the live directory was identical at 17:36. Where a line may drift, the heading or a quoted
phrase is given too.

**Later edits (seen at 17:40 UTC).** Corrections of fact were applied to `census.md`, `chronology.md`,
`chains.md` (rows 69 and 213), `explanations.md` (lines 78, 118, 272) and `README.md:63` after the
snapshot. None touches a finding below. Line numbers in `chains.md` and `explanations.md` are unchanged.
In `chronology.md` lines after 124 moved down by one or two (162-164 is now 164-166; 220-222 is now
222-224). In `census.md` lines after 117 moved down by one to five (122-127 is now 123-129; 165-167 is
now 169-171; 170-172 is now 175-177).

**How it was checked.**
- Every file in the directory (15 `.md`, 3 `.txt`, 1 `.py`) searched for all 361 distinct author and
  committer names and e-mail addresses in the history of Core, Open Packs and Charter (each full string,
  each name token of four letters or more, each e-mail local part), plus e-mail and `@handle` patterns.
- A script extracted every Markdown link (106), resolved relative paths, and compared `#anchor` targets
  with GitHub-style heading slugs.
- Front matter parsed and compared with all 567 existing pages under `docs/`.
- Decider fields of the cited Core and Charter decision records read at the pinned revisions.
- Not done: `npm run validate` (the toolkit is not installed here). The five delegate chain reports and
  `core-records.md` were checked only for front matter, their added note, names and blame wording.

Severity: **Blocking** (do not land as is), **Material** (fix before review by the Architect),
**Minor**.

---

## 1. People and blame

### 1.0 Result of the name search

**No personal name, GitHub handle or e-mail address was found in any file**, including the delegates'
reports, `classify.py` and the three `.txt` files. The only hits were the commit identities `root`, `t`
and the word "merge", which are ordinary words. No outside organisation is named.

Persona designations do occur, in quoted or kept-as-returned text only: `commission.md:114` ("K5's
earlier inspection"); `evidence/core-records.md:161` ("Operator and K4::Navigator, relayed") and `:835`
("Commissioned by the Captain under K5"). This matches existing practice ("quoted text is left as
written", glossary § Authority and architectural knowledge), so it is not a finding. See 1.7 for an
optional note.

### 1.1 "The Operator" covers two different role-holders — **Blocking**

- **Where.** `chronology.md:97`; `chains.md:120` ("[Decision, the Operator as recorded decider …]",
  followed by "That choice turned a wording need into a 261-file package move, an occurrence map of
  13,344 rows, six alias layers and a transition guard"); compare `chronology.md:93, 94, 104, 106, 107,
  110` and `chains.md:124, 166`.
- **What.** The Deciders line of Core ADR `2026-08-22-2` (read at `46ad687de0`) names a different
  individual in the Operator role from the one named in `2026-07-21-2`, `2026-07-26-1`, `2026-10-03-1`,
  `2026-10-06-2`, `2026-10-12-2` (read at `eacde182`) and Charter ADR-0008, -0010 and -0055 (read at
  `203b78a47`). The draft renders all of them as "the Operator". In Wayfinder that phrase denotes one
  identifiable person, who "also holds the Architect role" (glossary § Responsibility and authority;
  Common Ground sources § People and standing). A Wayfinder reader will therefore attribute the August
  rename decision, and the consequence the page draws from it, to the wrong person. The role is the
  one the record names; the holder is not the one the phrase implies.
- The reverse also occurs: `2026-10-06-2` ("the repository owner") and `2026-10-12-2` ("operator") name
  the same individual under two labels, and the page reads as if two parties decided.
- **Smallest fix.** Add to the **People** paragraph of `chains.md` (line 41) and to the Timeline legend
  of `chronology.md` (line 67): "Role names are those each Core or Charter record gives ('Operator',
  'repository owner', 'Maintainer', teams). Core's records name more than one holder of the Operator
  role over the period. Lower-case 'operator' here is that recorded role, not the Operator of
  Wayfinder's glossary." Then write "an operator of Core, as the record names the role" (lower case, no
  definite article) in the rows for Core and Charter records, and keep capitalised "the Operator" for
  December 2026 records only.

### 1.2 Accumulation decisions attributed to "the Architect" — **Material**

- **Where.** `explanations.md:47-49` ("several were the Architect's and Operator's own recorded
  decisions"); `explanations.md:245-247` ("They include decisions of maintainers, the Operator and the
  Architect"); `README.md:23` (audience text, "your own … recorded decisions in the sequence").
- **What.** No cited record of the accumulation names the Architect. The Architect role is Wayfinder's
  (ADR-0001) and appears in the chronology only on 1, 16 and 18 December, all on the retirement side.
  The eight rows of "What could have been challenged earlier" name no role at all. The attribution
  rests on knowing who held which role, which is the inference the commission asks to avoid
  ("Distinguish recorded commit identities from intellectual authorship, commissioning and approval").
- **Smallest fix.** "several were recorded decisions of the roles Core's records name (operator,
  repository owner, maintainer)"; in line 246 "decisions the records attribute to maintainer and
  operator roles". Keep the commission's own sentence about "our own decisions as maintainers and
  architects" as a quotation where it is wanted.

### 1.3 A motive stated without evidence — **Material**

- **Where.** `explanations.md:38-39`, "Real needs were answered where the answer was cheapest that
  week, which was inside Core."
- **What.** This states why choices were made. No record cited says cost that week was the reason. The
  brief the session gave its own delegates forbids it ("Do not infer agent behaviour or motivation").
- **Smallest fix.** "Real needs were answered inside Core, which was where an answer could be shipped
  at the time (candidate reading)."

### 1.4 Wording that reads as fault — **Material** (four sentences)

| Where | Text | Why | Smallest fix |
|---|---|---|---|
| `chains.md:126` | "the shape the October ruling reached in six weeks, after two package moves it did not need" | A hindsight verdict on a recorded decision of a named role | "…reached six weeks and two package moves later" |
| `explanations.md:252` | "a function and tests of it were accepted" | Implies an approval act; no approval record is cited | "a function and tests of it landed; no executor changed" |
| `explanations.md:256` | "The directive's wording was defended, not amended" | "defended" is an interpretation of intent. The record says the argument was placed "so that no future reviewer reads the deletion below as weakening DIRECTIVE_043" | "The directive's wording was kept" |
| `explanations.md:180-181` | "the moves followed changing direction from the deciding authority" | Shifts the fault to a role | "the moves followed five recorded changes of plan (wheel, term, service, external package, service again)" |

### 1.5 Inferences about agents' behaviour — **Material**

- `chains.md:206`: "With many implementing sessions, rules in prose were not reliably seen". The record
  quoted says only "may not see". **Fix:** "Core's charter of 6 April says rules in prose might not
  reach them:".
- `chains.md:256-258` and `explanations.md:142-144`: "with up to 174 distinct agent sessions committing
  in one month, a gate was the one instruction every session met". The figure is counted from commit
  trailers, and the delegate's report marks it "association only" (`evidence/chain-t3-assurance.md:555`).
  That caveat was dropped, and "the one instruction every session met" is a claim about what sessions
  read. **Fix:** "(sessions counted from commit trailers; association only)" and "a gate was an
  instruction no session could miss".
- Otherwise the draft is careful: `chains.md:41-44`, `explanations.md:190-197` and
  `chronology.md:220-222` say what commit identity does not show, and no sentence treats a commit
  identity as authorship or approval.

### 1.6 Role wording is inconsistent in the chronology — **Minor**

`chronology.md:93-117` uses "the Operator", "operator", "operator ruling", "maintainer", "the
repository owner" and "the Architect". Rows 80 (decided by "teams" per the original record at
`933849cdd5`; the Deciders line is absent at the base), 100 (an operator decision of 14 September per
the ADR) and 120 carry no "Decision (role)" marker although the legend at line 68 promises one.
**Fix:** one form per role, as in 1.1; mark rows 80, 100 and 120.

### 1.7 Persona designation in the relayed commission — **Minor**

`commission.md:114` keeps "K5's" as relayed. **Fix (optional):** add to "How they are reproduced"
(line 31): "Persona designations in the relayed text are left as written."

---

## 2. Kinds of statement

The five-way distinction the commission asks for is mostly kept, and the "refuted if" clauses are a
strength. The findings below are the places where it slips.

### 2.1 Causes stated without a label where most readers will read them — **Material**

- `explanations.md:37-49` (**Short answer**): "became **extensive** because…", "**persistent**
  because…", "**difficult to retire** because…". The page's opening note says every explanation is a
  candidate, but the short answer is what gets quoted. **Fix:** begin "**Short answer (candidate).**"
  and change "because" to "the record is consistent with" once.
- `README.md:72, 76, 83, 87, 99` (findings 3, 4, 5, 6, 8): bold headlines "It grew because…", "It
  persisted because…", "Preserving the incumbent's exact behaviour beat retirement", "It was hard to
  remove because…", "Moving was recorded as progress". **Fix:** prefix each with "Candidate:" or move
  findings 3 to 8 under a sub-heading "Candidate explanations".

### 2.2 Two general claims the draft's own evidence contradicts — **Material**

- "Removal happened whenever a decision asked for it": `explanations.md:216-217`, `README.md:112`,
  `chains.md:78-79`. Against it, on the same pages: the glossary retirement decided on 21 July and
  carried out on 21 December (`chronology.md:93`), and "The remedy never starts in Core"
  (`chronology.md:94`), which is mechanism 4's own evidence. **Fix:** "Removal followed promptly in the
  cases where a decision asked for removal at once (the April excision, the two shims, the October
  packs, the migrations below the floor)."
- "the ruling of 3 November that stopped the package's growth": `explanations.md:215-216`. The
  chronology says the ruling and the eighth release candidate "cannot be separated on this evidence"
  (`chronology.md:162-164`). **Fix:** "the ruling of 3 November, after which the package stopped
  growing".

### 2.3 `chains.md`: statements with no label or the wrong one — **Material** as a set

Line numbers are table rows unless a range is given.

| # | Where | Statement | Problem | Smallest fix |
|---|---|---|---|---|
| a | 67, Choice, chain 1 | "compilation, which created derived state that can be stale and so needed sync, hashing and freshness checks from the first day. **[Observed]**" | A cause labelled as an observation | Split: what was added is [Observed]; "because derived state can be stale" is [Candidate] |
| b | 68, Assumptions, chain 1 | "One process, one repository, files on disk …; no service existed; governance was optional and small … **[Record]**" | The delegate's report says the ADR "records … no assumptions about process model" (`evidence/chain-t1-doctrine-charter.md:111`). These are inferred | Label the list [Candidate]; keep [Record] for the option 3 sentence only |
| c | 68 | "the choice was proportionate. **[Candidate]**" | No refuter, which the legend promises | Add one, or call it "this research's judgement" |
| d | 70, chain 1 | "A shrink-only baseline of 236 reaches into the package's internals, which made draining them the unit of progress. … **[Record]**" | A cause under [Record] | Mark the clause [Candidate] |
| e | 71, chain 1 | "**[Decision, operator rulings and the Architect, as each record names]**" over seven steps | Three are not decisions ("considered", "extractable in principle", "proposed"), and the step of 16 August was a Maintainer decision, which the label omits | "[Record]; the decisions among these, with the role each names, are in the chronology" |
| f | 72, chain 1 | "Guarantees worth keeping as requirements …" under **[Observed]** | A recommendation | "Guarantees stated in the records" or label it [Alternative] |
| g | 75-82 | "the thing that made deletion tractable" | An unlabelled cause | "[Candidate]", or "which earlier research found made deletion tractable", with the link |
| h | 84-93 | "It was cheap because nothing had yet grown around it." under **[Observed]** | A cause | [Candidate] |
| i | 120, Choice, chain 2 | "That choice turned a wording need into a 261-file package move … **[Observed]**" | A cause, and tied to a named role (see 1.1) | "What followed: a 261-file package move … [Observed]" |
| j | 121, Assumptions, chain 2 | Whole row **[Observed]** | The assumptions are inferred; only their outcomes were observed | [Candidate] for the three assumptions, [Observed] for "did not hold" |
| k | 210, chain 3 | "A standing rule, 'Never delete a test to make a build pass', answered with a 13,787-line record … **[Record]**" | "answered with" asserts why the record exists | Give the record that links them, or [Candidate] |
| l | 215-222 | "The simple form of the hypothesis is wrong for the plurality. **[Observed]**" | A verdict; and the nine, six and five are one reader's classification | "[Observed: one delegate's classification]" for the counts; label the verdict [Candidate] |
| m | 244-246 | "The hypothesis … is supported for the gate suite and not for the bulk of the removed tests." | Unlabelled, and "the bulk" generalises from 43 files | "…and not in the sample of the other removed tests" |
| n | 289, chain 4 | "The guarantee … was never at risk … The count protected the check, not the guarantee. **[Observed]**" | An interpretation | [Candidate] |
| o | 290, chain 4 | "**[Decision]**" | No role or record in the label | "[Decision, the Operator, as Core issue 8399 and the pull request body record]" |
| p | 293-302 | Heading "The organisation had already reasoned this through"; "It drew the distinction that settles the matter" under **[Record]** | Evaluation inside a record paragraph | "An earlier decision record had analysed the same case"; "It drew this distinction:" |
| q | 308 | "on 21 December a floor was re-pinned" | Row 288 now dates the re-pin to 20 December on the lane | Align the date |
| r | 323-326 | "The defect is not that a non-vacuity check existed. It is the form" | An unlabelled verdict | "On this reading the liability is the form" |
| s | 345, chain 5 | "**[Decision, Operator, 22 October]**" | The record is not named (the delegate gives commit `8bf146f703`) | Add it |
| t | 350-355 | "**The decisive observation.**" … "so it could not reveal the hard-coding" … "307 days after the promise" | Unlabelled; "decisive" and "the promise" are evaluations | "An observation that bears on H2 **[Observed]**"; "after the first statement of the aim" |
| u | 392, chain 6 | "**[Decision, Operator, as the Mission records]**" after three sentences | It is unclear which sentence it covers. The first is the ADR of 21 July, the second the September resolution | One label per decision |
| v | 393, chain 6 | "The blocking implementation never met the need … **[Observed]**" | A conclusion | "[Observed] its entry function has no caller; [Candidate] so it could not have met the need" |
| w | 448-450, 457-461 | "The governance package had no stated ending condition until the rulings of December"; "It shows that a checkable ending condition makes the *decision* cheap" | Unlabelled; "shows" from one case | "None was found in the records read"; "It is consistent with" |
| x | all **Counterexamples**, **Terms** and **Residue on main** paragraphs | No label | The legend at 33-39 does not cover them | Add to the legend: "Counterexample paragraphs are [Observed] unless marked. 'Terms' paragraphs are this research's reading of fit." Mark the causal sentences in them (for example 258-259, 409-413) |

### 2.4 `explanations.md` — **Material** as a set

| # | Where | Statement | Problem | Smallest fix |
|---|---|---|---|---|
| a | 84-85 | "'One process, one repository, files on disk' was implicit in February" | Quotation marks on words that are the session's, not a record's (see 2.3b) | Remove the quotation marks |
| b | 121-126 | "When a retirement met one of these, the retirement yielded" | A general claim from one case | "In the one case traced, the retirement yielded" |
| c | 160-170 | "It is recorded because it is where the next gate's author will read the recipe. **[Observed]**" | A prediction under [Observed]. Lines 164-166 also say the ruling "is recorded for Core's charter", while the delegate's report has the charter amendment (#8434) open and the ruling on Core issue 8399, dated 21 December | Move the label to the end of the sentence about the pack text; cite the issue; say the amendment was open when read |
| d | 262-288 | "What can be learned", items 1, 4 and 7: "A decision to retire is not finished until it says when…"; "'Exactly as today' needs a named consumer"; "a record should say which happened" | Rules in form, with no label. The disclaimer at 262-263 is good but each item is quotable alone | Recast as what was seen, for example "In the three long tails here, the decision to retire gave neither a date nor a rule for work on the incumbent" |
| e | 279-280 | "One line in February would have fired in April." | A counterfactual stated as fact | "might have prompted a second look in April" |
| f | 276-278 | "a materially different type found the hard-coding in days" | `chains.md:351-354` says 307 days after the aim was stated | Reconcile the two |
| g | 317-325, recommendation 5 | "will make the incumbent the definition"; "will not find hard-coding" | Predictions stated as certain, addressed to work in progress | "did, in chain 5" |
| h | 221-227 | "What was worth preserving, and was" | A judgement with no label | Add "(this research's reading)" to the heading sentence |
| i | 249-258 | Table of "What could have been challenged earlier" | Out of date order (23 February before 16 February). No row cites its record | Reorder; add a "Record" column or a link to the chain |

### 2.5 Is every "[Decision]" attributed to a role the cited record names?

Checked against the records. **Yes for the role**, with these exceptions.

| Where | Finding |
|---|---|
| `chains.md:67` | Correct ("CLI Team, Architecture Team" in the original at `933849cdd5`). The Deciders line is gone at the base, so cite that commit |
| `chains.md:71` | Bundled label; omits Maintainer; covers non-decisions (2.3e) |
| `chains.md:120`, `chronology.md:97` | The role is correct and the holder is ambiguous (1.1) |
| `chains.md:124`, `chronology.md:104` | Correct ("repository owner") |
| `chains.md:166`, `chronology.md:93, 94, 96, 106, 107, 110` | Correct |
| `chains.md:290` | No role in the label (2.3o) |
| `chains.md:345, 392` | The role is correct per the delegates' reports; the record or the scope is missing (2.3s, 2.3u) |
| `chronology.md:112, 115` | Correct. ADR-0004 was accepted on 2026-12-01 and ADR-0007 on 2026-12-16, by the Architect |
| `chronology.md:116` | Relayed, not a decision record (3.1) |
| `chronology.md:117, 120` | The role is as Core's Mission record and issue 8399 give it. They are not Wayfinder source records; say so once in the legend |

### 2.6 Label names differ from page to page — **Minor**

`chains.md` uses [Observed], [Record], [Candidate], [Decision], [Alternative]. `chronology.md:67-68`
uses [Observed] and [Historical record]. `evidence/brief.md` uses [Historical record], [Candidate
explanation] and [Proposed remediation]. `evidence/core-records.md` uses [R], [V], [C].
`explanations.md` and `census.md` use labels with no legend. **Fix:** one legend on the hub that maps
the labels to the commission's five kinds (observed facts, historical evidence, candidate explanations,
architectural decisions, proposed remediations), names the delegates' variants, and says that
[Observed] means read in an artefact, not run (handbook, seven kinds of statement: "A reading of its
source is an inference about behaviour").

---

## 3. Authority and standing

### 3.0 What is correct

- Every page is `doc_status: draft`. No page carries `verified`, an approval stamp or "Accepted" for
  itself. The uses of "accepted" refer to ADR-0007 (correct) or to Core's and Charter's own records.
- `commission.md:21-39` states its standing correctly: relayed, not received first-hand, not compared
  with another copy, "not a source record and carries no authority of its own". It follows the
  Crossroads commission page closely.
- `explanations.md:295-297`, `README.md:186-193` and the changelog entry say that the research decides
  nothing and adds no prerequisite, practice, detector or enforcement.
- No new capitalised pattern is coined. Every catalogue term used resolves in
  `docs/research/common-ground` or `docs/context/glossary.md`: Competing semantic authorities
  (CG-MEC-001), Methodological entanglement (CG-MEC-002), Repair of a superseded responsibility
  (CG-MEC-005), Incidental-verification rigidity (CG-MEC-017), Content Duplication as Capability
  Compensation (CG-PAT-011), The Configurable Monolith / apparent configurability (CG-PAT-012),
  Inverted assurance (CG-PAT-013), Responsibility-based retirement (CG-PRA-001), Historical
  Calcification, Compensatory Complexity Accumulation / corrective accumulation, Transitional and
  Vestigial complexity, Assurance debt, Structural ossification. "Assurance-Induced Retention" is
  correctly reported as absent from Wayfinder and not coined here.

### 3.1 A relayed correction recorded as "Decision (the Architect)" — **Material**

- **Where.** `chronology.md:116` ("Decision (the Architect): deletion first; no compensatory
  infrastructure for the incumbent") and `chronology.md:62` ("deletion first was ruled on 18 December").
- **What.** The home page says the dispatching session relayed it "from [the Architect] and [the
  Architect's delegate]", that the page "did not receive it from [the Architect] directly", that it
  was "Confirmed by [the Architect] as theirs … 19 December 2026", and that "Nothing here marks either
  the correction or the answers as Accepted in Wayfinder's sense"
  (`docs/research/governance-responsibility-transfer-2026-12/proposal.md` § 9.1).
- **Smallest fix.** "Correction relayed from [the Architect] and [the Architect's delegate]: deletion
  first; confirmed by [the Architect] on 19 December. Not a decision record." Link the page.

### 3.2 Eight numbered mechanisms with no pointer to existing entries — **Material**

- **Where.** `explanations.md:65-186`; restated as `README.md` findings 3 to 8.
- **What.** The commission says "do not introduce synonyms or new patterns unnecessarily".
  `explanations.md:290-291` says "no new pattern is proposed". But eight bold, numbered, sentence-named
  mechanisms are citable as "Ancestral Debt mechanism 7". The mapping to existing entries is only in
  the chains' "Terms" paragraphs and in recommendation 1.
- **Smallest fix.** One line after each mechanism: "*Existing entry:* CG-… (fits / fits in part), or
  none found."
- Two connected slips:
  - `explanations.md:190` introduces "**Unattended throughput**" citing only Ghost Fleet. The catalogue
    entry is **CG-MEC-012, Unattended throughput reinforcing liability production**. Cite it.
  - `explanations.md:343` says "'Assurance boundary mismatch' and 'Administrative Reality Substitution'
    remain uncatalogued leads". The Common Ground hub lists only the second as not yet catalogued. It
    says assurance boundary mismatch is a finding "that existing entries already hold … (nearest:
    CG-PRA-002 and CG-PAT-013 Inverted assurance)" (`common-ground/README.md`, lines 300-305). Reword to
    match.

### 3.3 Alternatives and lessons that read as practice — **Material**

- **Where.** Every **Alternatives** row of `chains.md` (73, 126, 168, 213, 291, 348, 395);
  `explanations.md:262-288`.
- **What.** The legend defines [Alternative] as "a response that was available, offered in hindsight".
  Many are general present-tense imperatives instead: "Rename last."; "Do not make the incumbent the
  oracle for its replacement"; "When hand-authored content meets a generator, stop generating."; "Give
  each field of a definition a reader, or do not ship it."; "Retire a dead path in the change that
  finds it dead."; "Derive routing, timings and census from one source." Read alone, they are a list of
  practices, which the commission excludes ("no new … mandatory practice").
- **Smallest fix.** Add to the legend: "Written in the imperative for brevity. Each says what could
  have been done in this case. None is a rule." Recast the six quoted above in the past conditional
  ("The rename could have come last").

### 3.4 "Never reported" contradicts the research programme, and the body claims another commission's question — **Material**

- **Where.** `README.md:49-53`; `explanations.md:334`; changelog entry, lines 44-46; the new row of
  `docs/research/README.md` ("Answers the question recorded for Operation Excavation").
- **What.** The home of that fact says "A standalone report was not located" and "execution and results
  unconfirmed" (`docs/plans/research-programme.md:95-97`; research README row "no report located").
  "Never reported" is stronger than the record. Saying that this body "answers" Excavation's question
  claims a commission it was not given.
- **Smallest fix.** "…of which no report has been located. This body bears on that question for what
  Saving Grace removed, and no further." Use the same words in all four places.

### 3.5 Research-specific script against a commission boundary — **Minor** (disclose)

`evidence/classify.py` is 51 lines. The commission says: "Do not … build research-specific software to
perform the investigation unless separately authorised." A one-off counting script is probably not what
was meant, but it should be disclosed and not left for a reader to find. **Fix:** one sentence under
"How the work was done and checked" on the hub: "One throwaway classification script was written
(`evidence/classify.py`). Whether that is 'research-specific software' in the commission's sense is for
the Operator." As kept, the script reads `rows.pkl`, which is not in the directory, so it documents the
categories and does not run. `reproduction.md` ("Census") should say so.

### 3.6 Smaller points of standing — **Minor**

- The changelog entry, line 24 ("The Operator commissioned it"), and `README.md:34` state the
  commissioning as fact. Add "as relayed".
- `commission.md:35-39` (Standing): the Crossroads page links the glossary entry for the Operator
  ("confers no architectural authority by itself"). Add the same link.
- `commission.md:79-266`: the commission body is set as headings and body text. Only the Operator's
  instructions and the closing sentence are block-quoted. The Crossroads page block-quotes the relayed
  text. A reader can take "Status: Authorised for research" (line 86) for the page's own words. **Fix:**
  block-quote it, or add under line 79 "Everything from here to 'The dispatcher's own notes' is the
  relayed text."
- `chains.md:329`: "Purpose before proxy, which is binding as Charter's `DIRECTIVE_056`". Say where it
  binds and link the home
  (`docs/context/architect-direction-2026-12-08-purpose-before-proxy.md`; repository governance §
  Engineering directive). It is a directive, not a term that "fits".
- `README.md` question 4 and `explanations.md:160-170` touch authored governance text in Open Packs.
  The draft defers it to Operation Sacred Cows. This is within bounds; no change.

---

## 4. Mechanics

### 4.1 Front matter

All 15 new `.md` pages have `okf_version`, `title`, `description`, `doc_status: draft`, `updated`,
`type: Context`, `kind`, `tags` and `related`. `audience` is present on the six top-level pages and
absent on the evidence pages, as in Crossroads. Every `related:` entry resolves to a page, and every
audience profile exists. File names are lower-case kebab-case.

**Descriptions over 180 characters — Blocking, subject to confirmation.** None of the 567 existing
pages under `docs/` has a description longer than 180 characters. The rule is written down
(`docs/research/independent-lives/researcher-common-brief.md:84`: "`description` at most 180
characters"), and the changelog of 21 December records "Descriptions over 180 characters … Adopted:
trimmed". Whether `dockitty-validate-frontmatter` fails on it could not be confirmed here. Run
`npm run validate` in `site/`.

| File | Length |
|---|---:|
| `README.md` | 264 |
| `chains.md` | 250 |
| `explanations.md` | 243 |
| `evidence/core-records.md` | 240 |
| `chronology.md` | 222 |
| `evidence/chain-t1-doctrine-charter.md` | 199 |
| `docs/changelog/2026-12-22-operation-ancestral-debt.md` | 198 |
| `census.md` | 195 |
| `evidence/chain-t2-relocation-drg.md` | 186 |

**Fix:** trim each to 180 characters or fewer. Changing front matter on a delegate report is allowed by
its own note ("only the front matter and this note are added").

### 4.2 Links and anchors

106 Markdown links checked, including multi-line ones. **All relative links and all anchors resolve**,
including `explanations.md:363` → `./README.md#how-the-work-was-done-and-checked`, which resolves now
that the hub exists.

| Link | Status |
|---|---|
| `evidence/README.md:29` → `./reviews.md` | **Missing file. Expected** (reviews not yet written). It will fail `dockitty-check-links` until it exists. Blocks landing |

There is no Markdown link to another repository in the top-level pages, so nothing is unpinned. Bare
URLs exist in `commission.md:110, 187, 189` (a pull request, an issue and a CI run, inside the relayed
text, and not pinnable) and in code blocks of `evidence/reproduction.md` and `evidence/brief.md`
(GitHub API). These are acceptable. The changelog entry links to `blob/main/docs/research/…`, which is
the house pattern for research pages; the links resolve only after the merge.

### 4.3 Evidence from other repositories cited by identifier only — **Material**

- **Rule.** "Cite evidence by repository, path and commit" (CONTRIBUTING step 6; ways of working §
  Evidence and intent).
- **What.** Commits are cited by short hash, which matches the house style. Decision records, Mission
  records and issues are not: 13 Core ADRs by date-id only (for example "Core ADR `2026-08-22-2`"),
  Charter ADR-0008, -0010 and -0055 with no commit, "Mission 011 / 043 / 044 / 057", "issue 832",
  "Standing Order 5". The page pin (`chronology.md:25`, "read at `fc3e52318e`") does not reach
  `2026-08-22-2`, which left the tree on 5 September (last present at `46ad687de0`), nor the Deciders
  line of `2026-02-23-1` (only in `933849cdd5`). Comparable pages give pinned reference links for
  decision records (`operation-loose-ends-2026-12/history-and-uncertainties.md:149`).
- **Smallest fix.** A "Records cited" table at the foot of `chronology.md`: identifier, repository,
  path, commit, as pinned links. Add one line: "Issue and pull request numbers are
  `open-kitty/spec-kitty` unless stated."
- **Also.** Write "Charter ADR-0008 and Charter ADR-0010" in `chronology.md:107` and "Charter ADR-0013"
  in row 109. Wayfinder has its own ADR-0008 and ADR-0010 (glossary § Identifiers that look alike).

### 4.4 Wayfinder pages named but not linked — **Minor**

`chronology.md:112` (ADR-0004), `113` (source record of 8 December), `115` (ADR-0007), `116` (transfer
proposal § 9); `explanations.md:323-324` (Keystone D8; the ruling of 22 December); `chains.md:96` and
later (CG entries linked to the page, not to the entry anchor, for example
`#cg-mec-001-competing-semantic-authorities`; CG-MEC-005, CG-MEC-017 and CG-PAT-011 to -013 are not
linked at all); `census.md:170-172` (the "a good *index*" quotation is in
`operation-crossroads-2026-12/evidence/x-d-record.md`, not on the hub that is linked). **Fix:** add the
links.

### 4.5 The hub

The hub now exists (written during this review). Against house style (Loose Ends, Crossroads):

| House element | Present? |
|---|---|
| Opening italic note: what it is, the date, who did it, what was and was not run | Yes. It lacks "separate from it but not independent of it" for the delegates. Add |
| Question | Yes |
| Findings in brief | Yes (see 2.1) |
| Pages table | Yes. No row for the reviews page yet |
| Method and limits | Yes |
| Independence of the reviews | **Placeholder** (`README.md:164-166`, "To be completed"). Expected. Blocks landing. It needs: who started each reviewer, same harness, model family and brief or not, which lens was opposed, what each could see, what changed as a result, and the dissent kept |
| Questions for the Architect | Yes (four) |
| Label legend | Missing (2.6) |

The new row in `docs/research/README.md` follows the table's format (link and date; question; "Here: …"
with limits and independence). It already says "reviewers it started, one opposed". Check that against
the reviews when they return. It also carries the Excavation wording of 3.4.

Navigation: the research section is not published. The changelog entry is in `navigation.mjs` and in
the changelog hub. Consistent with CONTRIBUTING § Navigation.

---

## 5. Plain language and concision

### 5.1 Working vocabulary is never explained — **Material**

A first-time reader meets "gate", "ratchet", "floor", "baseline", "allow-list", "lane", "wheel",
"shim", "seam", "oracle", "golden shards", "reds", "re-pin", "the base", "the lineage" and "the
recipe" with no definition. None is in the glossary, apart from one unrelated use of "gate" and three
of "lane". **Smallest fix:** a "Words used here" box of eight to ten lines on the hub, linked from the
top of `chains.md`. For example: "*Gate*: a test that fails the build when a structural rule is broken.
*Ratchet*: a gate that compares against a stored number or list that may only move one way. *Floor*: a
minimum count a gate asserts. *Lane*: the branch a Mission's work is done on. *Wheel*: a Python
package as distributed. *Shim*: a module kept so that an old import path still works. *Oracle*: the
implementation another is tested against. *The base*: Core at `eacde182`, the commit before the
removal."

Abbreviations such as "WP", "CI" and "FR-002" occur only inside quotations. The link text "T1" to "T5"
(`chains.md:62, 111, 201, 335, 384`) and "H1" to "H6" (`explanations.md:58-63`) are working labels.
Write "the delegate's full report" for the first. Say "numbered here, not in the commission" for the
second.

### 5.2 The ten hardest passages, with a plain rewording

1. `census.md:62-65`: "The lane was squashed, then split into seven commits by area on `eacde182`, and
   74 further commits followed: Mission artefacts, closeout after review, and the folds that answered
   continuous integration."
   → "The lane's 708 commits were combined into one, then divided into seven, one per area, on top of
   `eacde182`. Another 74 followed: the Mission's own records, changes made after review, and fixes
   for failing checks."
2. `chains.md:70`: "A shrink-only baseline of 236 reaches into the package's internals, which made
   draining them the unit of progress."
   → "A stored list of 236 places where other code reached into the package could only get shorter.
   Progress was then counted as shortening that list."
3. `chains.md:210`: "A routing stack for continuous integration transcribed across five files:
   removing one registry row 'alone reds about 90 CI-wiring tests'."
   → "The rules that decide which tests run for which change were written out by hand in five files.
   Removing one row from one of them made about 90 tests fail."
4. `chains.md:365-370`: "This history does not choose between its kinder reading (working scaffolding
   a definition-driven executor will want again) and its harsher one (a second representation of the
   incumbent, with the decision still in code). It adds that neither can appeal to use."
   → "Clockwork left two readings open: that these layers were useful groundwork, or that they
   restated the incumbent while the decisions stayed in code. This history does not choose. It adds
   one fact: no recorded Mission used them."
5. `chains.md:372-377`: "this chain supplies history the catalogue lacked: its loop is traced round
   more than once here … Two tests are candidates for the specimen the catalogue lists as unlocated;
   neither is confirmed."
   → "The catalogue describes a cycle and has no history for it. Here the cycle is seen four times
   (January, April, September and October 2026). The catalogue also mentions a test it could not find.
   Two tests could be it (name them); neither is confirmed."
6. `chains.md:403-405`: "'static code, growing tests' holds for the satellites (packs, parity, tests of
   single terms), not for the pipeline's own suite."
   → "Most of the pipeline's tests were written with it, in the first eleven days. The tests that kept
   growing while the code stood still were those around it: packs, parity checks and single terms."
   Also remove the quotation marks, because the phrase is a delegate's and not a source's.
7. `chronology.md:57-58`: "For two more weeks Core's implementation grew, by recorded decision the
   oracle for its own replacement."
   → "For two more weeks Core's implementation kept growing. A recorded decision had made it the
   reference that the replacement would be tested against."
8. `explanations.md:58` (H1): "inside it one decision was made once and implemented twice (the
   activation ledger)".
   → "in that period one decision, the activation ledger, was built in both Core and Charter".
9. `chains.md:164`: "Relations the inline shape could not express went into a 2,223-line Python
   overlay repeating 122 hand-authored edges 'so a pure extractor regeneration never silently
   regresses'."
   → "Some relationships could not be written in the old inline form. They were written by hand a
   second time, as 122 entries in a 2,223-line Python file, so that regenerating the graph would not
   lose them."
10. `census.md:122-127`: "Removal records are 14,233 (the record of removed tests alone is 13,787), new
    baseline and golden data 12,522, a copy of Open Packs content as test fixtures 10,481, the Mission's
    own record 6,945, and regenerated shard timings 6,437."
    → A five-row table (what was added; lines), with "golden data" and "shard timings" each explained
    in half a line.

### 5.3 Concision — **Minor**

- `chains.md` is 461 lines and about 7,200 words. Its table cells run to 650-780 characters. A cell
  that holds a paragraph, several quotations and two labels is hard to read and to diff. Comparable
  pages use labelled paragraphs ("**Evidence.** …", "**Inference.** …"). The smallest change that helps
  is to break each cell at its label, one labelled statement per line with `<br>`, or to turn rows
  into bold-led paragraphs. This also fixes 2.3e and 2.3u.
- Two phrases a newcomer cannot place: "investment in the incumbent" in quotation marks
  (`chains.md:194`; a delegate's phrase, not a term, so drop the quotation marks) and "the specimen"
  (`chains.md:53, 278, 447`; `README.md:93`; say once "the example the commission names").

---

## 6. One authoritative home

- **No long copy of an existing Wayfinder page.** Glossary and catalogue definitions are linked and
  not restated. Earlier research is summarised in a sentence and linked (`chronology.md:29-36`;
  `explanations.md:330-343`). `commission.md` reproduces the commission in full. No source record for
  it exists in `docs/context/`, and the Crossroads body does the same, so this is the house pattern.
  If a source record is added later, the page should shrink to a link.
- **Possible duplicate with the parallel body — Minor.** "The Operator's instructions of 22 December"
  (`commission.md:41-77`) are addressed to both commissions. If Operation Clockwork's follow-up also
  keeps them, the text will have two homes. Agree with that session which page keeps it and which
  links.
- **Agreement with existing pages.** Checked and consistent: ADR-0004 (Accepted 2026-12-01, the
  Architect); ADR-0007 (Accepted 2026-12-16, the Architect); the ADR-0007 quotation at
  `explanations.md:284-285` (present in ADR-0007, quoting the correction of 16 December); Keystone D8
  ("must not infer undertaking semantics from hard-coded Mission Type, step or state identifiers"); the
  ruling of 22 December (a draft source record, "must not become implicitly applied, hard-coded Mission
  Type or step-specific governance"); the 21 December source record's snapshot at `census.md:69-71`;
  "How it came to be so was not read" (Clockwork); "uncorroborated" (Ghost Fleet); Pawl and Claw's
  verdict "in the evidence window".
- **Disagreement with existing pages.** (a) The 18 December correction given as the Architect's
  decision (3.1). (b) "never reported" for Operation Excavation (3.4). (c) "Assurance boundary
  mismatch" called an uncatalogued lead (3.2). (d) The count of 1,973 records against the pull
  request's 1,939 is already in `operation-crossroads-2026-12/capital-inventory.md:634`.
  `census.md:165-167` restates it without the link. Add it (Minor).

---

## Summary by severity

**Blocking**
1. "The Operator" stands for two different role-holders; the August rename decision is in effect
   attributed to the wrong identifiable person (1.1).
2. Nine descriptions exceed the 180-character house limit; confirm with `npm run validate` (4.1).
3. Expected and still open: `evidence/reviews.md` is linked and missing (4.2); the hub's "Independence
   of the reviews" is a placeholder (4.5).

**Material**
4. Accumulation decisions attributed to "the Architect" with no record naming that role (1.2).
5. A motive asserted without evidence, "cheapest that week" (1.3).
6. Four sentences that read as fault (1.4); three inferences about agent sessions (1.5).
7. Causes stated without a candidate label in the short answer and in hub findings 3 to 8 (2.1).
8. "Removal happened whenever a decision asked for it" and "the ruling … that stopped the package's
   growth" are contradicted by the draft's own chronology (2.2).
9. Twenty-four mislabelled or unlabelled statements in `chains.md` and nine in `explanations.md`
   (2.3, 2.4).
10. The 18 December relayed correction recorded as "Decision (the Architect)" (3.1).
11. Eight numbered mechanisms not tied to catalogue entries; CG-MEC-012 not cited; "assurance boundary
    mismatch" misdescribed (3.2).
12. Alternatives and lessons phrased as rules (3.3).
13. "Never reported" for Operation Excavation, in four places, and the claim to answer its question
    (3.4).
14. Core and Charter decision records cited by identifier, without repository, path and commit; one is
    not reachable from the page's pin (4.3).
15. Working vocabulary undefined for a first-time reader (5.1).

**Minor**
Inconsistent role wording and unmarked decision rows (1.6); persona note (1.7); three label
vocabularies (2.6); disclosure of `classify.py` (3.5); "as relayed" in the changelog and hub, the
glossary link and block-quoting on the commission page, the "binding" link (3.6); unlinked Wayfinder
homes and catalogue anchors (4.4); hub italic note and legend (4.5); ten rewordings and cell length
(5.2, 5.3); the shared Operator's instructions and the Crossroads count link (6).
