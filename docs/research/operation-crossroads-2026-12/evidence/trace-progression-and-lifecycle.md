---
okf_version: "0.2"
title: "Operation Crossroads, evidence: trace of progression and the work-package lifecycle"
description: "A delegate's trace of Core after Saving Grace: the next loop, the work-package state machine, dependencies and a count of identifier sites. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, trace, core, saving-grace, lifecycle, progression]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on progression, the work-package lifecycle and dependencies in the merged Core (commission sections 3 and 5A) (profile `python-pedro`; the same model as the lead), 21 December 2026. Its text is unchanged; only the front matter and this note are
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
>
> **Corrected later, by the lead.** This record says the text of the Operator ruling
> "Key guards on step ids" was not found. It is in Core at `e7ad884e`,
> `kitty-specs/core-consumes-only-01MA3P9W/tasks/WP07-closed-world-definitions-and-declared-capabilities.md`,
> lines 132 to 135, with its consequence stated. The text below is kept as returned.

# Operation Crossroads — post-merge trace, Lane 2: progression, lifecycle and decomposition

Delegate of the Crossroads research session (code tracer). Profile applied: `python-pedro`
(implementer); `architect-alphonso` read for the §5A question. I share the lead's harness and
brief, not its context. Subject: Core **B1** `e7ad884e` (`/home/user/open-kitty/core-b1`, read
only), run through the build at `builds/b1-build/.venv/bin/spec-kitty` (reports `4.0.0rc10`,
Events `12.0.0`). Yardstick: Wayfinder
`docs/research/operation-crossroads-2026-12/needs-and-definition-semantics.md`. Intended model:
`docs/architecture/domain/operational-coordination.md`, "Transition authority" and
"Definition-driven execution". Research evidence. Nothing here is a decision or a design.

Labels: **[Run]** I ran it on the B1 build; **[Read]** I read it at source on B1; **[Inferred]**
my conclusion. Line numbers are conveniences at `e7ad884e`.

Scripts and raw output (all under `/tmp/claude-0/s/766853066813/scratchpad/crossroads/post-merge/`):

| What | Path |
|---|---|
| The count (AST) | `lane2-scripts/count_literals.py`; output `lane2-scratch/count-b1-src.txt`, `count-b1-tests.txt`, `count-rc9-src.txt`, rows `count-b1-src.json` |
| Importers of the state machine and the loop | `lane2-scripts/import_counts.py` |
| Driver for a definition through `next` | `lane2-scripts/run_unfamiliar.sh`; transcripts `lane2-scratch/out-<label>.txt` |
| `field-survey` written from the test fixture | `lane2-scripts/make_field_survey.py` → `lane2-scratch/defs/field-survey/` |
| Three probes | `lane2-scripts/probes.sh` → `lane2-scratch/out-probes.txt` |
| B1 with the pinned `software-dev` supplied at `init` | `lane2-scripts/sk-b1-supplied.sh` |
| J2 (refusals, #8382) and a review-independence journey on B1 | `lane2-scratch/journeys/out/j2/b1/`, `out/j2x/b1/` (copies of the lead's `lib.sh` and J2; `j2x-review-independence.sh` is mine) |

---

## 1. Headline answers

1. **The loop is in two halves, and only one is generic.** The planner and engine
   (`runtime/next/_internal_runtime/planner.py`, `engine.py`) are mission-agnostic: they walk a
   list of steps and know no step id. Everything between the CLI and that engine
   (`runtime_bridge*.py`, `decision.py`, `discovery.py`, `board_status.py`,
   `committed_authority.py`: about 9,300 of the package's 13,557 lines; planner and engine are
   722) is where the software-development sequence lives. **The sequence is in the loop, not
   only in the table**: `implement` and `review` are named in code as the two steps that iterate
   work packages, `analyze`, `accept`, `tasks`, `done` are named as mission states, and the
   guards are a code table keyed on the step ids of the three formerly built-in types. [Read][Run]
2. **What Clockwork found on the in-flight lane is still true on B1.** `_WP_ITERATION_STEPS =
   frozenset({"implement","review"})` (`runtime_bridge_decision_mapping.py` l.63–65), a second
   copy `_WP_ITERATION_STEP_IDS` (`runtime_bridge_cores.py` l.816), `_IMPLEMENT_STEP_ID =
   "implement"` (`kernel/mission_runtime_shape.py` l.14), a strict sequence
   (`MissionDefinition.to_template`: `depends_on=[previous]`), and `STEP_GUARDS` keyed on step
   ids (`runtime_bridge_cores.py` l.793). [Read]
3. **The pull request's sentence is accurate in the narrow sense and misleading in the broad
   one.** No guard, plan check or acceptance file list is keyed on a *Mission Type id* any more.
   They are keyed on *step ids* and *file names* instead (an Operator ruling the code cites:
   "Key guards on step ids"). A new id that reuses the software step ids gets the software
   behaviour; a new id with its own step ids gets only "declared blocking outputs exist as
   files". [Read][Run]
4. **Step ids that collide with the old types' names pick up the old types' behaviour.** A
   step called `publish` was held for `release.md`, which its definition never declared; a step
   called `implement` was never handed to the performer ("No action mapped for WP step
   'implement'") and was then passed over (§3.3). The test fixture `field-survey` itself has a
   step called `design`, which is a key of the guard table. [Run]
4a. **An unfamiliar definition runs to the end of its steps and then cannot be accepted.**
   `field-survey`, `architectural-research` and `retirement` each advanced through all four
   steps on B1 and reached `terminal`; `accept` then refused all three with "The recorded
   runtime declares no review step; acceptance refused"
   (`acceptance/non_wp_runtime.py::collect_non_wp_runtime_facts` l.80–81: `if "review" not in
   facts.step_ids`). [Run]
5. **The work-package state machine is code, not data, and takes no definition as input.**
   Eleven `Lane` enum members, eleven state classes (the module docstring says ten), 29 unforced edges, guards as methods; a
   definition that names its own lifecycle is refused at intake
   (`MISSION_DEFINITION_UNSUPPORTED_FIELD`); a state outside the nine is refused at the move
   ("Invalid lane 'investigating'"). [Read][Run]
6. **Issue 8382 is still present on B1.** `planned → blocked → in_progress` passes with no
   force while the dependency is still `planned`; `validate-workflow` and `status validate`
   pass afterwards. [Run]
7. **The count.** 1,838 sites in 242 of B1's 961 source files name a lane, a step id or a type
   id; 1,100 of them in 158 files are unambiguous tokens (638 `Lane.X` uses in 74 files alone).
   Tests: 20,711 sites in 1,649 of 3,647 files. Section 5.

---

## 2. The `next` loop on B1, end to end

### 2.1 Call path [Read]

| # | Where | What happens |
|---|---|---|
| 1 | `specify_cli/cli/commands/next_cmd.py::next_step` (l.295) | Resolves the Mission handle. No `--result` → query mode (`_dispatch_query_mode`, no write). With `--result` → `_dispatch_advancing_mode` (l.445): writes a `mission_next_invoked` row and an invocation ("issuance") lifecycle record, then `_decide_and_pair` → `decide_next` |
| 2 | `runtime/next/decision.py::decide_next` (l.407) | Thin: calls `runtime_bridge.decide_next_via_runtime`, then adds `guard_failure_paths` |
| 3 | `runtime/next/runtime_bridge.py::decide_next_via_runtime` (l.1758) | Decorated `@one_consultation_per_operation()` (the governance provider seam). Order: (0) `_merged_mission_short_circuit`; (1) `_dn_bootstrap`: reads `meta.json`, loads the recorded definition from `kitty-specs/<m>/mission-type/`, `get_or_start_run` (`runtime_bridge_io.py` l.576) freezes a run under `.kittify/runtime/runs/<run_id>/` and reads the status board once; contains `_dn_never_rewind_gate`; (2) `_dn_finalized_board_override`; (3) `_dn_dependency_gate`; (4) `_dn_decision_materialize` |
| 4 | `_dn_finalized_board_override` (l.1172) with `_front_phase_applies` (l.1130) | If the definition is "code-producing" (it declares a step whose id is `implement`), the **work-package board pre-empts the run**: `_resolve_wp_board_action` → `_finalized_task_board_override_step` (`runtime_bridge_decision_mapping.py` l.92) answers `implement`, `review`, `blocked:review_in_progress`, `accept` or `done` **from lane counts**, whatever step the run's cursor is on. Before `implement` is handed out it re-checks the `analyze` step's report if the definition declares a step with that id |
| 5 | `_dn_dependency_gate` (l.1334) | `if current_step_id and _mapping._is_wp_iteration_step(current_step_id)`: stay in the step and emit a per-work-package action until `_guards._should_advance_wp_step` says every work package has left it. Otherwise `_check_cli_guards` for the step; on failure the same step is re-issued with `guard_failures` |
| 6 | `runtime_bridge.py::_check_cli_guards` (l.257) → `runtime_bridge_cores.py::evaluate_guards` (l.877) | Two checks: the step's own guard from `STEP_GUARDS[step_key]` (or, for `implement`/`review` of a `wp_driven` definition, `_evaluate_wp_iteration_guard`), then every **declared blocking output** of the step that the own guard does not already check (`GUARD_COVERS`). The declared check is file presence by glob (`mission_definition.present_patterns`) |
| 7 | `_dn_decision_materialize` (l.1651) → `_engine_adapter.plan_advance` / `commit_advance` → `_internal_runtime/engine.py::plan_advance` (l.262), `_commit_advance`, `planner.py::plan_next` (l.85) | The generic half. `apply_result` closes the issued step; `_resolve_next_step` returns the first step in template order that is not completed, not issued, and whose `depends_on` are all completed. Result: `step`, `blocked` ("No eligible steps…", or a persisted `blocked_reason`, or "Template changed during active run") or `terminal` ("All mission steps completed") |
| 8 | `engine._commit_advance` (l.~330) under `run_cursor_lock` | Appends `NextStepAutoCompleted`, `NextStepIssued` or `MissionRunCompleted` to `runs/<id>/run.events.jsonl`, then writes `state.json`. `commit_advance` refuses a stale plan (`StaleAdvancePlan`, issues 5682 and 5854). A `before_run_completed` hook (the retrospective gate) runs before the terminal write and can abort it with nothing written |
| 9 | `runtime_bridge_decision_mapping.py::_map_runtime_decision` → `_map_wp_step_decision` / `_map_non_wp_step_decision`; `decision.py::_state_to_action` (l.569) | `if state == "implement"` → `_implement_state_action` (dependency-aware pick of a `planned` work package, workspace resolved); `if state == "review"` → a `for_review` work package; `if state == "done"` → action `accept`; else the recorded definition's own step under its own id, prompt rendered by `mission_definition.render_step_prompt` |
| 10 | back in `next_cmd` | Prints the `Decision` (kind, mission_state, action, wp_id, workspace_path, prompt_file, guard_failures, progress, next_command); pairs the lifecycle record |

State written by one advancing call [Run, from the file listings]: `.kittify/runtime/feature-runs.json`,
`.kittify/runtime/runs/<run_id>/{state.json, run.events.jsonl, mission_template_frozen.yaml}`,
`kitty-specs/<m>/mission-events.jsonl`, and at terminal `kitty-specs/<m>/retrospective.yaml`
and a line in `status.events.jsonl`. The run directory is under `.kittify/runtime`, not in the
Mission directory; lane 3 owns what is authoritative.

### 2.2 What is generic and what is specific

| Element | Class (yardstick) | Evidence |
|---|---|---|
| `planner.plan_next`, `_resolve_next_step`, `engine.plan_advance` / `commit_advance`, stale-plan refusal, run-cursor lock, abort-only terminal hook | **Domain** (S1, R1): a step list walked under a lock with one writer | No step, lane or type id in `_internal_runtime/planner.py` or `engine.py` (count: 0 unambiguous sites in the package; the 3 ambiguous hits are the decision kind `"blocked"`) [Run of the count] |
| The planner can already evaluate a DAG (`depends_on` any set) | **Domain** capacity, unused | `MissionDefinition.to_template` gives every step `depends_on=[previous]`; the reader refuses any other progression field. Strict sequence is chosen at the projection, not forced by the planner [Read] |
| No back-edge, no branch, no ending before the last step | **Incidental** against S3 | `completed_steps` only grows; `plan_next` has no transition other than "first not completed". `--result failed/blocked` paths not traced (see §11) |
| "A step iterates work packages" | **Incidental literal**: the step ids `implement` and `review` | `_WP_ITERATION_STEPS` (decision mapping l.65), `_WP_ITERATION_STEP_IDS` (cores l.816), `_check_cli_guards` `if step_id in ("implement","review")` (bridge l.300), `_wp_blocks_step` `if step_id == "implement"` / `"review"` (guards l.152, 165), `_evaluate_wp_iteration_guard` (cores l.729) |
| "This definition has work packages / produces code" | **Incidental literal**: a step with id `implement` | `kernel/mission_runtime_shape.py::step_ids_declare_wp_iteration`; read by `MissionDefinition.code_producing`, `recorded_code_producing`, `_front_phase_applies`, `review/gate_bindings.py`, `acceptance/non_wp_runtime.py::is_artifact_only_acceptance` |
| Step guards | **Specialised knowledge held as incidental literals** | `STEP_GUARDS` (cores l.793): keys `analyze, specify, plan, research, tasks, tasks_outline, tasks_packages, tasks_finalize, scoping, methodology, gathering, synthesis, output, discover, audit, design, generate, validate, publish`. These are the step ids of the former `software-dev`, `research` and `documentation` types. Values are Python functions |
| Declared blocking outputs as the guard of any other step | **Domain** (S23 in part; G8 of the contract) | `_declared_blocking_outputs_missing` (cores l.861). Enforced: a step with a missing declared blocking output is re-issued [Run, `field-survey` no-fill run: 12 consecutive re-issues with "Required artifact missing: plan.md"] |
| Board override for a code-producing Mission | **Specialised** (software delivery), wired into the generic entry | `_dn_finalized_board_override`; mission states `implement`, `review`, `accept`, `done`, `blocked:review_in_progress` are string literals in `_finalized_task_board_override_step` |
| End of run for a non-work-package definition | Generic at the engine (`terminal`), then **incidental**: the query answers `mission_state: "done"` with `next_command: "spec-kitty accept …"`, and acceptance requires a step with id `review` | [Run] §3.2 |

### 2.3 Answer to the question

The loop is not generic with a specific table. It is a generic inner planner wrapped in a bridge
that names `implement`, `review`, `analyze`, `tasks`, `accept` and `done` in control flow, plus a
guard table in code. What Saving Grace changed is the *key*: behaviour that was selected by a
type id is now selected by step ids and by the existence of a step called `implement`. On the
intended model's own test ("must not infer undertaking semantics from hard-coded Mission Type,
step or state identifiers") B1 removed the first of the three kinds of identifier and kept the
other two. [Inferred from the above]

Differences between the three states, where I checked: the planner and `_WP_ITERATION_STEPS`
are present on RC9 too; `_GUARD_TABLES` per type id (RC9, pre-remediation) is gone on B1 and
`STEP_GUARDS` replaces it (grep on B1: no `_GUARD_TABLES`, no `BUILTIN_TYPE_CAPABILITIES`, no
`family_is_software_dev`). I did not diff RC9's bridge line by line.

---

## 3. The unfamiliar-type qualification

### 3.1 The test (`tests/specify_cli/missions/test_unfamiliar_mission_type.py`, 233 lines) [Read]

`field-survey` (`tests/_support/mission_definition.py::write_unfamiliar_definition`) has steps
`brief, design, fieldwork, report`, each with one blocking output: `spec.md`, `plan.md`,
`observations.md`, `report.md`; `brief` and `design` name templates.

What the nine test cases do:

| Tests | What is exercised |
|---|---|
| 6 unit cases | `missions/_substantive.py::is_substantive(plan, "plan", mission_dir=…)` and `describe_plan_gap`: a plan that is complete, keeps a template placeholder, has emptied fields, is the pristine scaffold, is missing; a definition that declares no plan requirement; a Mission with no recorded definition |
| 3 parametrised cases | `mission-type show` prints no "experimental" label for `research`, `documentation`, `field-survey` |
| 1 integration case | `create_mission_core` then `agent mission setup-plan` three times: scaffold, blocked on a placeholder, success |

What it shows: the *plan-filled-in check* reads the template the definition declares for the
output whose file is `plan.md`, and does not branch on the type id.

What it does not show:

- It never calls `next`, `decide_next` or the planner. No step advance is exercised.
- It never touches a work package, a lane, a guard on a move, `accept`, `consolidate` or the end
  of a run.
- The "unfamiliar" type keeps the two file names the software pipeline uses (`spec.md`,
  `plan.md`) and is driven through the command `setup-plan`. The check is keyed on the artefact
  kind `"plan"` and the file `plan.md`. A definition whose design document is called anything
  else is not what this test covers.
- `field-survey` is used by one other test file
  (`tests/specify_cli/cli/commands/agent/test_mission_setup_plan_phases.py`); grep found no
  test that drives an unfamiliar type through `next` or to acceptance.

So "qualified with an unfamiliar, contract-valid type" is true of the plan check and the
missing "experimental" label. It is not a qualification of the runtime. [Read]

### 3.2 What happens when the unfamiliar definitions are run [Run]

Driver: `run_unfamiliar.sh` (init with `--mission-type <dir>`, `agent mission create`, then
`next --result success` repeatedly; after each issued step the driver writes the files the
definition declares as that step's blocking outputs). All ran on a topic branch,
`single_branch` topology.

| Definition | Intake | Steps issued by `next` | End of run | `accept` |
|---|---|---|---|---|
| `field-survey` | accepted; recorded under `kitty-specs/<m>/mission-type/` with `provenance.yaml` | `brief → design → fieldwork → report`, each under its own id, `wp_id: null`, prompt from the recorded definition | `terminal`, "All mission steps completed"; query then says `mission_state: "done"`, `next_command: spec-kitty accept` | **Refused**, exit 1: "The recorded runtime declares no review step; acceptance refused" |
| `field-survey`, nothing written | same | `brief` issued; **advanced past `brief` with nothing written** (create had already scaffolded `spec.md`, and the check is file presence); `design` then re-issued 12 times with `guard_failures: ["Required artifact missing: plan.md"]` | not reached | — |
| `architectural-research` (X-A/X-B input) | accepted | `frame-question → investigate → challenge-findings → publish-findings` | `terminal` | **Refused**, same message |
| `architectural-research`, nothing written | same | `frame-question` issued, then re-issued with `guard_failures: ["Required artifact missing: research/inquiries/*.md", "Required artifact missing: research/question.md"]` | not reached | — |
| `retirement` (X-A/X-B input) | accepted | `inventory → characterise-guarantees → remove → qualify-absence` | `terminal` | **Refused**, same message |
| `software-delivery` (the control with a new id, software step ids) | accepted | `discovery → specify → plan → tasks`, then `kind: blocked`, "No actionable work package (no actionable wp)" | not reached: the driver's placeholder `tasks/WP*.md` files put the run on the work-package board | not reached |

Observations, each [Run]:

- **No lifecycle, guard or loop from the experiment definitions is used.** B1 reads only the
  mission-type file. The research definition's back-edge (`challenge-findings → investigate`)
  cannot be expressed; the run is the list order. The asset-backed guards
  (`opposed-review-recorded`, `absence-demonstrated`) are never read: no code in B1's `src`
  mentions `lifecycle.yaml`, `guard.yaml`, `guard/1` or `builtin:` (grep, 0 hits).
- **A definition that names its lifecycle is refused at intake.** Probe P1:
  `mission-type add` of `architectural-research` plus `work_package_lifecycle: research-inquiry`
  → "Refused (MISSION_DEFINITION_UNSUPPORTED_FIELD): … 'work_package_lifecycle' is not a field
  this Core executes; the accepted fields are content, description, expected_output_artifacts,
  id, on_demand_steps, path_conventions, requires_substantive_spec, schema_version, steps,
  title". This is R10 met (explicit refusal, not silent degradation).
- **Every Mission gets `spec.md` and `tasks/` at create**, whatever its type declares
  (`field-survey` file listing after create: `spec.md`, `tasks/.gitkeep`, `tasks/README.md`).
- **The declared-blocking-outputs check works for a step id Core has never seen**
  (`frame-question`, row above). The `field-survey` no-fill row does not show this cleanly:
  its step `design` is a key of `STEP_GUARDS` (the former documentation type's `design` →
  `plan.md`), so its refusal may have come from the code table. The fixture the pull request
  calls unfamiliar shares one step id and two file names with the old types.
- **A step completes on the caller's word plus file existence.** `brief` was passed with the
  untouched scaffold. The substantive check the test exercises sits in `setup-plan`, not in
  `next`.
- **Work packages are a file convention that overrides the definition.** Probe P2: in the
  finished `architectural-research` Mission I added one `tasks/WP01-*.md`. `finalize-tasks`
  refused: `{"error": "spec.md not found: …"}`. The board then showed "Total WPs: 1", and the
  query that had said `done` now said `mission_state: "blocked"`, `reason: "no actionable wp"`;
  `accept` switched to the work-package path and listed WP01 under `planned`.
  `collect_non_wp_runtime_facts` returns `None` (use the WP path) whenever any
  `tasks/WP*.md` exists (l.74–76).
- **A state from the definition's own vocabulary is refused.** Probe P2:
  `move-task WP01 --to investigating` → "Error: Invalid lane 'investigating'. Expected one of
  planned, claimed, in_progress, for_review, in_review, approved, done, blocked, canceled."
- Probe P3 (a step named `implement` in an otherwise unfamiliar type): see §3.3.

### 3.3 Probe P3: a step that happens to be called `implement`, and one called `publish` [Run]

`impl-study` has steps `frame, implement, publish`. It declares no outputs, no work packages
and no `review` step. Transcript: `lane2-scratch/out-probes.txt`, section P3.

| Call | Result |
|---|---|
| `next --result success` (1) | `step`, `frame`, prompt from the definition |
| (2) | **`kind: blocked`, `mission_state: "implement"`, `step_id: "implement"`, `prompt_file: null`, `reason: "No action mapped for WP step 'implement'"`, exit 1.** The run cursor had moved to `implement` all the same |
| (3) | `step`, `publish`. The `implement` step was completed by this call although the performer never received its prompt |
| (4), (5) | `publish` re-issued with `guard_failures: ["Required artifact missing: release.md"]`. The definition declares no output for `publish`; `release.md` is `STEP_GUARDS["publish"]`, the former documentation type's rule |
| `accept` | Took the work-package path (the definition is "code-producing" because a step is called `implement`): "No canonical state found for mission … Run 'spec-kitty agent mission finalize-tasks'" and "lanes.json is required" |

So on B1 a definition author must know which step ids Core's code reserves (the 19 keys of
`STEP_GUARDS`, plus `implement`, `review`, `accept`, `done`), and nothing tells them: the
closed-world reader validates field names, not step ids. This is trap T17 ("naming a step
`implement` is not a declaration") observed as behaviour.

---

## 4. The work-package state machine on B1

### 4.1 Where things live [Read]

| Thing | Where | Form |
|---|---|---|
| States | `specify_cli/status/models.py::Lane` (l.44), a `StrEnum`: `genesis, uninitialized, planned, claimed, in_progress, for_review, in_review, approved, done, blocked, canceled` (11; 9 displayed, `NON_DISPLAY_LANES`) | Enum in code |
| A second copy of the names | `specify_cli/status_lanes.py`: `PACKAGE_LANES` is derived from **Events'** `spec_kitty_events.status.Lane` ("The `spec_kitty_events` package is the lane authority"); `CANONICAL_LANES`, `TERMINAL_LANES`, `REVIEWED_LANES`, `NEVER_STARTED_LANES`, `NEVER_STARTED_FROM_LANES` | Derived sets; three of them typed as string literals |
| Edges | `specify_cli/status/wp_state.py`: eleven frozen dataclasses (`GenesisState` … `CanceledState`), each with `allowed_targets()`; `_STATE_MAP` (l.798) maps a lane string to its class | **Classes per state.** Not a table |
| Edges as data | `status/transitions.py::ALLOWED_TRANSITIONS`: computed from the classes at import; its docstring: "NON-AUTHORITATIVE … for tests and graph tooling only … MUST NOT be consulted by production code" | A projection, reachable, read-only. From the B1 build: **29 edges, 11 lanes** [Run] |
| Guards on an edge | `WPState.guard_for(target, ctx)` overridden per class; helpers `_check_reviewer_approval`, `_check_in_review_approval`, `_check_review_result`, `_check_review_result_consistency`, `_check_no_review_conflict` (always allows) | Methods with `if target == Lane.X` branches. **No registry, no ids.** A guard is found by being in the class of the source state |
| Guard input | `status/models.py::GuardContext` (l.1023): `actor, workspace_context, subtasks_complete, implementation_evidence_present, reason, review_ref, evidence, force, review_result, current_actor, dependency_ready` | Eleven fixed fields. No definition, no Mission Type, no guard configuration |
| The decision | `WPState.check_transition` (l.243): genesis target refused; no edge and no force → "Illegal transition: a -> b"; force → needs actor and reason, bypasses edge and guard; a `review_ref` requirement on three rewind edges is not force-overridable (`REVIEW_REF_REQUIRED_EDGES`, l.61) | One method |
| A second, CLI-level guard list | `cli/commands/agent/tasks_transition_core.py::_GUARDS` (l.934): 12 functions in a fixed order (`_guard_self_review, …_protected_branch, …_agent_ownership, …_done_exit, …_rejected_verdict, …_feedback_file, …_planned_rollback, …_subtasks, …_review_currency, …_done_ancestry, …_issue_matrix`), run by `decide_transition` (l.1042), first refusal wins | An ordered tuple; order is load-bearing (`_REJECTED_VERDICT_GUARD_INDEX`) |
| A third layer | `tasks_move_task.py` shell checks, among them `_mt_require_independent_approval` (l.1529) and the pre-review gate | Imperative |
| The gate binding | `specify_cli/review/gate_bindings.py::PRE_REVIEW_GATE_BINDING = GateBinding(on_transition="in_progress->for_review", handler="spec-kitty-pre-review")` (l.44). Active only when the recorded definition is "code-producing". Module docstring: "This retention is interim: the lifecycle transfer (R-1) removes it" | One constant; fail-open |
| Start of work and review | `status/work_package_lifecycle.py::start_implementation_status` (l.329), `start_review_status` (l.500): explicit `if current_lane == Lane.PLANNED … CLAIMED … IN_PROGRESS` ladders under `feature_status_lock`; `planned` is moved through `claimed` to `in_progress` in one batch | Imperative per lane |
| Assembly of one move | `status/transition_pipeline.py::prepare_transition` (l.313): infers `subtasks_complete` and `implementation_evidence_present` only for `in_progress → for_review` (`_infer_review_gates`, l.134), supplies `dependency_ready`, then `validate_transition` | One pipeline |

So for checklist items 4 and 5: the lane machine is reachable as data only as a derived
read-only projection; the authority is eleven classes. The checks are inlined in `guard_for`
methods and in a 12-function tuple; there is no registry keyed by guard id that a lifecycle's
`guard: [{ref}]` could call. The six `builtin:` guard ids of Charter's contract appear nowhere
in B1's source. Items 6 and 7: no runner for an asset-backed guard and no reader of
`*.lifecycle.yaml` or `*.guard.yaml` (grep, 0 hits). **Confirmed on B1.**

### 4.2 Force [Read; recording Run in part]

- **By a caller:** `--force` on `move-task` (and `operator_force_note` on `agent action
  implement`). `check_transition` requires a non-blank actor and reason ("Force transitions
  require actor and reason"); it then skips the edge check and the guard.
- **By the tool:** `tasks_transition_core.py::build_transition_plan` (l.296–430). For an
  unforced backward move (not out of `done`), `emit_force = not (legal_force_free and
  wire_allows_force_free)`: the local machine is asked, **and Events is asked**
  (`_wire_contract_allows_force_free` calls `spec_kitty_events.validate_transition` on a probe
  payload). Where Events' table requires force (the review-rejection family) the tool sets
  `force=True` itself and writes the reason `"backward rewind: <old> -> <new>[: feedback][: note]"`.
  On review-rewind edges it also fills `review_ref` with the sentinel `force-override`
  (`OPERATOR_REWIND_SENTINEL`).
- **Also by the tool:** `start_implementation_status` emits `force=True`,
  `review_ref="force-override"` when the implementer of record withdraws a `for_review`
  submission or an operator forces a review lane exit (l.459–479).
- **Recorded as:** the event's `force` boolean, `reason` text and `review_ref`; the reducer
  keeps a `force_count` per work package. Nothing records who was entitled, on what authority
  or for what scope. Consolidation tries to discount tool-made forces after the fact
  (`consolidation/preflight.py::_review_force_counts`: "both raise the reducer's
  `force_count`. Those transitions are evidence of review, not of its absence").

Against the yardstick: S20 ("A Boolean force flag is not, in itself, evidence of authority") is
not met; R5's three questions are answered by one flag; S9 ("ordinary, legitimate review
rejection should not require exceptional force") is not met for the rejection family, and the
reason is the Events edge table, not Core's. The legality of one move is decided in up to four
places: `_GUARDS`, the move-task shell, `WPState`, and Events' `validate_transition`
(the last only to choose the flag). Lane 3 carries the Events side.

### 4.3 Rework, approval and review independence

- **Where a rejection returns to** [Read]: `InReviewState.allowed_targets` includes both
  `in_progress` and `planned`; both need a structured `review_result`. The command the tool
  prints for a rejection is `move-task <WP> --to planned --review-feedback-file <file>`
  [Run, J2X transcript], so the default route is back to the first state, with the feedback file
  as `review_ref`, forced by the tool. An approved work package can be reopened to
  `in_progress` or `planned` with a `review_ref`.
- **Approval** [Read]: `approved` and `done` need evidence with reviewer, reference and verdict
  `approved` (`_check_reviewer_approval`); `in_review → done` is a legal edge (the Orchestrator
  shape).
- **The review-independence rule is checked in three places, none of them the state machine:**

| Where | Code | What it does |
|---|---|---|
| At the move | `tasks_move_task.py::_mt_require_independent_approval` (l.1529) | Unforced moves into `approved`/`done` only. Refuses a placeholder or unknown approver, and an approver not "provably another identity" than every implementer of the claim cycle. `--force` bypasses it. An unknown implementer passes here |
| At accept and consolidate | `consolidation/wp_evidence.py` (`REVIEW_NOT_INDEPENDENT`, `SINGLE_BRANCH_REVIEW_NOT_INDEPENDENT`), read by `accept.py` and `consolidate.py` | Strict; the texts say an attestation "never lifts REVIEW_NOT_INDEPENDENT and is never read as a review" |
| As a warning before consolidation | `consolidation/preflight.py::_independent_reviewer_confirmed` (l.656) | "absence of evidence is not evidence of an independent review" |

  The comparison is `status/models.py::actor_identities_independent` (l.466): strings
  `tool:model:profile`; independent when the tools differ, or a segment recorded on both sides
  differs. The identity is whatever the caller passes in `--agent`.

- **Run on B1** (J2X, `single_branch`): implementer `claude:opus:python-pedro` claimed its own
  review (allowed), then `move-task WP01 --to approved --agent claude:opus:python-pedro` →
  refused: "SINGLE_BRANCH_REVIEW_NOT_INDEPENDENT: WP01 cannot be approved by its implementer …".
  The same caller then passed `--agent claude:opus:reviewer-renata` → "✓ Moved WP01 from
  in_review to approved". The rule is enforced against the asserted string; changing the
  profile segment satisfies it. `accept` on that Mission then listed only path-convention and
  acceptance-matrix failures and no independence refusal, so the approval made under the
  changed string was read as independent there too. The yardstick already classes string
  comparison of identities as incidental and the guarantee as partial, both ways; B1 is the
  same.
- **Force at the move, strictness at accept** (J2X part B) [Run]: the implementer's unforced
  `in_progress → approved` was refused with the same code; with `--force --note …` it passed
  with a warning ("the forced approval of WP01 is not a review approval; `spec-kitty
  consolidate` still bounds WP01 at its last review approval …"), and a forced `→ done`
  passed. `accept` then refused the Mission: "single_branch work packages cannot be landed as
  reviewed: SINGLE_BRANCH_REVIEW_NOT_INDEPENDENT: WP01 was approved without a confirmable
  independent review". The guarantee is held at acceptance, not at the move; force does not
  lift it.
- **The Orchestrator shape** (`in_review → done` with no `approved`) is a legal move on B1
  ("✓ Moved WP02 from in_review to done") [Run]; a later `done → approved` is refused without
  force.
- **An ordinary rejection is recorded as a forced move** (J2 part D on B1) [Run]: event
  `in_review -> planned force=True reason="backward rewind: in_review -> planned:
  review-cycle://greeter-…/WP01-greet-function" actor=codex`, `force_count=1`. A rejection
  without a feedback file is refused ("Moving WP01 to 'planned' requires review feedback").
- **Work cannot be given back from `claimed`** (J2 part F on B1) [Run]: the doctor's
  stale-claim advice says "release the claim (move back to planned)"; `claimed → planned` is
  refused ("'planned' is not reachable from 'claimed'"), and refused again with `--force`. The
  only exits from `claimed` are `in_progress`, `blocked` and `canceled`. The yardstick's
  "giving work back" (S11, R6) has no move here.
- **A refusal does not always name the condition that makes the move illegal** (J2 part E)
  [Run]: `planned → done`, `→ approved` and `→ for_review` through `move-task` were each
  refused with "WP01 cannot move into review: no implementation commit touching its
  owned_files …" (the first CLI guard to object), while `agent status emit` on the same move
  says "Illegal transition: planned -> done". Two entry points, two refusals for one illegal
  move: S19 is met in form and uneven in content.
- **Force without a caller's reason** (J2 part C) [Run]: `move-task WP01 --to for_review
  --force` with no `--note` succeeded; the tool writes the reason itself (`"Force move to
  <lane>"`, `build_transition_plan` l.365–370 [Read]), except for a bare force out of
  `in_review`/`approved` (issue 5446).

### 4.4 The yardstick's rows against the state machine

| Row | B1 | Class of the mechanism |
|---|---|---|
| S8 states "in the definition's own words" | Not met. Fixed enum; a declared lifecycle refused at intake; an unknown state refused at the move | Incidental: one state list for every kind (the yardstick's own example) |
| S9 rework as a decision | Met in mechanism (two return points, feedback reference required); recorded as tool-forced | Domain need met; representation incidental |
| S10 accepted work can return | Met (`approved → in_progress/planned` with `review_ref`) | Domain |
| S11 moves outside any step | Met by construction: no move is tied to a step; `move-task` works whatever the run's step | Chosen silently (U-4) |
| S12 what an ending means | `done` and `canceled`; `is_acceptable_ending` adds "canceled with operator provenance". No abandoned, no outcome vocabulary | Partly specialised |
| S13 evidence attached without moving | Partly: `annotate` (the "sanctioned non-transition annotation seam", `wp_state.py` l.833) writes inner-state deltas; approvals and commit stamps still ride on moves. Not traced further | — |
| S16 which condition on which move, per kind | Not met: conditions are per source-state class, the same for every kind | Incidental |
| S19 which condition refused | Met as text: every guard returns a named sentence; move-task gates carry error codes | Domain |
| R7 taking on is visible | Met: `claimed` then `in_progress` in one batch (the yardstick notes the separate state is incidental) | Need met |
| R9 waiting on something named | `blocked` exists; nothing names what is waited on beyond a note; and it is the route round the dependency guard (§6) | Need partly met |

---

## 5. The count

Script: `lane2-scripts/count_literals.py` (stdlib, AST, no import of the code; run with
`python3 -I count_literals.py <repo> --tree src`). It counts, excluding docstrings:

- `lane-enum`: `Lane.<MEMBER>` attribute nodes;
- `lane-str`: string constants equal to a lane value; `lane-edge`: `"<lane>-><lane>"`;
- `lane-set`: references to derived sets and tables (`*_LANES`, `_STATE_MAP`,
  `ALLOWED_TRANSITIONS`, `REVIEW_REF_REQUIRED_EDGES`, `STEP_GUARDS`, `GUARD_COVERS`,
  `_WP_ITERATION_STEPS`, `_WP_ITERATION_STEP_IDS`, `_LANE_ORDER`, `_CLI_TASKS_STEP_IDS`);
- `step-str`: string constants equal to a step id of the three former built-in types;
- `type-str`: string constants equal to `software-dev`, `research`, `documentation`, `plan`.

Tokens that are also ordinary words or shared between vocabularies (`done`, `blocked`,
`approved`, `planned`, `claimed`, `canceled`; `plan`, `tasks`, `review`, `accept`, `research`,
`output`, `design`, …) are reported separately as **ambiguous**: an upper bound, not sites.
`plan` and `research` are counted under both step and type. Comments, f-string fragments,
identifiers (`for_review_wps`, `start_review_status`), prompt and template text, and YAML are
**not** counted, so this undercounts where a name is built into an identifier.

### 5.1 Totals, B1 `src/` (961 files parsed) [Run]

| Kind | Unambiguous | Ambiguous token | Files |
|---|---|---|---|
| `Lane.X` enum uses | 638 | — | 74 |
| lane string literals | 92 | 234 | 82 |
| edge-key literals | 2 | — | 2 |
| derived-set and table references | 174 | — | 51 |
| step-id literals | 139 | 412 | 157 |
| type-id literals | 55 (all `software-dev`) | 92 | 56 |
| **All** | **1,100** | **738** | **242 files with any site; 158 with an unambiguous one** |

For comparison, same script: RC9 `src/` 2,246 sites in 330 of 1,384 files (`Lane.X` 635 in 74
files; step literals 214 + 632; type literals 97 + 171). **Saving Grace removed a third of the
files and left the lane vocabulary untouched** (638 against 635 enum uses, both in 74 files);
it cut unambiguous step literals by about a third and `software-dev` literals from 97 to 55.
B1 `tests/`: 20,711 sites in 1,649 of 3,647 files (`Lane.X` 3,986; lane strings 3,438 + 5,920;
step 1,157 + 3,906; type 1,397 + 705): tests only.

### 5.2 By class [Run; the class is a path rule in the script, so approximate]

Unambiguous sites only. The rule assigns each file one class by its main job (`CLASS_RULES` in
the script; edit and re-run to change it).

| Class | Sites | Files | of which `Lane.X` | step ids | type ids | Decision-shaped (compare, match, table key, subscript) |
|---|---|---|---|---|---|---|
| Defines the vocabulary and decides legality (`status/models.py`, `wp_state.py`, `transitions.py`, `status_lanes.py`) | 111 | 4 | 77 | 0 | 0 | 27 |
| Decides legality (status emit and pipeline, move-task, action handlers, acceptance, review, consolidation, orchestrator-api, the bridge's guards) | 440 | 47 | 281 | 55 | 8 | 197 |
| Derives other behaviour (progress, reducer and views, `next` decision mapping and discovery, lanes and workspaces, decomposition and finalize, placement) | 273 | 67 | 130 | 33 | 40 | 60 |
| Presents or reports (board, status commands, doctor, shims, skills, design) | 195 | 24 | 127 | 45 | 5 | 102 |
| Migration and upgrade | 68 | 12 | 17 | 6 | 2 | 4 |
| Unclassified | 13 | 4 | 6 | 0 | 0 | 2 |
| **Tests only** (`tests/`) | 10,180 unambiguous (20,711 with ambiguous) | 1,161 (1,649) | 3,986 | 1,157 | 1,397 | not computed |

By syntactic role (mechanical, unambiguous): `Lane.X` in a comparison 253, in a collection 153,
as a call argument 118, as a subscript 61, returned 20, as a table key or value 14. Step
literals: in a collection 58, compared 28, call argument 23, table key 18. Type literals: 33 of
55 are a **parameter default** (`mission_type: str = "software-dev"`), 16 an assignment
(`_DEFAULT_MISSION_TYPE = "software-dev"` in five modules, `DEFAULT_MISSION_KEY`,
`MISSION_TYPE_SOFTWARE_DEV`).

### 5.3 By module, unambiguous (top of the list; full list in `count-b1-src.txt`)

| Module | `Lane.X` | lane str | sets | step | type | Total | + ambiguous |
|---|---|---|---|---|---|---|---|
| `specify_cli/cli/commands/agent` | 250 | 4 | 28 | 25 | 17 | 324 | 80 |
| `specify_cli/status` | 167 | 22 | 43 | 0 | 0 | 232 | 58 |
| `runtime/next` | 26 | 10 | 16 | 38 | 8 | 98 | 85 |
| `specify_cli/agent_utils` | 55 | 0 | 4 | 0 | 0 | 59 | 5 |
| `specify_cli/lanes` | 28 | 10 | 9 | 0 | 0 | 47 | 12 |
| `specify_cli/consolidation` | 18 | 7 | 22 | 0 | 0 | 47 | 42 |
| `specify_cli/migration` | 14 | 10 | 14 | 0 | 2 | 40 | 49 |
| `mission_runtime/resolution.py` | 10 | 2 | 0 | 15 | 0 | 27 | 13 |
| `specify_cli/orchestrator_api` | 14 | 0 | 1 | 7 | 0 | 22 | 22 |
| `specify_cli/upgrade` | 0 | 7 | 8 | 6 | 0 | 21 | 25 |
| `specify_cli/review` | 17 | 0 | 2 | 0 | 0 | 21 | 14 |
| `specify_cli/status_lanes.py` | 4 | 2 | 13 | 0 | 0 | 19 | 4 |

Largest single files: `status/wp_state.py` 81, `agent_utils/status.py` 59,
`agent/tasks_transition_core.py` 47, `agent/tasks_move_task.py` 46, `agent/tasks_status_cmd.py`
44, `runtime/next/runtime_bridge_cores.py` 41, `status/work_package_lifecycle.py` 32,
`agent/tasks_move_task_hops.py` 30.

### 5.4 Reach by import [Run, `import_counts.py`]

- 240 of 961 source files import from `specify_cli.status`; 189 of them are outside
  `status/` and `runtime/next/`. `Lane` itself is imported in 95 files. `wp_state_for` in 12.
- `specify_cli.status_lanes` (the sentinel sets): 26 files, 19 outside; 8 in `consolidation`.
- `runtime.next`: 67 files, 44 outside the package; the generic engine
  (`runtime.next._internal_runtime`) is imported by only 15 files, 13 of them inside
  `runtime/next`.
- `spec_kitty_events`: 20 files.
- `core.dependency_graph`: 23 files.

### 5.5 Lane names used as concepts (checklist item 18) [Read; not exhaustive]

| Concept | Where |
|---|---|
| Terminal, reviewed, never-started sets | `status_lanes.py`: `TERMINAL_LANES = {"done","canceled"}`, `REVIEWED_LANES = {"approved","done"}`, `NEVER_STARTED_LANES`, `NEVER_STARTED_FROM_LANES`; `is_acceptable_ending` |
| Review lanes | `status/work_package_lifecycle.py::_REVIEW_LANES`; `transition_pipeline.py::_VERDICT_GATED_LANES`; `tasks_transition_core.py::_APPROVAL_LANES`, `_REVIEW_GATE_LANES` |
| Forward order (what "backward" means) | `agent/tasks_finalize_validation.py::_FORWARD_ORDER`; `migration/rebuild_state.py::_LANE_ORDER` |
| Run-affecting, progress bucket, board column | `WPState.is_run_affecting`, `progress_bucket()`, `display_category()` per class |
| Progress weights | `status/progress.py::DEFAULT_LANE_WEIGHTS` (a dict over all 11 lanes; "Weighted readiness: 40.0%" on the board) |
| Non-display and sentinel | `models.py::NON_DISPLAY_LANES`; `Lane.UNINITIALIZED` read sentinel; `Lane.GENESIS` pre-finalize |
| What `next` hands out | `_finalized_task_board_override_step`: literals `"claimed"`, `"in_progress"`, `"for_review"`, `"in_review"`; `_wp_blocks_step` |
| Dependency satisfied | `core/dependency_graph.py::dependency_readiness_for_wp` → `is_acceptable_ending` (`approved`, `done`, operator-`canceled`) |
| Upgrade safety | PR body: "`approved`, `done` and `canceled` work packages need no further work" (`upgrade/checkout_guard.py`, 9 sites) |

A second lifecycle would have to be threaded through each of these, or each would have to ask
the definition what it means. This is the list a neutral executor would not have.

---

## 6. Decomposition and dependencies

### 6.1 How work packages come to exist [Read; P2 Run]

- A work package is a file `kitty-specs/<m>/tasks/WP<nn>-*.md` with frontmatter
  (`work_package_id`, `dependencies`, `subtasks`, `requirement_refs`, `owned_files`,
  `execution_mode`, …), written by the performer of the `tasks` step. `agent mission
  finalize-tasks` validates the set and seeds each with a `genesis → planned` event
  (`GenesisState`; "finalize-tasks performs the explicit genesis -> planned seed").
- The executor finds them by glob: `TASKS_GLOB = "WP*.md"` (`runtime_bridge_decision_mapping.py`
  l.58), `_WP_FILES_PATTERN = "tasks/WP*.md"` (cores l.818), `WP_ID_PATTERN = ^WP\d+$`
  (`status/models.py` l.158).
- Nothing in a definition says which step creates them, that there may be none, or what a unit
  is called. `finalize-tasks` requires `spec.md` (P2: "spec.md not found"). `STEP_GUARDS` knows
  the step ids `tasks`, `tasks_outline`, `tasks_packages`, `tasks_finalize` and checks
  `tasks.md`, the WP files, requirement mapping, dependencies and an occurrence gate.
- A Mission may have none (36 in the record; the three unfamiliar runs). It then takes the
  artifact-only acceptance path, which requires a `review` step.
- Subtasks: `- [ ] T001` items in `tasks.md`, statuses via `agent tasks mark-status`;
  `subtasks_complete` gates `in_progress → for_review`. Requirement mapping
  (`requirement_refs`, FR ids) is checked at the `tasks` guards and keyed on the type id
  `research` in two places (`runtime_bridge_cores.py` l.241, l.391: `if mission_type ==
  "research"`), which is the transitional limitation the PR lists (Core issue 8389); lane 1
  carries it.

Against S5 ("a step creates them, there may be none, more may be added later"): none allowed,
yes; created by a named step and a fixed file convention, in code; added later, only by adding a
file and re-running `finalize-tasks` (not run).

### 6.2 The dependency graph [Read]

- Built on demand from frontmatter: `core/dependency_graph.py::build_dependency_graph`
  (l.129) → `{wp_id: [deps]}`; `detect_cycles`, `validate_dependencies`, `topological_sort`,
  `get_dependents`. Nothing is persisted as a graph. 23 importing files; `lanes/compute.py`
  uses the topological order to compute worktree lanes.
- Readiness: one function, `dependency_readiness_for_wp` (l.35). A dependency is satisfied
  when it is `approved`, `done`, or `canceled` with operator provenance. The docstring records
  why `approved` counts: "`done` is emitted only by the whole-mission merge, so gating strictly
  on `done` would deadlock every same-mission dependency chain."
- Enforcement: `GuardContext.dependency_ready`, supplied in-lock by the emit shells
  (`status/dependency_verdict.py`), read by `PlannedState.guard_for` (→ `claimed`) and
  `ClaimedState.guard_for` (→ `in_progress`) only. Tri-state and **fail-open on `None`**
  ("Do NOT copy `subtasks_complete`'s fail-closed polarity"). Pre-flight copies of the same
  check give the earlier, friendlier refusals (`ensure_wp_claim_preconditions`,
  `workflow_executor.py` l.806, `orchestrator_api/wp_lifecycle.py` l.757).
- Selection: `runtime/next/discovery.py::preview_claimable_wp` picks the next `planned` work
  package whose dependencies are satisfied.
- All dependencies are between work packages of one Mission, by id. Nothing says what
  satisfies a dependency other than the fixed rule; nothing crosses Missions.

Against R8 and S6: ordering is enforced; "what satisfies it" is one hard-coded rule over lane
names; availability versus ordering, cross-undertaking dependencies and
temporary-versus-permanent are absent.

### 6.3 The path round the dependency guard (Core issue 8382) [Run on B1]

J2 section B on B1 (`lane2-scratch/journeys/out/j2/b1/transcript.txt`), WP02 depends on WP01,
WP01 `planned`:

| Command | Result on B1 |
|---|---|
| `move-task WP02 --to claimed` | Refused: "Transition planned -> claimed blocked: unsatisfied dependencies (force with reason to override)" |
| `move-task WP02 --to in_progress` | Refused, same text |
| `agent action implement WP02` | Refused: "dependencies_not_satisfied: WP02 depends on WP01; all dependencies must be approved or done before implementation can start" |
| `orchestrator-api start-implementation` | `error_code: DEPENDENCIES_NOT_SATISFIED` |
| `move-task WP02 --to blocked --note probe` | "✓ Moved WP02 from planned to blocked" |
| `move-task WP02 --to in_progress` | "✓ Moved WP02 from blocked to in_progress" (no `--force`) |
| `agent tasks validate-workflow WP02 --json` | `{"valid": true, "errors": [], …, "lane": "in_progress"}` |
| `agent status validate` | "Result: PASS" |

**Still there on B1.** Cause [Read]: `BlockedState.allowed_targets()` is `{IN_PROGRESS,
CANCELED}` and `BlockedState` has no `guard_for`, so neither the dependency verdict nor the
workspace-context requirement of `claimed → in_progress` applies on the way out of `blocked`.
`dependency_verdict.py` says so in a comment: "every non-guarded edge (`-> blocked`,
`-> canceled`, review edges) is untouched." It also skips the `claimed` step, so the work
package is in progress with no claim event. This is the structural cost of guards attached to a
source state rather than to the fact they protect ("WP02 may not start before WP01 is
accepted"): each new route into `in_progress` has to remember the check.

---

## 7. Common Ground's four separations, for B1

| Separation | B1 | Evidence |
|---|---|---|
| **Accepting a new definition versus executing it** | Accepts a definition with new step ids and declared outputs, validates it closed-world, records it with a digest, and refuses what it cannot execute. Executes of it: the step order, each step's prompt and role, and "declared blocking outputs exist". Does not execute: any progression other than the list, any lifecycle, any guard, any completion condition, any action kind. Then refuses to accept the finished run unless a step is called `review` | §3.2 runs; P1 refusal; `non_wp_runtime.py` l.80 |
| **Configuring steps versus deriving progression** | Steps are configured. Progression is derived from list position (`to_template`, `depends_on=[previous]`), and for a definition with a step called `implement` it is derived from work-package lane counts in code (`_finalized_task_board_override_step`), which override the run cursor. The planner could take a graph; the reader refuses the field | §2.1 rows 4 and 7 |
| **Exposing lifecycle abstractions versus interpreting transitions** | The abstractions exist and are clean at the centre: `WPState`, `allowed_targets`, `guard_for`, `check_transition`, `GuardContext`, `ALLOWED_TRANSITIONS`. Nothing interprets a supplied lifecycle: the abstraction has exactly one instance, compiled in, and no constructor that takes a definition. `GuardContext` has no field through which a definition's guard configuration could arrive | §4.1 |
| **Accepting state names versus using them throughout the journey** | State names are not accepted (enum; "Invalid lane"; Events' own enum behind `status_lanes.py`). And they are used throughout: 638 enum uses in 74 files, the sentinel sets in consolidation, acceptance, upgrade safety, progress weights, board columns, `next`'s board override | §5 |

Read together: B1 has moved the *intake* of a definition a long way (explicit supply, closed
world, recorded copy, named refusals). The *execution* of what a definition says is unchanged in
kind from RC9: it executes a step list. Common Ground's "apparent versus actual
configurability" (a Candidate pattern, not direction) describes B1 less than it described RC9
in one respect: B1 **refuses** the fields it does not execute rather than accepting and
ignoring them.

---

## 8. Unresolved requirements: the answer B1's code has silently chosen

| # | Question | B1's silent answer | Where |
|---|---|---|---|
| U-1 | Whose is the step position? | **Both, kept in two unconnected places, with the units winning.** The undertaking has a cursor (`state.json`: `issued_step_id`, `completed_steps`). Each work package has a lane and no step. For a code-producing Mission the board derives a step from lane counts and pre-empts the cursor; the comment calls the run "not authoritative for the board dispatch" | `_front_phase_applies`, `_BOARD_DISPATCH_SCOPE`, `_finalized_task_board_override_step` |
| U-2 | How does a definition declare what a dependency is on and what satisfies it? | It does not. Dependencies are frontmatter ids between work packages of one Mission; satisfied means `approved`, `done` or operator-`canceled`, in code | `dependency_readiness_for_wp` |
| U-3 | When is a step finished? | When the caller says `--result success` **and** the step's code guard and declared blocking outputs pass (file presence). For `implement`: every work package is `for_review`, `approved` or an acceptable ending. For `review`: every one is `approved`, `done` or operator-`canceled`. First satisfaction advances; a step is never re-entered | `_dn_dependency_gate`, `_wp_blocks_step`, `plan_next` |
| U-4 | Do a step's declared moves restrict when a move may be made? | **No.** No move is bound to a step. `move-task` checks the lane machine only; the run's cursor is not consulted. (The one binding the other way: the pre-review gate fires on an edge, not a step) | `decide_transition`, `prepare_transition`: no step input |
| U-5 | Which outcomes are shared across definitions? | Two terminal lanes for every kind (`done`, `canceled`), plus "acceptable ending" as a derived notion; Mission level: `accept`/`done` and merged. No abandoned or unfulfilled ending; landing elsewhere is recorded by a move, often forced | `TERMINAL_LANES`, `is_acceptable_ending`, `mission_terminal_acceptability` |
| U-6 | How is evidence attached to standing work, and how is an override represented? | Evidence rides on a move (`evidence`, `review_ref`, `review_result` are transition inputs), with one non-transition seam (`annotate`, inner-state deltas). An override is `force: true` + free-text `reason`, set by callers and by the tool alike | `TransitionRequest`, `build_transition_plan`, `wp_state.annotate` |
| U-7 | Do guards bind the arrangement; is the built-in list part of the contract; what does a guard receive; what if a required guard cannot run? | Guards are the executor's own code, bound to source-state classes and to step ids; no built-in ids exist as such. A guard receives the eleven fields of `GuardContext` (lane guards) or an artifact-presence snapshot (step guards). "Cannot run" has three different answers: the dependency verdict fails **open** on `None`; `subtasks_complete` and `implementation_evidence_present` fail **closed** (`is not True`); the pre-review gate is **fail-open** by its own description. Unavailable, unauthorised, failed and passed are not four outcomes anywhere (S17a not met; no executable asset is run at all) | `GuardContext`, `guard_for`, `gate_bindings.py` |
| U-11 | How are the work, its attempts and its contributions given standing? | **One state per work package.** A rejection, a re-claim and a re-submission are moves of the same lane value. Attempts are reconstructed after the fact from the event log by role projection (`status/review_roles.py`: `latest_implementer_actor`, `implementer_identities` "of its claim cycle"); the contribution is a commit range resolved at review time. R2's three things are merged in the record and partly separated by readers | `Lane`, `review_roles.py`, `work_package_lifecycle._admits_implementer_of_record` |

Also, for the direction relayed on 21 December (all lanes): **E8** — a run keeps its recorded
definition: met for the mission-type file (frozen copy plus `mission_template_frozen.yaml`
per run and a drift refusal, "Template changed during active run. Migration required.");
there is no lifecycle to record, and no path to move a run to another definition other than
salvage (`mission-type record`), which lane 3 carries. **S21** — nothing lets a decision
change what follows in a run. **S17a** — not applicable: no executable asset is registered,
trusted or run.

---

## 9. §4 cards

Candidate dispositions are mine, per asset, with the strongest argument against. The synthesis
assigns them.

### 9.1 The step planner and run engine (`_internal_runtime/planner.py`, `engine.py`; 722 lines)

| Field | |
|---|---|
| Purpose | Decide, from a frozen list of steps and a persisted cursor, which step is next, and record issue and completion once, under a lock |
| Guarantees still relevant | R1 (no duplicated or lost effect after interruption: plan-then-commit under `run_cursor_lock`, `StaleAdvancePlan`); E8 (frozen template, drift refusal) |
| Evidence of utility | Every `next` call; issues 5682 and 5854 (two overlapping advances) are named in the code as the failures the lock and stale-plan check closed. Ran cleanly for four unfamiliar definitions [Run] |
| Architectural fit | Fits as far as it goes (no identifiers). Short of D8 in expressiveness: no back-edge, branch or early end; `completed_steps` is monotonic |
| Coupling | Imported by 15 files, 13 inside `runtime/next`. Imports `kernel.clock`, its own schema, `DecisionKind`. A layer rule in the docstring keeps it extractable ("runtime re-extractability") |
| Retention and adaptation cost | Small in sites (two files) to add transitions; the cost is in the bridge that calls it, which assumes "first not completed" |
| Extraction feasibility | Not tried. Internalised from `spec-kitty-runtime 0.4.3` per its own comment, so it has lived outside this package before |
| Consequence of retirement | The concurrency lessons (stale plan, one lock across plan and commit, abort-only terminal hook writing nothing) would have to be re-learned or re-specified |
| Candidate disposition | **Adapt** (or extract). Against: its shape (a set of completed step ids) may not survive U-1 if step position moves to the units; then only the locking pattern is the asset |

### 9.2 The `next` bridge (`runtime_bridge*.py`, `decision.py`, `discovery.py`, `board_status.py`, `committed_authority.py`; about 9,300 lines)

| Field | |
|---|---|
| Purpose | Turn a run cursor plus the work-package board into one instruction for a performer, and refuse to advance while a step's conditions fail |
| Guarantees still relevant | R1 in part (never advance into a step whose workspace cannot be resolved, FR-008; never rewind); S22-adjacent blocked reasons with recovery commands |
| Evidence of utility | The J1b journey; a long list of issue numbers in comments, each a failure fixed (4860 dependency-walled work package pinned the board; 5669; 5310 first-contact parity; 3884 and 3981 coordination topology; 2947 merged Mission short-circuit; 7310 one status read per call). That list is operational knowledge about **this** pipeline |
| Architectural fit | **Contradicts** D8's "no hard-coded step or state identifiers" in control flow (§2.2) |
| Coupling | `runtime.next` is imported by 67 files, 44 outside it. It imports `specify_cli.status`, `status_lanes`, `mission_runtime`, `core.dependency_graph`, `specify_cli.mission` |
| Retention and adaptation cost | In `runtime/next` alone: 98 unambiguous and 85 ambiguous sites; five functions branch on `implement`/`review`; `STEP_GUARDS`/`GUARD_COVERS` hold 19 step ids. The adaptation is not renaming: "iterate work packages", "board pre-empts cursor" and "done → accept" would each need a declared equivalent the contract does not have (G4, G5, G11) |
| Extraction feasibility | Not tried; low on the import evidence |
| Consequence of retirement | The software pipeline loses its dispatcher and every edge case above. A user of an unfamiliar type loses nothing they have today except the step walk |
| Candidate disposition | **Replace** the decision logic, **retain as the specification of the software-delivery case** (its tests and issue list). Against: the edge cases are real and were expensive; a replacement that meets them only for a definition-declared equivalent will re-meet most of them, and the experiment X-A may show the literals are fewer and shallower than the line count suggests |

### 9.3 Step guards as knowledge (`runtime_bridge_cores.py::STEP_GUARDS`, `GUARD_COVERS`, the `tasks` guard family, `evaluate_analysis_currency`)

| Field | |
|---|---|
| Purpose | Say what must be true before a pipeline step counts as finished |
| Guarantees | None promised to users by name; S7/S23 for software delivery |
| Evidence of utility | `tasks` guards carry real rules: every work package maps to a requirement; dependencies name existing work packages; an analysis report is current against its inputs (`ANALYSIS_REPORT_STALE`); bulk-edit occurrence gate. Comments cite issue 3396 (a guard "provably inert" because of evaluation order) and 6112 |
| Fit | Fits after change: the **meanings** are legitimate specialised behaviour; holding them in a dict keyed on step ids is the incidental part (yardstick S18: "five guard meanings that exist nowhere in the definition") |
| Coupling | Pure functions over a snapshot (`_ArtifactPresenceSnapshotLike`); the facts are gathered in `runtime_bridge_io.py` |
| Adaptation cost | The functions are already separated from fact-gathering; what is missing is an id to call them by and a declaration site. 19 keys |
| Extraction | Plausible: pure over a protocol. Not tried |
| Retirement | Software delivery loses requirement-coverage and analysis-currency checks at the planning steps |
| Candidate disposition | **Extract** as named capabilities a definition can reference. Against: Charter's contract has no place for a step-level guard today (G-list: "on undertaking-level moves, no place to put them"), so extraction has nowhere to land yet |

### 9.4 The work-package state machine (`status/wp_state.py`, `transitions.py`, `models.py::Lane`/`GuardContext`; about 1,300 lines of 883+132+the model parts)

| Field | |
|---|---|
| Purpose | Decide whether one work package may change standing, and say why not |
| Guarantees | R1; the review-evidence guards serve "not landed as reviewed without a review of record"; S19 (named refusals) |
| Evidence of utility | 38,050 recorded moves went through it or its predecessors. Design lessons recorded in the file: single ownership of the edge graph (DM-01KTH03G); force handled once, never inside a guard (#1775 M2); `review_ref` not force-overridable (#6514, #6955, #7080, #3307: rows accepted locally and rejected at sync eleven days later); `genesis` and `uninitialized` kept apart (#2675); the dependency verdict's fail-open polarity (decision Q8) |
| Fit | The **shape** fits (source state, target, context → decision and reason). The **content** contradicts "State vocabulary belongs to the authored lifecycle definition" and "No required global lane taxonomy" |
| Coupling | `Lane` imported in 95 files; `specify_cli.status` in 240. `wp_state.py` itself imports only `status.models` |
| Adaptation cost | The class file is the small part (81 sites, 70 of them `Lane.X`). The cost is the 565 `Lane.X` uses in 72 other files and the 174 set references that give lanes meaning (§5.5), and Events' enum behind `status_lanes.py` |
| Extraction | `wp_state.py` + `Lane` + `GuardContext` would extract cleanly as the software lifecycle's reference implementation. Not tried |
| Retirement | The refusal sentences and their ordering are the only statement of several rules (§10). A user loses nothing visible if an equivalent declared lifecycle reproduces the 29 edges and the guards' meanings; Open Packs already ships `work-package.lifecycle.yaml`, which nothing in Core reads |
| Candidate disposition | **Adapt** the decision primitive to take a lifecycle as input; **retain the 29 edges and guard meanings as the control definition's oracle**. Against (toward retain): 1,062 Missions of record are in this vocabulary and must stay readable (E9), and the machine is the one part with a recorded history of being corrected. Against (toward replace): an interpreter of a declared lifecycle is a different, smaller thing than eleven classes, and X-B's spike suggests the interpreter is not the hard part |

### 9.5 The move pipeline and CLI guards (`tasks_transition_core.py`, `tasks_move_task*.py`, `transition_pipeline.py`, `work_package_lifecycle.py`, `emit.py`; about 6,000 lines)

| Field | |
|---|---|
| Purpose | Take a requested move from a caller, gather the facts the guards need, decide, write the event atomically, and run side effects |
| Guarantees | E3 attribution (actor classification, placeholder detection, implementer of record); R1 (one lock, in-lock dependency verdict, pure `decide_transition` separated from the shell) |
| Evidence of utility | J1, J2 [Run]. `decide_transition` is a pure function over a request (a deliberate refactor: "FR-004 / NFR-001"), which is rare and valuable. Issue numbers: 5446 (bare force out of review), 5447 (no manufactured force out of `done`), 5377 and 3938 (implementer resumes after rework), 4665 (one agent, two actor representations, self-conflict), 6722, 8006 |
| Fit | Fits after change for the pipeline shape; the 12 guards and the lane ladders are specialised |
| Coupling | The heaviest lane-literal concentration in the tree (`cli/commands/agent`: 324 unambiguous sites) |
| Adaptation cost | High in sites; `start_implementation_status` is a per-lane ladder; `build_transition_plan` consults Events' table |
| Extraction | Not tried. The actor-classification part (`ActorClass`, `classify_actor`, `actor_identities_independent`) is separable and general |
| Retirement | Loses hard-won attribution rules and the resume-after-rework behaviour |
| Candidate disposition | **Adapt** the pipeline; **extract** actor classification. Against: identity by asserted string is classed incidental by the yardstick, so the classification code may be effort spent on the wrong representation |

### 9.6 The pre-review gate binding (`review/gate_bindings.py`, 100 lines; the gate itself in `review/pre_review_gate.py`)

| Field | |
|---|---|
| Purpose | Run a regression check when work is submitted for review |
| Guarantees | None by name; fail-open |
| Evidence of utility | Fired in J2X: "Pre-review regression gate: no_coverage — no changed files detected for this WP — skipping the gate cheaply" [Run] |
| Fit | The **form** (edge key → named handler) is the nearest thing in B1 to a declared guard binding. The content is a constant, active by the `implement` step-name test |
| Adaptation cost | One constant and one predicate. Its own docstring schedules its removal ("the lifecycle transfer (R-1) removes it") |
| Candidate disposition | **Retain as interim**, then replace by a declared binding. Against: on RC9 this binding came from pack data through a registry; B1 is a step back in configurability made on purpose, and restoring it is cheap |

### 9.7 Dependency graph and readiness (`core/dependency_graph.py`, 456 lines; `status/dependency_verdict.py`; `runtime/next/discovery.py`)

| Field | |
|---|---|
| Purpose | Keep work from starting before the work it depends on is accepted, and choose what can start next |
| Guarantees | R8 (ordering only) |
| Evidence of utility | 80% of Missions with work packages declare a dependency (816 of 1,026; yardstick R8). The `approved`-counts rule records a real deadlock. #4860, #5669, #2945 |
| Fit | Fits after change: pure functions over `{id: [deps]}` and a lane map. The satisfaction rule is hard-coded lane names |
| Coupling | 23 importers; imports `status` for `Lane` and `is_acceptable_ending` |
| Adaptation cost | Small: one predicate (`_dependency_resolved`) holds the rule. The guard placement (two edges of two classes) is the defect behind #8382 |
| Extraction | Graph functions (cycles, topological sort, dependents) are generic and would extract. Not tried |
| Retirement | Ordering lapses; `lanes/compute.py` loses its input |
| Candidate disposition | **Retain** the graph algorithms, **adapt** satisfaction to a declared condition and enforcement to the fact rather than the edge. Against: R8 asks for cross-undertaking and typed dependencies this model cannot hold; adapting may entrench a within-Mission, by-id model |

### 9.8 Review independence (move-task check; `consolidation/wp_evidence.py`; `preflight.py`)

| Field | |
|---|---|
| Purpose | Stop work being recorded as reviewed by whoever produced it |
| Guarantees | "Work is not landed as reviewed without an independent review of record" (yardstick §7; the Operator's ruling; "review independence not weakened") |
| Evidence of utility | Refused a self-approval on B1 [Run]; refused the Orchestrator-driven Mission on RC9 (prep record). Also passed a same-caller approval once the profile string changed [Run] |
| Fit | The guarantee is Decided to keep. The mechanism (asserted strings, compared segment-wise; checked outside the state machine in three places with three strictnesses) is incidental |
| Coupling | `status.models`, `status.review_roles`, consolidation |
| Adaptation cost | Not sized; depends on what identity becomes |
| Retirement | A named guarantee lapses; requires an explicit decision |
| Candidate disposition | **Retain the guarantee, replace the mechanism** when attribution is settled. Against: until verified identity exists anywhere, the string check is the only enforcement there is, and it did stop two real cases |

### 9.9 Knowledge that exists only as a refusal, a comment or a test name

See §10. Candidate disposition for the set: **extract into the control definition and its
qualification scenarios** before any code is retired. Against: some of it is knowledge about
this implementation's failure modes (coordination worktrees, two actor representations), not
about the domain, and should not be carried.

---

## 10. Domain knowledge held only in refusals, comments and names

Each is a rule a successor or an adaptation would otherwise lose. [Read]

| Rule | Only statement |
|---|---|
| A dependency is satisfied at `approved`, not only `done`, or same-Mission chains deadlock | Docstring of `dependency_readiness_for_wp` |
| A cancelled dependency satisfies only if an operator cancelled it with a reason; a synthetic cancellation does not | `status_lanes.py` (`REVIEWED_LANES` comment: "acceptability, terminality, and provenance are three separable decisions"); `OPERATOR_REASON_SOURCE` |
| Force may bridge a missing edge or a guard, never an invariant of the record | `WPState.check_transition` docstring; `REVIEW_REF_REQUIRED_EDGES` comment |
| Force is evaluated once at the caller; a guard must never read it | `InProgressState.guard_for` comment (#1775 M2) |
| A submission (`for_review`) is not a claim: only the implementer of record may withdraw it | `WorkPackageClaimConflict` message; `_review_lane_exit_reason` |
| After a rejection the reviewer holds the slot, and the implementer of record still resumes without an event | `start_implementation_status` comment (#5377) |
| A placeholder actor (`implement-command`, `unknown`, `user`) owns nothing; the first real identity becomes owner | `GENERIC_IMPLEMENTATION_ACTORS` comment (#3938) |
| A migration seed or a system write never stands for a reviewer or implementer | `ActorClass` docstrings (#6257, #6722, #8006) |
| The reviewer-versus-reviewer collision is checked at the `in_review` re-claim only; a guard at `for_review` produced two classes of false positive | `_check_no_review_conflict` docstring |
| "Not started yet" and "no events at all" are different states and must not be merged | `Lane` docstring; `UninitializedState` docstring (#2675) |
| An unknown lane blocks advancement rather than being skipped | `_should_advance_wp_step` comment |
| A never-claimed or never-seeded work package must block `implement → review` | `_wp_blocks_step` comment (FR-004, #3884) |
| Plan and commit under one lock; a plan from before the lock is refused | `engine.next_step` and `commit_advance` docstrings (#5682, #5854) |
| A terminal gate that aborts must have written nothing | `_commit_advance` docstring (#5884) |
| Never advance a run into a step whose place to work cannot be resolved | `_resolve_planned_wp_workspace` docstring (FR-008, "the wedge") |
| A guard read after an early return is inert; read requirement facts first | `_evaluate_tasks_packages_guard` docstring (#3396, the reverted `3823f2b00`) |
| Rows the local machine accepted and the record's contract rejected surfaced 11+ days later at sync | `_wire_contract_allows_force_free` docstring (#3307) |
| `approved`/`done`/`canceled` work needs no further work for the purpose of upgrade safety, "not a delivery verdict" | PR body; `upgrade/checkout_guard.py` |
| Absence of evidence is not evidence of an independent review | `_independent_reviewer_confirmed` docstring |

---

## 11. Checklist items in this lane

Prior-art §4 (`prep/01-prior-art.md`):

| Claim | On B1 |
|---|---|
| `Lane` enum, 11 members, 9 displayed | **Confirmed** [Run] |
| 29 unforced edges, State pattern, no Mission Type input; `GuardContext` has no type field | **Confirmed** [Run for 29; Read] |
| Events holds a second edge table; Core consults it only to set `force` on backward moves | **Confirmed** for `tasks_transition_core._wire_contract_allows_force_free` against Events 12.0.0 [Read]. Other Events imports: lane 3 |
| Lane names repeated in about a dozen lists (`_FORWARD_ORDER`, `status_lanes.py`, `_GUARDS` 12 ordered guards, progress weights) | **Confirmed**; list in §5.5 |
| Open Packs `work-package.lifecycle.yaml` read by nothing in Core | **Confirmed** (grep, 0 hits for `lifecycle.yaml`) |
| Pre-review gate bound by constant `PRE_REVIEW_GATE_BINDING` | **Confirmed**, l.44; fired in a run |
| Review readiness for code-producing only via `step_ids_declare_wp_iteration` / `_IMPLEMENT_STEP_ID` | **Confirmed** |
| Dependencies enforced only on `planned→claimed`, `claimed→in_progress`; fail open on `None` | **Confirmed** [Read; Run for the bypass] |
| Planner mission-agnostic; `to_template()` linearises (`depends_on=[previous]`) | **Confirmed** |
| `_WP_ITERATION_STEPS = {implement, review}` | **Confirmed**, l.65, plus a second copy in cores l.816 |
| `_state_to_action` (`implement`, `review`, `done → accept`) | **Confirmed**, `decision.py` l.569 |
| `_GUARD_TABLES` per type id | **Changed**: gone. Replaced by `STEP_GUARDS` keyed on step ids, plus the declared-blocking-outputs check |
| Type branches on `software-dev` in the bridge | **Changed**: `family_is_software_dev` gone; `_front_phase_applies` now asks `mission_is_code_producing` (the `implement` step-name test). `_dn_never_rewind_gate` still exists (not read). `MISSION_TYPE_SOFTWARE_DEV` and five `_DEFAULT_MISSION_TYPE = "software-dev"` constants remain as defaults (`prompt_builder.py`, `dossier/rebaseline.py`, `workflow_executor.py`, `reconcile.py`, `mission_creation_decisions.py`, `core/config.py::DEFAULT_MISSION_KEY`); `if mission_type == "research"` twice in `runtime_bridge_cores.py`. Lane 1 classifies them |
| Closed-world reader refuses unknown fields including `work_package_lifecycle` | **Confirmed by run** (P1) |
| Recorded definition frozen and hashed; drift | Frozen copy and per-run frozen template **confirmed** by file listing; drift refusal text **read**, not triggered |
| "What a step does: the step's name" | **Confirmed** for `implement`, `review`, `analyze`, the `tasks` family and `STEP_GUARDS` keys; other steps: prompt plus declared outputs |
| "Order beyond a sequence: strict sequence" | **Confirmed** |
| "Which check runs on which move: same gate, bound by a constant" | **Confirmed** |
| "The lifecycle's states and moves: fixed in code" | **Confirmed** |
| Dependency bypass through `blocked` (#8382) | **Confirmed by run on B1** |
| Stale-claim doctor advice | **Confirmed by run on B1**: advice "move back to planned"; `claimed → planned` refused, also with `--force` |
| Custom state refused ("Unknown lane") | **Confirmed in substance by run**: "Invalid lane 'investigating'" at `move-task`. Under `--force` and the hand-written-row case: **not checked** |

Supplying-side checklist (`prep/04-supplying-side.md`):

| Item | On B1 |
|---|---|
| 4. Lane machine reachable as data? | Only as the derived, non-authoritative `ALLOWED_TRANSITIONS`; authority is classes per state. **Confirmed** |
| 5. A registry keyed by the six `builtin:` guard ids? | **None.** Checks inlined in `guard_for` and in the 12-function `_GUARDS` tuple |
| 6. A runner for an asset-backed guard? | **None found** |
| 7. A reader of `*.lifecycle.yaml` / `*.guard.yaml`? | **None found** |
| 18. Lane constants used as concepts | §5.5 and the count |
| (8, touched) Where "work package" stops being optional | At acceptance: no work packages → artifact-only path → requires a `review` step and at least one declared blocking output. And at `finalize-tasks`: requires `spec.md` |

---

## 12. What I did not cover, and limits

- **`--result failed` and `--result blocked`** through `apply_result`; `decision_required`
  kinds; the composition path (`runtime_bridge_composition.py`,
  `advance_run_state_after_composition`); `_dn_never_rewind_gate`; query mode beyond its
  output. Read by name only.
- **The work-package iteration on B1 by run**: the lead's `j1b` on label `b1ref` was running in
  parallel; I stopped my duplicate. My statements about per-work-package dispatch are [Read].
- J2 (all six parts), J2X and the three probes completed on B1. Each was run once, on a
  machine with a load average near 20 from parallel journeys. `consolidate` was reached only
  as a dry run that stopped at "ACCEPTANCE_NOT_RECORDED".
- **Subtasks and requirement mapping**: described from source, not traced or run beyond the
  subtask gate firing in J2X.
- **Events' side** of legality and the fold: lane 3.
- **Pre-remediation `main`**: not read. RC9 comparisons are from the count script and from
  the prep records, not a line diff.
- **The count's class column** is a path rule I wrote (one class per file), not a judgement
  per site. Role counts are mechanical. Identifiers and prose containing lane or step names
  are not counted. Ambiguous tokens are an upper bound.
- Import closure was measured as direct importers, not a transitive closure.

**Bias check.** Confirmation: I was given Clockwork's findings and looked for them; each is
cited to a B1 line, and I looked for the disconfirming case too (the planner has no literals;
B1 refuses rather than ignores; the declared-outputs check does work for an unfamiliar step;
`decide_transition` is pure). Novelty: "the sequence is in the loop" is easy to overstate from a
grep; the generic engine is real and the specific part is concentrated in about ten functions
and two tables, which is an argument for adaptation being tractable that the 9,300-line figure
hides. Status quo, the other way: the issue numbers in comments read as accumulated value, but
many are fixes to this implementation's own arrangement (coordination worktrees, two actor
representations) and are not capital for another design. Sunk cost: line and site counts
measure where names are, not what it costs to change them; that is X-A's job. Recency: the
runs are single runs on a loaded machine, each a few minutes old.

**Open Packs artefacts.** I listed `packs/foundation/tactics/analysis/` and
`packs/planning-analysis/procedures/` (`reverse-speccing`, `split-brain-authority-detection`,
`forensic-repository-audit`, `legacy-codebase-triage`, `spike-timebox-policy` looked relevant
by name). I **did not read or apply any of them**: the lane brief already prescribed the method
(journey, call path, guarantee, class, run), and the timebox went to tracing. So I can report
only that the names matched the task and that nothing in my loading path (profile, brief)
pointed me to them at the moment of choosing a method. `split-brain-authority-detection` is the
one I would have used for §4.2 (four places decide one move) and U-1 (two step positions).

## 13. Questions for the lead

1. **Is "step id" an identifier D8 forbids Core to interpret, in the Operator's reading?** The
   code cites an Operator ruling, "Key guards on step ids", as the basis for `STEP_GUARDS`.
   D8 says Core "must not infer undertaking semantics from hard-coded Mission Type, step or
   state identifiers". If the ruling was meant as a transitional arrangement, §2 describes a
   known gap; if it was meant as the design, it is in tension with D8 and the synthesis should
   say which record prevails. I did not find the ruling's text; it is cited in a comment
   (`runtime_bridge_cores.py` l.786–792).
2. **Reserved step ids.** P3 shows a definition author can collide with `publish`, `design`,
   `implement` and 18 other ids without warning. Is that to be reported as a finding against
   B1's readiness (lane 1's intake) or only as evidence for §5A? I have not proposed a release
   condition.
3. **The count's class column** is a path rule. If X-A needs per-site classes, the JSON
   (`lane2-scratch/count-b1-src.json`: file, line, kind, token, role) is the input; say which
   modules to hand-classify and I would start with the 197 decision-shaped sites in the
   legality class.
4. **Acceptance requires a step called `review`** for a Mission without work packages. This
   reads as review independence being protected by a name. Lane 4 owns incorporation; flagging
   so it is not reported twice or dropped between lanes.
