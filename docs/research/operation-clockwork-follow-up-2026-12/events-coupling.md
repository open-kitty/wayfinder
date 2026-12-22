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
    guidance_text: The hypothesis tested against its opposite. The result separates three steps toward definition-driven execution by what each needs from Events, and states the release-allocation evidence without proposing a gate.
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
`transition_pipeline.py`, 13 of `work_package_lifecycle.py`) [Lead: diff].

What was open is the consequence: **does a step toward definition-driven
execution need a change on the Events side, and which?** One delegate was
briefed to argue the opposite reading first and to try to break it: "a
first, useful step needs no change in Events, and record continuity can
already be kept independent of lifecycle legality." Its probes ran on Events
12.0.0 as Core installs it and on a checkout of unreleased 13.0.0
(`2cc55e8e`). The session lead re-ran two of the four probe sets and got the
saved transcripts.

Labels: **[Probe]** run in this follow-up, transcript kept; **[Lead]** re-run
or re-read by the session lead; **[Read]** source reading; **[Prior]**
recovered.

## 2. Who decides, records, folds and presents

| Role | Holder today | Where |
|---|---|---|
| Decides whether a move is legal | **Core**, from lane names in code | `status/wp_state.py`, through the one door `status/transition_pipeline.py::prepare_transition` |
| Decides whether the row is marked `force` on a backward `move-task` | **Events' copy of Core's table**, asked by Core | `cli/commands/agent/tasks_transition_core.py::_wire_contract_allows_force_free` calls `spec_kitty_events.validate_transition` [Lead] |
| Owns the lane vocabulary | **Events**: Core derives its authorable lanes from the library's enum ("the lane authority") | `status_lanes.py:17-28` [Lead] |
| Records | **Core**: a locked, whole-file append to `status.events.jsonl` | `status/store.py`, `kernel/event_log_append.py` |
| Folds the record into state | **Events**: Core's reducer calls `diary.reduce_parsed` and `status.reduce` | `status/reducer.py` |
| Reads the folded state back to decide the next move, readiness, acceptance and consolidation | **Core** | the projection feeds execution |
| Presents | Core's board, progress and lifecycle views; the Events read service is pinned for conformance in CI and never launched | `pins/README.md` |

So the dependency runs both ways. Core takes its vocabulary and its fold
from Events; Events' edge table is, in its own words, a "read-side mirror"
of "core's lane machine" at a pinned Core commit
(`spec_kitty_events/status.py`, 12.0.0) [Lead]. The direction is that Events
"records, and keeps the record consistent" and holds no authority over
transitions; Events' own compatibility notes for 13.0.0 call the validation
it still holds "a remnant due for retirement".

## 3. Three steps, and what each needs from Events

The steps are graded by how far the supplied lifecycle departs from the
incumbent. The full ladder, one row per point a move passes, is in
[the delegate's record](./evidence/events-necessity.md#2-seam-ladder).

| Step | Needs no change in Events? | Is continuity independent of legality? |
|---|---|---|
| **A. The incumbent lifecycle, same names and edges, supplied as a definition and interpreted by Core** | **Yes**, on 12.0.0 and 13.0.0. Every Events point passes. The refusals are Core's own: its loader rejects a declared lifecycle | Not exercised: the names are the incumbent's |
| **B. The same state names with other edges or guards** | **Yes, with named restrictions.** Nothing in the library on Core's path refuses such a row: the fold checks neither edges nor terminality [Probe] | **No, on 12.0.0 as pinned**, in two places (section 4) |
| **C. Other state names** | **No.** The row decoder refuses, on 12.0.0 and equally on 13.0.0 [Probe] [Lead]; the vocabulary contract forbids the emission. It holds only as a record private to Core (section 6) | Yes for the inner fold on rows already parsed, where continuity is equality of two tokens; two slot rules then leave wrong values |

**The hypothesis, refined.** A first definition-driven step of kind A, and a
step of kind B with its restrictions accepted, need nothing from Events and
leave Core's pin where it is. An event-related change becomes necessary at
two points only: for continuity that does not depend on what a move means
(done in 13.0.0, unreleased), and for any state name outside the ten
(done nowhere).

The restrictions of step B [Probe unless marked]:

| # | Restriction | Sits in | Removed by |
|---|---|---|---|
| b1 | The fold ranks a rejection-shaped row by lane name | Events 12.0.0 | Already in unreleased 13.0.0 |
| b2 | `force` comes from Events' copy of the incumbent table. A backward edge the definition allows and the table lacks is recorded as forced, and a forced row is never dropped by the fold | Core's call into Events | Core alone |
| b3 | Claim and verdict slots are written by lane name (`planned` to `claimed`; exits from `in_review`). Core's acceptance reads both | Events, both versions | Not in 13.0.0 |
| b4 | Under clock skew, departures other than from `approved` are dropped | Events, both versions | Not in 13.0.0 |
| b5 | `move-task` expands a move along a hard-coded forward order: an authored direct edge `in_progress` to `done` is planned as four rows | Core (`tasks_finalize_validation.py`) | Core alone |
| b6 | Core's readers assume meanings from names: "approved and done are reached only through a passed review", acceptable endings, dependency readiness, the fork check's notion of backward | Core | Core alone |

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
  `in_review` to `planned` row reopens a unit that is `done` [Probe].
  Corrected in 13.0.0.
- **The exemption from continuity is set from a legality answer** (b2).
- **Continuity is decided on wall-clock order.** Through Core's own write
  function, a legal move appended after a predecessor stamped by a clock
  running ahead is recorded and returned as a success, and the state does not
  change; on 12.0.0 nothing says so [Probe] [Lead: re-run]. The fold repairs
  this for departures from `approved` only. Core's own project notes state
  the rule ("a non-approval transition minted on a clock behind the event it
  follows still sorts before that event") and place the remedy after general
  availability; the probe shows the consequence at the write door. It does
  not depend on any step above. Run on a bare scratch Mission through
  `emit_status_transition`, not through `move-task`.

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

Against the open decision on "the representation of a progression fact, an
override and a refusal", the present record cannot represent: a refusal; a
guard evaluation, passed or failed, which matters once a guard entry may be
non-blocking; an override as distinct from a mark; which named transition
was taken, where a row holds only a pair of states; a state outside the ten;
a terminal outcome; the definition or revision a move was decided under; a
conflict and its resolution; which row a row follows.

Undertaking-level facts are outside the event record altogether. Acceptance
and landing are fields of `meta.json`; Core has no Mission completion or
closure event [Lead: search of `src/`]; the completion of a Mission without
work packages is in clone-local run state.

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
| None | step A | — | unaffected | unaffected | unaffected | unaffected |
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
release allocation. The first step that does is neutral continuity, and it
coincides with a decision Wayfinder already holds open.

## 10. Findings, classified

| # | Finding | Class |
|---|---|---|
| E1 | A legal move appended after a future-stamped predecessor is recorded, reported as success and not applied; only departures from `approved` are repaired | Demonstrated defect of the incumbent, on 12.0.0 and 13.0.0; the ordering rule is documented in Core as a known limitation |
| E2 | On 12.0.0 a stale unforced rejection-shaped row reopens a `done` unit | Demonstrated defect on the pinned version; corrected in unreleased 13.0.0 |
| E3 | Events refuses a state name outside the enum at decode; 13.0.0 did not change it | Confirmed limitation |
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
