---
okf_version: "0.2"
title: "Operation Crossroads, evidence: record of experiment X-A"
description: "A delegate's spike record for experiment X-A: one step of the merged Core toward a supplied work-unit lifecycle, in a scratch copy. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, experiment, adaptation, lifecycle, core]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on experiment X-A (adapting the merged Core in a scratch copy) (profile `python-pedro`; the same model as the lead), 21 December 2026. Its text is unchanged; only the front matter and this note are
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

# Spike record: X-A, one real step of the surviving Core toward the D8 model

Operation Crossroads, experiment X-A (adaptation). Delegate profile applied: `python-pedro`.
Form: Open Packs `planning-analysis/procedures/spike-timebox-policy` (`open-packs@d62f6a7`).
Subject: Core `main` at `e7ad884e` (B1), in a scratch worktree. Nothing here is proposed for
merging. The Architect's instruction stands: "Do not redesign or implement the successor FSM
during this assessment." This is a measurement of the incumbent.

How to re-run every step: `README.md`. The change: `x-a.patch`.

Labels used below: **run** (I executed it and the transcript is on disk), **read** (I read the
source and did not execute that path), **inferred** (my conclusion).

## 0. Result in five lines

- The research definition's work units ran their own lifecycle (`proposed → investigating →
  challenged → investigating → challenged → accepted | rejected`), with both asset-backed
  guards deciding, through Core's `move-task`, its status store and its snapshot. So did the
  retirement definition's, with no further change. **Run.**
- It took 20 edits (diff hunks) in 11 existing files plus one new module of 265 lines, and one forced
  step: an in-process patch of the released Events package's two closed `Lane` enums.
- It removed none of the incumbent's identifier-keyed sites (835 before, 837 after). The
  supplied lifecycle runs beside the nine-lane machine, not instead of it. Everything past the
  move itself (board, snapshot summary, `next` progress, acceptance, review, consolidation,
  history validation, the machine interface's summary) still decides by lane name and is
  silently wrong or refuses for a supplied state.
- The loop, not only the table, encodes the software sequence: with work units present,
  unmodified B1 reports `mission_state: implement` for a Mission whose definition has no such
  step. **Run.**
- Against the exit criteria as written: clauses of all three outcomes are met at once (the
  criteria do not exclude each other). Reported as **inconclusive, with the second "refutes"
  clause met**. Section 6 gives each clause and why neither "confirms" nor a plain "refutes"
  is honest.

## 1. Hypothesis (as fixed in `experiments/designs.md`, X-A, before the baseline existed)

"In the merged post-Saving Grace Core, the work-package lifecycle's states, moves and guards
can be supplied by a definition instead of by code, with a change confined to the lifecycle
module and its direct callers (on the order of tens of touch points, not hundreds), such that
the architectural-research definition's work units run through the existing `next`/move
machinery without a step named `implement`."

## 2. Budget and time

- Budget: one delegate, 2 hours of work, hard stop. Timed by the container clock (`date -u`),
  as the companion experiment was.
- Start: 2026-12-21T21:01:43Z. Stop: 2026-12-21T22:20:29Z. About 79 minutes of the 120 were used (`TIMELOG`).
  The adaptation itself stopped at 21:28 (27 minutes); the rest was the B1 comparison runs,
  the tests (two long runs on a loaded machine, one repeated) and this record.
- The machine was shared with other delegates (load average 15 to 20 on 4 cores). Wall-clock
  figures include that.

## 3. Exit criteria (as fixed; not changed)

- *Confirms:* the research definition's work unit completes its own lifecycle through Core's
  machinery; touch points are local (≤ ~40 sites in ≤ ~10 modules); failing tests are mostly
  structure-assuming.
- *Refutes:* state/step identifiers are load-bearing across many modules (hundreds of sites,
  or behaviour in CLI, lanes, review, consolidation, Events and status all keyed on them), so
  that the change does not converge within the budget; or the loop itself (not just the
  table) encodes the software-development sequence.
- *Inconclusive:* the change converges for states and moves but guards/actions remain
  code-bound, or the count sits between the two bounds.
- *Not shown even if confirmed:* that the whole executor is definition-driven; that Charter
  can supply the definition; production readiness.

Two ways the criteria turned out to be badly posed (reported against anyway, section 6):

1. "Touch points" does not say whether it counts the sites a change *edits* or the sites that
   *go on deciding by name* for the new lifecycle. The two numbers here are 20 and several
   hundred, and they point in opposite directions.
2. "Failing tests are mostly structure-assuming" presumes the change breaks tests. A change
   that is gated on "this Mission recorded a lifecycle" breaks one (an import-boundary rule),
   because no test records a lifecycle. I therefore ran the tests twice: with the change as built (4.3), and in a measurement
   mode that reads the incumbent's own nine-lane table and guards from the pack's lifecycle
   file (4.4). The second run is the one that can be classified. It was not in the design.

## 4. Observations

### 4.1 Unmodified B1 with the three definitions (method step 1)

Build: `builds/b1-build/.venv/bin/spec-kitty`, reports `4.0.0rc10`. Projects under `runs/b1/`.
All **run**.

**Supplying.** `init --mission-type <dir>` and `mission-type add <dir>` accept all three
mission-type directories. `mission-type list` and `show` report their steps, artefacts and
path conventions. Nothing is labelled experimental.

- *Silently carried, never read:* the supply copies the whole directory. A `work-unit/`
  folder placed beside the definition (lifecycle, guards, assets) lands in
  `.kittify/mission-types/<id>/` without comment. It is not named in the definition's file
  list, not in its digest, and not copied into the Mission at create
  (`freeze_definition` copies `definition.files` only; `runtime/next/mission_definition.py`).
- *No place for a lifecycle or a guard:* B1 reads no lifecycle file and no guard file from
  anywhere (**read**: no reference to `*.lifecycle.yaml` or to the pack guard ids
  `dependency-ready`, `implementation-ready`, `review-approved`, `review-ref` in `src/`; only
  `spec-kitty-pre-review` appears, as a gate handler bound to the literal
  `"in_progress->for_review"`, `review/gate_bindings.py`).

**architectural-research, no work units** (`runs/b1/proj`, missions `lifecycle-seam`,
`seam-two`).

| Command | What B1 did |
|---|---|
| `agent mission create --mission-type architectural-research` | Success. Records the definition under `kitty-specs/<m>/mission-type/` with `provenance.yaml` (id, sha256). Also: reports `spec.md` in `created_files` (no such file is written), sets `plan_guard: SPEC_NOT_SUBSTANTIVE_OR_UNCOMMITTED`, says "Run `/spec-kitty.specify`", appends a `SpecifyStarted` event naming `spec.md`, and scaffolds `tasks/README.md` describing work packages and lanes. The definition has no `specify` step |
| `next` (query) | `preview_step: frame-question`: the step ids come from the definition |
| `next --result success` with outputs missing | Stays on the step; `guard_failures: ['Required artifact missing: research/inquiries/*.md', ...]`: the definition's blocking outputs are enforced |
| `next --result success` ×4 with outputs present | `frame-question → investigate → challenge-findings → publish-findings → terminal`, "All mission steps completed" |
| `next --result failed` on `challenge-findings` | `blocked`, "Previous step 'challenge-findings' failed; manual intervention required", and it stays blocked on every later call. There is no way back to `investigate` |
| End of the run | A record by actor `spec-kitty-generator` (`findings_status: ran_no_findings`) is appended to the Mission's log without being asked: the retrospective generator |

So the mission-level step list is definition-driven in B1 (ids, order, prompts, blocking
outputs). Three limits, all **run**:

- The lines of inquiry are files, not units. One evidence note satisfied `research/evidence/*.md`
  for two lines. Nothing has a state.
- Progression is the list order only (contract gap G2); "more evidence" cannot be said.
- Artefact patterns are resolved against the Mission directory (`kitty-specs/<m>/research/…`)
  by `next`, and against the repository root by `accept` ("expects workspace path: research/
  (not found)"). The two disagree about where a declared path lives.

**architectural-research, with work units** (`runs/b1/proj`, mission `seam-three`). Two
`tasks/WP0n-*.md` files stand for the lines of inquiry.

| Command | What B1 did (codes and messages verbatim) |
|---|---|
| `next` with WP files present, before finalize | `mission_state: blocked`, `reason: no actionable wp`. The definition's own first step is no longer offered |
| `agent mission finalize-tasks` | Refused: `spec.md not found` |
| …after writing a `spec.md` | Refused: `Requirement mapping validation failed` (`unmapped_functional_requirements`, `missing_requirement_refs_wps`) |
| …after adding `requirement_refs` | Refused: `Ownership validation failed`: `Overlap: WP01 ('src/**') and WP02 ('src/**')` (a default of `src/**` is assumed) |
| …after declaring `owned_files` | Refused: `authoritative_surface is empty`, then `literal-path owned_files entries match zero files` |
| …after globs | Success. Seeds `genesis → planned` for both |
| `move-task WP01 --to investigating` | Refused: `Invalid lane 'investigating'. Expected one of planned, claimed, in_progress, for_review, in_review, approved, done, blocked, canceled.` |
| `move-task WP01 --to claimed`, `--to in_progress` | Success |
| `next` (query) | **`mission_state: 'implement'`, `preview_step: 'implement'`, `wp_id: 'WP02'`**, for a definition with no step named `implement` |

The last row is the second "refutes" clause, observed. Source (**read**):
`runtime/next/runtime_bridge_decision_mapping.py`, `_finalized_task_board_override_step`:
a claimable `planned`, `claimed` or `in_progress` unit returns `"implement"`, `for_review`
returns `"review"`, `in_review` returns `"blocked:review_in_progress"`, all acceptable endings
return `"accept"` or `"done"`. Beside it: `_WP_ITERATION_STEP_IDS = frozenset({"implement",
"review"})` (`runtime_bridge_cores.py`) and `step_ids_declare_wp_iteration` ("True when the
sequence declares the canonical `implement` step", `kernel/mission_runtime_shape.py`).

**A step name inherits a code-held requirement** (`runs/b1/step-name`, **run**). I copied the
research definition and renamed two steps to `design` and `publish`, changing nothing else.
B1 then refused to leave `design`: `guard_failures: ['Required artifact missing: plan.md']`,
although that step's only declared blocking output (`research/evidence/*.md`) was present.
Source: `STEP_GUARDS` in `runtime_bridge_cores.py`, a table keyed on step ids (`specify`,
`plan`, `research`, `tasks`, `scoping`, `methodology`, `gathering`, `synthesis`, `output`,
`discover`, `audit`, `design`, `generate`, `validate`, `publish`), whose own comment cites an
"Operator ruling 'Key guards on step ids'" and says "a new id that declares these steps gets
exactly these guards". This is Core inferring undertaking semantics from a step identifier,
by design.

**The recorded definition is not checked when it is read** (`runs/b1/probe-extra`, mission
`integrity`, **run** on unmodified B1). `next` held the Mission on `frame-question` with
`Required artifact missing: …`. I edited the recorded
`kitty-specs/<m>/mission-type/architectural-research.mission-type.yaml` in place, making that
step's two outputs non-blocking. The next `next --result success` moved to `investigate`
without comment. `provenance.yaml` still held the `sha256` recorded at create. The digest is
written and displayed; nothing I ran or found compares it.

**The same scripted journeys on B1** (`tools/journey_research.sh`, `journey_retirement.sh`;
`runs/b1/journey-research.before.txt`, `journey-retirement.before.txt`; **run**). These are
the scripts later run on the changed copy, so the two transcripts compare line for line.

- Research: with `tasks.md` and two unit files present, the first `next` is `blocked`, "No
  actionable work package"; the definition's first step is never offered. After
  `finalize-tasks`, **`next --result success` issues `kind: step`, `action: implement`,
  `wp_id: WP01`**, and goes on issuing it at every later call. Every move to a research state
  is refused (`Invalid lane 'investigating'`, `'challenged'`, `'accepted'`, `'rejected'`). The
  units stay `planned`; the board shows them under "Planned".
- Retirement: the same. Eleven `Invalid lane` refusals (`characterised`, `removed`,
  `retained`, `absent`), and `next` issues `implement` for WP01 five times. No step of the
  retirement definition is ever issued once units exist.

**software-delivery (control)** (`runs/b1/control`, `journey-control.before.txt`).
`finalize-tasks` succeeds; `next` reports `analyze` with `Analysis report missing`; units move
`planned → claimed → in_progress`; `for_review` is refused for want of an implementation
commit; a second agent is refused with `Agent mismatch`; `canceled` succeeds. One thing worth
noting: `move-task WP01 --to in_progress` from `planned` succeeds by walking
`planned → claimed → in_progress` itself, from a hard-coded forward order
(`_FORWARD_ORDER`, `cli/commands/agent/tasks_finalize_validation.py`, **read**). The
lifecycle's shape is in code in more places than the edge table. And `move-task WP01 --to
claimed` from `in_progress`, an edge the lifecycle does not have, succeeded with no `--force`
from me: the log records it with `force: true` and the reason "backward rewind: in_progress ->
claimed". The command supplied the force itself.

**What `field-survey` demonstrates**
(`tests/specify_cli/missions/test_unfamiliar_mission_type.py`, 11 passed, **run**). It shows
that the plan-filled-in judgement (`is_substantive`, `describe_plan_gap`), `mission-type show`
and `agent mission setup-plan` read what a recorded definition declares for a type id Core has
never seen, and that Core does not label it experimental. It does not exercise a work unit, a
lifecycle, a guard, `next` past the plan, `move-task`, review, acceptance or consolidation.
Two of its choices limit what it can show: its required outputs are named `spec.md` and
`plan.md`, and its second step is named `design`, a key of `STEP_GUARDS` whose code-held
requirement is `plan.md`. The test cannot tell the declared requirement from the inherited
one, because they coincide. (The `step-name` probe above separates them.)

### 4.2 The enumeration (method step 2)

`tools/enumerate_keys.py` over `core-b1/src` (961 files), AST, docstrings excluded. Output:
`enumeration.txt`, `enumeration.json`. A "decision position" is a comparison (`==`, `!=`, `in`),
a match-case pattern, a dict key, a subscript, or a module-level UPPER_CASE table.

| What | Sites | Files |
|---|---|---|
| `Lane.<MEMBER>` attribute references | 615 | 71 |
| Unambiguous lane literals (`in_progress`, `for_review`, `in_review`, `claimed`, `canceled`, `genesis`, `doing`) in a decision position | 109 (130 anywhere) | 33 |
| Ambiguous lane words (`planned`, `approved`, `done`, `blocked`) in a decision position | 116 (190 anywhere) | 55 |
| Unambiguous step ids (`implement`, `specify`, `analyze`, `discovery`, `tasks_*`) in a decision position | 97 (138 anywhere) | 28 |
| Ambiguous step words (`review`, `plan`, `tasks`, `accept`, `research`, `merge`, `consolidate`) in a decision position | 171 (395 anywhere) | 66 |
| Mission Type ids (`software-dev`, `documentation`, …) in a decision position | 14 (60 anywhere) | 12 |
| **Strict total** (first, second, fourth and sixth rows) | **835** | **125 files, 34 modules** |
| **Wide total** (adds the ambiguous words in decision positions) | **1,122** | **172 files, 42 modules** |

By module, strict: `specify_cli/cli/commands` 270, `specify_cli/status` 188, `runtime/next`
63, `specify_cli/agent_utils` 55, `specify_cli/lanes` 38, `specify_cli/migration` 27,
`mission_runtime/resolution.py` 25, `specify_cli/consolidation` 22, `specify_cli/review` 19,
`specify_cli/shims` 16, `specify_cli/upgrade` 16, `specify_cli/orchestrator_api` 15, then a
tail of 22 modules. Also: 58 files import `Lane`; `Lane(...)` is called at 63 sites in 31
files; `wp_state_for(...)` at 31 sites in 12 files.

Limits of the count: it is lexical. It does not see a lane reached through a constant defined
elsewhere (`REVIEWED_LANES`, `TERMINAL_LANES`, `_FORWARD_ORDER` members are counted once, at
their definition), so it undercounts dependence; and the ambiguous words overcount (a
`"review"` may be a command name). The strict figure is the defensible floor. It is hundreds,
not tens. Mission Type ids are few: Saving Grace's removal of them is visible.

One more structural fact (**read**): Core's lane list is not Core's. `status_lanes.py` builds
`PACKAGE_LANES` and `CANONICAL_LANES` from `spec_kitty_events.status.Lane`, and Core's own
snapshot fold is the Events package's (`status/reducer.py` imports
`spec_kitty_events.diary.reduce_parsed` and `spec_kitty_events.status.reduce`).

### 4.3 The change, and how far the breakage went (method step 3)

Design of the change, smallest first:

1. A new module, `specify_cli/status/supplied_lifecycle.py` (265 lines), reads a lifecycle in
   the Charter pack contract's shape from `<Mission>/mission-type/work-unit/`, with the guard
   files and assets beside it, and decides a move from it: declared states, a declared edge,
   then each named guard, run as the `guard/1` script its asset names. It names no state, no
   move, no guard and no Mission Type.
2. The existing code is edited only where a supplied state would otherwise be refused.

Followed outward in the order the breakage appeared (**run**; each row is one refusal met):

| # | Where it broke | Verbatim | What I did | Kind |
|---|---|---|---|---|
| 1 | Record at create: the lifecycle is not copied into the Mission | (nothing; silently absent) | `mission_definition._Reader.definition`: files under `work-unit/` are named, digested and recorded with the definition (1 site, 3 lines) | adapted |
| 2 | `finalize-tasks` seeds `genesis → planned` | `'planned' is not a state of lifecycle 'research-inquiry'` | `status/bootstrap.py`: seed into the lifecycle's declared `initial` (1 site). `transition_pipeline.prepare_transition`: ask the recorded lifecycle instead of `validate_transition` when one is recorded (1 site) | adapted |
| 3 | The enum: `Lane('proposed')` | `'proposed' is not a valid Lane` | `status/models.py`: `Lane._missing_` admits a state a loaded lifecycle declares, as a pseudo-member (1 site) | **forced** (see below) |
| 4 | **Events**: Core's snapshot fold is the package's | `DiaryError: Invalid lane-transition row: 'proposed' is not a valid Lane`, from `spec_kitty_events/diary.py` `parse_diary`, reached through `coordination/transaction.py append_events → status/reducer.py materialize → spec_kitty_events.status.reduce` | Patched the released package's two `Lane` enums in process the same way | **forced**; this is X-C's wall |
| 5 | `finalize-tasks` "has execution begun" | `execution has begun (a WP is past 'planned') but no lanes.json exists` | `mission_finalize_planning_pin._execution_has_begun` and `lanes/persistence.any_work_package_left_planned`: "not started" also means "in the declared initial state" (2 sites) | adapted |
| 6 | Every reader in a fresh process | `The status log … cannot be read: Invalid event structure on line 7: 'proposed' is not a valid Lane` | `status/store.py`: the three read doors load the Mission's recorded lifecycle before typing a row (3 call sites, 1 helper) | adapted, on an ambient registry |
| 7 | `move-task --to investigating` | `Invalid lane 'investigating'. Expected one of planned, …` | `tasks_move_task._mt_resolve_targets`: the target was checked against the closed list before the Mission was known; the refusal is held until the Mission directory is resolved, then the recorded lifecycle decides (2 sites) | adapted |
| 8 | `next`, once units exist | `mission_state: blocked`, `reason: no actionable wp` | `runtime_bridge_decision_mapping._finalized_task_board_override_step` returns `None` when a lifecycle is recorded, so the definition's own step list decides (1 site) | **routed around** |
| 9 | A second actor moves a unit (the challenger) | `Agent mismatch: WP01 is assigned to 'claude', not 'codex'. Use --force to override.` | `tasks_transition_core._guard_agent_ownership`: skipped for a supplied state (1 site) | **disabled** |

After row 9 the two journeys run end to end (`runs/xa/journey-research.after.txt`,
`journey-retirement.after.txt`):

- Research: `next` walks `frame-question → investigate → challenge-findings →
  publish-findings → terminal`. WP01 goes `proposed → investigating → challenged →
  investigating → challenged → accepted`; WP02 `proposed → … → challenged → rejected`.
  Refused on the way, by the definition: `investigating → challenged` without an evidence
  note and with a note citing no source (`guard 'evidence-cited' failed …`); `challenged →
  accepted` without an opposed review (`guard 'opposed-review-recorded' failed …: 0 opposed
  review(s) recorded for WP01; 1 needed`, the guard's `config.min_opposed` read from the
  lifecycle); `proposed → accepted` (`declares no move proposed -> accepted (from proposed:
  investigating, rejected)`); leaving `accepted` or `rejected`, forced or not (`is terminal
  …; nothing leaves it`); `--to planned` and `--to done` (`Invalid state 'planned'. Lifecycle
  'research-inquiry' declares: …`).
- Retirement, with **no further code change**: WP01 `identified → characterised → removed →
  characterised → removed → absent` (residue found once by `absence-demonstrated`, which then
  passes after the residue is deleted; `kept-guarantees-covered` refuses until the kept
  guarantee names a check); WP02 `identified → characterised → retained`.
- Control, no `work-unit/` supplied: the transcript on the changed copy equals the B1
  transcript except for commit ids inside one error message (`diff` in README step 3).

**Events, in full.** Core meets the released package (12.0.0) at three places on this path.
(1) The fold: row 4 above; patched in memory. (2) The lane list: `status_lanes.py` derives
Core's `CANONICAL_LANES` from the package enum (**read**); routed around by row 7. (3) A second
legality check: `tasks_transition_core._wire_contract_allows_force_free` asks
`spec_kitty_events.validate_transition` whether a backward edge is legal without force,
because, in its own words, "the emit decision must be governed by the wire contract the SaaS
ingestion endpoint enforces" (**read**). It is reached only for edges inside the hard-coded
forward order, so the supplied back-edge `challenged → investigating` was never put to it.
By that docstring a record with supplied states would be refused at ingestion; not run, no
sync was observed in these scratch projects, and what the fan-out did with those events was
not looked at. How I got round the wall: I did not. I disabled the check inside one process.

**Guards (the "if time remains" question).** A guard named by the definition was bound to a
move with no code constant: the lifecycle names `evidence-cited`; the guard file names
`asset:evidence-cited-guard`; the asset file names the script; the script decides. That holds
for asset-backed guards only. A `builtin:` guard is a name whose meaning the executor holds,
so binding one needs a table of names by construction. The measurement mode (4.4) has that
table, five entries, and shows what goes wrong with it.

**Where it did not converge.** Each of these was **run** on the changed copy with units in
supplied states. None was adapted.

| Surface | What happens for a supplied state |
|---|---|
| Kanban board (`agent tasks status`) | Five fixed columns. "Total WPs: 2", every column "0 WPs". The units are nowhere. The JSON form does report `by_lane: {'accepted': 1, 'rejected': 1}` |
| Snapshot `summary` (`status.json`; folded by Events) | Nine lane keys, all 0 |
| `next` progress | `done_wps: 0, approved_wps: 0, in_progress_wps: 0, planned_wps: 0` throughout |
| Mission completion | In the run made before row 9 (`runs/xa/journey-research.before-ownership-skip.txt`), `next` reported `terminal`, "All mission steps completed", while WP01 was `investigating` and WP02 `challenged`. Nothing ties the step list to unit states (contract gaps G4, G5, G8) |
| `agent status validate` | `Result: FAIL`: `Event …: illegal transition genesis -> proposed`. A reader re-adjudicating history against the code's table |
| `agent mission accept` | `ok: false`. Lists both units under `lanes.planned` (a wrong default bucket); `canonical lane is 'accepted', expected 'approved' or 'done'`; `missing agent in canonical runtime state (no implementing claim recorded…)`; unchecked items in `tasks.md` |
| `consolidate` | `ACCEPTANCE_NOT_RECORDED` |
| `agent action review` | `WP01 is in lane 'accepted', not 'for_review'` |
| `orchestrator-api mission-state` | Succeeds; `summary` is nine zeros; the units carry their supplied `lane` |
| `orchestrator-api list-ready` | `ready_work_packages: []` (a unit in a supplied initial state is never "ready") |
| The role label | `resolved_role: 'implementer'` on a line of inquiry |

Acceptance, review and consolidation were not attempted further. Two reasons: they are deep
(`acceptance/__init__.py` alone is about 2,400 lines keyed on `approved`/`done`), and the
contract layer does not say what a terminal state means (gap G6), so an adaptation there
would have to invent the meaning.

### 4.4 The tests (method step 4)

**(a) With the change as built.** Affected tests chosen as: all of `tests/status`,
`tests/next`, `tests/tasks`, `tests/missions` (197 files), plus every other test file that
names a touched module or function (334 files, `testruns/set2-files.txt`).

- First run (197 files): **3,445 passed, 2 failed, 8 skipped** in 8 min 55 s
  (`testruns/after-set1.txt`). The two failures are
  `tests/tasks/test_planning_workflow_integration.py::test_check_prerequisites_works_in_main` and
  `tests/tasks/test_check_prerequisites_surface_agreement.py::test_check_prerequisites_reports_primary_not_coord`.
  Both fail with the same assertion on the unmodified B1 build (`builds/b1-build`, run there
  with bytecode and cache writes off). They are failures of B1 in this environment, not of
  the change. Neither a guarantee broken by the change nor a structure it disturbed.

- Second run (334 files): **6,028 passed, 1 failed, 366 errors, 9 skipped, 7 xfailed** in
  13 min 55 s (`testruns/after-set2.txt`; a first attempt was cut at 98% by my own time cap
  and is kept as `after-set2.truncated-first-attempt.txt`).
  - The 366 errors are all in three files, `tests/contract/test_mission_status_detail.py`,
    `…_drift.py` and `…_conformance.py`, at fixture set-up: `SERVICE_BINARY_MISSING
    contract-bundles-0.1.0-rc.5.tar.gz: not in the cache; run make sync-services`. The same
    three files give the same 366 errors on the unmodified B1 build. Environment, not the change.
  - The one failure is the change's:
    `tests/architectural/test_status_module_boundary.py::test_ast_scan_no_direct_status_imports_repo_wide`
    (passes on B1). "Direct status submodule imports found outside the allow-list (5
    violations)": five of my edits import `specify_cli.status.supplied_lifecycle` directly
    from `lanes`, `cli/commands/agent` and `runtime/next`, where the rule is "all imports
    from status/ must go through `from specify_cli.status import X`". **Structure assumed**,
    in the design's two classes: it asserts how the code is arranged. It is also a rule the
    project chose on purpose, and the patch breaks it; a real change would export through the
    package.

So with the change as built: one failing test that the change caused, and it is
structure-assuming. Two failures and 366 errors that B1 has without the change.

Read with care: the change is gated on "the Mission recorded a lifecycle", and no test
records one. These runs show the change does not disturb the incumbent path's behaviour (9,473
passed across the two runs). They say nothing about the supplied path, which has no tests at
all. The 334-file list is a selection by symbol name, not the suite of 3,647 files.

**(b) Measurement mode: the incumbent's table and guards read from its own definition.**
Not in the design; added so that the classification the design asks for has something to
classify. With `XA_TABLE_FROM_DEFINITION` set, `wp_state_for` serves the nine lanes' edges,
terminality and guards from the pack's `work-package.lifecycle.yaml` (the file copied byte
for byte from Open Packs `foundation`), binding its five `builtin:` guard names through one
table to the checks the state classes already make. `tests/status` and
`tests/specify_cli/status`, 147 files: **2,832 passed, 46 failed, 4 errors, 7 skipped**
(`testruns/table-mode-status.txt`; the same 50 pass with the variable unset).

Before the tests, a direct comparison (**run**): the file declares the same 27 edges as the
code (the code adds `genesis → planned` and `genesis → canceled`); the code guards 15 of them
and the file declares a guard on 10. Guarded in code only: `for_review → in_review`,
`in_progress → planned`, `in_review → blocked`, `in_review → canceled`, `in_review → planned`.

Classification of the 50 (by test name and the failing assertion line; for six the assertion
was read in the test source; list with the class of each in
`testruns/table-mode-classification.md`):

| Class | Count | What it is |
|---|---|---|
| Guarantee broken: a refusal the definition does not declare | 23 | The code refuses; the file names no guard on that edge, so nothing refuses |
| Guarantee broken: the definition names a different condition from the one the code applies | 23 | On every move out of `in_review` the code requires a structured review result; the file names `review-approved` and `review-ref`, which elsewhere mean "reviewer evidence" and "a review reference". A legitimate verdict is refused, or refused for another stated reason |
| Structure assumed | 2 | The test asserts the implementing class |
| Aggregate of the above | 2 | The golden parity matrix (151 rows diverge) and the meta-test that plants a row in it |

Ten guarantee-broken examples (first class unless marked):

1. `tests/status/test_transitions.py::TestGuardConditions::test_actor_required_for_claim`: a claim with no actor is accepted.
2. `…::test_workspace_context_required_for_claimed_to_in_progress`: a start with no workspace context is accepted.
3. `…::test_reason_required_for_abandon`: `in_progress → planned` with no reason is accepted.
4. `…::test_review_result_for_in_review_to_planned`: a rejection with no structured review result is accepted.
5. `…::test_in_review_review_ref_must_match_result`: a review reference that contradicts the review result is accepted.
6. `tests/specify_cli/status/test_wp_state.py::TestGuardEquivalence::test_for_review_to_in_review_actor_required`: a review claim with no actor is accepted.
7. `tests/status/test_emit.py::TestBatchShellLock::test_batch_claimed_to_in_progress_without_workspace_context_is_refused`: the batch door accepts it too.
8. `tests/status/test_review_claim_role_aware.py::test_validate_transition_still_requires_actor`.
9. (second class) `tests/status/test_transitions.py::TestLegalTransitions::test_legal_transition_accepted[in_review-approved-kwargs4]`: an approval carrying a structured review result is refused, `Transition to approved/done requires evidence (reviewer identity and approval reference)`.
10. (second class) `tests/status/test_emit_durability.py::test_two_concurrent_distinct_verdicts_are_both_durable`: neither verdict is recorded, for the same reason.

Structure-assuming: there are only two, not ten.

1. `tests/specify_cli/status/test_wp_state.py::TestInReviewPromotion::test_in_review_is_first_class_lane`: `isinstance(state, InReviewState)`.
2. `…::test_doing_alias_resolves_to_in_progress`: `state.__class__.__name__ == "InProgressState"`.

The second class is partly my binding's doing, and that is the point of it. I bound
`review-approved` to the one check of that name's kind in the state classes
(`_check_reviewer_approval`). On moves out of `in_review` the code applies other checks
(`_check_review_result`, `_check_in_review_approval`, `_check_review_result_consistency`).
A table that got this right would have to be keyed on the edge as well as on the guard
name: a table of state names in code.

What this run says (**inferred**): at the `validate_transition` boundary the incumbent's
tests assert behaviour. They found the five differences the direct comparison had shown, and
one it could not show (both sides guard the `in_review` exits, with different conditions).
They are capital. And the definition file is not yet a
complete statement of the incumbent's lifecycle: the file's own description says so ("apart
from the actor, workspace and reason checks … which this lifecycle does not declare"; "Core
also requires a structured review result on every move out of in_review, which no built-in
guard checks on its own"). A built-in guard name does not have one meaning in the code: the
condition depends on the edge.

## 5. The three questions the lead asked the record to answer

Asked during the run, against the Operator's sentence "Do not introduce further Mission Type
or step-name special cases."

**5.1 Does the patch add any new branch, table key or literal that names a Mission Type, a
step or a work-package state?**

- Mission Type ids: none.
- Step ids: none in code. One comment in `runtime_bridge_decision_mapping.py` names
  `implement`, `review` and `accept` to say what the bypassed function does.
- Work-package states, new references: two. `transition_pipeline.py`: `from_lane ==
  Lane.GENESIS` (to tell "this unit has no state yet"). `tasks_move_task.py`:
  `Lane.UNINITIALIZED` as a placeholder while the target's refusal is held. Both are the
  executor's own sentinels, not states of a lifecycle; they are still new sites keyed on a
  `Lane` member, and the enumeration counts them (835 → 837).
- A re-typed literal: `"planned"` in `status/bootstrap.py` moved from a call argument to a
  default (`_supplied.initial if _supplied is not None else "planned"`). Net zero.
- New branches of the form "if this Mission recorded a lifecycle … else the incumbent": six
  (`transition_pipeline`, `bootstrap`, `tasks_move_task`, `tasks_transition_core`,
  `runtime_bridge_decision_mapping`, `wp_state_for`). They name nothing, but each is a fork:
  two machines now live in the code where there was one.
- A new convention literal: the folder name `work-unit` (and `guards`, `assets` under it).
- Measurement mode only, off unless an environment variable is set: a table with five guard
  names as keys (`dependency-ready`, `implementation-ready`, `review-approved`, `review-ref`,
  `spec-kitty-pre-review`). Guard names, not states, steps or types.

**5.2 How many existing such sites did the adaptation touch, remove or route around, and how
many are left and still decide behaviour for the supplied lifecycle?**

- Removed: **0**.
- Edited so that they no longer decide alone: 3 (the seed target in `bootstrap.py`; the two
  "not started means `planned`" predicates).
- Routed around, left intact: the closed target check (`ensure_lane` over `LANES`); the whole
  state machine (`wp_state.py`, 78 strict sites, bypassed on the write path by a branch in
  `prepare_transition`); `_finalized_task_board_override_step` and its helpers
  (`runtime_bridge_decision_mapping.py`, 12 strict sites); the ownership gate and its role
  arms (`tasks_transition_core.py`, 37 strict sites in the file). The 11 touched files hold
  179 of the 835 strict sites; none was deleted.
- Left in place: all 835. For a supplied state every one of them evaluates to "not one of my
  lanes". Where that is the right answer the supplied lifecycle is unaffected; where it is
  not, behaviour is silently wrong. Observed deciding wrongly or refusing (4.3, **run**): the
  board (`tasks_status_cmd.py` 44 sites, `agent_utils/status.py` 55), acceptance (11 strict,
  19 wide), review (19), consolidation (22), `orchestrator_api` (15), `status/validate.py`
  (2), the rest of `runtime/next` (63, of which I bypassed 12), and the Events fold. I did
  not count how many of the 835 are reachable for a supplied-lifecycle Mission; the
  per-surface figures are file totals, an upper bound for each surface.

**5.3 Where it worked, did it work because the code read the definition, or because names
matched names the code already knows?**

| Scenario that passed | Why it passed |
|---|---|
| Research unit moves and refusals (states, edges, terminality, guards, guard config) | The code read the definition. The five state names match nothing in Core, and the checks are made by the new module |
| Retirement unit moves and refusals | The code read the definition; no code change between the two lifecycles |
| A unit's first state (`proposed`, `identified`) | The code read `initial` |
| Research and retirement step sequence through `next` | Both. B1 already reads step ids, order and blocking outputs from the definition. It also passed because none of the eight step ids is a key of `STEP_GUARDS`; renaming a step to `design` makes B1 demand `plan.md` (4.1) |
| That units could exist at all | **Names matched, by my hand.** Units are `tasks/WP0n-*.md` with ids `WP01`, `WP02`; a `spec.md` with an `FR-001`; a `tasks.md`; `requirement_refs`, `owned_files`, `authoritative_surface`, `execution_mode` in each unit's frontmatter. None of it is in the definitions. The definitions' own unit artefacts (`research/inquiries/*.md`) are not units to Core |
| The guards finding their files | Names matched by construction: the guard scripts look for `research/evidence/<unit id>.md`, and I named the files `WP01.md` because Core's unit ids must match its `WP` pattern |
| The control on the changed copy | Names matched. The incumbent path ran; the control's lifecycle file was never read. Its steps `implement` and `review` trigger unit iteration by name |
| Measurement mode (4.4) | Both. The table and guards were read from the file, but the mode works only for states whose names are keys of the code's `_STATE_MAP`, and guards are bound through a name table |
| `field-survey` | The declared requirement and a code-held requirement for the step id `design` coincide; the test cannot say which decided |

**5.4 What the adaptation made worse or less safe** (all on the changed copy; **run** unless marked)

- **A record written under the patch cannot be read by the unpatched build.** On B1,
  `agent tasks status` refuses with `The status log … cannot be read: Invalid event structure
  on line 7: 'proposed' is not a valid Lane`; `next` and `orchestrator-api mission-state` end
  in an uncaught `StoreError`. The released Events package refuses the same rows. Any
  consumer of the log that is not patched (the released CLI, the Orchestrator, SaaS
  ingestion) is in the same position. Not tested against the released RC9 instrument.
- **A guard that no longer fires:** the ownership gate (`Agent mismatch`) is skipped for
  every supplied state. Nothing replaces it: the definition's own performer constraint
  (`performer_must_differ_from_step`, gap G12) is outside the contract, so in the journey the
  same agent could have investigated and accepted its own line.
- **Gates that never fire, by not matching:** every check in `move-task` keyed on a lane
  (subtasks complete, implementation evidence, the pre-review gate, review independence, the
  review-claim rules, the verdict note on leaving `in_review`/`approved`, dependency
  readiness) is simply absent for a supplied state. A supplied lifecycle has exactly the
  guards it names and none of Core's.
- **The recorded lifecycle is not integrity-checked when read.** I edited the recorded
  `liability.lifecycle.yaml` in place (made `retained` non-terminal); the next `move-task`
  used the edited file without comment. This is B1's own behaviour for the step list too
  (4.1, **run**), so the patch inherits the gap and widens what it exposes: the edited file
  now decides which moves are legal. I found no read-side comparison against the recorded
  `sha256` (**read**, by grep for the digest's uses; not exhaustive).
- **Process-wide admission.** `Lane(value)` has no Mission in scope, so a state becomes
  admissible for every Mission in the process once any Mission's lifecycle has been read. A
  nine-lane Mission's log containing `proposed` would be typed without error in such a
  process. (**Inferred** from the code I wrote; not run.)
- **Pseudo-members are invisible to iteration.** `Lane('proposed')` is not in `list(Lane)`.
  Every summary built by iterating the enum omits it. That is why the board and the summary
  show zeros and report no error.
- **A released dependency is patched in memory.** The Events enums are altered for the whole
  process. Events' fold then runs on states it was never written for; I checked only that it
  returns the right current state for each unit in two journeys.
- **A refused finalize leaves events behind** (**run**, before row 2 was fixed): when the
  seed was refused, `WPCreated` and `TasksCompleted` rows stayed in the log and the next
  `finalize-tasks` refused as "execution has begun". The refusal path there is not atomic.
  The patch did not cause the mechanism; it made a refusal at that point possible.
- **The definition's digest changes.** With the patch a definition's digest covers
  `work-unit/`. From the same supplied directory B1 recorded `sha256: ff012247…` and the
  changed copy `10713bfb…` (**run**). Not run through any upgrade path.
- Stricter, not looser: a forced move cannot leave a terminal state or use an undeclared
  edge under the supplied path (the incumbent lets force do both).

## 6. Outcome against the exit criteria, exactly as written

| Clause | Finding |
|---|---|
| Confirms (a): "the research definition's work unit completes its own lifecycle through Core's machinery" | **Met for the move path**, with one forced step (Events patched in process) and one gate disabled. Not met for what follows the moves: the Mission "completes" with units open, and acceptance, review and consolidation refuse |
| Confirms (b): "touch points are local (≤ ~40 sites in ≤ ~10 modules)" | **Met as edits** (20 diff hunks in 11 files, in four of the enumeration's modules: `specify_cli/status`, `specify_cli/cli/commands`, `specify_cli/lanes`, `runtime/next`). **Not met as dependence**: 835 strict sites in 34 modules still key on the names, none removed |
| Confirms (c): "failing tests are mostly structure-assuming" | **Met literally, and badly posed.** As built, the change causes one failure (9,473 tests pass), and it is structure-assuming (an import-boundary rule); the tests do not reach the new path. In measurement mode, where they do reach a definition-driven table, 46 of 50 failures are guarantees and 2 are structure |
| Refutes (a): "hundreds of sites, or behaviour in CLI, lanes, review, consolidation, Events and status all keyed on them, so that the change does not converge within the budget" | **The premise is met** (hundreds; all six areas keyed). **The consequence is half met**: the move path converged in about 20 minutes of the budget; presentation, acceptance, review, consolidation, validation and the machine interface's summary did not, and were not attempted beyond observation |
| Refutes (b): "the loop itself (not just the table) encodes the software-development sequence" | **Met**, **run** on unmodified B1 (`mission_state: 'implement'` for a Mission with no such step), and **read** at source. My change routes around that function; it does not make the loop read anything about units |
| Inconclusive: "converges for states and moves but guards/actions remain code-bound, or the count sits between the two bounds" | States and moves converged. Guards: asset-backed guards are **not** code-bound; built-in guards are, and the pack's names for them do not map one-to-one onto the code's checks. Actions were not touched. The count is on both sides of the bounds, depending on which count |

**Verdict.** Read literally, the criteria do not exclude each other, and this run meets
clauses of all three outcomes at once:

- every "confirms" clause is met on a literal reading (the unit completes its lifecycle
  through Core's commands and store; 20 edits in 4 modules; the one test the change breaks is
  structure-assuming);
- the second "refutes" clause is met outright (the loop encodes the software sequence), and
  the first one's premise is met (hundreds of sites; CLI, lanes, review, consolidation,
  Events and status all keyed);
- the "inconclusive" clause is met in part (states and moves converge; built-in guards and
  all actions stay code-bound).

That is a flaw in the criteria as written, and I do not resolve it by choosing the reading I
prefer. **I report X-A as inconclusive, with the second "refutes" clause met**, for these
reasons. The hypothesis's first half ("can be supplied by a definition … tens of touch
points") is supported for the transition path. Its last clause ("run through the existing
`next`/move machinery") is supported for `move` and contradicted for `next`: the existing
`next` machinery for units is the software sequence, and what ran was the step list with unit
handling switched off. Calling this "confirms" would count a parallel path, with a patched
dependency and a disabled gate, as an adaptation. Calling it "refutes" would ignore that the
lifecycle seam itself is narrow and was crossed in 17 minutes.

## 7. The commission's test: "meaningful progress towards the intended architecture, rather than merely showing that the existing system can be modified"

**Concretely closer to the intended model in the copy:**

- One Mission-scoped lifecycle definition is recorded with the Mission (and covered by the
  definition's digest) and is what decides its units' moves. "The authored definition is what
  runs" holds for those moves.
- The state vocabulary of those units is the definition's. Five names, then five others, with
  no code change between them.
- A guard is declared by the definition and implemented by an asset the definition supplies;
  the executor evaluates it and holds no name for it. Declared condition and implementing
  capability are apart.
- The decision is Core's, made before anything is appended; the log records the outcome.

**Not closer, or further:**

- Core still infers semantics from identifiers everywhere it did (835 → 837 sites). The
  D8 sentence "it must not infer undertaking semantics from hard-coded Mission Type, step or
  state identifiers" is no nearer for the incumbent path; the experiment added a second path
  for which it holds on moves only.
- "Events records continuity, not legality … State names are open identifiers" was reached
  only by defeating the released package's check in memory. Events at 12.0.0 is the wall X-C
  found; Core cannot cross it by itself.
- "Coordination needs the whole definition": the record references no definition. A
  transition row carries no lifecycle id or digest (X-B's F-20); a reader needs the Mission
  directory to make sense of `proposed`.
- "Consuming projections … do not adjudicate transitions afresh": `agent status validate`
  still does, and fails the log.
- Progression, completion and actions were not touched. The Mission ends with units open.
- Review independence, which the incumbent enforces for its own lanes, is weaker for the
  supplied lifecycle than before the change (5.4).

**What it cost:** 12 files (11 edited, 1 new). The adaptation: 20 diff hunks in the 11
existing files (147 lines added, 6 removed) and the new module (265 lines). The measurement
mode: 2 more hunks in `wp_state.py` (95 lines). 507 lines added and 6 removed in all. Time: the first unit completed its lifecycle 17
minutes after the start, both journeys ran end to end at 27 minutes. Tests: section 4.4.
Disabled: one gate. Forced: Core's own `Lane` enum and two enums of a released dependency. Hand-made: the `work-unit/` folder
convention (the contract has no field binding a lifecycle to a Mission Type, gap G1), and
every file that makes a unit a "work package" to Core (5.3).

**What a real adaptation would still have to do that this did not:**

- Events: a released package whose durable paths accept open state names and a definition
  reference. Without it nothing here can be recorded by a build that is not patched.
- The type: replace the closed `Lane` with an open identifier through 58 importing files, 63
  constructor sites and 615 attribute references, or keep it and make every enum-iterating
  summary lifecycle-aware. The pseudo-member trick is not shippable.
- A lifecycle in scope: `wp_state_for(lane)` and `Lane(value)` take no Mission. 31 call sites
  need a lifecycle argument, or the state must carry its lifecycle.
- The loop: which step performs which move, when a step is finished, when the undertaking is
  complete (gaps G4, G5, G8). Until the contract carries them the executor has nothing to read.
- Units that are not work packages: identity, creation and required files come from the
  definition (gap G11), not from `tasks/WP*.md`, `spec.md` and requirement references.
- Presentation: the board, progress and summaries from the lifecycle's states.
- Acceptance, review, consolidation: what a terminal state means (gap G6) and what "nothing
  is merged" means for retirement.
- The machine interface: `orchestrator-api` summaries, `list-ready`, and a structured error
  where B1 now raises `StoreError`.
- Migration: existing logs are nine-lane logs with no lifecycle reference; recorded
  definitions made before the change have a different digest.
- Integrity of the recorded definition on every read, and what happens when it changes.
- The control: the pack's `work-package` lifecycle must first say everything the code does
  (4.4), or running the incumbent from its definition silently drops 23 tested refusals and
  breaks every review verdict.
- Tests for the supplied path. There are none.

## 8. Bias check, both ways

- *Sunk cost / status quo* ("it can be edited, so it can be evolved"): the journeys running
  is the tempting result. What ran is a fork gated on one condition. I counted the sites
  removed (zero) and listed what the fork skips. The quick convergence of the move path says
  the transition seam is narrow (`prepare_transition` is a real single door, and that is
  Saving Grace's and its predecessors' work); it does not say the executor is near D8.
- *Novelty* ("every site is proof it cannot"): 835 is a count of references, not of work.
  Most `Lane.X` references are in code a supplied lifecycle never reaches. I did not measure
  how many are reachable, so the count supports "dependence is wide" and does not by itself
  support "adaptation is infeasible".
- *Confirmation*: I wrote the measurement mode expecting structure-assuming failures and got
  guarantees. I report it as found. The ownership-gate collision (the incumbent insists on one
  owner; the research definition needs a second performer) was not looked for.
- *Recency*: the comparison with X-B was not made here; I read X-B's record for its
  questions only.

## 9. Residual uncertainty

- Reachability: how many of the 835 sites a supplied-lifecycle Mission can reach. Not measured.
- Topologies: every run was `single_branch`. Coordination-branch and lane-worktree Missions
  read the log from other surfaces (`coordination/`, `lanes/`); my store hook keys on the
  Mission directory it is given. Not run.
- Events' fold on foreign states: checked for final state in two journeys, not for its
  rollback precedence, claim slots or annotations.
- Concurrency, locking, recovery, doctor, upgrade, migration: not exercised.
- The second test run covers files that name a touched symbol, not the 3,647-file suite.
- A slip of mine: one baseline command passed an empty test id to pytest in the read-only
  `builds/b1-build` directory, which started that directory's whole suite for 100 seconds
  before its timeout. Bytecode and cache writes were off and `git status` there is clean
  afterwards; nothing in it was changed.
- The classification in 4.4(b) was made from test names and printed assertion lines for 44 of 50.
- Whether a read-side digest check exists somewhere I did not grep.
- The released RC9 instrument was not pointed at a patched record.
- Charter supplied nothing; the lifecycle came from pack files (the limit both X-A and X-B
  share, designs note of 21 December).

## 10. Follow-up (recommendations, mine; nothing here is a decision)

1. Treat the Events enum as the first dependency of any adaptation, on either option: no
   executor, incumbent or new, can durably record an open state name through released Events.
2. Before comparing options on the lifecycle, complete the control's definition: the pack's
   `work-package` lifecycle against the 46 tests in 4.4(b) is a ready-made conformance check
   for the definition itself, whichever executor runs it.
3. Count "touch points" as dependence that must be made definition-aware for a stated
   journey (create, move, present, accept, consolidate), not as edits. The journey scripts
   here give the first two.
4. For the Core triage session: the `step-name` probe (a step named `design` demands
   `plan.md`), `next` reporting `implement` for a Mission with no such step, the two bases for
   declared paths (`next` and `accept`), an in-place edit of the recorded definition taking
   effect with no check against its recorded digest, the non-atomic finalize refusal, and
   `create` reporting a `spec.md` it does not write. Evidence paths are in 4.1 and 5.4.

## 11. What I did not read or check

Wayfinder beyond the two sections named in the task; the Charter ADRs behind the gap list;
Orchestrator; pre-remediation `main` and RC9 source; `consolidation/`, `review/`,
`acceptance/` beyond the lines quoted; the tracer's independent count (by instruction).

## 12. Open Packs artefacts used

- `planning-analysis/procedures/spike-timebox-policy` (through the designs file): the form of
  this record. Useful; its "exit criteria fixed in advance" is what exposed the two badly
  posed criteria instead of letting them be reworded after the fact. It says nothing about
  what to do when a criterion cannot be evaluated as written.
- Profile `python-pedro` (built-in, role implementer; shown with `spec-kitty agent profile show
  python-pedro` in Wayfinder). Loaded late, at 21:46Z, after the work and not first as the
  common brief asks. Applied in substance: smallest change, tests as evidence, no
  architectural decision. Departed from in three ways, each a limit of this spike: no tests
  were written for the new path (the profile's test-first rule), `ruff` and `mypy` were not
  run on the patch, and the patch uses function-level imports and `Any` to stay small.

# X-E: reachability

Added 21 December 2026 after X-A was handed back. Everything above this heading is unchanged.
Design: `experiments/designs.md`, section "X-E" (question, method, what decides, five known
misreadings; fixed before the run). Budget 45 minutes by the container clock: start 22:39:00Z,
stop 22:59:45Z, 21 minutes used. Scripts and outputs: `x-e/`. All figures **run** unless marked.

## E.0 Outcome first

- **"Tens, not hundreds" (Advocate B's condition): not met, under every reading tried.** The
  union of the complete journeys on unmodified B1 reaches 286 state-keyed function-body
  sites; the lowest reading gives 223. The research journey on the changed copy alone
  reaches 187.
- **"Most" (Advocate A's condition): met, by a margin too small to lean on.** By the rule I
  fixed before the run (the site's statement executed): 286 of 525 state-keyed function-body
  sites, 54.5% (the threshold is 263). Line coverage cannot say whether a name inside an
  executed statement was evaluated, and the literal reading of its listing gave 223, so I
  spent five more minutes measuring evaluation itself (E.3a): **271 of 525, 51.6%,
  "most" by 8 sites**. One reading found in the data still reverses it: 29 of those sites
  are table bodies that every process runs at import; without them it is 242, 46.1%,
  **"neither"**. The reading fixed in advance and the direct measurement both say "most";
  nobody should treat a margin of 8 sites in 525 as a settled case.
- What is solid whichever reading is taken: on a complete delivery the incumbent evaluates a
  state name at about 270 places (242 if the import-time table bodies are left out), in
  about 190 statements, in 13 modules, with two files (`status/wp_state.py`,
  `cli/commands/agent/tasks_status_cmd.py`) holding 81 of them.

## E.1 Readings the design does not close (written before the run)

`x-e/misreadings-before-run.md` (22:40Z, before any journey ran) lists twelve. The ones that
turned out to matter:

- **R2.** Coverage lists a statement by its first line. A `Lane.X` on a continuation line is
  never listed. I fixed, before the run: a site is reached when the first line of its
  innermost enclosing statement executed. The literal alternative (the site's own line is in
  the executed list) under-counts and is given beside it.
- **R4** (the design's misreading 1, sharpened). A statement can run without evaluating the
  name (`and`/`or`, a conditional expression, a comprehension over nothing, a `match`
  pattern). I added a second bound: reached sites that are not behind any of those.
- **R5.** "Complete" journeys: J1 and J1L (create through accept and consolidate). The
  refusals and interruption journeys are in a second union, given beside.
- **R6.** The denominator is every state-keyed function-body site in `src/`, including code
  no delivery can reach (migration, upgrade, the orchestrator API's own handlers).
- **R12.** A result near a threshold is decided by the reading and by the journey set. It is.

One I did not foresee, found in the data:

- **R13.** 29 function-body sites are executed by every CLI process, `--version` included.
  They are the state classes' `allowed_targets()` bodies, called at import to build
  `ALLOWED_TRANSITIONS` (`status/transitions.py`, `_derive_allowed_transitions`). The design
  sets apart "tables and definitions executed at import"; these are tables executed at
  import that happen to sit in function bodies. As written they count. Without them the
  figure is 257.

## E.2 What ran

Coverage 7.18 (B1) and 7.13 (changed copy), subprocess measurement through a `.pth` file in
each virtualenv, one data file per CLI process, each process tagged with its command
(`x-e/skwrap.sh`). `HOME` was a fresh directory per journey. Unmodified B1 is a second
worktree of `e7ad884e` (`x-e/b1src`), never `builds/b1-build`. Journey scripts are copies of
`journeys/*.sh` with `lib.sh`, run with `JROOT_OVERRIDE=x-e/jroot`.

| Journey | Build | Commands | Outcome | Counts as complete |
|---|---|---|---|---|
| J1 software delivery (`j1-software-delivery.sh`) | B1 | 46 (4 non-zero exits; see E.7) | accept 0, consolidate 0, review 0, close 0 | yes |
| J1L lanes, no conflict (`J1L_CONFLICT=0`) | B1 | 49 | accept 0, consolidate 0 | yes |
| J1L lanes, conflict (default) | B1 | 49 | accept 0; consolidate refused on the conflict, aborted | no |
| J2 refusals and overrides | B1 | 55 (16 non-zero) | as scripted | no |
| J6 continuity and recovery | B1 | 54 (16 non-zero) | as scripted | no |
| Research, extended (`x-e/journey2.sh`) | changed copy | about 41 | units complete their lifecycle; `status validate` 1, `accept` 1, `consolidate --dry-run` 1, `agent action review` 1, `review` 1; board, `orchestrator-api mission-state` and `list-ready` 0 | secondary |

All five B1 journeys the task listed ran, plus the no-conflict form of J1L, which is the one
that reaches consolidation.

The site list: `x-e/sites-b1.json` and `sites-xa.json`, one row per decision-position site
with file, line, statement line, kind, level and enclosing function
(`tools/enumerate_keys.py --sites`; the old output is reproduced byte for byte). Of the 835
strict sites on B1: state-keyed 724 (525 in function bodies, 184 at module level, 15 at class
level), step-keyed 97 (30, 66, 1), Mission-Type-keyed 14 (2, 12, 0).

## E.3 Figures, unmodified B1

Function-body sites reached / function-body sites total.

| Journey | State | Step | Mission Type | All strict | State, literal line (R2) | State, not short-circuitable (R4) |
|---|---|---|---|---|---|---|
| J1 | 272 / 525 | 7 / 30 | 1 / 2 | 280 / 557 | 210 | 214 |
| J1L, no conflict | 255 / 525 | 7 / 30 | 1 / 2 | 263 / 557 | 192 | 201 |
| **Union of the complete journeys (J1 + J1L no conflict)** | **286 / 525** | 9 / 30 | 1 / 2 | 296 / 557 | 223 | 223 |
| J1L, conflict | 248 / 525 | 7 / 30 | 1 / 2 | 256 / 557 | 186 | 198 |
| J2 refusals | 265 / 525 | 5 / 30 | 1 / 2 | 271 / 557 | 202 | 209 |
| J6 interruption | 149 / 525 | 9 / 30 | 1 / 2 | 159 / 557 | 104 | 128 |
| Union of all five B1 journeys and the conflict form | 317 / 525 | 9 / 30 | 1 / 2 | 327 / 557 | 251 | 246 |

Beside the deciding figure (286), for the readings in E.1:

| Reading | State sites reached by the complete union | Share | Case |
|---|---|---|---|
| As written, with the statement rule fixed before the run (R2) | 286 / 525 | 54.5% | most |
| The same without the 29 sites every process executes at import (R13) | 257 / 525 (or 257 / 496 with them out of both) | 49.0% (51.8%) | neither (most) |
| Literal: the site's own line listed as executed | 223 / 525 | 42.5% | neither |
| Not behind `and`/`or`, a conditional expression, a comprehension, a lambda, a `match` pattern (R4) | 223 / 525 | 42.5% | neither |
| Denominator limited to files in which a site was reached (R6) | 286 / 390 | 73.3% | most |
| Denominator limited to files with any executed line (R6) | 286 / 457 | 62.6% | most |
| Wide set added: the ambiguous words `planned`, `approved`, `done`, `blocked` (R1) | 302 / 574 | 52.6% | most |
| Distinct statements holding the 286 sites (R9) | 186 | | |
| All strict sites of any kind, function-body, out of X-A's 835 (R7) | 296 / 835 | 35.4% | |
| The same with import-time sites whose line executed added (R7) | 563 / 835 | 67.4% | |

### E.3a Evaluation measured directly (an addition to the method; not in the design)

Because the case turned on whether an executed statement evaluated the name, I rewrote the
scratch B1 worktree so that each `Lane.<MEMBER>` expression records its own evaluation
(`x-e/instrument.py`: `Lane.X` becomes `xe__hit("<file>:<line>:<name>", Lane.X)`, which
returns the same object; 615 expressions in 71 files; `match` patterns left alone), and ran
J1 and J1L (no conflict) again. Both completed with the same exit codes as before. The
worktree was restored afterwards (`git checkout -- src`).

| | Sites |
|---|---|
| State-keyed function-body sites | 525 = 509 `Lane.X` + 16 string literals |
| `Lane.X`: statement executed (line coverage) | 279 |
| `Lane.X`: expression evaluated (instrumented) | **264** |
| Statement executed, name never evaluated | 17 |
| Evaluated, statement not listed by coverage | 2 |
| String literals (not instrumented): statement executed, and own line listed | 7, 7 |
| **Evaluated `Lane.X` plus the literals** | **271 / 525, 51.6%** |
| Of the 264, evaluated by every command (import-time table bodies, R13) | 29 |
| The same figure without those 29 | 242 / 525, 46.1% |
| Module- and class-level `Lane.X` sites evaluated (apart) | 105 of 106 |

So the statement rule over-counted by 15, and the literal reading of the coverage listing
under-counted by 48. Evaluated `Lane.X` by module: `cli/commands` 140, `status` 82,
`runtime/next` 14, `lanes` 7, `coordination` 6, `core` 5, and 10 in seven others
(`x-e/results-hits.txt`). This measurement was made for the complete union only.

Module- and class-level sites (apart, in neither figure): 199 state-keyed, 67 step-keyed, 12
Mission-Type-keyed; 278 in all. The lines of 267 of them execute in the complete union,
because importing the package executes them. That is what a table is; it says nothing about
a journey.

State-keyed function-body sites reached by the complete union, by module (reached / total):
`specify_cli/cli/commands` 154 / 210, `specify_cli/status` 82 / 129, `runtime/next` 19 / 26,
`specify_cli/lanes` 7 / 21, `specify_cli/coordination` 6 / 13, `specify_cli/core` 5 / 7,
`specify_cli/consolidation` 4 / 10, `specify_cli/migration` 3 / 14, `specify_cli/tasks` 2 / 4,
`mission_runtime/resolution.py` 1 / 10, `specify_cli/review` 1 / 3, `specify_cli/acceptance`
1 / 2, `mission_runtime/claim_commit.py` 1 / 1. Not reached at all: `specify_cli/agent_utils`
0 / 55, `specify_cli/orchestrator_api` 0 / 14, `specify_cli/missions`, `workspace`,
`decisions`, `upgrade` (0 / 6 together). Step-keyed: 9 / 30. Mission-Type-keyed: 1 / 2.

By command (a site counts under each command that executed it): `agent tasks move-task` 138,
`agent tasks status` 80, `agent action implement` 76, `agent mission consolidate` 68,
`agent action review` 67, `next` 59, `accept` 48, `agent mission finalize-tasks` 48,
`agent tasks mark-status` 38, `agent status lifecycle` 35, `review` 32, and 29 for every other
command (the import-time 29 of R13).

The ten files with the most reached state-keyed sites (reached / in the file):

| Reached | File |
|---|---|
| 45 / 64 | `specify_cli/status/wp_state.py` |
| 36 / 44 | `specify_cli/cli/commands/agent/tasks_status_cmd.py` |
| 21 / 23 | `specify_cli/cli/commands/agent/tasks_move_task.py` |
| 19 / 21 | `specify_cli/cli/commands/agent/workflow_executor.py` |
| 18 / 20 | `specify_cli/cli/commands/agent/tasks_move_task_executor.py` |
| 17 / 24 | `specify_cli/cli/commands/agent/tasks_move_task_hops.py` |
| 15 / 23 | `specify_cli/cli/commands/agent/tasks_transition_core.py` |
| 14 / 26 | `specify_cli/status/work_package_lifecycle.py` |
| 10 / 14 | `specify_cli/status/review_roles.py` |
| 7 / 8 | `runtime/next/runtime_bridge_decision_mapping.py` |

## E.4 Journey 2: the research journey on the changed copy (secondary)

**187 of 527** state-keyed function-body sites reached (the changed copy has two more sites
than B1; both are reached). Sites are matched to B1's by file, enclosing function, kind, name
and ordinal, not by line.

Of the 272 sites J1 reaches, journey 2 reaches 176 and does not reach 96. It reaches 9 that
J1 does not. So a Mission whose states share no name with the nine lanes still executes
about two thirds of the places where a delivery asks about a lane, and at each of them the
answer is "not this lane".

The 96, by the J1 command that executed them (a site under each such command; exclusive
counts in brackets):

| J1 command | Sites journey 2 missed | What journey 2 did with that command |
|---|---|---|
| `agent action implement` | 26 (20 only here) | Never ran it: the definition has no such step, and nothing claims a unit |
| `agent action review` | 21 (15) | Ran it; refused: `WP01 is in lane 'accepted', not 'for_review'` |
| `agent mission consolidate` | 21 (7, and 6 shared with `accept`) | Ran `consolidate --dry-run`; refused: `ACCEPTANCE_NOT_RECORDED` |
| `next` | 19 (19) | Ran it; the lane-to-step function is routed around by the patch (X-A row 8) |
| `agent tasks move-task` | 19 (13) | Ran it; the supplied path skips the hop logic and the lane-keyed gates |
| `accept` | 9 | Ran it; exit 1, `expected 'approved' or 'done'` |
| `agent tasks status` | 5 (4) | Ran it; exit 0, columns empty |
| `agent tasks mark-status`, `agent mission finalize-tasks` | 2 each | Not run; ran |

By file, the 96 are mostly `status/wp_state.py` 16, `cli/commands/agent/workflow_executor.py`
16, `status/work_package_lifecycle.py` 10, `runtime/next/runtime_bridge_decision_mapping.py` 6,
`status/review_roles.py` 5 (`x-e/results-j2-vs-j1.txt`).

## E.5 Twenty reached state-keyed sites, by a seeded draw

Seed 20261221 over the 286 (`x-e/sample-20.txt`). What each does with the name. Description,
not an estimate of size.

| # | Site (B1) | What it does with the name |
|---|---|---|
| 1 | `mission_finalize_planning_pin.py:133` `_execution_has_begun` | Default for a unit with no state (`GENESIS`), then compares to `PLANNED` to decide "has execution begun" |
| 2 | `tasks_move_task.py:561` `_mt_guard_planned_boundary_lanes` | Compares source and target to `PLANNED` to route a guard |
| 3 | `status/work_package_lifecycle.py:409` `start_implementation_status` | Writes: names `IN_PROGRESS` as the target of the transition it emits |
| 4 | `tasks_mark_status.py:117` `_requested_subtask_value` | Maps the input word `done` to a value (subtask status, reusing the lane type) |
| 5 | `tasks_status_cmd.py:708` `_st_render_board` | Display: indexes the per-lane table for the "For Review" column count |
| 6 | `tasks_status_cmd.py:709` `_st_render_board` | Display: the "Approved" column count |
| 7 | `tasks_move_task_executor.py:589` `_mt_emit_runtime_state` | Compares target to `PLANNED` to decide whether ownership is handed back |
| 8 | `tasks_dependency_graph.py:80` `_refresh_route` | Membership in (`APPROVED`, `DONE`) to route: is a dependency satisfied |
| 9 | `tasks_status_cmd.py:511` `_st_load_work_packages` | Default for an unseeded unit, for display |
| 10 | `tasks_status_view.py:212` `build_status_view` | Display: reads the per-lane table to count "in progress" as claimed plus in progress |
| 11 | `status/wp_state.py:483` `InProgressState.allowed_targets` | The edge table itself (a set literal); executed by every process at import |
| 12 | `status/wp_state.py:559` `InReviewState.allowed_targets` | The edge table itself; executed by every process at import |
| 13 | `tasks_status_cmd.py:690` `_st_render_board` | Display: builds the fixed column list |
| 14 | `tasks_move_task.py:2147` `_mt_approval_facts` | Membership in (`APPROVED`, `DONE`) to route: only approvals collect approval facts |
| 15 | `tasks_move_task_gates.py:1646` `_mt_run_transition_gates` | Compares target to `FOR_REVIEW` to decide whether the review gates run |
| 16 | `status/wp_state.py:529` `ForReviewState.lane` | Returns the class's own name (identity of a state object) |
| 17 | `status/transition_pipeline.py:155` `_infer_review_gates` | Compares the edge to `IN_PROGRESS → FOR_REVIEW` to decide whether to infer the hand-off evidence |
| 18 | `runtime/next/discovery.py:126` `_wp_lanes_from_states` | Default for an unseeded unit while typing the snapshot |
| 19 | `migration/backfill_runtime_state.py:642` `_claim_anchors` | Compares an event's target to `CLAIMED` to find when a unit was claimed (reads history) |
| 20 | `status/wp_state.py:496` `InProgressState.guard_for` | Compares target to `FOR_REVIEW` to select the guard |

In this draw: 9 compare to route or gate (one of them over recorded history), 4 are display,
2 are defaults for a unit with no state, 2 are the edge table, and one each writes a target,
maps an input word, and returns a state object's own name. One draw of twenty; the
proportions are not an estimate for the 286.

## E.6 Against the design's three cases, exactly as written

- *"Tens, not hundreds"* (fewer than 100 state-keyed function-body sites reached by the union
  of the complete journeys run): **not met.** 286 by line coverage, 271 by direct
  measurement. No reading tried gives fewer than 223.
- *"Most"* (more than half of all state-keyed function-body sites reached by that union):
  **met**: 286 of 525 (54.5%) under the reading fixed before the run, 271 of 525 (51.6%) when
  evaluation is measured directly. **Not robust**: the margin is 8 sites, and 29 of the 271
  are table bodies every process runs at import.
- *Neither:* the case under R13 (242 by direct measurement, 257 by line coverage), and under
  the literal reading of the coverage listing (223), which E.3a shows under-counts. The
  design's wording did not choose between "the line is listed" and "the statement ran";
  that is a fourth criterion that needed a reading, caught before the run this time, and it
  would have decided the case had the direct measurement not been made.

Against the design's own five cautions: (1) upper bound: line coverage gave 223 to 286, and
direct measurement 271 evaluations, which still says nothing about whether the comparison
decided anything; (2)
the union is a lower bound on parity: the wider union of all B1 journeys run is 317; (3)
sites are not work: in E.5, six of a draw of twenty are display or a default; (4) the
thresholds are the lead's: the advocates' own base was "the 835", against which the
function-body figure is 296 (35%); (5) both conditions cannot be met here.

A limit the design's deciding sentence carries (**inferred**): "has to be understood
wherever a complete path asks about a state" treats every reached site as one a supplied
lifecycle must be understood at. Journey 2 shows a supplied lifecycle does reach about two
thirds of them (176 of 272) and is answered "not this lane" at each. Whether that answer is
right or wrong at each site is what would size the work, and X-E does not measure it.

## E.7 What I did not check

- That every CLI process wrote coverage: on B1, `combine` removed the per-process files, so
  the count against the transcript was not made. Journey 2 has 45 data files for about 41
  invocations (child processes, and possibly one from a first start of the journey that I
  killed and restarted to add command tags; the same restart applies to J1, where one
  untagged leftover process is excluded by the analysis).
- Expression-level evaluation was measured for the complete union only (E.3a), not for the
  other B1 journeys or for journey 2, whose figures remain line-coverage figures by the
  statement rule and so over-count by a few percent.
- Coordination topologies, upgrade, concurrency (the design excludes them).
- J1's two `agent action implement` calls exit 1 in the B1-adapted script and the journey
  still completes; I took the journeys delegate's script as given and did not look into it.
