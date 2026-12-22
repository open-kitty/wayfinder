---
okf_version: "0.2"
title: "Operation Crossroads, evidence: verification of the comparison, hub and experiments pages"
description: "A verifier's check of quotations, statements of standing and numbers on three pages against primary sources, with the errors found. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, verification, comparison, experiments]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the verification of the hub, the comparison and the experiments pages before they were offered (profile `reviewer-renata`; a top-tier model
> of the lead's own model family), 21 December 2026. Its text is unchanged; only the front matter and this note are
> added. The delegate was started by the session's lead with a written brief. It shares
> the lead's harness and brief, not its context or conclusions. It is not independent
> corroboration, and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/766853066813/scratchpad/crossroads/` are the
> research session's scratch space, which no longer exists. What was kept from it is in
> this record: `prep/` and `u1/` records are the pages of this folder, and `definitions/`,
> `x-b/`, `x-c/`, `journeys/` and `u1/mining/` are under [probes](../probes/); transcripts,
> logs and files from directories named `out` are in an archive there, and the traces'
> scratch files in a second. Paths that
> begin `/home/user/` are the session's read-only checkouts of the repositories, at the
> revisions each record names.

# Verification of `README.md`, `comparison.md` and `experiments.md`

*21 December 2026, about 23:10 UTC. Written by a delegate cast as verifier (`reviewer-renata`,
loaded with `spec-kitty agent profile show`). Same harness, brief and session as the lead, so not independent.
Facts are checked, not conclusions. No page was edited.*

**State checked.** The drafts changed while I worked (the lead's edits of 23:00 to 23:01). Line numbers
are those of the 23:01 files, identical to the copies in the Wayfinder working tree. X-E on the experiments
page was left out as asked, except where the comparison leans on it.
`S` = the scratch `crossroads` directory. Core = `core-b1` at `e7ad884e`.

**Coverage.**

- *Quotations.* A script (`S/post-merge/vq.py`) drew all 248 quoted strings of the three pages (many are single
  words or the page's own labels) and searched the records, Wayfinder and Saving Grace's Mission folder.
  230 were found. I traced the other 18: six are titles or descriptions, the rest are the page's own wording, or
  the lead's or designs' texts that I had left out of the search, except the two reported at rows 14 and 38.
  The hits were read for source and speaker; the block quotations and Wayfinder texts were read in context.
- *Standing.* All statements in sections 1, 5, 12, 14 and 15, and in the README.
- *Numbers and labels.* The rows below, 98 claims or groups of claims in all. I estimate the three pages hold 350 to 400
  checkable claims. Not checked: most of section 8, much of section 7's prose, X-B's phase 1 narrative, X-D's per-test classes.

## Errors, by severity

### Would change a reader's conclusion

1. **"In the order that D8's candidate sequence already gives" is overstated** (comparison 60, 12.2; README 78).
   The sequence gives one ordering that bears here: "Reconcile Open Packs and Charter's contract, *then* retire
   hard-coded progression". It does not say to state the control first, or a second lifecycle, and it does not
   mention Events. That order is this research's. *Say:* "contract before executor is the candidate sequence's
   order; what comes first inside that is this session's proposal."
2. **"One generic mechanism" is given as decided** (README 79 to 81; comparison 347, "the decided end state, one mechanism").
   Decided in terms (roadmap section 8): the hard-coded machinery is retired, and materially different lifecycles
   are qualified. "The same generic mechanism" is step 5 of the sequence headed "candidate, not a production
   commission". D8's decided "Core should be a non-preconfigured FSM loop" supports it by reading. Comparison 327 has it
   right; the README and 347 do not. It matters because it is the ground for ruling out a lasting second executor.
   *Say:* "decided: the hard-coded machinery is retired. That one mechanism replaces it is D8's direction as we read it,
   and step 5 of its candidate sequence."
3. **Section 5 leaves out a decided sentence on where the interpreter goes** (comparison 316, "Four texts bear directly").
   D8, decided part: "If a separate transition management capability is later useful, consider it on its own merits."
   The roadmap's section 8 table adds "prefer a dedicated operational module. This is not a decision to create another
   service", qualified by that sentence. Both bear on "beside". The omission runs against B, on a page that corrected
   an omission against A. *Add it as a fifth row.*
4. **Readiness item 3 recommends release wording that overstates what works** (comparison 916). "Accepted only
   with a step named `review`" implies such a Mission is then accepted. No run shows one
   (`surviving-implementation.md` 874: "Nobody has shown one accepted"; `plan` has a `review` step and was refused).
   The code also refuses unless at least one blocking output is declared
   (`acceptance/non_wp_runtime.py`, "Non-WP runtime has no declared blocking artifacts; acceptance refused") and every step is complete.
   *Say:* "is refused unless a step is named `review` and a blocking output is declared; none has yet been shown accepted."
5. **Readiness item 6: "none on log rows" is wrong as stated** (comparison 919). In Core's 863 logs no *state-move* row
   carries `schema_version` (0 of 32,107), but 6,487 of the 27,277 other rows in the same files do (`MissionCreated`,
   `WPCreated` and others, "5.0.0"). Advocate A calls the existence of such a marker what "decides how expensive
   step 4 is". Whether a 4.0.0 reader acts on it I did not check. *Say:* "none on the rows that move a state;
   other rows in the same log carry one."

### Would mislead on a detail

6. **README 124, "11 of 90 ... would transfer ... as they stand".** The criterion and result are "with fixture changes
   only" (X-D outcome; experiments 538). Advocate B made the same slip.
7. **README 75, "fails 50 of its own status tests"** lacks the qualifier this session accepted as F18. 46 failed and 4
   errored; 2 of the 50 are structure and 2 are aggregates; of the 46, 23 are partly the experiment's binding. The clean figure for gaps in the
   file is **23**. Comparison 304 also omits it. **The disposition of F18 (777) prints a sentence in
   quotation marks that is nowhere on the page.** It also touches C1, "44 of 46 ... closed by amending the definition":
   some of the 46 may need the binding corrected, not the file.
8. **Comparison 316, "Neither advocate cited them for that question".** True of three texts. Both advocates quote the fourth
   ("ensure that current Core does not accidentally take over the successor design"): A in its section 4, consideration 1;
   B in section 2, consideration 1, as an argument for a new executor.
9. **"Decision sites" / "places that decide by name", 835** (README 119; comparison 348). 615 of them are every
   `Lane.X` reference, deciding or not (X-A section 4.2, first row "attribute references"). *Say* "decide or refer", as
   comparison 575 and the experiments page do.
10. **Comparison 351, "`is_terminal` is read at 1 site".** One attribute read (`status/lifecycle.py` 429). The function
    of the same name, `status/transitions.py::is_terminal`, is called at three more sites (`lanes/claim_base.py` 182;
    `coordination/status_transition.py` 1532, 1553). Advocate A's scan counted attributes only. The point still holds at 4 against 129.
11. **Comparison 374, "Nine state-dependent surfaces".** No source for nine. X-A's section 4.3 table has 11 rows.
12. **Comparison 762, "one accepted with work packages".** Three of the twenty have an acceptance date and work packages:
    `005-refactor-mission-system` (`research`, 10), `docs-ia-onboarding-overhaul-01KY02JB` (13), `context-docs-refresh-01M7AN3N` (6).
    One is accepted *and merged*, as line 360 says correctly.
13. **Comparison 292, "Use is shrinking: 29 of 120 ... and 10 of 116".** Both figures reproduce. October is left out: 8 of 209.
    So the share was 24%, 4%, 9%; it rose again in November. *Say* "lower than in September".
14. **Comparison 545 maps Advocate A's first stop condition to C4, which does not measure it.** The condition is that the tests stay green
    *only by keeping the state classes*. C4 counts files changed elsewhere before the classes can go. A's third condition does match C4.
15. **Comparison 544, "each the other's option".** B's text is narrower: "evolution *for software delivery*", and then asks whether a
    successor for other work is worth having. The section also omits that each advocate lists further conditions in
    its section 11 (Events' refusal, U-10, the record staying in branches, a cheap port, three standings).
16. **Comparison 748 (12, "weakest"), "Nine of X-B's 24 capabilities were not attempted"** is phase 1 only, as line 359 says.
    Phase 1b then tried dependencies (C13) and phase 2 real places (part of C20).
17. **Comparison 628 to 629, X-E: "'most' is met by eight places under one reading".** By the rule fixed *before* the run it is met by 23
    (286 against 263). Eight is the margin of a measurement added during the run. Give both. The State cell at experiments 53 has the same gap.
18. **Comparison 919, "finds a whole Mission unreadable".** Nearly every command does; `events tail`, `list-tasks`, `session-start`
    and `doctor mission-state --audit` work (state trace 4.2).
19. **The asset classes disagree across pages.**
    - `capital-inventory.md`, "Recommended dispositions", lists under "same, 12 of 41" the governance seam (3), the write discipline
      (10) and the Op record (14), which the comparison classes *Form*, and the Orchestrator's loop (37), which it classes *Substance*.
    - The comparison calls record routing (21) a "shared disposition" (292) and classes it *Substance* (row 21).
    - The inventory's own "assets on which the choice turns" (4, 5, 7, 12, 13a, 16, 17, 20, part of 31, 6) differs from the comparison's
      sixteen: 13 and 17 are in one, and 2, 8, 9, 23, 25 only in the other. Neither page explains it.
    - README 93 lists "the recorded definition" as kept either way; the comparison counts asset 2 among the sixteen. The record is kept;
      what differs is whether its digest is compared.
    - README 94, "nearly all of them the executor": four of the sixteen (2, 21, 37, 41) differ only for other reasons. *Say* "most".
    - README 91, "the two advocates give 25": the class is one reader's, and neither advocate checked it (comparison, section 16).
20. **README 142, "findings checked by the lead at source where they were to be relied on".** README section 5 and the practice log
    (entries 20, 22, 23) show findings passed on before that check. *Say* "many".
21. **README 153, "each correction is dated on the page concerned".** Not found for the dry-run correction
    or for 126 against 132 (`surviving-implementation.md` 132, 872, 879 correct them without a date).
    The table also omits the quotation found in no record, which the comparison admits at 389 to 393.
22. **README 107, comparison 949: "its consequence stated".** The sentence naming `validate`, `publish`, `audit` and `design` is under
    "Coordinator decisions after review cycle 1", not in the Operator's answer. The Operator's text states the
    general effect ("a new id declaring software-dev's steps gets the same guards"). *Say* "stated by the coordinator".

### Labels without a kept transcript

23. **"The lead re-measured all five closures"** (experiments 294, 767) and **"the lead re-ran the identifier check and the tests"**
    (experiments 220). I found no transcript of the lead's for either; the first rests on a note in `designs.md`. The delegate's
    closure files match every figure, and I re-ran the identifier check: 0 hits against 175.
24. **"A parallel path, not an evolved one"** as a hand-back message (comparison 392). No copy exists in the files. The page says
    "by the lead's account", which is right.

### Cosmetic

25. Comparison 31, "Nothing was run for this page", against "[Run, recounted]" at 360.
26. Experiments 4, the description still says "Four small scratch experiments". Five are reported.
27. "19 hunks" (README 118), "20 edits" (comparison 341; inventory 791), "18 hunks ... and one new file" (experiments 459). Explained only on the experiments page.
28. "2,882" (comparison 374, 747) and "2,889" (experiments 447): run, and collected with 7 skipped.
29. README 177: the lead's `init` check also used a wheel, not only the reuse probes.
30. Comparison 779 quotes F20 as "benefit is nil"; the text is "The benefit to those users is nil".

## Every claim checked

"Conf." = confirmed.

### Quotations and standing

| # | Page, section | Claim | Verdict | How checked |
|---|---|---|---|---|
| 1 | Comparison 5 | Roadmap section 8 quotation; Decided; "recorded here and not commissioned" | Conf. | `docs/plans/roadmap.md` 434 to 446 |
| 2 | 5 | ADR-0007 section 4 quotation; Accepted 16 December | Conf. | ADR text, section 4 and Status |
| 3 | 5 | D8 sequence steps 4 and 5; Candidate; "not a production commission" | Conf. | `operational-coordination.md`; handover 271 to 277 |
| 4 | 5 | D8 clarification, quoted; Decided, first-hand | Conf. | Handover 223; page heading |
| 5 | 5 | "Do not presume ... preservation of current Core", step 3 | Conf. | Handover 275 |
| 6 | 5, 15 | "through the appropriate realisation", handover step 4 | Conf. | Handover 276 |
| 7 | 5 | Neither advocate cited the four texts | **Wrong for one** | Item 8 |
| 8 | 5 | "Four texts bear directly" | **Incomplete** | Item 3 |
| 9 | 5, 327 | End state Decided; contract-first order candidate | Conf. | As 1 and 3 |
| 10 | README 2; 6 | "One generic mechanism" decided | **Overstated** | Item 2 |
| 11 | 1; 12.2; README | Order "already gives" | **Overstated** | Item 1 |
| 12 | 4 | "State vocabulary belongs ..."; agreed design of 17 December | Conf. | Disposition record 124 |
| 13 | 4 | "Freeze proposed work ..."; decided, same day | Conf. | Same record 125; roadmap |
| 14 | 12 | Disposition of F18, quoted wording | **Unsupported on the page** | Search of the page; item 7 |
| 15 | 4 | ADR-0008 Proposed | Conf. | Front matter; roadmap |
| 16 | 4, 12.2 | G1, G4, G5, G15 decided and not built; G6 a direction; G11 no decision | Conf. | Charter ADR-0089 "Accepted, 2026-12-18"; `supplying-side.md` gap table |
| 17 | 15 | "Key guards on step ids", recorded Operator decision of 20 December | Conf. | `WP07-...md` 132 to 135; `test_step_keyed_guards.py` 3 |
| 18 | README 3; 15 | "Consequence stated" | **Loose attribution** | Item 22 |
| 19 | 12, dissent | Verbatim | Conf. | Compared by script: identical, 1,463 characters |
| 20 | 12 | 25 findings: 5, 12, 8 | Conf. | Counted in the review |
| 21 | 2 | Nine, three, five, eight by direction | Conf. | Review, "Findings by direction" |
| 22 | 9 | A's three and B's two stop conditions quoted | Conf. | `advocate-a.md` section 8; `advocate-b.md` section 6 |
| 23 | 9 | Their mapping to C1 to C4 | **Wrong for A's first; B narrowed** | Items 14, 15 |
| 24 | 9 | C1 to C5 as the reviewer drafted; C5 stricter | Conf. | Review, section B: same measures and figures, light rewording |
| 25 | 12.6 | Reviewer accepted the two grounds, low firmness | Conf. | Review, Verdict |
| 26 | 6 | X-A's sentence "in full" | Conf. | X-A section 6, last paragraph |
| 27 | 6 | Shorter phrase not in the record | Conf. | Search of `S` |
| 28 | 6 | Saving Grace: R-1 out of scope; C-005 "Lifecycle untouched" | Conf. | `spec.md` 37, 275, 315 |
| 29 | 6 | A: "blocked at step 3 and B is not"; B: "bound exactly as the old one is" | Conf. | Both read in place |
| 30 | 6 | A's and B's "most decisive fact", for and against | Conf. for B; A's wording conf. | `advocate-b.md` 50 to 60; script |
| 31 | 6 | Concessions by each advocate | Conf. | `advocate-a.md` section 5; `advocate-b.md` section 5 |
| 32 | 6, third arrangement | Reviewer's quotations and "where it fails" | Conf. | Review A.2 |
| 33 | 13 | "Do not redesign or implement ..."; "requires a subsequent decision" | Conf. | `commission.md`; dispositions file |
| 34 | README 1 | Four quotations of commission and dispositions | Conf. | Same |
| 35 | 2, 12 | Prior leaning "moderate"; first statement "with moderate firmness" | Conf. | `lead-prior.md`; `lead-comparison-notes.md` 112 |
| 36 | 2 | Leaning written before either advocate reported | Conf. | File times 22:26:41, 22:37:14, 22:37:21 |
| 37 | 3 | Lead's first statement: "are replaced, not adapted" | Conf. | Notes, 1(6) |
| 38 | 12 | F20 "benefit is nil" | Shortened inside quotation marks | Item 30 |
| 39 | 14 | "None of this is needed for what 4.0.0 offers" | Conf. | State trace 8.3 |
| 40 | README 4; 2 | Reviewer "a different model of the same family" | Not checkable | The review says only "same harness, model family" |
| 41 | Experiments | Hypotheses and criteria of X-A to X-D as written | Conf. | `designs.md`; X-A's "Refutes" is paraphrased fairly |
| 42 | 14 | Readiness declares no gate; no "must" or "blocker" | Conf. | Read; word search |
| 43 | 12, 13 | No design of the successor | Conf. | Read: dispositions, order and measurements only; Q2 and Q4 marked "only after a decision" |

### Numbers

| # | Page, section | Claim | Verdict | How checked |
|---|---|---|---|---|
| 44 | 3 | 59 rows: 18, 17, 24; 41 assets: 12, 13, 16; 19 follow and 5 do not | Conf. | Table recounted by script, lists identical |
| 45 | 3 | Dispositions as the advocates gave them | Conf. on rows read | Both tables read against it; no wrong verb found |
| 46 | 6 | `prepare_transition`: four call sites, two files | Conf. | `grep`: `status_transition.py` 1720, 2091; `emit.py` 1028, 1138 |
| 47 | Several | 372,964 lines in 961 files; tests 1,083,922 in 3,647 | Conf. | `wc -l` |
| 48 | 6 | Saving Grace removed 28% | Conf. | 514,707 in RC9 to 372,964: 27.5% |
| 49 | 16 | Landing 39,995 lines, 254 issue numbers | Conf. | `wc`; distinct `#nnn` counted |
| 50 | 6, 9 | 2,057-row table | Conf. | `wc -l tests/status/fsm_parity_baseline.jsonl` |
| 51 | 9 | Twelve command-level guards | Conf. | 12 `_guard_*` in `tasks_transition_core.py` |
| 52 | 9 | 4 of the step's 147 test files mention them | Conf. | 147 files; my search on five names also gives 4 |
| 53 | 9 | About eleven state-level conditions, none consulting a state | Plausible | `wp_state.py` read in part; states choose which condition applies, also through `REVIEW_REF_REQUIRED_EDGES` |
| 54 | 4 | File guards 10 moves, code 15; 27 edges in the file | Conf. | File expanded: 27 edges, 13 entries, of which 7 guarded; the 10 and 15 from X-A 4.4 |
| 55 | 4 | Of 50 not passing, 46 were guarantees | Conf., **qualifier missing** | Classification file; item 7 |
| 56 | 9 | 151 rows diverge | Conf. | X-A 4.4 |
| 57 | 6; README | 835 before, 837 after; none removed | Conf.; **"decide" too strong** | `enumeration.txt`; X-A 5.1; item 9 |
| 58 | 7 | 615 references in 71 files | Conf. | Recounted by syntax tree |
| 59 | All pages | 615, 619, 638 labelled by method | Conf. | `capital-inventory.md` 1016; `surviving-implementation.md` 728, 737, 878. Inventory 219 gives 638 without the method beside it |
| 60 | 6 | `is_terminal` 1 site; 129 comparisons | **First wrong**; second conf. from A's record | Syntax-tree count; item 10 |
| 61 | 6 | First unit through in 17 minutes; 79 minutes in all | Conf. | X-A `TIMELOG` |
| 62 | 6 | 20 edits; 19 hunks | Conf., two counting rules | `grep -c '^@@'` gives 19; experiments 402 explains |
| 63 | 6 | 2,882 real status tests | Conf. | 2,832 + 46 + 4 |
| 64 | 6 | Nine surfaces wrong or refusing | **Unsupported** | Item 11 |
| 65 | 6 | 34 modules and 10,984 lines | Conf. | Advocate B's kept output |
| 66 | 6 | 182 modules and 64,323 lines | Not re-run | Review F11; script present, needs module names |
| 67 | 6 | 97.3% of Missions | Conf. | 1,033 of 1,062, recorded use |
| 68 | 6 | 12 `research` and 8 `documentation`; one merged 16 November | Conf. | `meta.json` recounted |
| 69 | 12 | "One accepted with work packages" | **Wrong** | Item 12 |
| 70 | 3 | 29 of 120; 10 of 116; "shrinking" | Figures conf.; **trend overstated** | `meta.json` by month; item 13 |
| 71 | 7 | 480 of 615; 40 files; 3,986 in tests | Conf. to source | `advocate-a.md` sections 2 and 4 |
| 72 | 7 | X-B: 175 identifiers, 34 keys, 7 operators | Conf. | Check re-run for 175; the rest from the record |
| 73 | 6, 12 | Nine of 24 capabilities not attempted | Conf. for phase 1 only | X-B's table: 10, 5, 9; item 16 |
| 74 | README 3; experiments | About 1,100 lines | Conf. | 1,130 (798, 196 and 136) |
| 75 | Experiments | Phase 2 closures and adapters | Conf. | The ten JSON files; X-B section 2 |
| 76 | Experiments | 107 forks in 300 rounds, none in 60 | Conf. | `race.txt` |
| 77 | Experiments | 9,473 passed; 1 failure; 2 and 366 also on B1 | Conf. to source | X-A 4.4: 3,445 + 6,028 |
| 78 | README 3 | 11 of 90 "as they stand" | **Wrong wording** | Item 6 |
| 79 | Experiments | X-D: 11, 37, 42; strata; 12%; 3,346 of 24,003 | Conf. | X-D record; strata sum correctly |
| 80 | Experiments | Nine breaks, eight tests, results | Conf. | `breaks_table.md` |
| 81 | Experiments | 72 scenarios, 21 files; 1,973 register entries | Conf. | Counted |
| 82 | Experiments | X-C: 32,107 moves, 7,458 refused, 6,743 for one key | Conf. | State trace 3.2 (7,181 + 277); 32,107 recounted |
| 83 | 14 | 863 logs fold the same under 12 and 13 | Conf. | `f12.json` and `f13.json` are identical, 863 each |
| 84 | 14 | Five of six types refused for one field | Conf. | Field present in five files at v0.3.0; surface trace; the lead's transcript covers `software-dev` only, and the inventory says so |
| 85 | 14 | Pull request 8406 open and unmerged | Conf. at 23:02 UTC | GitHub API |
| 86 | 14 | `force` set from Events' answer on backward moves | Conf. | `tasks_transition_core.py` 374 to 394 |
| 87 | 14 | Schema version: none on log rows | **Wrong as stated** | Item 5 |
| 88 | 14 | Whole Mission unreadable on one row | **Overstated** | Item 18 |
| 89 | 14; README | Step position lost in a fresh clone; no committed work lost | Conf. | The lead's run-loss transcript, part A |
| 90 | README 3 | A check cannot be satisfied for an undeclared file | Conf. | `lead-check-publish/transcript.txt`; `_presence_filenames_for` looks only for declared patterns |
| 91 | 14 | Mission accepted only with a `review` step | **Overstated** | Item 4 |
| 92 | 15 | `kernel/event_log_append.py` schedules its own retirement | Conf. | Its header |
| 93 | 10 | X-E: 286, 271, 242, 187, 96 of 272, 81 | Conf.; **margin incomplete** | X-A record E.3, E.3a, E.4; item 17 |
| 94 | 10 | Design saved 22:38:40, run started 22:39:00 | Run start conf.; save time not checkable | `TIMELOG`; the file was edited later |
| 95 | README 5 | Seven corrections, each fact | Conf. on six; the counts and rulings above, `orchestration.md` section 2 and its kept controls | Recovery on restart read in the page only |
| 96 | README 5; 16; experiments | Four of five experiments had a flawed criterion | Conf. | `designs.md` notes; X-A section 3. The four are X-A, X-B, X-C, X-E on all pages |
| 97 | 6 | An RC9 project carried to a landing on a copy | Conf. to the trace | State trace 6.2; journey J8's transcript ends with its log intact. I did not read it through |
| 98 | Links | Files and in-page anchors of the three pages | Conf. | Script: 127 anchors, none broken; all files exist in Wayfinder |

**What I did not do.** I ran no journey and no test, and did not re-run X-A, X-D or X-E. "Conf. to source" means the
page matches the delegate's record, not that the record was reproduced.
