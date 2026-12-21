# Core: how Mission Types are loaded, interpreted and instantiated (rc9, main, lane-a)

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Delegate report, Operation Clockwork implementation archaeology, commission section 2 (first half).

## 1. Profile and what I read

- **Profile loaded (self-loaded route):** `spec-kitty profiles show python-pedro` with the released RC9 CLI, run in /home/user/wayfinder. Applied: the role "implementer", the primary focus (Python 3.12+, pydantic models, dataclasses, pathlib), and the avoidance boundary ("Architectural decisions"). This report therefore traces code and states the verdicts the task asks for as readings of the source. It makes no architectural recommendation. The profile's TDD and quality-gate directives do not apply, because nothing was run.
- **Pinned checkouts:** rc9 `5876f31f`, main `0a610f50`, lane-a `059b20c3` (paths per brief-common.md).
- **Built-in pack content:** none of the three repositories tracks it. rc9 and main pin it in `packs/built-in.source.yaml` to open-packs `a79c36318b7a506ca2ab26d74705c5e3e406004f`; the line is identical in both states ([Observed] rc9 and main `packs/built-in.source.yaml` line 6). That commit is not in the local open-packs clone. I read the tree that the released RC9 wheel ships (`/opt/spec-kitty-cli/lib/python3.13/site-packages/packs/built-in/`, `spec_kitty_cli-4.0.0rc9.dist-info`). [Interpretation] The wheel tree equals the pin because rc9 `hatch_build.py` (docstring lines 1-16) builds `packs/built-in` from the pin and verifies it. I did not recompute the digest.
- **Lane-a fixture definitions:** `tests/_support/fixtures/open_packs/138e9173…/missions/{software-dev,research,plan}/*.mission-type.yaml`. These are test data, read only to see the authored shape that lane-a consumes.
- **Other documents:** the commission (sections 2 and 7); Saving Grace `spec.md` and `research.md` on origin/planning (FR-003, R-10); Wayfinder `docs/research/operation-event-horizon/findings.md` (working tree at `fef95c4`); Core main `docs/reports/architecture-recovery-assessment/2026-11-28/mechanisms/M2.md` and `M6.md` (headings and guard rows only).
- **Method:** grep, sed and git diff only. Nothing in the checkouts was imported or run. One helper of my own, `/tmp/claude-0/s/050426965370/scratchpad/archaeology/pedro_tools/classify.py`, was run with `python3 -I` over the source files as text. It sorts literal hits into rough buckets with a tokeniser; I then corrected those buckets by hand (section 6).

## 2. Loading: where definitions live and how they are found

### 2.1 rc9 (and main for every Mission without a recorded definition)

There are three parallel definition surfaces for each built-in type. Each has its own reader.

| Surface | Location | Reader | What it carries |
|---|---|---|---|
| Runtime step graph | pack `missions/<type>/mission-runtime.yaml` (sidecar), else `mission.yaml` | `runtime.next.runtime_bridge_io::_runtime_template_key` → `_resolve_runtime_template_in_root` → `load_mission_template_file` | `mission.key`, `steps[]` (id, title, `depends_on`, `prompt_template`, `agent-profile`, `contract_ref`) |
| Type descriptor and governance profile | pack `missions/mission_types/<id>.yaml`, `missions/<type>/governance-profile.yaml`, `mission-steps/<type>/<step>/step.yaml` (`in_action_sequence`), `actions/*/index.yaml` | `charter.activation.mission_type_profiles::resolve_mission_type_context` (rc9 line 644), `MissionTypeProfileRepository` (built-in → org → project overlay) | `action_sequence`, governance selections, `template_set` |
| Legacy configuration | `src/specify_cli/missions/<type>/mission.yaml` (in the package) | `specify_cli.mission::Mission` / `get_mission_by_name` | phases, artifacts, commands and prompts, validation checks |

- [Observed] Built-in pack root: `SPEC_KITTY_PACKS_ROOT/built-in`, otherwise an ancestor walk to `packs/built-in/`. If neither exists it fails closed with `PackRootNotFound` (rc9 `src/charter/offering/pack_paths.py` docstring lines 18-33; `runtime_bridge_io.py::resolve_builtin_missions_root` lines 166-178).
- [Observed] The tier order for the step graph is: explicit → env → `.kittify/overrides/missions` → `.kittify/missions` → org roots → project-config packs → then **built-in before user-global for `software-dev`, user-global before built-in for every other type**: `tiers = project_tiers + [builtin_tier, global_tier] if mission_type == MISSION_TYPE_SOFTWARE_DEV else project_tiers + [global_tier, builtin_tier]` (rc9 `runtime_bridge_io.py::_runtime_template_key` line 676; main line 677).
- [Observed] When no tier matches, the function returns the bare key ("Fallback: let runtime resolve mission key via mission.yaml discovery"). `start_mission_run` then calls `load_mission_template(template_key)` (rc9 `_internal_runtime/engine.py::start_mission_run` line 215).
- [Observed] In a non-built-in tier, `mission-runtime.yaml` is preferred over `mission.yaml` (rc9 `runtime_bridge_io.py::_resolve_runtime_template_in_root` lines 627-640).
- [Observed] A custom type can come from project `.kittify/missions/<key>/`. It is validated by `mission_loader.validator::validate_custom_mission` (rc9 line 70), which rejects the four built-in keys (`RESERVED_BUILTIN_KEYS`, rc9 `_internal_runtime/discovery.py` lines 41-48).
- [Observed] The type key a running Mission uses is `meta.json` `mission_type`, read by `specify_cli.mission::get_mission_type`. It returns `""` and never defaults (rc9 `mission.py` lines 646-665). The bootstrap reads it from the primary metadata directory (rc9 `runtime_bridge.py::_dn_bootstrap` line 900).

### 2.2 main: a second path, a project-supplied, recorded definition

- [Observed] main adds `src/runtime/next/mission_definition.py` (370 lines, absent at rc9). Its module docstring says: "Core does not own Mission Type definitions … `load_mission_definition` reads exactly one such directory. It does no discovery, no layering, no selection and no activation". The format is `<id>.mission-type.yaml` with `steps/…prompt.md` (`DEFINITION_SUFFIX`, `SUPPLIED_DEFINITIONS_DIR = .kittify/mission-types`, `FROZEN_DEFINITION_DIRNAME = "mission-type"`).
- [Observed] Creation consults it: `definition = supplied_definition(governance_root, mission or "software-dev")`. Without a supplied definition, the rc9 activation path is used (main `core/mission_creation.py` lines 666-677).
- [Observed] `next` prefers the recorded copy: `_start_new_run` and `_start_ephemeral_query_run` call `_frozen_definition_template` first, and fall back to `_runtime_template_key` only when it returns `None` (main `runtime_bridge_io.py` lines 776-781, 819-835, 847-852).
- [Interpretation] On main, a Mission created without a `.kittify/mission-types/<id>/` directory loads exactly as on rc9. No default path writes that directory (grep for `SUPPLIED_DEFINITIONS_DIR` writers found none in main `src`).

### 2.3 lane-a: the recorded definition only, with no default and no Charter fetch

- [Observed] Deleted on lane-a: `src/charter/` in full, including `offering/missions/*` (−3,499 lines), `_internal_runtime/discovery.py` (−321) and `mission_loader/{validator,registry,contract_synthesis}.py`. `packs/built-in.source.yaml` and `hatch_build.py` are also gone (`git diff --stat 0a610f50 059b20c3`).
- [Observed] Creation: `definition = _require_supplied_definition(governance_root, mission or "software-dev")` (lane-a `core/mission_creation.py` line 692). The helper (lines 268-289) does two things:
  1. It calls `require_provider_input`. In a governed project that call always refuses, because "Core does not yet obtain inputs from a provider, so a governed project gets none" (lane-a `core/governance_provider.py::require_provider_input` lines 203-223).
  2. In an ungoverned project it reads `.kittify/mission-types/<type>/`, or refuses with "no Mission Type is defined by default. Nothing was written."
- [Observed] Running: `_recorded_run_template` raises `MissionDefinitionNotFoundError` when `kitty-specs/<m>/mission-type/` is absent: "it cannot be run" (lane-a `runtime_bridge_io.py` lines 503-514). `get_mission_by_name` always refuses (lane-a `mission.py` lines 417-431).
- [Observed] Lane-a `packs/README.md` still says `built-in.source.yaml` is tracked and "ships in the wheel", but the file is deleted. That is stale text on the lane.
- **Answer to the task's lane-a question.** [Observed] Once the local engine is removed, definitions come only from a directory that the operator placed in `.kittify/mission-types/<id>/`, copied into the Mission at creation. [Observed] The Charter service is not a source yet: a governed project is refused at creation. [Direction-adjacent, from the Saving Grace spec, which is in flight and not a Wayfinder decision] spec.md line 59: "Core bundles no definition and has no default source"; line 305: "An ungoverned user obtains a Mission Type definition from a published Open Packs artefact by hand. Core does not fetch it."

## 3. Interpretation: what the code acts on, and the generic core

### 3.1 The generic part: a step-graph planner (all three states)

- [Observed] `plan_next` is mission-agnostic. Its order of checks is: blocked reason, then template drift, then pending decisions, then DAG traversal (`_resolve_next_unified_step`: first step in template order that is not completed, not issued, and has every `depends_on` completed), then `terminal` when none remain. A step whose dependencies are unmet yields `blocked` (rc9 `_internal_runtime/planner.py::plan_next` lines 347-500 and `_resolve_next_unified_step` lines 272-309).
- [Observed] Lane-a keeps the same traversal as `_resolve_next_step` (lane-a `planner.py` lines 38-57). Removed on lane-a: audit steps, RACI and `requires_inputs` (input-keyed `decision_required`) (lane-a `schema.py::PromptStep` lines 210-230 against rc9 lines 348-383).
- [Observed] Binding to the run: `start_mission_run` freezes the template bytes to `run_dir/mission_template_frozen.yaml` and records `template_hash` (rc9 `engine.py::_freeze_template` lines 150-167; `start_mission_run` lines 202-258).

### 3.2 What the bridge acts on instead of the definition

The planner returns a `step_id`. Everything around it (`runtime/next/runtime_bridge*.py`, `decision.py`) decides on step-id or type-id literals:

| Mechanism | Key | Citation (rc9; lane-a where it still exists) | Class |
|---|---|---|---|
| WP-iteration steps | step ids `implement`, `review` | `runtime_bridge_decision_mapping.py::_WP_ITERATION_STEPS` line 66, `_is_wp_iteration_step` line 72; lane-a lines 63-64 | behavioural, type-independent |
| Mapping a state to an action | `if state == "implement"` → claimable WP and worktree; `"review"` → `for_review` WP; `"done"` → `accept` | `decision.py::_state_to_action` lines 726-743; lane-a lines 587-601 | behavioural |
| Step aliases | `_STATE_ALIASES` maps research steps (`gathering`→`implement`, `synthesis`→`review`, `output`→`accept`, `scoping`→`specify`, `methodology`→`plan`) and others onto software-dev command templates | rc9 `decision.py` lines 599-612; **deleted on lane-a** | behavioural fallback |
| Guard tables | `_GUARD_TABLES = {"research", "documentation", "software-dev", "plan"}`, each an `if step_id ==` chain | rc9 `runtime_bridge_cores.py` lines 859-864, chains lines 589-845; lane-a line 858 (unchanged) | behavioural, per type and per step |
| Unregistered type | blocking outputs from a manifest (rc9 and main) or from the definition (lane-a); otherwise raise, then degrade to `[]` | `evaluate_guards_strict` rc9 lines 867-904; lane-a lines 866-903 | generic fallback |
| Never-rewind gate | `if inputs.mission_type != MISSION_TYPE_SOFTWARE_DEV: return None` | rc9 `runtime_bridge.py::_dn_never_rewind_gate` line 813; lane-a line 803 | type branch |
| Finalized-board front phase | software-dev: any non-authoritative run; others: `success` on an untouched run only | rc9 `_front_phase_applies` line 1125; lane-a line 1109 | type branch |
| Non-WP pre-advance guard | rc9: software-dev only; main: software-dev **or** a recorded definition; lane-a: all | rc9 line 1424; main lines 1426-1427; lane-a line 1394 | type branch (rc9) → general (lane-a) |
| Composition dispatch (StepContractExecutor) | step is in the type's `action_sequence` (from Charter), or the step declares `agent_profile`/`contract_ref` | `runtime_bridge_composition.py::_should_dispatch_via_composition` lines 119-168; **deleted on lane-a** (file shrinks to 93 lines) | data-driven predicate |
| WP-advance guard in the composed path | `action in ("implement","review") and (mission == "software-dev" or snapshot.wp_driven)` | `runtime_bridge_composition.py` line 509 | type and step branch |
| Analysis currency | step id `analyze` (`ANALYZE_STEP_ID`) | `runtime_bridge_cores.py` line 108; `runtime_bridge_io.py::mission_declares_analyze_step` (lane-a line 1060) | step branch, any type |
| Requirement grammar | `if mission_type == "research"` | `runtime_bridge_cores.py` lines 238 and 387 (lane-a 237, 386) | type branch |
| Next-command hint | `family_is_software_dev=…` → accept or consolidate | `runtime_bridge_query.py` line 560 (lane-a 500) | type branch |
| Code-producing capability | rc9/main: Python table `BUILTIN_TYPE_CAPABILITIES`; lane-a: definition declares an `implement` step | rc9 `charter/offering/missions/capabilities.py` lines 39-42; lane-a `mission_definition.py::code_producing` line 126 → `kernel/mission_runtime_shape.py::step_ids_declare_wp_iteration` | table → step-name rule |

### 3.3 Definition fields: used or ignored

- [Observed] rc9 `PromptStep` holds `id, title, description, prompt, prompt_template, expected_output, requires_inputs, depends_on, raci, agent_profile, contract_ref` (rc9 `schema.py` lines 348-383). The bridge then reads the prompt from a command template resolved by `{state}.md`, not from `prompt_template` (rc9 `decision.py::_template_state_action` lines 669-707), unless the step is composed.
- [Observed] The legacy `src/specify_cli/missions/*/mission.yaml` declares workflow phases, `validation.checks` and `commands.*.prompt` (rc9 `missions/software-dev/mission.yaml`). The decision path does not use them: no `_state_to_action`/planner hop reads them. [Interpretation] They serve artifact inventories, for example `core/worktree.py` lines 58-69.
- [Observed] main and lane-a `MissionDefinition` consumption:
  - Used: `id`, `title`, step `id/title/description/prompt/guidelines`; `expected_output_artifacts[].blocking` (blocking outputs); `template_path` (spec and plan scaffolds); `requires_substantive_spec`.
  - `to_template()` makes the steps a **linear chain** (`depends_on=[previous]`). No authored dependency structure survives (main and lane-a `mission_definition.py::MissionDefinition.to_template`).
  - Kept but not interpreted: `substeps` ("The executor does not interpret them", field comment); `role`; `expected_input_artifacts` (patterns are used only for presence detection); `content`; `path_conventions`. Grep found no consumer of `.role`, `.substeps` or `.content` in lane-a `src` outside the module.
  - `on_demand_steps` are listed by `mission_type.py` (lane-a line 93) and resolvable by `step()`, but `to_template()` never schedules them.

## 4. Instantiation: what is created and what binds the run

| | rc9 | main | lane-a |
|---|---|---|---|
| Type recorded | `meta.json` `mission_type` = `mission or "software-dev"` (`core/mission_creation_meta.py` line 165) | same | same (lane-a line 165) |
| Definition copied into the Mission | none | `kitty-specs/<m>/mission-type/` **only if** the project supplied one (`mission_creation_scaffold.py` lines 320-322) | always; creation refuses otherwise (`mission_creation_scaffold.py` lines 259-263) |
| Revision or provenance | none at creation; at first `next` the run freezes the resolved YAML and its sha256 (`engine.py` lines 150-167). `feature-runs.json` maps the mission id to the run (`runtime_bridge_io.py::get_or_start_run`) | the same, plus for recorded definitions a `template_path` of `"<dir>/mission-type#<digest>"` (main `runtime_bridge_io.py` line 822) | the same as main. The digest is a sha256 over the files the definition names (`mission_definition.py::_Reader._digest`). **No source revision** (pack commit or Charter revision) is recorded: `freeze_definition` copies files only |
| What binds a running Mission | run snapshot + frozen run template; the type key is re-read from meta on each call | the same; prompts and guards **re-read** `kitty-specs/<m>/mission-type/` on each call (`decision.py` line 752, `prompt_builder.py` line 198, `runtime_bridge_io.py` line 1750) | the same as main |

- [Observed] For a recorded definition, the drift check is off. `existing_template_path` returns `None` when `snapshot.template_path` does not exist on disk (lane-a `engine.py` lines 254-259), and `"…/mission-type#<digest>"` is not a file path.
- [Interpretation] The step **order** is therefore bound to the run's frozen copy, but step **prompts and blocking outputs** come from the mutable `kitty-specs/<m>/mission-type/` directory in the repository. Saving Grace FR-003's sentinel test covers editing the *project* copy (`.kittify/mission-types/`), not the Mission's own copy (spec.md line 239).

## 5. Steps, actions and work packages

- [Observed] A step iterates work packages because of its **id**. `_is_wp_iteration_step` is a test for membership of `{"implement","review"}` (rc9 `runtime_bridge_decision_mapping.py` lines 66-74). On such a step with `success`, the dependency gate asks `_guards._should_advance_wp_step` and stays in the step while WPs remain (rc9 `runtime_bridge.py::_dn_dependency_gate` lines 1307-1360).
- [Observed] `_should_advance_wp_step` branches on `step_id == "implement"` / `"review"` against `Lane` values (rc9 `runtime_bridge_guards.py` lines 152-166).
- **Hand-off:** the lane semantics in this guard (`Lane.FOR_REVIEW`, `Lane.APPROVED`, acceptable endings) are covered by the Work Package lifecycle delegate.
- [Observed] Worktrees and lanes are implied by the step name: `_implement_state_action` resolves `resolve_workspace_for_wp(...).worktree_path` (rc9 `decision.py` lines 615-647). The lane-a definition format has no field that says a step iterates WPs or needs a worktree (`DefinitionStep`, lane-a `mission_definition.py`).
- [Observed] The commit gate: lane-a `review/gate_bindings.py::_code_producing` (lines 63-79) and `tasks_parsing_validation.py::_is_code_producing` (line 1195) both use `definition.code_producing()`. That is true when a step id equals `implement` (Saving Grace research R-10: "the property the executor already keys on: the `implement` / `review` step ids"). In rc9 the same gate came from a table keyed by type id (rc9 `tasks_parsing_validation.py` lines 1172-1186 → `code_producing_for`, table in `capabilities.py` lines 39-42).
- [Observed] Actions: in rc9 and main a step is "composed" (run through `StepContractExecutor` with step-contract YAML) when it is in the type's `action_sequence`. That sequence comes from `mission-steps/<type>/<step>/step.yaml` `in_action_sequence: true` (wheel pack: software-dev `specify, plan, tasks, implement, review`; research `scoping, methodology, gathering, synthesis, output`). Lane-a removes this phase: the phases at lane-a `runtime_bridge.py` line 1705 against rc9 line 1965.

## 6. Literal inventory (non-test `src`)

Raw counts of hit lines, given only as the base for the classification below:

| Literal | rc9 | main | lane-a |
|---|---|---|---|
| `"software-dev"` / `MISSION_TYPE_SOFTWARE_DEV` | 153 / 16 | 155 / 16 | 73 / 12 |
| `"research"` / `"documentation"` | 68 / 33 | 68 / 33 | 44 / 8 |
| `"implement"` / `"review"` | 103 / 116 | 104 / 116 | 64 / 88 |
| `"specify"` / `"accept"` / `"analyze"` | 55 / 22 / 21 | 55 / 22 / 22 | 33 / 19 / 11 |

**Classification of `software-dev` hits.** The tokeniser bucketed the hits; I corrected the buckets by reading each non-documentation hit. Full list for rc9 and lane-a; main differs from rc9 by +2 lines (`mission_creation.py` line 676; a message).

| Class | rc9 | lane-a | Examples |
|---|---|---|---|
| (c) docstring, comment, help text | ~55 | ~14 | `mission_create.py` line 892 `help=` |
| import or re-export | 5 | 4 | |
| (a) default parameter `mission_type="software-dev"` (requirement grammar, resolvers) | ~60 | ~30 | `requirement_mapping/grammar.py` lines 80-460; `runtime/resolver.py` lines 298-708 (rc9 only) |
| (a→b) "type absent ⇒ software-dev" fallback with behavioural effect | 11 | 9 | `mission_creation_meta.py` line 165; `mission_creation.py` line 692 (lane-a); `acceptance/summary_core.py` line 374; `core/config.py` line 43 `DEFAULT_MISSION_KEY`; `migration/mission_state.py` line 1568; `mission_creation_events.py` lines 85 and 99 |
| (b) lookup tables keyed by type id | 7 tables | 3 tables | `_GUARD_TABLES`; `capabilities.BUILTIN_TYPE_CAPABILITIES`; `_substantive.py` line 544; `calibration/walker.py` lines 114-293; `mission_step_contracts/profile_defaults.py` lines 27-31; `RESERVED_BUILTIN_KEYS`; `core/config.py` line 39 (display). Lane-a keeps `_GUARD_TABLES`, `_substantive`, `config` |
| (b) behavioural comparisons on the type | 7 | 4 | rc9: `runtime_bridge_io.py` line 676, `runtime_bridge.py` lines 813, 1125 and 1424, `runtime_bridge_query.py` line 560, `runtime_bridge_composition.py` line 509, `core/worktree.py` line 62. Lane-a: `runtime_bridge.py` lines 803 and 1109, `runtime_bridge_query.py` line 500, `worktree.py` line 62 |
| (b) hard-coded path | 2 | 2 | `agent/config.py` lines 345 and 452 `.kittify/missions/software-dev/command-templates` |

**Step-id literals in `src/runtime` (the interpreter).** Every hit was read.

- rc9: 24 `implement` and 20 `review` hits. About 14 are behavioural: `decision.py` lines 729/735/743, `runtime_bridge.py` line 298, `runtime_bridge_io.py` line 1590, `runtime_bridge_composition.py` line 509, `runtime_bridge_guards.py` lines 152/165, `runtime_bridge_cores.py` lines 760/803-811/897, `prompt_builder.py` lines 106/262/432, `next_invocation_lifecycle.py` line 201, `runtime_bridge_decision_mapping.py` lines 64-65/592, `runtime_bridge_query.py` lines 262/287. The rest are docstrings, the `"tasks"` directory name, or a default `current_activity` value.
- rc9 also branches on the step ids of the other built-in types: research `scoping…output`, documentation `discover…accept`, plan `specify/research/plan/review` (`runtime_bridge_cores.py` lines 589-845).
- Lane-a keeps every behavioural `implement`/`review`/`accept`/`analyze` hit and the four per-type guard chains. It loses `_STATE_ALIASES` and the composition branch.

[Interpretation] The literals that drive behaviour concentrate in about six modules of `runtime/next`. The rest are default parameters that carry the requirement-ID grammar of software-dev (FR/NFR/C) and switch to research only on `mission_type == "research"`.

## 7. Traces

### T1: software-dev Mission, `spec-kitty next --agent X --result success`

| # | Hop | rc9 | main (if different) | lane-a (if different) |
|---|---|---|---|---|
| 1 | CLI registration | `cli/commands/__init__.py` line 327 `app.command(name="next")(next_cmd_module.next_step)` | | |
| 2 | Command | `next_cmd.py::next_step` line 297 → `_decide_and_pair` line 448 → `decide_next` lines 124-143 | `_refuse_without_governance` when `--result` is given (main `next_cmd.py` diff +172-192, call at +380) | the same governance preflight |
| 3 | Delegation | `runtime/next/decision.py::decide_next` line 486 → `runtime_bridge.decide_next_via_runtime` line 1909 | | |
| 4 | Merged short-circuit | `_mapping._merged_mission_short_circuit` | | |
| 5 | Bootstrap; type from meta | `_dn_bootstrap` line 835; `get_mission_type(...)` line 900 → `"software-dev"` | | line 890 |
| 6 | Never-rewind gate | `_dn_never_rewind_gate` line 788; **applies only to software-dev** (line 813); answers from the finalized WP board | | line 803 |
| 7 | Get or start the run | `_dn_start_run_and_snapshot` line 1033 → `runtime_bridge_io.get_or_start_run` → `_start_new_run` → `_runtime_template_key` (software-dev: built-in before user-global, line 676) → `engine.start_mission_run` (freezes the template) | `_frozen_definition_template` first (line 847) | `_recorded_run_template` only; no definition ⇒ `MissionDefinitionNotFoundError` (lines 503-514) |
| 8 | Front phase | `_dn_finalized_board_override` line 1130; `_front_phase_applies` software-dev branch line 1125. A finalized board may hand out `implement`/`review` **ahead of the DAG** after the `analyze` currency check | | line 1109 |
| 9 | Dependency gate | `_dn_dependency_gate` line 1287. On `implement`/`review`: `_should_advance_wp_step` (**WP lifecycle hand-off**). Otherwise the software-dev-only `_check_cli_guards` (line 1424) → `evaluate_guards_strict` → `_GUARD_TABLES["software-dev"]` → `_evaluate_software_dev_guards` (`if step_id == "specify"` → spec.md, …) | the gate also runs for recorded definitions, but a definition typed `software-dev` still gets the table entry, **not** its declared blocking outputs (`runtime_bridge_cores.py` line 892 is consulted before `blocking_artifact_names`) | runs for all types (line 1394); the same table precedence (line 891) |
| 10 | Composition | `_dn_composition_dispatch` line 1548: the step is in the Charter `action_sequence` → `StepContractExecutor`; then `_check_composed_action_guard` (`runtime_bridge_composition.py` line 509) | | **removed** |
| 11 | Engine advance | `_dn_decision_materialize` line 1807 → `engine.next_step` → `planner.plan_next` (generic DAG) | | |
| 12 | Step to action | `runtime_bridge_decision_mapping.py` line 1156: `implement`/`review` → `_map_wp_step_decision`, otherwise `_map_non_wp_step_decision` → `decision._state_to_action` (lines 710-745): `implement` → claimable WP and worktree; otherwise a command template `{state}.md` or an alias | a recorded step id returns `state` itself (`decision.py` lines 748-754) before the template lookup | recorded step or `(None, None, None)` (lines 603-610) |
| 13 | Prompt | `prompt_builder._build_template_prompt`: command template | `render_step_prompt` from the recorded definition when present (lines 196-203) | the definition only (lines 94-120) |

### T2: research Mission (built-in type; rc9 and main)

- **Same code as T1:** hops 1-5, 7, 11 and 12. Hop 7 uses the other tier order (user-global before built-in, `runtime_bridge_io.py` line 676).
- **Divergence:**
  - Hop 6: the gate returns `None` (line 813).
  - Hop 8: only `success` on an untouched run (line 1127).
  - Hop 9: the non-WP pre-check is skipped (line 1424, software-dev only). No research step is `implement`/`review`, so the WP branch never fires; the research DAG in the wheel pack declares `scoping, methodology, gathering, synthesis, output, accept`.
  - Hop 10: `scoping…output` are in research's `action_sequence` (step.yaml `in_action_sequence: true`). The step is composed, then `_check_composed_action_guard` → `_GUARD_TABLES["research"]` → `_evaluate_research_guards` (rc9 `runtime_bridge_cores.py` lines 589-603: `scoping`→spec.md, `methodology`→plan.md, `gathering`→source-documented events, `synthesis`→findings.md, `output`→publication gate; any other id → "No guard registered for research action").
  - Hop 12: `accept` is not in the action sequence and has no `accept.md` under research. [Interpretation] `_template_state_action` resolves `accept.md` through `resolve_command(..., mission="research")`; whether that resolves through a shared tier was not traced.
- **Lane-a research:** it runs only if `.kittify/mission-types/research/` is supplied. Hop 9 now runs `_check_cli_guards` for research and still dispatches to `_evaluate_research_guards` (lane-a line 891), so research's own Python chain decides rather than the definition's blocking outputs. Hop 10 is gone. Hop 12 resolves the step from the recorded definition.

### T3 [Interpretation]: a custom pack-supplied type with different step ids

Example: `id: field-study`, steps `frame, collect, analyse, report`.

- **rc9/main through `.kittify/missions/field-study/`:**
  - Works unchanged: loading (tier walk), the planner DAG (`planner.py` lines 272-309), and `meta.json` typing.
  - Guards: `evaluate_guards_strict` misses the table. It uses `blocking_artifact_names` from an `expected-artifacts.yaml` if one resolves, otherwise raises, and the composed path degrades that to `[]` (`runtime_bridge_composition.py` lines 526-533) [Observed]. A custom type without a manifest therefore has **no exit checks** at all.
  - Prompts: `_template_state_action` needs `frame.md` etc. as command templates. If none resolve, `_STATE_ALIASES` gives no alias (`frame` is not a key) and `_build_prompt_or_error` writes a templateless prompt for non-WP steps (`decision.py` lines 779-866).
  - Composition requires `agent_profile`/`contract_ref` per step (`_should_dispatch_via_composition` lines 162-168).
- **Main or lane-a through a recorded definition:** loading, ordering (linear), prompts (`render_step_prompt`) and blocking outputs work from the definition. The table miss now falls through to the definition's `blocking_outputs` (lane-a `runtime_bridge_io.py` lines 1236-1243).
- **What breaks or degrades:**
  - Any WP work. A step named `build` that should iterate WPs will not, because iteration requires the literal `implement` (`_WP_ITERATION_STEPS`).
  - The worktree, the implementation-commit gate (`code_producing`) and the pre-review gate binding are all keyed to `implement`.
  - The `analyze` currency semantics attach to any step named `analyze`, wanted or not.
  - Reusing a built-in id with different steps fails closed: for example a supplied definition `id: research` with step `frame` gets "No guard registered for research action: frame" (lane-a `runtime_bridge_cores.py` line 603), because the type key selects the Python chain.
  - Conversely, a custom type that names a step `implement` silently acquires WP iteration and the commit gates.

## 8. Hypothesis "considerable hard-coding": evidence

**For:**
- Four type-keyed guard chains branch on step ids, unchanged rc9 → lane-a (`_GUARD_TABLES`, rc9 line 859; lane-a line 858).
- Four `software-dev` behavioural branches in the decision chain at rc9, three still on lane-a (gate, front phase, next-command hint).
- WP iteration, worktree allocation and the commit gates hang off the literals `implement`/`review`, in all states.
- Analysis currency hangs off `analyze`.
- `_STATE_ALIASES` maps research and plan steps onto software-dev templates (rc9/main).
- Type-absent ⇒ `software-dev` defaults at creation in every state.
- Parallel definition surfaces at rc9/main (runtime YAML, Charter descriptor and governance profile, legacy `mission.yaml`, Python tables).

**Against:**
- The planner is a genuine, type-agnostic DAG interpreter over the loaded template (rc9 `planner.py` lines 272-500; lane-a lines 38-57).
- Step order, ids, titles and prompts are definition-driven. Loading is a tiered discovery with no per-type code apart from the tier-order branch.
- Composition dispatch is gated on a data-derived `action_sequence`, not on type names (rc9 `runtime_bridge_composition.py` lines 145-160).
- Custom types are accepted and get a manifest-driven exit check (rc9 `evaluate_guards_strict` lines 893-904).
- main and lane-a add a self-contained definition reader with named refusals and a per-Mission recorded copy.
- Lane-a removes the aliases, the composition-family branch and the software-dev-only pre-check, and derives `code_producing` from the definition, with no type-id table.

**Verdicts:**
- **rc9: something in between, weighted to software-dev.** A generic DAG step sequencer, wrapped by a bridge that implements software-dev's WP loop, board shortcuts and exit checks in code, plus hand-written chains for the three other built-ins. Custom types get sequencing and prompts. They get checked exits only through a manifest, and WP work only by naming a step `implement`.
- **main: the same as rc9, plus an opt-in definition-driven path.** For a project-supplied Mission Type, ordering, prompts and blocking outputs come from the recorded definition, but the four built-in ids still take the Python guard chains first.
- **lane-a: closer to definition-driven for loading, ordering, prompts and exits of custom types; unchanged for lifecycle semantics.**
  - Single-source loading: the recorded definition, with no default.
  - Linearised order (authored dependencies are not expressible).
  - The four built-in type ids still select Python guard chains ahead of the definition's declared outputs.
  - WP iteration, worktrees, commit gates and board shortcuts remain implied by the step names `implement`/`review`/`accept`/`analyze` and the type name `software-dev`.

**Re-check of existing claims:**
- (i) Core main `docs/architecture/mission-type-resolution.md` line 43: "it holds no hardcoded per-type knowledge". The text is present at all three states (line 43 each). **It does not hold at any state** for the runtime that consumes the resolved type: `_GUARD_TABLES` (rc9/main line 859, lane-a 858) and the `MISSION_TYPE_SOFTWARE_DEV` branches (rc9 `runtime_bridge.py` lines 813, 1125 and 1424; lane-a 803 and 1109) are per-type knowledge [Observed]. Main's own M2 report quotes a reference page conceding "Built-in dispatch logic is hard-coded to these keys" [Reused, M2.md line 27, revision "core head" 2026-11-28; not re-checked].
- (ii) Wayfinder Event Horizon findings.md line 49: "a generic step-graph interpreter over the loaded definition, with guard tables for the four built-in types only". [Reused] It read Core `23278d89` (findings.md line 27), which is not one of my pins, and the row is not marked as re-read (✔).
  - **Holds at rc9 and main**, with three qualifications:
    1. The interpreter is generic but is not the only decider. WP iteration, board shortcuts and the type-gated phases sit around it.
    2. "Over the loaded definition" means the runtime YAML or the recorded definition; the Charter descriptor feeds only `action_sequence`.
    3. "Guard tables … only" omits the step-id and type-id branches outside `runtime_bridge_cores.py`.
  - **On lane-a** the guard-table half still holds. The interpreter half holds for a linearised chain (`to_template`), with no authored DAG.

## 9. What changes between rc9 → main → lane-a

| Topic | rc9 → main | main → lane-a |
|---|---|---|
| Definition sources | + recorded or supplied definition (`mission_definition.py`, +370 lines), opt-in | packs pin, `src/charter/`, discovery and the custom loader deleted; recorded definition only; governed projects refused |
| Runtime template | `_frozen_definition_template` first, otherwise tiers | `_recorded_run_template` only |
| Prompts | recorded step, otherwise command template | recorded step only |
| Exit checks | the software-dev-or-recorded pre-check; blocking outputs from the definition | the pre-check for all types; the table still wins for the four ids |
| Composition (StepContractExecutor) | unchanged | removed |
| Aliases, audit steps, RACI, decision inputs | unchanged | removed |
| code_producing | table | `implement` step present (R-10) |
| `runtime/next` lines | +455/−8 | +428/−4,816 |

## 10. Where my lens does not apply / what I could not establish

- Nothing was run, so every behaviour statement is a reading of the code. The traces are static.
- I did not verify the digest of the built-in pack at `a79c363`. The content comes from the installed RC9 wheel, which matches rc9's pin. Main pins the same commit (identical line), but main's wheel was not built.
- `_workflow_runtime_template` (meta `workflow_id`, `software-dev-default.workflow.yaml`) was not traced past its signature.
- Whether `accept.md` resolves for research in rc9 hop 12 was not traced.
- I did not establish which readers, if any, still consume lane-a's in-package `src/specify_cli/missions/*/mission.yaml`.
- The literal classification for `src` outside `runtime/next` is tokeniser-assisted and hand-corrected; the counts marked "~" are approximate.
- Lane semantics, status events and review/rework belong to the WP-lifecycle delegate. Module survival belongs to the Saving Grace delegate.
- Architectural recommendations are outside this profile's boundary.

## 11. Findings on reused records

- [MEDIUM] core-main `docs/architecture/mission-type-resolution.md::"holds no hardcoded per-type knowledge"`: contradicted at rc9, main and lane-a by `_GUARD_TABLES` and the `MISSION_TYPE_SOFTWARE_DEV` branches in `runtime_bridge.py`. Recommendation: do not cite it as evidence of definition-driven interpretation; treat it as an aspiration.
- [LOW] wayfinder `docs/research/operation-event-horizon/findings.md::"guard tables for the four built-in types only"`: read at an unpinned Core revision, not re-read (no ✔), and incomplete. It omits step-id-keyed WP iteration (`_WP_ITERATION_STEPS`), the software-dev-only phases and `_STATE_ALIASES`. Recommendation: qualify it as "a generic DAG sequencer plus type- and step-keyed bridge logic", citing the pinned lines.
- [LOW] core-lane-a `runtime_bridge_io.py::gather_artifact_presence` comment "never against a manifest looked up by mission-type name": true for manifests, but `evaluate_guards_strict` still prefers a Python chain chosen by type name (line 891) over the definition's blocking outputs. Recommendation: when Clockwork cites lane-a as "definition-driven guards", restrict the claim to the four built-in ids being exempted.
- [LOW] core-lane-a `packs/README.md`: still describes `built-in.source.yaml` as tracked and shipped, which is false on the lane. Recommendation: do not use it as evidence of lane-a packaging.
- [INFO] Saving Grace `spec.md::FR-003` sentinel: it checks edits to the project copy, not to `kitty-specs/<m>/mission-type/`, which `next` re-reads for prompts and blocking outputs, and drift detection is off for recorded definitions (lane-a `engine.py::existing_template_path`). Recommendation: record this as an open question about execution continuity for the Keystone exchange.
