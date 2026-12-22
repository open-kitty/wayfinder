---
okf_version: "0.2"
title: "Operation Crossroads, evidence: verification of the implementation and inventory pages"
description: "A verifier's check of code citations, run labels and numbers on four pages against Core's source and the kept transcripts. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, verification, implementation, inventory]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the verification of the surviving-implementation, inventory, orchestration and supplying-side pages (profile `reviewer-renata`; a mid-tier model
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

# Verification: implementation pages of the Operation Crossroads draft

Verifier delegate of the research session, profile `reviewer-renata` (loaded). Same harness, model family and brief as the authors: not independent. Read-only; the pages were not edited. 21 December 2026.
Draft folder: `.../crossroads/draft/operation-crossroads-2026-12/`. Core: `e7ad884e` (`core-b1`), RC9 `core-rc9`, pre-remediation `eacde182`.
Pages: SI = surviving-implementation.md, CI = capital-inventory.md, OR = orchestration.md, SS = supplying-side.md.

Verdicts: C confirmed, W wrong, U unsupported, O overstated, NC not checkable.

## Errors by severity

### Would change a reader's conclusion
- E1. SS, "Reducers" (about line 598, a passage marked corrected): "Core imports `reduce_parsed` for its decisions, and `status.reduce`, which checks names, only to write `status.json`." W. `status.materialize_snapshot` runs the name-checking `status.reduce` (`status/reducer.py` 402-450, `_snapshot_from_parts` -> `reduce_shared_state`) and feeds decisions: `consolidation/reconciliation_claim.py:258`, `reconciliation_bound.py:559`, `wp_evidence.py:1373`, `approved_attestation.py:151`, `orchestrator_api/consolidation.py:748,832`, `upgrade/checkout_guard.py:141`. Right wording: "Core folds typed rows with `reduce_parsed` (`reducer.reduce`); `materialize_snapshot`/`materialize`, which landing, review evidence, attestation and upgrade decisions read, go through the name-checking `status.reduce`." A reader would otherwise think an open inner fold covers Core's decisions. `trace-lane3.md` line 123 is the source of the error.
- E2. SI "In short" bullet 1 ("It refuses by name whatever it does not execute"), section 2 table, section 4 last paragraph, section 5 "What Core cannot execute, it refuses by name". O. The page's own section 3.2 lists four things accepted and not acted on (`role`, `content`, `substeps`, blocking inputs); CI card 1 lists a slightly different four (with `requires_substantive_spec`, without `substeps`); CI "Refusing what is not executed" says extra files are carried in silence (X-A). Right wording: "It refuses fields it does not know; a few fields it accepts are not acted on, and extra files are ignored."
- E3. SI section 4, "none of the six built-in guard ids in Charter's contract exists in B1's source [Read, by search]". W. `spec-kitty-pre-review` is in `specify_cli/review/gate_bindings.py:44` (`PRE_REVIEW_GATE_BINDING`) and `review/gate_registry.py:52`; CI asset 9 and X-A's record say so. Right wording: "no reader of a lifecycle or guard file exists; of Charter's six built-in guard ids only `spec-kitty-pre-review` appears, as a hard-coded constant." (The other five: grep count 0; `review-ref` hits are unrelated text.)

### Would mislead on a detail
- E4. SI section 4, "Any module under `specify_cli.status` or `specify_cli.core` brings about 58,000 lines". W for `core`. Fresh-interpreter measurement: `specify_cli.core` 31 modules / 6,103 lines; `core.constants` 6,201; `core.governance_provider` 6,535 (CI card 3 itself says 6,535). True for `status` and for `core.dependency_graph`.
- E5. SI section 6, last row: "This page: 115 Python files". W (stale). 113 Python (132 files); 115 only when a rename counts as delete plus add, as the fourth column of the same row says.
- E6. SI section 4 table and bullet: "19 names ... A fixed file must exist" and "the other names with a fixed file behave alike when that file is undeclared". O. 19 keys in `STEP_GUARDS` is right, but `analyze` (report currency) and `gathering` (source count) require no fixed file (`GUARD_COVERS` comment); `generate` computes `docs/**/*.md` whatever the definition declares (`_has_generated_docs` in `gather_artifact_presence`), and `tasks.md`/WP files are always gathered (`guard_required`), so those are not stuck. Right wording: "the guards that look for one named file (spec, plan, research, findings, report, gap-analysis, audit-report, release) ..."
- E7. SI section 6 row 1 and CI card 11: "The probe used two rows" / "a probe of two rows". W: three rows, two with unknown names (`l3-scratch/pair.py`, `mk(1..3)`; SS and experiments say three). SI's row also still describes the supplying page as saying both folds are closed; that page is now marked corrected.
- E8. CI card 6 "X-A, as built, did not change this machine" and "Contradictions" table "without touching the primitive". O. `x-a.patch` edits `status/wp_state.py` as built (a `SuppliedState` class and a branch in `wp_state_for`, about 43 lines; the measurement mode is a further 95). Right wording: "did not change the eleven state classes or their moves; it added a state class and a branch in the same file."
- E9. CI section 3 intro: "T2 names its rows (the first nineteen)". W: the table has 38 rows; T4's twelve are rows 19-30 and T3's eight rows 31-38, so T2's are the first eighteen.
- E10. CI card 29 and "What this says about assets 4 to 7": "46 tests of real refusals failed" / "the 46 refusals still have to be stated". O. Of the 46, 23 are undeclared refusals; 23 are a differently defined condition, under which legitimate verdicts are refused (`x-a/testruns/table-mode-classification.md`). Right: "46 tests of real guarantees failed, half of them undeclared refusals."
- E11. SI section 2 journeys, J4: `research` and `documentation` "are now refused because they have no step named `review`". O: the B1 transcript also refuses them for path conventions and uncommitted files (`j4/b1ref/transcript.txt` 859-904, 2183-2223). Say "refused for, among other things, ...".
- E12. SI section 5 row 1: "Three definitions written for this research". Imprecise: the three refused in the progression trace are `field-survey` (rewritten from Core's test fixture), `architectural-research` and `retirement`; the research's `software-delivery` never reached acceptance (`trace-lane2.md` lines 22, 175-180).
- E13. SI section 4, `design` deadlock, and section 5 "Two names, three runners" [Run]: run claimed, no transcript kept for `design` (only the trace and a prompt file in `lane1-scratch`). `publish` has one.
- E14. SI section 5 "What works": the conflict remedy "points the reviewer at the resolution itself". O: the lane trace says only the prompt file does; the range printed on screen does not show it, and the printed remedy omits a step (`trace-lane4.md` section 2.4).
- E15. OR correction note: "the only mention of `last_actor` is the line that reads it". O: also in the shipped skill and contract reference under `src/` (SI 3.1 says so). Say "the only mention in Core's Python source".
- E16. CI asset 11 (table row): "neither X-A nor X-B can record an open state name durably". O for X-B: its refusals were from Core's `Lane` type and, in the Events probe, an unregistered event type; it did not try an open state name on a lane row through Events. X-A did (patched Events).
- E17. CI asset 4 "For Missions with work packages the cursor is hardly used". O: the cursor still drives the planning steps before packages exist.

### Cosmetic
- SI section 5 drift check "cannot fire [Run]": established by reading (`engine.py::existing_template_path`, `runtime_bridge_io._recorded_run_template`); the run shows only that edits took effect.
- SI section 6 "The lead's check ran the two cases": `probe.sh` ran three (clone; run directory only; whole runtime).
- SI section 4 count classes "440 / 273 / 195 / 111" omit migration 68 and other 13; RC9 unambiguous total is in the count file (1,205).
- CI card 9 "100 lines": 98. CI card 11 "parser and summary know only eleven names": the parser knows eleven, the summary counts nine. CI card 26 repeats T4's "eleven of twelve valid for any git landing; three git or Python specific" without saying two of the three are inside the eleven.
- "37,718 test functions": my grep gives 37,818, X-D 37,657; method-dependent.
- CI X-A "20 edits": the patch has 18 hunks in the 11 existing files as I count `@@` headers (record says 20).

## Claims checked

| Page, section | Claim | V | How checked / correction |
|---|---|---|---|
| SI In short | no supplied progression, lifecycle, guard executed | C | reader fields; X-A record |
| SI In short | refuses whatever it does not execute | O | E2 |
| SI In short, 1 | 28% fewer lines than RC9 | C | find + wc |
| SI 1 | sizes RC9/main/B1 (files, lines, test files) | C | find/wc; git ls-tree and grep -c on eacde182 |
| SI 1 | package table (5 rows) | C | find/wc per package |
| SI 1 | what stayed (6 rows; 57 lines; wp_state identical) | C | diff -rq, diff -r |
| SI 1 | one migration added; nine skills | C | comm; PR body |
| SI 2 | 132 files, 113 Python | C | git diff --name-status |
| SI 2 | 11 states, 29 moves, 11 GuardContext fields | C | imported on B1 build |
| SI 2 | Events pins | C | three pyproject files |
| SI 2 | main column: no unknown-field code; acceptance module unchanged; stricter rows; Charter asked | C | git show/grep/diff eacde182 |
| SI 2 | "two small corrections in each" (places, consolidation) | C | diff; lanes has one correction and one import swap |
| SI 2 | RC9 type unlisted; `lanes.json is required` | C | j5/rc9 transcript |
| SI 2 journeys | J1 same event log; waiver suffices alone; changelog silent | C | state diff; j1 transcripts; grep changelog |
| SI 2 journeys | J1L same; J3 differences; J7 1.40.0/2.0.0, same outcomes | C | exit sequences, success/error codes |
| SI 2 journeys | J2 bypass and stale claim; J6 traceback and doctor | C | j2, j6 transcripts |
| SI 2 journeys | J4 refusal cause | O | E11 |
| SI 2 J8 | finished Mission unchanged; salvage landed; refusal text | C | j8-b1 transcript (checksums, exit codes, consolidate 0) |
| SI 4 | 722 lines; about 9,300 | C | wc |
| SI 4 | implement/review/accept/analyze literals; WP prompt | C | mission_runtime_shape, prompt_builder, non_wp_runtime |
| SI 4 | 19 names, fixed file | O | E6 |
| SI 4 | publish held with file present | C | lead-check-publish transcript |
| SI 4 | design held | U | E13 |
| SI 4 | `implement` passed over, RC9 too | C | j5 rc9 and b1ref |
| SI 4 | WP07 lines 132-135 and quoted coordinator note | C | file read; the quoted note is line 136 |
| SI 4 | guard ids absent | W | E3 |
| SI 4 | count table 1,100/158, 1,838/242, 2,246/330, 638/635 | C | re-ran count_literals.py on both |
| SI 4 | import table | C | re-measured; modules one lower than stated in four rows, lines exact |
| SI 4 | "any module under status or core" | W | E4 |
| SI 5 rows | unfamiliar type refused at accept | C (E12 wording) | lane2 out, j4, j5-b1 |
| SI 5 rows | names carry checks | C for publish, U for design | |
| SI 5 rows | edit not noticed | C | lead-check-triage transcript; drift label cosmetic |
| SI 5 rows | five of six refused in v0.3.0 | C | lead transcript (software-dev); trace only for six and for stripped load, scratch project state kept |
| SI 5 rows | PR 8406 state, issues 8389/838 | NC | no web read |
| SI 5 rows | blocked bypass; done with nothing landed; same code RC9 | C | j2; trace-lane4; diff of the function |
| SI 5 rows | landing outside tool; #4277 comment | C | trace-lane4 2.5; baseline.py:678 |
| SI 5 rows | unknown row; close --discard backup ref | C | xc-transcript exit=124; refs/spec-kitty/discarded in work/unknownrow |
| SI 5 rows | lost position; stale claim; Op "governed" | C | lead-check-runloss; j2; dispatch help string |
| SI 5 guarantees | table (both columns) | C | transcripts above |
| SI 5 strengths | declared files; one way in; upgrade | C | as above |
| SI 5 strengths | conflict remedy | O | E14 |
| SI 5 | quoted Operator words | C | commission.md |
| SI 6 | removed tests 1,973 / 1,939 / 51 | C | recounted JSON |
| SI 6 | dry-run does mention in-flight | C | j8-b1 lines 628, 746 |
| SI 6 | UPGRADE_ON_MISSION_BRANCH explanation | C | checkout_guard.py |
| SI 6 | 176+44=220, 161+44=205; 638 vs 619 | C | re-measured |
| SI 6 | probe rows; files-differ row | W | E7, E5 |
| CI 2 #2, #7, #10, #12, #17, #29 evidence | digest, one door, append, zeros, landing, five guards | C | code, X-A/X-B records (#29 wording E10) |
| CI 2 #4 | two files left alone by X-A; cursor hardly used | C / O | patch; E17 |
| CI 2 #5 | X-A can go round | C | patch hunk in decision_mapping |
| CI 2 #6 | new code decided in both | C | patch, X-B 2.3 |
| CI 2 #11 | neither can record open name | O | E16 |
| CI cards 1-3, 9, 14 | line counts 827, 371, 498, 98, 6,362, 2,067, 786 | C (98 vs 100) | wc |
| CI cards 6, 11 | X-A untouched machine; two rows | O / W | E8, E7 |
| CI X-A table | 20 edits/11 files, 265 lines, 17 and 27 min, 835/837, 125/34, 46+2+2 of ~2,880, 9,473 | C | x-a RECORD, patch, TIMELOG, testruns (hunk count cosmetic) |
| CI X-A | lead repeated on both builds | C | x-a/lead-recheck |
| CI section 3 | row split | W | E9 |
| CI X-D | 90; 11/37/42; 29; 5; 0 of 40; 14%; nine breaks and neighbour counts; 8+3+1 of 12; two without home; 37 and 9 | C | x-d RECORD, breaks table |
| CI estate | 3,647 files, 1,083,922 lines, 72 scenarios in 21 files | C | find/wc/grep |
| CI estate | 37,718 functions | NC | method-dependent; shares and times not rechecked |
| CI corrections | contradictions rows (coupling, legality, Lane, lifecycle 27 and 5, lost run, cause) | C | except E8 |
| CI "not capital" | 786, 2,067, 356, builder with no caller | C | wc, grep |
| CI "shows" 1-4, 6 | 48/11; ten assets; planner 130 via enum (static) | C | records; static figure read from card only |
| OR correction | one cause; `_enters_lane` identical; control table | C | diff; orchestrator-probe transcripts |
| OR correction | restart: null, stalled, both hosts | C | orphan-rc9/b1.txt |
| OR correction | only mention of last_actor | O | E15 |
| OR 2 | size 29/4,125; 18/2,927; 14 fixtures; loop.py 954 | C | find/wc |
| OR 6 | 6,491/6,230/6,495 lines; 27/26 verbs; 1.40.0/2.0.0 | C | wc; --help on both builds |
| OR 6 | byte-identical files | C | diff |
| OR 6 | accept recorded then exit 1 on mission_id | C | acc3.json, meta.json accepted_at |
| OR 6 | four doc pages; merge-mission; quotations | C | grep and read docs at e7ad884e |
| OR 6 | 139 passed, 9/1, timings | NC | not re-run; suite log not reread |
| SS note, corrected rows | reduce_parsed accepts foreign names; three rows | C | re-ran pair.py |
| SS corrected "Reducers" | reduce used only to write status.json | W | E1 |

## Promised corrections
One cause, restart recovery, WP07 ruling, 132/113 and the lost-run cases are present. Remaining old text: SI section 6 "115 Python files" (E5); SI section 6 row 1 still reports the supplying page's old statement (E7). SS table row "Continuity ... reachable only through rows already coerced" is unmarked, though the note below it corrects it. Orchestrator "missing move into approved" survives only as the described old error.

## Coverage
About 110 claims or claim groups checked. I did not count the claims in the listed sections; they run to several hundred, so this is a sample: all rows of SI section 5 and 6 (bar the web items), the named dispositions, and the figures most rests on. Not checked: recorded-use figures (Missions, moves, percentages), test-estate shares and timings, most Coupling figures on CI cards, SI section 3 (not in scope), verbatim refusal texts beyond those named above.

Bias: I looked for errors, so read the O verdicts as wording risks, not findings of fact against the conclusions.
