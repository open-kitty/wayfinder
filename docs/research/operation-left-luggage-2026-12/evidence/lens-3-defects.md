---
okf_version: "0.2"
title: "Operation Left Luggage, lens 3: defects and demonstrations"
description: "Defects and recurring difficulty in owned checkouts, linked worktrees, coordination branches, alternate working directories and fresh clones, traced to Core main's resolution mechanisms, with eight demonstrations on its own build."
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

# L3: How Core's resolution of destinations, workspaces and artefact locations causes defects and recurring user difficulty

Lens: defect correlation and demonstration. Core is `open-kitty/spec-kitty` main at `b003da20`. All paths are relative to that repository root, at `b003da20`, unless they are scratch paths.
Marks: [O] observed by running Core main's own build; [R] read in code or docs at the pin; [I] my interpretation; [Rec] recommendation.

## 0. Summary

- [O] Five of the six resolution mechanisms I demonstrated give a user-visible result that depends on where the command runs, not on which Mission it names:
  - the same handle gives three different answers from the repository root, a linked checkout and a fresh clone;
  - `spec-kitty next` is refused from a lane worktree, even as a read-only query;
  - an owned Mission cannot be seen from the repository root unless the flag is passed;
  - a Mission created on a protected target exists only in one clone's working tree, although `create` reports `success`.
- [R] In this lens's settings, Core's history of fixes is mostly compensating code. A narrow refusal or locator is added for one topology cell or one command (#7980, #5287, #5936, #7806, #8600, #8617, #8566, #7546 and more). Few fixes are at the root. The fixes at the root are the `locate_project_root` split (#1971), the meta-absent fallback (#8176) and the status write/read checkout alignment (#7633).
- [R] 100 of 353 test files named after an issue have a name in these settings: owned, worktree, coordination, clone, root, lane, checkout, remote, placement or surface. This is a rough proxy for the share of defects (method in §6).
- [I] The defects fall into seven clusters (§4). The two largest are:
  - **identity inferred from a checkout's working tree**: a Mission is "found" only where its `meta.json` sits on disk;
  - **topology predicates at call sites**: each fix covers one cell of the topology grid, and the next cell re-opens the defect.
- [R]/[I] S1b (status reads and writes through the Events 13 clients by `mission_id`; Core does no git work for status) removes the *status* leg of clusters C3, C5 and C6, and most of C7's coordination-worktree materialisation for status. It does **not** touch:
  - Mission identity lookup (`meta.json` presence), C2;
  - artefact placement for spec, plan, tasks and work packages;
  - lane-worktree detection guards, C4;
  - owned-checkout adoption, C1;
  - the clone-local run state and uncommitted scaffolds, C8.

## 1. Setup for the demonstrations

- [O] Core main build: `git archive b003da20 | tar -x` into `/tmp/claude-0/s/094344826610/scratchpad/l3/core`, then `uv venv` and `uv pip install -e .`. `spec-kitty --version` reports `spec-kitty-cli version 4.0.0rc10`.
- [O] Throwaway repositories, all under `/tmp/claude-0/s/094344826610/scratchpad/l3/`:
  - `r1`: main repository;
  - `r1-wt`: plain linked worktree;
  - `own1`: owned checkout outside the root;
  - `remote.git`: local bare remote;
  - `c2` to `c5`: fresh clones;
  - `r2`: a `lanes` Mission with a real lane worktree.
- [O] The Mission Type was supplied from the test suite's pinned Open Packs copy (`tests/_support/fixtures/open_packs/138e9173.../missions/software-dev`). Core defines no Mission Type by default: `MISSION_DEFINITION_NOT_FOUND`.
- [O] Environment, after the first run: `HOME`, `XDG_*` were pointed at the scratch directory, with `SPEC_KITTY_NON_INTERACTIVE=1`. Script: `/tmp/claude-0/s/094344826610/scratchpad/l3/env.sh`.
- **Disclosure.** [O] The first `spec-kitty init`, run before I isolated `HOME`, refreshed the user-global skills under `/root/.claude/skills/` (directory mtimes 2026-12-28 08:03) and wrote caches under `/root/.kittify/cache` and `/root/.local/state/spec-kitty`. These are outside the scratchpad. I did not try to revert them. The caller may want `spec-kitty agent config sync` (rc9) or a fresh install of the rc9 skills to restore the instrument's own copies.

## 2. Defect table

Settings: (1) owned checkouts; (2) linked or lane worktrees; (3) coordination branches and worktrees; (4) alternate working directories; (5) fresh-clone continuity.
Status values:
- *root*: fixed where the mechanism lives;
- *comp*: fixed by compensating code (a refusal, locator or helper added for that case);
- *open*: still open;
- *S1b* / *S2b*: superseded by that reconstruction slice.

| # | Issue / Mission | Set. | Symptom as reported | Mechanism it traces to | Status at b003da20 | Evidence |
|---|---|---|---|---|---|---|
| 1 | #3328, `kitty-specs/worktree-owned-root-3328-01KZRG01` (parent #3129: "the shared root behind 14 open worktree/write-path issues") | 1,2 | `mission create` / `next` cannot target the invoking linked worktree. Callers are refused or silently served through the primary | Every root resolver collapses a worktree to the primary (`src/specify_cli/core/paths.py:214`, `:380`, `:446`). There are two unrelated refusal predicates: `is_worktree_context` (`paths.py:316-358`) and the `.worktrees` literal (`src/specify_cli/core/context_validation.py:70`) | comp: an explicit `--owned-checkout` plus flagless adoption (`src/specify_cli/core/owned_mission.py:651-705`); #3129 open | [R] spec; [O] D2, D6 |
| 2 | #3128 (sibling of #3328), #3371 P0, #2549, #3373; `kitty-specs/write-path-integrity-01KZZD69` | 2,3 | PRIMARY `lanes.json` committed to the coordination ref (#3371); coordination `status.*` committed to a lane ref (#2549); an ambient-location write incident on 2026-07-31 (#3128) | "Both facts are computed today but nothing refuses on them". Partition purity and checkout identity were both checked per command | comp: two refusing chokepoints (seams A and B) | [R] spec |
| 3 | #1971 / #1932, `locate-project-root-consolidation-01KV5SX1` | 2,4 | From a worktree or with `SPECIFY_REPO_ROOT`, `status`/`merge`/`review` said "project root not found"; `lint` ran with the wrong cwd | Three `locate_project_root` implementations | root: `src/specify_cli/core/project_resolver.py:8` delegates to `paths.py:214`. `src/specify_cli/__init__.py:46` is now a thin delegate | [R] |
| 4 | #984 vs #6466 / #6884 | 2 | #984: status from a worktree read the primary's divergent copy. #6466: status anchored at a lane read the fork-time copy (`planned`), forcing `--force` | Two rules for one question with opposite answers: `get_status_read_root` prefers the current worktree (`paths.py:555`); `canonical_status_read_root` says a lane root is never a status root (`src/specify_cli/missions/_read_path_resolver.py:1037`). Both are live | open contradiction (status leg is S1b) | [O] D7 (both functions on one path); [R] |
| 5 | #6966 / #5927, `corpus-reality-root-primary-worktree-01M6ER45` | 2 | The contract check run from a linked worktree went red: `KeyError: 'findings'` and false drift | The resolver answers "primary worktree" while the test enumerated from `__file__` | comp (test anchored to the repository root) | [R] |
| 6 | #5440, #5513, #5519, #5501, #2533, #5023; `coord-artifact-single-home-01M3V4BE` | 3 | The status log forks between the root and the coordination surface, and its clock restarts. `accept` commits raw files to the current branch. `doctor decisions --repair` drops half the log | Home switches when the coordination worktree first gets the Mission directory; each committer compensates differently | comp (one write-location accessor); status part S1b | [R] spec |
| 7 | #7980 (ADR 2026-11-06-3 Amendment 2026-12-03) | 2,3,4 | Once the root checkout leaves the target branch: "No mission found" / "has no tasks directory" | The Mission index walks only the root's `kitty-specs/`. Root-less discovery is gated by `explicit_planning_rule_applies` (`src/mission_runtime/resolution.py:1222-1236`) to explicit `lanes_with_coord` only | comp for explicit Missions; **open for default, landed and legacy Missions** ("Default, landed and legacy Missions are unchanged", CHANGELOG.md:176) | [O] D1, D3 |
| 8 | #5287 | 5 | Fresh or single-branch clone: `STATUS_SURFACE_REF_UNREADABLE` with no next step | Status is read from a local ref only, never a remote-tracking ref | comp: `STATUS_SURFACE_REF_REMOTE_ONLY` with a two-step remedy (`src/specify_cli/coordination/status_service.py:215`). The default-Mission branch is not discovered at all; S1b (Events owns continuity) | [O] D4, D3 |
| 9 | #5936 | 3,5 | A teammate's first coordination status write refuses `COORDINATION_WORKTREE_UNMATERIALIZED`; the remedy changes nothing | The coordination worktree must exist for a write | comp: the write creates the local branch from the owning remote's tracking ref and materialises the worktree (`src/kernel/git/tracking_branch.py:1`). Reads still refuse (row 8): an asymmetry | [R]; [O] D4 |
| 10 | #7806 | 2,5 | Review refuses where the lane exists only on the remote | Same as row 9, for lanes | comp | [R] |
| 11 | #5780, #5758, #5759; `second-clone-origin-reconciliation-01M48V8W` | 5 | A teammate's pushed rejection is not seen; `consolidate` lands rejected work, exit 0 | Gates trust the local clone's status branch | comp: `ORIGIN_STATUS_STALE` probes; status part S1b | [R] spec |
| 12 | #7809, #7806, #7802, #7808, #7759; `clone-and-ephemeral-state-gates-01M8127W` | 5 | Five gates broke in teammate clones and cloud sessions | "the state a gate needs is a local ref, already pushed where needed" | comp | [R] spec |
| 13 | #7310, #7507, #7541 | 3,5 | `next` silently recreated a missing coordination worktree; `next` showed 0% when it was empty; `implement` crashed when it was unmaterialised | Creation of the worktree on demand; reads go through the worktree | comp: a notice line, a committed-branch read and a blocked decision | [O] D5; [R] CHANGELOG.md:123, 224-225 |
| 14 | #8566 (commit 4a2943d9) | 3 | After `consolidate --abort` removed the coordination worktree, "a Mission whose meta.json lives on that branch was unfindable by every command but the next consolidate" | The worktree acts as a locator: identity is found by directory presence | comp: keep the worktree while its branch survives (Operator ruling 2026-12-25) | [R] commit |
| 15 | #5406, #7544 | 3 | `consolidate` after `--abort` refuses "lanes.json is no…" | Same as row 14 | comp (rebuild the worktree) | [R] |
| 16 | #7546, #7551, #7550, #7595, #7601, #7792, #7602 | 3 | A default Mission settled to `lanes_with_coord`: <br>• target read from the root; <br>• commits land in the wrong checkout; <br>• banners fall back to `main`; <br>• `accept` prints a `.worktrees/...-coord` path; <br>• `finalize-tasks` reports `commit_created` from the root; <br>• a protected-branch check judged the root's branch | `meta.json` lives in the coordination worktree after settlement, while many readers read the root (projection between checkouts) | comp, one command at a time | [R] CHANGELOG.md:231-233, 259 |
| 17 | #7633 | 2,3 | A status commit ran in a checkout that the status read never looked at; a late HEAD mismatch | The write checkout and the read checkout were chosen by different code | root, for that pair: both now come from the placement seam | [R] CHANGELOG.md:255-256 |
| 18 | #8176, #8238 | 4,5 | With `meta.json` absent, writes fell back to whatever branch was checked out (exit 0) | Fallback to ambient branch | root: refuse (`PLANNING_CHECKOUT_MISSING`, `MISSION_METADATA_UNRECORDED`). Open: a `meta.json` without `target_branch` still selects the checked-out branch (#8238); working-tree-only writers still write (CHANGELOG.md:360) | [R] |
| 19 | #8004 | 1,2 | A pruned worktree pointer gave `MissionMetaReadError` from adoption | Flagless adoption probes a checkout the user did not name | comp (fall back to R) | [R] |
| 20 | #6956, `owned-create-root-refuses-mission-worktree-01M6GRFM` | 1,3 | `create --owned-checkout <coord-worktree>` scaffolded a Mission inside another Mission's coordination worktree | The create-time minter ran only the claim check | root, for that minter (refuse at create) | [R] spec |
| 21 | #8600, #8617 (27 Dec) | 1,3 | Owned coordination Mission: `next` read a workspace it had just made as UNMATERIALIZED; the seed commit was refused "every time" and the records stayed untracked | Probes at `repo_root` while the worktree lives under `owned.repository_root` | comp: a `_coord_root` helper; the owned arm commits in the coordination worktree | [R] commits 0a621b37, 881db474 |
| 22 | #7434 | 1 | `record-analysis --report-only` in an owned checkout recorded the root charter's digest, so `next` saw it as stale | Charter location resolved from the root | comp | [R] CHANGELOG.md:211 |
| 23 | #7554, #7547 | 2 | A lane test run imported the root checkout's source through its editable install; a review passed unfixed code | Interpreter or package location is not the lane | comp (provenance refusal) | [R] |
| 24 | #7942 | 2,3 | Prompts said artefacts are "visible from the primary checkout", which was false | Prose restating a location rule | root (prompt names the actual directory) | [R] |
| 25 | #8096, #7887, #7929, #8025 | 3 | Status events lost outside the coordination worktree; `consolidate` rewrote other Missions' `status.json` | Status projection between branches | comp; S1b | [R] |
| 26 | #8221 (fixed); #8233, #8234 (open) | 5 | Backfill seed rows differ per clone; no repair | Clone-local inputs (`shell_pid` frontmatter) | comp / open; S1b | [R] CHANGELOG.md:327, 347 |
| 27 | commit 0cefc3c2 | 5 | Two clones advancing one run produce a union history neither made | Run progression committed per clone, merged by a driver | comp (refuse at merge); S2b (operational facts through Events) | [O] D5 (divergence not detected at advance) |
| 28 | #6366, `charter-preflight-fresh-checkout-01M56P1S` | 5 | `next` hard-blocked in a fresh owned checkout: `synthesized_drg stale` | Committed derived state drifted | root (auto-heal and re-stamp) | [R] |
| 29 | #2610, #7022, #7076 | 4 | A nested clone walked up into the enclosing primary; tests escaped their temp roots | Ancestor walk with no boundary | root (boundary stop; `GIT_CEILING_DIRECTORIES` only, `paths.py:236-242`) | [R] |
| 30 | #8520, #8557 | 2 | Self-heal aborted the operator's merge in the lane checkout; the staged resolution was lost silently | The tool acts in a persistent lane checkout it does not own exclusively | comp (`LANE_CHECKOUT_OPERATION_IN_PROGRESS`) | [R] commits |
| 31 | #7173, #7211, #7212, #7214 | 2 | 54 stale worktrees (36 GB); prune dropped reflog-only commits; non-CAS delete; fork clone never sees a landing | Persistent checkouts with no owner of their lifecycle | comp (`doctor workspaces --prune`, plus follow-ups) | [R] `kitty-specs/lane-worktree-friction-research-01M6QS30/research/named-examples.md` |
| 32 | #6142, ADR `2026-10-10-1` (Increment 1) | 4 | Ambient location enters through command entries ("held by hand-placed never `Path.cwd()` assertions") | No typed declaration-first entry | partial root (Increment 1); Increment 2 not done | [R] spec |
| 33 | none found (new, observed) | 2,3 | `agent tasks status` reports `mission_type: ""` for a `lanes_with_coord` Mission once its coordination worktree exists. Before materialisation, the fresh clone reported `software-dev` | The identity anchor resolves to the coordination directory, which has no `meta.json`: `tasks_status_cmd.py:274` → `resolve_handle_to_read_path` → `.worktrees/<slug>-coord/...` | open (status legs S1b; the identity leg is not) | [O] D5b |
| 34 | none found (new, observed) | 2 | `spec-kitty next` (query) from a lane worktree: "must run from the main repository … creates/manages worktrees" | `_legacy_main_repo_guard` → `require_main_repo` → `".worktrees" in cwd.parts` (`next_cmd.py:149-160`; `context_validation.py:70`) | open (by design, but over-broad) | [O] D6 |

Evidence quality. Rows 1–2, 5–6, 11–12, 20, 28 and 32 are read from Mission specs. Their problem statements were written by the fixing session, so they are first-hand but not independent. CHANGELOG rows carry "Before/After" text from the same sessions. I did not read the issue bodies on GitHub (limitation).

## 3. Demonstrations

Each block is trimmed. `$L3` is `/tmp/claude-0/s/094344826610/scratchpad/l3`.

### D1. A default Mission disappears when the root checkout leaves its branch (settings 2, 4)

```text
# r1 on main; create from a subdirectory
$ cd r1/sub/deep && spec-kitty agent mission create alpha --mission-type software-dev --json
  "mission_dir": ".../r1/kitty-specs/alpha-01MAXTTK"          # subdir correctly resolved to root
  "mission_branch": "kitty/mission-alpha-01MAXTTK", "topology": "single_branch",
  "topology_source": "default", "current_branch": "kitty/mission-alpha-01MAXTTK"
# create switched the ROOT checkout to the Mission topic branch; spec.md left untracked (#846)

$ git checkout main          # untracked spec.md stays behind in kitty-specs/alpha-01MAXTTK/
$ spec-kitty agent tasks status --mission alpha-01MAXTTK --json
  {"ok": false, "error": {"code": "status_failed",
   "message": "Tasks directory not found: .../r1/kitty-specs/alpha-01MAXTTK/tasks"}}
$ rm -rf kitty-specs    # (spec moved aside)
$ spec-kitty agent tasks status --mission alpha-01MAXTTK --json
  {"code": "MISSION_NOT_FOUND", "message": "No mission found for handle \"alpha-01MAXTTK\".
   If this is a legacy mission whose meta.json lacks a mission_id, run
   `spec-kitty migrate backfill-identity` to backfill it."}
$ spec-kitty next --agent claude --mission alpha-01MAXTTK --json
  "error_code": "MISSION_NOT_FOUND", "remediation": "Run 'spec-kitty doctor topology' ..."
$ spec-kitty doctor topology   ->  "Mission Topology Audit — 0 mission(s)"

# Same state, after `git worktree add $L3/r1-wt kitty/mission-alpha-01MAXTTK`:
$ cd r1-wt && spec-kitty agent tasks status --mission alpha-01MAXTTK --json   -> OK (adopted owned checkout)
$ cd r1    && spec-kitty agent tasks status --mission alpha-01MAXTTK --json   -> MISSION_NOT_FOUND
```

What it shows:
- [O] The Mission is local and its branch exists, yet from the root it is "not found". The error offers a legacy-identity remedy that does not apply. `doctor topology` lists nothing.
- [O] An untracked leftover, or a stale root copy, changes the answer. A root copy without `tasks/` gives a different error, and a root copy with `meta.json` makes the lookup succeed through the holder (`_with_explicit_holder`).
- [R] Mechanism:
  - `MissionNotFoundError` (`src/specify_cli/context/mission_resolver.py:209-231`) always names backfill.
  - `resolve_mission` falls back to root-less discovery only for covered Missions (`mission_resolver.py:1072-1076`).
  - `root_less_match` (`src/specify_cli/missions/planning_branch_holder.py:526-549`) and `held_dir(..., root_copy_only=True)` (`planning_branch_holder.py:469`) skip a Mission with no root `meta.json`.
  - "Covered" means `explicit_planning_rule_applies` (`src/mission_runtime/resolution.py:1222-1236`), which is explicit `lanes_with_coord` only.
- [I] Identity is answered by "is there a directory with `meta.json` in this working tree". The #7980 fix added a git-backed locator for one topology cell.

### D2. A Mission created on a protected target exists in one clone's working tree only (settings 3, 5)

```text
# r1 on main; explicit lanes_with_coord
$ spec-kitty agent mission create gamma --mission-type software-dev --topology lanes_with_coord --json
  "result": "success", "commit_to_target": null,
  "uncommitted_artifacts": [ spec.md (#846),
    meta.json  "Generated scaffold could not be committed to the protected or unavailable target branch.",
    tasks/README.md, tasks/.gitkeep (same) ]
$ git status --short   ->  ?? kitty-specs/
# only status.events.jsonl was committed, on kitty/mission-gamma-01MAXTYP (coordination branch)
$ git push origin kitty/mission-gamma-01MAXTYP
$ git clone remote.git c3 && cd c3 && git branch kitty/mission-gamma-01MAXTYP origin/kitty/mission-gamma-01MAXTYP
$ spec-kitty agent tasks status --mission gamma-01MAXTYP --json   -> MISSION_NOT_FOUND (backfill remedy)
$ spec-kitty doctor coordination --mission gamma-01MAXTYP         -> "Error: Mission not found"
```

What it shows:
- [O] `create` exits `success`, but the Mission's identity (`meta.json`) is untracked in one clone. Its coordination branch, carrying the status events, is pushable and pushed.
- [O] A teammate's clone, holding the coordination branch locally, cannot find the Mission. The "found from the coordination branch's creation event" path of #7980 did not find it either. [I] It probably needs `meta.json` on the target branch.
- [R] `src/specify_cli/cli/commands/agent/mission_create.py:727-745` discloses the uncommitted files. The `next_step` text speaks only of `spec.md`.

### D3/D4. A fresh clone: default Mission invisible; coordination Mission refused for reads, auto-materialised for writes (setting 5)

```text
# default Mission alpha pushed (main + kitty/mission-alpha-01MAXTTK); fresh clone c2 on main
$ spec-kitty agent tasks status --mission alpha-01MAXTTK --json   -> MISSION_NOT_FOUND (backfill remedy)

# explicit lanes_with_coord Mission delta, created on topic branch `feat` (meta.json committed there)
$ git clone -b feat remote.git c4 && cd c4
$ spec-kitty agent tasks status --mission delta-01MAXTZM --json
  "Cannot read .../status.events.jsonl: the branch 'kitty/mission-delta-01MAXTZM' exists only on a
   remote ... Run in order: `git -C .../c4 branch kitty/mission-delta-01MAXTZM
   refs/remotes/origin/kitty/mission-delta-01MAXTZM`, then `spec-kitty doctor coordination
   --mission delta-01MAXTZM --fix`. Error code: STATUS_SURFACE_REF_REMOTE_ONLY."
$ spec-kitty next --agent claude --mission delta-01MAXTZM --json -> same refusal
$ git branch kitty/mission-delta-01MAXTZM refs/remotes/origin/kitty/mission-delta-01MAXTZM
$ spec-kitty agent tasks status ... -> OK, mission_type "software-dev";  git worktree list -> c4 only
$ spec-kitty next --agent claude --mission delta-01MAXTZM --result success
  Materialized the coordination worktree for delta-01MAXTZM at .../c4/.worktrees/delta-01MAXTZM-coord.
  [STEP] delta-01MAXTZM @ discovery   Run ID: 55ca540d...
$ git status --short -> ?? kitty-specs/... none; ?? kitty-ops/   (an Op record left untracked)
# local-only state written: .kittify/runtime/runs/55ca540d.../state.json (gitignored),
#                          .kittify/runtime/feature-runs.json, ~/.spec-kitty/spec-kitty-prompts/...
```

What it shows:
- [O] The read path refuses on a remote-only branch and prints a two-step manual remedy. The write path (#5936, [R] CHANGELOG.md:150) creates the same branch automatically. Running `next --result` creates a worktree, `.worktrees/<slug>-coord`, as a side effect.
- [O] A default Mission in a fresh clone gets no remote-only remedy at all (D3). The #5287 remedy is reached only when the read surface is resolved, which needs the Mission to be found first.
- [R] Status refusal code: `src/specify_cli/coordination/status_service.py:215`. Materialisation notice: `src/specify_cli/cli/commands/next_cmd.py:1324`. Materialisers: `src/specify_cli/coordination/surface_resolver.py:1023` (`materialize_coord_surface_for_write`, 6 call sites in 6 files) and `src/specify_cli/coordination/commit_router.py:1511`.

### D5. Two clones advance one run; nothing refuses at advance (settings 3, 5)

```text
# c4 pushed its discovery advance; r1 fast-forwarded its coord worktree to it
$ (r1)  spec-kitty next --agent claude --mission delta-01MAXTZM --json
  {'kind':'query','mission_state':'discovery','run_id': None, 'step_id':'discovery'}
$ (c4)  same -> run_id '55ca540daf75...'
$ (r1)  spec-kitty next ... --result success   -> [STEP] @ specify  Run ID: 55ca540d...
$ (c4)  spec-kitty next ... --result success   -> [STEP] @ specify  Run ID: 55ca540d...
r1 coord: 5339c8f chore(next): record next invocation   (parent 6d27230)
c4 coord: 1d4d926 chore(next): record next invocation   (parent 6d27230)   -> diverged
```

What it shows:
- [O] Continuity is partial. The step position, and even the run id, are recovered from the committed `mission-events.jsonl` in another clone. The run directory (`.kittify/runtime/runs/<id>`, gitignored) is not.
- [O] Both clones advanced the same run with no refusal, and their coordination branches now diverge. Commit 0cefc3c2 ("refuse at merge two clones' advances of one run") catches this at merge time, not at advance. [R] The run store is `Path.cwd()/.kittify/runtime/runs` by default (`src/runtime/next/_internal_runtime/engine.py:197-200`). Callers pass the resolved root: [O] a `next --result` from `r2/docs/deep` wrote to `r2/.kittify/runtime`, which is correct.

### D5b. The identity anchor and the status surface disagree (setting 3)

```text
$ for cwd in r1, r1/.worktrees/delta-coord, c4 (after materialisation), c4/.worktrees/delta-coord, r1/sub:
    spec-kitty agent tasks status --mission delta-01MAXTZM --json  -> mission_type ''   (all five)
# before the coord worktree existed, c4 reported mission_type 'software-dev'
$ python -c "resolve_handle_to_read_path(r1,'delta-01MAXTZM')"
  .../r1/.worktrees/delta-01MAXTZM-coord/kitty-specs/delta-01MAXTZM   # contains only *.jsonl
```

[R] `src/specify_cli/cli/commands/agent/tasks_status_cmd.py:264-295` resolves three legs in one command:
- the identity anchor, through `resolve_handle_to_read_path`, with a cwd fallback through `get_status_read_root(st.cwd)` (`:274`, `:280`);
- the tasks directory, through `placement_seam(...).read_dir(WORK_PACKAGE_TASK)` (`:291`);
- the status, through the read door.

The identity leg lands on the coordination directory, which has no `meta.json`, so `mission_type` comes back blank. [I] This shows "one question, several resolvers" inside a single command.

### D6. Lane worktree: reads work, `next` is refused, a spec commit from the lane is refused (setting 2)

```text
# r2: topic branch, --topology lanes, WP01 implemented -> .worktrees/lam-01MAXV4X-lane-a
$ cd .worktrees/lam-01MAXV4X-lane-a
$ spec-kitty agent tasks status --mission lam-01MAXV4X --json -> {'in_progress': 1}       # OK
$ spec-kitty agent tasks status --json                       -> mission lam-01MAXV4X     # sole-active default OK
$ spec-kitty next --agent claude --json
  Error: 'next_step' must run from the main repository
  Current location: Inside worktree lam-01MAXV4X-lane-a ... Change to main repository: cd .../r2
  This command creates/manages worktrees and must run from the main repository.
  Running from inside a worktree would create nested worktrees, corrupting git state.
$ echo note > kitty-specs/lam-01MAXV4X/research/note.md
$ spec-kitty spec-commit kitty-specs/lam-01MAXV4X/research/note.md -m note --mission lam-01MAXV4X
  kitty-specs/lam-01MAXV4X/research/note.md: refused (WRONG_SURFACE)
  Error: Artifact(s) not present at resolved placement (topic, worktree=.../r2); commit would
  no-op against the wrong surface and was not created.
$ spec-kitty agent tasks mark-status T001 ... ; move-task WP01 --to for_review   -> success
  topic: 6e1654f chore(spec-kitty): status transition WP01    # status committed in the ROOT checkout
# both mission create paths refuse inside any worktree:
$ (coord wt / r1-wt) spec-kitty agent mission create ... -> "Cannot create missions from inside a worktree."
```

What it shows:
- [O] The guard protects worktree creation, but it also refuses a pure query. It is triggered by a path segment (`".worktrees" in cwd.parts`, `context_validation.py:70`), not by what the command is about to do. `next_cmd.py:149-160` keeps it "byte-for-byte" as `_legacy_main_repo_guard`.
- [O] A planning artefact written where the agent stands (the lane, which holds a fork-time copy of `kitty-specs/`) is refused. The file is left in place. The remedy says where it is not, not where it should be written.
- [O] Status moves from the lane succeed and commit in a *different* checkout (the root, on `topic`). This works, but it is invisible from the lane's own `git log`.
- [I] The lane's copy of `kitty-specs/` is the medium of #6466 and #5744. It is also what makes the spec-commit refusal necessary.

### D7. Two root rules give opposite answers for the same path (setting 2)

```text
$ python -c "get_status_read_root(r2/.worktrees/lam-01MAXV4X-lane-a)"       -> .../r2/.worktrees/lam-01MAXV4X-lane-a
$ python -c "canonical_status_read_root(r2/.worktrees/lam-01MAXV4X-lane-a)" -> .../r2
```

[R] `src/specify_cli/core/paths.py:555` documents "Prefers the current worktree root … the fix for #984". `src/specify_cli/missions/_read_path_resolver.py:1037` documents "a root that the worktree registry disposes as a lane worktree is re-anchored … (#6466)". Both are called today: 7 calls in 6 files, and 8 calls in 4 files.

### D8. An owned checkout: invisible without the flag, the env override cannot name it, and owned-ness does not travel (settings 1, 4, 5)

```text
$ git worktree add -b own1 $L3/own1 main && cd $L3/own1
$ spec-kitty agent mission create omega --mission-type software-dev --owned-checkout . --json
  "mission_dir": ".../own1/kitty-specs/omega-01MAXV3B", "topology": "single_branch", "target_branch": "own1"
status --mission omega-01MAXV3B from:
  own1               -> 'software-dev'  (adopted)
  own1/kitty-specs   -> 'software-dev'
  r1 (root)          -> MISSION_NOT_FOUND (backfill remedy)
  r1-wt              -> MISSION_NOT_FOUND
  r1 --owned-checkout $L3/own1 -> OK
$ cd r2 && SPECIFY_REPO_ROOT=$L3/own1 spec-kitty agent tasks status --mission omega-01MAXV3B
  -> MISSION_NOT_FOUND     # override collapsed to r1 by get_main_repo_root
$ (own1) spec-kitty next ... --result success  -> commit "chore(next): persist omega-01MAXV3B advancement"
  run state: own1/.kittify/runtime/feature-runs.json (gitignored), not r1/.kittify/runtime
$ git clone -b own1 remote.git c5 && cd c5
$ spec-kitty agent tasks status --mission omega-01MAXV3B -> 'software-dev'   # now an ordinary root Mission
$ spec-kitty next ... --json -> mission_state 'discovery', run_id None       # run identity not carried
$ spec-kitty agent tasks status --mission omega-01MAXV3B --owned-checkout . 
  -> OWNED_CHECKOUT_IS_REPOSITORY_ROOT
```

What it shows:
- [O] "Owned" is a property of where a checkout sits relative to the repository root. It is not recorded as a fact of the Mission. The same Mission is owned in one clone and ordinary in another, and an automation that always passes `--owned-checkout` breaks in the second.
- [O] From any other checkout, the Mission is reported as not existing, not as "held by checkout X". `SPECIFY_REPO_ROOT` is collapsed to the main worktree (`paths.py:205-211`), so it cannot select an owned checkout.
- [R] Adoption is inferred from cwd and falls back silently to R (`owned_mission.py:651-705`, "fall back to R" at `:685`). It is validated once per command through `_owned_checkout.py:133-181`.

### Not run

- [R] Consolidation and acceptance, `lanes_with_coord` lanes, the coordination teardown and the `doctor` repairs: these need full review cycles. I fell back to reading for rows 14–16 and 25.
- No Charter service or Events service was needed or used.

## 4. Clusters by root mechanism

Diagram: one question ("where does Mission M's artefact X live, and where may I write it?") is answered on separate paths.

```mermaid
flowchart LR
  Q["Mission handle + cwd"] --> R1["root collapse<br/>paths.py:214/380/446<br/>kernel/repo_root.py:73"]
  Q --> R2["cwd adoption<br/>owned_mission.py:651"]
  Q --> R3[".worktrees literal<br/>context_validation.py:70<br/>paths.py:340"]
  R1 --> I["identity: kitty-specs/ dir with meta.json<br/>mission_resolver.py:1027"]
  I -->|explicit lanes_with_coord only| H["holder lookup<br/>planning_branch_holder.py:526"]
  I --> T["topology predicates<br/>context.py:181 (51 calls / 26 files)<br/>resolution.py:1212,1222"]
  T --> P["placement_seam (288 calls / 129 files)"]
  T --> S["status read door / commit router"]
  S --> M["materialise coord worktree on demand<br/>surface_resolver.py:1023, commit_router.py:1511"]
  Q --> G["get_status_read_root (prefer cwd worktree)<br/>paths.py:555"]
  I --> C["canonical_status_read_root (never lane)<br/>_read_path_resolver.py:1037"]
```

| Cluster | Mechanism | Rows | User-visible consequence | Demo | What it currently protects (so removal is not naive) | Reconstruction |
|---|---|---|---|---|---|---|
| **C1. Root collapse plus cwd adoption** | Every root resolver collapses a linked worktree to the main worktree. Owned-ness is recovered afterwards by inferring it from cwd, with a silent fallback to R | 1, 3, 19, 20, 21, 22, 32 | <br>• An owned Mission is invisible from other checkouts. <br>• `SPECIFY_REPO_ROOT` cannot select it. <br>• Owned-ness is lost in a clone. <br>• Each owned code path needs its own "where does the owned thing live" fix (#8600, #8617, #7434) | [O] D8 | <br>• One home for repository-level state (`.kittify` config, migration ledger, run index, Op records). <br>• Never treating a lane's fork-time copy as authoritative. <br>• No ambient write into a checkout the Mission does not own (#3128 incident). <br>• The Architect's ruling that an owned checkout is a valid writer must hold | Not addressed by S1b, except that the owned status log location becomes the service's concern (ruling 25 Dec, Q1) |
| **C2. Identity inferred from a working tree** | A Mission exists where `kitty-specs/<slug>/meta.json` sits in the working tree being looked at. Git-backed discovery is added per topology cell | 7, 14, 15, 16, 18, 33; D2 | <br>• `MISSION_NOT_FOUND`, with a misleading backfill remedy, for a Mission whose branch is local or on the remote. <br>• A stale root copy changes the answer. <br>• Removing a worktree makes a Mission unfindable (#8566). <br>• Blank `mission_type` | [O] D1, D2, D3, D5b, D8 | <br>• No git calls on ordinary lookups (NFR-001 in `mission_resolver.py:1080-1084`). <br>• No guessing among several branches that carry the same slug. <br>• Refusal instead of fallback to the ambient branch (#8176) | **Not addressed by S1b.** The rulings make Core address Events by `mission_id`. Core still has to map a handle to its artefacts' location |
| **C3. Two resolvers, one question** | Opposite rules (`get_status_read_root` against `canonical_status_read_root`), several legs inside one command, and write and read chosen separately (#7633) | 3, 4, 5, 17, 33 | <br>• Board and commit disagree. <br>• `--force` is needed on legal moves (#6466). <br>• Blank identity fields | [O] D5b, D7 | <br>• #984: a detached worktree must not read the primary's divergent copy. <br>• #6466: a lane's fork-time copy must never count | Status leg: S1b (reads by `mission_id` through the read client). The identity and tasks legs remain |
| **C4. Topology and location predicates at call sites** | `routes_through_coordination` has 51 calls in 26 files (48 call sites at 7b376ae0; [R] re-verified: grown). Other predicates: `explicit_planning_rule_applies`, `default_mission_rule_applies`, `is_worktree_context`, the `.worktrees` literal | 2, 7, 16, 34 | <br>• Fixes cover one cell; default, landed and legacy Missions keep the old defect (#7980 against D1). <br>• Read-only queries are refused by write-oriented guards (D6) | [O] D1, D6 | <br>• Partition purity: PRIMARY kinds never on the coordination ref, COORD kinds never on a lane (#2160, #3371, #2549). <br>• No nested worktrees | Partly S1b: status-kind routing to the coordination branch retires. Artefact routing and the guards remain |
| **C5. Projection between branches and checkouts** | Identity and planning on the target or Mission branch; status and progression on the coordination branch; lane copies of `kitty-specs/`; consolidation projects between them | 6, 8, 11, 16, 25, 26 | <br>• Wrong-branch commits. <br>• Lost or rewritten status. <br>• Banners naming `main`. <br>• Remote-only refusals | [O] D3/D4; [R] the rest | <br>• Shared history through git push and pull (the direction's §3.6 / SC-004 continuity). <br>• Review evidence from refs | **S1b** for status (Events owns persistence and continuity; no Core status git work). Planning-artefact projection is not superseded; S4 for consolidation |
| **C6. Creation of worktrees on demand, and the worktree as a locator** | Writes, and `next --result`, materialise `.worktrees/<slug>-coord`. Reads refuse or read the committed branch. Removing the worktree hides the Mission | 9, 10, 13, 14, 15, 21 | <br>• A read refuses and a write silently auto-creates (asymmetry). <br>• The side-effect worktree must be managed later (#7173). <br>• Mission lost after `--abort` | [O] D4 | <br>• Git can only commit to a branch through a checkout. <br>• The coordination record must be committed, not left untracked (#8617) | S1b / S2b for status and progression records. Tracer, decision and review bookkeeping still needs a home |
| **C7. Persistent lane checkouts the tool acts in** | Lane worktree as the tool's workspace, with a fork-time copy, editable installs and operations in progress | 23, 30, 31, D6 | <br>• Silent loss of a staged resolution. <br>• 36 GB of stale checkouts. <br>• A review passes unfixed code | [O] D6; [R] | <br>• Parallel agents each have isolated files. <br>• Review ranges from lane refs | Not S1b. Friction research (`kitty-specs/lane-worktree-friction-research-01M6QS30/research.md`): checkouts are under 10% of friction; coordination and consolidation dominate |
| **C8. Clone-local state** | Uncommitted scaffolds (`spec.md` by design, #846; `meta.json` on a protected target); `.kittify/runtime/runs` gitignored; `kitty-ops/` left untracked; run progression merged per clone | 26, 27, 28; D2, D5 | <br>• A Mission that `create` called a success does not exist for a teammate. <br>• Two clones advance one run without a refusal | [O] D2, D5 | <br>• Branch protection (no commits on protected `main`). <br>• Spec not committed while empty (#846) | S2b for operational facts (progression). The `meta.json`-on-protected-target case is not covered by any slice I found |

## 5. Mechanisms a later recommendation might remove: consequence and guarantee

| Mechanism | Consequence (demonstrated or read) | Guarantee it protects now | Superseded? |
|---|---|---|---|
| `.worktrees` literal guard on `next`, `implement`, `consolidate` (`context_validation.py:70,183`; `next_cmd.py:149-160`; `implement.py:402`; `consolidate.py:1145`) | [O] D6: query refused in a lane; refusal text claims worktree creation | Prevents nested `.worktrees/` inside a lane, and running consolidation from a checkout it will delete | No |
| `is_worktree_context` create refusal (`src/specify_cli/core/mission_creation_roots.py:63-64`) | [O] D6, D8: refused in any linked checkout without `--owned-checkout` | A Mission is not created inside another Mission's coordination or lane worktree (#6956) | No |
| Root collapse (`paths.py:205-211,214,380,446`; `kernel/repo_root.py:73`) | [O] D8: env override and other checkouts cannot see an owned Mission | Single repository-level state home; lane copies never authoritative | No (status log location: S1b) |
| Flagless adoption (`owned_mission.py:651-705`) | [O] D1, D8: answers differ by cwd; silent fallback to R | No write into a checkout the caller did not stand in or name (#3128) | No |
| Directory-presence identity (`mission_resolver.py:209-231,1027-1076`; `planning_branch_holder.py:456-549`) | [O] D1–D3: `MISSION_NOT_FOUND` with the wrong remedy; stale copies change answers | Cheap lookups; refusal rather than guessing (#8176) | No |
| `get_status_read_root` against `canonical_status_read_root` | [O] D7: opposite answers for the same path | #984 and #6466, as above | Status reads: S1b |
| Coordination worktree materialisation (`surface_resolver.py:1023`; `commit_router.py:1511`; `next_cmd.py:1324`) | [O] D4: a write creates a worktree that a read refused to infer | Coordination records committed to their branch (#8617, #5936) | Status and progression: S1b / S2b |
| Remote-only read refusal (`status_service.py:215`) | [O] D4: a manual two-step remedy | Never read history from a stale remote-tracking ref | S1b (Events continuity) |
| Per-command "read where the Mission keeps metadata" fixes (rows 16, 21, 22) | [R] Each is a separate defect per command | Correct target and charter per Mission | Partly S1b (status); identity and charter not |

## 6. Method

- [R] Git log: the 400-commit window spans only 2026-12-22 to 2026-12-27. 40 commits match the keyword filter. The window is too short for a history, so the main harvest was CHANGELOG.md (rc9 and Unreleased, lines 20–550) and Mission specs in `kitty-specs/` named after these settings (about 150 directory names match).
- [R] Test proxy: `find tests -name 'test_*[0-9][0-9][0-9][0-9]*.py'` gives 353 files. 100 of them match `owned|worktree|coord|clone|root|cwd|lane|checkout|fresh|remote|primary|placement|surface|toplevel|subdir` in the file name. This is a name match only; I did not classify the tests by content.
- [R] Earlier independent quantification (Core's own research, `kitty-specs/lane-worktree-friction-research-01M6QS30/research.md`, window 2026-08-06 to 2026-11-06):
  - lane, worktree and coordination friction is 24–32% of all friction;
  - the persistent per-lane checkout alone is under 10%;
  - most of it is from the coordination topology and the consolidation transaction.
  This is consistent with my clusters C4–C6 outweighing C7.
- [R] Re-verified Switchyard (Core 7b376ae0) at b003da20: `routes_through_coordination` grew from 48 to 51 call sites (26 files). `placement_seam` has 288 calls in 129 files. Root resolvers by name, counted as references: `locate_project_root` 181, `get_main_repo_root` 217, `resolve_canonical_root` 61, `resolve_canonical_repo_root` 8, `is_worktree_context` 13.

## 7. Recommendations (for the synthesis; this lens's view only)

- [Rec] Treat C2 (identity inferred from a working tree) as the first-order mechanism. It is not superseded by S1b, and it produces the most misleading user-facing errors.
  - A handle should resolve to an identity record that is independent of which checkout holds it.
  - The answer should be "Mission M is held at checkout X / branch B (not checked out here)", never "not found, backfill identity".
  - This fits the placement page's candidate "a destination that cannot be determined is refused, not defaulted": the refusal should name what *was* found.
- [Rec] Remove topology-cell scoping from locators (C4). Any lookup fix for "Mission held elsewhere" should apply to every topology. D1 shows the default-topology gap left by #7980.
- [Rec] Separate "this command will create or delete worktrees" from "cwd is under `.worktrees`". Keep the nested-worktree guarantee on the operations that create worktrees, and drop the guard from queries (D6).
- [Rec] Make owned-ness a recorded fact of the work context, not a position relative to the repository root, so it survives clones (D8). This follows the 25 Dec ruling that a separate owned checkout is a valid writer.
- [Rec] Do not preserve `get_status_read_root`, `canonical_status_read_root`, coordination-worktree materialisation *for status*, or the remote-only status refusal as designs. They are superseded by S1b. Recover their guarantees (#984, #6466, the never-read-stale rule) as acceptance scenarios on the Events read client.
- [Rec] Close the D2 gap: on a protected target, `create` should refuse, or commit identity somewhere that travels. It should not report `success` with `meta.json` untracked in one clone.

## Limitations

- I did not read GitHub issue bodies. Symptoms are as recorded in CHANGELOG, Mission specs and commit messages, written by the fixing sessions.
- The commit window is 5 days. Older history is seen only through CHANGELOG and specs.
- Not run: consolidate, accept, review, `lanes_with_coord` lane worktrees, `doctor coordination --fix`, and the owned plus coordination combinations (#8600, #8617).
- The test-name proxy is crude.
- D1–D8 used one fixture Mission Type, and Missions with no or one work package. Behaviour with real lanes in `lanes_with_coord` may differ.
- I did not trace why #7980's "found from the coordination branch's creation event" did not find gamma in D2. My reading that it needs `meta.json` on the target is [I].
- Side effect outside the scratchpad: the global skills refresh and caches (§1).

## Open questions

1. Should Mission identity (`meta.json`) travel independently of its planning artefacts, for example as an identity record addressed by `mission_id`, given the Events rulings? Which undertaking-custody decision owns that: "Where an undertaking's records are kept"?
2. Is the asymmetry in D4 (writes auto-create local branches and worktrees; reads refuse) intended policy, or an accident of separate fixes (#5936 against #5287)?
3. Should two clones advancing one run be refused at advance time (D5), or is merge-time refusal (0cefc3c2) the intended guarantee? Does S2b move this to Events?
4. Is `create` on a protected target with explicit `lanes_with_coord` (D2) a supported path at all? Which slice owns it?
5. Is the `mission_type: ""` read in D5b reported anywhere? I found no issue number.
