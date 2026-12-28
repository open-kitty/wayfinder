---
okf_version: "0.2"
title: "Operation Left Luggage, lens 1: resolution tracing"
description: "How Core main at b003da20 resolves the project root, Mission identity, the destination roles, workspaces and Op record locations; a path-resolution table, as-is diagrams and a classification of 22 mechanisms."
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, left-luggage]
related:
  - research/operation-left-luggage-2026-12/evidence
  - research/operation-left-luggage-2026-12/debrief
---

*Research evidence, kept as returned by the delegate. Not architecture and not
a decision. Core `open-kitty/spec-kitty` is cited at
`b003da20c0d9b6eda133e7eff71d01554faa7fd8`; code paths are relative to that
repository's root. The [debrief](../debrief.md) is the session's reading of it.*

# L1: Resolution tracing (Core main `b003da20`)

Lens: where Core answers "which project, which Mission, which destination
role, which workspace, which Op record location", and whether it does so
through one authoritative seam. Every code claim cites `path:line` at
`b003da20c0d9b6eda133e7eff71d01554faa7fd8`. Paths are relative to the Core
repository root.

Markers: **[O]** observed by running Core main's own build; **[R]** read in
code or docs at the pin; **[I]** interpretation; **[Rec]** recommendation.

## 1. Summary

- **[R] There is no single resolver; there are five families, one per
  question, and inside most families several independent code paths.**
  The placement seam (`placement_seam(...)`, `mission_runtime/resolution.py:4206`)
  is now very widely adopted (271 call sites in 129 files) for *artefact
  directories*, but project root, Mission identity, Target branch,
  workspace, coordination materialisation and Op record location are each
  answered elsewhere, and the seam itself delegates back into
  `specify_cli` for root, identity and Target.
- **[O/R] The Target destination is defaulted, not refused.** At creation
  it is the checked-out branch (`core/mission_creation_protected_mint.py:435`);
  on later reads, when `meta.json` is absent from the checkout,
  `resolve_primary_branch` (`core/git_ops.py:354`) falls through
  `origin/HEAD`, then the **checked-out branch**, then `main`/`master`/`develop`,
  then the literal `"main"`. Observed: `agent mission branch-context` for a
  Mission whose recorded target is `feature/topic` reported
  `target_branch = kitty/mission-demo2-01MAXV5D`, `target_branch_source:
  current_branch` when run from another Mission's branch. This contradicts
  Wayfinder's candidate "a destination that cannot be determined is refused,
  not defaulted".
- **[R] The Target is stored in four places under five names**:
  `meta.json` `target_branch` and `merge_target_branch`, `lanes.json`
  `target_branch`, and `ConsolidationState.target_branch`; the create payload
  echoes it as nine keys (§4.1). At least 17 functions in 13 modules read
  a target branch (§3.3).
- **[O/R] Mission identity is inferred from location in three ways**: the
  sole Mission in the *current checkout's* `kitty-specs/` (`next`), the
  checked-out branch name (`consolidate` with no `--mission`), and the
  resolved directory name (`feature_dir.name` is the canonical slug,
  `mission_runtime/resolution.py:653`). Where a Mission's artefacts live
  only on its topic branch, its identity resolves to whatever residue the
  current checkout holds (§4.2).
- **[R] Coordination and lane worktrees are composed by one naming module
  (`lanes/branch_naming.py`) but materialised by at least seven independent
  `git worktree add` sites** and four public materialisers; the read path of
  `review` and `implement --recover` materialises before reading
  (`cli/commands/agent/workflow.py:2654`, `cli/commands/implement_recover.py:131`).
- **[O/R] Op records follow the invoking checkout**
  (`invocation/op_custody.py:72`), with a silent fallback to the project
  root, and closure finds them by searching every checkout
  (`invocation/op_custody.py:118`). Op location has no relation to any
  Mission identity or destination role. `kitty-ops` is still spelled
  independently in at least six places.
- **[R] Switchyard's counts, re-verified**: three status-read doors persist
  (39 / 17 / 6 call sites, was 35 / 14 / 7); `routes_through_coordination`
  43 calls in 26 files; `KITTY_SPECS_DIR` now owned by `kernel/project_layout.py:19`
  (an improvement) but still re-declared four times; the router still
  materialises worktrees (`coordination/coord_seed.py:1177`).

## 2. Method and what was run

- Read the resolvers named below and traced eight commands from their typer
  entry to the function that yields a path or ref: `agent mission create`,
  `agent mission setup-plan`/`branch-context`, `agent mission finalize-tasks`,
  `implement`, `agent tasks move-task`, `next`, `agent action review`
  (`workflow.py` review), `consolidate`, `dispatch` and
  `profile-invocation complete`, plus the read surface `agent tasks status`.
  There is no `dashboard` command on main [R: no `dashboard` typer command in
  `src/specify_cli/cli/commands/`].
- Counted call sites with ripgrep over `src/` (`\bname\(` excluding `def`
  lines and comment-only lines). Counts are of call expressions, which can
  differ from Switchyard's method (which is not recorded in detail); where
  they differ I say "not directly comparable".
- **[O] Ran Core main's own build** (archive of `b003da20`, `uv pip install -e`
  into a scratch venv; it reports `4.0.0rc10`) in throwaway repositories under
  the scratchpad: `init`, `mission-type add` (fixture from
  `tests/_support/fixtures/open_packs/138e9173.../missions/software-dev`),
  two default `agent mission create`s, `next` with and without `--mission`,
  `branch-context`, `check-prerequisites`, `agent tasks status`,
  `consolidate --dry-run` without `--mission`, `dispatch` from a linked
  worktree and `profile-invocation complete` from the root checkout. I did
  not run `finalize-tasks`, `implement`, `move-task` or a real consolidation.

## 3. Resolver families

### 3.1 Project root

| Resolver | Rule | Fallbacks | Call sites |
|---|---|---|---|
| `core/paths.py:214` `locate_project_root` | `SPECIFY_REPO_ROOT` (`core/paths.py:205`) wins if a directory; else walk up: worktree `.git` file → main repo if it has `.kittify`; `.git` dir with `.kittify` or `HEAD` → that dir; else `.kittify` marker | returns `None` | 80 calls / 50 files |
| `core/paths.py:380` `resolve_canonical_root` | walk up: `.git` dir → it; worktree pointer → `get_main_repo_root`; non-worktree pointer with `.kittify` → stop | raises; **ignores `SPECIFY_REPO_ROOT`** | 17 / 14 |
| `core/paths.py:446` `get_main_repo_root` | follows a `.git` file pointer two levels up | returns input unchanged | 106 / 42 |
| `task_utils/support.py:48` `find_repo_root` | `locate_project_root` then `get_main_repo_root`; else plain `.git` walk | raises `TaskCliError` | 30 / 22 |
| `core/paths.py:555` `get_status_read_root` | walk up; a linked worktree's **own** root, not the main repo | `get_main_repo_root(cwd)` | 7 / 6 |
| `missions/_read_path_resolver.py:1037` `canonical_status_read_root` | normalises a status read root through the worktree registry | — | 8 / 4 |
| `kernel/git_topology.py:160` `git_toplevel` | `git rev-parse --show-toplevel` | raises | used by Op custody |
| `mission_runtime/resolution.py:286` `_invoking_checkout` | `git rev-parse --show-toplevel` from cwd | — | 2 |
| `core/context_validation.py:73`, `cli/commands/context.py:65`, `cli/commands/agent/mission_create.py:492-499` | split `cwd.parts` at `.worktrees` | — | 3 sites |
| `cli/commands/intake.py:75` `_resolve_repo_root` | `find_repo_root` | **silently `Path.cwd()`** | 1 |

**[R]** Raw `rev-parse --show-toplevel` appears in 16 further files
(e.g. `status/mission_write.py:545`, `acceptance/__init__.py:1167`,
`consolidation/phase_teardown.py:831`). `resolve_canonical_root`'s
docstring calls itself "the single worktree-pointer parser (IC-04)"
(`core/paths.py:381-385`) while `locate_project_root`, `get_main_repo_root`
and `get_status_read_root` each parse the same pointer.

**[I]** The two "root authorities" disagree on `SPECIFY_REPO_ROOT` and on
"no `.kittify`" (one returns `None`, one returns a bare git root, one
raises). `get_status_read_root` deliberately returns a *worktree* root for
reads, which is a second answer to "which checkout" rather than "which
project". These are historical duplication, not supported topologies.

### 3.2 Mission identity and artefact directory

The canonical walk is `context/mission_resolver.py:1027` `resolve_mission`
(`FsMissionResolver`, a `kitty-specs/` scan of the given root) with two
add-ons: `_with_explicit_holder` (`:1080`) moves `feature_dir` to the
checkout holding a covered explicit Mission's planning branch, and
`_resolve_root_less_explicit` (`:1092`) runs one `git for-each-ref` on a
miss. Entry points over it:

| Entry | Behaviour | Calls |
|---|---|---|
| `cli/selector_resolution.py:181` `resolve_mission_handle` | ULID > mid8 > numbered slug > human slug > numeric prefix; exits 2/1 | 17 / 14 |
| `missions/_read_path_resolver.py:438` `_canonicalize_handle` | wraps `resolve_mission`; **returns `None` on miss so callers "fall back to literal-slug path composition"** (docstring `:452-455`) | internal |
| `missions/_read_path_resolver.py:1093` `resolve_handle_to_read_path` | topology-aware read dir (primary or coordination worktree) | 6 / 7 |
| `missions/_read_path_resolver.py:1372` `candidate_feature_dir_for_mission` | kind-blind lenient candidate | 18 / 11 |
| `mission_runtime/resolution.py:653` `_resolve_mission_slug` | requires `--mission`; **"the resolved directory's name IS the canonical mission slug"** (`:745`) | 5 |
| `cli/commands/agent/tasks_shared.py:213` `_find_mission_slug` | tries `placement_seam(...).read_dir(PRIMARY_METADATA)` **first**, returns `legacy_dir.name` if it exists, else `resolve_mission_handle` | many command families |
| `consolidation/resolve.py:81` `_resolve_mission_slug` | with `--mission`: seam read dir name, **raw handle if absent**; without: **`git rev-parse --abbrev-ref HEAD` parsed by `_extract_mission_slug` (`:38`)** | `consolidate` |
| `cli/commands/next_cmd.py:801,818` | no `--mission`: **sole selectable Mission** (`context/mission_resolver.py:733`) | `next` |

Directory grammar: `lanes/branch_naming.py:664` `mission_dir_name`
(canonical, strips `NNN-`) and `:689` `coord_mission_dir_name` (verbatim,
for legacy coordination). Created at `core/mission_creation_scaffold.py:170`
(`write_root / KITTY_SPECS_DIR / <slug>-<mid8>`). `mid8` is minted from the
ULID (`core/mission_creation.py:717`), read back by `mission_runtime/identity.py:64`
`resolve_mid8` (23 calls / 20 files) and **parsed from the slug suffix** by
`mission_runtime/identity.py:37` `mid8_from_slug` (20 / 8). A malformed
`meta.json` degrades mid8 to `""` and the literal slug is used
(`mission_runtime/resolution.py:746-770`).

**Identity from branch or path** [R], call sites outside `branch_naming.py`:
`parse_mission_slug_from_branch` (`lanes/branch_naming.py:1017`; 10 calls in
`manifest.py:47`, `workspace/landed_worktrees.py:459,474,667`,
`consolidation/resolve.py:65`, `lanes/recovery.py:160`,
`upgrade/checkout_guard.py:72,115,227`, `upgrade/worktree_selection.py:185`),
`parse_lane_worktree_dir` (`:952`; `core/owned_mission.py:335`,
`consolidation/resolve.py:74`, `git/sparse_checkout.py:333`),
`lane_id_for_worktree_dir` (`:970`; `status/doctor.py:356`,
`_coordination_doctor.py:1053`, `git/sparse_checkout.py:234,246`),
`mission_dir_of_branch` (`:817`; `upgrade/in_flight.py:239`). Most are
doctor, upgrade and cleanup surfaces [I]; the two that select the Mission a
mutating command acts on are `consolidate` (HEAD) and `next` (sole Mission).

### 3.3 Destination roles

**Target.** Writers and readers [R]:

- Create: `--target-branch`, else the checked-out branch; the IC-13 guard
  replaces a checked-out *Mission* branch with `resolve_primary_branch(bias=False)`
  or the owner's target (`core/mission_creation_protected_mint.py:435-470`).
- Stored as `target_branch` and, for PR-bound and finalised Missions,
  `merge_target_branch`; finalize distinguishes "planning branch" from
  "merge target" (`cli/commands/agent/mission_finalize_branch_contract.py:31,88`).
  `lanes.json` carries its own `target_branch`
  (`workspace/context.py:1213,1467`, `lanes_manifest.target_branch`).
  Consolidation persists a third copy (`core/paths.py:929-975`, order: flag >
  merge state > `merge_target_branch` > `target_branch` > primary branch).
- Readers (17 functions, 13 modules): `core/paths.py:660,888,929`,
  `core/git_ops.py:414`, `core/owned_mission.py:708`,
  `workspace/context.py:992,1622`, `acceptance/__init__.py:1491`,
  `missions/archive_reclaim.py:352`, `missions/_resolve_planning_branch.py:107`,
  `missions/planning_branch_holder.py:244`,
  `post_merge/retrospective_terminus.py:186`,
  `coordination/commit_router.py:1484`, `consolidation/resolve.py:452`,
  `cli/commands/agent/mission_branch_context.py:66`,
  `mission_finalize_branch_contract.py:31,88`. Raw `meta` reads of the field:
  51 lines in 30 files.
- Defaults: `get_feature_target_branch` (`core/paths.py:888`, 14 calls / 12
  files) and `resolve_merge_target_branch` fall back to
  `resolve_primary_branch` (`core/git_ops.py:354`, bias on: current branch
  before common names, then literal `"main"`, `:406-407`).
  `mission_branch_context.py:82` falls back to `get_current_branch(...) or "main"`.
  `workflow.py:1289-1297` falls back from `resolve_action_context` to
  `get_feature_target_branch` on `ActionContextError`.
- `core/command_target.py:91` `resolve_command_repo_target` describes itself
  as "the ONE typed producer of a mission-scoped command's `(repo_root,
  target_branch)`" and admits its fallback "can be the checked-out branch;
  … follow-up #6152" (`core/command_target.py:25-32`). It has **2 call
  sites**.
- `workspace/context.py:992-996` `_recorded_target_branch`'s docstring says
  "no checked-out-branch guess" but delegates to `get_feature_target_branch`,
  which guesses [R/I].

**Contribution.** Mission branch `kitty/mission-<slug>-<mid8>`
(`lanes/branch_naming.py:278`, recorded as `meta.json` `mission_branch`);
code-lane branch `<mission_branch>-lane-<id>` (`:551`, 17 calls / 11 files);
lane worktree `.worktrees/<slug>-<lane>` (`:628,649`); owned checkout path
from `--owned-checkout` (`core/owned_mission.py:459` `resolve_owned_mission`,
`:651` `adopt_owned_checkout`, fact `mission_runtime/owned_checkout.py:147`).
Under the default topology the Contribution destination is the Mission
topic branch **in the repository root checkout** [O: after create, root
HEAD is `kitty/mission-demo-01MAXV3P`].

**Coordination.** `meta.json` `coordination_branch`, read by
`mission_runtime/resolution.py:1089` (49 raw reads in 30 files); also
**reconstructed** from slug and mid8 by `CoordinationWorkspace.branch_name`
(`coordination/workspace.py:287`) and `coord_reconstruct_branch`
(`lanes/branch_naming.py:850`, 3 calls). Worktree
`.worktrees/<slug>-<mid8>-coord` (`coordination/workspace.py:275`,
`lanes/branch_naming.py:764,780`), Mission dir inside it
(`missions/_read_path_resolver.py:173` `coord_feature_dir`, but
`lanes/topology_settlement.py:473` composes the same join with its own
`_KITTY_SPECS` at `:62`). A default Mission's topic branch is *re-stamped*
as the coordination branch at settlement (`lanes/topology_settlement.py:489`,
`restamp_topic_branch_as_coordination`) [R]: one branch changes role from
Contribution to Coordination.

**Topology** is stored (`meta.json` `topology`) *or derived* from
`coordination_branch` and the presence of `lanes.json`
(`mission_runtime/context.py:83`). ~20 readers in ~14 modules (§5),
including `mission_runtime/resolution.py:1483,2185`,
`migration/backfill_topology.py:82,100`,
`missions/_read_path_resolver.py:77,92,1446`, `core/owned_mission.py:82`,
`coordination/coherence.py:519`, `consolidation/run_state.py:559`,
`lanes/worktree_allocator.py:1941`, `coordination/coord_seed.py:1102`,
`coordination/surface_resolver.py:112`, `coordination/status_transition.py:1314`,
`coordination/commit_router.py:1652`, `acceptance/__init__.py:292`,
`runtime/next/runtime_bridge_decision_log.py:139`. The one predicate
`routes_through_coordination` (`mission_runtime/context.py:181`) has 43 call
sites in 26 files; `MissionTopology.<MEMBER>` appears 60 times in 22 files
outside `mission_runtime`.

### 3.4 Execution workspaces

`workspace/context.py:882` `resolve_workspace_for_wp` (23 calls / 18 files)
dispatches in a fixed order (`:1398-1473`): owned single-branch arm → planning
artefact arm → `lanes.json` repo-root lane → **persisted context record**
(`.kittify/workspaces/<name>.json`, `:413-438`; `get_workspaces_dir`
**creates the directory on read**, `:423`) → `lanes.json` planning lane →
code lane (`:1283`). Physical creation: `lanes/lane_checkout.py:284-289`
(`git worktree add [-b]`) via `lanes/implement_support.py:463`
`create_lane_workspace`. Other worktree creators [R]: `coordination/workspace.py:302`
(`CoordinationWorkspace.resolve`), `lanes/topology_settlement.py:469`,
`coordination/surface_resolver.py:1023` `materialize_coord_surface_for_write`
(6 calls: `consolidation/entry_preflight.py:708`, `_coordination_doctor.py:1900,2001`,
`implement_recover.py:131`, `coordination/coord_seed.py:956`, `workflow.py:2654`),
`coordination/coord_seed.py:1177` `establish_coord_write_location` (via
`PlacementSeam.write_dir`, `mission_runtime/resolution.py:3566`),
`core/worktree_topology.py:150`, and detached scratch worktrees in
`consolidation/workspace.py:324`, `consolidation/meta_write.py:218`,
`consolidation/landing_invariants.py:77`, `consolidation/mission_number/bake.py:211`,
`lanes/consolidation.py:1552,1640`, `review/baseline.py:331`,
`git/destructive_guard.py:1050-1052`. The checkout-identity gate is
`mission_runtime/checkout_identity.py:121` `enforce_checkout_identity`
(1 call).

Run state of `next` lives under the invoking project root:
`runtime/next/run_index.py:119` `runs_root(repo_root)` →
`.kittify/runtime/runs`; the engine's own default is **`Path.cwd()`**
(`runtime/next/_internal_runtime/engine.py:197-200`), dormant because both
product callers pass `run_store` (`runtime/next/runtime_bridge_io.py:610,620`).
Merge state: `.kittify/runtime/merge/<mission_id>` composed in four places
(`mission_runtime/landing.py:85`, `consolidation/state.py:572,659,717`,
plus a probe at `workspace/landed_worktrees.py:577`).

### 3.5 Op records

`invocation/op_custody.py:72` `resolve_op_record_root(project_root)`: the
`git_toplevel` of cwd if it is a worktree of the project's repository, else
**silently `project_root`**. `:118` `locate_op_record_root`: preferred,
then project root, then every `git worktree list` entry. Owned:
`cli/commands/_owned_checkout.py:235` `resolve_owned_op_record_root`.
Callers: `cli/commands/dispatch.py:116-119`, `profile_invocation.py:176-183`,
`invocations_cmd.py:384`. The project root itself is `find_repo_root`
(`dispatch.py:35`). Directory name: `invocation/writer.py:25` `EVENTS_DIR =
"kitty-ops"`, but also `writer.py:26` (`INDEX_PATH` literal),
`invocation/op_commit_policy.py:46,48,56,77` (regexes and pathspecs),
`invocation/record.py:164`, `state/contract.py:491,513`,
`lanes/implement_support.py:168`, and the migration
`upgrade/migrations/m_4_0_0rc8_narrow_agent_gitignore.py:82`.

[O] `dispatch` from a linked worktree outside `.worktrees/` wrote
`kitty-ops/<id>.jsonl` and `ops-index.jsonl` in **that** worktree;
`profile-invocation complete` run from the root checkout found and closed it
there; the record stayed untracked on the worktree's branch (`?? kitty-ops/`).

## 4. Command traces

### 4.1 Path-resolution table

"Seam" below means the intended single placement seam
(`placement_seam` / `PlacementSeam`, with `resolve_status_read` as the
status door). **C** converges on it, **D** diverges (an independent path
answering the same question), **B** bypasses (composes or decides the
physical place without it).

| Command / caller | Role | Resolver (path:line) | Inputs and defaults | Physical destination | Fallbacks | C/D/B |
|---|---|---|---|---|---|---|
| `agent mission create` | project root | `cli/commands/agent/mission_create.py:124` → `core/paths.py:214`; `core/mission_creation_roots.py:59-89` | cwd; `SPECIFY_REPO_ROOT`; `--owned-checkout` | main repo root, or owned checkout as write root | refuses from a linked worktree [O]; error-hint path splits cwd at `.worktrees` (`mission_create.py:495-499`) | D |
| `agent mission create` | Target | `core/mission_creation_protected_mint.py:435` | `--target-branch`; else **checked-out branch**; IC-13 guard | `meta.json` `target_branch` (= `merge_target_branch` in payload) | primary branch or owner's target when HEAD is a Mission branch [O: `target_replacement` reported] | D |
| `agent mission create` | artefact dir | `core/mission_creation.py:717-718`, `core/mission_creation_scaffold.py:170` | slug, ULID → mid8 | `<write_root>/kitty-specs/<slug>-<mid8>/` [O] | none | C (name grammar shared with seam) |
| `agent mission create` | Contribution | `lanes/branch_naming.py:278`; `core/mission_creation.py:782` `resolve_create_time_write_target` (`mission_runtime/resolution.py:4189`) | slug, mission_id | `kitty/mission-<slug>-<mid8>` checked out in the root checkout [O] | — | C |
| `agent mission setup-plan` / `branch-context` | Target | `cli/commands/agent/mission_branch_context.py:66` | `meta.json` in the resolved dir | branch name | **current branch, then `"main"`** [O: reported another Mission's branch, source `current_branch`] | D |
| `agent mission finalize-tasks` | Target (two) | `mission_finalize_branch_contract.py:31,88` | `--target-branch`, `pr_bound`, `merge_target_branch` | planning branch vs merge target | merge target defaults to planning branch | D |
| `agent mission finalize-tasks` | Coordination | `lanes/topology_settlement.py:469-489` → `coordination/workspace.py:302` | slug, mid8, settled topology | `.worktrees/<dir>-coord/kitty-specs/<dir>/`; topic branch re-stamped as coordination | rollback removes worktree, keeps branch | B (own join, own `_KITTY_SPECS`) |
| `implement` | project root | `cli/commands/implement.py:494` `find_repo_root` | cwd | main repo root | `.git` walk | D |
| `implement` | Mission | `cli/commands/implement_phases.py:100-128` → `selector_resolution.py:181` | `--mission` required | canonical slug | bare-slug fallback without root | C (walk) |
| `implement` | workspace | `workspace/context.py:882,1398` → `lanes/implement_support.py:463` → `lanes/lane_checkout.py:284` | WP id, `lanes.json`, persisted context, owned fact | repo root (single_branch lane), `.worktrees/<slug>-<lane>`, owned checkout | persisted context record can supply `worktree_path` (`:1129-1165`); context dir created on read | D (workspace resolver is separate from the seam) |
| `implement` | planning commit | `implement_phases.py:388` `resolve_claim_planning_placement` | seam | Mission branch or coordination | refusal | C |
| `agent tasks move-task` | project root, Mission | `tasks_move_task.py:616,742` → `tasks_shared.py:213` | `--mission` required | slug from seam dir name, else walk | raw handle → literal dir | C/D (two identity paths in sequence) |
| `agent tasks move-task` | status write | `tasks_move_task.py:280,766` (`seam_coord_router`, `feature_write_dir`), `coordination/commit_router.py` | topology, kind | coordination worktree or Mission branch | `feature_write_dir` wraps kind-blind `resolve_feature_dir_for_mission` (`tasks_move_task.py:759`) | C (with a kind-blind leg) |
| `next` | Mission | `cli/commands/next_cmd.py:824-834,801-820` | `--mission` optional | **sole selectable Mission in the root checkout** [O] | lists candidates on 0 / >1 | D (selection by location) |
| `next` | run state | `runtime/next/run_index.py:119` | repo root | `.kittify/runtime/runs`, `feature-runs.json` | engine default `Path.cwd()` (dormant) | B (per-clone, outside the seam) |
| `agent action review` (`workflow.py` review) | Target | `cli/commands/agent/workflow.py:1264-1296` | `resolve_action_context(action="tasks")` | branch banner | **`get_feature_target_branch` on error** | D |
| `agent action review` | Coordination | `workflow.py:2654` → `coordination/surface_resolver.py:1023` | slug | creates `.worktrees/<dir>-coord` before reading | refuses with no ref | B (materialises outside `write_dir`) |
| `agent action review` | WP identity | `workflow.py:2661` → `:2160` `_find_first_for_review_wp` | none | first `for_review` WP | — | D |
| `consolidate` | project root | `cli/commands/consolidate.py:1437` `find_repo_root` | cwd | main root | — | D |
| `consolidate` | Mission | `consolidation/resolve.py:81-114` | `--mission` optional | seam dir name | **HEAD branch name parsed** [O: resolved `demo-01MAXV3P` from `kitty/mission-demo-01MAXV3P`]; raw handle if dir absent | D |
| `consolidate` | Target | `core/paths.py:929` | flag > merge state > meta > primary branch | branch | `resolve_primary_branch` | D |
| `dispatch` | Op record | `cli/commands/dispatch.py:116-119` → `invocation/op_custody.py:72` | cwd, `--owned-checkout` | `<invoking checkout>/kitty-ops/<id>.jsonl` [O] | **project root** when cwd is outside the repository | B (no Mission, no role) |
| `profile-invocation complete` | Op record | `profile_invocation.py:182-183` → `op_custody.py:118` | invocation id | checkout holding the record [O] | search all worktrees | B (finding, not resolving) |
| `agent tasks status` (read) | status | `tasks_shared.py:596,611` → seam `read_dir(TASKS_INDEX)`, `status/read_surface.py:222` | Mission | primary dir or coordination ref | refuses on missing tasks dir [O] | C |
| `get_feature_target_branch` (14 callers) | Target | `core/paths.py:888` | primary `meta.json` via `read_dir_for` | branch | `resolve_primary_branch` (bias) | D |

### 4.2 Observed divergence on one Mission [O]

Two default Missions in one repository: `demo` (target `feature/topic`,
artefacts committed only on `kitty/mission-demo-01MAXV3P`) and `demo2`
(created from `demo`'s branch; the IC-13 guard replaced the target with
`main`). With the root checkout on `demo2`'s branch, the root's
`kitty-specs/demo-01MAXV3P/` held only empty `checklists/` and `research/`
directories, and:

| Surface | Answer about `demo` |
|---|---|
| `next` (no `--mission`) | selects `demo2` as the "sole" Mission; `demo` is invisible |
| `next --mission demo-01MAXV3P` | `MISSION_DEFINITION_NOT_FOUND` (mission-type absent) |
| `agent mission check-prerequisites` | `MISSION_DEFINITION_NOT_FOUND` |
| `agent tasks status` | "Tasks directory not found" |
| `agent mission branch-context` | **success**, `target_branch: kitty/mission-demo2-01MAXV5D`, source `current_branch` |

**[I]** A default single-branch Mission's artefact directory is "wherever
its topic branch is checked out", and nothing in these surfaces says so.
Four surfaces give three different wrong answers and one reports a
fabricated Target. The holder logic of #7980
(`missions/planning_branch_holder.py`) covers *explicit* Missions
(`context/mission_resolver.py:1080-1115`), not this default case.

## 5. As-is diagrams

### 5.1 Commands → resolvers → places

```mermaid
flowchart LR
  subgraph CLI
    create["agent mission create"]
    bctx["setup-plan / branch-context"]
    fin["finalize-tasks"]
    impl["implement"]
    mv["agent tasks move-task"]
    nxt["next"]
    rev["agent action review"]
    cons["consolidate"]
    disp["dispatch / profile-invocation complete"]
  end
  subgraph Root["project-root family"]
    lpr["locate_project_root<br/>core/paths.py:214"]
    frr["find_repo_root<br/>task_utils/support.py:48"]
    gmr["get_main_repo_root<br/>core/paths.py:446"]
  end
  subgraph Ident["identity family"]
    rm["resolve_mission walk<br/>context/mission_resolver.py:1027"]
    sole["sole_mission_for_selection :733"]
    headp["HEAD branch parse<br/>consolidation/resolve.py:106"]
  end
  subgraph Seam["placement seam"]
    ps["placement_seam / PlacementSeam<br/>mission_runtime/resolution.py:3430,4206"]
    rsr["resolve_status_read<br/>status/read_surface.py:222"]
    wd["write_dir → establish_coord_write_location<br/>coord_seed.py:1177"]
  end
  subgraph Tgt["Target family"]
    gftb["get_feature_target_branch<br/>core/paths.py:888"]
    rpb["resolve_primary_branch<br/>core/git_ops.py:354"]
    cur["current branch"]
  end
  subgraph WS["workspace family"]
    rwfw["resolve_workspace_for_wp<br/>workspace/context.py:882"]
    mcs["materialize_coord_surface_for_write<br/>surface_resolver.py:1023"]
    cw["CoordinationWorkspace.resolve<br/>coordination/workspace.py:302"]
  end
  subgraph Ops["Op family"]
    oro["resolve_op_record_root / locate<br/>op_custody.py:72,118"]
  end
  P1[("root checkout<br/>kitty-specs/&lt;slug&gt;-&lt;mid8&gt;")]
  P2[(".worktrees/&lt;dir&gt;-coord")]
  P3[(".worktrees/&lt;slug&gt;-&lt;lane&gt;")]
  P4[("owned checkout")]
  P5[("&lt;invoking checkout&gt;/kitty-ops")]
  P6[(".kittify/runtime/runs")]
  P7[("meta.json target_branch /<br/>merge_target_branch / lanes.json")]

  create --> lpr --> gmr
  create --> cur
  create --> P1
  bctx -.->|"bypass: meta or current branch"| cur
  fin -.->|"bypass: own join"| cw --> P2
  impl --> frr --> lpr
  impl --> rm
  impl --> rwfw --> P3
  rwfw --> P4
  rwfw --> ps
  mv --> ps
  ps --> rm
  ps --> gftb
  ps --> wd --> P2
  ps --> P1
  nxt --> sole --> P1
  nxt -.->|"per-clone"| P6
  rev --> gftb
  rev -.->|"materialise before read"| mcs --> P2
  rev --> rsr
  cons --> frr
  cons -.->|"no --mission"| headp
  cons --> gftb
  gftb --> P7
  gftb -.->|"absent"| rpb -.-> cur
  disp -.->|"no Mission, no role"| oro --> P5
  mv --> rsr
```

Solid edges converge on a family's main resolver; dashed edges are
bypasses or silent fallbacks.

### 5.2 Target resolution as-is

```mermaid
flowchart TD
  Q["What is the Target of Mission M?"] --> A{"caller"}
  A -->|create| C1["--target-branch"] -->|absent| C2["checked-out branch"] -->|is a Mission branch| C3["primary branch (bias off) or owner's target"]
  A -->|consolidate, finalize, acceptance| M1["flag"] --> M2["ConsolidationState.target_branch"] --> M3["meta.merge_target_branch"] --> M4["meta.target_branch"] --> PB
  A -->|placement seam, workspace, 12 others| G1["meta.target_branch via read_dir_for"] -->|absent| PB
  A -->|branch-context, setup-plan| B1["meta.target_branch"] -->|absent| B2["current branch"] --> B3["'main'"]
  A -->|lanes arms| L1["lanes.json target_branch"]
  PB["resolve_primary_branch"] --> P1["origin/HEAD"] --> P2["current branch"] --> P3["main / master / develop"] --> P4["'main'"]
  style C2 stroke-dasharray: 5 5
  style B2 stroke-dasharray: 5 5
  style P2 stroke-dasharray: 5 5
  style P4 stroke-dasharray: 5 5
```

Dashed nodes are defaults derived from ambient state.

## 6. Classification of mechanisms

| # | Mechanism | Class | Reasoning |
|---|---|---|---|
| M1 | Several project-root resolvers (`locate_project_root`, `resolve_canonical_root`, `find_repo_root`, `get_main_repo_root`, path splitting, raw `--show-toplevel`) | **Historical duplication** | Same question, differing edge behaviour (env override, `.kittify`, raising); docstrings already claim singularity [R/I]. |
| M2 | `get_status_read_root` / `canonical_status_read_root` (worktree-preferring read root) | **Compensating machinery** | Exists so reads see a lane worktree's own status copy; superseded once status is read by `mission_id` from Events (§8) [I]. |
| M3 | `intake` root falls back to cwd | **Competing assumption** | Assumes "not a project" means "use here" [R]. |
| M4 | `resolve_mission` walk with holder and root-less probes | **Legitimate** (single walk) with **compensating** add-ons | The walk is one mechanism. The holder probes compensate for artefacts that live on a branch rather than in a known place (#7980) [I]. |
| M5 | Literal-slug fallback on identity miss (`_canonicalize_handle`, `consolidation/resolve.py:101,104`) | **Historical duplication** (C-004 "strangler: additive only") | A second identity rule kept for legacy and scaffold Missions [R]. |
| M6 | Slug = resolved directory name; mid8 from slug suffix | **Competing assumption** | Identity derived from a path segment, while `meta.json` carries `mission_id`. Matters when directory and record disagree [I]. |
| M7 | Sole-Mission auto-select (`next`) | **Competing assumption** | "One Mission in this checkout" stands in for "the Mission the user means"; its population is the current checkout [O]. |
| M8 | Mission from HEAD branch (`consolidate`) and branch/dir parsers | **Competing assumption** (for selection); **legitimate** in doctor and upgrade scans | A checkout's branch is treated as identity. In scans, branch names are legitimately the only evidence of an orphan [I]. |
| M9 | Target default to checked-out branch at create | **Competing assumption** | Contradicts the candidate "refused, not defaulted"; IC-13 guard is a compensating patch on top [R/O]. |
| M10 | `resolve_primary_branch` fallback on read, `branch-context` current-branch fallback, `workflow.py` error fallback | **Compensating machinery** | Patches over a missing or unreadable record by guessing; #6152 is the acknowledged follow-up [R]. |
| M11 | Four Target stores, five names (`target_branch`, `merge_target_branch`, `lanes.json`, merge state; plus `base_branch`/`planning_base_branch` in payloads) | **Mixed**: planning branch vs merge target is a **legitimate** distinction (PR-bound flow); the `lanes.json` and payload copies are **historical duplication** | [I] |
| M12 | `resolve_command_repo_target` "ONE typed producer" with 2 callers | **Historical duplication** (an unfinished consolidation) | [R] |
| M13 | Coordination branch read from meta and reconstructed from slug+mid8 | **Historical duplication** with a **legitimate** legacy need (verbatim `NNN-` names, `lanes/branch_naming.py:672-676`) | [R] |
| M14 | Topology stored-or-derived, ~20 readers, 43 predicate calls | **Historical duplication** over a **legitimate** dimension | Topology is a real supported arrangement, but readers and call-site branching are spread, against Core's own decision record [R, Switchyard]. |
| M15 | `single_branch` topic branch in the root checkout, re-stamped as coordination at settlement | **Legitimate arrangement** (co-located roles) with a **competing assumption**: one branch changes role mid-Mission | Wayfinder allows one destination to play several roles; a role change at settlement is a lifetime event nothing records as such [I]. |
| M16 | Lane worktree naming centralised in `branch_naming.py` | **Legitimate**, converged | [R] |
| M17 | Seven-plus `git worktree add` sites and four materialisers, including materialise-on-read in review and recover | **Compensating machinery** | Compensates for coordination state reachable only through a worktree on this machine (teammate clones, #5936) [R/I]. |
| M18 | Persisted workspace context records shadowing `lanes.json` arms | **Historical duplication** | A projection kept beside its source; arm order is load-bearing (`workspace/context.py:1418-1427`) [R]. |
| M19 | Run state `.kittify/runtime/runs` per root; engine default cwd | **Competing assumption** (step position in one clone) | Matches the Afterimage/Crossroads finding [I]. |
| M20 | Op record in the invoking checkout; search to close; silent root fallback | **Legitimate** for its stated purpose (#6564: commit where the work happened) but **competing** with the Architect's rulings | It is the only record location chosen by cwd; it is "finding" (search all worktrees), not resolution by identity [I]. |
| M21 | `kitty-ops` spelled in six-plus places; `.kittify` in nine named constants and 128 literal lines; merge-state dir in four | **Historical duplication** | [R] |
| M22 | Three status-read doors | **Historical duplication** | Unchanged in kind since Switchyard; superseded by S1b (§8) [R]. |

## 7. What changed since Switchyard (7b376ae0)

`7b376ae0` is not in the shallow clone (history starts 22 Dec 2026), so I
compared against Switchyard's reported numbers, not by diff [R].

| Switchyard finding | At `b003da20` | Change |
|---|---|---|
| Three status-read doors: 35 / 14 / 7 | `resolve_status_read` 39 calls in 33 files; `read_dir(STATUS_STATE)` 17; `resolve_status_surface*` 6 (`surface_resolver.py:1333`, `status_transition.py:847`, `_read_path_resolver.py:1366`, `resolution.py:2651`, `task_utils/support.py:601`, `mission_finalize_planning_pin.py:71`) | Doors persist; the accepted door gained callers, the seam's status read gained too; SO-1 still not done |
| ≥10 functions read target/Mission branch from meta.json | 17 target-branch readers in 13 modules; 51 / 42 / 49 raw reads of `target_branch` / `mission_branch` / `coordination_branch` | Not reduced |
| `routes_through_coordination` 48 sites / 25 files | 43 call expressions / 26 files (129 references) | Not directly comparable; not reduced |
| `kitty-specs` constant, 334+ uses, local re-declarations | `KITTY_SPECS_DIR` owned by `kernel/project_layout.py:19` (317 references); re-declared at `missions/planning_branch_holder.py:60`, `status/read_surface.py:64`, `state/contract.py:902`, `lanes/topology_settlement.py:62`; literal comparisons at `lanes/lane_checkout.py:335`, `mission_v1/events.py:46` | **Improved**: one owner below `specify_cli`; four re-declarations remain |
| `kitty-ops` defined ≥4 times | ≥6 (§3.5) | Not reduced |
| Router runs git and materialises worktrees (`coord_seed.py:1164`) | `PlacementSeam.write_dir` → `coordination/coord_seed.py:1177`; `_invoking_checkout` runs `rev-parse` (`resolution.py:286-297`) | Unchanged in kind |
| `mission_runtime` imports `specify_cli` 93 times, shrink-only ledger | 98 import lines by my count; the ledger is now keyed by subpackage and says it "is therefore not a count of the layer inversion" (`tests/architectural/test_layer_rules.py:101-108`) | The count is no longer guarded |
| ~40 entry points answer "where does X live" | 90 public `resolve/locate/find/get/compose/read…(dir|root|path|branch|workspace|worktree|surface|home|location)` functions, 283 including private | Not directly comparable; no sign of reduction |

New or newly visible since Switchyard [R]:

- Placement seam adoption is broad (271 calls in 129 files); the
  `read-side-placement-seam-migration` and `coord-write-placement-closure`
  Missions route many reads through `PlacementSeam.read_dir`, which now
  fails loudly on a deleted or unmaterialised coordination worktree
  (`resolution.py:3496-3524`).
- Owned-checkout coordination fixes landed 27 Dec: commit and probe an owned
  checkout's coordination records where its workspace lives (`881db474a`,
  `f1a7b37b2`, `0a621b37b`; #8617, #8600).
- `next` reads progression through the status read door (`258f8cf24`).
- `kitty-ops` records are judged per file by `accept` (`8aeca3dd6`, #8526);
  a landed per-Op record takes close and links as appends (`2c67bbf3c`, #8528).
- Mission Types are no longer defaulted: create refuses without a supplied
  definition (`MISSION_DEFINITION_NOT_FOUND`) [O]. That refusal now also
  fires, misleadingly, for a Mission whose artefacts are on another branch
  (§4.2) [O/I].
- The IC-13 guard on implicit targets standing on a Mission branch [O].

## 8. What the reconstruction already supersedes

Scope of S1b/S1b-α is taken from Wayfinder's source records
(`docs/context/architect-rulings-2026-12-25-events-persistence-and-continuity.md`,
`…-events-persistence-and-checkout-independence.md:137-150`,
`…-events-reads-and-storage-boundary.md`) and the common brief. I found no
pushed S1b-α Mission branch or PR (§10). Core's own
`docs/architecture/definition-driven-execution.md:224,284` uses "S1b" for
guard and asset-guard follow-ups, which is a different scope [R].

| Mechanism | Superseded by | Note |
|---|---|---|
| M22 three status-read doors; M2 worktree-preferring status read root; `resolve_status_lock_root` (`workspace/root_resolver.py:36`, 13 calls) and `mission_write_lock_dir` for status | **S1b** (status reads and writes through Events 13 clients by `mission_id`; "Core does no git work for status") | Do not consolidate them; retire once guarantees recover |
| Status-driven coordination materialisation (M17 sites in review, recover, entry preflight, `write_dir` for `STATUS_STATE`) | **S1b** for status; **S2b** for operational facts | Coordination worktrees remain only for non-status artefacts, a question S1b does not decide (rulings: "the remaining need for a coordination branch … not decided") |
| `routes_through_coordination` branching for status kinds | **S1b** | Remains for any artefact kind still placed on a coordination branch |
| Status lane predicates and landed signals read from `status.events.jsonl` | **S1b / S4** (consolidation from facts) | — |
| Persisted workspace context, `.kittify/runtime/runs` step position in one clone (M19) | **S2b** (operational facts through Events) for facts; step position is "Who owns step position" (open) | Partially |
| Op records in `kitty-ops/` (M20, M21) | Not superseded by S1b as scoped; touched by the Events rulings only if Op records become Events records (open) | [I] |
| Project root (M1), Mission identity (M4–M8), Target (M9–M12), lane naming (M16), Contribution worktrees | **Not superseded** | The Architect's rulings address Missions "by identity only through Events service clients", which removes Core's need to *find* status by path, but Core still needs one identity resolver and one Target resolver for its own Git work [I] |

## 9. Recommendations

- **[Rec]** Treat "which Mission" as a question answered by identity
  (`mission_id`) from an explicit handle or a recorded binding, never by the
  checkout's branch or by the only directory present; `next`'s sole-Mission
  rule and `consolidate`'s HEAD parse are the two selection sites to retire
  or make explicit refusals.
- **[Rec]** Make the Target a recorded fact with one reader that refuses
  when the record is absent or unreadable (Wayfinder candidate; operator
  ruling recorded on Core issue 8176). The first concrete step is #6152's
  own follow-up; `branch-context`'s current-branch fallback is the clearest
  observed defect (§4.2) and should be raised as one.
- **[Rec]** Do not extend or consolidate the status-read doors,
  status-root resolvers or status-driven materialisers: they are superseded
  by S1b.
- **[Rec]** One owner each for `kitty-ops`, `.kittify`, and the merge-state
  directory, in `kernel/project_layout.py` beside `KITTY_SPECS_DIR` (SO-2
  remains valid, minus what S1b retires).
- **[Rec]** Put to the Architect whether Op records belong with the
  invoking checkout (today), the project, or Events; the current rule
  "finds" records by searching every worktree.

## 10. Limitations

- `7b376ae0` is absent from the clone; all "since Switchyard" deltas are
  against its reported numbers, and my counting method (call expressions)
  may differ from its own.
- I did not run `finalize-tasks`, `implement`, `move-task`, a real
  `consolidate`, or any `lanes`/`coord` topology; coordination-worktree and
  lane-worktree claims are [R] only.
- I did not read `mission_runtime/resolution.py` (4377 lines),
  `workspace/context.py`, `coordination/surface_resolver.py` or
  `lanes/worktree_allocator.py` in full; I read the functions cited.
- I found no pushed S1b-α branch or PR among `refs/heads/*` (439) and the
  last 25 `refs/pull/*`; S1b's scope is from Wayfinder records and is
  reported intention, not verified implementation. Commit `1bf5f32a` cited
  there is not reachable by short id.
- Issue texts (#6152, #6564, #7980, #8176, #5936) were not read; I used them
  as cited in code and Wayfinder.
- The ".kittify/ untracked" state seen in the throwaway repo after `mission
  create` was not investigated.

## 11. Open questions

1. Is a default `single_branch` Mission whose artefacts exist only on its
   topic branch meant to be addressable from a checkout on another branch?
   If yes, the holder logic of #7980 should cover it; if no, the refusal
   should name the branch (§4.2).
2. Are `target_branch` and `merge_target_branch` two roles (planning
   destination vs Target) or one Target with a legacy alias? Wayfinder's
   roles suggest the planning branch is a Contribution destination.
3. Does a branch that changes from Contribution to Coordination at
   settlement (`restamp_topic_branch_as_coordination`) need a recorded
   lifetime event under Wayfinder's "things that end separately"?
4. After S1b, which artefact kinds still need a coordination branch, and
   therefore which of `routes_through_coordination`'s 43 call sites survive?
5. Should Op records be addressed by an undertaking or project identity
   rather than by the invoking checkout?
