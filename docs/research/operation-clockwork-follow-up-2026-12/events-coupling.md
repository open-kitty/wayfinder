---
okf_version: "0.2"
title: "Clockwork follow-up: the coupling between Core's state machine and Events"
description: "Who decides, records, folds and presents; which step toward definition-driven execution needs a change in Events; histories and compatibility. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, core, events, lifecycle, continuity, legality, compatibility, evidence]
related:
  - research/operation-clockwork-follow-up-2026-12
  - research/operation-crossroads-2026-12/experiments
  - research/operation-crossroads-2026-12/surviving-implementation
  - research/operation-event-horizon
  - research/reconciliation-event-2026-12
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
  - architecture/domain/operational-coordination
  - plans/open-decisions
audience:
  - profile: architect
    guidance_text: The hypothesis holds. This page grades three steps toward definition-driven execution by what each needs from Events, and states the release-allocation evidence without proposing a gate.
  - profile: kitty-maintainer
    guidance_text: The seam ladder names every point a state move passes in Core and in the Events library, with what each does for a supplied lifecycle.
---

# Clockwork follow-up: the coupling between Core's state machine and Events

*Research evidence, 22 December 2026. Not architecture and not a decision.
It proposes no release prerequisite. "Events" on this page is the Python
library Core imports, `spec-kitty-events`, unless a sentence says "service".*

## 1. The hypothesis, and what was already known

The commission's hypothesis: Core's surviving execution machinery is
materially intertwined with Events, such that safe remediation of the state
machine may require event-related changes.

**That the two are intertwined was already established** and is not re-shown
here. [Clockwork's traces](../operation-clockwork-2026-12/execution-traces.md)
read it at RC9. [Crossroads](../operation-crossroads-2026-12/surviving-implementation.md)
read and ran it at Core `e7ad884e` with Events 12.0.0: 34 import sites
classified, legality decided twice, every door's answer to an unknown state,
merge and repair, and 863 recorded logs replayed. The status package is
unchanged since in every file that matters: between `e7ad884e` and
`fc3e5231` only the review-window stamp changed (`lane_head.py`, 9 lines of
`transition_pipeline.py`, 13 of `work_package_lifecycle.py`, and 4 lines of
re-exports in `status/__init__.py`) [Lead: diff].

Paths on this page are under Core's `src/specify_cli/` unless they begin
`runtime/` or `kernel/`, which are under `src/`.

What was open is the consequence: **does a step toward definition-driven
execution need a change on the Events side, and which?** One delegate was
briefed to argue the opposite reading first and to try to break it: "a
first, useful step needs no change in Events, and record continuity can
already be kept independent of lifecycle legality." Its probes ran on Events
12.0.0 as Core installs it and on a checkout of unreleased 13.0.0
(`2cc55e8e`). The research session re-ran two of the four probe sets, the fold
and the write function, and got the saved transcripts; both re-runs are
kept.

Three of the results below were first shown by Crossroads' experiment on
Events and are marked prior: a state name outside the enum is refused at
decode; the inner fold takes foreign names; one foreign row blocks the whole
Mission. Crossroads also corrected its own trace on one point, which stands:
the fold that takes foreign names does not stand under Core's decisions as a
whole, because the snapshot Core materialises goes through the entry that
checks names.

Labels: **[Probe]** a library probe run in this follow-up, transcript kept;
**[Run]** observed in a journey ([journeys](./journeys.md)); **[Lead]**
re-run or re-read by the research session itself; **[Read]** source reading;
**[Prior]** recovered.

"The ten" on this page are the ten names of the Events library's lane enum
at 12.0.0: the nine lanes of the work-package lifecycle and `genesis`, the
state of a work package before its tasks are finalised. Core's own machine
has eleven state classes, the ten and one for an uninitialised unit. "The
fold" is the function that turns the status log into current state.

## 2. Who decides, records, folds and presents

| Role | Holder today | Where |
|---|---|---|
| Decides whether a move is legal | **Core**, from lane names in code | `status/wp_state.py`, through the one door `status/transition_pipeline.py::prepare_transition` |
| Decides whether the row is marked `force` on a backward `move-task` | **Events' copy of Core's table**, asked by Core | `cli/commands/agent/tasks_transition_core.py::_wire_contract_allows_force_free` calls `spec_kitty_events.validate_transition` [Lead] |
| Owns the lane vocabulary | **Events**: Core derives its authorable lanes from the library's enum; Core's module says the package "is the lane authority" | `status_lanes.py:3`, derivation at `:17-28` [Lead] |
| Records | **Core**: a locked, whole-file append to `status.events.jsonl` | `status/store.py`, `kernel/event_log_append.py` |
| Folds the record into state | **Events**: Core's reducer calls `diary.reduce_parsed` and `status.reduce` | `status/reducer.py` |
| Reads the folded state back to decide the next move, readiness, acceptance and consolidation | **Core** | the projection feeds execution |
| Presents | Core's board, progress and lifecycle views; the Events read service is pinned for conformance in CI and never launched | `pins/README.md` |

So the dependency runs both ways. Core takes its vocabulary and its fold
from Events; Events' edge table is, in its own words, a "read-side mirror"
of "core's lane machine" at a pinned Core commit
(`spec_kitty_events/status.py`, 12.0.0) [Lead]. Events' own compatibility
notes for 13.0.0 say "Events records outcomes and keeps the record
consistent; it does not decide which Mission transitions are legitimate",
and call the validation the library still holds "a remnant due for
retirement". In Wayfinder the same split is the substance of ADR-0008, which
is Proposed, and of the direction of 18 December, which the reference marks
decided.

## 3. Three steps, and what each needs from Events

The steps are graded by how far the supplied lifecycle departs from the
incumbent. The full ladder, one row per point a move passes, is in
[the delegate's record](./evidence/events-necessity.md#2-seam-ladder).

| Step | Needs no change in Events? | Is continuity independent of legality? |
|---|---|---|
| **A. The incumbent lifecycle, same names and edges, supplied as a definition and interpreted by Core** | **Yes**, on 12.0.0 and 13.0.0, because it changes no recorded row. The refusals are Core's own: its loader rejects a declared lifecycle. One accommodation remains: on 12.0.0 two edges the shipped lifecycle file declares as ordinary, `in_progress` to `planned` and `approved` to `planned`, are still written `force: true` | Not exercised: the names are the incumbent's |
| **B. The same state names with other edges or guards** | **Yes, with named restrictions.** Nothing in the library on Core's path refuses such a row: the fold checks neither edges nor terminality [Probe] | **No, on 12.0.0 as pinned**, in two places (section 4) |
| **C. State names outside the ten** | **No.** The row decoder refuses, on 12.0.0 and equally on 13.0.0 [Prior] [Probe] [Lead]; the vocabulary contract forbids the emission. It holds only as a record private to Core (section 6) | Yes for the inner fold on rows already parsed, where continuity is equality of two tokens [Prior] [Probe]; two slot rules then leave wrong values |

**The hypothesis holds, and this is its grading.** The only step that needs
nothing from Events is a restatement of the incumbent, which changes no
recorded row and delivers neither of the two properties the direction asks
of the record: state names as open identifiers, and a reference to the
executable definition. Step B can be recorded on the present library. It
cannot be read correctly: Core's acceptance reads the claim and verdict
slots the fold writes by lane name, and continuity on 12.0.0 depends on a
lane-named ranking. Of the changes B needs on the Events side, one exists,
in unreleased 13.0.0; the slot and ordering rules are in no version. Step C
needs a change of contract.

The restrictions of step B [Probe unless marked]:

| # | Restriction | Sits in | Removed by |
|---|---|---|---|
| r1 | The fold ranks a rejection-shaped row by lane name | Events 12.0.0 | Already in unreleased 13.0.0 |
| r2 | `force` comes from Events' copy of the incumbent table. A backward edge the definition allows and the table lacks is recorded as forced, and a forced row is never dropped by the fold | Core's call into Events | Core alone; the worklist's deferred entry keeps the forcing until Core adopts Events 13 |
| r3 | Claim and verdict slots are written by lane name (`planned` to `claimed`; exits from `in_review`). Core's acceptance reads both | Events, both versions | Not in 13.0.0. An annotation row can carry the claim [Probe]; nothing was shown for the verdict |
| r4 | Under clock skew, departures other than from `approved` are dropped | Events, both versions | Not in 13.0.0 |
| r5 | `move-task` expands a move along a hard-coded forward order: an authored direct edge `in_progress` to `done` is planned as four rows | Core (`tasks_finalize_validation.py`) | Core alone |
| r6 | Core's readers assume meanings from names: `approved` and `done` as "Lanes a work package reaches only through a passed review" (`status_lanes.py`), acceptable endings, dependency readiness, the fork check's notion of backward | Core | Core alone |

## 4. Is record continuity independent of lifecycle legality?

What the fold needs, rule by rule [Read; the behaviour rows probed]:

| Fold rule | Needs lane names? | 12.0.0 | 13.0.0 |
|---|---|---|---|
| Decode lane fields through the closed enum | yes, the whole vocabulary | present | present |
| Deduplicate by event id; order by time, then id | no | present | present |
| Continuity: a row applies when its `from` equals the state in force, else it is dropped | no | present, silent | present, logged as a warning |
| A forced row is never dropped | no | present | present |
| **A rejection out of review outranks a forward move** | yes | **present** | removed |
| **A real move out of `approved` sorts after its approval** | yes, one name | present | **present** |
| **Claim slots written on `planned` to `claimed`; an empty verdict only on exits from `in_review`** | yes | present | **present** |
| **Summary keyed by the enum** | yes | present | **present** |
| Edge legality, terminality | — | absent from this fold | absent |

So the fold Core uses does not adjudicate edges, which is why 7,458 of
32,107 recorded moves fail Events' published contract while all 863 logs
fold [Prior]. It is not neutral either:

- **On 12.0.0 it ranks by what a move means.** A stale, unforced
  `in_review` to `planned` row reopens a unit that is `done` [Probe]. This
  is the rollback exemption. The direction of 18 December had it removed,
  which 13.0.0 does; the interim risk on the pinned version was accepted.
- **The exemption from continuity is set from a legality answer** (r2).

A third property is not about legality and is recorded here because it
decides what "continuity" can mean for any lifecycle. **Continuity is
decided on wall-clock order.** Through Core's own write function, a legal
move appended after a predecessor stamped by a clock running ahead is
recorded and returned as a success, and the state does not change; the
write function says nothing on 12.0.0 [Probe] [Lead: re-run, transcript
kept]. The fold repairs this for departures from `approved` only. **This is
not new.** It is the residual that Core's own decision record on ordering
names: "a non-approval transition minted on a clock behind the event it
follows still sorts before that event" (Core ADR `2026-02-09-3`, amendment
of 22 October 2026, at `fc3e5231`), with the remedy placed after general
availability. Core's `agent status validate` is written to flag the shape as
a warning (`status/validate.py`, read and not run). The probe adds only the
view from the write function. It was run on a bare scratch Mission with a
hand-stamped predecessor, through `emit_status_transition` and not through
`move-task`.

**What a fold would need from a definition for step C: nothing.** Not the
terminal set, which it does not enforce. What it lacks is on the row, and no
row carries it: which row a row follows. `from_lane` names a state, not a
predecessor. What does need the definition is every reader after the fold:
acceptable endings, outcome, "started", "reviewed", and what counts as a stop
or an undo for the fork check.

## 5. What the record holds for each kind of history

| History | In `status.events.jsonl` afterwards | Decided by |
|---|---|---|
| Normal move | one lane row, `force: false` | Core's machine; on every later read, the fold |
| Refused: illegal edge, unknown state, failed guard | **nothing**; the reason is in the error text only [Probe] [Lead] | Core |
| Retry of a move already made | nothing: `claimed` to `claimed` is an illegal transition [Probe] | Core |
| Review rejection through `move-task` | one row, `force: true`, needing a feedback file even with `--force` [Run] | Core, with `force` from Events' table |
| Override by a person | a row with `force: true` and free text | Core |
| Tool-set `force` (backward move, review claim, attestation, migration) | the same boolean; told apart only by reason prefixes, sentinels and actor prefixes | Core |
| Cancellation | a row; `reason_source: operator` whenever a note is given, whoever gives it; `synthetic` without one [Run] | Core |
| Conflicting moves from two clones | both rows, united. The fold applies one and drops the other: silently on 12.0.0 | the fold, by name then by clock on 12.0.0; by clock on 13.0.0 |
| Recorded and not applied (clock skew) | the row; state unchanged; the command reported success | the fold |
| Work continued while governance was unavailable (`report`) | no trace in the status log or the Mission's event file [Run] | — |

Against the open decision on "The representation of a progression fact, of
an override and of a refusal", the present record cannot represent: a refusal; a
guard evaluation, passed or failed, which matters once a guard entry may be
non-blocking; an override as distinct from a mark; which named transition
was taken, where a row holds only a pair of states; a state outside the ten;
a terminal outcome; the definition or revision a move was decided under; a
conflict and its resolution; which row a row follows.

Undertaking-level facts are outside the event record altogether. Acceptance
and landing are fields of `meta.json`; Core has no Mission completion or
closure event [Lead: search of `src/`]. For a Mission without work packages
the only tracked trace of completion is the line of the `next` call that
answered `terminal`; the run's completion event is in clone-local state.

## 6. Step C without an Events change, and what each way costs

| Way | How | Shown to work | Cost |
|---|---|---|---|
| A private dialect of lane rows | Core opens its own lane type, folds only through `reduce_parsed`, computes its own summary | rows with `prepare`, `assess`, `publish` fold to `publish` on pinned 12.0.0 [Probe] [Lead] | rests on an unstated property of an inner function; writes values the vocabulary contract forbids; every other reader of the log breaks, for the whole Mission; slots wrong |
| A private row family | Core writes rows with a top-level `event_type` and folds them itself | such rows are skipped and kept by both Events versions, the Java read service at rc.5 (read), Core's reader, Core's repair and the union merge [Probe; the Events half re-run by the lead] | a second fold outside Events, against the allocation that Events establishes consistency of recorded state; older readers see a Mission with no units; the fork check does not see the rows |

Neither is recommended. They are recorded because they mark the boundary: the
log already has a kind of row every current reader ignores without losing
it, while one row with an unknown lane value makes the whole Mission
unreadable to all of them [Prior] [Probe].

Necessary conditions on the Events side for step C through the contract,
stated as conditions and not as a design: state fields accept identifiers
outside the enum at decode, in the Python decoder and both Java ones, or the
record gains another row kind for progression that the fold reads; the fold
neither ranks nor orders by state name; slots are not assigned by state name;
the summary is not derived from the enum; the vocabulary contract, its test
pin and the schema enums change with the first. Of these only "does not rank
by name" exists, in unreleased 13.0.0.

## 7. Compatibility

Bump classes are Events' own: widening the lane vocabulary is major; a new
event type with its own payload is minor; an unreleased version on `main` is
still open to change under the same number.

| Change | Forced by | Bump | Existing logs | Older readers | In flight, across an upgrade | Acceptance and consolidation |
|---|---|---|---|---|---|---|
| None | step A | — | unaffected | unaffected; two ordinary edges still appear forced on 12.0.0 | unaffected | unaffected |
| None, Core keeps asking the validator | step B as it stands | — | unaffected | degrade: ordinary moves appear forced | unaffected | degrade: force discounts and slots misread |
| Adopt 13.0.0 as written | step B, if neutral continuity is wanted | major, already declared | unaffected: all sampled logs fold the same [Prior] | one fork reads differently on 12.x and 13.x clones | degrades while clones are on different majors | Events reports Core test failures if Core also stops forcing; not re-run |
| Lane fields open at decode | step C, on the lane-row route | **major** | unaffected | **break**: one such row makes the Mission unreadable, and repair refuses | unaffected unless the Mission declares other states | break in Core until its readers know the definition |
| A new event family beside lane rows | step C, on the other route | minor if Events defines it | unaffected | degrade: rows skipped and kept, the Mission shows no units | unaffected | degrade until a fold reads the family |
| Fold stops assigning slots by name; fold orders by cause for every state | steps B and C, and the incumbent under skew | fold boundary | **may change** the reduced state of logs already written; Events' replay bounds the second at 20 rows in 6 of 874 logs | degrade | degrade across mixed versions | read those slots |
| A definition reference on the row | direction, not the fold | none inside `policy_metadata` | unaffected | unaffected: unknown keys pass both Python decoders [Probe]; the Java codec not verified | unaffected | unaffected |

Worst rows: opening the lane fields breaks every older reader for the whole
Mission; adopting 13.0.0 gives two folds of one log during a rolling upgrade,
with the CI read-service pin one fold behind; the slot and ordering changes
are the only ones that can alter state already recorded.

## 8. Library and service

Nothing binds a service at `fc3e5231`. `bind_event_bridge` has no caller;
the transition port resolves to the local file adapter; the status fan-out
has no registered handler; the read service is pinned for conformance in CI
and never launched; the write service is not pinned [Read] [Prior, unchanged].

Risks that exist only if a service is later bound: the write service's
`LaneMachine` is a third hard-coded copy of the edges and would refuse what a
definition allows; the Java folds are ports of a specific library version and
drop rows without a log line; opening the vocabulary means three decoders,
not one. None is on a user path today, and nothing here argues for binding
either service.

## 9. Release allocation: evidence, for an explicit decision if one is wanted

- Core pins `spec-kitty-events>=12.0.0,<13`. 13.0.0 is on Events' `main`,
  untagged; the latest tag is `v12.0.0` [Lead: tags].
- Events states the conditions of Core's move to 13.0.0 as Core's: the fork
  check on every path that unites status logs, a refusal that leaves both
  sides visible, a pin across the major, and a decision on forcing.
- Wayfinder defers "reconciling diverging records of progression" until Core
  adopts Events 13. The 4.0 boundary excludes Events service integration and
  keeps the existing use of the library.

What would have to move, if someone chose each step:

| Step | Events package | Core's pin | Services | Elsewhere |
|---|---|---|---|---|
| A | nothing | stays | nothing | Core's intake and interpreter; a completed lifecycle file; a supply path |
| B, restrictions accepted | nothing | stays | nothing | as A, and Core's name-keyed readers for what the definition changes |
| B with neutral continuity | a release of 13.0.0 | crosses a major | a read-service release on the 13.0.0 port, for CI conformance | Events' stated conditions on Core; the deferred reconciliation decision |
| C through the contract | a major carrying the conditions of section 6, or a minor for a new family | moves | the read service must decode the new rows | the vocabulary contract amended; Core's refusing and misreading points |
| C privately | nothing | stays | nothing | a second fold in Core; the vocabulary contract breached or bypassed |

**No step toward definition-driven execution that this page describes is
needed for 4.0.0, and none is proposed as a gate.** Step A changes no
release allocation and no recorded row. The first step that changes either
is neutral continuity, and it coincides with a decision Wayfinder already
holds deferred, where the Architect's selection was to accept the interim
risk with no new work until Core adopts Events 13.

## 10. Findings, classified

| # | Finding | Class |
|---|---|---|
| E1 | A legal move appended after a future-stamped predecessor is recorded, reported as success and not applied; only departures from `approved` are repaired | Confirmed limitation: the residual named in Core's ordering decision, re-observed at the write function on 12.0.0. The 13.0.0 run put Core on a library its pin excludes |
| E2 | On 12.0.0 a stale unforced rejection-shaped row reopens a `done` unit | Confirmed limitation of the pinned version, shown in the library's fold on a hand-built history and not through a Core command: on 12.0.0 `move-task` writes rejections forced. It is the rollback exemption, removed in unreleased 13.0.0 by the direction of 18 December, the interim risk accepted |
| E3 | Events refuses a state name outside the enum at decode; 13.0.0 did not change it | Confirmed limitation [Prior, re-probed on both versions] |
| E4 | The fold checks neither edges nor terminality | Confirmed property; it is what lets step B record |
| E5 | Four lane-named rules remain in the 13.0.0 fold | Confirmed limitation |
| E6 | Core marks `force` from Events' table, and forced rows cannot be dropped | The forcing is a deliberate transition accommodation (direction of 18 December: retain it for now); its effect under step B is a confirmed limitation |
| E7 | A refusal, a failed guard and a retry leave nothing in the record; an override and a tool mark are one boolean | Confirmed limitation; the remedy is an open decision |
| E8 | No recorded fact names the definition or its revision | Confirmed property; whether a reference per row is required is design uncertainty |
| E9 | Rows with a top-level `event_type` are skipped and preserved by every current reader | Confirmed property |
| E10 | The fork check ranks by the enum's declaration order and runs only in the git merge driver | Confirmed limitation [Prior, re-probed] |
| E11 | No service is bound; a bound write service would be a third decider | Deferred capability, with a stated risk |
| E12 | The lifecycle shape names transitions by event, allows non-blocking guards and terminal outcomes; a row has a place for none | Design uncertainty |

## 11. Limits

- Library probes on hand-built histories, not a replay of the recorded logs;
  Crossroads' sample was not available and its figures are quoted.
- The clock-skew result was run through Core's flat write function only.
- No Java was run. Statements about the read and write services are source
  reading of `service-v0.1.0-rc.5` and Events `main`.
- Core's test suite was not run on Events 13.0.0; the failure counts quoted
  are Events' own.
- The delegate that produced the ladder was briefed by this session; the
  lead re-ran two probe sets and re-read the sites cited as [Lead]. That is
  a check, not independent corroboration.
- An earlier draft of this page said the consequence of the coupling was
  "narrower than the hypothesis". The opposed review showed that reading to
  be an effect of how the steps were drawn; section 3 was rewritten.
