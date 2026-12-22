---
okf_version: "0.2"
title: "Clockwork follow-up, evidence: which Events changes definition-driven execution needs"
description: "A delegate briefed to argue that no Events change is needed, and to try to break that reading, with library probes on Events 12.0.0 and 13.0.0. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, clockwork, core, events, compatibility]
related:
  - research/operation-clockwork-follow-up-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Clockwork follow-up research session: the Events lens (a general-purpose delegate briefed against the commission's hypothesis; source reading and library probes), 22 December 2026. Its text is unchanged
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

# L3 — Events necessity analysis for FSM remediation ("Operation Clockwork — Follow-up")

Analyst report, 22 December 2026. Read-only on every repository; probes ran in scratch only.
Nothing here is a decision, a design or a release condition.

**Pins.** `core:` = open-kitty/spec-kitty `fc3e5231` (`src/…`), installed as wheel `spec-kitty-cli 4.0.0rc10` in
`/tmp/claude-0/s/948274972839/scratchpad/trials/venv-core`. `ev12:` = spec-kitty-events `v12.0.0` as installed in that venv
(`diary.py` and `status.py` byte-equal to the tag: `git show v12.0.0:… | diff -q` clean). `ev13:` = spec-kitty-events `main`
`2cc55e8e` (`pyproject.toml:3` `13.0.0`, no `v13.0.0` tag; latest tag `v12.0.0`, 2026-12-16). `evsvc-rc5:` = tag
`service-v0.1.0-rc.5` → `c4ae9879` (the read service Core pins, `core:../pins/read-service.source.yaml:5-6`).
`packs:` = open-kitty/open-packs `c29d6da` (`packs/` identical to `v0.3.0`). `wf:` = wayfinder `a2c93a2`.

**Labels.** **[OBS-read]** read at the pin. **[OBS-probe Pn§x]** I ran it; transcript saved (index in §10).
**[PRIOR]** Crossroads' run at Core `e7ad884e`, not re-run; `git diff e7ad884e fc3e5231 -- src/specify_cli/status` touches
only `lane_head.py`, 9 lines of `transition_pipeline.py` (window stamp), 13 of `work_package_lifecycle.py` and re-exports.
`store.py`, `models.py`, `emit.py`, `reducer.py`, `event_log_merge.py`, `transitions.py`, `wp_state.py`, `validate.py`,
`status_lanes.py`, `tasks_transition_core.py` and `tasks_finalize_validation.py` are byte-unchanged (`git diff --quiet`),
so the status lane it ran is the one at `fc3e5231`. **[INF]** my inference (a candidate explanation). **[IDEA]** a
remediation idea, kept in §9 only. Marks in the ladder: **PASS**, **REFUSES**, **MISREADS** (silently), each for the step's
rows or requests meeting the point *as it stands today*.

**The three steps.** S-a: the incumbent lifecycle, same names and edges, supplied as a definition
(`packs:packs/foundation/lifecycles/work-package.lifecycle.yaml`, nine states, `initial: planned`, no `genesis`) and
interpreted by Core. S-b: same nine names, other edges or guards (probed: `in_progress → done`, `planned → in_progress`,
`done → in_progress`). S-c: other names (probed: `prepare → assess → publish`, rework `assess → prepare`, a second terminal
`withdrawn`).

---

## 0. Result in brief

| Step | "Needs no change in Events" | "Record continuity is already independent of lifecycle legality" |
|---|---|---|
| **S-a** | **Holds**, on 12.0.0 and on 13.0.0. Every Events point passes; the refusals are Core's (intake, §2 W1). | Not exercised: the names and the ranking are the incumbent's own. |
| **S-b** | **Holds with four named restrictions.** Nothing in the library refuses an S-b row on Core's path: the fold never checks an edge or terminality. | **Fails on 12.0.0 as pinned**, in two places: the fold ranks a rejection-shaped row by lane name, and the bit that exempts a row from continuity (`force`) is computed from Events' copy of the *incumbent* table. The first is gone in 13.0.0; the second is Core's to change. |
| **S-c** | **Fails through the Events contract**, on 12.0.0 and equally on 13.0.0: the first refuser is the row decoder. It holds only as a Core-private record (two variants, §6.3), each with a named cost. | Holds for the inner fold on pre-parsed rows, where continuity is token equality; the four lane-named rules still in 13.0.0 simply never fire, and two of them then leave wrong slots behind. |

Three results I did not expect:

1. **Continuity is not safe against clock order, and its one repair is the lane-named rule 13.0.0 keeps.** Through Core's
   own write door, a legal move appended after a future-stamped predecessor is recorded, reported as success, and not
   applied: the Work Package stays where it was (**[OBS-probe P4§B]**, both versions; silent on 12.0.0). The fold lifts only
   departures from the state named `approved`. So what the fold lacks for S-b and S-c is not anything a definition holds;
   it is causal order, which no row carries.
2. **There is already a lane in the log that every current reader skips and keeps.** A row with a top-level `event_type`
   key is ignored in place by Events 12.0.0 and 13.0.0, by the Java read service rc.5, by Core's reader, by Core's repair
   and by the union merge (**[OBS-probe P1§I, P2§6]**, **[OBS-read]**). A row with unknown *lane values* makes the whole
   Mission unreadable to Core and to the Python fold, and is a malformed row to the Java read service. By Events' own
   versioning contract the first kind of addition is minor and the second
   is major.
3. **Under S-b the unchanged library turns definition-legal moves into "forced" records.** Core asks Events' validator
   about every backward move; an edge absent from Events' table comes back "needs force", and a forced row is immune to
   continuity in the fold (**[OBS-probe P2§4]**). Legality leaks into continuity through that flag.

---

## 1. Method and what was not done

- Read: the Crossroads trace (`wf:docs/research/operation-crossroads-2026-12/evidence/trace-state-events-recovery.md`),
  `experiments.md` X-A and X-C, `evidence/x-a-record.md`; the recovery digests R1 §5, R3 §§1.4, 1.9, 2, 5, 7, R5 §§A3, B5, C.
  The digest `recovery/parts/s4a.md` named in the brief does not exist in the scratchpad; I read the page it digests.
- What X-A patched in Events, exactly: "an in-process patch of the released Events package's two closed `Lane` enums"
  (`x-a-record.md:49-50`), needed because `coordination/transaction.py append_events → status/reducer.py materialize →
  spec_kitty_events.status.reduce` raised `DiaryError: … 'proposed' is not a valid Lane` from `parse_diary`
  (`x-a-record.md:283`). It patched the *vocabulary* only; it changed no fold rule, and it "checked only that [the fold]
  returns the right current state for each unit in two journeys" (`:544-546`). Rollback precedence, claim slots and
  annotations under foreign names were listed as not checked (`:679-680`). §3 below checks them.
- Probes: four scripts, each run against 12.0.0 (installed) and 13.0.0 (`sys.path` to the Events checkout), `python -I`.
  P1 the fold; P2 the validators and Core's seams; P3 the strict reducer, annotations, row keys, skew; P4 Core's flat write
  door (`emit_status_transition`) on a scratch Mission directory.
- Not done: no CLI journey, no git merge driver run, no JVM, no test suite, no build of a changed package. The sample of
  863 logs was not available; statements about existing logs are reasoned from the rules and from the two published
  replays (Crossroads' 863 **[PRIOR]**; Events' 874, `ev13:COMPATIBILITY.md:133-140`). Team Kitty, the dossier consumer and
  `spec-kitty-go` are not open-kitty checkouts here; what is said about them is from Events' own text.

---

## 2. Seam ladder

One state move, from command to record to fold to readers. "12/13" appears only where the two versions differ.

### 2.1 Core, on the way in

| # | Point (path:line at `fc3e5231`) | S-a | S-b | S-c | Evidence |
|---|---|---|---|---|---|
| W1 | Definition intake, closed-world reader: a declared `work_package_lifecycle` is refused "(the lifecycle stays Core's one configured lifecycle, C-005)" `core:runtime/next/mission_definition.py:20-26` | REFUSES | REFUSES | REFUSES | [OBS-read]; [PRIOR] `MISSION_DEFINITION_UNSUPPORTED_FIELD` |
| W2 | CLI lane argument against `CANONICAL_LANES`, derived from Events' enum `core:specify_cli/status_lanes.py:17-28`; `task_utils/support.py:29` | PASS | PASS | REFUSES | [OBS-probe P2§3]; [PRIOR] "Invalid lane 'investigating'" |
| W3 | `validate_transition` → `Lane(...)` → `wp_state_for(from).transition_to` `core:specify_cli/status/transitions.py:68-99` | PASS (it is the decider being replaced) | REFUSES a definition-legal edge: `in_progress → done`, `planned → in_progress`, `done → in_progress` each "Illegal transition" | REFUSES "Unknown lane", forced or not | [OBS-probe P2§3, P4§C] |
| W4 | `wp_state_for` `core:specify_cli/status/wp_state.py:798-825` (no Mission in scope) | PASS | PASS | REFUSES (`ValueError`; unhandled in `orchestrator-api`) | [OBS-probe P2§3]; [PRIOR] traceback |
| W5 | `prepare_transition`, "the ONE place … a status transition is validated" `core:specify_cli/status/transition_pipeline.py:316-463` | PASS | PASS | PASS | [OBS-read]. The seam X-A used (1 site) |
| W6 | `_FORWARD_ORDER`, `_is_backward_transition`, `_lane_targets_for_emit` `core:specify_cli/cli/commands/agent/tasks_finalize_validation.py:44-83` | PASS | MISREADS: `move-task in_progress → done` plans the hops `for_review, in_review, approved, done`; `planned → in_progress` plans `claimed, in_progress` | PASS by not matching: no state is ever "backward" | [OBS-probe P2§4] |
| W7 | `_wire_contract_allows_force_free` → Events `validate_transition`; `emit_force = not (legal_force_free and wire_allows_force_free)` `core:…/tasks_transition_core.py:253-292, 386-394` | PASS with an accommodation: on 12, `in_progress → planned` and `approved → planned` are written `force: true` though the shipped lifecycle declares both as the ordinary `reset` edge; on 13 they are not | MISREADS: any backward edge not in Events' table returns "not force-free" (fail-closed `return False`, `:291-292`), so a definition-legal move is recorded forced | Not reached (never backward). Called directly it returns `False` | [OBS-probe P2§4] |
| W8 | Row built `core:specify_cli/status/emit.py:162-179`; shape `core:specify_cli/status/models.py:506-613`. Keys written: `event_id, mission_slug, mission_id, wp_id, from_lane, to_lane, at, actor, force, execution_mode, reason, review_ref, evidence, policy_metadata` plus `review_result`, `reason_source` when set | PASS | PASS | The value object takes any string; `from_dict` read-back refuses (`models.py:585-586`), so `verify_event_readback` (`store.py:359-376`) fails the write | [OBS-probe P3§3]; [OBS-read] for read-back |
| W9 | Append: existing text kept byte for byte, new rows added, atomic replace `core:specify_cli/status/store.py:378-417` | PASS | PASS | PASS | [OBS-read] |
| W10 | Materialise after append: `reduce_shared_state(raw_events)` = Events `status.reduce` = `diary.reduce` `core:specify_cli/status/reducer.py:441-443`; failure only warns (`emit.py:885`, batch `:1212`) | PASS | PASS | REFUSES (`StoreError` at Core's typed read first; `DiaryError` behind it) | [OBS-probe P2§5] |
| W11 | Step-named Mission facts (`SpecifyStarted` … `TasksCompleted`) `core:specify_cli/status/lifecycle_events.py:106-115`, written by create, setup-plan, finalize | PASS | PASS | PASS for the Work Package move; MISREADS the Mission for any type without those steps | [OBS-read]; [PRIOR] research Mission writes `SpecifyStarted` |
| W12 | `runtime/next` run facts (`spec_kitty_events.mission_next`), free-string step ids, in the git-ignored run journal | PASS | PASS | PASS; carries no unit state | [OBS-read]; [PRIOR] X-C |
| W13 | Dossier and decision events (`dossier/events.py`, `decisions/*`): no lane fields | PASS | PASS | PASS | [OBS-read] (imports only) |

### 2.2 Events library: decode and fold (what Core's reads go through)

| # | Point (`ev12` line / `ev13` line, `src/spec_kitty_events/`) | S-a | S-b | S-c | Evidence |
|---|---|---|---|---|---|
| E1 | `diary.StatusEvent.from_dict` → `Lane(value)` `diary.py:602-606` / `607-611` | PASS | PASS | **REFUSES**, both versions: `DiaryError: … 'prepare' is not a valid Lane` | [OBS-probe P1§A] |
| E2 | `parse_diary` partition `diary.py:2219-2251` / `2063-2095`: unknown *keys* on a lane row pass; a row with `event_type` is skipped (`:2216` / `:2060`); an unknown `kind` fails loud (`:2242` / `:2086`) | PASS | PASS | PASS only for a non-lane row | [OBS-probe P1§H, P1§I] |
| E3 | Continuity in `_arbitrate_event`: `str(new_event.from_lane) != current_lane` → dropped unless forced or seed-exempt `diary.py:1682-1737` / `1537-1562`; first row of a unit always applies | PASS | PASS: illegal edges, a missing `claimed`, a move out of `done` all fold | PASS on pre-parsed rows (`reduce_parsed`): normal, rework loop, any file order | [OBS-probe P1§B, P1§C] |
| E4 | Rejection ranking by name: `_REJECTION_ROLLBACK_TARGETS`, `_is_rollback_event`, `_same_timestamp_verdict`, `_continuity_exempt` `diary.py:1198-1240, 1582-1638` / **removed** | PASS (the incumbent's rule) | 12: MISREADS where the definition means something else by `in_review → planned｜claimed｜in_progress`: a stale one reopens a `done` unit. 13: PASS | Never fires | [OBS-probe P1§D, P1§E] |
| E5 | Order repair by name: a real `approved → X` sorts after its approval `diary.py:1926-2023` / `1770-1867` | PASS | MISREADS under clock skew for every other departure, incumbent edges included (`in_review → done`, `in_review → approved`, `claimed → in_progress` are dropped) | MISREADS under skew; a state that happens to be *named* `approved` gets the repair | [OBS-probe P1§F, P3§4, P4§B] |
| E6 | Claim slots written only on `planned → claimed` `diary.py:1321-1343` / `1234-1256` | PASS | MISREADS if the claim is another edge: `agent=None` | MISREADS: never written | [OBS-probe P1§G, P2§5] |
| E7 | Verdict slot: populated whenever the row carries one; an explicit `None` only on exits from `in_review` `diary.py:1420, 1761-1763` / `1333, 1584-1586` | PASS | MISREADS if review happens in another state | MISREADS: a verdict-less exit keeps the earlier cycle's `changes_requested` | [OBS-probe P1§G] |
| E8 | `State.summary` built from the enum `diary.py:2352` / `2196` | PASS | PASS | MISREADS: nine keys, all zero | [OBS-probe P1§B] |
| E9 | `force=True` is never dropped `diary.py:1731` / `1545` | PASS | PASS | PASS | [OBS-probe P1§D, P3§4]. Name-free; meaning open (§3.3) |
| E10 | Seed rules by actor prefix `migration:` `diary.py:1250-1268` / `1217-1230`; on 12 mixed with `_is_bare_sibling` (`→ approved`, `from approved`) `:1276-1301` | PASS | PASS | PASS | [OBS-read] |

### 2.3 Events library: surfaces Core does not put on the read path

| # | Point | S-a | S-b | S-c | Evidence |
|---|---|---|---|---|---|
| E11 | `status.validate_transition`, edge table `_ALLOWED_TRANSITIONS` (30 pairs) `status.py:605-760` / `617-770`. Reached from Core only through W7 | 12: REFUSES the three unforced rejection edges the shipped lifecycle declares. 13: PASS | REFUSES each definition-legal new edge ("is not allowed"; "done is terminal; requires force=True to exit") | REFUSES at payload construction (`ValueError`) | [OBS-probe P2§1] |
| E12 | Payload model rule "to_lane in {'approved', 'done'} requires evidence" `status.py:583` / `595` | REFUSES rows Core writes today (6,743 of 32,107 lack `repos` [PRIOR]) | same | — | [OBS-probe P2§1, P2§2] |
| E13 | `reduce_status_events`, the strict reducer, with its own name rule `_rollback_aware_order` `status.py:822-843` / `836-857` (still in 13) | PASS | MISREADS: `in_progress → done` becomes an anomaly, the unit stays `in_progress` | Cannot be built | [OBS-probe P3§1]. Not imported by Core |
| E14 | JSON Schemas `schemas/lane.schema.json`, `status_transition_payload.schema.json`; producer row `producer_contract/data/lane.transitioned.v1.schema.json` (`to_lane` enum of ten, `additionalProperties: false`, `policy_metadata` an open object) | PASS | PASS (schemas hold no edges) | REFUSES | [OBS-probe P2§2]; [OBS-read] |
| E15 | `conformance.validate_event("WPStatusChanged", …)` → model → `validate_transition` | PASS | REFUSES | REFUSES | [OBS-probe P2§2]. Core calls `validate_event` only for `MissionCreated` (`core:…/mission_check_prerequisites.py:314`) |
| E16 | Status-transition parity corpus, 266 cases, oracle Core at `512567ee` (`ev13:service/core-pin.json`) | PASS (pinned oracle) | PASS in CI; false as a description of Core once the definition decides | "unknown_lane" cases assert the refusal | [OBS-read] |
| E17 | `contracts/lane-vocabulary.md:16-20, 63-72, 99`; `tests/test_lane_vocabulary.py:34` | PASS | PASS | Contradicted: "exactly one canonical wire/event lane vocabulary"; emitting another value is a "forbidden pattern" | [OBS-read] |

### 2.4 Core readers

| # | Point | S-a | S-b | S-c | Evidence |
|---|---|---|---|---|---|
| R1 | Typed read of every lane row `core:specify_cli/status/store.py:709-765` (`StatusEvent.from_dict` at `:760`, Core's own `Lane`) | PASS | PASS | REFUSES the whole log, for every unit of the Mission | [OBS-probe P2§5]; [PRIOR] §4.2 |
| R2 | `reducer.reduce` → `reduce_parsed` `core:specify_cli/status/reducer.py:200-208`: `from_lane` of the next move, board, `next` | PASS | PASS | PASS only for hand-built row objects (`{'WP01': 'publish'}`) | [OBS-probe P2§5] |
| R3 | `materialize_snapshot` → `status.json`; consolidation's approved set and evidence read it by `REVIEWED_LANES` `core:specify_cli/consolidation/reconciliation_claim.py:144-172`, `wp_evidence.py:123, 1373`, `reconciliation_kernel.py:29` | PASS | MISREADS: "`approved` and `done` are reached only through a passed review" (`status_lanes.py:37-44`) is false once the definition allows `in_progress → done` | REFUSES | [OBS-read]; [OBS-probe P2§5] |
| R4 | Union merge by `event_id`, order `(at, event_id)` `core:specify_cli/status/event_log_merge.py:166-184` | PASS | PASS | PASS | [OBS-probe P2§7] |
| R5 | Fork check `detect_concurrent_fork` `:94-163`; "backward" ranked by Events' enum declaration order (`_FORWARD_RANK` `:24-37`). Called only from the git merge driver (`consolidation/drivers.py:250`); `lanes/auto_rebase.py:386` and `consolidation/bookkeeping_projection.py:520` union without it | PASS | MISREADS wherever the definition's stops and undos are not the incumbent's (`done` against `for_review`, `done` against `blocked`: no conflict) | MISREADS: terminal against rework, and two competing terminals, merge with no conflict | [OBS-probe P2§7]; [PRIOR] §5 |
| R6 | `TERMINAL_LANES`, `REVIEWED_LANES`, `NEVER_STARTED_LANES`, `is_acceptable_ending` `core:specify_cli/status_lanes.py:35, 44, 51, 65` | PASS | MISREADS (meanings assumed from names) | `is_acceptable_ending('publish')` is `False`: the terminal state with outcome `publication-achieved` is not an ending | [OBS-probe P2§3] |
| R7 | Acceptance: lane gate `core:specify_cli/acceptance/__init__.py:1478-1479`; "missing agent … no implementing claim recorded" `summary_core.py:114` (reads the slot E6 writes); verdict derivation needs lane in `("approved","done")` and an `approved` `review_result` `matrix.py:1286-1307` (reads the slot E7 writes) | PASS | REFUSES or stays pending for a lifecycle without the incumbent's claim and review states | REFUSES | [OBS-read]; [PRIOR] X-A §4.3 `accept` |
| R8 | Dependency readiness: "`approved` OR `done` OR `canceled`-with-operator-provenance satisfies" `core:specify_cli/status/dependency_verdict.py:12` | PASS | MISREADS | Never satisfied: dependants are refused | [OBS-read] |
| R9 | Progress and board: `DEFAULT_LANE_WEIGHTS` `core:specify_cli/status/progress.py:35-44`; five fixed columns | PASS | PASS | MISREADS (zeros; units on no column) | [OBS-read]; [PRIOR] X-A §4.3 |
| R10 | `status validate`: canonical-name check `core:specify_cli/status/validate.py:123-130`; legality replay against Core's machine `:161-194`; timestamp continuity `:214-274` | PASS | Reports every definition-legal new edge as "illegal transition" | Reports every row | [OBS-probe P2§5] |
| R11 | Repair and upgrade: `doctor mission-state --fix` refuses an unknown `to_lane` [PRIOR]; `rebuild_state.py` `_LANE_ORDER`; in-flight stop `_SETTLED_LANES = {approved, done, canceled}` `core:specify_cli/upgrade/in_flight.py:86, 317` | PASS | MISREADS | REFUSES (repair); MISREADS (a unit in `publish` is "in flight" for ever) | [OBS-read] |
| R12 | `orchestrator_api`: `wp_state_for(lane)` on every unit `commands.py:559-565`, `wp_lifecycle.py:90, 743-749`; fixed targets `Lane.IN_PROGRESS` `:853`, `Lane.IN_REVIEW` `:959` | PASS | MISREADS | REFUSES by traceback | [OBS-read]; [PRIOR] |
| R13 | What `force` meant, reconstructed from names: `review/rejection_signal.py:1-34`, `consolidation/preflight.py:680-720` discount a forced row only if it is shaped like the incumbent's rejection or review claim | PASS | MISREADS: the forced rows W7 manufactures count as guard bypasses | — | [OBS-read] |
| R14 | Core's own projections after the fold: implementer of record on `planned → claimed` by name `core:specify_cli/status/reducer.py:128-130`; cancellation provenance on `to_lane == canceled` `:109` | PASS | MISREADS (`implementer_of_record=None`) | MISREADS | [OBS-probe P2§5] |

### 2.5 Services (neither is on a `fc3e5231` user path; §7)

| # | Point | S-a | S-b | S-c | Evidence |
|---|---|---|---|---|---|
| V1 | Read service rc.5, `StatusReducer` (`PORTED_EVENTS_VERSION = "12.0.0"` `evsvc-rc5:service/event-log/…/StatusReducer.java:93`; rollback set `:96`; `approved` ordering `:203-235`; claim `:432`); `Lane.fromWire` throws "unknown lane" `…/domain/model/Lane.java:56-61`; rows with `event_type` are non-lane `…/codec/RowClassifier.java:79` | PASS | PASS, with 12.0.0's ranking (E4) | REFUSES the row as malformed ("a request route refuses it … a stream skips it") | [OBS-read] |
| V2 | Write service: `LaneMachine` "The 11-lane, 29-edge machine ported from core's WPState.check_transition" `ev13:service/command-cli/…/authority/LaneMachine.java:10-47`; `TransitionFold` names `PLANNED/CLAIMED` `:100`, `IN_REVIEW` `:93, 132` | PASS | REFUSES definition-legal edges (`ILLEGAL_TRANSITION`) | REFUSES | [OBS-read] |

**Reading of the ladder [INF].** For S-a the only refusals are Core's intake and nothing in Events. For S-b no Events point
on Core's path refuses; five misread (E4 on 12, E5, E6, E7, and W7's use of E11). For S-c the first refuser in each
direction is a decoder: Core's at R1 and W2–W4, Events' at E1, the Java one at V1.

---

## 3. Is record continuity independent of lifecycle legality today?

### 3.1 What the fold needs, rule by rule

| Fold rule | Needs lane *names*? | 12.0.0 | 13.0.0 | Kind |
|---|---|---|---|---|
| Decode lane fields through the closed enum (E1) | Yes: the whole vocabulary | present | present | vocabulary |
| Deduplicate by `event_id` (first kept; same-id seeds by canonical minimum) `diary.py:2063` / `1907` | No | present | present | record |
| Order by `(at, event_id)` | No. Depends on wall clocks | present | present | record |
| First row of a unit applies whatever its `from` | No: the fold knows no `initial` | present | present | record |
| Continuity: `from` equals the state in force, else dropped (E3) | No: equality of two tokens | present | present; a dropped real row is logged `WARNING` | record |
| `force=True` never dropped (E9) | No | present | present ("pending the semantics of exceptional records") | record, meaning open |
| Seed handling by actor prefix `migration:` | No (an actor convention) | present, entangled with the two rows below | present, name-free | record provenance |
| **Rejection outranks forward** (`in_review → planned｜claimed｜in_progress`; `for_review →` those with a `review_ref`): exempt from continuity, wins equal-`at` (E4) | **Yes**: `in_review`, `for_review`, `planned`, `claimed`, `in_progress` | **present** | removed | **lifecycle semantics** |
| **Rollback seed against its bare sibling approval** (`_is_bare_sibling`) | **Yes**: `approved` | **present** | removed | **lifecycle semantics** |
| **A real `approved → X` sorts after its approval** (E5) | **Yes**: `approved` | present | **present** | order repair, keyed on one name |
| **Claim triple written on `planned → claimed`** (E6) | **Yes**: `planned`, `claimed` | present | **present** | slot semantics |
| **Explicit `None` verdict on exits from `in_review`** (E7) | **Yes**: `in_review` | present | **present** | slot semantics |
| **Summary keyed by the enum** (E8); sentinels `genesis`, `uninitialized` reserved (`diary.py:205, 2083-2104` / `210, 1927-1948`) | **Yes** | present | **present** | presentation |
| Terminality (nothing leaves `done`/`canceled` unforced) | — | **absent** | **absent** (a first draft had it; "withdrawn before release", `ev13:COMPATIBILITY.md:118-120`) | — |
| Edge legality | — | absent from the diary fold; present in `validate_transition` and `reduce_status_events` | same | legality, off Core's read path |

**Answer to "does the 13.0.0 fold still contain a state-name-dependent rule?"** Yes: four (order of `approved` departures,
claim slots, verdict clearing, the summary), plus the decoder in front and two reserved sentinels. Lane-name references in
`diary.py` fall from 22 on `v12.0.0` to 15 on `main` (`grep -o "Lane\.[A-Z_]*"`). Only one of the four changes *which rows
apply*. Events says so itself: "the fold still orders a real `approved -> X` after its approval by lane name"
(`ev13:COMPATIBILITY.md:222-224`), and counts "the lane-named `approved -> X` ordering" among the rules the release
leaves (`:43-45`).

### 3.2 Demonstrated on histories

| History | 12.0.0 | 13.0.0 | Probe |
|---|---|---|---|
| S-c through the raw entry (`diary.reduce`, what `materialize` uses) | `DiaryError` | `DiaryError` | P1§A |
| S-c pre-parsed: normal; rework loop then `publish`; same rows in reverse file order | `publish` in all three; summary nine zeros | same | P1§B |
| S-b `in_progress → done` unforced; `planned → in_progress` with no claim; `done → in_progress` unforced then `done` again | folds to `done`; no complaint | same | P1§C |
| Incumbent: approval at t6, **unforced** rejection at t7, both from `in_review` | `planned` (rejection wins by name) | `approved`; rejection dropped, `WARNING` | P1§D |
| Same with the rejection **forced** (what `move-task` writes) | `planned` | `planned` | P1§D |
| S-c: `assess → publish` against `assess → prepare`, either order | the row folded first holds; the other is dropped **silently** | same; `WARNING` | P1§D |
| S-c: two competing terminal states (`publish`, `withdrawn`), either order, and at an equal `at` | first folded holds; at an equal `at` the smaller `event_id` wins | same; `WARNING` | P1§D |
| Incumbent: `in_review → done` at t6, stale unforced `in_review → planned` at t7 | **`planned`**: a done unit is reopened by an unforced row | `done` | P1§E |
| Clock skew: arrival stamped later than the departure that followed it, `approved → done` | `done` (repaired) | `done` | P1§F |
| Same skew on `in_review → done`, `in_review → approved`, `claimed → in_progress` (all incumbent edges) | departure **dropped**, unit stays behind, silently | dropped, `WARNING` | P1§F, P3§4 |
| Same skew on S-c `assess → publish` | dropped | dropped, `WARNING` | P1§F |
| Same skew on an S-c state *named* `approved` with another meaning | repaired | repaired | P1§F |
| Through Core's door: `planned → claimed` stamped 2027-06, then `claimed → in_progress` now | **returns the event; the log grows to 3 rows; folded state and `status.json` stay `claimed`**; no warning | same state; `WARNING` | **P4§B** |

### 3.3 Where the opposite reading holds and where it fails

*Observed.*

- **Holds: edges and terminality.** The diary fold applies any `(from, to)` whose `from` matches. It has no table and no
  terminal set (§3.1). This is why 7,458 of 32,107 recorded moves fail Events' published contract while all 863 logs fold
  **[PRIOR]**, and why S-b histories fold unchanged **[OBS-probe P1§C]**.
- **Fails on 12.0.0: the fold ranks by what a move means.** The rejection rule (E4) is in the library Core pins; Core
  cannot switch it off. P1§E shows it reopening a `done` unit.
- **Fails on both: continuity is decided on wall-clock order.** A row is "inconsistent with the record" when a predecessor
  sorts after it. P4§B shows the consequence end to end. Core's own validator message says "a clock-skew ordering anomaly
  the reducer re-orders" (`core:specify_cli/status/validate.py:263-268`); the reducer re-orders one shape only
  (`ev13:COMPATIBILITY.md:956-974`, the 10.5.1 note, names only departures from `approved`).
- **Fails on both: the exemption from continuity is set from a legality answer.** `force` makes a row immune (E9). Core
  sets it for backward moves from Events' validator (W7). Pairs Core's machine accepts unforced with a reason and a review
  reference, against Events' answer and the row written **[OBS-probe P2§4]**:

  | Move | Core legal unforced | Events 12 allows unforced | written forced on 12 | on 13 |
  |---|---|---|---|---|
  | `in_progress → planned` | yes | no | **yes** | no |
  | `approved → planned` | yes | no | **yes** | no |
  | `approved → in_progress` | yes | yes | no | no |
  | `in_review → planned` (no structured result at plan time) | no | no / 13: yes | yes | yes |
  | `in_review → in_progress` | no | yes | yes | yes |

  So on 12.0.0 *which rows can never be dropped* is decided by Events' copy of the incumbent table.
- **Holds for S-c inside the fold; fails at its edges.** With the decoder bypassed the fold's result is right for every
  S-c history tried, and wrong in its slots: no claimant (P1§G), a stale `changes_requested` verdict after a verdict-less
  exit (P1§G), a zero summary (P1§B).

### 3.4 What a fold would need from a definition for S-c

| Need | From the definition? | Basis |
|---|---|---|
| Which row applies (continuity) | **Nothing.** Token equality | P1§B, P1§D |
| The set of terminal states | **Not needed by the fold.** It enforces no terminality on either version | §3.1; P1§C |
| Correct result under clock skew | **Nothing from the definition; something from the row** that no row carries: which row it follows. `from_lane` names a state, not a predecessor | P1§F, P3§4, P4§B; row keys P3§3 |
| Claim and verdict slots | Either the definition says which transition is a claim or a review exit, or the row writes its slots itself. An annotation row already writes the claim triple with no lane rule **[OBS-probe P3§2]**; Core already has the seam (`annotation_delta`, `core:…/transition_pipeline.py:111-131`) | P3§2 |
| Summary | The Mission's state list, or none | P1§B |
| Readers (not the fold): acceptable ending, outcome, "started", "reviewed", stop or undo for the fork check | **Yes**: terminal flags, `outcome`, and a classification the lifecycle shape does not have (R5–R8) | §2.4 |

### 3.5 Definition provenance

*Observed.*

- **No status row carries a reference to a definition or a revision.** `build_status_event(...).to_dict()` keys:
  `actor, at, event_id, evidence, execution_mode, force, from_lane, mission_id, mission_slug, policy_metadata, reason,
  review_ref, to_lane, wp_id` **[OBS-probe P3§3]**. `MissionCreated` carries `mission_type` as a string id only
  (`ev12:lifecycle.py:143`). The digest lives in `mission-type/provenance.yaml`
  (`core:runtime/next/mission_definition.py:514`), and the recorded definition contains no lifecycle (W1).
- **A lane row tolerates unknown keys in both decoders.** Events' raw parser folds a row carrying `definition_ref` and
  `definition_digest` (P1§H); Core's reader accepts it (P2§6). `policy_metadata` is an open object in the diary, in Core
  (it already carries `lane_head`, `wp_window`, `core:…/transition_pipeline.py:203-257`) and in the producer schema (E14).
  Precedent for a Core-added top-level key: `reason_source` (`core:specify_cli/status/models.py:541, 573-574`), which
  Events' diary type does not declare.
- **Core's typed re-serialisation drops unknown top-level keys** (`to_dict_keeps_definition_ref=False`, P2§6). Append and
  union keep raw rows (W9, R4). Which Core paths rewrite rows from typed objects was not traced.
- **Not tolerated:** a new top-level field on the wire payload (`StatusTransitionPayload`, `extra="forbid"`,
  `ev12:status.py:471`) or on `lane.transitioned.v1` (`additionalProperties: false`).

*Where a reference is needed* **[INF]**. A reader that sees `assess` and holds the Mission directory can find the
recorded definition, provided the lifecycle is recorded with it (X-A did this; the digest changed, `x-a-record.md:551-553`).
A per-row reference becomes necessary in three cases: a reader given only the log (the dossier reader "reduces it directly
at a pushed commit", `ev12:diary.py:5-8`; the read service); a decoder that still validates names and must know against
which set (X-A's "process-wide admission", `x-a-record.md:537-540`); a Mission whose definition can change in flight
(today refused: "a recorded definition is never replaced"). The fold itself needs none.

---

## 4. Histories: what is recorded, and who decided

| History | What is in `status.events.jsonl` afterwards | Who decided | Evidence |
|---|---|---|---|
| Normal move | One lane row, `force: false` | Core's machine in `prepare_transition`; on every later read, Events' fold decides the state | P4§A |
| Refused: illegal edge | **Nothing.** Log checksum and row count unchanged; `TransitionError` | Core (`wp_state`) | P4§C |
| Refused: unknown state, forced or not | **Nothing** | Core | P4§C; [PRIOR] |
| Failed guard | **Nothing.** The reason is in the exception text only. A *passed* guard leaves no record either, beyond payload it happened to require (`evidence`, `review_result`, `review_ref`) | Core's state classes | [OBS-read] `transition_pipeline.py:445-463` |
| Failed after append (materialise) | The row; a stale `status.json`; a log warning | — | [OBS-read] `emit.py:885, 1212` |
| Retried, move already made | **Nothing**: `claimed → claimed` is "Illegal transition" | Core | P4§D; [PRIOR] eight-process race |
| Retried rejection (second queued) | On 12: a forced `planned → planned` row | Core, forced through W7 | `ev13:COMPATIBILITY.md:172-177` (Events' report; not re-run) |
| Override by a person | A lane row with `force: true` and a free-text `reason` | Core: force needs actor and reason | P4§D |
| Tool-set `force` (backward `move-task`; review claim; attestations; migrations) | The same boolean. Told apart only by conventions: reason prefix "backward rewind: …", `review_ref` sentinels, `policy_metadata` markers, actor prefix `migration:` | Core, from Events' validator for the first | P2§4; [OBS-read] R13; [PRIOR] §3.3 |
| Repaired | Seed rows (`actor: migration:*`), forced attestation rows; `--fix` rewrites and quarantines | Core's migrations; the fold gives seeds standing by actor prefix | [OBS-read]; [PRIOR] |
| Conflicting (two clones) | **Both rows**, united. The fold applies one and drops the other: silently on 12, with a library `WARNING` on 13 that `--json` silences. `State` shows nothing. If the merge driver ran and the fork involves a `canceled` or a backward incumbent move, git holds a conflict and a person edits the log | 12: the fold, by name then by clock. 13: the clock. | P1§D; `ev13:COMPATIBILITY.md:207-217` |
| Recorded but not applied (skew) | The row; state unchanged; the command reported success | The fold, by clock | P4§B |

**What the current record cannot represent** (against the open decision "the representation of a progression fact, an
override and a refusal", `wf:docs/plans/open-decisions.md`, residue of "Who holds the legality of a change of standing"):

1. **A refusal.** No row kind. An unknown `kind` fails loud in both parsers; a row with `event_type` would be kept and
   ignored by every reader.
2. **A guard evaluation**, passed or failed. This matters for the shape Charter is about to serve, where a guard entry
   may be `blocking: false` (R5 §A3): a failed non-blocking guard lets the move proceed and has nowhere to be noted.
3. **An override as distinct from a mark.** One boolean and a string carry at least five things: a person's override, the
   tool's reading of Events' table, a review claim, an attestation, a migration. It also carries a record-level effect
   (never dropped) that no writer states. No field for authority, scope or evidence.
4. **Which transition was taken.** The lifecycle shape names transitions by `event` (`claim`, `start`, `approve`,
   `reset`); a row holds only `(from, to)`.
5. **A state outside the ten names; a terminal outcome** (`publication-achieved`).
6. **The definition or revision the move was decided under.**
7. **A conflict and its resolution.** No reconciliation record exists in the library (R5 §C7). A dropped row is a log
   line at best.
8. **Which row a row follows.**

---

## 5. Compatibility ledger

Rules used. `ev13:contracts/versioning-and-compatibility.md`: major for "Widening or narrowing the canonical lane
vocabulary" (`:32`) and for "Any change … that makes a previously-accepted envelope rejected, or a previously-rejected
envelope accepted" (`:39`); "Adding a new event type with its own payload model is **additive** and takes a minor bump"
(`:42`); "An unreleased version sitting on `main` is still open: a later change under `src/` may keep the same version
until the release is cut" (`:84-88`). `ev13:contracts/lane-vocabulary.md:63-72`: "Adding or removing a canonical lane is a
breaking contract change … consumers on the previous major **fail closed** on the new value". Fold changes have shipped
below major by ruling: 10.5.1 a patch, 11.5.0 "minor by ruling D4" (`ev13:COMPATIBILITY.md:956, 300`).
"Breaks" = refuses or crashes; "degrades" = works with a wrong or missing reading; "unaffected".

| # | Events-side change | Forced by | Bump under the contracts | Existing logs | Goldens and fixtures | Old readers (Core ≤ 4.0.0 on 12.x) | In-flight Missions across an upgrade | Acceptance, consolidation | Read service rc.5 (CI) | Write service | Team Kitty / dossier |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L0 | None | S-a | — | unaffected | unaffected | unaffected | unaffected | unaffected | unaffected | unaffected | unaffected |
| L1 | None; Core keeps asking the validator | S-b, as it stands | — | unaffected | unaffected; the parity corpus stops describing Core | unaffected in decoding; **degrades**: sees forced rows for ordinary moves | unaffected | **degrades**: force discounts and claim, review slots misread (R3, R7, R13) | unaffected (12.0.0 port) | would **break** (refuses the edges) if bound | degrades the same way, if it reads `force` |
| L2 | Adopt 13.0.0 as written (ranking removed; three rejection edges valid unforced) | S-b, only if lifecycle-neutral continuity is wanted | **major**, already declared | unaffected: 874 of 874 logs fold the same (Events), 863 of 863 (Crossroads) | one golden changes (`seed-lane-authority`), three fixture ids flip, one new replay pair; 1 of 56 service ledgers reduces differently | unaffected in decoding; **degrades** in one fork: a 12.x clone folds approval-then-unforced-rejection to `planned`, a 13.x clone to `approved` (P1§D) | **degrades** while clones are on different majors; the merge driver runs whichever `spec-kitty` is first on `PATH` [PRIOR] | "Core's accept gate reads the folded lane, so it passes" (`COMPATIBILITY.md:92`); 16 Core test failures reported if Core stops forcing, 3 regardless (`:162-180`; not re-run) | **degrades**: rc.5 is the 12.0.0 port; the 13.0.0 port is on `main` with no `service-v*` tag | `LaneMachine` unchanged; `TransitionFold` ported on `main` | unknown; a 12.x reader diverges in the same fork |
| L3 | **Lane fields accept identifiers outside the enum at decode** | S-c, on the lane-row route | **major** (`lane-vocabulary.md:63`), though the envelope is unchanged | unaffected (every recorded value is one of the ten) | every "unknown lane is refused" fixture flips; `EXPECTED_CANONICAL_LANES` and the schema enums go | **breaks**: one such row makes the whole Mission unreadable, to commands about other units too, and `--fix` refuses [PRIOR §4.2] | unaffected unless the Mission's own definition declares other states | **breaks** in Core until those readers know the definition (R6–R8) | **breaks** for such a log (malformed row) | would **break** | **breaks** for typed readers; an untyped one "will accept an unknown lane value silently" (`lane-vocabulary.md:78-84`) |
| L4 | **A new event family** for open-name progression, beside lane rows | S-c, on the other route | **minor** if Events defines it (`versioning…:42`); no Events change if Core keeps it private | unaffected | unaffected; new fixtures | **degrades**: the rows are skipped and kept (E2, R1, R11); such a Mission shows no units | unaffected | **degrades**: nothing to accept or consolidate until a fold reads the family | unaffected; skips them (`RowClassifier.java:79`) | unaffected | **degrades** (skips) |
| L5 | Fold stops assigning claim and verdict slots by lane name | S-c for correct slots; S-b where claim or review is another state | fold boundary; precedent says patch or minor by ruling | **may change** reduced slots on logs where a non-`planned → claimed` row carries a claim sidecar or a non-`in_review` exit lacks a verdict; count unknown without the sample | replay goldens may change | degrades (older fold disagrees on slots) | degrades across mixed versions | reads those slots (R7) | port needed | port needed | unknown |
| L6 | Fold orders by cause for every state, not only `approved` | S-b, S-c under skew (and the incumbent) | fold boundary; 10.5.1 did the one-state version as a **patch** | **changes** the units whose row was dropped for skew. Bound from Events' replay: the 13.0.0 warning fired 20 times in 6 of 874 logs, all rows 12.0.0 already dropped (`COMPATIBILITY.md:135-136`) | replay goldens change | degrades (older fold keeps dropping) | degrades across mixed versions | unaffected in kind | port needed | port needed | unknown |
| L7 | `State.summary` no longer keyed by the enum | S-c | changes `State`'s shape, which 13.0.0 took care to keep ("`State`'s shape is unchanged", `:82`) | `status.json` text changes when rematerialised | goldens change | degrades | — | board and progress read it | port needed | — | unknown |
| L8 | A definition reference on the row | Direction (EH-IA §2), not the fold | none if inside `policy_metadata`; additive if a declared optional field (precedents `reason_source`, `profile_source`) | unaffected | unaffected or additive | unaffected (unknown keys ignored, P1§H, P2§6) | unaffected | unaffected | unknown keys: not verified in the Java codec | — | unknown |
| L9 | Record types for refusal, override, reconciliation | The open decision, not S-a..S-c | minor each as new event types; a change to the folds' output shape "is a major in Events" (reconciliation research, via R3 §5.5) | unaffected | additive | degrades (skipped) | unaffected | — | skipped | — | degrades |
| L10 | Retire `validate_transition` and the edge table | Direction ("a remnant due for retirement", `COMPATIBILITY.md:45-46`); no step forces it | **major** | unaffected | parity corpus and transition fixtures go | **breaks** `move-task` on backward moves unless Core has dropped the import first (`tasks_transition_core.py:273-274`) | — | — | — | `LaneMachine` is a separate copy | — |

**Worst rows.** L3: breaks every older reader for the whole Mission and is major by the vocabulary contract. L2: two
majors of the fold reading one log differently during a rolling upgrade, plus a CI pin on a read service that is one fold
behind. L5 and L6: the only rows that can change the reduced state of logs already written.

---

## 6. Verdict on the opposite reading

### 6.1 S-a — holds

*Observed.* No Events point refuses or misreads (§2.2, §2.3 columns S-a). The parity oracle is a pinned Core commit, so
Events' CI does not notice.

*Restrictions that are not Events changes.*

1. Core refuses the supplied lifecycle at intake (W1), and nothing supplies one yet: Charter's lifecycle read is on an
   unmerged branch (R5 §A3) and no Open Packs Mission Type references the lifecycle (R5 §B5).
2. The shipped file is not yet a complete statement of the incumbent: driven from it, 46 status tests fail, 23 for a
   refusal the file does not declare and 23 for a different condition on exits from `in_review` **[PRIOR]**
   (`x-a-record.md:391-449`).
3. The file has no `genesis`; Core's seed row `genesis → planned` is then a record convention outside the definition.
   The fold accepts any first row (§3.1).
4. `force` keeps coming from Events' table, not from the definition (W7). On 12.0.0 two edges the file declares as plain
   `reset` are written forced.

*Minimal Events-side set:* empty.

### 6.2 S-b — holds with named restrictions; the continuity half fails on 12.0.0

*Observed.* Nothing in the library on Core's path refuses an S-b row (§2.2). The restrictions:

| # | Restriction | Where it sits | Removed by |
|---|---|---|---|
| b1 | The fold ranks rejection-shaped rows by name (E4) | Events 12.0.0 | Already in unreleased 13.0.0 |
| b2 | `force`, and with it immunity from continuity and the `force_count` consolidation reads, comes from Events' copy of the incumbent table (W7, E11) | Core's call into Events | Core alone; on 13.0.0 the three rejection edges stop being forced without a Core change |
| b3 | Claim and verdict slots are written by lane name (E6, E7); Core's acceptance reads both (R7) | Events 12.0.0 and 13.0.0 | Not in 13.0.0. Avoidable in Core for the claim (annotation, P3§2) |
| b4 | Departures other than from `approved` are dropped under clock skew (E5) | Events, both versions | Not in 13.0.0 |
| b5 | Every strict surface states the incumbent: `validate_transition`, `reduce_status_events`, the conformance validator, the parity corpus, `LaneMachine` | Events, off Core's path | Not in 13.0.0 |

*Minimal Events-side set:* empty for recording and folding S-b. **For continuity that does not depend on what a move
means:** the fold must not rank by name (done in 13.0.0, unreleased). Nothing else is forced on the Events side.

### 6.3 S-c — fails through the contract; holds only as a private record

*Observed.* Both versions refuse at decode (E1); the contract text forbids the emission (E17); schemas, conformance and
both Java sides refuse (E14, E15, V1, V2). 13.0.0 changes none of this (P1§A on 13; P2§1–2 unchanged apart from three
rejection edges).

*The two ways it holds with no Events change, and what each costs.*

| Variant | How | Evidence it works | Cost |
|---|---|---|---|
| Private dialect of lane rows | Core opens its own `Lane`, folds only through `reduce_parsed`, computes its own summary | P1§B, P2§5 (Core row objects with `prepare`/`assess`/`publish` fold to `publish` on the pinned 12.0.0) | Rests on an unstated property of an inner function typed `list[StatusEvent]`. Writes values the vocabulary contract forbids. Every other reader of the log breaks (L3 without the release). Slots wrong (b3). |
| Private row family | Core writes non-lane rows (`event_type`) and folds them itself | P1§I, P2§6: skipped by both Events versions, kept by Core's reader and repair (`core:specify_cli/migration/mission_state.py:1818-1833` delegates to `store.is_non_lane_event`), kept by the union | A second fold outside Events, against the allocation "Events … establish consistency of recorded state" (EH-18, R3 §1.4.9). Older readers see a Mission with no units (L4). The fork check does not see these rows (P2§7, last line). |

*Minimal Events-side set* (necessary conditions, not a design):

| # | Necessary condition | In unreleased 13.0.0? |
|---|---|---|
| N1 | State fields accept identifiers outside the enum at decode, in the Python decoder and both Java ones; **or** the record gains another row kind for progression that the fold reads | No |
| N2 | The fold does not rank moves by state name | **Yes** (E4 removed) |
| N3 | The fold does not order by state name, or does so for every state | No (E5 kept) |
| N4 | Slots are not assigned by state name, or the writer assigns them | No (E6, E7 kept) |
| N5 | The summary is not derived from the enum | No (E8) |
| N6 | The vocabulary contract, its test pin and the schema enums change with N1 | No |
| N7 | Not necessary for the fold; necessary for any reader without the Mission directory: the row or the Mission says which definition and revision | No (and no Core row has it, §3.5) |

Outside Events, S-c needs every Core point marked REFUSES or MISREADS in §2.1 and §2.4; Crossroads' X-A lists them
(`x-a-record.md:630-654`).

### 6.4 Release allocation, as evidence only

*Observed.*

- Core pins `spec-kitty-events>=12.0.0,<13` (`core:../pyproject.toml:81`). 13.0.0 is on `main`, untagged, and by Events'
  rule still open to further `src/` change under the same number (`versioning…:84-88`).
- Events states the conditions on Core's move to 13.0.0 as Core's: "the fork check on every path that unions status
  logs, and a refusal that leaves both sides visible" (`ev13:COMPATIBILITY.md:114-115`), a pin across the major, and a
  decision on forcing (`:144-160`). Its migration text still says Core pins `>=11.5.0,<12` (`:144`), which is stale.
- Wayfinder defers "Reconciling diverging records of progression" "until Core adopts Events 13"
  (`wf:docs/plans/open-decisions.md:1027-1033`). The 4.0 gate excludes Events service integration, and "The existing use
  of the Events library may remain" (R3 §2, via ADR-0011 §5). D8: definition-driven execution "is not a new 4.0.0 gate".

*What would and would not have to move, if someone chose each step* **[INF]**.

| Step | Events package | Core's pin | Events services | Contracts text | Core, Charter, Open Packs |
|---|---|---|---|---|---|
| S-a | nothing | stays `<13` | nothing | nothing | Core intake and interpreter; a completed lifecycle file; a supply path |
| S-b, restrictions accepted | nothing | stays | nothing | nothing | as S-a, plus Core's name-keyed readers for whatever the definition changes |
| S-b with neutral continuity | release of 13.0.0 as it stands | moves across a major | a read-service release on the 13.0.0 port, for CI conformance only | nothing new | Events' stated conditions on Core; this is the event the deferred reconciliation decision waits on |
| S-c through the contract | a major carrying N1 and N3–N6 (13.0.0 while still open, or the next), or a minor for a new family | moves, unless the family ships as a 12.x minor, for which no branch exists (`main` is the only line, `ev13:CLAUDE.md`) | read service must decode the new rows before its conformance is meaningful | `lane-vocabulary.md` amended (major by its own text) | all of X-A's list |
| S-c privately | nothing | stays | nothing | the vocabulary contract is breached (dialect) or bypassed (family) | a second fold in Core |

---

## 7. Library versus service

*Observed at `fc3e5231`.*

| Thing | State | Evidence |
|---|---|---|
| Events **library** in Core's process | On every read (fold) and on one write decision (`force`). 34 import sites by AST at `e7ad884e` [PRIOR]; at `fc3e5231` a line grep finds 33 import statements in the same module set (not re-counted by AST) | `grep -rn "from spec_kitty_events\|import spec_kitty_events" src` |
| Transition port | Unbound. `bind_work_package_transition_port` (`core:runtime/next/event_bridge.py:98`) is called only from inside `bind_event_bridge` (`core:runtime/next/_internal_runtime/events.py:269-288`), which has **no caller** in `src/`. The doors resolve `bound_work_package_transition_port() or _DEFAULT_PORT`, the local file adapter (`core:specify_cli/events/event_bridge.py:41, 81-86`). "Open-core binds none" (`event_bridge.py:15`) | grep, no call sites; no entry-point group for it in `pyproject.toml` |
| Status fan-out | `register_status_fanout_handler` (`core:specify_cli/status/adapters.py:150`) has no caller in `src/` | grep |
| `status/write_service_protocol.py` (786 lines) | Imported only by `specify_cli/services/{errors,client,launcher}.py` and re-exported; `specify_cli.services` is imported only by `cli/commands/service.py` (fetch, vendor) and `kernel/service_hosts.py` | grep |
| Read service | Pinned `service-v0.1.0-rc.5`, "for CI conformance only: the CLI never launches it" | `core:../pins/README.md`, `pins/read-service.source.yaml:5-9` |
| Write service | "not pinned yet: it waits for a release that carries it" | `core:../pins/README.md` |

*Risks that exist only if a service is later bound* **[INF]**.

1. **A third decider.** `LaneMachine` is a hard-coded copy of 29 edges with its own `Guards`. Bound as the writer it
   refuses S-b's new edges and all of S-c, whatever the definition says (V2). The 20 December ruling places such
   integration after 4.0.0; the direction says a service must not adjudicate legality.
2. **A second fold version.** The write service's `TransitionFold` and the read service's `StatusReducer` are ports. rc.5
   is the 12.0.0 port. A Core on 13.0.0 with a service on the 12.0.0 port reads one log two ways in the fork of P1§D.
   Only the Python fold warns; "Both Java folds … drop a row … with no log at all" (`ev13:COMPATIBILITY.md:218-219`).
3. **Three decoders to open, not one**, for N1.

None of the three is a risk on a `fc3e5231` user path today.

---

## 8. Findings, classified

| # | Finding | Class | Method |
|---|---|---|---|
| F1 | A legal move appended after a future-stamped predecessor is recorded, reported as success and not applied; only departures from `approved` are repaired. Core's validator text says the reducer re-orders the anomaly | **Demonstrated defect** (incumbent, 12.0.0 and 13.0.0; independent of any step) | probe P4§B, P1§F, P3§4; read |
| F2 | On 12.0.0 a stale unforced rejection-shaped row reopens a `done` unit | **Demonstrated defect** on the pinned version; corrected in unreleased 13.0.0 | probe P1§E |
| F3 | Events 12.0.0 and 13.0.0 refuse a state name outside the enum at decode; 13.0.0 did not change it | **Confirmed limitation** | probe P1§A, P2§1–2 |
| F4 | The diary fold checks neither edges nor terminality; S-b histories fold | Confirmed property (supports the opposite reading) | probe P1§C |
| F5 | Four lane-named rules remain in the 13.0.0 fold; two leave wrong slots for S-c and for S-b lifecycles that claim or review elsewhere | **Confirmed limitation** | read; probe P1§G, P2§5 |
| F6 | Under S-b, Core records definition-legal backward moves as forced because Events' table lacks the edge; forced rows cannot be dropped | **Confirmed limitation** of the present wiring; the forcing itself is a **deliberate transition accommodation** (RR18: "Retain Core's current forcing behaviour for now") | probe P2§4; read |
| F7 | A refused move, a failed guard and a retry leave nothing in the record; an override and a tool-set mark are one boolean | **Confirmed limitation**; its remedy is an open decision (**deferred capability**) | probe P4§C–D; read |
| F8 | No status row carries a definition reference; both decoders ignore unknown keys; `policy_metadata` is open | Confirmed property; whether a per-row reference is required is **design uncertainty** | probe P3§3, P1§H, P2§6 |
| F9 | Rows with `event_type` are skipped and preserved by every current reader | Confirmed property | probe P1§I, P2§6; read (Java, repair) |
| F10 | The fork check ranks by Events' enum order and does not see S-c forks or S-b's new stops | **Confirmed limitation** (as Crossroads found; re-probed for S-b) | probe P2§7 |
| F11 | `move-task` expands a move along a hard-coded forward order; an authored direct edge becomes four rows | **Confirmed limitation** (Core) | probe P2§4 |
| F12 | Two competing terminal states: the clock picks one, the other is dropped without a record on 12.0.0 | **Confirmed limitation**; what should hold is **design uncertainty** (the kept reconciliation questions) | probe P1§D |
| F13 | No service is bound; a bound write service would be a third decider | **Deferred capability** with a stated risk | read |
| F14 | The lifecycle shape names transitions by `event`, guards may be non-blocking, terminals may carry an `outcome`; the row has a place for none | **Design uncertainty** | read (R5 §A3 against P3§3) |

---

## 9. Candidate explanations and remediation ideas (kept apart from §§2–8)

**Candidate explanations [INF].**

- *Why the 13.0.0 fold kept the `approved` rule while removing the ranking.* It is not a ruling about what approval
  means; it restores an order that wall-clock sorting loses, and it was added for the one shape that had been reported
  (spec-kitty#4941). The same loss exists for every state. Read this way, F1 and N3 are one thing.
- *Why legality disagreement between Core and Events does no harm today, and would under S-b.* Core never refuses on
  Events' answer; it only marks. The mark is harmless while the two tables agree on which moves are ordinary. S-b is by
  definition the case where they stop agreeing.
- *Why S-c looks like an Events problem from Core and a Core problem from Events.* Each side's first refuser is its own
  decoder (R1, E1). Removing either alone changes nothing a user can see.

**Remediation ideas [IDEA].** None is recommended; each is listed with what it would touch.

| Idea | Touches Events? | Note |
|---|---|---|
| Core stamps a new row's `at` no earlier than the `last_transition_at` of the state it read under its lock | No | Addresses F1 for rows written through Core's doors in one clone. Does nothing for rows united from two clones |
| A row names the row it follows | Yes for the fold to use it; the key itself passes both decoders today (§3.5) | Makes continuity independent of clocks and of names; needs the fold to read it (L6) |
| Claim identity written by annotation instead of by the `planned → claimed` sidecar | No | The seam exists; P3§2 |
| Core computes `force` from its own decision and stops asking Events | No | On 12.0.0 two rejection edges lose their immunity in a fork; on 13.0.0 all do (Crossroads' `race69`). Wayfinder keeps the forcing as interim |
| Definition reference inside `policy_metadata` | No | Survives Core's typed round trip, unlike a new top-level key (P2§6) |
| New record kinds (refusal, override, reconciliation, open-name progression) as non-lane rows | Minor by Events' contract, or none if Core-private | Old readers degrade instead of breaking (L4, L9); needs a fold |
| Open the lane fields | Major | L3 |

---

## 10. Probe index and limits

All under `/tmp/claude-0/s/948274972839/scratchpad/phase2/l3-probes/`. Each script was run as
`…/trials/venv-core/bin/python -I <script> 12` and `… 13`.

| Probe | Script | Transcripts | Covers |
|---|---|---|---|
| P1 | `p1_fold.py` | `p1_fold.events12.txt`, `p1_fold.events13.txt` | §A raw S-c; §B parsed S-c; §C S-b edges; §D competing moves; §E stale rejection; §F skew; §G slots; §H extra keys; §I non-lane rows |
| P2 | `p2_validators.py` | `p2_validators.events12.txt`, `…events13.txt` | §1 wire validator; §2 conformance; §3 Core machine and sets; §4 force table and plans; §5 Core read path; §6 extra keys and `event_type` rows; §7 union and fork check |
| P3 | `p3_misc.py` | `p3_misc.events12.txt`, `…events13.txt` | §1 strict reducer; §2 claim by annotation; §3 row keys; §4 skew on incumbent edges |
| P4 | `p4_core_door_skew.py` | `p4_core_door_skew.events12.txt`, `…events13.txt` | §A control; §B skew through `emit_status_transition`; §C refusals; §D override and retry |
| — | `common.py` | — | row builder, log capture (loaded by `exec`, since `-I` drops the script directory) |

Limits.

- P4 uses a bare scratch Mission directory (a `meta.json`, a log, no git, no lanes, no coordination branch) and the flat
  door only. `move-task`, the transactional door and the batch door were not run. The predecessor in P4§B is stamped six
  months ahead; any skew larger than the gap between the two writes has the same shape, which P1§F and P3§4 show on the
  fold with minutes.
- P1 builds `diary.StatusEvent` objects with plain strings to reach `reduce_parsed`, as Crossroads did. That is outside
  the function's declared types.
- S-b and S-c were probed as rows and requests against today's code. No interpreter of a supplied lifecycle was built;
  X-A is the only run of one, on `e7ad884e` with Events patched.
- Java was read at the two pins, not run. Whether the Java codec ignores unknown keys on a lane row was not checked.
- Counts of existing logs that L5 or L6 would change are unknown; the one bound given is Events' own.
- Core's test suite was not run on 13.0.0; the "16 failures" figure is Events' report of a reviewer's run at Core
  `09c76ee6`.
- The probes left nothing in any repository (`git status --short` empty in spec-kitty, spec-kitty-events, open-packs;
  the untracked files in wayfinder are not mine). Scratch Mission directories were removed after the runs.
