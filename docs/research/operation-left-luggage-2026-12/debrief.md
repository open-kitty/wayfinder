---
okf_version: "0.2"
title: "Operation Left Luggage: the debrief"
description: "Debrief: how Core at b003da20 resolves destinations, workspaces and artefact locations, where an undertaking's material moves, and what that means for the custody candidate."
doc_status: draft
updated: 2026-12-30T00:00:00Z
type: Context
kind: Explanation
tags: [research, left-luggage, custody, placement, workspace, core, events]
related:
  - research/operation-left-luggage-2026-12
  - research/operation-left-luggage-2026-12/commission
  - research/operation-left-luggage-2026-12/evidence
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/information-ownership
  - architecture/domain/work-context
  - architecture/logical-architecture
  - plans/open-decisions
  - research/operation-switchyard
audience:
  - profile: architect
    guidance_text: What the code does today, which of it the reconstruction already retires, how the candidate decomposition holds up against it, and the questions put to you.
  - profile: kitty-maintainer
    guidance_text: A path-resolution and artefact I/O map of Core main with locations, the defects that trace to it, and which mechanisms are superseded. It authorises no implementation.
---

# Operation Left Luggage: the debrief

*Research evidence and advice, 28 December 2026. Not architecture, not
guidance and not a decision. One research session, working as a governed Op
(`01MAXTG5SJW803G530J56KTRB4`) on the released Spec Kitty 4.0.0rc9,
commissioned by the Operator as relayed by the Custodian Lab dispatcher
([commission](./commission.md)). Core was read, and its own build run in
throwaway repositories, at
[`b003da20`](https://github.com/open-kitty/spec-kitty/tree/b003da20c0d9b6eda133e7eff71d01554faa7fd8);
nothing in Core was changed. Code references are paths in Core at that
revision. Everything cited from Core is evidence, never intended
architecture.*

Labels: **[O]** observed by running Core main's build; **[R]** read in code
or records at the pin; **[I]** this research's interpretation; **[Rec]** its
recommendation. **Decided** and **Candidate** carry the meaning of the
[domain hub](../../architecture/domain/README.md#standing-of-statements) and
are used only for Wayfinder text that already has that standing.

> [!NOTE]
> **Superseded in part, 30 December 2026.** Wherever this debrief advises a
> verb in Core's CLI as the first step, before or instead of a service
> (sections 2, 7.3, 8, 9.2, 10 and Q5 in 11), that sequence is no longer the
> preferred direction ([note in section 8](#8-composition-a-against-composition-b)).
> The findings stand as evidence. The text is kept as written.

## 1. Baseline, method and the review actually performed

- **Pins.** Core `open-kitty/spec-kitty` main at `b003da20` (27 December
  2026), a shallow clone of 400 commits back to 22 December. Wayfinder main
  at `ee9d5ee`. Events was not read except as consumer evidence (below).
- **Already commissioned, kept apart from current main.** The Core
  reconstruction is the umbrella Mission
  `kitty-specs/definition-driven-work-package-execution-01MAMCBB/` (Core
  issue 8538) with slices S1, S3, S2b, S4, S5 and S6
  (`slices/README.md`). S1b, or S1b-α, moves Core's status reads and writes
  onto the Events 13 service clients by `mission_id` and retires Core's status
  Git work, under the
  [rulings of 25 December](../../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md).
  **No S1b-α Mission text, branch or pull request was found in Core** [R]; its
  scope here is taken from Wayfinder's records and from the files that other
  Missions name as S1b-α's (`kitty-specs/core-docs-alexandria-01MAQJEF/spec.md`,
  C-001). Core's own `docs/architecture/definition-driven-execution.md` uses
  "S1b" for a different scope, guard follow-ups (a naming collision).
- **Squad.** Four isolated, read-only lenses with one common brief
  ([evidence](./evidence/README.md)): resolution tracing (L1), artefact I/O
  and publication (L2), defect correlation with demonstrations (L3),
  consumer and composition comparison (L4). Then an opposed reviewer (L5),
  given the commission, the reports and the code, asked to argue against
  the candidate decomposition, the commission's assumptions and the lenses.
- **What the review is and is not.** All five were started by this session
  and shared its briefing. Their agreement is **not** independent
  verification. The coordinator re-read in the code eight load-bearing claims, two of them qualified,
  ([coordinator verification](./evidence/coordinator-verification.md)); L5
  re-checked others. No one outside this session reviewed the work.
- **Consumer evidence.** spec-kitty-events issue 455 (MOES-Media, 27 December
  2026), read once as a rendered page by this session; its body and the Lab's
  comment of 28 December are summarised in L4's brief. GitHub issue bodies of
  Core were not readable from this session; issues are cited as they appear
  in Core's code, commits, `CHANGELOG.md` and Mission specifications.

## 2. Headline

1. **There is no single resolution mechanism.** [R] Core answers six
   different questions with six resolver families: project root, Mission
   identity, the Target, workspaces, coordination materialisation and Op
   record location. Most families have several independent paths inside
   them. The placement seam (`mission_runtime/resolution.py:3430`,
   `:4206`) is now used very widely (about 290 calls in 129 files), but it
   answers only *which directory or ref holds an artefact kind*, and it
   calls back into `specify_cli` for root, identity and Target.
2. **The seam locates; it does not store.** [R] `PlacementSeam` exposes
   `write_target`, `read_dir` and `write_dir` and nothing else. Every caller
   does its own file I/O on the path it is given. Many writers into a Mission
   directory do not ask the seam, and the write primitives are duplicated.
   Agent-authored material (spec, plan, research, contracts, checklists,
   work-package bodies) never passes through Core's write path at all: Core
   scaffolds, validates and commits it.
3. **Identity and the Target are inferred from where a command runs.**
   - A Mission exists where its `meta.json` is on disk in the checkout being
     looked at (`context/mission_resolver.py:209-231`, `:1027-1076`) [R].
   - `next` without `--mission` picks the only Mission in this checkout;
     `consolidate` without `--mission` parses the checked-out branch's name
     (`consolidation/resolve.py:81-114`) [O].
   - When `meta.json` is absent, the Target falls through `origin/HEAD`, the
     checked-out branch, `main`/`master`/`develop`, then the literal
     `"main"` (`core/git_ops.py:354`), a documented "feature-branch bias"
     [R]. Observed: `agent mission branch-context` reported another Mission's
     branch as the Target, with exit 0 and the label
     `target_branch_source: current_branch` [O].

   On read, this is the opposite of Wayfinder's Candidate rule that a
   destination that cannot be determined is refused, not defaulted
   ([placement](../../architecture/domain/placement-and-lifetimes.md#co-located-and-separated-arrangements)).
   A default taken *at create* from the checked-out branch, recorded and
   reported, is a different case: the destination is then determined.
4. **The defects follow.** [O] The same handle gets different answers from
   the repository root, a linked checkout and a fresh clone. `create` can
   report `success` while the Mission exists in one clone's working tree
   only. Two clones advance one run with no refusal. Most fixes in the record
   are compensating additions for one topology or one command; three fixed
   the mechanism itself.
5. **The reconstruction retires the status half, not the artefact half.**
   [I] S1b, S2b and S4, as commissioned, supersede Core's status append and
   parse, its three status-read doors, status Git commits and projections,
   and materialising coordination worktrees for status. They leave Mission
   identity lookup, Target resolution, artefact placement and publication,
   owned-checkout adoption, lane-worktree guards and Op record location
   untouched. No S1b-α text was found in Core, so this is a statement about
   commissioned intent, not about code.
6. **The candidate decomposition is weaker than the problem it answers**
   (§7). The problem is real and demonstrated. But "undertaking custody" is
   largely Wayfinder's Decided work-context concern under a new name, and
   the "undertaking identity" it would hold has no realisation in Core:
   `mission_id` identifies a *Mission arrangement*, not the Undertaking, and
   Governed Operations, the other arrangement, are keyed by invocation id
   under `kitty-ops/`. Core also inverts Wayfinder's authority table: it
   derives Work Package facts *from* the task documents. Five refinements
   follow (R1 to R5); the opposed review's dissent, that no new logical
   capability is needed yet, is kept beside them.
7. **The user benefit is reachable with narrow Core changes** whatever the
   decomposition: refuse instead of defaulting the Target on read; a recorded
   identity index that does not depend on the checked-out branch; refuse
   `create` on a protected Target rather than leave identity untracked; one
   list-and-read verb with `--json`. That verb is composition A without its
   HTTP adapter. A suits three of the four situations compared; B gains only
   as a hosted shared service, which is not commissioned (§8).

## 3. As-is: how places are resolved

### 3.1 Path-resolution table

A curated cut of L1's table (§4.1 there) with L2's writers and publication
behaviour merged in. **C** converges on the placement seam; **D** diverges
(an independent path answering the same question); **B** bypasses it
(composes or decides the place itself). Locations are in Core at `b003da20`.

| Command or caller | Logical role | Resolver | Inputs and defaults | Physical destination | Writer / reader | Publication or persistence | Fallbacks | C/D/B |
|---|---|---|---|---|---|---|---|---|
| `agent mission create` | project root | `core/paths.py:214`; `core/mission_creation_roots.py:59-89` | cwd; `SPECIFY_REPO_ROOT`; `--owned-checkout` | main checkout, or the owned checkout | — | — | refuses inside any linked checkout without `--owned-checkout` [O] | D |
| `agent mission create` | Target | `core/mission_creation_protected_mint.py:435` | `--target-branch`, else **the checked-out branch** | `meta.json` `target_branch` | Core (`mission_metadata.write_meta`, atomic) | scaffold commit; on a protected target `meta.json` is left untracked [O, L3 D2] | IC-13 guard replaces a Mission branch with the primary [O] | D |
| `agent mission create` | artefact directory | `core/mission_creation_scaffold.py:170` | slug, ULID → mid8 | `<root>/kitty-specs/<slug>-<mid8>/` | Core copies templates (`shutil.copy2`); the agent writes content | `spec.md` deliberately uncommitted while empty (#846) | — | B (composed inline; grammar shared with the seam) |
| `setup-plan`, `branch-context` | Target | `cli/commands/agent/mission_branch_context.py:66` | `meta.json` in the resolved directory | a branch name | — | — | **current branch, then `"main"`**, documented and labelled `target_branch_source: current_branch`, exit 0 [O] | D |
| `setup-plan` | plan | `mission_setup_plan.py:649-672`, `:1009` | recorded definition's template | PRIMARY Mission directory | template copy; agent fills | `commit_for_mission` on PRIMARY once substantive | — | C (read) |
| `finalize-tasks` | tasks index, WP frontmatter | `mission_finalize_bootstrap.py:552`, `:798` | `wps.yaml` (agent) | PRIMARY | Core regenerates `tasks.md`; at least five WP-frontmatter writers | finalize commit plus a recorded planning pin (`mission_finalize_planning_pin.py:181`) | — | C/B |
| `finalize-tasks` | Coordination | `lanes/topology_settlement.py:469-489` → `coordination/workspace.py:302` | slug, mid8, settled topology | `.worktrees/<dir>-coord/`; the topic branch is re-stamped from Contribution to Coordination (`:489`) | — | — | rollback removes the worktree and keeps the branch | B |
| `implement` | workspace | `workspace/context.py:882,1398` → `lanes/lane_checkout.py:284` | WP id, `lanes.json`, persisted context, owned fact | repository root, `.worktrees/<slug>-<lane>`, or the owned checkout | — | — | a persisted context record can supply the path (`:1129-1165`) | D |
| `agent tasks move-task` | status write | `tasks_move_task.py:280,766`, `coordination/commit_router.py` | topology, kind | coordination worktree or Mission branch | `status.events.jsonl` via `events/event_bridge.py:59` | `BookkeepingTransaction` commit (`coordination/transaction.py:1456`) | a kind-blind leg (`tasks_move_task.py:759`) | C — **superseded by S1b** |
| `next` | Mission identity | `cli/commands/next_cmd.py:801-834` | `--mission` optional | **the only selectable Mission in this checkout** [O] | — | — | lists candidates when 0 or >1 | D |
| `next` | run state | `runtime/next/run_index.py:119` | repository root | `.kittify/runtime/runs/` (gitignored) | Core | none: local to one clone | — | B |
| `next --result` | Coordination | `next_cmd.py:1324`, `coordination/commit_router.py:1511` | — | creates `.worktrees/<slug>-coord` on its own [O] | — | coordination commit | — | B — status leg superseded by S1b |
| `agent action review` | Coordination, review cycle | `cli/commands/agent/workflow.py:2654` → `coordination/surface_resolver.py:1023`; `review/cycle.py:338-365,1523` | slug | materialises the coordination worktree **before reading** | Core writes `review-cycle-N.md` | COORD commit; durability checked by `git show` byte comparison (`cycle.py:829-833`) | review-cycle read falls back to the primary copy (`cycle.py:246-260`), a recorded decision so that an earlier rejection is not missed | B / C |
| `consolidate` | Mission identity | `consolidation/resolve.py:81-114` | `--mission` optional | seam directory name | — | — | **parses the checked-out branch's name** [O] | D |
| `consolidate` | Target | `core/paths.py:929` | flag > merge state > `meta.json` > primary | a branch | — | status union, merge drivers, late projection of coordination commits onto the Target (`bookkeeping_projection.py:630-655`, `consolidation/drivers.py`, `phase_teardown.py:367-437`); push only with `--push` (`phase_finalize.py:47-70`) | `resolve_primary_branch` | D — status projections superseded by S1b; landing predicates by S4 |
| `get_feature_target_branch` (14 callers) | Target | `core/paths.py:888` | primary `meta.json` | a branch | — | — | `resolve_primary_branch` | D |
| any status read | status | `status/read_surface.py:222` and two other doors | Mission | coordination worktree, coordination ref, write checkout, or consolidated Target | 57 direct reads bypass the door | — | ref read when the worktree is absent; root checkout before seeding | C/D — **superseded by S1b** |
| decisions ledger | decision documents | `decisions/service.py:282-320`, `decisions/store.py:130-203` | `seam.read_dir(DECISION_LEDGER)` | PRIMARY `decisions/` | Core (own atomic write) **into a `read_dir` result**, against the seam's contract | no Core commit of the ledger was found | — | C (misused) |
| retrospective | retrospective | `retrospective/writer.py:40` (its own home authority) | Mission | PRIMARY | Core | `commit_for_mission` | legacy read from gitignored `.kittify/missions/<id>/` (`writer.py:160-200`) | D (deliberate second authority) |
| `dispatch`, `profile-invocation complete` | Op record | `invocation/op_custody.py:72`, `:118` | cwd, `--owned-checkout` | `<invoking checkout>/kitty-ops/<id>.jsonl` [O] | `invocation/writer.py:230-295` (`kernel.event_log_append`) | committed on the checked-out branch (`invocation/executor.py:574-651`) | project root when cwd is outside the repository (documented); closure searches every worktree | B (no Mission, no role) |

### 3.2 Commands, resolvers and places

```mermaid
flowchart LR
  subgraph CLI
    create["mission create"]
    plan["setup-plan / branch-context"]
    fin["finalize-tasks"]
    impl["implement"]
    mv["move-task"]
    nxt["next"]
    rev["review"]
    cons["consolidate"]
    disp["dispatch / complete"]
  end
  subgraph Fam["resolver families"]
    root["project root<br/>paths.py:214, :446<br/>find_repo_root"]
    ident["Mission identity<br/>meta.json on disk here<br/>mission_resolver.py:1027"]
    tgt["Target<br/>paths.py:888 → git_ops.py:354"]
    seam["placement seam<br/>resolution.py:3430 (locates only)"]
    ws["workspace<br/>workspace/context.py:882"]
    mat["coordination materialisers<br/>surface_resolver.py:1023, coord_seed.py:1177"]
    ops["Op custody<br/>op_custody.py:72"]
  end
  P1[("root checkout<br/>kitty-specs/slug-mid8")]
  P2[(".worktrees/…-coord")]
  P3[(".worktrees/…-lane")]
  P4[("owned checkout")]
  P5[("invoking checkout/kitty-ops")]
  P6[(".kittify/runtime (one clone)")]
  AMB(["ambient state:<br/>cwd, checked-out branch"])

  create --> root --> P1
  create -.-> AMB
  plan -.->|"meta absent"| AMB
  fin -.->|"own join"| P2
  impl --> ident
  impl --> ws --> P3
  ws --> P4
  mv --> seam
  seam --> ident
  seam --> tgt
  seam --> mat --> P2
  nxt -.->|"sole Mission here"| ident
  nxt -.-> P6
  rev -.->|"materialise before read"| mat
  cons -.->|"branch-name parse"| AMB
  cons --> tgt
  tgt -.->|"meta absent"| AMB
  ident --> P1
  disp -.-> ops --> P5
```

*Solid edges converge on a family's resolver; dashed edges are bypasses,
inferences from ambient state, or side effects. L1 §5 has the fuller
diagram.*

### 3.3 Where routes converge, diverge and go around

- **Converge.** [R] Most Core-authored artefacts end in
  `commit_for_mission` (`coordination/commit_router.py:257`) and status in
  `BookkeepingTransaction`; both end in `safe_commit`. Lane and coordination
  names are composed in one module (`lanes/branch_naming.py`). The
  `kitty-specs` base name now has one owner, `kernel/project_layout.py:19`,
  an improvement since Switchyard, with four re-declarations left.
- **Diverge.** [R] The Target is stored four ways under five names
  (`target_branch`, `merge_target_branch`, `lanes.json`, consolidation
  state), read by 17 functions in 13 modules. The partition of an artefact is
  decided twice: by kind when writing (`write_dir`) and again **by path**
  when committing (`commit_router.py:1129-1173`). They agree only because one
  table maps both, and `mission-events.jsonl` is a file the table does not
  know (L2 §1). Two status-root rules give opposite answers for the same lane
  path (`core/paths.py:555` against `missions/_read_path_resolver.py:1037`)
  [O, L3 D7].
- **Go around.** Agent writes always do. Op records never meet the seam. The
  coordination worktree is created by at least seven `git worktree add`
  sites and four materialisers, two of them on read paths [R].
- **Extra copy and projection steps** [R, L2 §4]: status seeded into the
  coordination area at create; seed and restore on the first coordination
  write; a staging copy from the primary checkout into the coordination
  worktree at commit time; a recorded planning pin at finalize; and at
  consolidation the status union and rematerialisation, the merge drivers
  and the late projection of coordination commits.
- **Qualification.** [R] Not every fallback is silent. After consolidation,
  `write_dir` sends coordination-kind writes to the primary Mission directory
  as a documented phase rule (#8149, `resolution.py:3612-3630`); only an
  inner `return fallback` (`:3631-3632`) is a fallback. The review-cycle
  read fallback and the Op-record root fallback are documented, and
  `branch-context` labels its guess. The lenses called some of these silent;
  this debrief does not (§7.4).

### 3.4 How Core talks to Events today

[R] Core appends to and parses `status.events.jsonl` itself, through a local
file adapter behind the `EventBridge` port (`events/event_bridge.py:12-14`,
`:59`). It imports the Events package in process for models, validation and
reducers. Its one HTTP client (`services/client.py`) does launcher handshake,
health and shutdown only. Status is then committed and projected with Git.
All of this is what S1b retires. *Mission progression*
(`runtime/next/progression_record.py:95`) is appended by Core directly and
committed on the coordination target (`mission_v1/events.py:49-97`).

## 4. Which mechanisms are legitimate, and which are not

L1 §6 classifies 22 mechanisms. In summary [I]:

| Class | Mechanisms |
|---|---|
| **Legitimately different arrangements** | Topology itself (single branch, lanes, lanes with coordination) as a supported dimension; planning branch against merge Target in the PR-bound flow; one destination playing several roles (`single_branch`); lane naming in one module; an owned checkout as a separate writer (ruled valid on 25 December); the nested-worktree refusal on operations that create worktrees; branch protection; partition purity (PRIMARY kinds never on the coordination ref, #2160, #3371, #2549). |
| **Historical duplication** | Several project-root resolvers; the literal-slug identity fallback; the Target's extra stores; `resolve_command_repo_target` "the ONE typed producer" with two callers; `kitty-ops` spelled in six places; the persisted workspace context beside `lanes.json`; duplicated atomic writers and frontmatter writers; three status-read doors. |
| **Compensating machinery** | `resolve_primary_branch` on read paths and the current-branch fallbacks, documented as a "feature-branch bias" (#6152 is its acknowledged follow-up); holder probes for a Mission held on another branch (#7980), gated to explicit `lanes_with_coord` only (`resolution.py:1222`); coordination worktree materialisation on read; the worktree-preferring status read root; per-command "read where this Mission keeps its metadata" fixes (#8600, #8617, #7434). |
| **Competing assumptions** | A Mission is where its `meta.json` is on disk; the slug is the directory's name (`resolution.py:653`); "the only Mission here" is the Mission meant; the checked-out branch is the Target and the identity; step position lives in one clone (`.kittify/runtime/runs`, as Crossroads found); an Op record belongs to whichever checkout ran the command; owned-ness is a position relative to the repository root, not a recorded fact. |

## 5. Defects and recurring difficulty

L3 built a table of 34 defects and ran eight demonstrations on Core main's
own build in throwaway repositories ([L3](./evidence/lens-3-defects.md)).
Its clusters, with the user-visible consequence each was shown to have:

| Cluster | Mechanism | Shown consequence | Protects today | Reconstruction |
|---|---|---|---|---|
| **C2. Identity inferred from a working tree** (largest) | A Mission exists where `kitty-specs/<slug>/meta.json` sits on disk here; Git-backed discovery is added per topology cell | [O] A default Mission reads `MISSION_NOT_FOUND` from the root once the root leaves its branch, with a remedy (`migrate backfill-identity`) that does not apply (D1). A stale untracked copy changes the answer. Removing a coordination worktree hid a Mission from every command but one (#8566). | No Git calls on ordinary lookups; no guessing between branches with one slug; refusal instead of ambient fallback (#8176) | **Not addressed** |
| **C8. Clone-local state** | Uncommitted scaffolds; gitignored run state; untracked Op records | [O] On a protected `main` with `lanes_with_coord`, `create` returns `success` and leaves `meta.json` untracked; a teammate's clone holding the coordination branch gets `MISSION_NOT_FOUND` (D2). Two clones advance one run with no refusal; their coordination branches diverge (D5). | Branch protection; no empty spec committed (#846) | Progression: S2b. The untracked `meta.json` case: no slice found |
| **C4. Topology and location predicates at call sites** | `routes_through_coordination` (43 to 57 in 26 files, by method), `.worktrees` path guards | [O] A read-only `next` query is refused inside a lane worktree with text claiming it would create nested worktrees (`context_validation.py:70`, `next_cmd.py:149-160`) (D6). Fixes cover one cell; the default Mission keeps #7980's defect (D1). | No nested worktrees; partition purity | Status routing: S1b. Artefact routing and guards remain |
| **C1. Root collapse and cwd adoption** | Every root resolver collapses a linked checkout to the main one; owned-ness is re-inferred from cwd | [O] An owned Mission cannot be seen from other checkouts without the flag; `SPECIFY_REPO_ROOT` cannot select it; in a fresh clone it is ordinary and `--owned-checkout .` refuses (D8). | One home for repository-level state; no write into a checkout the caller did not name (#3128) | Not addressed |
| **C3. Two resolvers, one question** | Opposite status-root rules; identity, tasks and status by three routes in one command | [O] `agent tasks status` reports `mission_type: ""` once the coordination worktree exists (D5b, **new; no issue found**); opposite roots (D7). | #984 and #6466 | Status leg: S1b |
| **C5, C6. Projection between branches; worktrees created on demand** | Status and progression on the coordination branch, identity and planning on the Target or Mission branch; writes create worktrees that reads refuse to infer | [O] A status read on a remote-only coordination branch refuses with a two-step manual remedy; `next --result` creates `.worktrees/<slug>-coord` itself (D4). | Shared history through push and pull; coordination records committed, not left untracked (#8617) | Status and progression: S1b, S2b. Coordination-role *artefacts* (review cycles, matrices, traces): open |
| **C7. Persistent lane checkouts** | The tool works inside lane checkouts it does not own exclusively | [R] Self-heal aborted an operator's merge and lost a staged resolution (#8520, #8557); 54 stale worktrees, 36 GB (#7173). Core's own research put lane checkouts under 10% of friction; coordination and consolidation dominate (`kitty-specs/lane-worktree-friction-research-01M6QS30/research.md`). | Isolation for parallel agents | Not S1b |

[R] Fix history: most fixes in these settings add a narrow refusal or locator
for one topology or command (#7980, #5287, #5936, #7806, #8566, #8600, #8617,
#7546 family). Three fixed the mechanism: the `locate_project_root` split
(#1971), refusal when metadata is absent (#8176, though #8238 leaves a
`meta.json` without `target_branch` selecting the checked-out branch), and
aligning the status write and read checkouts (#7633). As a rough proxy, 100 of
353 test files named after an issue fall in these settings, by file name only.

## 6. What the reconstruction already supersedes

[I] Combining L1 §8, L2 §8 and L3 §4. "Do not preserve" means: recover the
guarantee as an acceptance scenario on the successor, then retire.

| Superseded, do not preserve | By |
|---|---|
| Status append and parse (`status/store.py`, `events/event_bridge.py` local adapter, `_SlugResolver`); the three status-read doors and the 57 bypassing reads; status lock roots; the worktree-preferring status root (`paths.py:555`) and `canonical_status_read_root` | S1b |
| Status commits, the status merge driver, the status union at consolidation, fold-before-flatten, status seeding into the coordination surface, coordination materialisation *for status*, the remote-only status refusal | S1b ("no git work for status") |
| `mission-events.jsonl` progression appends | S1b with the 25 December persistence rulings |
| In-process Events imports | the full cut of 26 December, executed by S1b and S5 |
| Operational facts written as Core files; landing evidence read from Git windows | S2b; S4 |

| Not superseded by any slice found |
|---|
| Mission identity by `meta.json` on disk; slug from the directory name; sole-Mission and branch-name selection |
| Target resolution and its four stores; the ambient-branch fallbacks |
| Placement and publication of authored artefacts (PRIMARY and coordination-role documents), the commit doors and the staging copy |
| Owned-checkout adoption by cwd; lane-worktree path guards |
| Op record location and closure by search |
| `meta.json` left untracked on a protected Target while `create` reports success |
| Clone-local step position, beyond the facts S2b moves |

The guarantees to recover before retirement are named in L3 §5: #984 (a
detached worktree does not read the primary's divergent copy), #6466 (a
lane's fork-time copy never counts), never reading history from a stale
remote-tracking ref, and committed coordination records (#8617).

## 7. Challenging the candidate decomposition

The candidate direction of 28 December is quoted in the
[commission](./commission.md#the-commission). What the evidence says about
each part, after the opposed review
([L5](./evidence/lens-5-opposed.md)).

### 7.1 Where Wayfinder already agrees

[R] Most of the direction restates Decided or Candidate Wayfinder text
([L4 §2.1](./evidence/lens-4-composition.md)): responsibilities are logical
and not services; places are not identifiers ("Does not own: anything that
must outlive the environment",
[providing places to work](../../architecture/logical-architecture.md#the-responsibilities));
roles are independent of physical placement; finding is not authority; an
undeterminable destination is refused; a missing destination is reported
distinctly from an empty one; one authority per fact; endpoints are not
services; Events must not discover records through Core's layout, `meta.json`
or Git topology
([disposition of Events 402](../../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md),
section F).

### 7.2 Five refinements

**R1. Undertaking custody is a grouping inside the Decided work-context
seat, not a new domain.** [R] "Custody remains seated within the work
context", and "No domain is added"
([placement](../../architecture/domain/placement-and-lifetimes.md#custody-and-continued-availability);
[disposition of Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.3). Work context already covers what work needs to know and to
use. [I] Read as part of that concern, next to custody of contributions and
results and to providing places to work, the candidate fits. Read as a new
logical responsibility beside coordination, it renames what is Decided and
reopens its seat. **Opposed view, kept:** no new capability is needed until
there is a write path or a second consumer; "responsibilities must earn
their existence through the work they perform". This research agrees that
the first slice does not need one.

**R2. Keep three identity questions apart.** [R] The Undertaking's identity
is "independent of its coordination arrangement", and "several
[arrangements] may follow one another under one Undertaking"
([information ownership](../../architecture/domain/information-ownership.md#who-is-the-authority-for-what));
Mission and Governed Operation are both arrangements
([glossary](../../context/glossary.md)). Core mints `mission_id` at create
(`core/mission_creation.py:713`) and keys Op records by invocation id. Events
addresses by `mission_id` since 13.0.0. [I] So:
1. *who establishes and answers for an Undertaking's identity*: answering
   for an Undertaking, as Wayfinder already allocates it;
2. *which identifier the ecosystem addresses by today*: `mission_id`, an
   identifier of one Mission arrangement;
3. *who holds the index from that identifier to the material*: work
   context.

The candidate's "undertaking custody (undertaking identity, …)" fuses the
three. Keying custody to `mission_id` would exclude Governed Operations and
could not express a succession of arrangements under one Undertaking. If
custody also *mints* identity, coordination, Events clients and every
consumer depend on it for every operation: the hub L4 §7 warned of. The
narrower reading survives: custody holds the index and resolves a handle to
material by recorded identity, from any checkout, and refuses an absent or
ambiguous identity by naming what it did find.

**R3. The direction of authority between documents and facts is an open
question, not a design default.** [R] Wayfinder lists "a plan document" and
"task files, prompts" as *derived representations* of arrangement state and
of the Work Package statement, whose authority is coordinating work. Core
does the reverse: Work Package identity comes from `wps.yaml` and
`tasks/WP*.md`, `tasks.md` is regenerated from `wps.yaml`, and five writers
touch work-package frontmatter. [I] In Core the document is the source and
the fact is derived. So a custody that "holds authored working material"
would hold Core's de facto authority over Work Packages, which is the
"second authority over progression" the candidate excludes. L4's split
(document in custody, fact with coordination) states the intended model, not
Core's. Which direction is intended goes to the Architect (§11, Q3).

**R4. Custody's Git effects are not workspace infrastructure's.** [I] The
candidate gives workspace infrastructure "Git and isolation primitives". The
primitives, yes. But in the Git arrangement a commit on a declared ref is at
once the revision, the durability and the handing-in: it is custody's
*effect*, applied conditionally, as Wayfinder places it
([incorporation in three parts](../../architecture/domain/placement-and-lifetimes.md#incorporation-in-three-parts)).
Folding commit, ref update and merge into the provider of places fuses an
environment with what must outlive it, which the
[not-fused table](../../architecture/logical-architecture.md#carried-together-and-not-fused)
excludes. Meaning versus mechanism holds as *layering*: custody decides what
is kept and where it is published; workspace infrastructure supplies the
operation.

**R5. Read and list first; publication is the hard part and stays open.**
[R] Today the publication decision is taken by path in `commit_for_mission`
(`coordination/commit_router.py:1129-1173`), by five ad hoc commit doors and
by the agent's own `spec-commit`; agents write files directly. [I] A
read-only adapter leaves Core's commit router as the custodian of writes,
which is acceptable for a first slice that only reads, and not as an end
state. Whether custody later ingests what performers write in a working
place, or performers write through custody, is the Architect's (§11, Q6).
Concurrent authorship of one document by several agents or people (#163) is
the strongest reason to keep the first slice read-only: in Git, concurrency
is merge, and an HTTP write path beside it would be a second custody
definition by construction.

### 7.3 The commission's assumptions

| Assumption | What the evidence shows | Disposition |
|---|---|---|
| #455 shows a general capability | [R] One third-party consumer, local, and partly a regression: Events served the read until its 13 cut of 25 December. But agents in other sessions and the CLI read the same material, and the dashboard's history shows the need recurring (#4249, #4768, #6422). | **Evidence of need, weak on breadth.** It justifies a read with safe refusals, not a service. |
| A and B are the only compositions | [I] (C) consumers read Git at a ref under a documented layout contract; (D) a Core CLI verb with `--json` only. | **C is excluded**: every consumer would re-implement Core's layout, the knowledge Events was made to give up. **D is A without its HTTP adapter** and is the first step (§8). |
| "Keep today's file-based arrangement" fits "no identity from a checkout path" | [R] Core finds Missions by walking `meta.json` in the working tree. Git-backed lookup across refs exists (`missions/_read_path_resolver.py:2112`, `branch_only_mission_metas`) but only the doctor calls it, and a holder lookup is gated to one topology. | **They fit only if "file-based" means committed objects at declared refs**, with identity independent of the checked-out branch; not working-tree files (§11, Q4). |
| "No mandatory documents per methodology" | [R] `setup-plan` refuses `SPEC_FILE_MISSING` whatever the definition says; the classifier is keyed by software-development file names; Crossroads found 19 step names with built-in file checks. S3 (steps by definition) is the commissioned remedy for the step checks. | **Not true of Core today.** Custody eligibility must come from the recorded definition (`runtime/next/mission_definition.py:331-349`), never from a kind list. |
| A decision citing an artefact revision keeps it distinguishable | [R] `spec.md` is uncommitted by design while empty (#846); `meta.json` can stay untracked (L3 D2); agent files are committed when the agent chooses. | **Holds only where the arrangement commits.** A working-tree read must be labelled; whether a hash suffices or the revision must be retained is open (§11, Q7). |

### 7.4 What else the opposed review changed

- **Four "silent" fallbacks were overstated** [R]: the `branch-context`
  fallback is documented and labelled in its output; the `write_dir`
  redirect after consolidation is the #8149 phase rule; the review-cycle
  read fallback is a recorded decision that stops a reviewer missing an
  earlier rejection, so removing it has a visible cost; the Op-record
  fallback to the project root is documented. None reverses a finding;
  they move mechanisms from "compensating" to "phase rule" or "recorded
  guarantee". This debrief uses the corrected readings.
- **Counts disagreed across lenses at one pin** (for example
  `routes_through_coordination` 43, 51 or 57 depending on method). No trend
  since Switchyard is claimed from them.
- **Search is not the remedy for identity.** "Held at branch B" for every
  topology would need enumerating checkouts and branches; the placement page
  implies "no … universal search of historical locations", and Core's
  NFR-001 forbids Git on ordinary lookups (`mission_resolver.py:1080-1084`).
  A recorded identity index at a declared place is preferred; search stays a
  doctor's aid, as `branch_only_mission_metas` is today.
- **Owned-ness is a workspace binding**, local to a clone by nature, not an
  undertaking fact. L3's "record owned-ness as an undertaking fact" is
  corrected in LL-8.
- **Missed by the lenses**: Op records as the records of an Undertaking
  arrangement (Wayfinder itself holds 100 under `kitty-ops/`); guidance
  delivery material (step prompts go to a namespace keyed by repository,
  `runtime/next/_tmp_namespace.py:103-104`, and are reaped; the frozen
  definition is a copy of Charter content inside the Mission directory); and
  concurrent authorship (#163).

## 8. Composition A against composition B

[I] From L4 §4, compared against the four situations the commission names.

| | A: CLI and HTTP adapters over one in-process domain service | B: the CLI as an HTTP client of one running service |
|---|---|---|
| **#455 desktop and loopback dashboard** | The app starts a loopback adapter beside the Events read service it already starts. | The same process, which must also run for every CLI read. Equal for the app; worse for the CLI. |
| **Local ungoverned undertaking, offline** | Nothing to start. | A service to start or spawn on each read: ports, tokens, lifecycle. **A clearly.** |
| **Shared human and agent workspace, cloud and local** | Each session reads its own clone, stamped with its source. | Better **only** as a network-hosted service with authentication and project registration: the shared-service design Events issue 417 leaves to the future. A loopback B cannot serve cloud and local together. |
| **The existing Git arrangement** | Wraps the existing resolver and Git reads in the user's repository. | Needs its own clone or access to the user's; doubles the checkouts to keep in step. |

- **The shared authority in the Git arrangement is the remote and its refs,
  not a process.** [I] "A local binding must not bypass a shared authority"
  then means: do not present the working tree as the published state, and do
  not write material without publishing it. It is enforceable in A by
  stamping every answer with its `source` and `revision`.
- **Where a shared custodian is declared,** the binding follows the shape
  Wayfinder already uses for an established governance provider
  ([incomplete resolution](../../architecture/logical-architecture.md#incomplete-resolution)):
  no custodian declared, ordinary local operation; declared and reachable,
  use it; declared and unavailable, report it and refuse what needs it, never
  fall back to local files. The arrangement must therefore *declare* its
  custodian (§11, Q4 and Q5).
- **The Events precedent.** [I] On 26 December the Architect superseded the
  in-process binding of Events' "one contract, two bindings". That
  constrains custody to one implementation per authority and to client-only
  access to another component's storage. It does not by itself choose B: it
  removed a *second implementation* of an independent component's authority,
  not an adapter over one implementation. Whether custody is a module of the
  composed product (A natural) or an independent component (B natural) is the
  deciding question (§11, Q5).
- **Recommendation.** [Rec] Take the first step as option D, a CLI verb
  with `--json` over one domain call (LL-4), which is composition A without
  its HTTP adapter. Add the loopback HTTP adapter over the same call when
  #455 integrates, both mapping one refusal enumeration. Do not build B
  until a hosted shared custodian is needed; design it then with Events
  417's registration questions. The dashboard's security record (§9.3)
  argues for not exposing HTTP before a consumer needs it.

> [!NOTE]
> **Superseded in part, 30 December 2026.** The Recommendation above, a CLI
> verb first and composition B only once a hosted shared custodian is needed,
> no longer states the preferred direction. The Architect does not accept "a
> requirement to embed this capability within the incumbent CLI architecture
> first", and names Core's CLI as "itself an intended consumer of the
> execution service"
> ([source record](../../context/architect-disposition-2026-12-30-execution-service.md)).
> The comparison and its findings stay as evidence: what B costs offline and
> locally is now something the service's design has to answer. The text is
> kept as written. The current design is
> [the design article](../../design/execution-domain-and-undertaking-custody.md).

### 8.1 Which records need shared custody, and which stay native

[I] L4 §5 classifies each kind found in Core. In short:

| Class | Kinds |
|---|---|
| **Shared custody candidates** (files in the repository under today's arrangement) | spec, plan, research, data model, contracts, quickstart, checklists, `tasks.md` content, WP prompt content, analysis reports and other definition-declared deliverables, retrospective; review narratives and acceptance or issue matrices (Coordination role) |
| **Split: document in custody, fact elsewhere** | decisions (`decisions/`: document; the decision with provenance: a fact, keeper open); reviews (narrative: document; verdict: Events) |
| **Coordination arrangement records held as files, not custody's authority** | `wps.yaml`, `lanes.json`, the placement binding in `meta.json` |
| **Identity record** | `mission_id` and display fields in `meta.json`: indexed and resolved by custody; the identifier of one Mission arrangement, not of the Undertaking (R2) |
| **Events-owned facts** | status log and snapshot, progression rows, decision log; Op records as target (today Core-written files; not covered by any slice) |
| **Charter-owned** | the recorded definition (custody holds the recorded copy and its fingerprint); guidance, doctrine and packs (only references are kept with the undertaking) |
| **Workspace-local and disposable** | lane and coordination worktrees, owned checkouts, locks, run state, derived views, `baseline-tests.json` |
| **Native files in the Target** | product files: custody of contributions and results, not undertaking custody |
| **Uncertain** | tracer files (`traces/`): performer evidence while work runs; no established dependency afterwards |

## 9. Candidate responsibility boundaries and simplification opportunities

### 9.1 Boundaries

```mermaid
flowchart TB
  subgraph CH["Charter"]
    DEF["definitions and governance<br/>(artefact kinds a definition declares)"]
  end
  subgraph PROD["Spec Kitty product composition"]
    COORD["operational coordination<br/>lifecycle, guards, progression;<br/>WP identity and standing"]
    EXEC["execution capabilities<br/>invoke actions, record attempts"]
    HAR["harness adaptation"]
    subgraph WC["work context (Decided seat)"]
      CUS["undertaking custody<br/>holds and resolves identity;<br/>list, read at revision, hand in, publish;<br/>scope and refusals"]
      CRES["custody of contributions<br/>and results (Target, Contribution)"]
      WS["workspace infrastructure<br/>places to perform; scoped FS,<br/>Git and isolation primitives"]
    end
  end
  subgraph EV["Events"]
    LED["durable facts and factual projections"]
  end
  UI["consumers: #455, agents, CLI"]

  DEF -->|"recorded definition"| CUS
  DEF --> COORD
  COORD -->|"which undertaking, which material"| CUS
  EXEC -->|"hands in material"| CUS
  EXEC --> WS
  CUS -->|"storage adapter (Git arrangement)"| WS
  CRES --> WS
  COORD -->|"decided facts"| LED
  EXEC -->|"attempt facts"| LED
  UI -->|"list / read by identity"| CUS
  UI -->|"status, history"| LED
  HAR -.->|"delivers material"| EXEC
  LED -.-x|"no artefact routes, no meta.json, no Git"| CUS
```

*[I] Logical, not components. Custody decides no progression, keeps no facts
and interprets no definition. Workspace infrastructure provides places and
primitives, and no identity. The crossed edge is the excluded relation.*

Three things the diagram does not settle, all questions for the Architect:
whether undertaking custody is a capability of its own or the holding part
of work context (Q1); which identity it is keyed by (Q2); and which way
authority runs between documents and facts (Q3).

### 9.2 Simplification opportunities

**Recommendations of this research, not ratified.** None is commissioned;
each would go through Core's own governance. They avoid everything §6 lists
as superseded. "Shown" names the demonstration of the consequence; an
opportunity without a shown consequence is marked as tidiness.

| ID | Opportunity | Shown | Guarantee to keep |
|---|---|---|---|
| LL-1 | **Refuse instead of defaulting the Target on read.** One reader of the recorded Target that refuses when it is absent or unreadable; retire the read-time current-branch and `"main"` fallbacks (`git_ops.py:354` on read paths, `mission_branch_context.py:66`, `workflow.py:1264-1296`); finish #6152 and #8238. The bias at *create*, recorded and reported, may stay. | [O] L1 §4.2: another Mission's branch reported as Target, exit 0 | #8176's refusal; the planning-branch against merge-Target distinction of the PR-bound flow |
| LL-2 | **A recorded identity index that does not depend on the checked-out branch**, committed at a declared place, for every topology; a miss names what *was* found instead of offering `migrate backfill-identity`. Not a search of checkouts and branches. | [O] L3 D1–D3 | NFR-001 (no Git on ordinary lookups); no guessing between branches carrying one slug; fail closed (FR-005) |
| LL-3 | **Retire selection by location**: `next`'s sole-Mission rule and `consolidate`'s branch-name parse become explicit refusals that list candidates. | [O] L1 §4.2 | none lost: both already list candidates on 0 or more than 1 |
| LL-4 | **One list-and-read verb with `--json`, by identity and kind**, over the placement seam, returning refs and content, never host paths, with the refusals of §9.3. The first step of composition A. | [R] nothing serves the #455 read today | Partition purity; eligibility from the recorded definition |
| LL-5 | **`create` on a protected Target refuses, or records identity where it travels**; it must not report `success` with `meta.json` untracked in one clone. | [O] L3 D2 | Branch protection |
| LL-6 | **Separate "this operation creates or deletes worktrees" from "cwd is under `.worktrees`"**: keep the nested-worktree refusal on operations that create worktrees; drop it from queries. | [O] L3 D6: a pure query refused | No nested worktrees |
| LL-7 | **Decide an artefact's partition once, by kind**, and stop re-deriving it from paths at commit time (`commit_router.py:1129-1173`). | [R] only; no consequence shown (the one mismatch, `mission-events.jsonl`, is superseded by S1b) | Partition purity |
| LL-8 | **Make the owned-checkout binding explicit and workspace-local**, so that `SPECIFY_REPO_ROOT` or a flag can name it and a fresh clone is not silently "not owned"; not an undertaking fact, since a place is local to a clone. | [O] L3 D8 | An owned checkout is a valid writer (25 December); no ambient write into an unnamed checkout (#3128) |
| LL-9 | **One owner each for `kitty-ops`, `.kittify` and the merge-state directory** in `kernel/project_layout.py`, beside `KITTY_SPECS_DIR` (Switchyard SO-2, less what S1b retires); one atomic write primitive and one frontmatter codec. | none: **tidiness**, to be done inside other work | none |
| LL-10 | **Report the new defect** that `agent tasks status` reads `mission_type: ""` once a coordination worktree exists. | [O] L3 D5b | — |

*Since 30 December 2026:* LL-4's "first step of composition A" is superseded
as a sequence, and "not proposed: a new service" below describes this
research, not the direction ([note in section 8](#8-composition-a-against-composition-b)).

Not proposed: a new service, a new store, a new logical capability for the
first slice, a topology redesign, removing any refusal that protects
integrity, removing the review-cycle read fallback (a recorded guarantee), or
any work on the status mechanisms S1b retires.

### 9.3 The first consumer slice, as a sketch

[I] Illustrative, for later design, from L4 §6: `list(undertaking_id,
revision?)` and `read(undertaking_id, ref, revision?)`, with the CLI verb and
the HTTP adapter over one domain call. The identity is `mission_id`; refs are
issued by the listing and are never host paths; eligibility is *held* (the
undertaking's material, excluding Events' records and workspace-local state),
*safe* (deny-by-default names, no dot segments, no symlinks, no credential
names) and *kinded* by the recorded definition. Every answer carries
`revision` and `source`. The refusal taxonomy maps the commission's five
categories onto #455's and the earlier Events contract's codes, and adds
`custody-unavailable` (unreachable is never empty), `revision-not-found` and
`revision-unsupported`. One choice is left open: Events answered a
non-eligible name as absent, so that the API cannot be used to discover
which secret files exist (§11, Q8). The vocabulary must stay the
domain's: `custody-unavailable` names an undertaking's material that cannot
be reached, not Core's `CoordinationWorktreeUnmaterialized`, a mechanism S1b
retires for status and that a published contract should not freeze.

Precedent, as evidence only: Events' read service served exactly this up to
`c4ae9879` and found Missions by walking `kitty-specs/*/meta.json`
(`FilesystemMissionArtifactSource.java:24-70` there), the knowledge since
ruled out for Events. Core's dashboard served it before that, with a history
of path traversal (#4249), a token leak (#4768) and `.env` files served
(#6422, `CHANGELOG.md:753`) [R]. Nothing in Core today serves it:
`check-prerequisites --json` reports which declared artefacts exist, with
absolute host paths, and reads none; the dossier indexer walks with `rglob`
and no size cap, symlink refusal or secret-name refusal
(`dossier/indexer.py:185-193`) [R].

## 10. Reconciliation with the worklist

The coordinating session read #163, #164, #165 and #180 themselves; the
lenses had only the commission's summary of them.

| Item | What this research adds | What it does not settle |
|---|---|---|
| [#164](https://github.com/open-kitty/wayfinder/issues/164), [where an undertaking's records are kept](../../plans/open-decisions.md#where-an-undertakings-records-are-kept) | Where the artefacts live today, who writes and publishes each, and which defects follow (§3 to §5). That the 25 December rulings settled event records and left authored material exactly where it was ("The specs, plans, etc. are still written as now"). The classification of §8.1. | Whether authored material moves to a service. The evidence argues against moving it first: the defects are in *how it is found*, not *where it is stored* (C2, C8). |
| [#165](https://github.com/open-kitty/wayfinder/issues/165), a shared Git and persistence library | Evidence of need inside Core alone: seven-plus `git worktree add` sites, Git argument lists across many files (132 at Switchyard's pin), duplicated atomic writers. Workspace infrastructure's primitives are the natural owner inside the product (R4). | Whether a library shared across repositories is warranted. Events' storage boundary is "a configured root, with no git"; custody in the Git arrangement must read Git. Their needs differ, so a shared library is not shown to be needed; the boundary rule ("must not become a back door") stands. |
| [#163](https://github.com/open-kitty/wayfinder/issues/163), a shared canvas | Concurrent authorship of one document is the reason to keep the first slice read-only (R5). A shared human and agent workspace is the one situation where composition B adds real consistency (§8), and only as a hosted service. Op records follow the invoking checkout and are found by search, which a shared canvas would expose. | Anything about the messagebox test, which was not read. |
| [#180](https://github.com/open-kitty/wayfinder/issues/180) | The investigation it commissions; refinements R1 to R5 and the opposed dissent; the A/B comparison; a slice sketch. | The decisions in §11. |
| [The default placement of coordination records](../../plans/open-decisions.md#the-default-placement-of-coordination-records) | The Coordination role's *authored* records (review cycles, matrices, traces) still ride the coordination branch and are projected onto the Target at consolidation; S4 replaces the predicates over Git windows, not this placement. | The default. |
| [Custody, the operational record and the Coordination destination](../../plans/open-decisions.md#custody-the-operational-record-and-the-coordination-destination) | [I] Since 25 December, Events keeps event facts, so the "custody covers all three places" reading survives only as logical keeping, with Events realising it for facts. In effect the three-way split is taken *for event facts*; for authored material in the Coordination role the question stays open. | Whether that narrowing is intended. |

The changes to the worklist made with this research are in the
[worklist section of 28 December](../../plans/open-decisions.md#questions-left-by-operation-left-luggage).

**For Operation Open Forum's design article on #180** (a parallel Lab
session; this research did not write it): the findings change the candidate.
"Undertaking custody" should be presented as part of the Decided work-context
concern; "undertaking identity" split into the three questions of R2; the
direction of authority between documents and facts marked open (R3); Git
effects kept with custody, not workspace infrastructure (R4); and the first
slice read-only, as a CLI verb before an HTTP adapter (R5, §8).

## 11. Questions for the Architect

Each is a decision with options; the research's reading is marked [I]. They
are recorded on the worklist and put to the Architect with this report.

*Since put:* the Architect answered Q1 to Q3 and left Q5 undecided, on
28 December 2026
([source record](../../context/architect-answers-2026-12-28-left-luggage.md)).
The text below is kept as written. *Since 30 December 2026* the reading given
under Q5 is superseded
([note in section 8](#8-composition-a-against-composition-b)).

1. **Q1. New capability or part of work context.** Is undertaking custody a
   new logical responsibility, or the holding part of the Decided
   work-context concern? [I] Part of work context.
2. **Q2. What "undertaking identity" means.** The Undertaking's identity,
   independent of its arrangement, or the Mission's `mission_id`? Are
   Governed Operations and their `kitty-ops` records in scope? [I] The
   Undertaking's; `mission_id` is today's addressing identifier for one
   arrangement; Governed Operations in scope, Op records not in the first
   slice.
3. **Q3. Direction of authority.** Wayfinder derives plan and task documents
   from coordination's facts; Core derives Work Package facts from the
   documents. Which is intended? [I] Wayfinder's, reached by S1 to S4's
   recorded definitions and facts, not by custody.
4. **Q4. "File-based" means what.** Committed objects at declared refs, with
   identity independent of the checked-out branch, or working-tree files?
   [I] Committed objects at declared refs; working-tree reads labelled.
5. **Q5. Module or component, and when HTTP.** Is custody a module of the
   composed product (composition A) or an independent component (B, by the
   Events precedent)? Is an HTTP adapter wanted before a consumer
   integrates? [I] A module with a published contract; the CLI verb first,
   the loopback adapter when #455 integrates.
6. **Q6. Agent-authored material.** Does custody ingest what performers
   write in a working place, or do performers write through custody? [I]
   Ingest first, and only after a read-only slice.
7. **Q7. Revisions of uncommitted material.** For a decision citing an
   uncommitted artefact, is a content hash enough to keep it
   distinguishable, or must the revision be retained? [I] A hash, with the
   arrangement saying it does not retain.
8. **Q8. Absent against withheld.** May a non-eligible or credential-named
   artefact be answered as absent, as Events did? [I] Yes, stated in the
   contract; "inaccessible" means a place that cannot be reached.
9. **Q9. Coordination-role documents and Op records.** Review narratives,
   matrices and tracer files: custody documents or Events facts? Op records:
   with the invoking checkout, the project, or Events? [I] Documents in
   custody, their verdicts facts; Op records left for a separate decision.

## 12. Contrary findings, limitations and disclosures

- **Contrary.** [R] Core has improved since Switchyard: one owner for
  `kitty-specs`; the placement seam widely adopted, failing loudly on a
  deleted or unmaterialised coordination worktree (`resolution.py:3496-3524`);
  owned-checkout coordination fixes of 27 December; Mission Types no longer
  defaulted at create. Not all fallbacks are silent (§3.3).
- **Counts.** Static greps at the pin; lenses counted by different methods
  (for example `routes_through_coordination` as 43, 51 or 57, `placement_seam(`
  as 271 to 292). Treat them as approximate, and no trend as shown. Switchyard's pin
  `7b376ae0` is outside the shallow clone, so changes since then are measured
  against its reported numbers, not by diff.
- **Not run.** `consolidate`, `accept`, `review`, lanes-with-coordination lane
  worktrees, and owned checkouts combined with coordination; those rows are
  read only. Several large modules were read in part (L2's limitations).
- **Not read.** Core issue bodies on GitHub; the S1b-α Mission (not found),
  so every "superseded by S1b" is commissioned intent; the messagebox test
  (#163). The lenses did not read #163 to #165; the coordinator did.
- **Independence.** One session and the delegates it started. The opposed
  reviewer shared the briefing. It checked 13 lens claims: 8 held, 4 were
  overstated and 1 (the counts) was inconsistent; the coordinator checked 8,
  two qualified. No external review.
- **Side effect, disclosed.** L3's first `spec-kitty init` ran Core main's
  build before its home directory was pointed at the scratch area. It
  refreshed the Spec Kitty skills under the session's global
  `~/.claude/skills/` and wrote caches under `~/.kittify/cache` and
  `~/.local/state/spec-kitty`, in this cloud container only. It was not
  reverted. No repository was changed. L1 fetched pull-request heads into
  the Core clone's object store under `refs/scratch/*`; main was not
  changed.

## Sources

- The [commission, as relayed](./commission.md).
- The lens reports and the coordinator's verification, in
  [evidence](./evidence/README.md).
- Wayfinder: [placement, custody and recovery](../../architecture/domain/placement-and-lifetimes.md);
  [information ownership](../../architecture/domain/information-ownership.md);
  [work context](../../architecture/domain/work-context.md);
  [logical architecture](../../architecture/logical-architecture.md);
  [open decisions](../../plans/open-decisions.md);
  [Operation Switchyard](../operation-switchyard.md);
  [Operation Afterimage](../operation-afterimage-2026-12/README.md);
  [Operation Crossroads synthesis](../crossroads-synthesis-2026-12.md);
  the rulings of 25 and 26 December 2026 cited in §1 and §8.
- Evidence from other repositories: open-kitty/spec-kitty at `b003da20`
  (paths as cited); spec-kitty-events issue 455 and, as L4 read it,
  spec-kitty-events at `c4ae9879`, `8e3000d9` and `cc4ec683`.
