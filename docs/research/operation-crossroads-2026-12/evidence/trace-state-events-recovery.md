---
okf_version: "0.2"
title: "Operation Crossroads, evidence: trace of state, Events and recovery"
description: "A delegate's trace of Core after Saving Grace: where state lives, every use of the Events package, recovery, migration and Ops. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, trace, core, saving-grace, events, state, recovery]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on operational state, the Events package, recovery and migration in the merged Core (commission sections 3 and 5C) (profile `python-pedro`; a top-tier model
> of the lead's own model family), 21 December 2026. Its text is unchanged; only the front matter and this note are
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

# Lane 3 trace: operational state, Events, continuity and recovery (Core B1, `e7ad884e`)

*Delegate of the Operation Crossroads research session, 21 December 2026. Profile applied: `python-pedro`; `architect-alphonso` also read. I share the lead's harness and brief. Nothing here is a decision, a design or a release condition. Labels: **[Run]** I executed it; **[Read]** I read the code; **[Inferred]** my conclusion. Paths are under `src/` of open-kitty/spec-kitty at `e7ad884e` unless marked `events:` (the locked package `spec-kitty-events` 12.0.0 in the B1 build) or `events-repo:` (open-kitty/spec-kitty-events at `174aec1`, package 13.0.0, unreleased). Scripts and transcripts: `post-merge/l3-scratch/`, and `post-merge/l3_imports.py`.*

## 1. Short answers

1. **One file is authoritative for work-package state: `kitty-specs/<mission>/status.events.jsonl`.** Core's own Python writes it, under one lock per Mission, by whole-file atomic replacement, and reads each row back. Work-package state is reconstructed from it without the definition **[Run]**.
2. **A Mission with no work packages has no such authority.** Its step position lives only in `.kittify/runtime/`, which git ignores. A fresh clone of a research Mission at `gathering` answered `not_started`, although the committed `mission-events.jsonl` still names the step **[Run]**.
3. **No Events service is on any write or read path.** The write port has no binder in `src/`; no write service is pinned; the read service is pinned for CI only.
4. **The entanglement is narrower in one place and wider in another than the preparation work suggested.**
   - Events' *legality* function decides one thing in Core: whether `move-task` marks a backward move as forced. It never refuses a move.
   - Events' *fold* decides every work-package state Core reads. This is the load-bearing dependency. Up to 12.0.0 it also carries a lifecycle rule: a rejection out of review outranks a competing approval.
   - Events' *names* are held shut by both: Core refuses first on writing and on typed reading; Events' parser refuses second.
5. **Core and Events disagree about legality today, and nothing stops.** The two edge tables are identical (29 edges each), but the rules round them differ. Of 32,107 moves in Core's own 863 logs, Events' published transition contract refuses 7,458 (23%). All 863 logs fold **[Run]**.
6. **Hand-appending one row with an unknown state makes the whole Mission unreadable to nearly every command**, including commands about other work packages. The one repair command refuses it; `mission-type close --discard` still works **[Run]**.
7. **Moving to Events 13 changes nothing in Core's recorded history**: all 863 logs fold to byte-identical state under 12.0.0 and the 13.0.0 checkout **[Run]**. The risk Events names is a future race, not the past.
8. **Saving Grace barely touched this lane.** Against RC9: status 4 of 52 files changed (57 changed lines in 21,222), coordination 0 of 24, consolidation 2 of 68, decisions 0, workspace 0. Upgrade, migration and the Op store changed heavily.

## 2. Where state lives

| Store | Holds | Writer | Lock and atomicity | Standing | Rebuildable from the log alone? |
|---|---|---|---|---|---|
| `kitty-specs/<m>/status.events.jsonl` (committed) | Work-package moves; runtime annotations (claim, subtasks, notes); Mission lifecycle and decision events | Core only. Three transition doors → `specify_cli/events/event_bridge.py::LocalFileEventBridge` → `status/store.py::append_raw_rows_atomic`; annotations, lifecycle, decision and retrospective writers and two migrations go direct (`status/_unsafe.py::ALLOWED_CALLERS`, eight modules, "shrink-only") | `feature_status_lock`, one file per Mission shared by all worktrees. Whole-file rewrite: temp file, `fsync`, `os.replace`, directory `fsync`, then read-back | **Authoritative** (`status/reducer.py`: "`status.events.jsonl` is authoritative") | It is the record |
| `kitty-specs/<m>/status.json` (committed) | Reduced snapshot | `reducer.materialize`, inside the same lock | Atomic replace; no-op if unchanged. A failure only warns | Derived | **Yes, without the definition** [Run]. Its shape needs the old file's `schema_version` (`_target_schema_version`) and `meta.json` for number and type |
| `.kittify/derived/<m>/*.json` (ignored) | Board, progress, lifecycle | `status/views.py`, `progress.py`, `lifecycle.py` | Atomic replace | Derived | Yes [Run] |
| `kitty-specs/<m>/meta.json` (committed) | Identity, Mission Type, topology, branches, **acceptance, merge and discard facts** | `mission_metadata.py::write_meta`, `locked_update_meta` | Same Mission lock; atomic replace. A malformed file is refused by most readers | **Authoritative for its own facts** | No. Acceptance (`accepted_at`) and landing (`merged_at`) are not events |
| `kitty-specs/<m>/mission-type/` + `provenance.yaml` (committed) | The recorded definition, its SHA-256, source | `runtime/next/mission_definition.py::freeze_definition` | Written once; "a recorded definition is never replaced" | Authoritative | No |
| `kitty-specs/<m>/lanes.json` (committed) | Worktree groups, bases | `lanes/persistence.py` | Its own cross-worktree lock (`spec-kitty-lanes-locks`), atomic | Authoritative; repair can rebuild it from work-package files if no execution has begun | No |
| `tasks/WP*.md` frontmatter (committed) | Declared dependencies, owned files, subtasks | Author, then `finalize-tasks` | Under the Mission lock for the tool's writes | Authoritative for intent. Dependencies are read from here at every move, not from the log | No (`WPCreated` carries `depends_on` as history) |
| `.kittify/runtime/runs/<id>/state.json`, `run.events.jsonl`, frozen template; `feature-runs.json` (**ignored**) | `next`'s run cursor | `runtime/next/_internal_runtime/engine.py::_write_snapshot`, `_append_event`; `run_index.py` | Run lock and index lock; atomic replace; journal is one locked `O_APPEND` write plus `fsync` | **Authoritative for step position when there are no work packages** | **No, and it does not travel with git** [Run] |
| `kitty-specs/<m>/mission-events.jsonl` (committed) | One row per `next` call | `mission_v1/events.py` | Locked append | A trace. Not used to restore the cursor [Run] | — |
| `.worktrees/`, workspace contexts | Lane checkouts | `workspace/context.py` (atomic) and git | — | Git is the authority; a deleted lane is recoverable only from git refs (section 6) | No |
| `kitty-ops/<ulid>.jsonl`, `op-closures.jsonl` | Standalone Ops | `invocation/writer.py::InvocationWriter` | Exclusive create, then locked append with a precondition check | Authoritative | Unrelated to the status log |
| `kitty-ops/lifecycle/<ulid>.json` | One record per `next` issue or result | `invocation/lifecycle.py` | One file each, never rewritten (#7003) | Observability | No |
| `.kittify/migration-ledger.jsonl` and clone-local twin | Which migrations ran | `upgrade/ledger.py` | Locked, full-file atomic rewrite | Authoritative | No |

**Transition path, end to end [Read].** `emit_status_transition` (flat) or `coordination/transaction.py::BookkeepingTransaction` (coordination branch) → lock → `_reduce_write_surface` (one full read, folded by Events) → dependency verdict → `transition_pipeline.prepare_transition` ("the ONE place in the tree where a status transition is validated") → append → materialise → unlock → fan-out. The fan-out has no registered receiver in `src/` (`register_status_fanout_handler` has no caller).

**What is enforced.** Eight processes raced to claim one work package: one won, seven were refused "Illegal transition: claimed -> claimed", one row landed. Four raced through `implement`: one won, three were told who holds it **[Run]**. So a duplicate claim inside one repository is refused. Between two clones there is no lock; the merge driver is the only guard (section 5).

**What the definition is needed for.** With the recorded definition deleted: `materialize`, the board, and `status emit … --to blocked` all worked; `next` refused with `MISSION_DEFINITION_NOT_FOUND` **[Run]**. The lifecycle is Core's, so state and moves never consult the definition. *"Runs a Mission only from its recorded definition" binds `next`, `accept` and `consolidate`, not the status doors* **[Inferred]**.

**A lost run cursor** is refused, not silently restarted: "the run will not be silently restarted" (`runtime_bridge_io.py::RunStateMissing`). In query mode this arrives as a raw traceback **[Run]**.

## 3. Every `spec_kitty_events` import on B1

34 import sites, against 45 on RC9 and on pre-remediation `main` (`l3_imports.py`, AST) **[Run]**. The 11 that went were glossary ledger writes, decision input, RACI and significance, and retrospective events. No import in `status/` changed.

| Class | Sites | What it does in Core | If Events changed it |
|---|---|---|---|
| **Fold** (load-bearing) | `status/reducer.py:17-18` `diary.State`, `reduce_parsed`, `status.reduce` | Every "what state is this package in?", including `from_lane` for the next move, readiness, accept and consolidate | Core's decisions change with no Core change |
| **Vocabulary** | `status_lanes.py:17` `status.Lane` → `PACKAGE_LANES`, `CANONICAL_LANES`, `NEVER_STARTED_LANES`, and the forward order used by fork detection. Its docstring: the package "is the lane authority" | Input validation, CLI choices, order | See section 4.3 |
| **Value types** | `status/models.py:25` `DoneEvidence`, `ReviewResult` and four others | The evidence and review records guards read | Core has no copy |
| **Legality** | `cli/commands/agent/tasks_transition_core.py:273-274` `validate_transition` | Sets `force` in `move-task` only | Some rows stop or start carrying `force` |
| **Vocabulary, unused** | `status/wire_payload.py:35` `StatusTransitionPayload` | `build_status_event_payload`: no caller in `src/`, one test | Nothing |
| **Step-named events** | `status/lifecycle_events.py` (8 sites): `SPECIFY_STARTED` … `TASKS_COMPLETED`, `WP_CREATED`, `REVIEWER_SELF_APPROVAL`, `MISSION_REOPENED`, `FOLLOW_UP_RECORDED`, `PROJECT_INITIALIZED` | Validates and writes Mission-level facts | Payload changes would refuse writes |
| **Mission identity** | `core/mission_payload.py:30`; `mission_check_prerequisites.py:32,117,314` (`validate_event` on `MissionCreated`) | Shape check | Same |
| **Decisions** | `decisions/emit.py:45,52`, `fork.py`, `index_fold.py:48-49`, `service.py`, `cli/commands/_decisions_doctor.py` | Decision-point payloads and names | Same |
| **Neutral step facts** | `runtime/next/_internal_runtime/engine.py:26`, `events.py:21`, `state/retention.py:55` (`mission_next`) | Free-string step ids in the ignored run journal | Low |
| **Neutral, other** | `status/validate.py:20` `normalize_event_id`; `status/emit.py:114` capability probe; `migration/mission_state.py:31` error type; `dossier/events.py:39`; `events/adapter.py:13` presence check | Utilities | Low |

A research Mission also writes `SpecifyStarted` into its log although it has no such step **[Run]**: an incidental assumption that every Mission begins by specifying.

### 3.1 Is a service bound?

No **[Read]**. `runtime/next/event_bridge.py`: "Open-core binds none". `bind_event_bridge` and `bind_work_package_transition_port` have no caller in `src/`. `pins/README.md`: "The write service is not pinned yet"; the read service "is pinned for CI conformance only: the CLI never launches it". Event Horizon's finding C-3 holds unchanged. Two assets exist for a future binding and are unused today: `status/write_service_protocol.py` (786 lines) and the `services/` launcher. The Java state machine (`events-repo:service/command-cli/.../LaneMachine.java`, "The 11-lane, 29-edge machine ported from core's WPState.check_transition") is therefore a copy that decides nothing for a B1 user, and would become a second decider if the port were bound as planned **[Inferred]**.

### 3.2 Where legality is decided twice

One place: `tasks_transition_core.py::build_transition_plan`, for a backward `move-task`.

1. Core's machine is asked whether the move is legal unforced.
2. Events' `validate_transition` is asked the same (`_wire_contract_allows_force_free`).
3. `emit_force = not (legal_force_free and wire_allows_force_free)`.

When they disagree the move **proceeds, marked `force: true`** with the reason "backward rewind: …". Neither refuses. The reason given in the code is "the wire contract the SaaS ingestion endpoint enforces" (#3307); no path in B1 sends these rows to such an endpoint **[Read]**.

The same move through two doors **[Run]**:

| Door | Row written |
|---|---|
| `agent status emit WP01 --to planned --reason …` | `in_progress → planned`, `force: false` |
| `agent tasks move-task WP01 --to planned --review-feedback-file …` | `in_progress → planned`, `force: true`, "backward rewind: …" |

*So `force` on a rejection records which command was used, not that anyone overrode anything.* This is the mechanism behind the yardstick's S9 count (1,065 tool-marked rejections).

**How far the two disagree** (`pair.py`, every ordered pair, forced and not) **[Run]**. The unforced edge sets are identical. The differences are in the rules:

- Unforced rejections (`in_progress`, `in_review`, `approved` → `planned`): Core allows with a reason or feedback; Events 12 requires `force`. Events 13 removes this difference.
- Entering `approved` or `done`: Events requires evidence that names at least one repository, even when forced. Core does not.
- Leaving `in_review` to `blocked` or `canceled`: Core requires a review result; Events does not.
- `→ genesis`, forced: Events accepts; Core never does.

**On the record** (`hist.py`, Core's own logs) **[Run]**: 863 logs, 32,107 moves. Valid to Events: 24,649. Not representable as an Events transition: 7,181, of which 6,743 only because the evidence has no `repos` key. Refused by its rules: 277. This is current behaviour: every approval in December and November 2026 lacks `repos`. 120 unforced moves are not edges of Core's machine today either. *Limit: old rows were written under older rules.*

### 3.3 Who sets `force`

| Who | Where | Moves |
|---|---|---|
| A person or agent, `--force` | `move-task`, `status emit`, orchestrator API | Any but `→ genesis`. Needs actor and reason. A feedback reference is still required for `→ in_progress` from the review states (#6514, #6955, #7080) |
| The tool, silently | `build_transition_plan` | Backward `move-task` moves where Events 12 demands it |
| The tool | `status/work_package_lifecycle.py:489` | Taking a package back from review to `in_progress` |
| The tool, on an operator's attestation | `consolidation/approved_attestation.py`, `canceled_attestation.py`, `no_implementation_attestation.py` | Recording content approved, cancelled or finished outside the tool |
| Migrations | `migration/rebuild_state.py`, `wp_status_backfill.py` | Reconstructed history, actor `migration` |

In the fold a forced row is never dropped for discontinuity. `force` therefore also carries a record-level meaning (this row wins), which no user is told **[Inferred]**.

## 4. Experiment X-C, Core side

Set-up: a fresh project, foundation pack `software-dev` definition, two planned packages. Script `xc/xc.sh`, transcript `xc/xc-transcript.txt`. All **[Run]** on the B1 build.

### 4.1 Recording a move to `investigating`

| Attempt | Result | Whose code |
|---|---|---|
| `move-task --to investigating`, plain and `--force` | "Invalid lane 'investigating'. Expected one of planned, …" | Core's CLI check, over a list *derived from Events' enum* (`CANONICAL_LANES`) |
| `status emit --to investigating`, plain and `--force` | "Unknown lane: investigating" | Core: `status/transitions.py::validate_transition`, `Lane(...)` on Core's own enum |
| `orchestrator-api transition --to investigating` | **Unhandled traceback**, no JSON envelope: `ValueError: Unknown lane` | Core: `wp_state.py::wp_state_for`, called from `_transition_requires_policy`. RC9 has the same source file |
| Supply a Mission Type with `work_package_lifecycle` | `MISSION_DEFINITION_UNSUPPORTED_FIELD` | Core's closed-world reader, by decision: "the lifecycle stays Core's one configured lifecycle, C-005" |

The log's checksum was unchanged throughout. **Events' code is never reached on the way in.** It would be the next refuser: its raw reader raised `DiaryError … 'investigating' is not a valid Lane`.

**New.** Events' inner fold, `reduce_parsed`, does not check names. Given Core's own row objects with states `investigating` and `accepted`, it folded them to `accepted` **[Run, library probe]**. Core uses that entry point for its decisions (`reducer.reduce`) and the name-checking one only to write `status.json` (`_snapshot_from_parts`). The summary counted zero for the unknown state: it is built from the closed list. *So the released fold's continuity logic is already usable over other names from Python; what blocks it is the parser in front, on both sides. The rules that name rejections and approvals simply never fire for other names.* This refines `supplying-side.md` §3, which lists `diary.reduce` and `reduce_parsed` together as closed on names. That holds for raw rows, not for parsed ones.

### 4.2 One such row appended by hand (WP02, `planned → investigating`)

| Reader | Result |
|---|---|
| Board, `lifecycle`, `materialize`, `status validate`, `accept` | Clean refusal naming line 11 |
| `agent action implement WP01` (the *other* package) | Refused: the whole log is unreadable |
| `next` (both modes), `orchestrator-api mission-state` | Raw traceback, `StoreError` |
| `doctor mission-state --audit` | Exit 0; reports `SNAPSHOT_DRIFT`, `UNKNOWN_SHAPE` |
| `doctor mission-state --fix` | Refuses: "unknown to_lane 'investigating'"; changes nothing but its audit file |
| `consolidate --dry-run` | Refused earlier, for no recorded acceptance |
| `events tail`, `list-tasks`, `session-start` | Work; none folds the log |
| `mission-type close --discard` | Works; keeps a backup ref |

A row with *known* names that is no edge (`planned → approved`, unforced, no evidence) behaves in the opposite way. Every reader accepts it, the package shows as `approved`, readiness rises to 40%, and the other package can proceed. `status validate` reports it (4 errors); `accept` still refuses for want of reviewed evidence. *Legality is enforced when writing; reading enforces names and continuity only. That matches ADR-0008's direction (Proposed; substance Decided) for legality, and contradicts it for names* **[Inferred]**.

### 4.3 Compared with Event Horizon

Same: Core is the first refuser; the message; one foreign row makes the log unreadable; no service on the path. Changed: a declared lifecycle is now refused by name at supply, where before a pack had nowhere to put one. New here: `reduce_parsed` is open on names; the scale of disagreement on the record; what the merge does with such rows (next section).

## 5. Reconciliation and exceptional corrections

| Mechanism | Guarantee it actually gives | What it learned, and where |
|---|---|---|
| **Union merge** of two logs (`status/event_log_merge.py::merge_event_payloads`, used by the git merge driver, `lanes/auto_rebase.py` and `consolidation/bookkeeping_projection.py`) | No row lost; duplicates by `event_id` collapse; two payloads under one id refuse; order `(at, event_id)`. **Lifecycle-neutral** | A row holding U+2028 is one row (`jsonl_lines`) |
| **Fork detection** (`detect_concurrent_fork`, called **only** from the git merge driver, `consolidation/drivers.py`) | If two clones moved one package from the same state to different states, and one move is a cancellation or a rejection, git leaves a conflict for a person. A purely forward fork merges and the fold picks one | #5967 (a cancelled or rejected package landed at exit 0); #5759 (forward forks must still merge) |
| Auto-rebase and the coordination→target projection | The union only; **no fork check** [Read]. Auto-rebase rewrites the log with a plain write, and touches only its own Mission's files | #5883, #7887, #7300, #7198, #6791 |
| **Fold** (Events `diary`) | Same result for any row order; continuity; a missing predecessor drops the row (silent in 12, logged in 13) | #5967, #4941 (clock skew), #6093 |
| **Loss guard** (`coordination/status_surface_guard.py`) | A status write or commit that would drop committed rows is refused | #5572, #5613, #5638, #8096 |
| **Rollback** (`status/mission_write.py`) | Cuts only rows this operation appended; never extends; refuses if the tail is unknown or committed. The only module allowed to truncate the log | #5819, #5804 |
| **Rematerialise** (`rematerialize.py`) | `status.json` is regenerated, never merged; no-op on an empty log | #5160, #4955, #8025 |
| **Duplicate-key repair** (`dup_key_repair.py`) | About work-package **frontmatter**, not the log: keeps the last non-empty value, or aborts the whole batch | #3372 |
| **`doctor mission-state --fix`** (`migration/mission_state.py`) | Refuses on uncommitted Mission files; runs under a git lock; deterministic ids; writes an audit manifest; quarantines unreadable non-status rows. Refuses a torn row or an unknown state | #1782, #930, #3567, #4928, #7210, #7297 |
| **Seed conflict rule** (`migration/seed_conflict.py`) | Drops a duplicate only if the reduced state is unchanged; asks the reducer instead of restating it | #7795 lineage |

**The fork check depends on the incumbent's names [Run].** Concurrent `canceled` against `in_progress`: conflict, as intended. Concurrent `rejected_by_peer` against `accepted`: merged cleanly, no warning. It ranks "backward" by the declaration order of Events' enum, and the code says so: "The package enum's order is therefore load-bearing". The union itself was indifferent to names. *This is the clearest case in this lane of a real guarantee whose mechanism depends on the vocabulary.*

**No command repairs a torn or garbled row.** `--fix` refuses, even with `--allow-dirty`; the printed remedy is git **[Run]**.

**The driver runs whatever `spec-kitty` is first on `PATH`.** The git configuration names the bare command. My first fork run was therefore served by the installed RC9; I repeated it with B1 first on `PATH`, with the same result.

## 6. Recovery and migration

### 6.1 Interruption: B1 against RC9 **[Run]**

The journey scripts fail on B1 as written: `init` no longer supplies a Mission Type, so `mission create` refuses (`MISSION_DEFINITION_NOT_FOUND`). I ran copies in `l3-scratch/jr/` whose only change is `init … --mission-type <foundation>/software-dev`. **96 commands each side; the exit codes match for all but two**, both `agent status doctor` (1 instead of 0). That difference is my environment: B1 sees the user-global files of the installed RC9 and says "1 shared assets could be migrated".

Unchanged from RC9: the uncommitted work survives; the same identity resumes; the log and derived views behave the same; a truncated or garbled log is refused by every write; `next` on such a log ends in a traceback; a deleted worktree directory is rebuilt from its branch with the commit intact; a deleted lane branch is refused with a recovery recipe, which works. Differences are in text only: the charter warnings are gone and a line on the governance provider is added.

One comparison in the script ("SAME-derived" on RC9) shows a difference on B1. The regenerated view had a later `last_event_id` than the saved copy. I read this as a stale saved copy, not a wrong rebuild, but did not isolate it.

### 6.2 Salvage of a Mission without a recorded definition **[Run]** (a copy of an RC9 in-flight project)

- Before upgrade, `next` refuses. The board and `status emit` still work, so state can be changed on a Mission that "cannot be run".
- `upgrade` from the Mission branch refuses (`UPGRADE_ON_MISSION_BRANCH`). From `main` it stops with `UPGRADE_IN_FLIGHT_MISSIONS`, having found the Mission on its unmerged branch. `--in-flight wait` changes nothing. `--in-flight salvage` applies four migrations and commits.
- `mission-type record` with a definition of another type: refused, nothing written. With the right type: recorded, `recorded_after_creation: true`, digest and source kept. A second time: refused. Then `next` and `implement` continue the package where it stood.
- It also refuses if the run has issued a step the definition lacks (`SALVAGE_STEP_NOT_IN_DEFINITION`) **[Read]**.

*Against E8: recorded-definition continuity is met for the definition, and a late recording is marked late. There is no supported move to another definition once recorded: "a recorded definition is never replaced". The recorded definition contains no lifecycle, so nothing records which lifecycle the Mission ran under; continuity of the lifecycle is by Core version only* **[Inferred]**.

### 6.3 Upgrade and migration runners **[Read, partly run]**

- **Runner and ledger.** Applies each migration the ledger does not record as successful, in a fixed order file; two ledgers, for effects that travel with git and effects that do not; idempotent; can plan without writing. The knowledge is in *why* each rule exists (clone-local effects do not travel; removed migrations keep their ledger records).
- **Floor 3.2.7.** A project below it is refused and told to upgrade through that release first. So "a project upgrades from every supported release" is true in two hops for old ones.
- **28 migrations survive** (40 on RC9, 28 on B1). They concern the project's installation. **Only one is the 4.0.0 migration**, `4.0.0_remove_pack_rendered_commands`: it removes generated files only when a manifest records them and the bytes still match, and reports the rest ("Remove proven, keep rest").
- **The in-flight stop** counts `approved`, `done` and `canceled` as settled. It treats an unreadable status as in flight. It names lane literals in `_SETTLED_LANES`.
- **Knowledge of past formats held only here [Inferred from reading; not searched exhaustively]:** `rebuild_state.py` (state from a `lane` field in frontmatter, a snapshot and a log that contradict each other); `backfill_runtime_state.py` (claims and subtask ticks once kept in files); `verdict_provenance_backfill.py` (review verdicts once kept in markdown); `mission_state.py` (legacy row keys, mistyped scalars, `doing`, typed `WPStatusChanged` rows); `store.py::_SlugResolver` (rows with no Mission id); `reducer._target_schema_version` (old snapshots replay at their own generation). `tests/architectural/test_archive_root_byte_identical.py` holds the last one in place.

## 7. Ops and Missions as two stores

- A standalone Op on B1 records what it was asked, by whom, when, and `action: "dispatch"`; the profile is kept "as stated" with `profile_verified: false`; no routing, no governance text. I dispatched "implement WP01 of greeter-…": the record holds the words and **no link to the Mission** **[Run]**.
- The record type has `mission_id` and `wp_id`, and `ProfileInvocationExecutor.invoke` accepts them. `dispatch` passes neither. In Core's history 0 of 4,045 Op records has either **[Run]**.
- **The automatic per-step Op records have stopped.** On RC9 `mission_step_contracts/executor.py` opened an Op per step; that package is gone, and only `dispatch` and the doctor sweep construct the executor on B1 **[Read]**. A `next` step on B1 wrote no Op file **[Run]**. The 3,543 records remain as history.
- What remains per step is `kitty-ops/lifecycle/<ulid>.json`. This one **does** carry `mission_id`, `wp_id`, agent and action **[Run]**. In my runs these files were left untracked.
- Status rows link to neither store. *So "what did the performer do on this package" is answered by joining agent strings and times by hand* **[Inferred]**.

## 8. The entanglement, stated for a decision-maker

Observations only. I propose no release condition.

**In one paragraph.** Core decides whether a work package may move. Core also writes the record. Core then asks a function in the Events package what the record says, and acts on the answer. Both hold the same fixed list of eleven states, and each repository describes the other as its source: Core calls Events "the lane authority"; Events calls its rules "a read-side mirror" of Core. They agree on the list today because tests compare them. They already disagree on the finer rules, and this has no effect except on how rejections are labelled.

### 8.1 What breaks if one side changes

| Change | Effect on the other side |
|---|---|
| Events **adds** a state | Core lists it as a valid input, then refuses the move: its own enum has no such member, and `move-task` would pass the first check. Core's literal test fails at build time |
| Events **removes or renames** a state | Every log containing it becomes unreadable at `materialize`. Core still writes it, so `status.json` stops updating with only a warning |
| Events **reorders** its list | Core's fork check misreads a rejection as progress and merges it silently (stated in the code) |
| Events changes the **fold** | Core's states change with no Core change. In 13, an unforced rejection racing an approval can be dropped after the approval; "Core's accept gate reads the folded lane, so it passes" (`events-repo:COMPATIBILITY.md`) |
| Events changes **legality** | Only `force` marks on rejections. With 13 they largely stop |
| Core **adds** a state | `move-task` still refuses it, because its list comes from Events. `status emit` accepts it and Core's inner fold reads it, but `status.json` cannot be written: a warning and a stale snapshot, then an error at `materialize` |
| Core changes **edges or guards** only | Nothing fails at run time. Events' two tables go stale. Tests compare them |

Rows on added, removed and reordered states are inferred from the code and the library probe; I did not build a changed package.

### 8.2 What a 4.0.0 user can and cannot do because of it

| | |
|---|---|
| **Can** | Run `software-dev`. Supply a Mission Type with its own *steps* and no work packages. Read every existing log. Work offline, with no service |
| **Cannot** | Give a Mission Type its own work-package states or moves. It is refused by name at supply. **Core refuses this before Events would**; removing Events would not enable it, because Core has its own list, 619 `Lane.X` uses in 72 files and 123 further unambiguous literals in 40 (`lanes_count.py`; a floor, as ambiguous words such as "done" are excluded) |
| **Cannot, silently** | Rely on `force` in the record as evidence of an override |
| **Reading after a change** | Adding states is safe for old logs. Removing or renaming one is not. A log with a new state is unreadable to every older CLI, for the whole Mission |
| **Events 13** | Core pins `>=12.0.0,<13` and 13 is unreleased. The library works in place of 12: Core's modules import, and 863 of 863 logs fold byte-identically. What changes is one future race (above). I did not run Core's test suite on 13 |

### 8.3 What would have to be true for it not to bind later work

1. A row with a state name the reader does not know can be read without making the rest of the Mission unreadable, or is refused in a way that names a remedy.
2. State names a reader accepts come from the definition the row was written under, and the row or the Mission says which. Today neither does.
3. The question "does this row continue the record?" can be asked over any names. The logic exists and already works on parsed rows; what remains closed is the parser and the summary, plus the rules that name `approved` and rejections.
4. The guarantees now tied to names are stated without them. "A concurrent stop or undo is never silently merged away" is the main one: today it needs to know which moves are stops and undos.
5. `force` stops being computed from Events' answer, or stops being read as an override.
6. If a write service is later bound, it does not decide legality from its own copy.

None of this is needed for what 4.0.0 offers. What 4.0.0 fixes, if released as it stands, is the *form* of the record: more logs in a row format with no reference to the definition or lifecycle they were written under **[Inferred]**. Nobody reading them later can tell a row's vocabulary from the row; for logs written by 4.0.0 the answer would be "the incumbent's", since there is only one.

## 9. Capability map

| Element | Class | Yardstick | Literals, or the unresolved answer silently chosen |
|---|---|---|---|
| Lock, atomic append, read-back, rollback | Guarantee; generic | R1, E4, E2 | Filename only |
| Union by event id | Generic | E4 | None |
| Fold: continuity, order independence | Domain; generic logic behind a closed parser | R5, E4 | The rank of a rejection over an approval (`_is_rollback_event`, gone in 13); `Lane.APPROVED` ordering; claim slots on `planned → claimed` |
| Fork detection | Domain need, incidental mechanism | R1, R5 | Enum order, `canceled` |
| State list | Incidental as a shared list | S8 | Eleven names, three Python enums (one Core, two Events), one Java |
| Annotations (notes, subtasks without a move) | Domain in part | S13, U-6 | Fixed slots. **Evidence cannot be attached this way**; it needs a move |
| `force` | Incidental as built | S20, U-6 | Boolean plus free text; four meanings |
| One state per work package | Silent answer to **U-11**: the attempt, the work and the contribution share it | R2 | — |
| Step position: per Mission in the run cursor, per package on the board | Silent answer to **U-1**: both, in different stores with different durability | S3, S4 | `.kittify/runtime` |
| Dependencies read from files at move time | Silent answer to **U-2** | R8 | "approved or done" satisfies |
| Recorded definition, immutable, late marker | Guarantee | E8 | No lifecycle in it |
| Unfinished work named at upgrade | Guarantee | E5 in part, E9 | `_SETTLED_LANES` |
| Op without a definition | Domain | S0 | `action: "dispatch"` |

**The 21 December direction against today's code.** *Work in flight keeps its recorded definition*: yes for steps, not for the lifecycle, which is not recorded. *An authorised move to another definition*: not possible. *Executable assets*: no pack-supplied guard is run in this lane; Lane 2 has the detail. An unavailable log is reported apart from a failed check, with `accept` giving `EVIDENCE_STATUS_UNREADABLE`.

## 10. Cards

Import closure: the number of first-party modules loaded by importing the one named (`clos.py`) **[Run]**. "Not tried" means I did not attempt extraction. The dispositions are candidates.

### 10.1 Mission write discipline (`status/store.py`, `locking.py`, `mission_write.py`, `coordination/transaction.py`)

| | |
|---|---|
| Purpose | One fact about a work package is recorded once, whole, or not at all |
| Guarantees | R1 in one repository; E4; G-class "no silent loss" |
| Evidence of utility | Races above; #5572, #5613, #5819, #5883; `tests/status/test_concurrent_mission_writers.py`; 147 status and 101 coordination test files |
| Fit | Fits. Core writes facts it has decided |
| Coupling | Importing `status.store` loads 205 modules. The cause is the package's `__init__`, not the store. About 200 files outside `status/` import the package |
| Adaptation | Append and lock take dictionaries and paths. The typed read-back (`verify_event_readback`) is what needs `Lane` |
| Extraction | Not tried. `kernel/event_log_append.py` does a similar job for other logs with a closure of 8 |
| Retirement costs | The concurrency and rollback behaviour, and the reasons for it |
| Candidate | **Retain**, or **extract** the primitives. *Against:* the whole file is rewritten on each append; it is written for one repository on one machine; the planned write service would replace it |

### 10.2 The status fold (Events `diary`, adapted by `status/reducer.py`)

| | |
|---|---|
| Purpose | One answer to "what does the record say now", whatever order the rows arrive in |
| Guarantees | E4, R5 (admissibility), E9 |
| Evidence | 863 of 863 logs fold; #5967, #4941, #6093, #7794 |
| Fit | Fits after change: continuity belongs to the record's keeper; the closed names do not |
| Coupling | Closure 44, all in Events. Core has no other fold |
| Adaptation | Small in the fold; the parser and rows are typed on both sides |
| Extraction | Already a separate package; parsed form shown to work on other names |
| Retirement costs | Every reader of 1,062 Missions; the skew and seed rules |
| Candidate | **Adapt**. *Against:* it is entangled with claims, seeds and one named state, and a simple fold with continuity is short |

### 10.3 Union merge and fork detection

| | |
|---|---|
| Purpose | Two people's records are combined without losing a decision |
| Guarantees | E4, R6 in part |
| Evidence | #5967 describes real loss; no count of how often it fires was found |
| Fit | Union fits. Fork detection fits after change |
| Coupling | 216 lines, no typed rows. Closure 205, again through the package |
| Adaptation | The union: none. Detection: the definition must say which moves are stops or undos |
| Extraction | Plausible, not tried |
| Retirement costs | Rejected or cancelled work can land unnoticed |
| Candidate | Union **retain**; detection **adapt**. *Against:* the code calls detection a "Backstop, retire-able"; it covers only git's merge driver, and depends on local git configuration |

### 10.4 Work-package state machine as the authority on moves (`wp_state.py`)

Lane 2 owns this. From here: it is the sole decider on every surviving path; it is reachable as classes, with a derived edge set for tests; guards name states. Candidate: see Lane 2.

### 10.5 `move-task`'s second opinion (`_wire_contract_allows_force_free`)

| | |
|---|---|
| Purpose | Keep rows acceptable to a remote consumer |
| Guarantees | None today: no such consumer is on a B1 path |
| Evidence | #3307 (rows rejected 11 days later at sync) was real when the consumer was |
| Fit | Contradicts ADR-0008's direction |
| Coupling | One function, one caller |
| Retirement costs | Rejections would be recorded unforced. Under Events 12's fold a rejection out of review outranks an approval whether forced or not, but one out of `approved` or `in_progress` gets that protection only from `force`; under 13 any unforced one can lose a race **[Run, `race69.py`: 12.0.0 keeps a late unforced rejection, 13.0.0 drops it and leaves `approved`; forced, both keep it]** |
| Candidate | **Retire**. *Against:* a consumer of the 12.x contract outside this repository may still exist; I cannot see one. The forced mark also protects a rejection in 13's fold (Wayfinder keeps the forcing as "an interim implementation arrangement") |

### 10.6 Port and write-service client (`event_bridge.py`, `write_service_protocol.py`, `services/`)

| | |
|---|---|
| Purpose | Let another writer take over the record |
| Evidence | None in use |
| Fit | The port fits. A service that adjudicates legality contradicts the direction |
| Cost | The port is small; the protocol is 786 lines of unused shapes |
| Candidate | Port **retain**; protocol **retire or hold**. *Against retiring:* it encodes a thorough refusal vocabulary, and accepted component decisions plan its use |

### 10.7 Run cursor of `next`

| | |
|---|---|
| Purpose | Remember which step was issued |
| Guarantees | Atomic and locked in one clone. **Does not meet E2** across clones |
| Evidence | #5389, #5390; my clone run |
| Fit | Fits after change |
| Coupling | Closure 218; step ids are free strings |
| Candidate | **Adapt**. *Against:* for Missions with work packages it is hardly used (the board answers), so its worth is untested; only 27 recorded Missions are of other types |

### 10.8 Repair, salvage, upgrade

| | |
|---|---|
| Purpose | Old projects and records keep working, and unfinished work is not stranded |
| Guarantees | E9, E8, the upgrade guarantee of section 7 |
| Evidence | Salvage run above. Core's logs hold migrated rows. No salvage is recorded in real use |
| Fit | Independent of the executor, except where it names states |
| Coupling | `upgrade.runner` closure 289; migration 11,529 lines, upgrade 11,711, compat 5,171 |
| Extraction | Not tried. The format readers could stand alone as a one-time converter |
| Retirement costs | Projects from 3.2.7 on cannot move; history before the current format becomes unreadable |
| Candidate | Runner, ledger, floor and in-flight stop **retain**; format repair **retain for the supported window, then extract**. *Against:* it is 28,000 lines, most of it about formats few projects still have; the count of such projects is unknown |

### 10.9 Op store

| | |
|---|---|
| Purpose | Work without a definition leaves an attributable record with one ending |
| Guarantees | S0, E3 (as stated, unverified) |
| Evidence | 749 requested Ops |
| Fit | Fits |
| Coupling | Closure 41: the most separable asset in this lane |
| Candidate | **Retain**. *Against:* the link to a Mission is in the format and unfilled, and nothing prompts for it |

## 11. Checklist items 12 to 20

| # | Result on B1 |
|---|---|
| 12 | **Confirmed and updated**: 34 sites, section 3. There are three Python enums of the states |
| 13 | **Confirmed**: Core's Python writes the log; the port is unbound; no write service is pinned |
| 14 | **Yes**: I found no second reduction in Core. Every work-package state it reads is Events' fold result |
| 15 | **Confirmed, one place**. On disagreement the move proceeds as forced |
| 16 | Section 3.3. Rejections are **still forced by `move-task`, not by `status emit`** |
| 17 | The union is in all three; **the fork check is only in the merge driver** |
| 18 | Counted here in outline (103 files); Lane 2 has the full count. Here: `NEVER_STARTED_LANES`, `REVIEWED_LANES`, `TERMINAL_LANES`, `_SETTLED_LANES`, `_FORWARD_RANK`, `_LANE_ORDER`, the claim slot |
| 19 | Free-string step events go to the ignored run journal; the step-named types go to the committed log. Neither restores the position |
| 20 | Fully offline. Package state: from the log, no definition. Step position: not from the committed record. Acceptance and landing: from `meta.json` only |

## 12. Not covered, and limits

- `coord` and `lanes_with_coord` arrangements: read, not run. The compensating transaction was not fault-injected.
- Two clones racing over a real remote. The merge driver was run on local branches.
- Core's test suite was not run on Events 13. No package with a changed state list was built.
- The JVM services were not run. Java code was read only for its header.
- `consolidation/` rollback and reconciliation (39,995 lines) belong to Lane 4; I read only the event-log parts.
- The decision-point store and dossier were classified by import, not traced.
- Pre-remediation `main`: counted imports only; other statements compare with RC9.
- **Side effects to know about.** My first run of the original J6 and J6L scripts wrote partial `b1` folders in `journeys/out/j6` and `out/j6l`. I stopped it on finding the missing definition; those folders are not evidence unless the other delegate has since replaced them. Use `l3-scratch/jr/out/`. B1 and RC9 also share user-global files under the home directory (`~/.kittify`, `~/.claude/skills`); one command failed with "Global asset inventory changed" while several builds ran.

**Bias check.** *Confirmation:* I was briefed to find entanglement. Against it: legality in Events decides almost nothing; Core, not Events, is what stops a second lifecycle; 13 folds all history identically. *Status quo:* issue numbers make the code look well earned. Most of those failures come from keeping an append-only log in git branches and worktrees, so they show the mechanism's cost as well as its worth. *Novelty:* that `reduce_parsed` accepts other names is a probe of two rows; it shows the logic is open, not that a second lifecycle works.

## 13. Open Packs artefacts used

- `split-brain-authority-detection` (`foundation`, tactic). I worked from the preparation record's description and read the file itself only after writing. Its first step, naming the exact fact and its authority boundary, is what section 2 does, and it exposed the uncommitted run cursor. Its fourth, probing from outside, matches X-C. Useful. Shortcomings: it assumes one authority per fact and offers nothing for a fact whose authority differs by case (step position), or for two authorities that disagree without harm (section 3.2).
- `spike-timebox-policy` (`planning-analysis`, procedure), through the X-C record, whose criteria I continued. I did not reopen either file, so this is not an independent test of them.
