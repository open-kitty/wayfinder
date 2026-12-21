# Core in three states: rc9, main, Saving Grace lane-a — delta, map, survivors

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Delegate report, Operation Clockwork implementation archaeology, commission section 2.

## 1. Profile, method, what was read

- **Profile loaded:** `python-pedro` (implementer; "Python 3.12+ implementation … dataclass and protocol patterns"; avoidance boundary "Architectural decisions"), self-loaded with the released RC9 CLI (`cd /home/user/wayfinder && spec-kitty profiles show python-pedro`). I used the lens only to read Python and diffs. I make no architectural recommendation. I did not run `charter context --action`, because the brief allows only `profiles show` and `--help`.
- **Procedure:** open-packs `adversarial-squad-deployment.procedure.yaml` at 780a158, followed as a self-loaded, read-only delegate.
- **States** (as pinned in the brief): rc9 = 5876f31f, main = 0a610f50, lane-a = 059b20c3. Planning branch `origin/planning` = 4a6dea37 ("chore: Capture baseline tests for WP05", 2026-12-20 13:26).
- **Read:**
  - `git diff --shortstat/--dirstat/--numstat/--name-status` between the pinned commits;
  - `find|wc -l` on each checkout for sizes;
  - module docstrings of every `src/` package at main;
  - at lane-a, in full: `core/governance_provider.py`, `cli/commands/charter.py`, the governance call sites, `invocation/executor.py` (invoke), `writer.py`, `op_commit_policy.py`, `archive_reclaim.py`, `coordination/teardown.py`;
  - on planning: Saving Grace `spec.md`, `plan.md`, `meta.json`, `status.json`, `status.events.jsonl` (tail), `lanes.json`, `research/post-spec-squad.md`;
  - Wayfinder `docs/architecture/logical-architecture.md` lines 41–152;
  - the Forward Bearings Core return (`spec-kitty-main` `origin/ops/forward-bearings-core`).
- **Not reused:** M2/M3/M6 and the Event Horizon findings. I re-derived everything from the pinned checkouts.
- **Nothing written** except this file, plus scratch files in `/tmp/claude-0/s/050426965370/scratchpad/pedro-tmp/` (size tables, the plan copy).

### A caution that governs every "main → lane-a" number

**[Observed]** Lane-a is not branched from main.
- Saving Grace's `meta.json` records `"mission_base_sha": "bd6146695cb9ee77c611c6acd48951bcb5aeb39e"` and `"target_branch": "feat/core-consumes-only"` (planning:`kitty-specs/core-consumes-only-01MA3P9W/meta.json`). bd614669 is not in the shallow repository.
- Of the 132 `src/` files that rc9→main changed:
  - 40 are identical at lane-a to main;
  - 25 are identical at lane-a to rc9;
  - 37 differ from both;
  - 30 are absent at lane-a.
- Example: `src/specify_cli/tracker/` is deleted on main and **present and byte-identical to rc9** at lane-a.

**[Interpretation]** So `git diff main lane-a` mixes two things: Saving Grace's work, and main's post-base changes "reverted" by their absence. In the delta below, rc9→lane-a is the cleaner measure of Saving Grace, and main→lane-a is given only where asked.

## 2. Three-way delta at module level (task 1)

### 2.1 Totals (source: `src`, `packs`, `contracts`, `pyproject.toml`)

| Pair | Files | Insertions | Deletions | Largest `--dirstat=lines` shares |
|---|---|---|---|---|
| rc9 → main | 136 | 1,554 | 4,256 | `specify_cli/tracker/` 44.8 %, `specify_cli/` 10.1 %, `specify_cli/core/` 9.6 %, `cli/commands/` 8.8 %, `runtime/next/` 7.9 %, `kernel/` 5.3 %, `charter/` 3.5 % |
| main → lane-a | 795 | 6,138 | 152,821 | `charter/activation/` 19.7 %, `specify_cli/` 16.8 %, `charter/offering/` 7.8 %, `cli/commands/charter/` 7.6 %, `cli/commands/` 6.5 %, `charter/activation/synthesizer/` 5.7 %, `glossary/` 4.0 % |
| rc9 → lane-a (with `scripts`, `hatch_build.py`, `Makefile`) | 812 (rename detection on): 494 D, 228 M, 118 R, 11 A | 3,844 | 153,229 | — |

**[Observed]** Commands: `git -C …/ext/core diff --shortstat|--dirstat=lines,2 5876f31f 0a610f50 -- src packs contracts pyproject.toml`, and the same for `0a610f50 059b20c3`.

### 2.2 Per package: Python lines (`find -name '*.py' | xargs cat | wc -l` per checkout; "all" = every file)

| Package | rc9 | main | lane-a | Change | Purpose of the change (cited) |
|---|---|---|---|---|---|
| `src/charter/` (py / all) | 77,678 / 97,083 | 77,154 / 96,559 | **absent** | **Removed** at lane-a. rc9→main: `resolution.py` 152→30; `encoding_recovery.py` → `kernel/` (R097); `activation/mission_type_key.py` → `kernel/` (R081) | Saving Grace FR-001 "Delete the incumbent governance capabilities"; plan "src/charter/ # DELETED (77k lines)" (planning:plan.md line 86) |
| `charter/activation` | 45,580 py | 45,462 | absent | Removed | Activation engine, ledger, DRG filtering, synthesizer, interview (its own docstring: "interview, compilation, DRG activation filtering, pack management, cascade, context resolution") |
| `charter/offering` | 29,969 py / 48,596 all | same | absent | Removed. 61 template files and 53 skill files **moved** to `specify_cli/assets/{templates,skills}`, plus one schema | IC-02 "Move what Core owns out of the package first" (plan.md line 136) |
| `src/glossary/` | 6,383 | 6,383 | **absent** | Removed | "retired from Core by WP03 (Operator round 7)" (plan.md line 103) |
| `src/kernel/` | 9,398 | 9,977 | 8,186 | rc9→main +: `repo_root.py` (110), `git/ref_name.py` (81), the moved files. rc9→lane −1,904/+694: deleted `activation_ledger_store.py` (351), `charter_pack_paths.py`, `pack_tiers.py`, `glossary_types.py`, `glossary_runner.py`, `schema_utils.py`, `sibling_paths.py`; `paths.py` −379 | Governance-only primitives leave with the engine. Utilities used by Core stay or arrive |
| `src/mission_runtime/` | 8,292 | 8,292 | 8,292 | **Unchanged** (no source change rc9→lane-a in the diff stat) | — |
| `src/runtime/` | 17,074 | 17,521 | 13,133 | rc9→main + `next/mission_definition.py` (370), `+26` in `prompt_builder.py`. rc9→lane −4,772/+683 in `runtime/next`: `runtime_bridge_composition.py` −588, `runtime_bridge_io.py` −574, `_internal_runtime/significance.py` −569, `engine.py` −557, `planner.py` −354, `discovery.py` −321, `raci.py` −277, `prompt_builder.py` −313; + `runtime/invocation_context.py` (148, moved from `charter/activation`) | Recorded definition as the only executor input (FR-003). Local governance resolution cut from prompts (IC-03) |
| `specify_cli/` total | 395,882 | 392,787 | 344,876 | see rows below | — |
| `specify_cli/cli` | 108,945 | 108,585 | 88,167 | rc9→lane −21,483/+705. Largest: `charter/activate.py` −1,626, `_charter_pack_collect.py` −1,388, `charter/_synthesis.py` −1,294, `glossary.py` −988, `charter/synthesize.py` −764, `_charter_status_collectors` −735, `charter/generate.py` −718, `charter/org.py` −617, `charter/list_cmd.py` −606, `migrate_cmd.py` −565, `_profile_health_render.py` −559, `charter_bundle.py` −491, `dispatch.py` −487/+26, `_mission_type_audit.py` −461, `profiles_cmd.py` −422, `doctor.py` −408. Added: `cli/commands/charter.py` (98) | The `charter` group is reduced to the thin `charter context` (FR-012). `profiles`, `glossary` and `doctor mission-type` are removed |
| `specify_cli/upgrade` | 16,837 | 16,638 | 10,907 | rc9→lane −6,002: `m_4_0_0rc6_charter_pack_cutover.py` −943, `_charter_pack_cutover_snapshots.py` −662, `_retired_activation.py` −525, rc8/rc5/3.2.7 heal migrations. rc9→main: `m_4_0_0_retired_hosted_target.py` −196 | FR-006 retire migrations that need the deleted package (WP04) |
| `specify_cli/charter_runtime` | 4,673 | 4,673 | absent | Removed | lint / freshness / preflight of the charter |
| `specify_cli/charter_packs` | 2,859 | 2,843 | absent | Removed | pack fetch and scaffold adapters |
| `specify_cli/charter_pack_synthesizer` | 1,320 | 1,320 | absent | Removed | retrospective proposal synthesizer |
| `specify_cli/mission_step_contracts` | 886 | 886 | absent | Removed | step-contract execution (DRG-bound) |
| `specify_cli/calibration`, `drg_writers`, `provisioning`, `charter_activate.py` | 637 / 239 / 83 / 273 | same | absent | Removed | DRG / default-charter provisioning |
| `specify_cli/invocation` | 4,809 | 4,814 | 2,722 | `router.py` −944, `executor.py` 1,283→783, `org_profiles.py`, `empty_charter.py`, `registry.py`, `task_class_map.py` deleted | FR-015 "Dispatch and the Op trail without the engine": record-only Ops |
| `specify_cli/mission_loader` | 1,399 | 1,399 | 119 | `validator.py` −579, `command.py` −317 | custom-mission YAML loader retired (recorded definition replaces it) |
| `specify_cli/tool_surface` | 10,743 | 10,735 | 8,204 | `providers/agent_profiles.py` −901, `profiles/projection.py` −415 | profile projection ends (stated loss, squad row 14) |
| `specify_cli/runtime` | 5,788 | 5,788 | 3,792 | `resolver.py` −748/+68 (asset tiers), `migrate.py` −452; + `cli_version.py` | template-override tiers end |
| `specify_cli/skills` | 6,486 | 6,486 | 5,468 | `catalog.py` −332 | pack skills no longer catalogued from charter |
| `specify_cli/retrospective` | 7,249 | 7,233 | 5,850 | `policy.py` −942, `generator_proposals.py` −283 | retrospective policy/proposals tied to synthesizer |
| `specify_cli/assets` | absent | absent | 30 py / 11,245 all | **Added** (moved skills/templates/schema) | FR-018 "Core-owned assets and utilities move, not vanish" |
| `specify_cli/core` | 14,855 | 14,875 | 15,038 | rc9→main + `governance_provider.py` (248), − `adapters.py` (168), `mission_creation_commit.py` −79 | provider seam (pre-dates the lane tip; also in lane-a, 252 lines) |
| `specify_cli/tracker` + `cli/commands/tracker.py` | 2,604 + 441 | **absent** | 2,604 + 441 (= rc9) | Removed on main only | `docs/changelog/unreleased/retire-tracker-integration.breaking.md` (main): "The tracker integration is retired (ADR 2026-12-17-1) … with no replacement" |
| `status`, `lanes`, `coordination`, `consolidation`, `workspace`, `decisions` | 21,179 / 17,204 / 15,802 / 39,989 / 3,191 / 3,654 | 21,220 / 17,213 / 15,802 / 39,995 / 3,191 / 3,654 | 21,220 / 17,101 / 15,802 / 39,995 / 3,191 / 3,654 | main→lane: +7/−119 over these, of which `lanes/lane_packs.py` −93 | execution engine essentially untouched |
| `packs/` | `README.md`, `built-in.source.yaml`, `internal.source.yaml` | `internal.source.yaml` removed | `README.md` only | `built-in.source.yaml` removed at lane-a | FR-002 "carry no `packs/built-in/`" |
| `contracts/` | 5 JSON fixtures (266 lines) | same | same | unchanged | — |
| `hatch_build.py`, `scripts/sync_packs.py`, `[tool.hatch.build.hooks.custom]` | present | present (`pyproject.toml` line 227) | **absent** | Removed | FR-002 "wheel builds with no build hook" |

**Largest removals:**
- **rc9 → lane-a:** `charter/offering` 48,596 lines (all files; incl. the ~11k lines moved to `assets`), `charter/activation` 46,048, `specify_cli/cli` 21,483, `glossary` 6,392, `upgrade` 6,002, `runtime/next` 4,772, `charter_runtime` 4,673.
- **rc9 → main:** the tracker (3,045 incl. command).

**Largest additions:**
- **rc9 → main:** `runtime/next/mission_definition.py` +370 and `core/governance_provider.py` +248.
- **At lane-a:** the `assets` tree (moved) and the 98-line `cli/commands/charter.py`. Lane-a adds no new subsystem.

## 3. Map of Core's source at main, grouped by Wayfinder responsibility (task 2)

Sizes are Python lines at main. Each "what it does" quotes the module's own docstring at `main:src/<pkg>/__init__.py`. Grouping: **[Interpretation]**, using the responsibilities of `logical-architecture.md` lines 53–64 (**[Direction]**, Candidate).

| Responsibility | Packages (py lines at main) | Own statement (abridged quote) |
|---|---|---|
| **Coordinating work** | `status` 21,220 | "Canonical status engine for spec-kitty work package lifecycle … The event log (status.events.jsonl) is the sole authority for mutable WP state" |
| | `lanes` 17,213 | "lane computation, models, and persistence for grouping work packages into execution lanes" |
| | `missions` 5,623 | "CLI-side Mission services: creation, archive and reclaim, planning-branch holding" |
| | `decisions` 3,654; `ownership` 1,380; `requirement_mapping` 1,560; `tasks` 2,380; `task_utils` 799; `policy` 2,098 | "Decision Moment ledger"; "Ownership manifest …"; "Policy … risk scoring, commit guards, and merge gates" |
| | `mission_runtime` 8,292 | "the canonical execution-state surface … given a mission (and optional work package), it produces a fully resolved, CWD-invariant …" |
| | `runtime` 17,521 (`runtime/next`) | "`spec-kitty next` -- canonical agent loop … decides what to do next based on mission state, feature artifacts, and WP la[nes]" |
| **Performing work** | none in Core | Core spawns no performer. `invocation` says "Does NOT spawn any LLM call" (`main:src/specify_cli/invocation/executor.py::ProfileInvocationExecutor` line 437) |
| **Delivering guidance / harness adaptation** | `tool_surface` 10,735; `skills` 6,486; `shims` 354; `session_presence` 2,034; `template` 950; `runtime` (`specify_cli/runtime`) 5,788; `charter/offering` (skills/templates part) | "ToolSurfaceContract registry answers 'what surfaces should exist for a configured tool?'"; "Skill distribution runtime"; "Agent command file generation"; "Injects an orientation block into each agent's config files" |
| | `runtime/next/prompt_builder.py` (part of `runtime`) | Builds the step prompt, including the governance section |
| **Providing places to work** | `workspace` 3,191; `coordination` 15,802 (worktree half); `lanes` (worktree checkout half); `git` 9,018 | "resolve 'where on disk does the mission live?'"; "Manages per-mission coordination worktrees and lane sparse-checkout policy" |
| **Custody of contributions and results** | `consolidation` 39,995; `post_merge` 1,671; `git` (safe_commit, protection policy) | "Merge support package for lane-based Spec Kitty merges" |
| **Operational record** | `status` (event log), `invocation` 4,814 ("OpStartedEvent / OpCompletedEvent — the v2 JSONL audit trail"); `events` 633; `mission_v1` 232 ("provisional JSONL mission event log"); `retrospective` 7,233; `audit` 2,596; `dossier` 3,009 | — |
| **Awareness and presentation** | `orchestrator_api` 6,495 ("stable JSON-contract CLI for external orchestrators"); `status/read_surface.py` ("The one status read door"); `doctor`, `state`, `diagnostics`, `readiness` | No dashboard package exists at any state (`find -iname '*dashboard*'` returns 1 file per state, no package) |
| **Establishing what applies (governance)** | `charter` 77,154; `glossary` 6,383; `charter_runtime` 4,673; `charter_packs` 2,843; `charter_pack_synthesizer` 1,320; `mission_step_contracts` 886; `calibration` 637; `drg_writers` 239; `provisioning` 83; `charter_activate.py` 273; plus at main the new seam `core/governance_provider.py` 248 | `charter`: "Charter parsing and configuration extraction"; `charter/activation`: "interview, compilation, DRG activation filtering, pack management, cascade, context resolution" |
| **Other / tooling** | `upgrade` 16,638; `migration` 12,597; `compat` 5,175; `bulk_edit` 2,346; `acceptance` 6,245; `review` 9,330; `validators`; `doc_analysis` 1,165; `release` 645; `services` 2,064 ("Pinned service binaries … the Java write service, the charter service"); `kernel` 9,977 ("shared utilities and primitive types with no first-party imports"); `cli` 108,585 | — |

**Where one module carries several responsibilities** **[Interpretation]** with **[Observed]** evidence:
- **`status`** coordinates (transition legality: `status/transitions.py` docstring "WPState objects … are the SOLE authority for the transition edge graph") and also keeps the record (`status/store.py::append_events_atomic`, line 498).
  - Wayfinder lists this pairing as one that "may reasonably be carried together" (**[Direction]** Candidate, line 120).
  - At lane-a it imports 22 first-party packages, among them `review`, `retrospective`, `missions`, `lanes`, `coordination` and `workspace` (import scan).
- **`coordination`** carries both "providing places" (worktrees) and the coordination branch that holds the record. Teardown also persists the retrospective (`lane-a:src/specify_cli/coordination/teardown.py::teardown_coordination_topology`, line 322: "Persist the retrospective, then destroy the coordination worktree").
- **`consolidation`** (40k lines) combines incorporation with teardown and retention (`--delete-branch`, `--remove-worktree` options of `consolidate`, `lane-a:src/specify_cli/cli/commands/consolidate.py` lines 1133–1155).
- **`invocation`** is both the Op record and (at rc9/main) profile routing plus governance loading. Routing goes at lane-a.

**Where one responsibility is spread across many:**
- Guidance delivery spans `tool_surface`, `skills`, `shims`, `session_presence`, `template`, `specify_cli/runtime`, `runtime/next/prompt_builder.py` and (until lane-a) `charter/offering`.
- The operational record spans `status`, `invocation`, `events`, `mission_v1`, `retrospective` and `decisions`, each with its own JSONL file and append code (§6).

## 4. What Saving Grace removes, keeps and adds (task 3)

### 4.1 Progress at the lane tip

Status at planning 4a6dea37 (`status.json` materialised 2026-12-19T23:26):

| WP | Title | Lane |
|---|---|---|
| WP01 | delete the governance package | approved |
| WP02 | restore the execution path | approved |
| WP03 | restore delivery and tooling | approved |
| WP04 | retire migrations and amend the ledger ADR | approved |
| WP05 | qualify the cut | **in_progress** |
| WP06 | explicit supply of Mission Types | planned |
| WP07 | closed-world definitions and declared capabilities | planned |
| WP08 | governed seam and incumbent governance refusal | planned |
| WP09 | Core command shells | planned |
| WP10 | in-flight Missions and consolidated migration | planned |
| WP11 | documentation and stated losses | planned |

**[Observed]**
- The last event is a WP05 subtask annotation at 2026-12-20T13:23:20 (`status.events.jsonl` tail).
- Lane-a's head commit is "test(WP05): create refuses an unsupplied Mission Type with its stable code at the CLI".
- `lanes.json` puts WP01–WP10 in lane-a.
- `status.json` `summary`: approved 4, in_progress 1, planned 6. "approved" is not "done": `done: 0`.

### 4.2 Intent vs observed at 059b20c3

| Intended (spec/plan) | Observed at lane-a | Verdict |
|---|---|---|
| FR-001/IC-01 delete `src/charter`, its ring and the build hook | `src/charter`, `glossary`, `charter_runtime`, `charter_packs`, `charter_pack_synthesizer`, `mission_step_contracts`, `calibration`, `drg_writers`, `provisioning`, `charter_activate.py` absent. `hatch_build.py`, `scripts/sync_packs.py`, `packs/built-in.source.yaml` absent. `rg "^\s*(from|import) (charter|glossary)\b" lane-a:src` finds nothing | **Done** |
| IC-02/FR-018 move Core-owned assets and utilities | `specify_cli/assets/` (11,245 lines; 114 renames from `charter/offering`); `kernel/encoding_recovery.py`, `kernel/mission_type_key.py`, `runtime/invocation_context.py` | **Done** (rename evidence) |
| FR-012 thin `charter context` | `lane-a:src/specify_cli/cli/commands/charter.py::context` (lines 77–98) | **Done** (trace §4.3) |
| FR-015 dispatch records Op, profile "as stated, unverified" | `lane-a:src/specify_cli/invocation/executor.py::ProfileInvocationExecutor.invoke` sets `profile_verified=False if profile_hint else None`, `governance_context_available=False` (lines 258–296) | **Present** (FR-015 is listed under US8/WP08, but the code is already at the tip) |
| FR-017 governed seam on create/next/implement/review | `require_provider_input` is called from `core/mission_creation.py::_require_supplied_definition` (line 282). `preflight` is called from `next_cmd.py::_refuse_without_governance` (line 181, only when `result is not None`, line 365–366) and from `workflow_executor.py::refuse_without_governance` (line 637) | **Present in part.** Note: `next` consults only when a `--result` is passed, i.e. the query mode never asks (docstring line 174). Whether the consultation happens *before* the run advances (FR-017's "on the base the run advances, then asks") was not traced; that is the next-loop delegate's ground |
| FR-004/FR-005 `mission-type add`, `init` naming a definition, archive reader | No `add` command in `lane-a:src/specify_cli/cli/commands/mission_type.py` (verbs `current`, `info`, `run`, plus `list`/`show` around line 1759). Supply means placing a directory under `.kittify/mission-types/<id>/` (`runtime/next/mission_definition.py::SUPPLIED_DEFINITIONS_DIR`, line 43) | **To come** (WP06) |
| FR-013/FR-014 closed-world definitions, capabilities from the definition | 9 `"software-dev"` literals remain in `src/runtime` + `src/specify_cli/runtime` (28 at rc9 and main) | **To come** (WP07) |
| FR-008 incumbent-paths notice at upgrade; FR-009/010 in-flight stop and salvage | No match for "incumbent governance", "salvage" or "in-flight mission" in `lane-a:src/specify_cli` outside `status/cutover_eligibility.py` and `retrospective/policy.py` (unrelated hits) | **To come** (WP10) |
| FR-011 Core-owned command shells | Not examined in depth (other delegate). `assets/skills/spk-run-next/SKILL.md` is the only added skill | **To come** (WP09) |
| FR-020 thin `agent profile show` | `profiles_cmd.py` and its `agent profile` alias are deleted (rc9 `agent/__init__.py` line 36 `name="profile"`; no match at lane-a). No replacement at the tip | **To come.** Today the command is simply gone |
| FR-006/019 retire migrations | 19 migration modules deleted under `upgrade/` (rc9→lane-a) | **Done** (WP04 approved) |

### 4.3 What replaces the local engine: one governance read, end to end, per state

**Entry point:** `spec-kitty charter context --action implement`.

- **rc9 and main (local engine):**
  - `main:src/specify_cli/cli/commands/charter/context.py` imports `charter.activation.context::build_charter_context`, `build_charter_context_include` and `build_charter_context_json` (lines 152–155), plus `charter.activation.api::load_agent_profile` (line 160). This is the local activation engine; no provider seam exists in this command.
  - The step prompt at main (`main:src/runtime/next/prompt_builder.py`, lines 571–600) is **provider first, then local fallback**. It calls `render(consult(...))`, returns that if not `None`, else falls through to `build_with_scope(...)` / `build_charter_context` (the local charter).
  - **rc9:** `core/governance_provider.py` does not exist (it is "A" in rc9→lane-a name-status), so the prompt uses local governance only.
- **lane-a (provider only):**
  1. `lane-a:src/specify_cli/cli/commands/charter.py::context` (line 77) → `find_repo_root()` → `consult(repo_root, mission_type=…, action=…)` (line 98). `--include` is accepted but **not passed** to `consult` **[Observed]**, so a selector does not narrow the question.
  2. `lane-a:src/specify_cli/core/governance_provider.py::consult` (line 160) → `provider_state(project_root)` (line 140): it reads `.kittify/charter/charter-service.json` (`POINTER_PATH`, line 37).
     - No file → `NotEstablished`.
     - Unreadable / not an object / missing `activation_id`/`revision` / bad `on_unavailable` → `Established(pointer=None, fault=…)`.
     - Otherwise `Established(pointer=Pointer(...))`.
  3. `NotEstablished` → returned as is. A faulted pointer → `Unavailable(POINTER_UNREADABLE)` (line 170). Otherwise → `_ask` (line 174).
  4. **`_ask` always returns `Unavailable(CLIENT_MISSING, "this installation of spec-kitty carries no Charter client, so the provider cannot be asked")`** (lines 174–182). There is **no Charter client at any of the three states**:
     - no `[charter]` extra in `pyproject.toml` (rc9, main, lane-a);
     - no reference to `openkitty-charter-client` / `charter_client` under `src/` at any state;
     - no `api/v1/activations` string under `src/` at any state.
  5. Back in `charter.py::_outcome` (line 47):
     - `NotEstablished` → code `CHARTER_PROVIDER_NOT_ESTABLISHED` plus the message "No governance provider is established for this project … spec-kitty holds no local governance to show in its place", exit 1 (line 74);
     - `Unavailable` → its code (`CHARTER_CLIENT_MISSING` / `CHARTER_POINTER_UNREADABLE`), exit 1.
- **Same seam from work commands at lane-a:**
  - Prompts:
    - `runtime/next/prompt_builder.py::_governance_context` (lines 375–389) → `render(consult(...))`. `None` means no governance section at all.
    - `workflow_executor.py::render_governance_text` (lines 643–653) does the same.
  - Refusal before work:
    - `governance_provider.preflight` (line 185) raises `GovernanceRefusal` on `ProviderRefused`, and on `Unavailable` under `on_unavailable == "refuse"` (the default, line 63/85).
    - `require_provider_input` (line 203) refuses **any** governed project ("Core does not yet obtain inputs from a provider, so a governed project gets none", lines 213–214).
- **Behaviour when the service is unavailable or governance not established [Observed]:**
  - **Ungoverned:**
    - `charter context` exits 1 with `CHARTER_PROVIDER_NOT_ESTABLISHED`;
    - prompts carry no governance section;
    - create/next/implement proceed.
  - **Governed (pointer present):**
    - `charter context` exits 1 with `CHARTER_CLIENT_MISSING`;
    - `agent mission create` is refused, regardless of `on_unavailable`;
    - next (with `--result`) and implement/review refuse under the default `refuse`;
    - under `report` they continue, and the prompt carries "Governance: UNAVAILABLE … Obligations may apply to this step that this prompt does not show" (`render`, lines 248–252).

**[Interpretation]** At the lane tip the "provider/client to the Charter service" is a **typed seam with the client stubbed out**. A governed project cannot create a Mission, and the only working governance path is "no provider". This agrees with Forward Bearings R1: "#8334 supplies the client", unlanded.

## 5. Survivors at lane-a (task 4)

Import columns come from a scan of `^\s*(from|import) (specify_cli\.X|runtime|mission_runtime|kernel)` at lane-a. Governance-engine imports at **main** are counted as files that import `charter|glossary|specify_cli.charter_*|mission_step_contracts|calibration|drg_writers|provisioning`. At lane-a every count is 0, because those packages are gone.

| Survivor (lane-a path) | py lines lane-a | Provides | Gov-engine importers at main | Mission-Type / WP coupling at lane-a | Reusability outside software-dev and outside Missions **[Interpretation]** |
|---|---|---|---|---|---|
| `specify_cli/status/` | 21,220 | WP event log, reducer, 9-lane machine (`status/models.py::Lane`, line 44), the one read door (`read_surface.py`) | 0/52 | 0 `software-dev` literals. 512 WP references. Imports `lanes`, `missions`, `review`, `retrospective`, `workspace`, `coordination` | Not Mission-Type specific, but **WP- and Mission-shaped**: events live at `kitty-specs/<slug>/status.events.jsonl` (`store.py` `EVENTS_FILENAME`). Usable for a non-code Mission with WPs. Not usable for a direct Op without a Mission dir |
| `specify_cli/lanes/` | 17,101 | lane computation from dependencies and write scope | 1/31 (`lane_packs.py`, deleted at lane-a) | WP-shaped; imports `consolidation`, `ownership`, `policy` | Assumes file write-scopes (code). Reusable only after separation |
| `specify_cli/coordination/` | 15,802 | per-Mission coordination worktree and branch, teardown | 0/24 | imports `invocation`, `retrospective`, `decisions` | Mission-scoped by signature (`teardown_coordination_topology(repo_root, mission_slug, mid8, …)`). Teardown is bundled with retrospective persistence |
| `specify_cli/consolidation/` | 39,995 | lane→mission→target merge, landing evidence | 0/68 | WP attribution, `acceptance`, `review`, `requirement_mapping` | Git-merge custody for code. Tied to the incumbent workflow |
| `specify_cli/workspace/` | 3,191 | "where on disk does the mission live" | 0/6 | Mission-scoped | Small. Reusable only with a Mission |
| `specify_cli/git/` | 9,002 | `safe_commit`, protection policy, commit attribution | 1/18 | imports `analysis_report`, `lanes`, `missions`, `status` (package-level coupling) | The commit primitives (used by `invocation`) are **genuinely reusable**. The package as a whole is not |
| `specify_cli/review/` | 9,039 | review cycles, gate bindings, `antipattern_checklist.py` (survives) | 1/24 | WP-shaped | Bound to the WP lifecycle. The anti-pattern checklist is Core-held governance content (Forward Bearings #343) |
| `runtime/` + `mission_runtime/` | 13,133 + 8,292 | `next` loop, recorded-definition reader (`runtime/next/mission_definition.py`, 387 lines), execution-state resolution | runtime 4/35; mission_runtime 0/17 | 42 `software-dev`/`software_dev` hits in `src/runtime` | `mission_definition.py` reads any packs-contract definition: **reusable across Mission Types**. The loop presumes Missions |
| `specify_cli/invocation/` | 2,722 | Op open / record / close, `kitty-ops/` JSONL, lifecycle records | **6/14** (executor, org_profiles, router …) | imports only `kernel`, `mission_runtime.CommitTarget`, `core.commit_guard`, `core.git_ops`, `git` | **Genuinely reusable at lane-a**: no Mission needed (`mission_id`/`wp_id` optional, `executor.py` lines 265–266) |
| `specify_cli/tool_surface/`, `skills/`, `shims/`, `session_presence/` | 8,204 / 5,468 / 354 / 2,034 | harness projection | 9/41, 6/23, 0/3, 0/18 | no WP references; `skills` 1 `software-dev` hit | Harness adaptation **reusable** as machinery. The content it projects is now under `specify_cli/assets` (Core-authored, software-dev-shaped skills) |
| `specify_cli/orchestrator_api/` | 6,212 | JSON CLI verbs | 0/13 | verbs `start-implementation`, `start-review`, `accept-mission`, `consolidate-mission`, `specify`, `plan`, `tasks`, `interview-record`, `next` (`commands.py::_COMMAND_TABLE`, lines 607–630) | **Tied to the incumbent workflow**: its verbs name software-dev steps |
| `specify_cli/decisions/` | 3,654 | Decision Moment ledger | 0/9 | 4 `software-dev` hits; imports `lanes`, `missions`, `status` | Mission-scoped |
| `specify_cli/upgrade/`, `migration/`, `compat/` | 10,907 / 11,526 / 5,119 | project upgrade and ledger | 11/70 at main | — | Core-internal tooling. Not an execution capability |
| `specify_cli/tracker/` | 2,604 (present only because lane-a predates main's removal) | Beads/FP sync | — | — | Retired on main. Will not survive a merge with main |
| `services/` | 2,111 | pinned service binaries | — | — | Maintainer tooling (Forward Bearings: "Core never launches Charter") |
| Dashboard / API read surface | none beyond `orchestrator_api` and `status/read_surface.py` | — | — | — | — |

**[Observed]** Main→lane-a changes to the execution engine (`status`, `lanes`, `consolidation`, `coordination`, `workspace`, `mission_runtime`): 3 files, +7/−119. Of that, `lanes/lane_packs.py` is −93 and `status/_unsafe.py` changes a comment about the deleted synthesizer caller.

### 5.1 Wayfinder's five separability checks against the lane-a source

**[Direction]** Candidate; "reasoning aids, not a gate" (`logical-architecture.md` lines 136–145).

| Check | Yes / No at lane-a | Evidence |
|---|---|---|
| Record an attempt without a Mission | **Yes, as an Op** | `spec-kitty dispatch` → `ProfileInvocationExecutor.invoke(request_text, profile_hint, …, mission_id=None, wp_id=None)` writes `OpStartedEvent` to `kitty-ops/<id>.jsonl` and `kitty-ops/ops-index.jsonl` (`writer.py` `INDEX_PATH` line 26; `executor.py` lines 258–296). **[Interpretation]** An Op is a request record, not a typed "attempt" with performer report semantics. Same at rc9/main, but there `invoke` routes through the profile router and charter context (`main:…/executor.py::ProfileInvocationExecutor.__init__` takes `router: ActionRouter`, line 447) |
| Incorporate a contribution without decomposition or Mission bookkeeping | **No** | `consolidate` resolves a Mission slug (`consolidate.py::_resolve_slug_or_exit`, line 310), and its options describe "git merge of mission→target" (line 1136). No incorporation entry point without a Mission was found |
| Retire a place without an incorporation | **No for the coordination place; not established for lane worktrees** | `archive reclaim` requires the Mission archived and "proved landed (`RECLAIM_UNABSORBED`)" (`missions/archive_reclaim.py` docstring, lines 7–14). Teardown is otherwise reached from mission-close / `--abort` (`teardown.py` docstring). I found no standalone retire-worktree command |
| Write a coordination fact without writing the Target | **Yes for Missions with coordination topology; no for Ops** | Mission status events go to the coordination branch (Saving Grace's own `meta.json`: `"coordination_branch": "kitty/mission-…"`, `"topology": "lanes_with_coord"`). Op records are committed "on whatever branch is checked out" (`op_commit_policy.py` docstring, lines 3–6). Main's own head commit is such an Op-record commit: "op(implementer-ivan): generate [01MA7ZA4]" |
| Ask what applies without invoking work | **Yes structurally; empty in practice** | `charter context` calls only `consult` (no state change). At lane-a it can only answer `NOT_ESTABLISHED` or `CLIENT_MISSING` (§4.3). At main/rc9 the local engine answers |

## 6. Ops compared with Missions, per state (task 5)

| Aspect | rc9 | main | lane-a |
|---|---|---|---|
| Entry | `spec-kitty dispatch` → `invocation.router.ActionRouter` + `ProfileInvocationExecutor` (1,283 lines) loads charter context, model routing, glossary chokepoint (`main:…/executor.py` lines 22–25, 139, 693) | same as rc9 (executor diff +5 lines) | `dispatch.py` (−487/+26) → `ProfileInvocationExecutor` (783 lines): "Does NOT spawn any LLM call, resolve a profile, route a request or load governance" (docstring, line 226) |
| Record | `kitty-ops/<ulid>.jsonl`, `ops-index.jsonl`, `op-closures.jsonl` spine | same | same (`writer.py` lines 26–28) |
| Profile | resolved and verified against charter profiles | same | recorded as stated, `profile_verified=False`. No `agent profile show` (deleted, FR-020 pending) |
| Append primitive | `kernel.event_log_append` (`invocation/writer.py`, `lifecycle.py`) | same | same |
| Mission record | `kitty-specs/<slug>/status.events.jsonl` via `status/store.py::append_events_atomic` (own atomic write, no `kernel.event_log_append` import) | same | same |
| Shared code | `next` writes paired lifecycle records into `kitty-ops/lifecycle/` via `invocation.lifecycle.write_started` / `write_paired_completion` (`runtime/next/next_invocation_lifecycle.py` lines 192–292) | same | same (file −63 lines rc9→lane-a) |

**[Interpretation]**
- Ops and Missions use **parallel stores and parallel append code**: kernel append for Ops, status store for Missions.
- They meet in one place: the `next` loop also writes invocation lifecycle records.
- An Op may carry optional `mission_id`/`wp_id`, but nothing in `status` reads Op records.
- After Saving Grace the Op path is the smallest self-contained execution record in Core: `invocation` imports only `kernel`, `git`, two `core` modules and `mission_runtime.CommitTarget`.

## 7. Re-check of Forward Bearings Core and the "about 1,100 lines" figure (task 6)

Forward Bearings read lane-a at e2443af9. I re-checked against 059b20c3.

| Claim (Forward Bearings, "Capabilities and guarantees to preserve" and opposed review) | Result |
|---|---|
| No `[charter]` extra on main; nothing in `src/` uses `openkitty-charter-client` | **Confirmed**, and also true at rc9 and lane-a |
| 28 `"software-dev"` literals in `src/runtime` + `src/specify_cli/runtime` on main; 9 on lane-a | **Confirmed**: 28 (rc9), 28 (main), 9 (lane-a 059b20c3), by grep for `"software-dev"` |
| `review/antipattern_checklist.py` survives on lane-a | **Confirmed** |
| `src/glossary` and `calibration` gone on lane-a | **Confirmed** |
| Execution engine "untouched by Saving Grace" | **Confirmed at module level**: +7/−119 main→lane-a over status/lanes/consolidation/coordination/workspace/mission_runtime. The guarantees themselves (CAS rollback, approval stamp, etc.) were not re-traced |
| `charter context` answered by provider only, `CHARTER_PROVIDER_NOT_ESTABLISHED` ungoverned | **Confirmed** (§4.3). Also: the provider can never answer at the tip (`CLIENT_MISSING`) |
| Dispatch with no provider; profile recorded `profile_verified: false` (attributed to WP08) | **Confirmed present already** at 059b20c3, although WP08 is `planned` |
| Harness command delivery "broken on the lane until WP09" (attributed reds) | **Not confirmed**: tests not run, by brief |
| `.kittify/doctrine/**` absent from the incumbent-paths list | **Partly confirmed**: absent from spec `Domain Language` (incumbent paths list). The notice itself is not implemented at the tip, so the code cannot confirm it either way |
| Runtime decision inputs / RACI disappear | **Confirmed for RACI**: `runtime/next/_internal_runtime/raci.py` deleted (−277). `next --answer` not checked |
| Template override tier, `profiles *` disappear | **Confirmed**: `specify_cli/runtime/resolver.py` −748, `profiles_cmd.py` deleted |
| Service vendoring stays | **Confirmed** at lane-a (`cli/commands/service.py` = rc9 version). Main changed it |

**"About 1,100 lines":** the source is `origin/planning:…/research/post-spec-squad.md` line 56: "| 9 | Retained slice shrinks to about 1,100 lines | Demolition | **accepted** as a planning input, not verified per call site |".
- **I could not confirm what it measures.** The row does not say which slice.
- Python moved out of `charter/`+`glossary/` into Core totals **524 lines** rc9→lane-a: `kernel/encoding_recovery.py` 285, `runtime/invocation_context.py` 148, `kernel/mission_type_key.py` 91. Main→lane-a it totals 148.
- Adding the new seams (`governance_provider.py` 252, `cli/commands/charter.py` 98) gives about 874.
- Neither matches 1,100. **[Hypothesis]** It referred to a pre-cut estimate of the charter code Core would keep (hasher, constants, invocation context, mission models), some of which was later absorbed into existing kernel modules (`hasher` has no file of its own at lane-a; `kernel/content_digest.py` is a candidate home). Not verified.

## 8. Verdict (task 7)

All statements in this section are **[Interpretation]**, with evidence given.

**Genuinely reusable as they are (outside Missions and outside software development):**
- **Op record** (`invocation/`, 2,722 lines at lane-a):
  - For: Mission-free signature; only kernel/git imports; append-only, attributable JSONL.
  - Against: it is a request/closure log, not a typed attempt. Records commit onto the checked-out branch, so the record is not kept apart from the Target.
- **Kernel primitives** (`kernel.event_log_append`, `kernel.clock`, `kernel.git.*`):
  - For: "no first-party imports" (`kernel/__init__.py`).
  - Against: none found.
- **Recorded-definition reader** (`runtime/next/mission_definition.py`):
  - For: it reads any packs-contract Mission Type.
  - Against: FR-013/014 closed-world work is still to come, and 9 type literals remain.
- **Governance provider seam** (`core/governance_provider.py`):
  - For: a typed three-situation result, with no local fallback.
  - Against: there is no client, so it is a contract and not yet a capability.

**Reusable only after separation from software-development and Mission assumptions:**
- **`status`**: the event log and reducer are type-neutral (0 `software-dev` literals), but they are addressed by Mission slug and WP id and import `review`/`retrospective`/`lanes`.
- **`git` commit primitives** inside the coupled `git` package.
- **`tool_surface`/`skills`/`shims`**: the projection machinery is harness-generic; the projected assets are Core-authored and workflow-specific.
- **`coordination`**: the worktree/branch management is coupled to retrospective persistence and Mission slugs.

**Tied to the incumbent workflow:**
- `consolidation` (40k lines; Mission→target merge);
- `lanes` (file write-scope lanes);
- `review` (WP review cycles, Core-held anti-pattern checklist);
- `orchestrator_api` (verbs are software-dev steps);
- `acceptance`;
- `decisions`, `workspace` (Mission-scoped).

**Evidence against the "tied" judgement:**
- None of these imports the governance engine at main (0 of 68, 0 of 13, etc.), and Saving Grace barely touches them. They survive intact.
- Being tied is about Mission and WP shape, not governance.

## 9. Differences between rc9, main and lane-a, for this topic

- **rc9 → main:**
  - Tracker retired (−3,045).
  - Provider seam and recorded-definition reader added (+618). The prompt becomes provider-first with local fallback.
  - Two charter utilities moved to `kernel`.
  - The governance engine is otherwise intact (charter 77.7k → 77.2k).
- **base → lane-a (Saving Grace, phase 1 done):**
  - Governance engine and ring deleted (~150k lines with assets; ~105k Python across `charter`, `glossary` and ring packages).
  - Build hook and built-in pack pin gone.
  - Local fallback removed from prompts.
  - Ops record-only.
  - 19 migrations retired.
  - Lane-a lacks main's post-base work: it still has the tracker, and the rc9 `service.py`.
- **Phase 2 (WP06–WP11) not started at the tip:** explicit supply, closed-world definitions, in-flight stop, upgrade notice, command shells, thin profile read, documentation.

## 10. Where my lens does not apply / what I could not establish

- **Architecture:** I make no architectural judgement beyond labelled interpretation (profile avoidance boundary).
- **Tests:** not run, by brief. Behavioural claims (refusals, exit codes) are read from code, not executed.
- **Lane-a base:** bd614669 is absent, so main→lane-a figures conflate Saving Grace with main-only changes (§1 caution).
- **Not traced:**
  - whether `next` consults before or after advancing;
  - the command-shell (WP09) state;
  - the `next --answer` removal;
  - lane-worktree retirement outside consolidation.
- **"About 1,100 lines":** referent not established.
- **Guarantees not re-traced:** the Forward Bearings items "CAS rollback, approval stamp, origin freshness", and review independence.
- **Line counts** are physical lines (including docstrings and blank lines), not logical SLOC.

## 11. Findings on reused records (squad form)

- [LOW] planning:kitty-specs/core-consumes-only-01MA3P9W/research/post-spec-squad.md::"Retained slice shrinks to about 1,100 lines" - The figure has no stated referent, and nothing at the lane tip measures to it: 524 lines moved; about 874 with the new seams. - State what slice was measured, or mark the figure superseded.
- [MEDIUM] spec-kitty-main:origin/ops/forward-bearings-core:…/forward-bearings-core.md::"Dispatch with no provider; profile recorded as `profile_verified: false` | Stays, adapted (G-8) | WP08." - The capability is already present at lane-a 059b20c3 (`invocation/executor.py::invoke`) while WP08 is `planned`. Readers may think it is still outstanding. - Re-attribute it to the WP that landed it (WP02/WP03), or note that it is present.
- [MEDIUM] spec-kitty-main:…/forward-bearings-core.md::"Answered by the provider only (`CHARTER_PROVIDER_NOT_ESTABLISHED` ungoverned)" - Incomplete. At the tip a *governed* project also gets no answer (`_ask` always returns `CHARTER_CLIENT_MISSING`), and `agent mission create` refuses every governed project. - State that governed operation is unavailable until the client lands (#8334).
- [LOW] Any comparison citing `git diff main lane-a` (including this commission's framing) - The lane's base is bd614669, not main, so such diffs show main's tracker retirement as "restored" at lane-a. - Measure Saving Grace against its recorded base, or against rc9 with main-only changes excluded.
