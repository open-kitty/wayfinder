---
okf_version: "0.2"
title: "Operation Clockwork: Core and the Orchestrator as they are, with execution traces"
description: "Core at rc9, main and the Saving Grace lane, and the Orchestrator, read from source: Mission Type handling, the work-package lifecycle, survivors and traces. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, core, orchestrator, mission-type, lifecycle, evidence]
related:
  - research/operation-clockwork-2026-12
  - research/operation-clockwork-2026-12/implementation-archaeology
  - research/operation-clockwork-2026-12/original-commission
---

# Operation Clockwork: Core and the Orchestrator as they are, with execution traces

*Research evidence, 20 December 2026. This is evidence about existing
software. It is not intended architecture and not a decision. Every
finding was read from source at the pinned commits below. Nothing from
the examined checkouts was installed, imported or run. Part of
[Operation Clockwork](./README.md). The assessment that uses this
evidence is on [the archaeology page](./implementation-archaeology.md).*

## How to read this page

**Pinned revisions.**

| Repository | State | Commit | Commit date |
|---|---|---|---|
| Core, `open-kitty/spec-kitty` | **rc9**: tag `v4.0.0rc9`, the released CLI | `5876f31f3ab1673f5182929af76f9cb31aa7e864` | 2026-12-16 |
| Core | **main** | `0a610f50efd39932ee4ed68ebb7310f99f021088` | 2026-12-20 |
| Core | **lane**: Saving Grace implementation lane, branch `kitty/mission-core-consumes-only-01MA3P9W-lane-a` | `059b20c3392b4ce73d38b8a5f3b52324fd5b1850` | 2026-12-20 |
| Core | planning branch: Saving Grace spec, plan, research and status | `4a6dea3755d5fa456c2dd823bf5fbcc1f51232df` | 2026-12-20 |
| The Orchestrator, `open-kitty/spec-kitty-orchestrator` | — | `55df93b12bb8afea93ad1729681b8646685915eb` | 2026-12-18 |

**Saving Grace** is the Core Mission `core-consumes-only-01MA3P9W`
("Core consumes only"). It removes Core's local governance engine so
that Core consumes governance from the Charter service. The lane is in
flight and unmerged, and its tip moves. This page reads it at the
commit above.

The lane is not based on main. Its `meta.json` records
`mission_base_sha` `bd614669` **[Verified]**, a commit that is not main
and is not in the examined repository. A diff from main to the lane
therefore mixes Saving Grace's work with main's later changes, which
show up as "reverted" by their absence. For example,
`src/specify_cli/tracker/` is present at rc9 and at the lane and absent
at main **[Verified]**. rc9 → lane is the clean comparison; main → lane
figures are given only where a report gives them.

**Labels.**

| Label | Means |
|---|---|
| **[Observed]** | A delegate of the research squad read it in source at a pinned commit, and cites it. |
| **[Verified]** | Observed, and also re-read at the pinned checkout by the coordinating session. |
| **[Interpretation]** | A delegate's reading of what it observed. |
| **[Hypothesis]** | Plausible, not established. Nothing was run. |
| **[Reused]** | Taken from an earlier investigation, with the revision that investigation read. |
| **[Reproduced]** | Run once by the coordinating session with the released RC9 in a scratch project. Used only in [the reproduction section](#reproduction-with-the-released-rc9). |
| **[Relayed]** | Received by message from the dispatcher. |
| **[Direction]** | A statement of Wayfinder's, quoted with its standing. Used only where a report sets evidence against Wayfinder's vocabulary. |

A label at the head of a row, list or paragraph applies to every
statement in it unless another label appears.

**Citations.** Core is cited as `state:path::symbol`, with state = rc9,
main or lane, the path from the repository root, and a class, function
or short quoted string as the symbol. Example:
`main:src/specify_cli/status/models.py::Lane`. Line numbers are a
convenience and belong to the named state. One citation stands for
several states only where the report found the file's diff empty
between them; the page says so. The Orchestrator is cited as
`orch:path::symbol`, with the path under `src/spec_kitty_orchestrator/`
at `55df93b1`. Other repositories are cited by repository, commit and
path.

**Sources.** Four read-only delegate reports: Mission Type loading and
interpretation; the work-package lifecycle; the three states of Core;
the Orchestrator. Two disclosed exceptions to "nothing was run": one
delegate ran the released CLI's read-only
`spec-kitty orchestrator-api contract-version` once; another ran a
text classifier of its own over source files as text, then corrected
its output by hand. Neither ran code from the examined checkouts.

## The three states of Core

### Size of the change

**[Observed]** `git diff --shortstat` and `--dirstat` between the
pinned commits, over `src`, `packs`, `contracts` and `pyproject.toml`.

| Pair | Files | Insertions | Deletions | Largest shares of changed lines |
|---|---|---|---|---|
| rc9 → main | 136 | 1,554 | 4,256 | `specify_cli/tracker/` 44.8 %, `specify_cli/` 10.1 %, `specify_cli/core/` 9.6 % |
| main → lane | 795 | 6,138 | 152,821 | `charter/activation/` 19.7 %, `specify_cli/` 16.8 %, `charter/offering/` 7.8 % |
| rc9 → lane, `src`, `packs`, `contracts`, `pyproject.toml` | 812 | 3,844 | 153,229 | — |
| rc9 → lane, the same with `scripts`, `hatch_build.py`, `Makefile` | 851: 494 deleted, 228 modified, 118 renamed, 11 added | 4,750 | 156,750 | — |

**By package.** Python lines, physical (docstrings and blank lines
included). **[Observed]** unless marked.

| Package | rc9 | main | lane | Change |
|---|---|---|---|---|
| `src/charter/` | 77,678 **[Verified]** (97,083 all files) | 77,154 | absent **[Verified]** | Removed at the lane |
| `src/glossary/` | 6,383 | 6,383 | absent | Removed at the lane |
| `src/kernel/` | 9,398 | 9,977 | 8,186 | Governance-only primitives leave; utilities stay or arrive |
| `src/mission_runtime/` | 8,292 | 8,292 | 8,292 | Unchanged |
| `src/runtime/` | 17,074 | 17,521 | 13,133 | main adds `next/mission_definition.py`; the lane cuts `runtime/next` |
| `src/specify_cli/` | 395,882 | 392,787 | 344,876 | — |
| `src/specify_cli/cli` | 108,945 | 108,585 | 88,167 | The `charter` group shrinks to a 98-line `charter context` |
| `src/specify_cli/upgrade` | 16,837 | 16,638 | 10,907 | 19 migration modules deleted rc9 → lane |
| `src/specify_cli/invocation` | 4,809 | 4,814 | 2,722 | Routing and governance loading removed from Ops |
| `src/specify_cli/tracker/` + `cli/commands/tracker.py` | 2,604 + 441 | absent **[Verified]** | 2,604 + 441, equal to rc9 **[Verified]** (present) | Retired on main only |
| `src/specify_cli/assets` | absent | absent | 30 py / 11,245 all files | Added: skills, templates and a schema moved out of `charter/offering` |
| `src/specify_cli/core` | 14,855 | 14,875 | 15,038 | main adds `governance_provider.py` (248 lines; 252 at the lane) |

**`runtime/next`.** rc9 → lane: 24 files, +683/−4,772 **[Observed]**.
main → lane: the Orchestrator report gives 24 files, +280/−4,816; the
Mission Type report gives +428/−4,816 for the same pair. A re-run of
`git diff --shortstat` by this page's writer gave +280/−4,816.

**Two measures of the charter deletion.** The three-states report
counts `src/charter/` at rc9 as 77,678 Python lines and 97,083 lines
over all files. The lifecycle report gives the lane's deletion of
`charter/` as 423 files and 96,561 deleted lines (from a diff).

### What the lane deletes

**[Observed]** At the lane, absent:

- `src/charter/` in full, and `src/glossary/`;
- the governance ring in `src/specify_cli/`: `charter_runtime`,
  `charter_packs`, `charter_pack_synthesizer`, `mission_step_contracts`,
  `calibration`, `drg_writers`, `provisioning`, `charter_activate.py`;
- `hatch_build.py`, `scripts/sync_packs.py` and
  `packs/built-in.source.yaml`, so the wheel has no build hook and no
  built-in pack pin;
- in `runtime/next`: the composition path through
  `StepContractExecutor`, `_STATE_ALIASES`, audit steps, RACI
  (`_internal_runtime/raci.py`, −277) and input-keyed decisions;
- the CLI groups `profiles`, `glossary` and `doctor mission-type`,
  and the `agent profile` alias;
- `orchestrator-api answer-decision`, and `next --answer` and
  `--decision-id`.

`rg "^\s*(from|import) (charter|glossary)\b"` over `lane:src` finds
nothing **[Observed]**.

### What stays untouched

- **[Observed]** `src/mission_runtime/`: no source change rc9 → lane.
- **[Observed]** The packages `status`, `lanes`, `coordination`,
  `consolidation`, `workspace` and `mission_runtime`: main → lane, 3
  files, +7/−119. Of that, `lanes/lane_packs.py` is −93 and
  `status/_unsafe.py` changes a comment. **[Verified]** rc9 → lane for
  the same packages: 9 files, +76/−132.
- **[Verified]** This does not include the "next" loop.
  `src/runtime/next` changes by +455/−8 from rc9 to main and by
  +683/−4,772 from rc9 to the lane (24 files), and its planner
  (`src/runtime/next/_internal_runtime/planner.py`) goes from 500
  lines at rc9 and main to 157 at the lane. The opposed review found
  this; the first draft of the assessment had called execution "almost
  untouched".
- **[Verified]** `git diff` is empty between rc9, main and the lane for
  `src/specify_cli/status/wp_state.py`, `transitions.py` and
  `transition_pipeline.py`. **[Observed]** The lifecycle report lists
  further files with an empty diff across the three states (see
  [The lifecycle representations](#the-lifecycle-representations)).
- **[Observed]** `contracts/`: 5 JSON fixtures, unchanged.

### Progress at the lane tip

**[Observed]** Saving Grace status at planning `4a6dea37`
(`status.json` materialised 2026-12-19T23:26; last event a WP05
subtask annotation at 2026-12-20T13:23:20). Summary: approved 4,
in_progress 1, planned 6, `done: 0`. The lane's head commit is
"test(WP05): create refuses an unsupplied Mission Type with its stable
code at the CLI".

| Intended by the Saving Grace specification | Observed at the lane tip | WP and lane |
|---|---|---|
| FR-001 delete `src/charter`, its ring and the build hook | All absent | Done; WP01 approved |
| FR-018 move Core-owned assets and utilities | `specify_cli/assets/` (114 renames from `charter/offering`); `kernel/encoding_recovery.py`, `kernel/mission_type_key.py`, `runtime/invocation_context.py` | Done |
| FR-012 thin `charter context` | `lane:src/specify_cli/cli/commands/charter.py::context` | Done |
| FR-006, FR-019 retire migrations | 19 modules deleted under `upgrade/` | Done; WP04 approved |
| FR-015 dispatch records the Op, profile "as stated, unverified" | Present: `lane:src/specify_cli/invocation/executor.py::ProfileInvocationExecutor.invoke` sets `profile_verified=False if profile_hint else None` | Present, though listed under WP08 (planned) |
| FR-017 governed seam on create, next, implement, review | Present in part. `next` consults only when `--result` is passed | WP08 planned |
| FR-004, FR-005 `mission-type add`, archive reader | No `add` verb; supply means placing a directory under `.kittify/mission-types/<id>/` | Not yet; WP06 planned |
| FR-013, FR-014 closed-world definitions, declared capabilities | 9 `"software-dev"` literals remain in `src/runtime` + `src/specify_cli/runtime`; no refusal of `work_package_lifecycle` found | Not yet; WP07 planned |
| FR-008 to FR-010 upgrade notice, in-flight stop and salvage | No match in `lane:src/specify_cli` | Not yet; WP10 planned |
| FR-011 Core-owned command shells | Not examined in depth | Not yet; WP09 planned |
| FR-020 thin `agent profile show` | The command is deleted with no replacement | Not yet |

## How a Mission Type is loaded, interpreted and bound to a Mission

### rc9: three definition surfaces, found by a tier walk

**[Observed]** Each built-in type has three parallel definition
surfaces, each with its own reader.

| Surface | Location | Reader | Carries |
|---|---|---|---|
| Runtime step graph | pack `missions/<type>/mission-runtime.yaml`, else `mission.yaml` | `rc9:src/runtime/next/runtime_bridge_io.py::_runtime_template_key` → `_resolve_runtime_template_in_root` → `load_mission_template_file` | `mission.key`, `steps[]` (id, title, `depends_on`, `prompt_template`, `agent-profile`, `contract_ref`) |
| Type descriptor and governance profile | pack `missions/mission_types/<id>.yaml`, `missions/<type>/governance-profile.yaml`, `mission-steps/<type>/<step>/step.yaml`, `actions/*/index.yaml` | `rc9:src/charter/activation/mission_type_profiles.py::resolve_mission_type_context` (line 644), `MissionTypeProfileRepository` | `action_sequence`, governance selections, `template_set` |
| Legacy configuration | `src/specify_cli/missions/<type>/mission.yaml` in the package | `rc9:src/specify_cli/mission.py::Mission`, `get_mission_by_name` | phases, artifacts, commands and prompts, validation checks |

- **[Observed]** The built-in pack is not tracked in Core. rc9 and main
  pin it in `packs/built-in.source.yaml` to open-packs
  `a79c36318b7a506ca2ab26d74705c5e3e406004f` (identical line in both).
  The delegate read the tree shipped in the released rc9 wheel.
  **[Interpretation]** The wheel tree equals the pin, because
  `rc9:hatch_build.py` builds and verifies it; the digest was not
  recomputed.
- **[Observed]** Tier order for the step graph: explicit, env,
  `.kittify/overrides/missions`, `.kittify/missions`, org roots,
  project-config packs, then built-in before user-global for
  `software-dev` and user-global before built-in for every other type
  (`rc9:src/runtime/next/runtime_bridge_io.py::_runtime_template_key`
  line 676; main line 677).
- **[Observed]** With no tier match, the bare key is returned and
  `start_mission_run` calls `load_mission_template(template_key)`
  (`rc9:src/runtime/next/_internal_runtime/engine.py::start_mission_run`
  line 215).
- **[Observed]** A custom type can come from `.kittify/missions/<key>/`,
  validated by
  `rc9:src/specify_cli/mission_loader/validator.py::validate_custom_mission`,
  which rejects the four built-in keys (`RESERVED_BUILTIN_KEYS`,
  `rc9:src/runtime/next/_internal_runtime/discovery.py`).
- **[Observed]** A running Mission's type key is `meta.json`
  `mission_type`, read by `rc9:src/specify_cli/mission.py::get_mission_type`,
  which returns `""` and never defaults.

### rc9 and main: a workflow a Mission can select

This mechanism was not traced by the source reports. The opposed review
found it, and the coordinating session re-read it for what follows and
no further.

- **[Verified]** Where a Mission's `meta.json` carries `workflow_id`,
  `src/runtime/next/runtime_bridge_io.py::_workflow_runtime_template`
  loads a workflow with
  `src/runtime/next/_internal_runtime/workflow_registry.py::get_workflow`
  and composes it onto the step template with
  `src/runtime/next/_internal_runtime/planner.py::compose_template_with_workflow`.
  At rc9 and main.
- **[Verified]** The registry looks first in the project, at
  `.kittify/overrides/workflows/<workflow_id>.workflow.yaml`, and then
  at built-ins. The built-in
  `rc9:src/charter/offering/workflows/software-dev-default.workflow.yaml`
  declares `initial: specify` and a `next` list per action.
- **[Observed]**, the opposed reviewer's: no writer of `workflow_id` at
  Mission creation was found, so the selection is set by hand; a
  command to import workflows exists
  (`src/specify_cli/cli/commands/workflow.py`).
- **[Verified]** At the lane, `_workflow_runtime_template`,
  `get_workflow` and `compose_template_with_workflow` are absent from
  `src/runtime/next`. The registry module and the `workflow` command
  file remain; the registry's docstring says "Core ships no workflow".
  Whether an imported workflow has any effect at the lane was not
  traced.

### main: an opt-in recorded definition

- **[Verified]** `src/runtime/next/mission_definition.py` exists at main
  and the lane, not at rc9. **[Observed]** 370 lines at main. Its
  docstring: "Core does not own Mission Type definitions …
  `load_mission_definition` reads exactly one such directory. It does no
  discovery, no layering, no selection and no activation". Format:
  `<id>.mission-type.yaml` with `steps/…prompt.md`, supplied under
  `.kittify/mission-types`.
- **[Observed]** Creation consults it:
  `definition = supplied_definition(governance_root, mission or "software-dev")`;
  without one, the rc9 path is used
  (`main:src/specify_cli/core/mission_creation.py` lines 666–677).
- **[Observed]** `next` calls `_frozen_definition_template` first and
  falls back to `_runtime_template_key` only on `None`
  (`main:src/runtime/next/runtime_bridge_io.py` lines 776–781, 819–835,
  847–852).
- **[Interpretation]** Without a `.kittify/mission-types/<id>/`
  directory a Mission loads exactly as on rc9. No writer of that
  directory was found in `main:src`.

### lane: the recorded definition only

- **[Observed]** Deleted: `src/charter/` including
  `offering/missions/*`, `_internal_runtime/discovery.py`, and
  `mission_loader/{validator,registry,contract_synthesis}.py`.
- **[Observed]** Creation calls
  `_require_supplied_definition(governance_root, mission or "software-dev")`
  (`lane:src/specify_cli/core/mission_creation.py` line 692). In a
  governed project it always refuses, through `require_provider_input`:
  "Core does not yet obtain inputs from a provider, so a governed
  project gets none"
  (`lane:src/specify_cli/core/governance_provider.py::require_provider_input`).
  In an ungoverned project it reads `.kittify/mission-types/<type>/`, or
  refuses with "no Mission Type is defined by default. Nothing was
  written."
- **[Observed]** Running: `_recorded_run_template` raises
  `MissionDefinitionNotFoundError` when `kitty-specs/<m>/mission-type/`
  is absent (`lane:src/runtime/next/runtime_bridge_io.py` lines
  503–514). `get_mission_by_name` always refuses
  (`lane:src/specify_cli/mission.py` lines 417–431).
- **[Observed]** `lane:packs/README.md` still describes
  `built-in.source.yaml` as tracked and shipped in the wheel. The file
  is deleted.
- Intended by the Saving Grace specification (in flight, not a
  Wayfinder decision): "Core bundles no definition and has no default
  source" (planning `spec.md` line 59); "An ungoverned user obtains a
  Mission Type definition from a published Open Packs artefact by hand.
  Core does not fetch it." (line 305).

### What the code acts on

**[Observed]** The planner is mission-agnostic in all three states. It
checks, in order: blocked reason, template drift, pending decisions,
then the first step in template order that is not completed, not
issued, and has every `depends_on` completed; `terminal` when none
remain (`rc9:src/runtime/next/_internal_runtime/planner.py::plan_next`
lines 347–500, `_resolve_next_unified_step` lines 272–309; lane
`_resolve_next_step` lines 38–57).

**[Observed]** Around the planner, the bridge in `src/runtime/next/`
decides on step-id or type-id literals.

| Mechanism | Keyed on | Citation | Class (report's) |
|---|---|---|---|
| WP-iteration steps | step ids `implement`, `review` | `runtime_bridge_decision_mapping.py::_WP_ITERATION_STEPS`, all states | behavioural, type-independent |
| State to action | `implement` → claimable WP and worktree; `review` → `for_review` WP; `done` → `accept` | `decision.py::_state_to_action`, all states | behavioural |
| Step aliases | `_STATE_ALIASES` maps research steps (`gathering`→`implement`, `synthesis`→`review`, `output`→`accept`, …) onto software-dev command templates | `rc9:…/decision.py` lines 599–612; deleted at the lane | behavioural fallback |
| Guard tables | **[Verified]** `_GUARD_TABLES` maps `research`, `documentation`, `software-dev`, `plan` to guard functions, unchanged at rc9, main and lane; each an `if step_id ==` chain | `runtime_bridge_cores.py::_GUARD_TABLES` | per type and per step |
| Unregistered type | blocking outputs from a manifest (rc9, main) or the definition (lane); otherwise raise, then `[]` | `runtime_bridge_cores.py::evaluate_guards_strict` | generic fallback |
| Never-rewind gate | `if inputs.mission_type != MISSION_TYPE_SOFTWARE_DEV: return None` | `runtime_bridge.py::_dn_never_rewind_gate` (rc9 line 813, lane 803) | type branch |
| Finalized-board front phase | software-dev: any non-authoritative run; others: `success` on an untouched run | `runtime_bridge.py::_front_phase_applies` (rc9 1125, lane 1109) | type branch |
| Non-WP pre-advance guard | rc9: software-dev only; main: software-dev or a recorded definition; lane: all | `runtime_bridge.py` rc9 1424, main 1426–1427, lane 1394 | type branch (rc9) to general (lane) |
| Composition dispatch | step in the type's `action_sequence` (from Charter), or step declares `agent_profile`/`contract_ref` | `runtime_bridge_composition.py::_should_dispatch_via_composition`; deleted at the lane | data-driven predicate |
| Composed WP-advance guard | `action in ("implement","review") and (mission == "software-dev" or snapshot.wp_driven)` | `rc9:…/runtime_bridge_composition.py` line 509 | type and step branch |
| Analysis currency | step id `analyze` | `runtime_bridge_cores.py` `ANALYZE_STEP_ID` | step branch, any type |
| Requirement grammar | `if mission_type == "research"` | `runtime_bridge_cores.py` rc9 lines 238, 387 | type branch |
| Next-command hint | `family_is_software_dev` | `runtime_bridge_query.py` rc9 560, lane 500 | type branch |
| Code-producing capability | rc9, main: table `BUILTIN_TYPE_CAPABILITIES`; lane: a step `implement` in the definition | `rc9:src/charter/offering/missions/capabilities.py`; `lane:src/runtime/next/mission_definition.py::code_producing` → `lane:src/kernel/mission_runtime_shape.py::step_ids_declare_wp_iteration` | table to step-name rule |

**Definition fields at main and the lane** **[Observed]**
(`mission_definition.py::MissionDefinition`):

- used: `id`, `title`; step `id`, `title`, `description`, `prompt`,
  `guidelines`; `expected_output_artifacts[].blocking`;
  `template_path`; `requires_substantive_spec`;
- `to_template()` turns the steps into a linear chain
  (`depends_on=[previous]`); no authored dependency structure survives;
- kept and not interpreted: `substeps` ("The executor does not
  interpret them"), `role`, `content`, `path_conventions`;
  `expected_input_artifacts` serve presence detection only;
- `on_demand_steps` are listed and resolvable but never scheduled.

At rc9, the bridge reads a step's prompt from a command template
`{state}.md`, not from `prompt_template`, unless the step is composed
(`rc9:src/runtime/next/decision.py::_template_state_action`). The
legacy `mission.yaml` phases, checks and prompts are read by no
decision-path hop **[Observed]**; **[Interpretation]** they serve
artifact inventories.

### Binding a Mission to its type

| | rc9 | main | lane |
|---|---|---|---|
| Type recorded | `meta.json` `mission_type` = `mission or "software-dev"` (`src/specify_cli/core/mission_creation_meta.py` line 165) | same | same |
| Definition copied into the Mission | none | `kitty-specs/<m>/mission-type/` only if the project supplied one | always; creation refuses otherwise |
| Revision or provenance | at first `next`, the run freezes the resolved YAML and its sha256 (`_internal_runtime/engine.py::_freeze_template`) | same, plus `template_path` `"<dir>/mission-type#<digest>"` for recorded definitions | same as main; the digest covers the files the definition names; no pack commit or Charter revision is recorded |
| What binds a running Mission | run snapshot and frozen template; type key re-read from meta on each call | same; prompts and guards re-read `kitty-specs/<m>/mission-type/` on each call | same as main |

**[Observed]** For a recorded definition the drift check is off:
`existing_template_path` returns `None` when `snapshot.template_path`
is not a file (`lane:src/runtime/next/_internal_runtime/engine.py`
lines 254–259). **[Interpretation]** Step order is bound to the run's
frozen copy; step prompts and blocking outputs come from the mutable
`kitty-specs/<m>/mission-type/` directory. The Saving Grace FR-003
sentinel test covers edits to the project copy
(`.kittify/mission-types/`), not the Mission's own copy (planning
`spec.md` line 239).

### Definition-driven or fixed in code: Mission Types

From the Mission Type report **[Observed]**, re-expressed per state.

| Element | rc9 | main | lane |
|---|---|---|---|
| Loading | tier walk; one type branch (tier order) | recorded definition if supplied, else rc9 | recorded definition only; no default |
| Step order, ids, titles | definition (runtime YAML) | definition | definition, linearised |
| Step prompts | command template named by step id | recorded step, else command template | definition |
| Exit checks, four built-in ids | Python chain chosen by type id | same; the table is consulted before the definition's blocking outputs | same as main |
| Exit checks, other types | manifest, else none | definition's blocking outputs | definition's blocking outputs |
| WP iteration, worktree | step ids `implement`, `review` | same | same |
| Code-producing gate | type-id table | type-id table | rule over the definition's step ids |
| Never-rewind gate, front phase, next-command hint | type id `software-dev` | same | same |
| Composition dispatch | `action_sequence` from Charter (data) | same | removed |
| Step aliases | code table | same | removed |
| Analysis currency | step id `analyze` | same | same |

**[Interpretation]** The report's verdict per state:

- rc9: "something in between, weighted to software-dev": a generic DAG
  step sequencer, wrapped by a bridge that implements software-dev's WP
  loop, board shortcuts and exit checks in code, plus hand-written
  chains for the three other built-ins.
- main: the same, plus an opt-in definition-driven path; the four
  built-in ids still take the Python guard chains first.
- lane: closer to definition-driven for loading, ordering, prompts and
  exits of custom types; unchanged for lifecycle semantics.

### Literal inventory

**[Observed]** Raw counts of hit lines in non-test `src`. These are the
base for the classification below, not findings in themselves.

| Literal | rc9 | main | lane |
|---|---|---|---|
| `"software-dev"` / `MISSION_TYPE_SOFTWARE_DEV` | 153 / 16 | 155 / 16 | 73 / 12 |
| `"research"` / `"documentation"` | 68 / 33 | 68 / 33 | 44 / 8 |
| `"implement"` / `"review"` | 103 / 116 | 104 / 116 | 64 / 88 |
| `"specify"` / `"accept"` / `"analyze"` | 55 / 22 / 21 | 55 / 22 / 22 | 33 / 19 / 11 |

**Classified `software-dev` hits.** Tokeniser-assisted, then corrected
by hand; "~" marks approximate counts. main differs from rc9 by two
lines.

| Class | rc9 | lane | Examples |
|---|---|---|---|
| Docstring, comment, help text | ~55 | ~14 | `help=` texts |
| Import or re-export | 5 | 4 | |
| Default parameter `mission_type="software-dev"` | ~60 | ~30 | requirement grammar; `runtime/resolver.py` (rc9 only) |
| "Type absent means software-dev" fallback with behavioural effect | 11 | 9 | `core/mission_creation_meta.py` line 165; `core/config.py` `DEFAULT_MISSION_KEY` |
| Lookup tables keyed by type id | 7 tables | 3 tables | `_GUARD_TABLES`, `BUILTIN_TYPE_CAPABILITIES`, `RESERVED_BUILTIN_KEYS`; the lane keeps `_GUARD_TABLES`, `_substantive`, `config` |
| Behavioural comparisons on the type | 7 | 4 | rc9 `runtime_bridge.py` lines 813, 1125, 1424; lane 803, 1109 |
| Hard-coded path | 2 | 2 | `.kittify/missions/software-dev/command-templates` |

**Other counts of the same literal, with their scope.**

- `"software-dev"` in `src/runtime` + `src/specify_cli/runtime`: 28 at
  rc9, 28 at main, 9 at the lane (three-states report, re-checking a
  Forward Bearings figure).
- `software-dev`/`software_dev` in `src/runtime` at the lane: 42 hits
  (three-states report, survivors table).
- Step-id literals in `src/runtime` at rc9: 24 `implement` and 20
  `review` hits, about 14 behavioural (Mission Type report). The lane
  keeps every behavioural `implement`/`review`/`accept`/`analyze` hit
  and the four per-type guard chains.

**[Interpretation]** Behaviour-driving literals concentrate in about
six modules of `runtime/next`. Most of the rest are default parameters
carrying software-dev's requirement-ID grammar.

## Trace 1: the next action on a software-development Mission

Entry: `spec-kitty next --agent X --result success`. Paths are under
`src/runtime/next/` unless given in full. **[Observed]** unless marked.

1. **CLI registration.**
   `rc9:src/specify_cli/cli/commands/__init__.py` line 327,
   `app.command(name="next")(next_cmd_module.next_step)`.
2. **Command.**
   `rc9:src/specify_cli/cli/commands/next_cmd.py::next_step` (line 297)
   → `_decide_and_pair` (448) → `decide_next` (124–143).
   - main: `_refuse_without_governance` runs when `--result` is given.
   - lane: the same preflight (line 181; only when `result is not None`).
3. **Delegation.** `rc9:decision.py::decide_next` (486) →
   `runtime_bridge.py::decide_next_via_runtime` (1909).
4. **Merged short-circuit.**
   `runtime_bridge_decision_mapping.py::_merged_mission_short_circuit`.
5. **Bootstrap.** `rc9:runtime_bridge.py::_dn_bootstrap` (835);
   `get_mission_type(...)` (900) returns `"software-dev"`. lane: line 890.
6. **Never-rewind gate.** `_dn_never_rewind_gate` (788). Applies only to
   software-dev (line 813); answers from the finalized WP board. lane:
   line 803.
7. **Get or start the run.** `_dn_start_run_and_snapshot` (1033) →
   `runtime_bridge_io.py::get_or_start_run` → `_start_new_run` →
   `_runtime_template_key` (built-in before user-global, line 676) →
   `_internal_runtime/engine.py::start_mission_run`, which freezes the
   template.
   - main: `_frozen_definition_template` first (line 847).
   - lane: `_recorded_run_template` only; without a definition,
     `MissionDefinitionNotFoundError` (lines 503–514).
8. **Front phase.** `_dn_finalized_board_override` (1130);
   `_front_phase_applies`, software-dev branch (1125). A finalized board
   may hand out `implement`/`review` ahead of the DAG after the
   `analyze` currency check. lane: line 1109.
9. **Dependency gate.** `_dn_dependency_gate` (1287). On
   `implement`/`review`: `runtime_bridge_guards.py::_should_advance_wp_step`
   (the WP lifecycle, Trace 3). Otherwise the software-dev-only
   `_check_cli_guards` (1424) → `runtime_bridge_cores.py::evaluate_guards_strict`
   → `_GUARD_TABLES["software-dev"]` → `_evaluate_software_dev_guards`
   (`if step_id == "specify"` → `spec.md`, …).
   - main: the gate also runs for recorded definitions, but a definition
     typed `software-dev` still gets the table entry, not its declared
     blocking outputs (`runtime_bridge_cores.py` line 892 is consulted
     first).
   - lane: runs for all types (line 1394), same table precedence
     (line 891).
10. **Composition.** `_dn_composition_dispatch` (1548): the step is in
    the Charter `action_sequence`, so `StepContractExecutor` runs it;
    then `_check_composed_action_guard`
    (`runtime_bridge_composition.py` line 509).
    - lane: removed.
11. **Engine advance.** `_dn_decision_materialize` (1807) →
    `engine.next_step` → `_internal_runtime/planner.py::plan_next`
    (generic DAG). Same in all states.
12. **Step to action.** `runtime_bridge_decision_mapping.py` line 1156:
    `implement`/`review` → `_map_wp_step_decision`; otherwise
    `_map_non_wp_step_decision` → `decision.py::_state_to_action`
    (710–745): `implement` → claimable WP and worktree; otherwise a
    command template `{state}.md` or an alias.
    - main: a recorded step id returns `state` itself before the
      template lookup (`decision.py` lines 748–754).
    - lane: the recorded step, or `(None, None, None)` (lines 603–610).
13. **Prompt.** `prompt_builder.py::_build_template_prompt`: the command
    template.
    - main: `render_step_prompt` from the recorded definition when
      present (lines 196–203).
    - lane: the definition only (lines 94–120).

## Trace 2: the same for a research Mission

**[Observed]** The built-in research type at rc9 and main.

- **Same code as Trace 1:** hops 1–5, 7, 11 and 12. Hop 7 uses the
  other tier order: user-global before built-in
  (`runtime_bridge_io.py` line 676).
- **Hop 6:** the gate returns `None` (line 813).
- **Hop 8:** only `success` on an untouched run (line 1127).
- **Hop 9:** the non-WP pre-check is skipped (line 1424, software-dev
  only). No research step is `implement` or `review`, so the WP branch
  never fires. The wheel pack's research DAG declares `scoping`,
  `methodology`, `gathering`, `synthesis`, `output`, `accept`.
- **Hop 10:** `scoping` to `output` are in research's
  `action_sequence` (`step.yaml` `in_action_sequence: true`). The step
  is composed, then `_check_composed_action_guard` →
  `_GUARD_TABLES["research"]` → `_evaluate_research_guards`
  (`rc9:src/runtime/next/runtime_bridge_cores.py` lines 589–603:
  `scoping`→`spec.md`, `methodology`→`plan.md`, `gathering`→
  source-documented events, `synthesis`→`findings.md`, `output`→
  publication gate; any other id → "No guard registered for research
  action").
- **Hop 12:** `accept` is not in the action sequence and has no
  `accept.md` under research. **[Interpretation]**
  `_template_state_action` resolves `accept.md` through
  `resolve_command(..., mission="research")`; whether that resolves
  through a shared tier was not traced.
- **lane:** research runs only if `.kittify/mission-types/research/` is
  supplied. Hop 9 now runs `_check_cli_guards` for research and still
  dispatches to `_evaluate_research_guards` (lane line 891), so
  research's Python chain decides ahead of the definition's blocking
  outputs. Hop 10 is gone. Hop 12 resolves the step from the recorded
  definition.

## A custom Mission Type

**[Interpretation]**, as the report labels this trace, with
**[Observed]** citations inside. Example: `id: field-study`, steps
`frame`, `collect`, `analyse`, `report`.

**rc9 and main, through `.kittify/missions/field-study/`:**

- Works: loading (tier walk), the planner DAG
  (`_internal_runtime/planner.py` lines 272–309), `meta.json` typing.
- Guards: `evaluate_guards_strict` misses the table. It uses
  `blocking_artifact_names` from an `expected-artifacts.yaml` if one
  resolves, otherwise raises, and the composed path degrades that to
  `[]` (`rc9:src/runtime/next/runtime_bridge_composition.py` lines
  526–533) **[Observed]**. A custom type without a manifest has no exit
  checks.
- Prompts: `frame.md` and so on are needed as command templates. If
  none resolve, `_STATE_ALIASES` has no alias, and a templateless
  prompt is written for non-WP steps (`decision.py` lines 779–866).
- Composition requires `agent_profile` or `contract_ref` per step.

**main or lane, through a recorded definition:** loading, linear
ordering, prompts (`render_step_prompt`) and blocking outputs work from
the definition. The table miss falls through to the definition's
blocking outputs (`lane:src/runtime/next/runtime_bridge_io.py` lines
1236–1243).

**What would not work, or would degrade:**

- WP work under any other step name. A step `build` will not iterate
  WPs; iteration requires the literal `implement`
  (`_WP_ITERATION_STEPS`).
- The worktree, the implementation-commit gate (`code_producing`) and
  the pre-review gate binding are keyed to `implement`.
- `analyze` currency attaches to any step named `analyze`.
- Reusing a built-in id with other steps fails closed: a supplied
  definition `id: research` with step `frame` gets "No guard registered
  for research action: frame" (`lane:src/runtime/next/runtime_bridge_cores.py`
  line 603).
- A custom type that names a step `implement` acquires WP iteration
  and the commit gates without declaring them.

## The lifecycle representations

**[Observed]** unless marked. "All" means rc9, main and lane, with the
diff empty or limited as noted. `ev11.5:` cites the Events package
11.5.0 installed with the released rc9 CLI; rc9 and the lane pin
`spec-kitty-events>=11.5.0,<12`, main pins `>=12.0.0,<13`, and no 12.x
source was available.

| # | What | Where defined | Read by | Definition or code | States |
|---|---|---|---|---|---|
| L1 | Core `Lane` enum, 11 members: `genesis, uninitialized, planned, claimed, in_progress, for_review, in_review, approved, done, blocked, canceled` | `rc9:src/specify_cli/status/models.py::Lane` (line 44) | everything under `status/`, the CLI, the runtime | Code, typed by hand | all |
| L2 | Display partition: `NON_DISPLAY_LANES = {GENESIS, UNINITIALIZED}`; the nine others are displayed | `status/models.py::NON_DISPLAY_LANES` (line 94) | board and summary builders | Code | all |
| L3 | Transition machine (State pattern): `WPState`, 11 concrete classes, `_STATE_MAP`, `wp_state_for`; 29 unforced edges | `src/specify_cli/status/wp_state.py` | `transitions.validate_transition`, CLI message builders | Code | all |
| L4 | Derived edge projection `ALLOWED_TRANSITIONS`, docstring "non-authoritative derived projection" | `status/transitions.py` (line 53) | tests, graph tooling | Code, derived from L3 | all |
| L5 | Authorable lanes, aliases (`doing`→`in_progress`), terminal set `{done, canceled}`, reviewed set `{approved, done}`, acceptable endings | `src/specify_cli/status_lanes.py` | alias resolution; accept, merge, close and dependency gates | Derived from the Events package's enum | all; main adds `NEVER_STARTED_LANES`, `NEVER_STARTED_FROM_LANES` |
| L6 | Events `status.Lane` (10 members, no `uninitialized`), `_ALLOWED_TRANSITIONS` (the same 29 edges plus `(None, planned)`), `_REVIEW_REJECTION_FAMILY`, `validate_transition` | `ev11.5:status.py` | Core's `tasks_transition_core.py::_wire_contract_allows_force_free`, to set `force` on backward moves | Code in a dependency | rc9, lane; main not read |
| L7 | Events diary `Lane` (11 members) and reducer; Core's snapshot comes from it | `ev11.5:diary.py::Lane`; `rc9:src/specify_cli/status/reducer.py::reduce` calls `reduce_parsed` | `status.json`, every snapshot read | Code in a dependency | rc9, lane; main not read |
| L8 | Linear forward order: planned→claimed→in_progress→for_review→in_review→approved→done | `src/specify_cli/cli/commands/agent/tasks_finalize_validation.py::_FORWARD_ORDER` | `build_transition_plan` | Code | all |
| L9 | Progress semantics: buckets, kanban labels, `DEFAULT_LANE_WEIGHTS` (11 keys) | `wp_state.py::WPState.progress_bucket`; `status/progress.py` | progress, board, `runtime/next/decision.py` | Code with an override argument | all |
| L10 | Frontmatter `lane` mirror (legacy) | `status/emit.py::_mirror_phase1_frontmatter_lane` | stale consumers | Code, transitional | all |
| L11 | Migration lane chain: 5 lanes in order, 8 valid | `rc9:src/specify_cli/migration/rebuild_state.py::_LANE_ORDER`, `_VALID_LANES` | legacy rebuild | Code, 3.x vocabulary | rc9 (not checked further) |
| L12 | Review verdict vocabulary: artifact side 4 values, event side 2 | `status/verdict_vocab.py` | move-task, reducer, review cycle | Code | all |
| L13 | Mission-level derived states (7): `active, stale, abandoned, recently_completed, archived, recoverable, reopened`; thresholds 14 and 30 days | `status/lifecycle.py::_classify_state` | dashboards, post-mission event gates | Code | all |
| L14 | Mission consolidation phase (4) | `src/mission_runtime/lifecycle_phase.py::LifecyclePhase` | write placement | Code | all |
| L15 | Acceptance judgement phase (3) | `src/specify_cli/acceptance/execution_context.py::LifecyclePhase` | acceptance gates | Code | all |
| L16 | Mission Type "workflow phases" | `src/specify_cli/missions/*/mission.yaml` | display only; no executor or transition reader found | Definition, descriptive | rc9, lane |
| L17 | `next` loop steps and step-to-action aliases | `rc9:src/runtime/next/decision.py::_STATE_ALIASES` | the `next` loop | Mixed | rc9, main; absent at the lane |
| L18 | Execution lanes (worktree and branch groups; another sense of "lane") | `src/specify_cli/lanes/models.py::ExecutionLane`, `lanes.json` | implement, workspace, merge | Computed at finalize | all |
| L19 | Stale-claim thresholds: claimed > 7 days, in_progress > 14 days | `status/doctor.py::check_stale_claims` | `agent status doctor` | Code, advisory | all |
| L20 | Open Packs `work-package.lifecycle.yaml` | `open-kitty/open-packs` at `780a158`, `packs/foundation/lifecycles/work-package.lifecycle.yaml` | **no file under Core's `src` names it** **[Verified]** | Definition, unconsumed | — |

**The counts, as the report states them.**

- **[Observed]** Core's `Lane` has eleven members; `NON_DISPLAY_LANES`
  holds `genesis` and `uninitialized`; nine lanes are displayed.
  **[Verified]** `main:src/specify_cli/status/models.py::Lane` is a
  `StrEnum` whose docstring speaks of "The nine post-genesis states".
- **[Observed]** 29 unforced edges in `allowed_targets()`: genesis 2,
  planned 3, claimed 3, in_progress 5, for_review 3, in_review 6,
  approved 5, blocked 2, done, canceled and uninitialized 0.
- **[Observed]** Events 11.5 `status.Lane` has ten members (no
  `uninitialized`); its diary `Lane` has eleven. "Eleven" is the count
  of Core's enum and the diary enum.

**[Interpretation]** The edge structure exists twice in Python that
Core executes (L3 and L6). L7 holds a third enum, L8 a fourth partial
ordering, L11 a historical five-lane chain. L13 to L16 are
mission-level vocabularies that do not drive WP transitions.

## Trace 3: a work package from planned to for review

**[Observed]** At rc9. The lifecycle files on the path (hops 3
onwards) have an empty diff at main and the lane. Two files on the
path do differ: `cli/commands/agent/workflow.py` (hop 1) and
`cli/commands/agent/workflow_executor.py` (hop 2). main adds a
governance preflight, `refuse_without_governance`, before the claim on
implement and review, and the lane changes the governance-text path.
The verification found this; the source report had said every file on
the path was unchanged.

1. **Entry.** `spec-kitty agent action implement WP01` →
   `rc9:src/specify_cli/cli/commands/agent/workflow.py::implement`
   (line 1759). lane: the call
   `implement_check_wp_charter_precondition` is removed; the claim path
   is otherwise unchanged.
2. **Claim helper.**
   `src/specify_cli/cli/commands/agent/workflow_executor.py`:
   calls `build_operational_context_for_claim` (called at line 941;
   the function lives in `src/runtime/next/runtime_bridge.py`) →
   `start_implementation_status(...)` (963).
3. **Lifecycle door.**
   `src/specify_cli/status/work_package_lifecycle.py::start_implementation_status`
   (342): lock; read the current lane in-lock; refuse `genesis` (388);
   from `planned`, a batch of two `TransitionRequest`s, `claimed` and
   `in_progress` (393–418).
4. **Coordination.** `src/specify_cli/coordination/status_transition.py`
   batch door: in-lock `_derive_from_lane` and
   `_resolve_dependency_readiness` (1715–1717) → `prepare_transition`
   (1720).
5. **Pipeline.**
   `src/specify_cli/status/transition_pipeline.py::prepare_transition`
   (313): alias resolution; workspace-context default;
   `_infer_review_gates`; `_refuse_unnoted_review_exit`; legality:
   `validate_transition(from, to, GuardContext(..., dependency_ready=readiness.satisfied))`
   (442).
6. **Validation.** `src/specify_cli/status/transitions.py::validate_transition`
   (68): alias and `Lane()` parse → `wp_state_for(from).transition_to(to, ctx)`.
7. **Machine.** `src/specify_cli/status/wp_state.py::WPState.check_transition`
   (244): the edge (`may_transition_to`), `PlannedState.guard_for`
   (actor, dependencies), then `ClaimedState.guard_for` (workspace
   context, dependencies). Basis: a hard-coded edge set, guard code and
   `GuardContext` facts.
8. **Record.** `emit.build_status_event`; `txn.append_events(...)`
   (`status_transition.py` line 1740), committed at transaction exit.
9. **Submission.** `spec-kitty agent tasks move-task WP01 --to for_review`
   → `tasks.py::move_task` (731) →
   `src/specify_cli/cli/commands/agent/tasks_move_task.py::_do_move_task`
   (2486): `_mt_require_implementation_evidence` (owned-file diff in the
   evidence window) → `tasks_transition_core.py::decide_transition`
   (the 12 CLI guards) → `_mt_run_pre_review_gate` (the Mission Type
   enters here) → `_mt_require_independent_approval` →
   `_mt_finalize_plan` → `build_transition_plan`.
10. **Plan.** `tasks_transition_core.py::build_transition_plan` (296): a
    forward move, so no force; the hop list `[for_review]` comes from
    `_FORWARD_ORDER`.
11. **Emit.** `tasks_move_task_executor.py::_mt_emit_transitions` (205):
    per hop `commit_status(TransitionRequest(..., subtasks_complete=True, implementation_evidence_present=True))`
    → `agent_tasks_ports.py::commit_status` → hops 4–8 again. In the
    pipeline, `_infer_review_gates` re-infers `subtasks_complete` from
    `tasks.md` for an unforced `in_progress→for_review`, overriding the
    CLI's value (`transition_pipeline.py` lines 155–173).
12. **Snapshot.** `status.json` rematerialised by the reducer through
    the Events diary `reduce_parsed`.

## Trace 4: review, rework, approval and done

**[Observed]** The lifecycle files on the path have an empty diff in
all three states, the Events package at main aside.
`workflow.py::review` and `workflow_executor.py` (hops 1 and 5)
differ: main adds the governance preflight on review.

1. **Review claim.** `agent action review WP01` → `workflow.py::review`
   (2712) → `workflow_executor.py` (2128) →
   `work_package_lifecycle.py::start_review_status` (518):
   `for_review→in_review` with `review_ref="action-review-claim"`. The
   machine's `ForReviewState.guard_for` checks the actor and is
   allow-only on conflicts.
2. **Changes requested.**
   `move-task WP01 --to planned --review-feedback-file f.md` →
   `decide_transition`: `_guard_feedback_file`,
   `_guard_planned_rollback` (776; `is_review_rejection_edge` is true for
   any move to `planned`) → `tasks_verdict_persistence.py` (991) writes
   a rejected review-cycle artifact; artifact verdict `rejected` maps to
   event verdict `changes_requested`.
3. **Plan.** `build_transition_plan`: `in_review→planned` is backward
   (L8). It asks Core's machine force-free with `review_result` (line
   386) and the Events contract (line 393).
   `ev11.5:_REVIEW_REJECTION_FAMILY` contains `(IN_REVIEW, PLANNED)`, so
   `emit_force=True`, with reason
   `backward rewind: in_review -> planned: <pointer>`.
4. **Emit.** `_mt_hop_review_result` returns the rejected
   `ReviewResult`; the claim is released by annotation
   (`status/claim_release.py`) → pipeline → `check_transition` with
   force: `_check_force` (actor and reason), then the `review_ref`
   invariant. Basis: the force flag is chosen from the Events table, and
   that force bypasses Core's guards.
5. **Rework.** `agent action implement WP01` again →
   `start_implementation_status` from `planned` (Trace 3, hops 3–8;
   dependency guard re-evaluated). Alternative: `--to in_progress` from
   `in_review` (the re-implement edge).
6. **Resubmit.** Trace 3, hops 9–12.
7. **Approval.** `move-task WP01 --to approved` →
   `_guard_rejected_verdict`, `_mt_require_independent_approval`; the
   executor builds an approved `review_result` →
   `InReviewState.guard_for` → `_check_review_result`,
   `_check_in_review_approval`, `_check_review_result_consistency`
   (`wp_state.py` lines 568–580).
8. **Dependents unblock.** `approved` satisfies dependencies
   (`src/specify_cli/core/dependency_graph.py` lines 44–48).
9. **Done at merge.**
   `src/specify_cli/consolidation/done_bookkeeping.py::_mark_wp_merged_done`
   (329): an `approved` replay for pre-approved lanes (273), then
   `approved→done` as `MERGE_ACTOR` with `merge_phase` (458–476) →
   `ApprovedState.guard_for` → `_check_reviewer_approval`.
   `dependency_graph.py` line 46: "`done` is emitted only by the
   whole-mission merge".

### Where legality is decided

**[Observed]** Citations at rc9; the same at main and the lane unless a
row says otherwise.

| Layer | What it decides | Citation | Mission Type input? |
|---|---|---|---|
| Lifecycle door | lane switch in `start_implementation_status` | `status/work_package_lifecycle.py` lines 387–515 | no |
| Machine edge | target in `allowed_targets()` | `status/wp_state.py::WPState.may_transition_to` | no |
| Machine guards | per-state `guard_for`: actor and dependencies at claim; workspace context; `subtasks_complete` and `implementation_evidence_present` at `for_review`; structured `review_result` on every `in_review` exit; reviewer approval for `done`; `review_ref` for approved→in_progress/planned | `status/wp_state.py` lines 424–605, helpers 692–795 | no |
| Force | bypasses edge and guards with actor and reason; cannot target `genesis`; cannot drop `review_ref` on `REVIEW_REF_REQUIRED_EDGES` | `WPState.check_transition`, `_check_force` | no |
| Pipeline pre-check | a forced exit from `in_review`/`approved` needs a note unless it carries a verdict | `status/transition_pipeline.py::_refuse_unnoted_review_exit` | no |
| Wire contract | whether a backward move may stay `force=False` | `tasks_transition_core.py::_wire_contract_allows_force_free` → `ev11.5:status.py::validate_transition` | no |
| CLI move-task guards | 12 ordered guards (`_GUARDS`): self-review, ownership, done-exit, rejected verdict, feedback file, planned rollback, subtasks, review currency, done ancestry, issue matrix and others | `tasks_transition_core.py::decide_transition` | no |
| Review readiness | worktree and commit check only for code-producing types | rc9, main: `tasks_parsing_validation.py::_is_code_producing` → `code_producing_for` → `BUILTIN_TYPE_CAPABILITIES` by type id. lane: `frozen_definition(...).code_producing()` | yes |
| Pre-review gate | `in_progress->for_review` runs `spec-kitty-pre-review`, fail-open | rc9, main: `review/gate_bindings.py::resolve_mission_type` and `resolve_gate_bindings_for_transition`, joining the type's review step contract `gates` with activated DRG URNs. lane: constant `PRE_REVIEW_GATE_BINDING` when `_code_producing(mission_dir)` | yes |
| Implementation evidence | refuses a review-ward move without owned-file changes | `tasks_move_task.py::_mt_require_implementation_evidence`; conditioned on `lanes.json`, not on type | no |

- **[Observed]** Two machines answer "is this edge legal". Core's
  machine decides the act. The Events contract decides only whether the
  emitted event carries `force=True`. The code records that they
  "historically gave opposite answers for the review-rejection family"
  (`tasks_transition_core.py`, docstring from line 262).
- **[Observed]** `GuardContext` (`status/models.py` line 981) has no
  Mission Type field.
- **[Observed]** Dependencies are declared in WP frontmatter and
  enforced only at the `planned→claimed` and `claimed→in_progress`
  guards. They fail open on `None` and closed on an unresolvable
  declaration; force bypasses them. A dependency is satisfied by
  `approved`, `done`, or `canceled` with operator provenance.
- **[Observed]** Stale claims are advisory only; no takeover verb was
  found. Recovery is `--force` with actor and reason.

## Definition-driven or fixed in code: the lifecycle

**[Observed]** From the lifecycle report.

| Element | Where defined | Definition or code | Varies by Mission Type? | States |
|---|---|---|---|---|
| Lane set (11) | `status/models.py::Lane` | Code, typed by hand | no | all |
| Authorable lane list | `status_lanes.py::CANONICAL_LANES` | From the Events package enum | no | all |
| Edge table (29) | `wp_state.py::*.allowed_targets` | Code | no | all |
| Guards | `wp_state.py::*.guard_for` and helpers | Code | no | all |
| Force and `review_ref` rules | `wp_state.py::check_transition`, `REVIEW_REF_REQUIRED_EDGES` | Code | no | all |
| Wire force rule | `ev11.5:status.py::_REVIEW_REJECTION_FAMILY` | Code in a dependency | no | rc9, lane; main unverified |
| Forward order | `tasks_finalize_validation.py::_FORWARD_ORDER` | Code | no | all |
| Alias `doing` | `status_lanes.py::LANE_ALIASES`, `wp_state.py::_FACTORY_ALIASES` | Code, two copies | no | all |
| Terminal, reviewed, acceptable-ending sets | `status_lanes.py` | Code | no | all |
| CLI move-task guards (12) | `tasks_transition_core.py::_GUARDS` | Code, with lane-literal conditions | no | all |
| Review verdict vocabulary | `status/verdict_vocab.py` | Code | no | all |
| Dependency declaration | WP frontmatter `dependencies:` | Definition, per Mission instance | n/a | all |
| Dependency satisfaction rule | `dependency_graph.py`, `is_acceptable_ending` | Code | no | all |
| Pre-review gate binding | review step contract `gates`, DRG activation join | Definition, per Mission Type; edge key is a lane literal | yes | rc9, main |
| Pre-review gate binding | `PRE_REVIEW_GATE_BINDING` constant | Code, conditioned on `code_producing()` | yes, through step ids | lane |
| Code-producing capability | authored capability with fallback `BUILTIN_TYPE_CAPABILITIES` by type id | Definition with a type-id fallback | yes | rc9, main |
| Code-producing capability | presence of step id `implement` | Inferred from the definition by a code rule | yes | lane |
| Progress weights | `progress.py::DEFAULT_LANE_WEIGHTS` | Code with a parameter | no | all |
| Mission-level states, thresholds | `status/lifecycle.py` | Code | no | all |
| Mission "workflow phases" | `missions/*/mission.yaml` | Definition, display only | yes | rc9, lane |
| Open Packs WP lifecycle | `work-package.lifecycle.yaml` | Definition, not consumed | — | — |

**[Observed]** Evidence against hard-coding that the report looked
for: the State pattern keeps edges and guards in one module and derives
`ALLOWED_TRANSITIONS`; `build_transition_plan` asks the machine (its
docstring: "there is deliberately **no hard-coded edge list**"); at rc9
and main the gate bindings are data on per-type step contracts;
progress weights accept an override; `PACKAGE_LANES` derives from
Events. None lets a definition change lanes, edges or guards. No
transition table is loaded from data in any state.

**[Interpretation]** The report's verdict: in all three states, "one
fixed software-development machine, with a small, type-sensitive gate
layer around one edge". The machine is well factored, which makes it
replaceable; it is not general.

### What Saving Grace changes around it

**[Observed]** Saving Grace leaves the lifecycle machinery as it is and
changes only places where governance or the Mission Type was read
around transitions.

- **Pre-review gate.** main's per-type DRG and step-contract join
  (`main:src/specify_cli/review/gate_bindings.py` lines 126–420) is
  replaced by one constant and `code_producing()`. **[Verified]**
  `lane:src/specify_cli/review/gate_bindings.py` says "This retention is
  interim: the lifecycle transfer (R-1) removes it."
- **Review-readiness commit gate.** The type-id table gives way to the
  recorded definition's `implement` step; an unrecorded definition is
  refused (`lane:src/specify_cli/cli/commands/agent/tasks_parsing_validation.py`
  lines 1173–1204, 1278–1280).
- **Charter precondition at implement.** Removed (`workflow.py`).
- **Step aliases.** `_STATE_ALIASES` is gone.
- **Events dependency.** rc9 and the lane pin `>=11.5.0,<12`; main
  pins `>=12.0.0,<13`. **[Interpretation]** The lane predates main's
  bump; reconciling it would change the Events side under the unchanged
  Core machine.

Intended by the Saving Grace specification: "C-005 Lifecycle untouched.
The work-package lifecycle stays Core's one configured lifecycle (R-1)"
(planning `spec.md` line 275). FR-013 says a definition declaring
`work_package_lifecycle` is refused (line 249). That work package was
still planned. Observed at the lane tip: no handling of a
`work_package_lifecycle` key in `lane:src`, and
`mission_definition.py::_Reader` shows no unknown-key check.

## What survives Saving Grace

### The provider seam, and one governance read

Entry: `spec-kitty charter context --action implement`.

**rc9 and main** **[Observed]**

- `main:src/specify_cli/cli/commands/charter/context.py` imports
  `charter.activation.context::build_charter_context` and related
  builders, and `charter.activation.api::load_agent_profile`. This is
  the local engine; the command has no provider seam.
- main's step prompt (`main:src/runtime/next/prompt_builder.py` lines
  571–600) asks the provider first, `render(consult(...))`, and falls
  back to the local charter when that returns `None`.
- rc9 has no `core/governance_provider.py`; prompts use local
  governance only.

**lane, hop by hop** **[Observed]** unless marked

1. `lane:src/specify_cli/cli/commands/charter.py::context` (line 77) →
   `find_repo_root()` → `consult(repo_root, mission_type=…, action=…)`
   (line 98). `--include` is accepted and not passed to `consult`.
2. `lane:src/specify_cli/core/governance_provider.py::consult` (160) →
   `provider_state` (140) reads `.kittify/charter/charter-service.json`.
   No file: `NotEstablished`. Unreadable, not an object, missing
   `activation_id`/`revision`, or a bad `on_unavailable`:
   `Established(pointer=None, fault=…)`. Otherwise
   `Established(pointer=Pointer(...))`.
3. `NotEstablished` is returned as is; a faulted pointer gives
   `Unavailable(POINTER_UNREADABLE)`; otherwise `_ask` (174).
4. **[Verified]** `governance_provider.py::_ask` always returns
   `Unavailable(... CLIENT_MISSING ...)`. Its docstring: "Core carries
   no Charter client yet, so none can be asked". **[Observed]** The
   message: "this installation of spec-kitty carries no Charter client,
   so the provider cannot be asked".
5. `charter.py::_outcome` (47): `NotEstablished` → code
   `CHARTER_PROVIDER_NOT_ESTABLISHED`, exit 1; `Unavailable` → its code
   (`CHARTER_CLIENT_MISSING` or `CHARTER_POINTER_UNREADABLE`), exit 1.

**No Charter client at any state** **[Observed]**: no `[charter]` extra
in `pyproject.toml`; no reference to `openkitty-charter-client` or
`charter_client` under `src/`; no `api/v1/activations` string under
`src/`. This holds at rc9, main and the lane.

**The same seam from work commands, at the lane** **[Observed]**

- Prompts: `prompt_builder.py::_governance_context` and
  `workflow_executor.py::render_governance_text` call
  `render(consult(...))`; `None` means no governance section.
- `preflight` (line 185) raises `GovernanceRefusal` on
  `ProviderRefused`, and on `Unavailable` under the default
  `on_unavailable == "refuse"`.
- `require_provider_input` (line 203) refuses any governed project.

| Project | `charter context` | Create | `next --result`, implement, review | Prompt |
|---|---|---|---|---|
| Ungoverned | exit 1, `CHARTER_PROVIDER_NOT_ESTABLISHED` | proceeds | proceed | no governance section |
| Governed, `on_unavailable: refuse` (default) | exit 1, `CHARTER_CLIENT_MISSING` | refused | refused | — |
| Governed, `on_unavailable: report` | exit 1, `CHARTER_CLIENT_MISSING` | refused | continue | "Governance: UNAVAILABLE … Obligations may apply to this step that this prompt does not show" |

**[Interpretation]** At the lane tip the provider to the Charter
service is a typed seam with the client stubbed out. A governed project
cannot create a Mission.

### Survivors

**[Observed]** for the first five columns; the last column is the
delegate's **[Interpretation]**. "Importers at main" counts files that
import the governance engine (`charter`, `glossary`,
`specify_cli.charter_*`, `mission_step_contracts`, `calibration`,
`drg_writers`, `provisioning`); every such count is 0 at the lane.

| Survivor at the lane | Python lines | Provides | Importers at main | Coupling at the lane | Reusability outside software-dev and outside Missions **[Interpretation]** |
|---|---|---|---|---|---|
| `specify_cli/status/` | 21,220 | WP event log, reducer, the lane machine, `read_surface.py` | 0/52 | 0 `software-dev` literals; 512 WP references; imports `lanes`, `missions`, `review`, `retrospective`, `workspace`, `coordination` | Not type-specific, but WP- and Mission-shaped; events live at `kitty-specs/<slug>/status.events.jsonl`. Usable for a non-code Mission with WPs, not for an Op without a Mission directory |
| `specify_cli/lanes/` | 17,101 | lane computation from dependencies and write scope | 1/31 | WP-shaped | Assumes file write-scopes; reusable only after separation |
| `specify_cli/coordination/` | 15,802 | coordination worktree and branch, teardown | 0/24 | imports `invocation`, `retrospective`, `decisions` | Mission-scoped by signature; teardown bundled with retrospective persistence |
| `specify_cli/consolidation/` | 39,995 | lane→mission→target merge, landing evidence | 0/68 | WP attribution, `acceptance`, `review` | Git-merge custody for code; tied to the incumbent workflow |
| `specify_cli/workspace/` | 3,191 | "where on disk does the mission live" | 0/6 | Mission-scoped | Reusable only with a Mission |
| `specify_cli/git/` | 9,002 | `safe_commit`, protection policy, attribution | 1/18 | imports `lanes`, `missions`, `status` | The commit primitives are reusable; the package as a whole is not |
| `specify_cli/review/` | 9,039 | review cycles, gate bindings, `antipattern_checklist.py` | 1/24 | WP-shaped | Bound to the WP lifecycle |
| `runtime/` + `mission_runtime/` | 13,133 + 8,292 | `next` loop, `mission_definition.py` (387 lines), execution-state resolution | 4/35; 0/17 | 42 `software-dev`/`software_dev` hits in `src/runtime` | The definition reader reads any packs-contract definition: reusable across Mission Types. The loop presumes Missions |
| `specify_cli/invocation/` | 2,722 | Op open, record, close; `kitty-ops/` JSONL | 6/14 | imports only `kernel`, `mission_runtime.CommitTarget`, two `core` modules, `git` | Reusable at the lane: no Mission needed (`mission_id`, `wp_id` optional) |
| `tool_surface/`, `skills/`, `shims/`, `session_presence/` | 8,204 / 5,468 / 354 / 2,034 | harness projection | 9/41, 6/23, 0/3, 0/18 | no WP references | Machinery reusable; projected content is Core-authored and software-dev-shaped |
| `specify_cli/orchestrator_api/` | 6,212 | JSON CLI verbs | 0/13 | verbs name software-dev steps (`start-implementation`, `start-review`, `accept-mission`, …) | Tied to the incumbent workflow |
| `specify_cli/decisions/` | 3,654 | Decision Moment ledger | 0/9 | imports `lanes`, `missions`, `status` | Mission-scoped |
| `upgrade/`, `migration/`, `compat/` | 10,907 / 11,526 / 5,119 | project upgrade, ledger | 11/70 | — | Core-internal tooling |
| `specify_cli/tracker/` | 2,604 | tracker sync | — | — | Present only because the lane predates main's removal |

**[Interpretation]** The delegate's counter-evidence to the "tied"
judgements: none of these imports the governance engine at main, and
Saving Grace barely touches them. Being tied is about Mission and WP
shape, not governance.

### The five separability checks

**[Direction]** Candidate: "reasoning aids, not a gate"
([logical architecture](../../architecture/logical-architecture.md#five-separability-checks)).
Answers **[Observed]** at the lane unless marked.

| Check | At the lane | Evidence |
|---|---|---|
| Record an attempt without a Mission | Yes, as an Op | `spec-kitty dispatch` → `ProfileInvocationExecutor.invoke(..., mission_id=None, wp_id=None)` writes `OpStartedEvent` to `kitty-ops/<id>.jsonl` and `kitty-ops/ops-index.jsonl`. **[Interpretation]** An Op is a request record, not a typed attempt with performer-report semantics |
| Incorporate a contribution without decomposition or Mission bookkeeping | No | `consolidate` resolves a Mission slug (`src/specify_cli/cli/commands/consolidate.py::_resolve_slug_or_exit`); no Mission-free incorporation entry point found |
| Retire a place without an incorporation | No for the coordination place; not established for lane worktrees | `archive reclaim` requires the Mission archived and "proved landed" (`src/specify_cli/missions/archive_reclaim.py`); no standalone retire-worktree command found |
| Write a coordination fact without writing the Target | Yes for Missions with coordination topology; no for Ops | Mission status events go to the coordination branch. Op records are committed "on whatever branch is checked out" (`src/specify_cli/invocation/op_commit_policy.py`) |
| Ask what applies without invoking work | Yes structurally; empty in practice | `charter context` calls only `consult`, which at the lane can answer only `NOT_ESTABLISHED` or `CLIENT_MISSING` |

### Ops and Missions

**[Observed]**

| Aspect | rc9 | main | lane |
|---|---|---|---|
| Entry | `spec-kitty dispatch` → `ActionRouter` and `ProfileInvocationExecutor` (1,283 lines), loading charter context, model routing and a glossary chokepoint | same | `ProfileInvocationExecutor` (783 lines): "Does NOT spawn any LLM call, resolve a profile, route a request or load governance" |
| Record | `kitty-ops/<ulid>.jsonl`, `ops-index.jsonl`, `op-closures.jsonl` | same | same |
| Profile | resolved and verified against charter profiles | same | recorded as stated, `profile_verified=False`; no `agent profile show` |
| Op append | `kernel.event_log_append` | same | same |
| Mission record | `kitty-specs/<slug>/status.events.jsonl` through `status/store.py::append_events_atomic` (its own atomic write) | same | same |
| Shared code | `next` writes paired lifecycle records into `kitty-ops/lifecycle/` (`src/runtime/next/next_invocation_lifecycle.py`) | same | same |

**[Interpretation]** Ops and Missions use parallel stores and parallel
append code. They meet only where `next` writes invocation lifecycle
records. Nothing in `status` reads Op records.

## The Orchestrator

### What it is

**[Relayed]** Its standing, in the Operator's words on 20 December
2026: "It is not a 4.x commitment yet." What this section finds is held
as findings against the Orchestrator. None is a defect in a supported
4.0.0 journey.

**[Observed]** at `55df93b1`.

| Property | Finding | Citation |
|---|---|---|
| Size | Python 3.10+; 29 files and **[Verified]** 4,125 lines in `src/`; tests 18 files, 2,927 lines, 14 JSON fixtures | `wc -l` |
| Kind | a command-line program; a run is a foreground polling `asyncio` loop that spawns agent subprocesses until every WP is terminal or the loop stalls | `orch:cli/main.py::orchestrate`, `orch:loop.py::run_orchestration_loop` |
| Entry point | `spec-kitty-orchestrator`: `orchestrate`, `status`, `resume`, `abort` | `pyproject.toml` |
| Dependencies | `filelock`, `typer`, `rich`, `pydantic`; no `specify_cli` or `spec_kitty_events` import | `pyproject.toml` |
| Talks to Core | only by subprocess, `spec-kitty orchestrator-api <verb>`, parsing one JSON envelope | `orch:host/client.py::HostClient._call` |
| Writes | `.kittify/orchestrator-run-state.json`, `.kittify/logs/…`, `.kittify/orchestrator.lock`, and git commits in the lane worktree (`git add -A; git commit`); a detached `git worktree add` if a returned path is missing | `orch:state.py`, `orch:run_lock.py`, `orch:executor.py::commit_lane_work`, `ensure_working_dir` |
| Configuration | **[Verified]** read from `.kittify/orchestrator.toml`; flags `--impl-agent`, `--review-agent`, `--max-concurrent` (4), `--actor` (`spec-kitty-orchestrator`), `--dry-run`, `--no-caffeinate` | `orch:config.py::load_config` |
| Declared policy | a constant: `approval_mode="full_auto"`, `sandbox_mode="workspace_write"`, `network_mode="none"`, `dangerous_flags=[]`, `orchestrator_version="0.1.3"` | `orch:cli/main.py::_DEFAULT_POLICY` |
| Tests and CI | conformance tests on fixtures (`api_version` "1.3.0"); e2e tests asserting the host is `1.3.0`; the only workflow is `release.yml`; no test workflow | `tests/`, `.github/workflows/release.yml` |
| Release state | `version = "0.1.3"`; no CHANGELOG, `docs/` or `kitty-specs/`; `.kittify` stamped spec-kitty `2.0.1` | `pyproject.toml`, `.kittify/metadata.yaml` |
| Unused code | `workspaces.py::prepare_wp_worktree`; `detect_installed_agents`; `HostClient.accept_mission` and `merge_mission`; `WPExecution.restart_count` | grep |

### One `orchestrate` run

**[Observed]** Entry `orch:cli/main.py::orchestrate`.

1. `load_config` reads TOML and the overrides.
2. `_DEFAULT_POLICY.validate()` checks enums and secret-like strings
   (`orch:policy.py::PolicyMetadata.validate`).
3. `HostClient.contract_version()` calls
   `spec-kitty orchestrator-api contract-version`. **[Verified]** The
   client's floor is `_MIN_CONTRACT_VERSION = "1.3.0"`
   (`orch:host/client.py`). **[Observed]** It refuses only if the host
   is below it; it never sends `--provider-version`, so Core's
   `MIN_PROVIDER_VERSION = "0.1.0"` check is never exercised.
4. `orchestration_lock`: one orchestrator per repository directory
   (`orch:run_lock.py`).
5. `_recover_orphaned_reviews`: each WP `in_review` with
   `last_actor == actor` is moved
   `transition --to for_review --force --note ...`
   (`orch:loop.py` lines 719–754). In Core, `in_review → for_review` is
   not an unforced edge (`rc9:src/specify_cli/status/wp_state.py::InReviewState.allowed_targets`);
   force bridges it given an actor and a reason.
6. Every 2 s: `list-ready` and `mission-state`, then
   `orch:scheduler.py::select_schedulable_wp_ids`: ready WPs first in
   host order, then orphans in `RESUMABLE_LANES = {claimed, in_progress, for_review}`.
   Core labels `list-ready` "Pre-flight UX only … The authoritative
   dependency gate is `GuardContext.dependency_ready`"
   (`rc9:src/specify_cli/orchestrator_api/commands.py::list_ready`).
7. Per WP, while a slot is free: `resolve-workspace` if `for_review`,
   otherwise `start-implementation`. In Core,
   `orchestrator_api/wp_lifecycle.py::_start_implementation` allocates
   the lane worktree, runs `_enforce_claim_ancestry`, and calls the
   shared `status.start_implementation_status` (line 815). The file is
   identical in all three states.
8. `orch:loop.py::execute_and_advance`:
   1. The prompt is read from `prompt_path`; if subtasks are listed, a
      block telling the agent to run `spec-kitty agent tasks mark-status`
      is prepended.
   2. `append-history`; the harness CLI is spawned with the prompt on
      stdin and a 3,600 s timeout (`orch:executor.py::spawn_agent`).
   3. On exit 0, `commit_lane_work` checks the branch, runs
      `git add -A`, commits "feat(WPxx): implementation by <agent>", and
      requires at least one commit since `output_base`.
   4. On failure: retry up to `max_retries` = 2, then the next agent,
      else `transition --to blocked`.
   5. `transition --to for_review` (Core's for_review commit gate).
   6. `start-review --review-ref review-<wp>-cycle<n>-<hex>`, expecting
      `in_review`.
   7. The same `prompt_text` goes to the reviewer with `role="review"`;
      only the tool allowance differs.
   8. The verdict is the exit code (`orch:monitor.py` lines 32–34).
      Success: `transition --to done` with
      `{"reviewer":agent,"verdict":"approved","reference":ref}`. Core's
      `InReviewState.guard_for` requires those three fields.
   9. Non-zero exit: feedback is the errors or the last 500 characters
      of stdout; `transition --to in_progress` with
      `changes_requested`; re-implementation; after `max_retries`,
      `blocked`.
9. The loop ends when every lane is in `{done, canceled, blocked}`;
   after 3 empty polls with nothing in flight it raises
   `DeadlockError`. Core's `TERMINAL_LANES` is `{"done","canceled"}`
   (`rc9:src/specify_cli/status_lanes.py`).
10. **[Verified]** `orch:cli/main.py` tells the user to run
    `spec-kitty merge --mission`. **[Observed]** No `merge` command
    exists in rc9 ("No such command 'merge'"), and none is registered
    at main or the lane (`cli/commands/__init__.py` has `consolidate`).

### The eight aspects

**[Observed]** unless marked.

| Aspect | The Orchestrator | Core |
|---|---|---|
| a. Undertaking and execution representation | One Mission slug per run; WP ids, lanes, dependencies, `last_actor` from the host; own `RunState` and `WPExecution` (retries, agents, log, last error). No lanes as groupings, Mission Types, steps or Ops | Mission plus WP status event log and the lane machine (no diff rc9 → lane). "There is no attempt entity" (**[Reused]** Hidden Treasure CC-06, Core `b7b31eceeb`). Ops for ad hoc work (**[Reused]** M6, not re-checked) |
| b. Delegation, scheduling, dispatch | Ordered `implementation_agents` and `review_agents`; spawns the harness CLI with the prompt file text, and nothing else: no charter context, profile or action context | Claim and allocation through `start-implementation`. No agent spawning found in `src/`; agents run `next` or `implement` themselves. Executor supervision "is not in core at all" (**[Reused]** M6 §1) |
| c. Dependencies, concurrency | Trusts `list-ready`; `asyncio.Semaphore(max_concurrent)`, orphan adoption, a stall detector | Dependency graph, advisory `list-ready`, in-lock `dependency_ready` guard; lane computation; claim lock `STATUS_LOCK_HELD` |
| d. Progress observation | Polls every 2 s; `append-history` notes; logs; a console table. No events or push | Status event log, snapshot, `mission-state`, Op records |
| e. Operator decisions, escalation | None. `blocked`, a console message, exit 1, `DeadlockError`. Never calls `next`, `open-decision` or `answer-decision` | Decision Moments in all states; `answer-decision` and `next --answer` at rc9 and main, withdrawn at the lane |
| f. Recovery, cancellation | `resume` adopts orphans; forced review recovery by actor match; crash-safe lock; timeout then kill. No external cancellation; `abort` stops nothing | `transition --to planned` releases the claim (`status/claim_release.py`); doctor families; consolidation's rollback door (**[Reused]** Unshackled Kitty F7, not re-checked) |
| g. Native harness integration | 11 invoker classes, each building an argv for its tool. Seven pass an autonomy flag (claude, codex, gemini, qwen, kilocode, copilot; letta for implementation only); cursor, augment, opencode and pi pass none of the three named flags. Per-role tool allowlists for three. Ignores Core's `agents.selection` | Tool surfaces, skills, session presence ("Seventeen tools", **[Reused]** M6 §5.7). Core declares the autonomy flags banned: `BANNED_FLAGS` (`main:src/specify_cli/orchestrator_api/envelope.py`) |
| h. Across repositories, environments | None: one repository, one Mission, one host binary, one process per repository | Per-repository too; `delivery_profile.unavailable` lists `remote_serving`, `cross_clone_provenance`, `leases`, `watch` |

### The contract with Core

**[Verified]** `src/specify_cli/orchestrator_api/envelope.py` has
`CONTRACT_VERSION` "1.40.0" at rc9 and "2.0.0" at main and the lane.

| Item | rc9 | main | lane |
|---|---|---|---|
| `CONTRACT_VERSION` | 1.40.0 | 2.0.0 | 2.0.0 |
| What 2.0.0 means | n/a | `specify` success `data` no longer carries `origin_binding` (ADR 2026-12-17-1) | "ruling (c), 20 December 2026": `answer-decision` withdrawn; `next` loses `--answer` and `--decision-id`. main's 2.0.0 entry is replaced, not followed by a new one, in `envelope.py` and `docs/api/orchestrator-api.md` |
| `MIN_PROVIDER_VERSION` | 0.1.0 | 0.1.0 | 0.1.0 |
| Orchestrator floor 1.3.0 | passes | passes | passes |

**[Observed]** The live rc9 CLI answered `contract-version` with
`"contract_version": "1.40.0"`. All three states pass the handshake; a
major bump does not stop it, because the client checks only
`host_ver < min_ver` (`orch:host/client.py` lines 193–201).

**Verbs the Orchestrator defines.** `commands.py` changed in no verb
rc9 → main; main → lane removed only `answer-decision`;
`wp_lifecycle.py` is identical in all three states.

| Verb | Called by the loop? | rc9 | main | lane |
|---|---|---|---|---|
| `contract-version`, `mission-state`, `list-ready`, `resolve-workspace`, `start-implementation`, `start-review`, `transition`, `append-history` | yes | ✓ | ✓ | ✓ |
| `accept-mission` | no | ✓ (experimental) | ✓ | ✓ |
| `merge-mission` | no (dead code) | absent; renamed `consolidate-mission`, gated behind `SPEC_KITTY_ORCHESTRATOR_EXPERIMENTAL` | absent | absent |
| `answer-decision` | no | ✓ | ✓ | withdrawn |
| printed `spec-kitty merge --mission` | shown to the user | no such command | not registered | not registered |

The loop never sends the `transition` flags
`--[no-]subtasks-complete` and `--[no-]implementation-evidence-present`.
The fields `mission-state` produces were not traced.

**[Interpretation]** The protocol can run against all three states. A
run can reach "all done", not a landed Mission: it never accepts or
consolidates.

**[Hypothesis]**, supported by reading, not run: accept and consolidate
would refuse an orchestrator-driven Mission, for two reasons. Every
call carries one actor, so implementer and reviewer are equal, and Core
requires the approver to be "provably independent of every implementer
identity" (`rc9:src/specify_cli/status/review_roles.py::independent_of_implementers`,
used by `consolidation/preflight.py::_independent_reviewer_confirmed`;
refusal `REVIEW_NOT_INDEPENDENT`). And the reviewer is looked up on the
latest transition into `approved`, which the Orchestrator never makes
(`in_review → done`). Against: whether `done` from `in_review` is
projected as an approval elsewhere was not traced.

### Policy declaration and autonomy flags

**[Verified]** Agents are launched with `--dangerously-skip-permissions`
(`orch:agents/claude.py`), `--full-auto` (`orch:agents/codex.py`) and
`--yolo` (several invokers; **[Observed]** gemini, qwen, kilocode,
copilot, and letta for implementation only). **[Observed]** The
invokers for cursor, augment, opencode and pi pass none of the three. **[Verified]** Core's `orchestrator_api/envelope.py`
lists `--dangerously-skip-permissions` among banned flags.

**[Observed]** The declared policy sends `dangerous_flags=[]` and
`network_mode="none"`. Nothing enforces `network_mode`. `agent_family`
is "claude" whichever agent runs. Core rejects a declared banned flag
and records the policy; "The policy object is a declaration by the
caller. It is recorded, not verified." (**[Reused]** Hidden Treasure
CC-10, Core `b7b31eceeb`; the same validation is present at main).
**[Interpretation]** Core's record of an orchestrator run says "no
dangerous flags" for runs that used them.

### Overlap with Core, and who decides

| Capability | Orchestrator | Core | Who decides | Can they disagree? |
|---|---|---|---|---|
| Which WP is next | list-ready order, then orphans | advisory `list-ready`, `next`'s `preview_claimable_wp`, in-lock `dependency_ready` | Core's in-lock guard | Yes in ordering; a bad claim is refused **[Interpretation]** |
| Claim and workspace | `start-implementation`; a detached worktree if the path is missing | `_start_implementation`, sharing `start_implementation_status` | Core | The fallback `git worktree add --detach` is outside Core's lane model **[Interpretation]** |
| Starting the implementer | spawns the harness CLI | none | the Orchestrator alone | Policy overlaps: Core's banned list against the provider's argv |
| Committing work | `git add -A; git commit` in the lane worktree | safe-commit for bookkeeping | no one: the provider's `add -A` | Yes: not scoped to `owned_files`, which Core's evidence axis later judges **[Interpretation]** |
| Review verdict | exit code; same prompt; stdout tail as feedback | checks the shape of `ReviewResult`; independence at accept and consolidate | the Orchestrator decides the verdict | Yes: Core records an exit status as a review |
| Rework | `in_review → in_progress` and re-run | `move-task`, review-cycle doctor | Core for legality | Low |
| Orphan recovery | adopts resumable lanes; forces `in_review → for_review` by actor match | claim release, doctor | Core for legality; the provider decides takeover with `--force` | Yes: two orchestrators with the same `--actor` in different clones **[Hypothesis]** |
| Terminality | `blocked` counts as terminal | `TERMINAL_LANES = {done, canceled}`; `blocked → in_progress` allowed | Core | Yes, in meaning |
| Landing | not called (dead `merge_mission`) | `orchestrator-api consolidate-mission`: "merges lanes with no claim and no gate behind it (and no rollback)", no `acquire_merge_lock`, experimental; and `spec-kitty consolidate` | `consolidate` is the supported route | The second landing executor is Core's; the Orchestrator does not call it |

### README against code

**[Observed]**

| README or SECURITY-POSITION claim | Code |
|---|---|
| "Integrates with spec-kitty **exclusively** via the versioned `orchestrator-api` CLI contract" | True for workflow state; it also runs `git add`/`commit` and may run `git worktree add` |
| "transitions each WP through `planned → claimed → in_progress → for_review → done`" | Also uses `in_review` and `blocked` |
| "6. Accept the mission when all WPs are done" | Not done; prints `spec-kitty merge --mission` |
| "`abort` Records the run as aborted" | Records nothing, stops nothing |
| "Optional YAML config at `.kittify/orchestrator.yaml`" | **[Verified]** reads `.kittify/orchestrator.toml` |
| "detects installed agents automatically at startup" | No startup path calls `detect_installed_agents` |
| "13 canonical JSON fixtures ... Both the host and provider test suites use these" | 14 fixtures; no host use found |
| "`orchestrator-api` contract ≥ 1.3.0" | Accurate as a floor, with no major-version ceiling |
| SECURITY-POSITION (2026-02-18): "Core does not set external AI CLI approval/sandbox/network flags" | The provider sets them (see above) |

No TODO, roadmap or spec exists in the repository.

## Earlier claims re-checked

Every re-check the four reports made of earlier records. "Holds" means
the report found the claim true at that state.

| Claim | Where made, revision read | rc9 | main | lane | Citation |
|---|---|---|---|---|---|
| "holds no hardcoded per-type knowledge" | Core `docs/architecture/mission-type-resolution.md` line 43 (**[Verified]** at main; present at all three) | does not hold | does not hold | does not hold | `_GUARD_TABLES` **[Verified]**; `MISSION_TYPE_SOFTWARE_DEV` branches in `src/runtime/next/runtime_bridge.py` (rc9 813, 1125, 1424; lane 803, 1109) |
| "Built-in dispatch logic is hard-coded to these keys" | Core M2.md line 27, quoting a reference page (2026-11-28) | **[Reused]**, not re-checked | | | — |
| "a generic step-graph interpreter over the loaded definition, with guard tables for the four built-in types only" | [Event Horizon findings](../operation-event-horizon/findings.md), read Core `23278d89` | holds, with three qualifications | same | guard-table half holds; interpreter over a linearised chain | Qualifications: the interpreter is not the only decider (WP iteration, board shortcuts, type-gated phases); "loaded definition" is the runtime YAML or recorded definition; step-id and type-id branches outside `runtime_bridge_cores.py` |
| "Core, from one hard-coded machine of 11 state classes with no Mission Type input" | Event Horizon findings, read Core `23278d89` | holds for edges and machine guards | same | same | `_STATE_MAP` (11 classes); `GuardContext` has no type field. Qualify "one": the Events table sets `force` on backward moves. Qualify "no Mission Type input": type enters the `in_progress→for_review` CLI gates |
| "nine displayed lanes plus `genesis` and `uninitialized`"; "Eleven `Lane` members and 29 edges" | Core M3.md ("head" of 2026-11-28) | holds | holds | holds | Line citation `status/models.py:58-60` is offset (54–58 at rc9). Events `status.Lane` has 10 members |
| Step ids "imply work packages, lanes and the commit gate" | Keystone K13, `open-kitty/spec-kitty-charter` branch `op/keystone-charter-coherence`, `keystone-architectural-coherence-2026-12-20.md` | partly: `wp_driven` from step id; `code_producing` is an authored capability with a type-id fallback | same as rc9 | holds for the commit and pre-review gates | `lane:src/kernel/mission_runtime_shape.py` `_IMPLEMENT_STEP_ID`. Lanes are not implied at the machine level, which takes no step input |
| No `[charter]` extra; nothing in `src/` uses `openkitty-charter-client` | Forward Bearings Core (Core branch `ops/forward-bearings-core`), read the lane at `e2443af9` | holds | holds | holds | `pyproject.toml`; grep |
| 28 `"software-dev"` literals in `src/runtime` + `src/specify_cli/runtime` on main; 9 on the lane | Forward Bearings Core | 28 | 28 | 9 | grep |
| `review/antipattern_checklist.py` survives; `glossary`, `calibration` gone | Forward Bearings Core | | | holds | lane tree |
| Execution engine "untouched by Saving Grace" | Forward Bearings Core | | | holds at module level (+7/−119) | guarantees not re-traced |
| `charter context` answered by the provider only | Forward Bearings Core | | | holds; also a governed project gets only `CHARTER_CLIENT_MISSING` | `governance_provider.py::_ask` |
| Dispatch profile recorded `profile_verified: false`, attributed to WP08 | Forward Bearings Core | | | already present, WP08 planned | `invocation/executor.py::invoke` |
| Harness command delivery "broken on the lane until WP09" | Forward Bearings Core | | | not confirmed: tests not run | — |
| `.kittify/doctrine/**` absent from the incumbent-paths list | Forward Bearings Core | | | partly: absent from the spec list; notice not implemented | spec |
| Runtime decision inputs and RACI disappear | Forward Bearings Core | | | holds for RACI; `next --answer` not checked by this report | `raci.py` deleted |
| Template override tier and `profiles *` disappear | Forward Bearings Core | | | holds | `resolver.py` −748; `profiles_cmd.py` deleted |
| Service vendoring stays | Forward Bearings Core | | | holds (`service.py` = rc9) | — |
| "Retained slice shrinks to about 1,100 lines" | Saving Grace `research/post-spec-squad.md` line 56 (planning) | | | referent not established: 524 lines moved; about 874 with the new seams | **[Hypothesis]** a pre-cut estimate |
| The second landing executor has no claim, gate, rollback or merge lock, and is opt-in | Unshackled Kitty F6 (`research/unshackled-kitty` at `0c5f0de8`, Core `dfb06b81`) | holds | holds | holds | `orchestrator_api/consolidation.py` line 692; no `acquire_merge_lock`; `experimental.py` |
| "`spec-kitty-orchestrator` calls `merge-mission`; core registers `consolidate-mission` and no alias" | Core M6.md (2026-11-28) | holds as text; the call is dead code | same | same | live drift: printed `spec-kitty merge` |
| "(4.1k lines, 12 tool adapters, last commit 2026-10-23)" | Core M6.md | 4,125 lines; 11 adapters now; last commit 2026-12-18 | | | earlier count not checkable |
| API "re-implements the claim … sharing only the status core" | Core M6.md §5.5 | partly superseded: status-level claim shared | same | same | `start_implementation_status`; agrees with CC-06 |
| Executor supervision "is not in core at all"; "stopping a running agent (absent)" | Core M6.md §1, §7, §11 | holds | holds | holds | also absent in the Orchestrator |
| 27 verbs; `CONTRACT_VERSION` 1.35.0; policy "recorded, not verified" | [Hidden Treasure CC-10](../hidden-treasure/existing-capabilities-core.md), Core `b7b31eceeb` | 27 verbs; 1.40.0 | 27; 2.0.0; validation unchanged | 26 | `_COMMAND_TABLE`; `envelope.py` |
| The only workflow is `publish-pypi.yml` | Clean Sweep `inventory.md` O1 | superseded: now `release.yml`; "no test workflow" holds | | | Orchestrator `.github/workflows/` |
| README "contract ≥ 1.3.0" against Core 2.0.0 looks stale | coverage notes (Core) | true as text; not a refusal | passes | passes | `orch:host/client.py` |
| RC9 refuses the Orchestrator's repository | coverage notes (Wayfinder), from [Front Door handover](../operation-front-door-2026-12/evidence/source-custodian-lab-handover.md) line 153 | true about governing the repository (`.kittify` at 2.0.1); the runtime handshake passes | | | `.kittify/metadata.yaml`; `rc9:src/specify_cli/compat/safety_modes.py` |
| `merge-mission` call is stale | coverage notes | true; dead code | | | §The contract with Core |
| Saving Grace withdraws `answer-decision` | coverage notes | | | holds | `commands.py`, `envelope.py`, `runtime_next.py` |
| Forward Bearings holds "findings concerning Orchestrator" | the original commission | — | — | — | 0 `orchestrat` matches in Wayfinder's Forward Bearings records; the findings are in Hidden Treasure, Unshackled Kitty and M6 |
| `built-in.source.yaml` is tracked and ships in the wheel | `lane:packs/README.md` | | | does not hold: file deleted | lane tree |
| "never against a manifest looked up by mission-type name" | `lane:src/runtime/next/runtime_bridge_io.py::gather_artifact_presence` comment | | | true for manifests; `evaluate_guards_strict` still prefers a chain chosen by type name (line 891) | — |

## Reproduction with the released RC9

Added on 20 December 2026, after the page was compiled, by the
coordinating session. **[Reproduced]** means: run once with the
installed Spec Kitty CLI 4.0.0rc9, in a new git repository in the
session's scratch directory. Nothing from the examined checkouts was
run, and no examined repository was touched.

**Setup.** `spec-kitty init`, then a software-dev Mission with two work
packages, WP02 declaring `dependencies: [WP01]`. After
`agent mission finalize-tasks`, both were `planned`.

**Control, in a copy of the project.**

| Command | Result |
|---|---|
| `agent tasks move-task WP02 --to in_progress` | refused, `invalid_transition`: "Transition planned -> claimed blocked: unsatisfied dependencies (force with reason to override)" |
| `agent tasks move-task WP02 --to claimed` | refused, the same message |

**The path through `blocked`.** No `--force` on any command.

| Step | Command | Result |
|---|---|---|
| 1 | `agent tasks move-task WP02 --to blocked --note probe` | success: `planned` to `blocked` |
| 2 | `agent tasks move-task WP02 --to in_progress` | success: `blocked` to `in_progress`. The event records `force: False`, reason "move-task: blocked -> in_progress". In `status.json`, WP01 is `planned`, WP02 is `in_progress`, `force_count` 0 |
| 3 | `agent tasks validate-workflow WP02` | `"valid": true`, no errors, no warnings |
| 4 | `agent status validate` | "Result: PASS" |
| 5 | After a commit and `mark-status T002 --status done`: `agent tasks move-task WP02 --to for_review` | refused: "no implementation commit since claim in the repository root checkout beyond <no recorded claim base>. Commit the work first, or pass --force" |

**Read against the source at rc9 `5876f31f`.**

- `src/specify_cli/status/wp_state.py` l.644-656: `BlockedState`
  allows `in_progress` and `canceled`, and defines no guard.
- `tests/specify_cli/status/test_wp_state.py` l.700-722: the
  dependency guard is tested on two "entry edges" only, `planned` to
  `claimed` and `claimed` to `in_progress`, as FR-012 of the
  fsm-write-path-integrity Mission.
- The same test file lists `blocked` to `in_progress` as a legal move
  (l.657), and `tests/specify_cli/cli/commands/agent/test_tasks_transition_core.py`
  l.631 names `--to in_progress` as the way to resume from `blocked`.
  So the move is intended. No test was found that applies the
  dependency or claim checks to it.

**The doctor's advice, in the control copy.**

| Command | Result |
|---|---|
| `agent tasks move-task WP01 --to claimed` | success |
| `agent tasks move-task WP01 --to planned --note "release claim"` | refused: "'planned' is not reachable from 'claimed'. Legal targets from 'claimed': --to blocked, --to canceled, --to in_progress." |

`src/specify_cli/status/doctor.py::check_stale_claims` advises
releasing a stale claim by moving it back to `planned` (read in code,
l.257; the doctor was not run).

**The Orchestrator's declared policy, re-read.** **[Verified]**, not
run. Orchestrator `55df93b1`:

- `src/spec_kitty_orchestrator/cli/main.py` l.37-46 declares
  `dangerous_flags=[]` and `network_mode="none"`.
- `agents/claude.py` l.26 passes `--dangerously-skip-permissions`;
  `agents/codex.py` l.26 `--full-auto`; `--yolo` in `gemini.py` l.31,
  `qwen.py` l.25, `kilocode.py` l.25, `copilot.py` l.43 and `letta.py`
  l.28.
- `tests/test_agent_invokers.py` l.35, l.43 and l.123 assert those
  flags are in the command line.
- Core rc9 `src/specify_cli/orchestrator_api/envelope.py` l.327-334:
  `BANNED_FLAGS` holds `--full-auto`, `--yolo`,
  `--dangerously-bypass-approvals-and-sandbox` and
  `--dangerously-skip-permissions`. Line 461 rejects one only when the
  caller declares it.
- Core rc9 `docs/guides/how-to/collaboration/run-external-orchestrator.md`
  l.19: "This is the supported automation model". It names
  `spec-kitty-orchestrator`.
  `docs/guides/tutorials/orchestrator-quickstart.md` is marked
  `doc_status: active`. `SECURITY-POSITION.md` l.9 says autonomous
  orchestration "is optional".
- The package index lists 0.1.2 as the latest published version. The
  pin is 0.1.3. Version 0.1.2 was not read.

**What became of the two.** **[Relayed]** by the dispatcher on 20
December 2026.

- The path through `blocked` is filed, at the Operator's instruction,
  as [open-kitty/spec-kitty#8382](https://github.com/open-kitty/spec-kitty/issues/8382).
  This session did not file or read the issue.
- Of the Orchestrator the Operator said: "It is not a 4.x commitment
  yet." The declared policy is held as an integrity finding against the
  Orchestrator, and Core's documentation above as a discrepancy with
  that standing. Nothing is filed for either.

## What was not established

- **Almost nothing was run.** Every behaviour on this page is read from
  code, except the section above: refusals, exit codes, traces and
  compatibility. No tests were run.
- **Events 12.x.** main pins `spec-kitty-events>=12.0.0,<13`; no 12.x
  source was available. Every Events-side statement (L6, L7, the wire
  force rule) holds for rc9 and the lane only.
- **The lane's base.** `bd614669` is not in the examined repository, so
  main → lane figures mix Saving Grace with main-only changes.
- **Two behaviours read from code, unverified by running**
  **[Observed]**, flagged by the lifecycle report:
  - `planned → blocked` and `blocked → in_progress` are both edges
    without a guard (`BlockedState`, `wp_state.py` line 644).
    **[Interpretation]** `planned → blocked → in_progress` reaches
    implementation without the claim, workspace-context or dependency
    guards. `agent action implement` refuses a `blocked` WP;
    `move-task --to in_progress` does not, as far as traced.
    **[Hypothesis]** an unintended bypass; tests not checked.
  - The stale-claim doctor advises "release the claim (move back to
    planned)" (`status/doctor.py` line 257), but `claimed→planned` is
    not an unforced edge (`ClaimedState.allowed_targets`: in_progress,
    blocked, canceled); the move needs force.
- **Mission Types.** The built-in pack digest at `a79c363` was not
  recomputed; main's wheel was not built. `_workflow_runtime_template`
  was not traced past its signature. Whether `accept.md` resolves for
  research at rc9 was not traced. Which readers still consume the
  lane's in-package `missions/*/mission.yaml` was not established.
  Counts marked "~" are approximate.
- **Lifecycle.** `orchestrator_api/wp_lifecycle.py` and
  `agent status emit` were traced only to their entry into the shared
  pipeline. Whether FR-013's refusal exists elsewhere at the lane, or
  is still to come, was not established. `migration/rebuild_state.py`
  was read at rc9 only.
- **Saving Grace.** Whether `next` consults the provider before or
  after the run advances (FR-017) was not traced. The command-shell
  state (WP09), the `next --answer` removal in the runtime, and
  lane-worktree retirement outside consolidation were not traced. The
  Forward Bearings guarantees (rollback, approval stamp, origin
  freshness) and review independence were not re-traced. The referent
  of "about 1,100 lines" was not established. Line counts are physical
  lines.
- **The Orchestrator.** No orchestration was driven. The
  `REVIEW_NOT_INDEPENDENT` outcome is a hypothesis. The fields
  `mission-state` produces, and whether `in_review → done` is projected
  as an approval, were not traced. The clone has no history, so when
  `merge-mission` stopped being called, and whether there were 12
  adapters in October, cannot be said. Whether the lane's 2.0.0 ledger
  rewrite is a rebase artefact or intended, and whether it conflicts at
  merge, is open. Whether the lane's governance removal stops
  `mission-state` or `list-ready` in a project with no supplied Mission
  Type was not established. The effect of rc9's UNSAFE classification
  of mutating verbs under a schema mismatch was not traced.
