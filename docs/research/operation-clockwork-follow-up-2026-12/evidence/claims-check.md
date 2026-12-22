---
okf_version: "0.2"
title: "Clockwork follow-up, evidence: the claims check of the draft"
description: "A verifier's check of the draft's statements against code, transcripts and Wayfinder records, with the faults found and the claims confirmed. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, clockwork, review, verification]
related:
  - research/operation-clockwork-follow-up-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Clockwork follow-up research session: the claims verifier (a general-purpose delegate with no side to argue; it checked the draft at commit `85b5a7f`, before the pages were revised), 22 December 2026. Its text is unchanged
> unless this note says otherwise; the front matter and this note are added. The delegate was
> started by the session's lead with a written brief. It shares the lead's harness, model
> family and brief, not its context or conclusions. It is not independent corroboration,
> and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/948274972839/scratchpad/` are the research session's
> scratch space, which no longer exists. What was kept from it is under
> [probes](../probes/README.txt): `trials/wp/` as `probes/journeys-work-packages/`,
> `trials/nw/` as `probes/journeys-without-work-packages/`, `trials/lead/` as
> `probes/lead/`, `trials/composition/` as `probes/composition/`, `phase2/l3-probes/` as
> `probes/events/`, `phase2/census/` as `probes/census/`; transcripts and outputs are in
> an archive there. The `recovery/` digests of existing Wayfinder pages were not kept:
> the pages themselves are the record. Paths that begin `/home/user/` are the session's
> read-only checkouts of the repositories, at the revisions each record names.

# Claims check: Operation Clockwork, follow-up (Wayfinder `85b5a7f`)

**Who wrote this.** A claims verifier started and briefed by the research
session's lead. I share its harness and model family. I am a separate context,
not independent corroboration. I edited no file in any repository. I re-ran no
journey and no probe; every check below is a read of source, a recount, or a
read of a transcript the session kept.

**Scope.** `README.md`, `responsibility-map.md`, `receiving-seam.md`,
`events-coupling.md`, `journeys.md`, `orchestrator.md`,
`options-and-sequencing.md`, the changelog entry and the new row in
`docs/research/README.md`. The `evidence/` files were compared with the
delegates' originals for fidelity only.

**Result in one paragraph.** The figures, line citations and run observations
are in good order: about 110 claims checked and confirmed (section E). The
faults are of four kinds. (1) Two statements have no support in the cited
source: "as on RC9" and a quotation attributed to "the direction". (2) Several
headline sentences say more than the pages' own evidence: "nothing else", "no
record", "the only adaptation", "then only at", "cannot be accepted". (3)
Standing: the README promises that a relayed disposition is called relayed and
that direction is cited to the Wayfinder record with its standing; the pages
do neither consistently, and one sentence calls a relayed order "decided". (4)
Method statements describe as done two things not done at this commit, and one
lead re-run has no kept transcript.

Sources are cited as `repo:path:line`. `core` = `/home/user/open-kitty/spec-kitty`
at `fc3e5231`; `ev12` = the installed `spec_kitty_events` 12.0.0; `ev13` =
`/home/user/open-kitty/spec-kitty-events` at `2cc55e8e`; `wf` =
`/home/user/wayfinder` at `85b5a7f`; `T:` = a file under
`/tmp/claude-0/s/948274972839/scratchpad/trials/`.

---

## A. Wrong, unsupported or overstated

Ordered by how much a hostile reader could make of each.

| # | Page, section | The sentence | What the source says | Sentence I would accept |
|---|---|---|---|---|
| A1 | journeys §11 | "An unknown lane given to `transition` produced a Python traceback and no envelope, **as on RC9**." | The runner says the opposite of a comparison: "J7 unknown lane through the API: not written up … cannot compare" (`T:wp/REPORT.md:719`). Crossroads did see it, but "Run after the merge", on `e7ad884e`, not RC9 (`wf:docs/research/operation-crossroads-2026-12/experiments.md:128-140`). | "…and no envelope. Crossroads saw the same at `e7ad884e` (experiments, X-C); RC9 was not compared." |
| A2 | events-coupling §2 | "The direction is that Events \"records, and keeps the record consistent\" and holds no authority over transitions" | The quoted words are in no Wayfinder record (`grep` over `wf:docs` finds them only on this page and in the delegate's file). They are a shortened form of Events' own `COMPATIBILITY.md:34`: "Events records outcomes and keeps the record consistent; it does not decide which Mission transitions are legitimate." The delegate attributes it correctly (`evidence/provider-and-events-contracts.md:593`). | "Events' own compatibility notes say \"Events records outcomes and keeps the record consistent; it does not decide which Mission transitions are legitimate\"; the Wayfinder direction of 18 December \"distinguishes transition legality from record consistency\"." |
| A3 | options §6 | "**The decided order is**: Charter's provision; Core's receiving end; real undertakings qualify the composition; retention or reconstruction decided from the evidence." | Wayfinder gives this order as "as relayed in the handover's section 5 and endorsed by the Operator", with "no separate first-hand confirmation by the Architect of each row" (`wf:docs/plans/roadmap.md:587-614`; `wf:docs/architecture/domain/operational-coordination.md:468-477`). The five-step sequence it belongs to is headed "*Candidate*" (`:443`). | "The order, as relayed on 22 December and endorsed by the Operator, is: …" |
| A4 | journeys §3 | "At create: … 21 requests. **Then only at** `agent action implement` and `agent action review` … two requests each." | True of journey G1 only. In G1n every advancing `next` that issued a step asked too: "57 requests: 21 at create, then 2 for every `next` call that issued a step (14 calls …)" (`T:wp/REPORT.md:227-230`); likewise G7 (`:671`) and `charter context` (`:579`). The responsibility map's diagram and journeys §9 and §10 say so themselves. | "In G1: 21 at create, then two at each `agent action implement` and `review`. Where `next` hands a step on, it asks as well (G1n: 14 calls, two requests each)." |
| A5 | journeys §2 | "adapted copies of Crossroads' journey scripts; **the only adaptation** is that a project is connected to Charter where the originals supplied a definition locally" | The work-package runner also added a logging proxy and wider snapshots to `lib.sh`, and wrote new scripts (`g1n-phase2/3`, `g2c`, `g2d`, `g3x`, `g3y`, `g4`, `g5`, `g5b`, `g6`, `g7-ext`) (`T:wp/REPORT.md:54-57`; `T:wp/scripts/`). The other runner used no Crossroads script: `n1` to `n6c` and two pack builders are its own (`T:nw/scripts/`). The page's next bullets contradict the sentence. | "The work-package runner used Crossroads' scripts with the supply step replaced by a connection to Charter, a logging proxy and wider snapshots, and added scripts of its own; the other runner wrote its own scripts and probe packs." |
| A6 | README §3, first bold line; options §1 | "**The definition reaches a list of steps and nothing else.**" | The pages show more: the definition selects the blocking-output check (seam §6, first row), supplies prompt text read at issue time (journeys §9), `path_conventions` that acceptance enforces (`T:nw/REPORT.md:115`), `requires_substantive_spec`, the `implement` switch (map §1). `core:src/runtime/next/mission_definition.py:28-45` lists what is executed. | "The definition reaches the run of steps: their order, prompts, declared outputs and path conventions. It reaches no state, edge, guard, role or ending of the work-package machine." |
| A7 | README §3 ("have no record"); map row "Fulfilment and terminality" ("completes only in clone-local run state"); events §5 | "An undertaking's own completion, closure and outcome have no record." | Journeys §4 on this record lists a tracked trace: "a `terminal` line in the Mission's event file". `mission-events.jsonl` is tracked and committed by `next` (`T:nw/REPORT.md:411`), and holds `decision_kind: terminal, mission_state: done` (`T:nw/out/n1/state/05-end.txt:131`). `MissionRunCompleted` exists as a run event (`core:src/runtime/next/_internal_runtime/engine.py:323`). | "No event states an undertaking's completion, closure or outcome. The only tracked trace is the `next` invocation line that answered `terminal`; the run's completion event is clone-local." |
| A8 | options §7, C1 | "two of the three cannot be accepted, and none reaches a terminal state" | `plan` was not accepted either: exit 1 for a dirty tree and path conventions, and "Undetermined: whether plan's acceptance passes once the tree is clean and `docs/` exists; not tried" (`T:nw/REPORT.md:189,198`). The sentence implies the third can be. | "two of the three are refused for the missing `review` step; the third was not accepted in the run either, and whether it can be was not tried" |
| A9 | orchestrator §5; options §8 (Core table) | "The README and Core's guide describe 0.1.3 and send readers to an index that serves 0.1.0 to 0.1.2"; "The Orchestrator guide: install 0.1.3 from the index" | The Orchestrator README sends readers to GitHub Releases, "not on PyPI (0.1.3 and earlier remain on PyPI)" (`spec-kitty-orchestrator:README.md:35-37`). Core's guide says "pipx install spec-kitty-orchestrator" from PyPI and names 0.1.3 as the version checked; it never says "install 0.1.3" (`core:docs/guides/how-to/collaboration/run-external-orchestrator.md:25,75-85`). The headline "0.1.3 has never been released" is flat; the page's own limit says Release objects could not be listed. | "No tag `v0.1.3` exists; PyPI, as the delegate read it, serves 0.1.0 to 0.1.2. The README says 0.1.3 remains on PyPI; Core's guide names 0.1.3 beside a PyPI install command. GitHub Release objects were not listed." |
| A10 | journeys §5 | "Four steps, `frame`, `investigate`, `challenge` and a last step. **Variants differ in one step name**" | The `specify` variant is five steps, `frame, specify, plan, tasks, publish|conclude`, and differs in three names and in length (`T:nw/REPORT.md:332,336`; rows of the table at `:329-338`). | "Variants differ in one step name, except the `specify` variant, which is `frame, specify, plan, tasks` and a last step." |
| A11 | receiving-seam §6 | "The ruling of 22 December keeps action **and asset execution** out of the current Charter Mission" | The ruling: "does not broaden the current Mission into action execution, event emission or Core redesign" (`wf:docs/context/architect-ruling-2026-12-22-…:71`). It does not name asset execution, and it says "Pack authors may bundle specialised checks, scripts". | "…keeps action execution, event emission and Core redesign out of the current Charter Mission and says \"Recover these mechanisms before proposing new ones\"." |
| A12 | options §7, C1 | "the Operator's earlier instruction is that such findings must not commit us to repairing the incumbent" | The instruction, as relayed: such findings "must not **prematurely** commit us to repairing the surviving implementation" (`wf:docs/plans/open-decisions.md:999-1002`). Dropping the adverb changes it from a caution to a ban. It is also relayed, which the sentence omits. | "the Operator's earlier instruction, as relayed, is that such findings \"must not prematurely commit us to repairing the surviving implementation\"" |
| A13 | README §5, §8; index row; README §6 | "an opposed review and a claims check" in the order of work; index row: "one opposed and one verifying"; README §6: "*To be completed after the opposed review and the claims check.*" | At `85b5a7f` neither is finished: this report is the claims check. The README and the index row state as method what §6 says is still to come. | Past tense only once both are done and §6 is written; until then "an opposed review and a claims check are in progress". |
| A14 | events-coupling §1; README §5; events §10 E1, §4 | "The session lead re-ran two of the four probe sets and got the saved transcripts"; E1 and §4: "[Lead: re-run]" for the clock-skew probe | One lead re-run is kept: `lead-rerun-p1-12.txt`, identical to `p1_fold.events12.txt` (`cmp` clean). No lead transcript exists for `p4` (clock skew), `p3` or anything on 13.0.0, in scratch or under `probes/events/`. | Keep the second re-run's transcript, or say "re-ran one probe set (P1 on 12.0.0), transcript kept". |
| A15 | README intro | "Trials ran in scratch; no repository but this one was changed." | The delta delegate reports a side effect on the Core checkout: `git merge-tree --write-tree` "wrote unreferenced tree objects into Core's object store; no ref, index or working file changed" (`evidence/delta-and-decision-points.md`, limits (4)). | "…no ref, index or working file of any other repository was changed (one delegate's `git merge-tree` left unreferenced objects in the local Core clone)." |
| A16 | journeys §4 | "only with **two hand-appended events** (three `source_documented`, one `gate_passed`)" | Four lines of two kinds, appended in two interventions (`T:nw/REPORT.md:87,92`; `T:nw/out/n1/state/05-end.txt:121-123,129`). The sentence contradicts itself. Options C1 has "two events no command writes". | "only with four hand-appended lines of two kinds (three `source_documented`, one `gate_passed`)" |
| A17 | journeys §6 | "no command was found that clears it" | The runners: "I found no command that clears it and did not search beyond `next`" (`T:wp/REPORT.md:424-425`); "none was looked for" (`T:nw/REPORT.md:452-453`). | "no later `next` call cleared it; no other command was looked for" |
| A18 | README §3, second paragraph | "after a routine client bump and no other change, Core would record a lifecycle-bearing definition without its lifecycle and run it on the built-in machine, with no message" | Correct as a reading of `core:src/specify_cli/core/charter_provider.py:322-372,492-510`, but it is a projection onto a contract that exists only on an unmerged branch, and nothing was run. The seam page says so; the README does not. Charter marks the change "### Breaking … Consumers: regenerate your client" (`charter:origin/wp04-lifecycle-reads:contracts/charter/changes/2026-12-22-the-mission-type-reads-carry-the-resolved-definition.md`), so "routine" is the lead's word. | Add "(projected from source against the unmerged branch read; not run)" and drop "routine". |
| A19 | journeys §4, §5 | "terminal after 13 calls", "7 calls", "5 calls" | Right as counted (`T:nw/REPORT.md:94,185,333`), but the runner warns: "Call counts are the script's, not a property of Core" (`:482-483`). The page drops the warning. | Add "(the script writes one missing file per call, so counts are the script's)". |
| A20 | journeys §7, last row | "Accepted with the provider unreachable: accepted, merged and closed; **nothing in the record says so**" | The absence check the runner made was on the `report` copy (`T:wp/REPORT.md:604-607`). No check of the record is reported for the `refuse` copy in which the Mission was accepted, merged and closed. | "…; no check found a trace of the gap in the `report` copy, and none was made on the accepted copy" or run the grep and cite it. |
| A21 | README §8 | "The Op is `01MAF9V98VVQ7T49JWX5FFJ3SR`, opened before the work began" | The Op started 16:37:43 UTC (`wf:kitty-ops/01MAF9V98VVQ7T49JWX5FFJ3SR.jsonl`). Two fetch attempts are dated 16:36 (`scratchpad/i8410.html`, `p845.patch`); both are refusals ("GitHub access … not enabled"). Trivial, and it supports "the tracker could not be read". | "opened at 16:37 UTC, after two refused fetch attempts and before any other work" |

### Quotation marks around words that are not the source's

| # | Page | As quoted | Source text |
|---|---|---|---|
| A22 | map §3, accommodations table | "interim: the lifecycle transfer removes it", "in its source" | "This retention is interim: the lifecycle transfer (R-1) removes it." (`core:src/specify_cli/review/gate_bindings.py:12`) |
| A23 | events §3, b6 | "approved and done are reached only through a passed review" | "Lanes a work package reaches only through a passed review: ``approved`` and ``done``." (`core:src/specify_cli/status_lanes.py:37-38`) |
| A24 | events §5 | "the representation of a progression fact, an override and a refusal" | "The representation of a progression fact, of an override and of a refusal" (`wf:docs/plans/open-decisions.md:219`) |

### Citations that miss by a little

| # | Page | As cited | Actual |
|---|---|---|---|
| A25 | seam §5 | `frozen_definition` at `mission_definition.py:544-555` | `:545-556` |
| A26 | events §2 | "the lane authority", `status_lanes.py:17-28` | the phrase is at `:3`; `:17-28` is the derivation |
| A27 | events §1 | "only the review-window stamp changed (`lane_head.py`, 9 lines of `transition_pipeline.py`, 13 of `work_package_lifecycle.py`)" | `status/__init__.py` also changed, 4 lines (`git diff --stat e7ad884e HEAD -- src/specify_cli/status`) |
| A28 | orchestrator §8 | "Wayfinder issue 109" | pull request 109 (`wf:docs/context/architect-rulings-2026-12-20-outstanding-decisions.md:29`) |
| A29 | all pages | paths written `runtime/next/…` and `core/…` side by side | the first is under `src/runtime/next/`, the second under `src/specify_cli/core/`; say which root once |

---

## B. Mis-labelled or mis-classified

| # | Page, item | Label given | Problem | Label I would accept |
|---|---|---|---|---|
| B1 | events §10, E2 | "Demonstrated defect on the pinned version" | Shown in the library's fold on a hand-built row (`p1_fold.events12.txt`, section E). On 12.0.0 Core's `move-task` writes rejections forced, and the forced form folds to `planned` on both versions (same file, section D). Whether any Core door writes the unforced row on 12.0.0 was not shown. | "Demonstrated in the library's fold on a hand-built history; not shown through a Core door" |
| B2 | events §10, E1 | "Demonstrated defect of the incumbent, on 12.0.0 and 13.0.0" | The 12.0.0 run is sound (`p4_core_door_skew.events12.txt`, section B). The 13.0.0 run puts Core `fc3e5231` on a library its pin excludes; the class line does not say so. | Add "(13.0.0: Core run against a checkout outside its pin)" |
| B3 | seam §3 and §8 "Projection" | "confirmed limitation, projected from source; not run", then in §8 plain "confirmed limitation" | "Confirmed" and "projected" in one label. What is confirmed is the fixed list and today's drops. The lifecycle loss is a projection. §8 loses the qualifier. | "Confirmed limitation (fixed list). Its effect on a lifecycle is projected, not run." in both places |
| B4 | map §3, "Deliberate transition accommodations, **each documented as interim**" | accommodation | The page defines an accommodation as "documented as interim". Three rows cite a source that documents a deliberate choice and not an interim one: the exact contract version (`core:charter_provider.py:236-252` has no such word); dispatch without governance (`core:docs/changelog/unreleased/core-consumes-only.breaking.md:8`); work-package mode by `implement` (`core:acceptance/non_wp_runtime.py:26-28`). For step-id guards the interim standing comes from the relayed direction of 22 December, not from the ruling of 20 December. | "each deliberate; documented as interim where the second column says so" |
| B5 | orchestrator §4, O5 | "Design uncertainty" | It is an unverified reading ("[Read, not run]") about error handling, not an undecided design. The count is right (9 of 78). | "Unverified (source reading, not run)" |
| B6 | orchestrator §5 | "[Read]" on "an index that serves 0.1.0 to 0.1.2"; class "demonstrated defect of documentation" | The delegate marks the PyPI fact "[Observed]" (an HTTP read), `evidence/orchestrator-source-reading.md:425,593`. The lead's label understates the method while the class overstates what was checked (see A9). | "[Observed by the delegate: PyPI JSON]"; "confirmed by tags and PyPI; Release objects not listed" |
| B7 | journeys, whole page | none | The page carries no class on any finding, though the other pages class theirs. Material ones without a class: the missing `Warning:` at a work-package step; `implement` recorded complete with no prompt issued; the terminal `next` leaving the log uncommitted; the traceback; the stuck run after `--result failed`. | Class each, or say on the page that journeys are reported unclassified |
| B8 | journeys §7, "Three readers answer … from different rules" | stated as observation | The runner calls it a "Candidate explanation (mine) … inferred from outputs and recorded fields only" (`T:wp/REPORT.md:447-450`). I checked source and it holds: `core:status/lifecycle.py:346`, `core:missions/_archive.py:190`, `core:acceptance/__init__.py:713`. | Keep the sentence; add "[Read]" with those three lines |
| B9 | journeys §12; README §4 | "Every run on the journeys page used … the released Charter service jar" | The `design` reproduction cited in §12 is the delta delegate's, run with "No Charter service" (`evidence/delta-and-decision-points.md`, section 0). Likewise the map's "V, run" on the dispatch row. | In §12: "reproduced by the delta delegate, ungoverned, no Charter service" |

---

## C. Standing and authority

| # | Where | Problem | What the Wayfinder record says |
|---|---|---|---|
| C1 | README §5: "a relayed disposition is called relayed" | Not kept. Unmarked uses: map §2 "transitional by the disposition of 22 December"; map §3 "(Crossroads Q3)"; options intro "the dispositions of 22 December"; options §5 "the Q1 disposition"; options C1 "The disposition of 22 December (Q7)"; options §6 "The decided order" (A3). Only the orchestrator page says "as relayed". | Q1 to Q11 are "relayed through K4, endorsed by the Operator in conversation"; "no separate first-hand confirmation by the Architect of the individual rows" (`wf:docs/context/architect-disposition-2026-12-22-crossroads.md`, Standing). |
| C2 | map §2, §3; options C1 | Q3 and Q7 are called "the disposition". | "Q1 and Q2 are 'explicit dispositions' and Q3 to Q11 'directions on handling the queue, not claims that all detailed semantics were newly decided'" (same record). |
| C3 | README §5: "Where a page cites direction it cites the Wayfinder record and its standing" | Three citations are to Core's source, with no Wayfinder record and no standing: "Operator ruling of 20 December, \"Move both to declared steps\"" (in no Wayfinder file); "operator ruling of 21 December" on the contract version (in no Wayfinder file); "Operator ruling of 20 December" for step-id guards. | For the last, Wayfinder does hold it: "An answer the Operator gave on 20 December 2026 in the session that coordinated Operation Saving Grace … recorded in that Mission's own files, not in Wayfinder" (`wf:docs/plans/open-decisions.md:965-975`). Cite that, and say the other two are Core's own account of an Operator answer. |
| C4 | options §6, stage 0, and §3 "S1 is the one the research would press" | Reads as a condition on a product change: "Before the first lifecycle-bearing contract is adopted: S1". The page excludes only "stages 1 to 4" from 4.0.0. Wayfinder records that the lifecycle provision joins the release candidate carrying S1 and S2 "only if ready" (`wf:…disposition-2026-12-22-crossroads.md`, rulings on issue 434) and that the 8410 composition is that candidate (`wf:docs/plans/roadmap.md:664-677`). If it is ready, stage 0 lands on the 4.0.0 qualifying composition. | The commission "do[es] not authorise … additional release prerequisites". Either say stage 0 is a recommendation with no claim on the 4.0.0 composition, or raise it as a question for the Operator beside C1. |
| C5 | orchestrator §8 | "It is independent contractual interoperability in form … and it is not an officially supported integration." This assigns a standing in the Operator's three-way distinction to a fifth system. The ruling on pull request 109 covers "all four systems". Clockwork's own page declined the same step for Muster: "calling it interoperability *already* would assert a contract that has not been decided" (`wf:docs/research/operation-clockwork-2026-12/candidate-relationships.md:114`). | Mark as the page's reading: "On this page's reading, and not as a ruling, …". |
| C6 | options §7 and §8 | "guards but no actions" appears without a speaker. | Wayfinder: "The Architect's rulings on the Charter lifecycle provision work … given first-hand to the same dispatcher … and relayed by it". Charter's branch says "the Operator on 22 December" (`charter:origin/pr-845:kitty-specs/lifecycle-provision-01MAE74A/spec.md:103`). The two records name different roles; the page should cite Wayfinder's and its "as relayed". |
| C7 | events §2, `related:` ADR-0008 | The page leans on the role split without the record's status. | ADR-0008 is **Proposed** (`wf:docs/adr/0008-…:33`). One clause would do. |

Sound on standing: the rulings of 21 December (confirmed first-hand, "Yes, all
§2–§5"); the ruling of 22 December (first-hand, relayed, confirmed by the
Operator); the direction of 18 December on forcing (confirmed first-hand); the
disposition of 21 December on the unavailable provider ("Yes, record as
Decided"); the deferral of the Orchestrator question, quoted verbatim and
called deferred. Nothing on any page marks a page `active`, an ADR `Accepted`,
or claims an approval.

---

## D. Inconsistencies between pages

| # | Pages | Inconsistency |
|---|---|---|
| D1 | journeys §3 against map §1 diagram, README §3, journeys §9 and §10 | "Then only at `agent action implement` and `review`" against "when a prompt is handed on (`next` advancing, `agent action implement|review`)". See A4. |
| D2 | README §3 and map "Fulfilment" row against journeys §4 | "no record" and "only in clone-local run state" against "a `terminal` line in the Mission's event file". See A7. |
| D3 | README §3 against map §1 | "a list of steps and nothing else" against "nothing else, beyond one switch", and against the seam's blocking-output row. See A6. |
| D4 | journeys §4 against options C1 | "two hand-appended events (three …, one …)" against "two events no command writes". See A16. |
| D5 | orchestrator §5 against `evidence/orchestrator-source-reading.md:593` | The lead page has the README sending readers to the index; the delegate has the README claiming "0.1.3 and earlier remain on PyPI". See A9. |
| D6 | README §4 against journeys §12 | "Every run on the journeys page used … the Charter service jar" against a cited run made with no service. See B9. |
| D7 | changelog "evidence for five worklist entries" against the pages | The pages name at least seven: progression-fact representation (events §5), reconciling diverging records (events §9, options B2), who describes the Events contract (B1), authority to move running work (A3), work units and completion (A2), higher-level coordination (orchestrator), step position (journeys §4). "Five" is not traceable. |
| D8 | README §5 against events §1 and the kept files | "re-ran two of its four probe sets" in both; one transcript kept. See A14. |

No numeric inconsistency was found between pages: 19, 12 of 19, 27/29/30,
10 of 15, 695 in 129, 687, 8 of 26, 9 of 78, 21, 7,458 of 32,107, 863, 34 and
the revisions read the same wherever they appear.

Evidence files: the body of each of the seven is byte-identical to the
delegate's original from its first heading on, except one disclosed change (a
personal name replaced by a role, `evidence/provider-and-events-contracts.md:109`)
and one trailing blank line. The lead's pages misrepresent them only where
sections A and B say (A1, A2, A4, A8, A9, A17, A19, B6, B8).

---

## E. Checked and found correct

One line each. Figures were recounted where marked "recount".

**Composition and revisions**

1. Core `main` is `fc3e52318e202c16074e7ad3d464f53d13a21107`: `git rev-parse HEAD`.
2. The wheel reports `4.0.0rc10`; the newest tag is `v4.0.0rc9`: `trials/dist/`, `git ls-remote --tags`.
3. Events 12.0.0 and client 0.2.0rc7 installed: `importlib.metadata` in `venv-core`.
4. Core's lock names Events 12.0.0: `core:uv.lock:2327-2328`.
5. Core pins `spec-kitty-events>=12.0.0,<13`: `core:pyproject.toml:81`.
6. Client pin `openkitty-charter-client==0.2.0rc7`: `core:pyproject.toml:115`.
7. Jar SHA-256 `c0bb0870…0f1a` equals Core's pin: `sha256sum` against `core:pins/charter-service.source.yaml:13`.
8. Service answers contract `0.2.0-rc.7`, packs contract `0.1.0-rc.4`: `T:composition/info.json`.
9. Temurin 25.0.5: `java -version`.
10. Seven Open Packs archives, `built-in` and six, checksums checked: `T:composition/setup-charter.sh`, `downloads/`.
11. `service-v0.1.0-rc.7` is `40c66b7e`; Charter `main` `203b78a4`; pull request 845 head `2caef3fc`: `git rev-parse`.
12. `wp04/lifecycle-reads` at `4cca5df5` in the checkout read; unmerged; contract `0.2.0-SNAPSHOT`: `git show …:contracts/charter/openapi.yaml`.
13. Pull request 845 changes no file under `contracts/charter`: `git diff --name-only origin/main...origin/pr-845`.
14. Events `main` `2cc55e8e` declares 13.0.0; newest `v` tag is `v12.0.0`: `ev13:pyproject.toml:3`, `git ls-remote --tags`.
15. Open Packs `c29d6da3`; `packs/` identical to `v0.3.0`: `git diff --quiet v0.3.0 HEAD -- packs`.
16. Orchestrator `55df93b1`, declares 0.1.3; remote tags `v0.1.0`, `v0.1.1`, `v0.1.2` only: `pyproject.toml:7`, `git ls-remote --tags`.
17. Pull request 8446 head `f876d187`, not in `main`, a merge ref exists: `git ls-remote origin 'refs/pull/8446/*'`.
18. No released Charter serves a lifecycle: the rc.7 body has 11 members, none of them a lifecycle (`T:composition/mt.json`); rc.7 answers "The service serves no artifact kind lifecycle" (`T:nw/REPORT.md:232`).

**Counts**

19. Core's machine has 29 edges (recount of `allowed_targets`): `core:src/specify_cli/status/wp_state.py:364-678`.
20. The pack file has exactly the 27 that do not start at `genesis` (recount, set equality): `open-packs:packs/foundation/lifecycles/work-package.lifecycle.yaml`.
21. Events' table has 30: Core's 29 and `(None, planned)` (counted in the interpreter): `ev12:status.py:605`.
22. The file names guards on 10 edges (recount).
23. Core guards 15 edges; the five without a named guard are as listed (recount): `wp_state.py:424-617`.
24. Nine states, `initial: planned`, no `genesis`: the same file.
25. No Mission Type references the lifecycle file: `grep` over `packs/`.
26. Eleven state classes: `grep -c 'State(WPState)'`.
27. Ten lanes in the enum: `ev12` `Lane`.
28. `STEP_GUARDS` has 19 keys at `:793-811` (recount): `core:src/runtime/next/runtime_bridge_cores.py`.
29. 12 of the 19 demand one fixed file (11 `_artifact_guard` entries and `tasks_outline`): same lines and `:689-690`.
30. Census: 695 deciding occurrences in 129 files at `fc3e5231`: `phase2/census/census-fc3e5231.md:51,154`.
31. The same at `e7ad884e`; 687 on pull request 8446: `census-e7ad884e.md:52,155`, `census-origin-pr-8446.md:51`.
32. Distribution 165, 125, 88 (61 step ids), 59 and 216: same file, rows 5-11 (30+29; 109+107).
33. Type ids compared: 4. `software-dev`: 61 occurrences, 60 not deciding, none a comparison: `:51,96`.
34. Pull request 8446 removes 37 `software-dev` defaults (60 to 23): `census-origin-pr-8446.md:96`.
35. 34 source files changed between `e7ad884e` and `fc3e5231`: `git diff --name-only e7ad884e HEAD -- src | wc -l`.
36. `orchestrator_api/` is unchanged since `e7ad884e`; 6,230 lines: `git diff`, `wc -l`.
37. 26 verbs registered (counted from the Typer app); the Orchestrator calls 8: `spec-kitty-orchestrator:src/…/host/client.py:183-349`.
38. 78 allowed error codes; 9 mapped: `core:src/specify_cli/core/upstream_contract.json`; `client.py:82-91`.
39. 21 Charter requests at create (recount of the log): `T:wp/out/g1/rc10gov/charter-access.log:1-21`.
40. Two requests at each `agent action implement` and `review` in G1: same log, `:22-29`.
41. 7,458 of 32,107 and 863: `wf:…/operation-crossroads-2026-12/surviving-implementation.md:543`, `experiments.md:155`.
42. 34 import sites: `surviving-implementation.md:533`.
43. 19 hunks in the adaptation experiment: `wf:…/operation-crossroads-2026-12/README.md:126`.
44. "20 rows in 6 of 874 logs": `ev13:COMPATIBILITY.md:133-136`.
45. 139 tests pass, 9 of 10 end-to-end: `wf:…/operation-crossroads-2026-12/orchestration.md:404,748`.
46. Eleven agent launchers: `spec-kitty-orchestrator:src/…/agents/`.
47. Contract 2.0.0 on `main`, 2.1.0 on pull request 8446: `core:src/specify_cli/orchestrator_api/envelope.py:333`; `origin/pr-8446:…:341`.

**Code claims**

48. "available means executed", "never ignored", the lifecycle keys and "C-005": `core:src/runtime/next/mission_definition.py:20-26`.
49. The refusal is `closed()` at `:341-348`.
50. `_contract_compatible` at `:236-252`; equality on `Version`; "operator ruling 2026-12-21"; unreadable is never compatible: `core:src/specify_cli/core/charter_provider.py`.
51. The docstring warns of silent incomplete records for another prerelease: same lines.
52. `_write_definition` and `_step` write named members only: `:322-372`, `:492-510`.
53. `modelTier` is a served step member and is not written: `T:composition/openapi-rc7.yaml:11677`; `_step`.
54. The rc.7 asset schema has no digest member: `openapi-rc7.yaml:8537-8580`.
55. The digest covers the files the definition names: `mission_definition.py:476-481`.
56. `sha256` is written at `:514`.
57. `frozen_definition` re-reads and compares nothing: `:545-556`.
58. No reader of a provenance field exists in `src/`: `grep` for `.provenance`, `PROVENANCE_FILE`, the fingerprint names.
59. `software-dev` by literal at `core/mission_creation.py:703`.
60. The scaffold makes `checklists/` and `research/`: `core:src/specify_cli/core/mission_creation_scaffold.py:236-237`.
61. Work-package mode is a step id equal to `implement`: `mission_definition.py:251-253`; `core:src/kernel/mission_runtime_shape.py:14-18`.
62. The comment "Operator ruling \"Key guards on step ids\"": `runtime_bridge_cores.py:786-787`.
63. `if "review" not in facts.step_ids` at `:80-81`; "Move both to declared steps" at `:27`: `core:src/specify_cli/acceptance/non_wp_runtime.py`.
64. `_wire_contract_allows_force_free` calls `spec_kitty_events.validate_transition`: `core:…/agent/tasks_transition_core.py:253-274`.
65. `role_for_hop` sets the role from the lanes of the hop: `core:src/specify_cli/status/actor.py:72-87`.
66. Core derives its lanes from the library's enum: `core:src/specify_cli/status_lanes.py:17-28`.
67. `TERMINAL_LANES` is `{done, canceled}`; `REVIEWED_LANES` is `{approved, done}`: `:35,44`.
68. `reason_source == "operator"` decides the cancel provenance: `:58-109`.
69. `settled` is three lane names: `core:src/specify_cli/upgrade/in_flight.py:86`.
70. `move-task` expands along a hard-coded forward order: `core:…/agent/tasks_finalize_validation.py:44-75`.
71. The reducer calls `reduce_parsed` and the library's `reduce`: `core:src/specify_cli/status/reducer.py:17-18,205`.
72. The fork check has one caller, the merge driver: `core:src/specify_cli/consolidation/drivers.py:250`.
73. `bind_event_bridge` has no caller: `grep`.
74. The read service is pinned for CI and never launched; the write service is not pinned: `core:pins/README.md:36-45`.
75. `GATE_REGISTRY` holds one id; the guard schema has six built-in ids; the other five occur nowhere in Core: `core:src/specify_cli/review/gate_registry.py:126-132`; `charter:contracts/packs/schemas/guard.schema.json:77`; `grep`.
76. No writer of `source_documented` or `gate_passed` exists: `grep` finds readers only (`runtime_bridge_composition.py:17-76`).
77. The unavailable-governance notice needs a plan step: `core:src/runtime/next/runtime_bridge.py:1532-1582` ("if not step_id: return None, None").
78. `next` asks about the Mission's type and the step's action: same function.
79. Core has no `merge` command: the Typer command list.
80. `last_actor` is read once and written nowhere: `core:…/orchestrator_api/commands.py:519`.
81. Nothing in Core imports the Orchestrator; the Orchestrator imports neither Core nor Events: `grep`.
82. Events calls its table a "read-side mirror" of "core's lane machine" at a pinned commit: `ev12:status.py:599-604`.
83. "a remnant due for retirement": `ev13:COMPATIBILITY.md:46`.
84. Events' notes say Core pins `>=11.5.0,<12`: `ev13:COMPATIBILITY.md:144,264`.
85. Events' conditions on Core's move to 13.0.0: `ev13:COMPATIBILITY.md:105-115,144-155`.
86. A lane change is major: `ev13:contracts/lane-vocabulary.md:63-64`.
87. Orchestrator: floor 1.3.0 at `client.py:37`, compared at `:194`, no ceiling.
88. Its terminal set `{"done", "canceled", "blocked"}` at `loop.py:806`.
89. Its constant policy at `cli/main.py:37-46`; `--dangerously-skip-permissions` at `agents/claude.py:26`.
90. Its accept and merge client methods have no caller; it prints `spec-kitty merge`: `client.py:370,383`; `cli/main.py:83`.
91. Charter ADR-0054 decisions 4 and 7 say what the seam page says: `charter:docs/adr/0054-…:118-130,155-164`.
92. ADR-0089 decision 11 on `main` lists actions; "guards but no actions" is on the branch: `charter:docs/adr/0089-…:203-209`; `origin/pr-845:docs/adr/0050-…:170`.
93. Charter's README says Core does not call the service: `charter:README.md:19`.
94. "Shattered Glass" is in no Wayfinder research record; in Core it is issue 8399's dead-code removal: `core:docs/changelog/unreleased/8399-shattered-glass-dead-code.internal.md`.

**Run claims**

95. The governed create records the eight provenance keys: `T:lead/out/f9-transcript.txt:137-145`.
96. Removing the selection made the advancing `next` refuse with `CHARTER_MISSION_TYPE_NOT_IN_FORCE` under `on_unavailable: report`; re-selecting restored it: `f9-transcript.txt:174-290`; the pointer file in `f9-inflight-governance-change.sh`.
97. The revision changed (`3bb27444…` to `c9090537…`) and the governance fingerprint did not (`53d29c4e…`): `f9-transcript.txt:142-143,177,182`.
98. The `Warning:` line appears on standard error at step `specify`: `T:lead/out/f9b-stderr.txt`.
99. It does not appear at `implement WP01`; standard error was empty: `T:wp/REPORT.md:599`.
100. A work package approved and a Mission accepted, merged and closed with Charter refusing connections, under `refuse`: `T:wp/REPORT.md:569-590,621-622`.
101. Core's guide: "Every other command works without asking Charter": `core:docs/guides/how-to/governance/connect-to-a-charter-service.md:24,136`.
102. G1, G2 and G2d completed; G2c not established: `T:wp/REPORT.md:151,259,281-299`.
103. `next` claimed nothing, moved no lane, answered `terminal` with both units `approved`, and left the log uncommitted so that `consolidate` refused: `T:wp/REPORT.md:205-222,236-244`.
104. No run existed in G1: `T:wp/REPORT.md:146-147`.
105. Status row keys, the fourteen listed: `phase2/l3-probes/p3_misc.events12.txt`, section 3.
106. `research`: terminal at call 13 after two hand-append steps; acceptance refused for the missing review step: `T:nw/REPORT.md:80-94,114`.
107. `plan` terminal at 7 calls with no review refusal; `documentation` at 13 with it: `T:nw/REPORT.md:185-188`.
108. A fresh clone answered `not_started` and re-issued the first step, same and other home: `T:nw/REPORT.md:403-404`.
109. rc.7 accepts the lifecycle and guard files and serves neither: `T:nw/REPORT.md:229-244`.
110. The `publish`, `conclude`, `implement` and `review` variants behaved as tabled: `T:nw/REPORT.md:329-338,367-376`.
111. The `-art` pair: refused without `review`, `ok: true` with it: `T:nw/REPORT.md:348-349`.
112. After that acceptance: consolidate (with and without `--skip-lanes`), close and archive refuse; `next` names `consolidate`; lifecycle `recoverable`: `T:nw/REPORT.md:351-360`.
113. Rejection recorded `force: true`; feedback file required even with `--force`: `T:wp/REPORT.md:334-355`.
114. Cancel without a reason is `synthetic`; with a note `operator` whoever asserts it: `T:wp/REPORT.md:371-392`.
115. All canceled: "delivered nothing", lifecycle `recently_completed`, archive record or discard ref: `T:wp/REPORT.md:394-410`.
116. `--result failed` at a definition step blocks the run: `T:wp/REPORT.md:419-425`; `T:nw/REPORT.md:431-434`.
117. Definition edits and a zeroed digest went unreported; 22 flags flipped: `T:wp/REPORT.md:533-553`.
118. The machine interface: contract 2.0.0; `start-implementation` and `start-review` made no Charter request; no waiver in `accept-mission`: `T:wp/REPORT.md:641-671,683-690`.
119. Clock skew through `emit_status_transition`: recorded, returned, state unchanged, no warning on 12.0.0: `p4_core_door_skew.events12.txt`, section B.
120. On 12.0.0 the stale unforced row folds a `done` unit to `planned`; on 13.0.0 it is dropped with a warning: `p1_fold.events12.txt` and `events13.txt`, section E.
121. An unknown state is refused at decode on both versions; pre-parsed rows fold to `publish`: same files, sections A and B.
122. Refused moves and a retry write nothing: `p4_core_door_skew.events12.txt`, sections C and D.

**Quotations found verbatim**

123. The commission's central question: `wf:…/commission.md` ("Central question").
124. "Make the surviving executor earn its place": `commission.md:291`.
125. Crossroads, "Served from the pack's file … partly responsible": `wf:…/operation-crossroads-2026-12/README.md:74-76`.
126. "ordinarily continues under the executable definition … recorded when established": `wf:docs/context/architect-rulings-2026-12-21-…:84`.
127. "Registration, adoption, trust, authorisation and actual execution are conceptually distinct"; "unavailable, unauthorised, failed" and "passed": same record, `:110,118`.
128. The Orchestrator deferral, "until a concrete consumer journey … 4.x line": `wf:docs/plans/open-decisions.md:1110-1113`.
129. "not a 4.x commitment yet": `wf:…/operation-clockwork-2026-12/archaeology-debrief.md:111` (the Operator, as relayed).
130. The pull request 109 ruling, "architectural reference … No officially supported integration": `wf:docs/context/architect-rulings-2026-12-20-outstanding-decisions.md:73-80`.
131. "how work units come into being, and an undertaking's own completion", "Not decided by any record yet": `wf:docs/architecture/domain/operational-coordination.md:372-373`.
132. "who holds the authority to move running work": `wf:docs/plans/open-decisions.md:684-685`.
133. "who describes the Events contract"; "reconciling diverging records of progression", deferred until Core adopts Events 13: `open-decisions.md:1907,225`.
134. The four texts the options page corrects are in the reference as quoted: `wf:docs/architecture/observed-implementation.md:216,219,226-227`; `operational-coordination.md:379`.
135. "a non-approval transition minted on a clock behind the event it follows still sorts before that event"; the remedy is "post-GA": `core:docs/adr/2.x/2026-02-09-3-event-log-merge-semantics.md:163,166`.
136. "rc.7 is not the baseline": `wf:docs/plans/roadmap.md:664-668`.
137. Refusal texts: "The recorded runtime declares no review step" (`non_wp_runtime.py:81`); "is not terminal (must be merged or canceled)" (`core:missions/_archive.py:190`); "delivered nothing" (`core:acceptance/__init__.py:713`).

**Qualification**

138. No page implies evidence for Core issue 8410. README §4, journeys (head and §1), the changelog and the index row each disclaim it, and give the three reasons.
139. The governed runs name their composition (journeys §1); the Events probes name theirs (events §1). The two exceptions are B2 and B9.

---

## F. Not checked, and why

- **GitHub state.** The tracker and pull request pages are not readable from
  this session. "Open" for pull requests 845 and 8446 rests on unmerged
  ancestry and, for 8446, on a live merge ref. "No tracked fix found" is
  bounded as the pages say.
- **PyPI.** I did not query it: I make no outside request that names the
  project. "The index serves 0.1.0 to 0.1.2" rests on the delegate's read.
- **The moving branch.** Remote `wp04/lifecycle-reads` is now at `664e019e`;
  the pages read `4cca5df5`. I checked the read's shape at `4cca5df5` only.
  Core's remote `main` has also moved, to `4be28dbb`.
- **Java.** Nothing about the Events read and write services was checked.
- **Lead actions that leave no file.** That observations "went to the
  dispatcher"; that the lead read the access log and "decisive transcript
  lines"; the six recovery readers; the second probe re-run (A14).
- **Delegate rows marked [Read] or C** on the responsibility map and the seam
  page, beyond those in section E. About half the map's rows were sampled.
- **Transcript line numbers** inside the runners' reports. I checked the
  reports against the access log, state snapshots and probe outputs, not
  every `L<n>` against its transcript.
- **Crossroads' own figures** (7,458; 863; 139; 9 of 10) are confirmed as
  quoted from Crossroads, not recomputed.
- **The probes archive** `transcripts-and-outputs.tar.gz` was not unpacked and
  compared with scratch.
