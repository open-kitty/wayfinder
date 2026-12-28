---
okf_version: "0.2"
title: "Operation Left Luggage, lens 2: artefact I/O and publication"
description: "Where Core main at b003da20 writes, reads, commits and projects an undertaking's authored material and status, which abstraction it passes through, and what a storage adapter would replace."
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

# L2: Artefact I/O and publication tracing (Core main `b003da20`)

Lens: ARTEFACT I/O AND PUBLICATION TRACING. Read-only. All paths relative to the
Core repo root at `b003da20c0d9b6eda133e7eff71d01554faa7fd8`. Markers: [O] observed by
running, [R] read in code/docs at the pin, [I] interpretation, [Rec] recommendation.
Nothing in this report was run. Every claim is [R] or [I].

## 0. Summary of findings

1. [R] Core has a **locator** abstraction but no **storage** abstraction. The
   artefact-kind registry (`src/mission_runtime/artifacts.py:63-157`) and
   `PlacementSeam` (`src/mission_runtime/resolution.py:3430`) answer only *where*
   (a `Path`, a `WriteLocation`, a `CommitTarget`). Every byte is then read and
   written by whoever asked, with their own primitive, against a `Path`.
   `PlacementSeam` has no `read`, `write`, `list` or `exists` operation.
2. [R] The registry is path-keyed. `kind_for_mission_file`
   (`artifacts.py:478-498`, `_artifact_kind_for_path` at `:516-556`) classifies
   by basename and directory name under `kitty-specs/<slug>/`, and takes the
   Mission slug from the path component after `kitty-specs` (`:533-535`). So the
   commit router's per-file partitioning (`coordination/commit_router.py:325`,
   `_group_files_by_partition` `:1173`) **infers both Mission identity and artefact
   kind from the path**.
3. [R] There are at least **nine independent temp-file + rename write
   implementations**, so "atomic write" is not one thing either (§3.2).
4. [R] Persistence and publication follow two partitions. PRIMARY kinds (spec, plan,
   research, data-model, contracts, checklists, tasks, WP prompts, lanes.json,
   meta.json, decisions ledger, retrospective, analysis report) commit to the
   Mission's target or topic branch. COORD kinds (status log and snapshot, review
   cycles, issue and acceptance matrices, traces) commit to the coordination
   branch, which is projected onto the target at consolidation. Between them sit
   at least six copy or projection steps (§2, §4).
5. [R] Status: Core **parses and appends `status.events.jsonl` itself**, through
   `status/store.py` primitives behind a local `EventBridge` adapter
   (`events/event_bridge.py:1-15`, `:59`). It imports `spec_kitty_events` in
   process only for models, validation and reducers (`status/reducer.py:17-18`,
   `tasks_transition_core.py:283-284`). The only HTTP client
   (`services/client.py`) does launcher handshake, health and shutdown. No
   status read or write goes through it. Core then commits status with Git
   (`coordination/transaction.py:1456-1487`) and projects it at consolidation
   (`consolidation/bookkeeping_projection.py:630-655`). The Architect's 25–26
   December rulings supersede all of this, and S1b is to retire it.
6. [R] There is **no read surface that meets spec-kitty-events#455's contract**,
   which is to list eligible artefacts by Mission identity, then read them, and
   refuse not-found, not-text, too-large, a refused path or a secret name. The
   dashboard was removed (`upgrade/migrations/m_4_0_0rc5_retire_bundled_dashboard.py:1-20`).
   The nearest surfaces are as follows:
   - `agent mission check-prerequisites --json` gives existence-only paths from
     the recorded definition (`core/worktree.py:75-104`,
     `mission_check_prerequisites.py:513`).
   - The dossier indexer does an unbounded `rglob` that follows symlinks
     (`dossier/indexer.py:185-193`), with no size cap and no secret-name refusal.

## 1. Artefact I/O table

Locators used in the table:
- `seam.read_dir(K)` / `seam.write_dir(K)` / `seam.write_target(K)` is
  `placement_seam(repo_root, slug, owned=).…`.
- `feature_dir` means a `Path` the caller already holds. It is resolved upstream,
  often but not always through the seam.
- "compose" means `root / KITTY_SPECS_DIR / slug` built inline.

Commit helpers:
- `commit_for_mission` (`coordination/commit_router.py:257`) is the kind-aware
  router.
- `safe_commit` (`git/commit_helpers.py`) is the low-level guarded commit.
- `BookkeepingTransaction.commit` (`coordination/transaction.py:1456`) runs
  acquire, append, materialize, commit and outbound.
- `write_artifact` (`coordination/write_seam.py:600`) runs probe, stage and
  `commit_for_mission`.

| Artefact kind | Writer (path:line) | Write primitive | Reader(s) and locator | Persistence / commit / publication | Fallbacks | Abstraction? |
|---|---|---|---|---|---|---|
| `spec.md` (SPEC, PRIMARY) | Scaffold copy at create: `core/mission_creation_scaffold.py:263-265`, `shutil.copy2` of the definition's template into `feature_dir`. `feature_dir` is composed at `:170`. Content is then written **by the agent**, following the step prompt from the recorded definition (`assets/commands/specify.md`; prompt files in the tmp namespace, `runtime/next/_tmp_namespace.py:110`). | `shutil.copy2`; agent's own editor | setup-plan spec gate: `_planning_read_dir`/`seam.read_dir(SPEC)` (`mission_setup_plan.py:417`); accept; check-prerequisites (`core/worktree.py:167`) | Deliberately **not** committed at create (`mission_creation_scaffold.py:164-166`, "#846"). The agent commits it with `spec-commit`, which goes through `commit_for_mission(kind=SPEC)` (`cli/commands/spec_commit_cmd.py:197`). That lands on the Mission's PRIMARY target or topic branch and is refused on a protected primary (`:10-15`). | None for the commit. The slug comes from the path when `--mission` is absent (`spec_commit_cmd.py:61-79`). | Locator yes; I/O bypass (agent) |
| `plan.md` (FINALIZED_EXECUTION_PLAN) | Scaffold: `mission_setup_plan.py:661-672` (`shutil.copy2` from the definition's `output_template("plan.md")`, `:649-658`). The agent fills it. | `shutil.copy2`; agent | `seam.read_dir` via `_planning_read_dir`; finalize; analyze | `setup-plan` commits it once it is substantive: `_commit_plan_if_substantive` `:1009` calls `_commit_to_branch` `:191`, which calls `commit_for_mission` `:251` on PRIMARY. The lifecycle events are committed separately on COORD (`:849-905`). | A pristine template is left uncommitted (`:675-708`). | Locator yes; I/O bypass |
| `research.md`, `research/**`, `data-model.md`, `quickstart.md`, `contracts/**` (RESEARCH, DATA_MODEL, CHECKLIST, CONTRACT; PRIMARY) | The agent alone. Core creates `research/` and `checklists/` directories at create (`mission_creation_scaffold.py:236-237`). | agent | check-prerequisites from the recorded definition (`core/worktree.py:75-104`); analysis-report freshness hashes; accept | Committed by the agent through `spec-commit`, or swept into setup-plan or finalize commits. Classified PRIMARY (`artifacts.py:266-313`, `:324-353`). | Unclassified files fall to PRIMARY (`coordination/coherence.py:326-327`: kind `None` is never residue). | Locator only |
| `checklists/**` (CHECKLIST) | The agent | agent | accept (`acceptance._accept_planning_artifact_kinds`, cited at `artifacts.py:296-300`) | As above, PRIMARY | none | Locator only |
| `tasks.md`, `wps.yaml` (TASKS_INDEX) | `tasks.md` is **regenerated by Core** from `wps.yaml` in finalize: `mission_finalize_bootstrap.py:798` (`locked_rewrite_text`, `status/mission_write.py:350-368`, which calls `kernel.atomic.atomic_write`). `wps.yaml` is written by the agent. | locked atomic rewrite | finalize, implement, `status` | finalize-tasks commit (`mission_finalize_commit.py`, `commit_for_mission` + `write_dir` ×5) onto PRIMARY, with a recorded "planning pin" (`mission_finalize_planning_pin.py`) | `tasks/README.md` is written at create (`mission_creation_scaffold.py:254-257`). | Partly (write_dir); write is a path primitive |
| WP prompt files `tasks/WP*.md` + frontmatter (WORK_PACKAGE_TASK) | Body: the agent (tasks-packages step). Frontmatter: Core, in several places. (1) finalize bootstrap `mission_finalize_bootstrap.py:552` (`atomic_write` of `FrontmatterManager.render`). (2) `tasks_finalize.py:272` (`write_frontmatter`). (3) The status emit lane mirror `status/emit.py:679-708` (`write_frontmatter`, legacy phase-1 mirror). (4) `task_metadata_validation.py:202` (raw `write_text`, `utf-8-sig`). (5) `locked_update_frontmatter` (`frontmatter.py:375`). | `FrontmatterManager.write` = **non-atomic** `write_text` (`frontmatter.py:190-198`), *or* `atomic_write`, depending on caller | `seam.read_dir(WORK_PACKAGE_TASK)` (`emit.py:373`, `tasks_materialization.py:200`); `_find_wp_file` globbing (`emit.py:633-677`) | PRIMARY, committed with finalize; lane-mirror edits ride later commits | `_primary_planning_dir` re-resolves through the seam when the caller passed a coord dir (`emit.py:333-375`). | Locator yes; ≥5 writers, 2 primitives |
| `lanes.json` (LANE_STATE) | `lanes/persistence.py:88-112` (own `mkstemp` + `os.replace` under `lanes_json_lock`); `lanes/topology_settlement.py:254`, `:509` (`write_bytes` restore) | bespoke atomic | `read_lanes_json`; consolidation (`run.lanes_manifest`) | PRIMARY; finalize commit | none | Path primitive |
| `meta.json` (PRIMARY_METADATA) | `mission_metadata.write_meta` `:935-961` (`kernel.atomic.atomic_write`); `restore_meta_text` `:1017`; ~10 `write_meta` callers (creation `core/mission_creation_meta.py:260`, migrations); the consolidation merge driver `consolidation/drivers.py:508` (`write_text`); `consolidation/meta_write.py` | atomic_write / raw | `load_meta*`: **102** call sites; `read_tracked_meta` reads `HEAD`'s blob via git (`mission_metadata.py:563-660`) | Create scaffold commit (`mission_creation_commit._commit_create_scaffold`); later through `commit_for_mission(PRIMARY_METADATA)` | `resolve_mission_identity` falls back to `feature_dir.name` for the slug (`mission_metadata.py:300`, `:318`). Tracked-meta restore from git (`:618`). | Path primitive (`feature_dir`) |
| Frozen definition `mission-type/**` + provenance | `runtime/next/mission_definition.py:695-704` (`write_bytes`/`write_text`), called at create (`mission_creation_scaffold.py:261`) | raw | Manifest registry (dossier), step prompts, `_resolve_plan_template` | Committed in the create scaffold commit | none | Bypass (compose) |
| Decisions ledger `decisions/index.json`, `decisions/DM-*.md` (DECISION_LEDGER, PRIMARY) | `decisions/store.py:130-151` (`save_index`), `:193-203` (`write_artifact`), via `_atomic_write` `:309` | own atomic | `decisions/service.py:282-320` `_ledger_dir` = **`seam.read_dir(DECISION_LEDGER)`**; accept clarification gate (`load_index(file_path.parent)`, cited `service.py:286-290`) | [R] I found no Core commit of the ledger in `decisions/service.py`. `decision.py:1119-1181` commits only the owned-checkout lock repair. The ledger is picked up by later planning commits or the agent. [I] Not verified exhaustively. | The writer writes into a **read_dir** result. | Locator yes (read-side used for write) |
| Decision events (DecisionPoint opened/resolved) | `decisions/service.py:252-280`: `seam.write_dir(STATUS_STATE)/status.events.jsonl` | `status.store` append | status readers | COORD; status commits | `decisions.events.jsonl` (DECISION_LOG) is retired for writes (`events/decision_log.py:1-12`) but still classified (`artifacts.py:84-87`, `:331`). | Seam |
| Review feedback `tasks/<wp>/review-cycle-N.md` (REVIEW_CYCLE, COORD) | `review/cycle.py:1523` `create_rejected_review_cycle`; write dir `:338-365` = `seam.write_dir(REVIEW_CYCLE)`; `artifact.write(...)` `:1068`; entered from `tasks_materialization.py:214-239` | artefact writer | `_review_cycle_wp_dir` `:196-308` | `_commit_review_cycle_artifact` `:816` calls the commit router. Durability is proved by `git show <ref>:<path>` byte comparison (`:829-833`) on the COORD branch. Lane writes are redirected to the "lane artefact home" (`lanes/lane_specs_hygiene.py:1-17`). | **Silent read fallback to PRIMARY** when the coord dir has no review-cycle files (`cycle.py:246-260`, "plan.design.review-cycle-read-fallback") | Seam |
| Review lock, baseline tests | `review/lock.py:158` (`write_text`); `review/baseline.py:218` (`baseline-tests.json`, `write_text`) | raw | arbiter, move-task | baseline is PRIMARY (`artifacts.py:307-313`); lock is runtime | none | Path primitive |
| Issue matrix `issue-matrix.json` (ISSUE_MATRIX, COORD) | `tasks/issue_matrix.py:521-530` (`atomic_write`), staged through `write_artifact(stage=)` (`write_seam.py:47-52`) | atomic + write seam | `seam.read_dir` | COORD via `commit_for_mission`; E2 short-circuit to PRIMARY after PUBLISHED (`resolution.py:3566-3640`) | `.md` failover read kept (`artifacts.py:276-285`) | Seam |
| Acceptance matrix (ACCEPTANCE_MATRIX, COORD) | `acceptance/matrix.py:496` (`atomic_write`), `:557` `write_artifact` | atomic + write seam | `_acceptance_matrix_read_dir` (`:917`) | COORD → projected at consolidation | none | Seam |
| Analysis report (ANALYSIS_REPORT, PRIMARY) | `analysis_report.py:495` (`atomic_write`); `doc_analysis/gap_analysis.py:770` (`write_text`, gap-analysis.md) | atomic / raw | freshness gate | `mission_record_analysis.py` → `commit_for_mission`, PRIMARY | none | Path primitive |
| Traces `traces/<cat>.md` (TRACER_FILE, COORD) | `retrospective/tracer_writer.py:307` (`write_text`) via `write_artifact` | raw + write seam | `_read_current_coord_content` `:153` | COORD; merge driver `consolidation/drivers.py:777` unions at consolidation | none | Seam |
| Retrospective `retrospective.yaml` (RETROSPECTIVE, PRIMARY) | `retrospective/writer.py:258-294`, `:540-600`, via `kernel.yaml_io.write_mapping_atomic` (`:251`) | yaml atomic | `resolve_retrospective_home` `:40` (the seam delegates to it, `resolution.py:3539-3553`) | `cli/commands/retrospect.py` → `commit_for_mission`, PRIMARY | **Legacy read fallback** to gitignored `.kittify/missions/<id>/retrospective.yaml` (`writer.py:160-200`) | Dedicated authority |
| Slices (`slices/**`, e.g. the umbrella Mission's) | The agent | agent | none in Core (no `slices` reference in `src/`) | Unclassified, so `None`, so PRIMARY by default (`coherence.py:326-327`) | n/a | Unknown to Core |
| `status.events.jsonl` (STATUS_STATE, COORD) | Doors: `status/emit.py:895-911` (`_persist_prepared`), `:1191` (batch), `coordination/transaction.py:1194` (`append_events`). Bytes go through `events/event_bridge.py:59` to `status/_unsafe.append_event_stream_atomic_verified` → `status/store.py:534-592`. Also `decisions/service.py:276`; seeding at create (`mission_creation_events._emit_create_events`, `mission_creation.py:801-820`); empty-touch at create for non-coord Missions (`mission_creation_scaffold.py:251-252`) | Core's own append under the Mission status lock, read-back verified (`kernel/event_log_append.py:47-50` excludes this log) | `status/read_surface.py:222` `resolve_status_read` ("the one status read door", 39 callers). **57** direct `read_events*`/`read_event_stream` calls outside `store.py` bypass it (e.g. `consolidation/preflight.py`, `policy/merge_gates.py`, `agent/status.py`). Ref reads use `git cat-file --batch` (`read_surface.py:17-19`, `:710`). | `BookkeepingTransaction.commit` → `safe_commit` on the **coordination branch** (`transaction.py:1-12`, `:1487`); setup-plan's lifecycle commit (`mission_setup_plan.py:849-905`); projected to the target at consolidation (`bookkeeping_projection.py:630-655`: union of logs, then rematerialize); merge driver `status/event_log_merge.py`, installed by migration (`upgrade/migrations/m_3_1_1_event_log_merge_driver.py:25`) | Read door: pre-seed falls to `WRITE_CHECKOUT` with `fallback_reason` (`read_surface.py:20`); empty or unmaterialized falls to `COORD_BRANCH_REF` (`:19`). Write: PUBLISHED/closed phases redirect COORD writes to PRIMARY (`resolution.py:3610-3630`). | Seam for location; storage bespoke |
| `status.json` snapshot | `status/reducer.py:475-488` `materialize` (own tmp + `os.replace`) | bespoke atomic | older readers; consolidation | Committed alongside the log (COORD), rematerialized at projection (`bookkeeping_projection.py:641-649`) | none | Path primitive |
| Derived views: progress, lifecycle, board views | `status/progress.py:230-243`; `status/lifecycle.py:500-511`; `status/views.py:51-98`, `:383-388`; under `derived_dir/<slug>/` (`.kittify/derived/…`, `mission_finalize.py:898`) | 3 more bespoke atomic copies | `status` and board commands | Not committed (machine state) | Slug falls back to `feature_dir.name` (`progress.py:232`, `lifecycle.py:502`) | Path primitive |
| Lane snapshot, WP lane mirror | `emit._mirror_phase1_frontmatter_lane` `:679-708`; `lanes/auto_rebase.py:368`, `:402`, `:945` (rewrites mission files during rebase) | frontmatter / raw | lane_reader | PRIMARY (WP files) | none | Path primitive |
| Mission progression `mission-events.jsonl` | `runtime/next/progression_record.py:95` (`seam.write_dir(STATUS_STATE)/mission-events.jsonl`, `append_event_log_lines`) | `kernel.event_log_append` | `recorded_run_rows`, read via the read door (`:101`) | `mission_v1/events.py:49-97` calls `safe_commit` with `target=resolve_placement_only(kind=STATUS_STATE)` (COORD) | **Competing assumption:** basename absent from the classifier (`artifacts.py:265-354`), so the commit router would classify it `None` and route it PRIMARY, while its writer borrows STATUS_STATE | Seam (borrowed kind) |
| Op records `kitty-ops/<ULID>.jsonl`, `kitty-ops/lifecycle/<ULID>.json`, `op-closures` | `invocation/writer.py:230-295` (`append_event_log_lines`); `invocation/lifecycle.py:60-62`, `:120`; evidence `invocation/record.py:345-362` (raw `write_text`) | `kernel.event_log_append` (interim lock contract, `kernel/event_log_append.py:1-50`) | `read_ops_roster` (`writer.py:163-185`); `_events_tail_logs.py:117` | `ProfileInvocationExecutor._commit_op_record` (`invocation/executor.py:574-651`), `safe_commit` on the **checked-out branch**, gated by `op_commit_policy` (gitignored? primary tracks op records? `invocation/op_commit_policy.py:1-17`). Repository-scoped, not Mission-scoped. | Unresolved primary means skip, never current-branch bias (`op_commit_policy.py:11-16`) | Outside the seam; `kitty-ops` spelled in ≥5 places (`writer.py:25`, `lifecycle.py:60`, `:62`, `op_commit_policy.py:48-50`, `_events_tail_logs.py:117`) |
| Dossier snapshot / manifests | `dossier/snapshot.py` `save_snapshot` → `feature_dir/.kittify/dossiers/<slug>/snapshot-latest.json` (`:157-165`, slug guarded by `assert_safe_path_segment`); `dossier/rebaseline.py:224` | raw | `spec-kitty reconcile` (`cli/commands/__init__.py:331-337`); indexer `rglob` (`dossier/indexer.py:185-193`) | Hidden dir, not committed [I] | none | Path primitive |
| Charter / guidance context | Not written into a Mission. Step prompts carrying governance are written to the tmp namespace (`runtime/next/_tmp_namespace.py:110`); `charter context` is served on demand. | n/a | n/a | Not persisted in the Mission | n/a | n/a |

## 2. As-is flow diagram

```mermaid
flowchart TD
  subgraph Authors
    AG[Agent edits files per step prompt<br/>spec, plan, research, data-model,<br/>contracts, checklists, WP bodies, wps.yaml, slices]
    CORE[Core writers<br/>meta.json, tasks.md, WP frontmatter,<br/>lanes.json, decisions, review-cycle,<br/>matrices, traces, retrospective, status]
  end

  subgraph Locator["Locator only (no I/O)"]
    REG[MissionArtifactKind registry<br/>artifacts.py: path to kind, kind to partition]
    SEAM[PlacementSeam<br/>read_dir / write_dir / write_target]
    RD[resolve_status_read<br/>one status read door]
  end

  subgraph Primitives["Write primitives (divergent)"]
    P1[kernel.atomic.atomic_write]
    P2[bespoke tmp+replace x6<br/>reducer, views, progress,<br/>lifecycle, lanes, acceptance]
    P3[FrontmatterManager.write<br/>non-atomic write_text]
    P4[status.store append<br/>via LocalFileEventBridge]
    P5[kernel.event_log_append<br/>kitty-ops, mission-events]
    P6[raw write_text / copy2]
  end

  AG --> P6
  CORE -->|asks where| SEAM
  CORE -.->|bypass: feature_dir or compose| P1
  SEAM --> REG
  CORE --> P1 & P2 & P3 & P4 & P5

  subgraph Commit["Commit doors"]
    SC[spec-commit / setup-plan /<br/>finalize / retrospect / accept]
    CFM[commit_for_mission<br/>re-classifies files BY PATH]
    WA[write_artifact<br/>probe, stage, commit]
    BT[BookkeepingTransaction<br/>append, materialize, commit]
    SAFE[safe_commit]
    OPC[_commit_op_record<br/>current branch]
  end

  P6 --> SC --> CFM
  P1 --> WA --> CFM
  P4 --> BT --> SAFE
  P5 --> OPC --> SAFE
  P5 -->|mission-events| SAFE
  CFM -->|PRIMARY group| SAFE
  CFM -->|COORD group: COPY primary to coord worktree<br/>_stage_artifacts_in_coord_worktree| SAFE
  CFM -. path-derived slug + kind .-> REG

  SAFE --> TB[(Target / topic branch<br/>PRIMARY partition)]
  SAFE --> CB[(Coordination branch<br/>COORD partition)]
  SAFE --> CUR[(Checked-out branch<br/>kitty-ops)]

  SEED[coord_seed: seed/restore coord surface<br/>from root checkout] --> CB
  SEAM -->|write_dir on EMPTY or UNMATERIALIZED| SEED

  subgraph Consolidation
    PROJ[bookkeeping_projection<br/>union status logs + rematerialize]
    DRV[merge drivers<br/>meta.json, traces, status union]
    LATE[late projection of coord commits<br/>phase_teardown]
  end
  CB --> PROJ --> TB
  CB --> DRV --> TB
  CB --> LATE --> TB
  TB -->|--push| ORIGIN[(origin target)]

  RD -->|COORD_WORKTREE / COORD_BRANCH_REF via git cat-file /<br/>WRITE_CHECKOUT fallback / CONSOLIDATED_TARGET| READERS[status readers]
  P4 -. 57 direct read_events bypass RD .-> READERS
```

[I] Where the routes meet, split or go around:
- **Meet:** most Core-authored artefacts converge on `commit_for_mission`, and
  status converges on `BookkeepingTransaction`. Both end in `safe_commit`.
- **Split:** the partition decision is made twice.
  - Once at write time, by kind, through `seam.write_dir`.
  - Once at commit time, by **path** (`_group_files_by_partition`,
    `commit_router.py:1173`; `partition_for_mission_path` `:1129-1170`,
    which reads nothing from disk).
  The two agree only because the registry maps both.
  `mission-events.jsonl` shows where they would disagree (§1).
- **Go around:**
  - Agent writes always do.
  - Op records go around the seam entirely.
  - Mission creation composes `write_root / KITTY_SPECS_DIR / slug`
    (`mission_creation_scaffold.py:170`).
  - Status reads go around the read door at 57 sites.

## 3. Classification of the abstractions and how much traffic bypasses them

### 3.1 What exists

| Candidate abstraction | What it is | What it is not |
|---|---|---|
| `MissionArtifactKind` + partitions (`artifacts.py:63-247`) | 21 kinds; PRIMARY/COORD frozensets; invariant P-1 (`:383-405`) | It does no I/O, has no list operation and no identity input. It is classified by path. |
| `PlacementSeam` (`resolution.py:3430-3700`) | `write_target` (ref), `read_dir` (Path), `write_dir` (WriteLocation with side effects: materialize, seed, restore) | It has no read, write, list or exists operation. It is keyed by `mission_slug` (str), not `mission_id`. |
| `write_artifact` (`coordination/write_seam.py:600`) | probe, stage thunk, `commit_for_mission`; refuses with zero writes when the target is unroutable | 6 callers only (issue matrix, acceptance matrix, tracer, workflow, implement planning commit, transaction) |
| `resolve_status_read` (`status/read_surface.py:222`) | declared status source per topology | Status only. 39 callers go through it; 57 direct store reads do not. |
| Dossier (`dossier/`) | inventory + parity hash against a recorded manifest | Not an access layer: hashes and indexes only, writes snapshots under `feature_dir/.kittify/` |

### 3.2 Bypass counts (static, grep at the pin; [R] counts, [I] attribution)

Counts and what they mean:
- `placement_seam(` calls: **291**. `.read_dir(`: **232**. `.write_dir(`:
  **45** in 31 files. `.write_target(`: **33**.
  - [I] Locator use is pervasive, but it remains locator use.
- `KITTY_SPECS_DIR`: **317** uses, plus **36** `"kitty-specs"` literals.
  **36** inline `/ KITTY_SPECS_DIR /` compositions, 9 of them in
  `missions/_read_path_resolver.py` and 6 in `coord_seed.py`.
  - Switchyard reported 334–337 constant uses at `7b376ae0`. That is not
    materially changed.
- `load_meta*` call sites: **102**. Inline `meta[...]target_branch` reads: **31**.
  `routes_through_coordination(` calls: **57**.
  - Switchyard had 48 at `7b376ae0`, so the count has grown.
- Git object reads (`blob_at`, `_read_git_blob_bytes`, `RefRead(`): **47**.
  Literal `show`/`cat-file` git argv: **80**.
- Independent temp + rename implementations (all [R]):
  1. `kernel/atomic.py:80`
  2. `kernel/yaml_io.write_mapping_atomic`
  3. `intake/brief_writer.py:115`, `:181`
  4. `coordination/atomic_write.py:328`
  5. `status/reducer.py:485`
  6. `status/views.py:383`
  7. `status/progress.py:241`
  8. `status/lifecycle.py:511`
  9. `lanes/persistence.py:104-108`
  10. `acceptance/__init__.py:1094-1097`
  11. `decisions/store.py:309`

  That is 11, of which at least 9 are distinct. Plus one non-atomic
  frontmatter writer (`frontmatter.py:198`).

**Direct writes into `kitty-specs/<mission>/` that do not obtain their path
from the seam in the same call chain.** I count these sites [R], with
attribution [I]:
1. create scaffold: dirs, `.gitkeep`, the log touch, `tasks/README.md`, the spec copy
   (`mission_creation_scaffold.py:234-266`)
2. frozen definition (`mission_definition.py:700`, `:703`)
3. `write_meta` (`mission_metadata.py:961`) and `restore_meta_text` `:1017`
4. `status.json` (`reducer.py:485`)
5. `lanes.json` (`lanes/persistence.py:104`; `topology_settlement.py:254`, `:509`)
6. WP frontmatter (`frontmatter.py:198`; `task_metadata_validation.py:202`;
   `mission_finalize_bootstrap.py:552`; `emit.py:708`)
7. `tasks.md` (`mission_finalize_bootstrap.py:798`)
8. `baseline-tests.json` (`review/baseline.py:218`), review lock (`review/lock.py:158`)
9. `gap-analysis.md` (`gap_analysis.py:770`), `analysis-report.md` (`analysis_report.py:495`)
10. encoding repair with a `.bak` sibling (`acceptance/__init__.py:1094`;
    `text_sanitization.py:304`)
11. dossier snapshots (`dossier/snapshot.py:165`; `rebaseline.py:224`)
12. consolidation merge drivers (`consolidation/drivers.py:508`, `:777`, `:1189`,
    `:1282`, `:1380`, `:1392`, `:1599`, `:1786`) and conflict resolution
    (`conflict_resolver.py:173`)
13. consolidation projection (`bookkeeping_projection.py:648-651`, `:945`, `:1216`),
    WP evidence restore (`wp_evidence.py:616`), phase restore (`phase_advance.py:156`)
14. auto-rebase file rewrites (`lanes/auto_rebase.py:368`, `:402`, `:945`)
15. coord seed copy (`coord_seed.py:448-459`) and router staging copy
    (`commit_router.py:1999-2005`), which are themselves the seam's engine
16. decisions doctor (`_decisions_doctor.py:627`)
17. migrations (`migration/mission_state.py` ×7 `atomic_write`,
    `backfill_identity.py`, `runtime_state_cutover.py`,
    `m_0_9_1_complete_lane_migration.py:295-298`)

[I] That is about 17 families and about 45 call sites, against about 12 writer sites
that take their path from `write_dir`/`write_artifact`/`read_dir` in the same chain:
- review-cycle; issue matrix; acceptance matrix; tracer; decision events; decisions
  ledger (through read_dir)
- the status doors; progression record; setup-plan lifecycle; finalize commit;
  retrospective (dedicated home); create events

Agent-authored planning artefacts (spec, plan, research, data-model, contracts,
checklists, WP bodies, slices) are 100% outside any Core write path. Core only
scaffolds them, validates them (substantive gates, requirement-id gates) and
commits them. **Limitation:** a static grep. It cannot prove that a `feature_dir`
passed in was not itself seam-derived upstream. "Bypass" here means the write
call does not consult the seam.

### 3.3 Classification

| Item | Class | Why [I] |
|---|---|---|
| PRIMARY vs COORD partition (target branch vs coordination branch) | **Legitimately different persistence arrangement** (in its time) | Planning artefacts travel with the Mission's history. Execution bookkeeping is written repeatedly and kept off the target until consolidation. It expresses the Target/Coordination destination roles of `placement-and-lifetimes.md`. |
| Op records on the checked-out branch, repository-scoped | Legitimately different | Ops are not Mission-scoped. The policy refuses current-branch bias for the *primary-tracks* probe (`op_commit_policy.py:11-16`), but the commit itself lands where HEAD is. |
| Derived views under `.kittify/derived/` (uncommitted) | Legitimately different (cache) | Reconstructible |
| 11 temp + rename implementations; ≥5 WP-frontmatter writers; `kitty-ops` spelled in ≥5 places; `status.json` written by both materialize and projection | **Historical duplication** | Same intent, different code. The non-atomic `FrontmatterManager.write` is the odd one out. |
| Commit-time re-classification by path (`_group_files_by_partition`); primary-to-coord staging copy (`_stage_artifacts_in_coord_worktree`, `commit_router.py:2055`); coord seed/restore (`coord_seed.py`); `git show` byte proof of review-cycle durability (`cycle.py:829-833`); PUBLISHED/E2 short-circuit and #8149 closed-phase redirect in `write_dir` (`resolution.py:3610-3630`); residue classifiers (`coherence.py`) | **Compensating machinery** | It exists because writes land in the root checkout and must be moved to the coordination worktree, or because the coordination branch disappears at consolidation. |
| Consolidation status union + rematerialize (`bookkeeping_projection.py:630-655`); event-log merge driver + `.gitattributes` migration; late projection of coordination commits (`phase_teardown.py:352-437`, `COORD_LATE_PROJECTION_REFUSED`); `_fold_coord_status_before_flatten` `:903` | **Compensating machinery** for Git publication of status | Superseded in direction (§5) |
| Review-cycle read fallback to PRIMARY (`cycle.py:246-260`); retrospective legacy `.kittify/missions/` read (`writer.py:160-200`); `read_dir_degrade` strategies DEGRADE_TO_FEATURE_DIR / ZERO_EVIDENCE (`mission_runtime/read_dir_degrade.py`, 29 uses with the write degrade); read door `WRITE_CHECKOUT` pre-seed fallback | **Silent or declared fallbacks** (compensating) | These read from another place when the declared home is empty. They violate the intended "a destination that cannot be determined is refused, not defaulted" (`placement-and-lifetimes.md`, candidate). |
| `mission-events.jsonl` written as STATUS_STATE but unclassified by basename | **Competing assumption** | The writer and the classifier disagree. It is safe today only because `mission_v1/events.py:80-83` commits with an explicit target and bypasses `commit_for_mission`'s path grouping. |
| `decisions/` ledger written into `seam.read_dir(...)` | **Competing assumption** (read vs write side) | The seam's own contract says writers never substitute `read_dir` (`resolution.py:3517-3523`). It is safe only because the kind is PRIMARY, where both are identical (C-008). |
| Mission slug inferred from paths (classifier, `spec-commit`, `_SlugResolver`, `feature_dir.name` fallbacks); dual directory names `<slug>` vs `<slug>-<mid8>` (`_read_path_resolver._compose_mission_dir:149`, `mission_dir_aliases:929`) | **Competing assumption** with identity-addressing | §6 |

## 4. Extra projection and copy steps (enumerated)

1. **Create-time coord seed.** Status is seeded straight into the coordination
   Mission dir for coord-routed creates (`mission_creation_scaffold.py:243-252`;
   `mission_creation.py:785-820`, `_commit_coord_create_events`).
2. **Seed/restore on first COORD write.** `write_dir`, then
   `establish_coord_write_location` (`resolution.py:3640-3647`), then
   `_seed_coord_surface` (`coord_seed.py:1-6`). This carries the root checkout's
   bookkeeping to the coord surface, with stream merges (`:447-459`).
3. **Commit-time staging copy**, from the primary checkout into the coordination
   worktree (`commit_router.py:2055-2075`, `_copy_into` `:1999`). It then cleans
   up residue (`:2008`).
4. **Planning pin.** finalize records the planning commit
   (`mission_finalize_planning_pin.py:181`, `:1103`, "derived" pin class).
5. **Consolidation projections:**
   - status union + rematerialize to target (`bookkeeping_projection.py:630-655`)
   - bookkeeping trusted writes (`:945`, `:1216`)
   - merge drivers (`consolidation/drivers.py`)
   - late projection of coordination commits touching `kitty-specs/<slug>/`
     (`phase_teardown.py:367-437`)
   - fold-before-flatten (`:903`)
   - `flatten_coordination_metadata` (`mission_metadata.py:1331`)
6. **Lane-to-home redirection** of `kitty-specs/` writes on lane branches
   (`lanes/lane_specs_hygiene.py:1-17`). Lane worktrees can be sparse
   (`git/sparse_checkout.py`).
7. **Push**: only the target branch, only with `--push` and a remote
   (`consolidation/phase_finalize.py:47-70`). Nothing else is pushed by Core.
   Coordination and topic branches are published only by consolidation landing
   them on the target.

Fallbacks that read the target or another place when the declared copy is missing:
- read door: `COORD_BRANCH_REF` for an empty or unmaterialized coord worktree;
  `WRITE_CHECKOUT` when the coord branch has no log yet; `CONSOLIDATED_TARGET`
  after landing (`read_surface.py:7-20`)
- `write_dir`: closed phases write COORD kinds to the PRIMARY Mission dir
  (`resolution.py:3612-3630`)
- review-cycle read fallback (`cycle.py:246-260`)
- retrospective legacy home (`retrospective/writer.py:172-200`)
- `read_tracked_meta` restores identity from `HEAD`'s blob (`mission_metadata.py:563-618`)

## 5. Events: how Core talks to it today, and what S1b changes

**Today** [R]:
- **In-process package.** `spec-kitty-events>=12.0.0,<13` (`pyproject.toml:81`) is
  imported for:
  - payload models and validation (`tasks_transition_core.py:283-284`, `:883-885`;
    `status/wire_payload.py:35`)
  - reducers (`status/reducer.py:17-18`: `diary.reduce_parsed`, `status.reduce`)
  - event-type constants (`status/lifecycle_events.py:47`)
  - decision payloads (`decisions/emit.py:47-54`)
  - `mission_next` rows (`runtime/next/progression_record.py:54`)
- **Direct file append by Core:**
  - `status.events.jsonl` through `LocalFileEventBridge`
    (`events/event_bridge.py:1-15`, `:59`), then `status/store.py`, under the
    Mission status lock
  - other logs through `kernel/event_log_append.py`, which calls itself "Interim
    locked append … retires at the #6193 handover" (`:1-10`)
- **Parsing:** Core parses the log itself (`status/store.py:594-870`). Its
  `_SlugResolver` maps legacy slugs to `mission_id` by reading sibling
  directories' `meta.json` (`store.py:119-160`, `:273-295`).
- **Service client:** `services/client.py` is a loopback HTTP client for
  handshake, health and shutdown only (`:1-25`). `services/policies.py:58-61`
  defines the launchable `write-service` and the never-launched `read-service`.
  No status read or write calls the service. [R] The `EventBridge` port
  (`runtime/next/event_bridge.py`) is the intended swap point: "At the handover
  it is replaced by the client of the Java write service" (`event_bridge.py:12-14`).
- **Fan-out:** `status/adapters.py:1-12`. Open core registers no handler, so
  `fire_status_fanout` is a no-op.

**S1b** [R, from Wayfinder; the S1b Mission is not in Core main's `kitty-specs/` and
I found no S1b branch among the refs I scanned]:
- Core writes and reads status only through the Events 13 service clients, by
  `mission_id`.
- It does no Git work for status: no ledger paths, commits, merge drivers or
  branch projections. Sources: `open-decisions.md:470-550`;
  `architect-rulings-2026-12-25-events-persistence-and-continuity.md:86`;
  `architect-rulings-2026-12-25-events-reads-and-storage-boundary.md:83`.
- "Service-backed recording does not transfer Git commit or publication
  responsibilities to Events."
- On 26 December the Python Events domain package was retired, so the in-process
  imports above also go.

## 6. Core code that infers Mission identity from a path [R]

1. `mission_runtime/artifacts.py:528-538`: the classifier takes `path_mission_slug`
   from the component after `kitty-specs`. It drives `commit_for_mission` grouping
   and the residue predicates (`coherence.py:328`).
2. `cli/commands/spec_commit_cmd.py:61-79`: `_derive_mission_slug` takes the slug
   from a `kitty-specs/<slug>` path, or else from the last path component.
3. `mission_metadata.py:300`, `:318`: `resolve_mission_identity` falls back to
   `feature_dir.name` when `meta.json` lacks or has an unsafe slug.
4. `status/progress.py:232`, `status/lifecycle.py:502`: derived-view slug
   `snapshot.mission_slug or feature_dir.name`.
5. `status/store.py:131-160`: `_SlugResolver` locates the specs root from the
   `feature_dir` path and reads sibling `meta.json` to map slug to `mission_id`.
6. `status/emit.py:122-138`: `_load_mission_id(feature_dir)`. The `mission_id` comes
   from whatever `meta.json` sits in that directory, and a missing one degrades
   silently to `None`.
7. Coordination dir naming `<slug>-<mid8>` vs bare primary `<slug>`
   (`missions/_read_path_resolver.py:149-175`, `mission_dir_aliases` `:929`). A
   directory name is evidence of identity.
8. `PlacementSeam` itself is keyed by `mission_slug: str` (`resolution.py:3462-3464`),
   and `_refuse_owned_handle_mismatch` accepts a slug, a mid8 or a full id (`:3466-3471`).

## 7. What a "storage adapter for undertaking artefacts" would replace or wrap

### 7.1 Mechanism vs meaning

| Meaning (artefact operations; keep the semantics, move behind a port) | Mechanism (filesystem / Git; becomes adapter internals or is retired) |
|---|---|
| "List the artefacts of Mission *id*" (today scattered: `core/worktree.py:75-104` recorded-definition inventory; dossier indexer) | `rglob`, `is_file`, symlink-following (`dossier/indexer.py:185-193`) |
| "Read artefact *kind/name* of Mission *id*" (today `seam.read_dir(K)` + caller `read_text`) | `resolve_artifact_surface`, `probe_coord_state`, `git cat-file`, `blob_at` (47 sites), `read_tracked_meta` |
| "Write artefact *kind/name*" (today `seam.write_dir(K)` + 9–11 atomic primitives + frontmatter writer) | `atomic_write` variants, `FrontmatterManager.write`, locks (`lanes_json_lock`, `mission_write_lock`, `decisions_lock`) |
| "Record/publish the artefact set at a point" (today `commit_for_mission`, `write_artifact`, `spec-commit`, setup-plan, finalize commits) | `safe_commit`, protection policy, partition grouping by path, staging copy, coord seed/restore, residue cleanup |
| Artefact-kind taxonomy and destination role (`MissionArtifactKind`, PRIMARY/COORD) | Basename/directory classifier tables (`artifacts.py:265-370`); `TopologySurface` translation (`resolution.py:3720-3760`) |
| Gates over artefact content (substantive plan, requirement IDs, freshness hashes) | — (these stay in Core; they consume read operations) |
| Status/event facts | **Not this adapter**: S1b, Events service clients |

### 7.2 What it would have to replace or wrap [I]

- **Wrap** `PlacementSeam.read_dir/write_dir/write_target` as the adapter's
  internal placement policy. Add identity-keyed operations (`list(mission_id)`,
  `read(mission_id, artefact_ref)`, `write(...)`, `publish(...)`) so callers stop
  receiving `Path`s.
- **Replace** the per-module write primitives listed in §3.2 with one atomic,
  no-follow write inside the adapter. Make the frontmatter render a codec on top
  of it (resolving the non-atomic `frontmatter.py:198`).
- **Replace** path-based identity and kind inference (§6 items 1–6). The adapter
  receives `mission_id` and a kind or ref. The path is its output, never its
  input.
- **Wrap** `commit_for_mission` + `write_artifact` + the ad hoc commit doors
  (spec-commit, setup-plan, finalize, retrospect, accept) as the adapter's
  *publish* operation, decided by kind rather than re-derived by path.
- **Absorb** the agent-authored path. Today agents write files directly and Core
  sees them only at commit. An adapter cannot see those writes. [I] It must either
  ingest (validate, then publish files found in the working tree) or offer a write
  command. That is a design decision for the Architect, not something to infer.
- **Expose** a read surface that serves #455:
  - eligibility from the recorded definition's artefact declarations plus the
    kind registry, as an allowlist
  - refusal of path traversal and symlink escape (there are partial precedents:
    `assert_safe_path_segment`; `owned.files(..., follow_links=True)` at
    `decisions/service.py:310-318`; `coordination/atomic_write.py` containment)
  - a size cap and a text check (precedent: `compat/cache.py:279-307` refuses
    too-large; `hash_file_with_validation` detects non-UTF-8)
  - secret-name refusal: I found none in the artefact read paths;
    `core/secret_redaction.py` exists but was not inspected for this

## 8. What S1b, S2b and S4 supersede

| Mechanism | Superseded by | Note |
|---|---|---|
| `status.events.jsonl` append (`events/event_bridge.py`, `status/store.py` append/read, `status/_unsafe`), `_SlugResolver` | **S1b** (Events 13 service clients by `mission_id`) | The `EventBridge` port is the intended seam (`event_bridge.py:12-14`). |
| `resolve_status_read` and the 57 direct store reads; `COORD_BRANCH_REF` git reads; `WRITE_CHECKOUT` pre-seed fallback | **S1b** (reads through the Events read service, "Services only") | |
| `BookkeepingTransaction` commit of status; status merge driver + `.gitattributes` migration; consolidation status union + rematerialize; fold-before-flatten; STATUS_STATE in coord seed; STATUS_STATE PUBLISHED short-circuit in `write_dir` | **S1b** ("no git work for status … commits, merge drivers or branch projections") | Retire once guarantees are recovered (atomicity of the transition with its fan-out, readback). Do not preserve. |
| `status.json` snapshot; derived views (progress/lifecycle/board) | **S1b** in part | Projections become Events-served or Core-computed from service reads. "Projections, not judgement" (26 Dec ruling). |
| `mission-events.jsonl` (`progression_record.py`, `mission_v1/events.py` commit) | **S1b** + the 25 Dec persistence rulings (superseding the 23 Dec committed-file ruling) | Mission-level rows go through the Events route by `mission_id`. |
| In-process `spec_kitty_events` imports (validation, reducers) | **26 Dec full-cut ruling**; executed by S1b/S5 | |
| Decision events in `status.events.jsonl` | **S1b** (for the log); **S2b** if decisions become operational facts | The decisions *ledger* (`decisions/`) is an authored artefact and is not superseded. |
| Lane-name-driven WP frontmatter lane mirror (`emit._mirror_phase1_frontmatter_lane`) | **S1b/S2** (legality from the record; lane names retired after derive-once) | |
| Operational facts recorded via Core files (admit/exclude/contribution declarations, landing fact) | **S2b** (through the Events `operational_fact` family) | No Core-owned stand-in is to be built (`definition-driven…/plan.md:107`). |
| Consolidation projections of COORD *artefacts* (review-cycle, matrices, traces), late projection, landing evidence predicates, `phase_teardown` windows | **S4** (consolidation from facts; landing as a recorded fact) | [I] S4 replaces predicates over Git windows. Whether COORD authored artefacts keep a coordination branch at all is the open decision "default placement of coordination records". It is not decided by S4. |
| Op records (`kitty-ops/`) | Not in S1b/S2b/S4 | [I] Still Core's own interim append (`kernel/event_log_append.py` retires "at the #6193 handover"). |
| Authored planning artefacts, PRIMARY commit doors | Not superseded | This is where a storage adapter would apply (§7). |

## Limitations

- Nothing was run. All counts are static greps at `b003da20` and include
  docstrings where the pattern matched code-like text. Treat counts as ±10%.
- "Bypass" is judged per call chain at the write call. I did not trace every
  `feature_dir` argument to its origin.
- Not read in full:
  - `mission_finalize_commit.py`
  - `mission_finalize_planning_pin.py`
  - `coord_seed.py` beyond its header and the merge-file writer
  - `consolidation/drivers.py`
  - `phase_teardown.py` beyond the late-projection section
  - `acceptance/__init__.py`
  - `core/secret_redaction.py`
  - `lanes/auto_rebase.py`
- The decisions ledger's commit path is uncertain. I found no Core commit in
  `decisions/service.py`, but did not trace accept/finalize sweeps.
- The S1b Mission text was not found in Core main or among the refs I scanned
  (`git ls-remote`, 4,326 refs, filtered by name). S1b's scope is taken from
  Wayfinder records only.
- spec-kitty-events#455 was not read. Its contract is as stated in the brief.
- Step prompt content (Open Packs definitions) was not read. I state only
  that Core hands it to agents and that the agents write the planning artefacts.

## Open questions

1. Should an undertaking-artefact port own *publication* (Git commit and branch
   choice), or only read/write/list, with publication as a separate Core concern?
   The Events ruling explicitly keeps Git publication out of Events. Whether
   authored artefacts keep Git publication at all is not decided
   ("Where an undertaking's records are kept").
2. Agent-authored files: ingest at publish time (validate what the working tree
   holds) or require writes through a Core command? This decides whether the
   adapter can enforce scope on writes.
3. Do COORD-partition *authored* artefacts (review-cycle feedback, issue and
   acceptance matrices, traces) still need a coordination branch once status
   leaves Git (S1b)? If not, most of the compensating machinery in §3.3 goes with
   them. This is the open decision "default placement of coordination records".
4. Which component serves #455's viewer reads? A Core read command (identity →
   eligible artefacts → bounded text read), or a projection published elsewhere?
   Today no Core surface enforces allowlist, size cap or secret-name refusal.
5. Should `mission-events.jsonl`'s classifier gap (STATUS_STATE writer vs `None`
   classification) be closed or simply retired with S1b? [Rec] Retire with S1b.
   Do not patch the classifier.
