---
okf_version: "0.2"
title: "Clockwork follow-up: responsibility and dependency map of the surviving machinery"
description: "Per execution and coordination capability of Core at fc3e5231: who decides, from what, what is recorded, and how each part classes. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, core, execution, coordination, responsibility, definition-driven, evidence]
related:
  - research/operation-clockwork-follow-up-2026-12
  - research/operation-crossroads-2026-12/surviving-implementation
  - research/operation-crossroads-2026-12/capital-inventory
  - research/operation-clockwork-2026-12/implementation-archaeology
  - architecture/domain/operational-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/observed-implementation
audience:
  - profile: architect
    guidance_text: One table that answers, per capability, who decides and from what. It is the as-is side of the supply, consumption and recording chain.
  - profile: kitty-maintainer
    guidance_text: Symbols and lines at Core fc3e5231, each row marked verified or carried from Crossroads.
---

# Clockwork follow-up: responsibility and dependency map of the surviving machinery

*Research evidence, 22 December 2026. A description of the incumbent at
Core `fc3e5231`. Not architecture, not intended design and not a decision.*

This page consolidates. It does not repeat
[Crossroads' description of Core](../operation-crossroads-2026-12/surviving-implementation.md)
or its [41 assets](../operation-crossroads-2026-12/capital-inventory.md);
it puts their findings, rechecked at the current revision, into the one
question the commission asks of each capability: who decides, from what, and
what is recorded. The delegate's full table, with a line for every symbol,
is [kept as returned](./evidence/delta-and-decision-points.md#5-decision-points-by-capability).

Classes follow the commission's four, with one change of word. Where the
commission says "genuine generic behaviour" this page says **name-free**:
the part decides from the definition's data, or names no step, lane or
Mission Type. Whether it is generic was not tested, because no definition
unlike software delivery could be supplied with a lifecycle. The others:
**accommodation**, a deliberate transition arrangement, with the record that
makes it interim where there is one; **incidental**, implementation
structure and not a method rule; **hard-coded**, a methodological assumption
in code. The Class column is this research's reading.

Standing: **verified** at `fc3e5231` by reading or by run; **carried** from
Crossroads at `e7ad884e`, the file unchanged since; **lead** marks a row the
research session itself re-read.

Code is cited as evidence. Paths are in `open-kitty/spec-kitty` at
`fc3e5231`, under `src/specify_cli/` unless they begin `runtime/` or
`kernel/`, which are under `src/`; `_internal_runtime/` is under
`src/runtime/next/`. *The run* is Core's record of which definition step a
Mission has reached, kept in `.kittify/runtime/`. *The board* is the status
view derived from the work packages' lanes. *The write door* is the single
place a move is written.

## 1. The dependencies, in one view

Read it from the top left: a definition comes from Open Packs through
Charter, or from the project's own directory, into the recorded definition;
the two machines below it are Core's; the line under them is the record and
what folds it. "Closed-world" means the loader refuses any key it does not
execute.

```text
Open Packs (authors) ──► Charter service ──► Core: governed door ──► recorded definition
                                              │   (fixed list of fields)      (kitty-specs/<m>/mission-type/)
                          explicit supply ────┘                                       │
                                                                                      ▼
                                              Core: run of steps  ◄── step ids ── loader (closed-world)
                                              Core: work-package machine  (lane names in code; no definition input)
                                                     │  decides                   ▲ reads folded state
                                                     ▼                            │
                                              status.events.jsonl ──► Events library fold ──► status.json, board
                                                     ▲ lane vocabulary, `force` answer
                                                     └────────── Events library (enum, mirror table)

Orchestrator (separate repository) ──► Core `orchestrator-api` (subprocess)       Events services: none bound
Charter is asked: at create; when a prompt is handed on (`next` advancing, `agent action implement|review`)
```

Three statements the diagram carries:

1. **The definition drives the run of steps and no further**: their order,
   prompts, declared outputs and path conventions. The work-package machine,
   acceptance, consolidation and every reader of lane state take no input
   from the recorded definition, beyond one switch: the presence of a step
   named `implement`.
2. **Live governance is asked where a prompt is handed on, and at no move.**
   That is what Core's guide describes
   ([journeys](./journeys.md#3-a-work-package-software-undertaking-run-w)).
   No guard supplied by a definition reaches a move either.
3. **Core and Events depend on each other.** Core takes its lane vocabulary
   and its fold from the library; the library mirrors Core's table
   ([Events coupling](./events-coupling.md#2-who-decides-records-folds-and-presents)).

## 2. Capability by capability

| Capability | Decides (symbol) | From | Records, and where | Class | Standing |
|---|---|---|---|---|---|
| Definition acquisition | `core/governance_provider.py::provided_definition`; `core/charter_provider.py` | the pointer file, then the provider; else the project's supplied directory | nothing yet | name-free door. The exact-version handshake is deliberate, on an operator ruling of 21 December that Core's docstring cites; nothing read calls it interim | verified; lead |
| Definition reading | `runtime/next/mission_definition.py::load_mission_definition` | definition data only; an unknown key is refused | — | name-free. The refusal of lifecycle keys is an **accommodation** (Saving Grace's constraint C-005) | verified; lead |
| Mission initiation and recording | `core/mission_creation.py`; `freeze_definition` | the supplied definition; the literal `software-dev` when no type is named; a fixed scaffold (`tasks/`, `research/`, `checklists/`) | the recorded definition and `provenance.yaml`; `meta.json`; `MissionCreated` and `SpecifyStarted` rows | recording name-free; default type, scaffold and `SpecifyStarted` **hard-coded** | verified |
| Step selection | `_internal_runtime/planner.py::plan_next`; `_internal_runtime/engine.py` | the run's frozen template and `state.json` | `.kittify/runtime/runs/<id>/`, git-ignored and clone-local | name-free (names no step), and linear only; where it records is **incidental**, with the continuity limitation | carried; run loss verified |
| Progression shape | `mission_definition.py::to_template` | the order of `steps`; each step depends on the previous | the frozen template | **incidental**: a strict sequence; by the delegate's reading the planner could take a graph, which was not tried | verified |
| The board deciding before the run does | `runtime/next/runtime_bridge.py`, `runtime/next/runtime_bridge_decision_mapping.py` | lane counts by literal name; presence of `tasks.md`; step ids `tasks`, `analyze`, `accept`, `implement`, `review` | the decision returned | **hard-coded** | verified |
| Work-package mode | `mission_definition.py::code_producing`; `kernel/mission_runtime_shape.py` | a step id equal to `implement` | — | deliberate, on an Operator ruling of 20 December ("Move both to declared steps") that Core's source cites; it rests on a hard-coded name | verified; lead |
| Prerequisites of a step | `runtime/next/runtime_bridge_cores.py::evaluate_guards` | (a) the step's declared blocking outputs; (b) 19 guards keyed on the step id; (c) rows of the Mission's event file for `gathering` and `output` | guard failures in the decision; nothing durable | (a) name-free; (b) **accommodation**: the Operator's ruling of 20 December "Key guards on step ids", kept in Core's Mission files, which the [worklist](../../plans/open-decisions.md#the-ruling-key-guards-on-step-ids-and-its-standing) records as transitional on the handling direction of 22 December, as relayed; (c) **hard-coded** | verified; lead |
| Work-unit creation | `cli/commands/agent/mission_finalize.py`; `status/bootstrap.py` | files `tasks/WP<nn>-*.md` and their frontmatter; counts for topology. Nothing in the definition says which step creates units | `genesis` to `planned` rows; `lanes.json` | **hard-coded** (a unit is a file convention) | carried |
| Work-package moves: edges | `status/wp_state.py` (eleven state classes) | lane names and edges in code; no definition, no type | — | **hard-coded**, kept on purpose for 4.0 (**accommodation**, C-005) | verified in part |
| Work-package moves: guards | `wp_state.py::guard_for`; the `move-task` family; `review/gate_bindings.py` | facts gathered by the pipeline; lane literals; one gate bound to one edge by a constant | refusal text; on success the row | **hard-coded**; the gate binding is an **accommodation** ("This retention is interim", in its source) | verified in part |
| The write door | `status/transition_pipeline.py::prepare_transition` | the folded log and the request; git state for the review window | one row in `status.events.jsonl`; `status.json` | mechanism name-free (one lock, one append, one stamp); vocabulary **hard-coded**; windows **incidental** (git) | verified for the changed lines |
| `force` on a backward move | `cli/commands/agent/tasks_transition_core.py::_wire_contract_allows_force_free` | Events' validator | `force`, a reason, a sentinel reference on the row | **accommodation**: the [direction of 18 December](../../context/architect-direction-2026-12-18-reconciliation-research.md) keeps Core's forcing for now | verified; lead |
| Actor authority | `status/actor.py::role_for_hop` | **the lane names of the move** set the role; identity is the caller's string, asserted and not verified | a four-key actor on the row | **hard-coded**; identity by assertion is a confirmed limitation | verified; lead |
| Review independence | `status/review_roles.py`; enforced in `move-task`, `consolidation/wp_evidence.py`, `consolidation/preflight.py` | recorded rows: who claimed, who submitted, compared as strings | refusal codes; a review result on the row | the guarantee names no method; the mechanism is **hard-coded** to the review lanes, in three places outside the machine | carried |
| Dispatch (an Op) | `cli/commands/dispatch.py`; `invocation/` | the request text and the stated profile; no definition, no provider | `kitty-ops/<id>.jsonl`; `profile_verified: false`, `governance_context_available: false`; no link to a Mission or unit | recording name-free; "no governance" is deliberate (Saving Grace's change notes); nothing read calls it interim | verified, by a run without a provider |
| Delegated fulfilment | none found | — | — | absent (**deferred capability**) | carried |
| Acceptance, with work packages | `acceptance/__init__.py`; `status_lanes.py::is_acceptable_ending` | folded lanes by name; review evidence; path conventions; a clean tree; the acceptance matrix | `meta.json` (`accepted_at`, `accepted_by`, `accept_commit`); no event | **hard-coded** lanes; the matrix machinery name-free | carried; record verified |
| Acceptance, without work packages | `acceptance/non_wp_runtime.py` | the run's clone-local state; **a step named `review`**; declared blocking outputs | the same `meta.json` fields | deliberate (the same ruling of 20 December), with a hard-coded name | verified; lead; run |
| Integration | `consolidation/` | lanes by name; `accepted_at`; git state; review-window stamps on rows | `approved` to `done` rows; `meta.json` (`merged_at`, `merged_commit`) | the git-safety part names no method and assumes a landing of reviewed commits; readiness and `done` **hard-coded**; one execution lane per work package **incidental** | verified for the delta |
| Fulfilment and terminality | `status_lanes.py` (`TERMINAL_LANES`, `REVIEWED_LANES`); `status/lifecycle.py`; `mission-type close` | lane names; `merged_at` | **no completion or closure event exists**; for a Mission without work packages the only tracked trace is the `next` call's `terminal` line, and the completion event is in clone-local run state | **hard-coded**: "merged" is the only fulfilment | verified; lead |
| Recovery and retry | run state readers; `status/doctor.py`; `consolidation/resume_recovery.py`; lane repair | file presence, git state, lane names, age thresholds | forced rows with a reason; findings; clone-local refs | mostly **incidental** (git topology, file layout); no takeover verb | verified for the delta |
| Cancel | `wp_state.py::CanceledState`; `status_lanes.py` | the lane name and `reason_source == "operator"` | a row | hard-coded name; the provenance rule names no method | verified |
| Resume | run index; implementer of record; `mission reopen` | index entry; recorded rows | a `MissionReopened` row | mixed; run resume is clone-local | verified; run |
| Migration | `upgrade/in_flight.py`; `mission_type_record.py`; `migration/` | lane names (`settled` is three of them); presence of a recorded definition | `provenance.yaml` marked recorded after creation | **hard-coded**; an **accommodation** by purpose (the 4.0 cut-over) | carried |

## 3. The inventory, by class

**Name-free today, and not shown generic.** The closed-world loader and the
recorded definition. The step planner. The check that a step's declared
blocking outputs exist. The write door's mechanism: one lock, one append,
one read-back. The union merge of status logs. The rollback authority of
consolidation and its git-safety checks for landing reviewed commits. The Op
record. The provider seam's three-way answer (answered, refused,
unavailable). None contains a step, lane or type literal. None was exercised
by a definition that departs from a linear list of steps or from the
incumbent's lanes, and three would need change for one: the planner is
linear, the recorded definition holds only named files, and the write door's
vocabulary is closed ([options](./options-and-sequencing.md#2-what-this-evidence-does-not-show-to-need-change)).
The declared-output check let a four-step type finish with no file written;
existence is not adequacy.

**Deliberate arrangements.** Each is deliberate. The second column says
where it is documented and whether that record calls it interim.

| Arrangement | Documented where, and as what |
|---|---|
| One exact Charter contract version | `core/charter_provider.py`, citing an operator ruling of 21 December; not called interim; no Wayfinder record found |
| A declared lifecycle refused; the lifecycle "stays Core's one configured lifecycle" | Saving Grace's constraint C-005, in the loader's docstring; interim by Saving Grace's own scope, on the delegate's reading |
| Step guards keyed on step ids | the Operator's ruling of 20 December, kept in Core's Mission files; transitional on the handling direction of 22 December, as relayed (row Q3), per the [worklist](../../plans/open-decisions.md#the-ruling-key-guards-on-step-ids-and-its-standing) |
| Work-package mode switched by a step named `implement`; acceptance without work packages | an Operator ruling of 20 December, as `acceptance/non_wp_runtime.py` cites it; not called interim |
| The pre-review gate bound by a constant | "This retention is interim: the lifecycle transfer (R-1) removes it." (`review/gate_bindings.py`) |
| `force` on rejections taken from Events' table | the direction of 18 December (linked above): "Retain Core's current forcing behaviour for now" |
| Work continues under `on_unavailable: report` | the [disposition of 21 December](../../context/architect-disposition-2026-12-21-unavailable-provider-transitional.md): transitional; Wayfinder issue 83 |
| Dispatch loads no governance | Saving Grace's change notes; not called interim |
| Requirement kinds keyed on the type id `research` | on `main`; Core pull request 8446 replaces it with the declared kinds |

**Duplicated.** The legal edges exist three times: Core's state classes, the
Events library's table, the Events write service's `LaneMachine` in Java.
The lane vocabulary twice in Python (Core's enum and the library's, with
Core's authorable list derived from the library's) and once in Java. The
fold three times: the Python library, and two Java ports of specific library
versions. The Orchestrator restates the order of moves and its own terminal
set ([Orchestrator](./orchestrator.md#3-coordinates-executes-tracks-or-duplicates)).

**Hard-coded method assumptions that no record calls interim.** The default
type `software-dev`. The fixed scaffold. `SpecifyStarted` written at create
for every type. The role of an actor derived from lane names. The board
pre-empting the run by lane counts. A unit of work as a `tasks/WP*.md` file.
Acceptable endings and "reviewed" as sets of lane names. "Merged" as the
only fulfilment. `settled` as three lane names in the upgrade stop. The two
research gates that wait for rows no command writes.

## 4. Where the names decide

A census by syntax tree over `src/` at `fc3e5231` counted each place where a
lane name, a step id or a Mission Type id is compared, matched, used as a
key or held in a set. It found **695 deciding occurrences in 129 files**.
The count at `e7ad884e` is the same. On the tree of Core pull request 8446
it is 687. The script and its limits are in
[`probes/census/`](./probes/README.txt). The count is not comparable with
Crossroads' 835, which followed other rules. What it adds is the
distribution. The largest packages, with one row for Mission Type ids:

| Where | Deciding occurrences | What decides there |
|---|---|---|
| `cli/commands/agent` (the `move-task` family) | 165 | lane names |
| `status` (the machine) | 125 | lane names |
| `runtime/next` | 88 | step ids, 61 of them |
| `lanes` and `consolidation` | 59 literals, and 216 references to derived lane sets | lane sets |
| Mission Type ids, compared (all packages) | 4 | `software-dev` occurs 61 times, 60 as a default or an assignment and never in a comparison |

The reading is Crossroads', unchanged: Saving Grace removed keying on the
Mission Type id and left keying on step ids and lane names.

## 5. What changed since Crossroads' baseline

Between `e7ad884e` and `fc3e5231`, 34 source files changed. None adds or
removes a lane, step or type name in a deciding position. The changes are
eight fixes in consolidation, review windows and recovery. Three add a rule
or a piece of state: a new squash refusal (`TARGET_CHANGE_REVERTED`), a
narrower bookkeeping rule, and a clone-local ref that sets a work package's
recorded review window after a dependency self-heal (each is named in
[the delta record](./evidence/delta-and-decision-points.md)). Two of Crossroads'
composition findings no longer describe `main`: it accepts and records
`requirement_kinds`, and it reads exactly Charter contract `0.2.0-rc.7`.

The six findings the commission names:

| Finding | At `fc3e5231` | Tracked fix found |
|---|---|---|
| An unfamiliar type cannot be accepted without a step named `review` | holds; sharper: `next` finishes, acceptance refuses | none |
| Named-step file requirements | hold, 19 names | none |
| The recorded digest is never compared | holds | none; pull request 8446 adds about ten more readers of the unverified copy |
| Run state is lost with a fresh clone | holds | none; the worklist defers the question |
| Dispatch consults no governance | holds; the command's help says "governed Op" | none |
| Software-development defaults | hold on `main` | partial: pull request 8446 (issue 8389) removes the `research`-keyed requirement kinds and 37 `software-dev` parameter defaults |

"None" means none found in the tree, the changelog fragments, the Saving
Grace Mission files or commit messages. Core's tracker could not be read from
the research session, so issues filed there are not covered.

## 6. Limits

- Rows marked carried were located at the cited lines and not re-read in
  full.
- The acceptance, coordination and most of the consolidation packages rest
  on Crossroads' reading and on their own module descriptions.
- The census counts exact strings; English words that are also names
  inflate some figures, and a constant compared later is counted once.
- The delegates are separate contexts of one session, not independent
  readers.
