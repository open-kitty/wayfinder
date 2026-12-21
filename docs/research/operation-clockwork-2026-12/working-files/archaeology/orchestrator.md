# Operation Clockwork, archaeology: the Orchestrator and Core's orchestration surfaces

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Delegate: `researcher-robbie`. Commission section 3, "Investigate Orchestrator". Research only; nothing edited, built, imported or run from the examined checkouts.

## 1. Profile loaded and what I read

- **Profile.** Self-loaded route: `spec-kitty profiles show researcher-robbie` (released CLI 4.0.0rc9, run in `/home/user/wayfinder`). Applied: "investigate, evaluate, synthesize, compare"; avoidance boundary "Production code implementation, final technology decisions". So the verdict in section 9 recommends no build, and no realisation is chosen. Directive ref 003 was not resolved further. I did not run `charter context --action`. The squad procedure was read at open-packs `packs/foundation/procedures/adversarial-squad-deployment.procedure.yaml`.
- **Instrument use beyond `--help` (disclosed).** I ran `spec-kitty orchestrator-api contract-version` once, from `/home/user/wayfinder`. It is read-only and classed SAFE in `rc9:src/specify_cli/compat/safety_modes.py::_ORCHESTRATOR_API_READ_ONLY_SUBCOMMANDS`. Its output started `{"contract_version": "1.40.0", ... "api_version": "1.40.0", "min_supported_provider_version": "0.1.0"`.
- **Orchestrator** `55df93b1` (2026-12-18). Read: every file under `src/` (29 files); `README.md`; `SECURITY-POSITION.md`; `pyproject.toml`; `.github/workflows/release.yml`; `.kittify/metadata.yaml` and `config.yaml`, treated as data. From the tests I read `tests/conformance/test_contract.py` (grep), two fixtures, `tests/e2e/test_contract_smoke.py` and the test names in `test_runtime_compat.py`.
- **Core, at rc9 `5876f31f`, main `0a610f50` and lane-a `059b20c3`.** `src/specify_cli/orchestrator_api/{envelope,commands,experimental,wp_lifecycle (signatures),consolidation (parts),runtime_next (diff)}.py`, `status/wp_state.py` (InReviewState, `transition_to`), `status_lanes.py`, `status/claim_release.py`, `consolidation/preflight.py::_independent_reviewer_confirmed`, `consolidation/wp_evidence.py` (docstring), `consolidation/done_bookkeeping.py` (docstring), `compat/safety_modes.py`, `cli/commands/__init__.py` (registration), `docs/api/orchestrator-api.md` (ledger lines). Also `git diff --stat` between the pins for these paths.
- **Reused investigations.** Core main `docs/reports/architecture-recovery-assessment/2026-11-28/mechanisms/M6.md`, read in full. Unshackled Kitty `research.md` at `origin/research/unshackled-kitty` `0c5f0de8`, read at §F6 and the "Q7"/"second executor" passages. Wayfinder `docs/research/hidden-treasure/` (CC-06, CC-10 and the capability-assessment rows). Coverage notes `coverage-core.md` (G4) and `coverage-wayfinder.md` (G4, D20). Front Door handover line 153. Clean Sweep `inventory.md` O1.
- **Wayfinder direction.** `docs/architecture/domain/operational-coordination.md`; `docs/architecture/logical-architecture.md` (§The responsibilities, §Carried together, §Harness adaptation); `docs/adr/0009-*.md`; `docs/research/operation-living-blueprint-2026-12/README.md` §§3, 5, 7.

## 2. What the Orchestrator is

### 2.1 What the code is (all [Observed] at `55df93b1`)

| Property | Finding | Citation |
|---|---|---|
| Language, size | Python 3.10+. `src/` has 29 `.py` files and 4,125 lines. `tests/` has 18 `.py` files and 2,927 lines, plus 14 JSON fixtures. The largest module is `loop.py` (954 lines) | `wc -l` |
| Kind | A command-line program. A run is a long-lived foreground process: a polling `asyncio` loop that spawns agent subprocesses and lasts until every WP is terminal or the loop is stalled. It is not a daemon or service, and it is a library only by accident | `cli/main.py::orchestrate`, `loop.py::run_orchestration_loop` |
| Entry point | `spec-kitty-orchestrator = spec_kitty_orchestrator.cli.main:app`, with commands `orchestrate`, `status`, `resume`, `abort` | `pyproject.toml [project.scripts]` |
| Dependencies | `filelock`, `typer`, `rich`, `pydantic`. No `specify_cli` or `spec_kitty_events` import (the README's boundary check) | `pyproject.toml` |
| Talks to Core | Only by subprocess: `spec-kitty orchestrator-api <verb>`, run from the repo root with `SPECIFY_REPO_ROOT` set, parsing one JSON envelope | `host/client.py::HostClient._call` (l.120-179) |
| Writes | `.kittify/orchestrator-run-state.json` (retry counts, agent choices, last error, review feedback), `.kittify/logs/<mission>_<wp>_<role>.log`, `.kittify/orchestrator.lock`(+`.guard`), and **git commits in the lane worktree** (`git add -A; git commit`). If a host returns a path that does not exist, it creates a detached `git worktree add` | `state.py`, `config.py::OrchestratorConfig.__post_init__`, `run_lock.py`, `executor.py::commit_lane_work`, `executor.py::ensure_working_dir` |
| Reads | WP prompt files at the `prompt_path` the host returns. `.kittify/orchestrator.toml` if present | `loop.py::execute_and_advance` l.156; `config.py::load_config` l.134 |
| Configuration | **TOML** at `.kittify/orchestrator.toml`. Flags: `--impl-agent`, `--review-agent`, `--max-concurrent` (default 4), `--actor` (default `spec-kitty-orchestrator`), `--dry-run`, `--no-caffeinate`. The policy is a hard-coded constant: `approval_mode="full_auto"`, `sandbox_mode="workspace_write"`, `network_mode="none"`, `dangerous_flags=[]`, `orchestrator_version="0.1.3"` | `config.py::load_config`; `cli/main.py::_DEFAULT_POLICY` (l.37-46) |
| Tests | Conformance tests against canned fixtures (`api_version` "1.3.0", plus a `merge-mission` fixture); unit tests; e2e tests against a real `spec-kitty` binary (by default a sibling `../spec-kitty/.venv`), with the assertion `data.api_version == "1.3.0"` | `tests/conformance/test_contract.py` l.149, l.477-490; `tests/e2e/test_contract_smoke.py` l.38-41 |
| CI and release | The only workflow is `release.yml`: it builds and attaches the wheel and sdist to a GitHub Release. **No test workflow** | `.github/workflows/release.yml` |
| Release state | `version = "0.1.3"`. The HEAD commit is "release: attach distributions to the GitHub Release instead of PyPI". There is no CHANGELOG, `docs/` or `kitty-specs/`. The repository's `.kittify` is stamped spec-kitty `2.0.1` | `pyproject.toml`; `git log -1`; `.kittify/metadata.yaml` |
| Dead or unused code | `workspaces.py::prepare_wp_worktree` has no caller. `agents/__init__.py::detect_installed_agents` is not on any CLI path. `HostClient.accept_mission` and `merge_mission` are defined but never called. `WPExecution.restart_count` and the `*_started_at` fields are never set | grep over `src/` |

### 2.2 What the README and SECURITY-POSITION say, against the code

| Claim (quoted) | Code | Label |
|---|---|---|
| "Integrates with spec-kitty **exclusively** via the versioned `orchestrator-api` CLI contract" | True for workflow state. It also runs `git add/commit` in lane worktrees and may run `git worktree add` | [Observed] |
| "transitions each WP through `planned → claimed → in_progress → for_review → done`" | The code also uses `in_review` (`start-review`) and `blocked` | [Observed] `loop.py` l.283-288 |
| "6. Accept the mission when all WPs are done" | Not done. The loop ends, and the CLI prints "Run: `spec-kitty merge --mission {mission}`" | [Observed] `cli/main.py::_print_completion_guidance` l.83 |
| "`abort` Records the run as aborted" | It records nothing, stops nothing, and only deletes the state file with `--cleanup-worktrees` | [Observed] `cli/main.py::abort` |
| "Optional YAML config at `.kittify/orchestrator.yaml`" | The code reads `.kittify/orchestrator.toml` | [Observed] `config.py` l.134 |
| "detects installed agents automatically at startup" | No startup path calls `detect_installed_agents` | [Observed] |
| "13 canonical JSON fixtures ... Both the host and provider test suites use these as source of truth" | There are 14 fixtures. Core main's `tests/contract/test_orchestrator_api.py` references the orchestrator repository only as a skill path (l.355), so I found no host use | [Observed] (grep only) |
| "`orchestrator-api` contract ≥ 1.3.0" | Accurate as a floor: `_MIN_CONTRACT_VERSION = "1.3.0"` and the check is `host_ver < min_ver` only, with no major-version ceiling | [Observed] `host/client.py` l.37, l.193-201 |
| SECURITY-POSITION: "Core does not set external AI CLI approval/sandbox/network flags"; the provider is "separately governed" | The provider does set them: `claude --dangerously-skip-permissions`; `codex exec - --full-auto`; `--yolo` for gemini, qwen, kilocode, copilot and letta (implementation role) | [Observed] `agents/claude.py` l.26, `codex.py` l.26, `gemini.py` l.31, `qwen.py` l.25, `kilocode.py` l.25, `copilot.py` l.43, `letta.py` l.28 |

**Intent.** No TODO, roadmap or spec exists in the repository (grep for TODO, FIXME and roadmap found none). Its only statements of intent are the README's ("Coordinates multiple AI agents to autonomously implement and review work packages (WPs) in parallel") and SECURITY-POSITION's (dated 2026-02-18): orchestration is "externalized behind a host CLI contract and is optional". [Observed] So *what it intends* and *what it provides* coincide, except that the README promises acceptance, an abort record and YAML configuration that the code does not deliver.

## 3. Trace: one `orchestrate` run (entry point, then the call path)

Entry `cli/main.py::orchestrate` (l.98).

1. `load_config` reads TOML and the overrides (`config.py::load_config`).
2. `_DEFAULT_POLICY.validate()` checks the enums and secret-like strings (`policy.py::PolicyMetadata.validate`).
3. `HostClient.contract_version()` calls `spec-kitty orchestrator-api contract-version`. **Core:** `{rc9,main,lane-a}:orchestrator_api/commands.py::contract_version` returns `api_version = CONTRACT_VERSION` (rc9 `envelope.py` l.321 `"1.40.0"`; main l.325 and lane-a l.329 `"2.0.0"`). The client refuses only if the host is below 1.3.0. The orchestrator never sends `--provider-version`, so Core's provider-floor check (`MIN_PROVIDER_VERSION = "0.1.0"`) is never exercised.
4. `orchestration_lock(.kittify/orchestrator.lock)`: a kernel file lock, one orchestrator per repository (`run_lock.py`).
5. `run_orchestration_loop(..., recover_in_review=True)`, then `_recover_orphaned_reviews`: `mission-state`; for each WP that is `in_review` and has `last_actor == actor`, `transition --to for_review --force --note ...` (`loop.py` l.719-754). **Core:** `in_review → for_review` is not a structural edge (`rc9:status/wp_state.py::InReviewState.allowed_targets` l.556-566). `WPState.transition_to` lets `force` "bridge a missing edge" given an actor and a reason (l.245-266).
6. The loop runs every 2 s (`LOOP_POLL_INTERVAL`): `list-ready` plus `mission-state`, then `scheduler.select_schedulable_wp_ids`. That is ready WPs first, in host order, then "orphans" in `RESUMABLE_LANES = {claimed, in_progress, for_review}` (`scheduler.py` l.37-81). **Core `list-ready`:** "planned and all deps approved or done", from `reduce(read_events(...))` and `build_dependency_graph` (`rc9:orchestrator_api/commands.py::list_ready` l.555-600). Core labels this "Pre-flight UX only … The authoritative dependency gate is `GuardContext.dependency_ready`, resolved in-lock by the emit shells".
7. For each schedulable WP, while `ConcurrencyManager.has_slot()`: if the WP is `for_review`, `resolve-workspace`; otherwise `start-implementation`. **Core:** `wp_lifecycle.py::_start_implementation` (l.713) allocates the lane worktree, runs `_enforce_claim_ancestry` (l.795) and calls the shared `status.start_implementation_status` (l.815). The code is identical in all three states (no diff in `git diff --stat` for `wp_lifecycle.py`).
8. `asyncio.create_task(_run_wp_task)`, then `execute_and_advance` (`loop.py` l.111):
   a. The prompt text is read from `prompt_path`. If its frontmatter lists subtasks, a block is prepended telling the agent to run `spec-kitty agent tasks mark-status <id> --status done --mission <m>` (`_inject_subtask_tracking` l.683-711). That command exists in all three states (`cli/commands/agent/tasks.py`).
   b. `append-history` notes "Starting implementation…". `execute_agent(invoker, prompt, workspace, role="implementation")` spawns the harness CLI with the prompt on stdin through a temp file and a timeout of 3,600 s (`executor.py::spawn_agent`, `execute_with_timeout`).
   c. On exit 0, `commit_lane_work` verifies the branch is the `lane_branch`, runs `git add -A` and commits "feat(WPxx): implementation by <agent>", and requires at least one commit since `output_base` (`executor.py` l.60-121).
   d. Failure: `classify_failure`, `should_retry` (up to `max_retries` = 2, with linear backoff), then a fallback to the next configured agent, else `transition --to blocked` (`loop.py` l.214-244).
   e. `transition --to for_review`. **Core:** `wp_lifecycle.py::transition` (l.1007), with the for_review commit gate (`_enforce_for_review_commit_gate`, l.976).
   f. `start-review --review-ref review-<wp>-cycle<n>-<hex>`, which must return `to_lane == "in_review"`. **Core** `start_review` calls `status.start_review_status` (l.913-922).
   g. Review: the **same `prompt_text`** goes to the reviewer with `role="review"` (`loop.py` l.296-304). Only the tool allowance differs (Claude: `Read,Glob,Grep,Bash`).
   h. **Verdict = exit code.** `is_success` is `exit_code == 0 and result.success` (`monitor.py` l.32-34). Success leads to `transition --to done --review-ref … --review-result-json {"reviewer":agent,"verdict":"approved","reference":ref} --evidence-json {...}` (`_transition_review_approved` l.578-612). **Core:** `InReviewState.guard_for` requires a ReviewResult; for `done` it needs `reviewer`, `verdict == "approved"` and `reference` (`rc9:status/wp_state.py` l.568-576, `_check_in_review_approval` l.710-721).
   i. Non-zero exit: feedback is the agent's errors or the last 500 characters of stdout (`monitor.py::extract_review_feedback`). Then `transition --to in_progress` with verdict `changes_requested`, re-implementation with the feedback appended, a commit, and `for_review` again. After `max_retries`, `transition --to blocked`.
9. The loop ends when every lane is in `{done, canceled, blocked}`. After 3 empty polls with nothing in flight it raises `DeadlockError`, which lists the stuck WPs (`loop.py` l.806-819). **Core's** `TERMINAL_LANES` is only `{"done","canceled"}` (`rc9:status_lanes.py` l.35).
10. `_print_completion_guidance` prints `spec-kitty merge --mission …` if every WP is `done`, and exits 1 otherwise.

## 4. The eight aspects: Orchestrator today, and Core

| Aspect | Orchestrator provides today [Observed] | Core provides, same aspect |
|---|---|---|
| a. Undertaking and execution representation | Unit: one Mission slug per run. It knows WP ids, lanes, dependencies (read from the host) and `last_actor`. Its own state: `RunState{run_id, mission_slug, policy, wp_executions}`. `WPExecution` holds retries, agents, log and last error, and stands in for an attempt record that lives only in the provider (`state.py`). It knows `lane_branch` and `workspace_path`, but not lanes as groupings, Mission Types, steps or Ops | Mission plus WP status event log with nine canonical lanes and a per-state FSM (`{rc9,main,lane-a}:status/wp_state.py`, no diff rc9→lane-a). "There is no attempt entity" ([Reused] Hidden Treasure CC-06, Core `b7b31eceeb`; consistent with what I read). Ops (`dispatch`) for ad hoc work ([Reused] M6 §4 row 4, not re-checked). `next` runs steps from the Mission Type (out of my scope; lane-a deletes about 4.8k lines under `runtime/next`, per the diffstat) |
| b. Delegation, scheduling, dispatch | Picks the implementer from the ordered list `implementation_agents` and the reviewer from `review_agents` (`config.py::AgentSelectionConfig`). Spawns the harness CLI with the WP prompt file text. Passes nothing else: no charter context, no profile, no action context | Claim and allocation (`start-implementation`), with the shared `start_implementation_status` ([Observed] `wp_lifecycle.py` l.815). Starting an executor "is not in core at all" ([Reused] M6 §1). I found no agent spawning in Core `src/` (grep for `dangerously-skip-permissions` and `create_subprocess_exec` matched only `lanes/auto_rebase.py`, a git call, and the banned-flag list). In Core's own interactive mode, agents run `spec-kitty next` or `implement` themselves |
| c. Dependencies, concurrency | No dependency logic of its own: it trusts `list-ready`. Concurrency: `asyncio.Semaphore(max_concurrent)` (default 4), one task per WP, orphan adoption, a "driven" quarantine set, and a stall detector (`scheduler.py`, `loop.py`) | The dependency graph and readiness (`list-ready`, advisory), plus the in-lock `dependency_ready` guard (authoritative) ([Observed] comment in `commands.py::list_ready`). Lane computation and worktree allocation (`lanes/`). The claim lock `STATUS_LOCK_HELD` ([Observed] ledger 1.13.0) |
| d. Progress observation and communication | Polls `list-ready` and `mission-state` every 2 s. Writes progress notes to the host by `append-history` (`InnerStateChanged` annotations). Logs to `.kittify/logs`. A Rich console for the person at the terminal. `status` prints the provider-local table. No events, notifications or push | Status event log, snapshot, `mission-state`; dashboard (the subtask `mark-status` guidance targets it); Op records. Events service records ([Interpretation]; not traced here) |
| e. Operator decisions and escalation | None by design. The only escalations are `blocked` transitions, the console message "WPs requiring attention", exit code 1, and `DeadlockError`. Policy `approval_mode="full_auto"` is constant. It never calls `next`, `open-decision` or `answer-decision` | Decision Moments (`open/resolve/defer/cancel-decision`, all states). `answer-decision` and `next --answer` exist at rc9 and main and are **withdrawn at lane-a** ([Observed] `git diff main lane-a -- commands.py` removes `("answer-decision", ...)`; `runtime_next.py` loses `--answer` and `--decision-id`). Human-in-charge by mechanism: protected branches, attestations, review independence ([Reused] M6 §11) |
| f. Recovery, cancellation, reconciliation | `resume` re-polls and adopts orphans. Orphaned reviews by the same actor are force-moved `in_review → for_review`. The crash-safe single-run lock. Timeout leads to terminate, then kill. **No cancellation of a running agent from outside** (Ctrl-C only). `abort` does not stop anything. No cleanup of worktrees | `transition --to planned` releases the runtime claim (`{main}:status/claim_release.py` docstring: "`move-task --to planned` and `orchestrator-api transition --to planned` both build their claim release from this module"). Doctor families, `implement_recover.py`, consolidation's CAS rollback door ([Reused] Unshackled F7, not re-checked) |
| g. Native agent harness integration | 11 invoker classes: claude-code, codex, copilot, gemini, qwen, opencode, kilocode, augment, cursor, pi, letta. Each builds an argv with that tool's autonomy flags (`--dangerously-skip-permissions`, `--full-auto`, `--yolo`); per-role tool allowlists only for claude, letta and pi. Relies on Core for guidance only through the WP prompt file. Ignores Core's `agents.selection` in `.kittify/config.yaml` | Tool surfaces, skills and session presence for many tools ([Reused] M6 §5.7: "Seventeen tools"). Core bans the autonomy flags in a declared policy: `BANNED_FLAGS = {"--full-auto","--yolo","--dangerously-bypass-approvals-and-sandbox","--dangerously-skip-permissions"}` ([Observed] `main:orchestrator_api/envelope.py` l.331-338) |
| h. Across repositories, environments, instruments | None. One repository root, one Mission, one host binary on PATH, one process per repository (the lock). No remote or cloud execution, no cross-repository dependency | Core is per-repository too. `delivery_profile.unavailable` lists `"remote_serving"`, `"cross_clone_provenance"`, `"leases"` and `"watch"` ([Observed] `rc9:orchestrator_api/commands.py::_delivery_profile`; the live rc9 output matched) |

## 5. The contract between them

### 5.1 Versions (re-checked first-hand)

| Item | rc9 | main | lane-a |
|---|---|---|---|
| `CONTRACT_VERSION` | `1.40.0` (`envelope.py` l.321; live output `1.40.0`) | `2.0.0` (l.325) | `2.0.0` (l.329) |
| What 2.0.0 means | n/a | "the `specify` verb's success `data` no longer carries `origin_binding`" (ADR 2026-12-17-1) | "ruling (c), 20 December 2026: … The `answer-decision` verb is withdrawn …; the `next` verb loses its `--answer` and `--decision-id` options". **The main entry is replaced, not appended** (`git diff main lane-a -- envelope.py`; likewise `docs/api/orchestrator-api.md` l.396) |
| `MIN_PROVIDER_VERSION` | `0.1.0` | `0.1.0` | `0.1.0` |
| Orchestrator floor | 1.3.0, a floor only | passes | passes |

[Observed] All three Core states pass the orchestrator's handshake. A major bump does not stop it, because the client checks only `host_ver < min_ver` (`host/client.py` l.193-201).

### 5.2 Every verb the Orchestrator defines, and its status per state

`commands.py` changed rc9→main in no verb (the diffstat shows only `envelope.py`). Main→lane-a removed only `answer-decision`. `wp_lifecycle.py` is identical in all three states.

| Verb (client method) | Called by the loop? | rc9 | main | lane-a | Shape check |
|---|---|---|---|---|---|
| `contract-version` | yes | ✓ | ✓ | ✓ | `api_version` and `min_supported_provider_version` are present. `delivery_profile` is extra and ignored by the client (pydantic defaults) |
| `mission-state --mission` | yes | ✓ | ✓ | ✓ | The client needs `wp_id`, `lane`, `dependencies`, `last_actor`. Field production not traced. Some e2e tests read these fields against a real host, but I did not run them |
| `list-ready --mission` | yes | ✓ | ✓ | ✓ | `wp_id`, `lane`, `dependencies_satisfied` are present ([Observed] `rc9:commands.py` l.588-594) |
| `resolve-workspace` | yes | ✓ | ✓ | ✓ | Added in 1.2.0 |
| `start-implementation --actor --policy` | yes | ✓ | ✓ | ✓ | Options match (`wp_lifecycle.py` l.689-693) |
| `start-review --actor --policy --review-ref` | yes | ✓ | ✓ | ✓ | Options match (l.878-883) |
| `transition` with `--note/--policy/--review-ref/--force/--evidence-json/--review-result-json/--[no-]subtasks-complete/--[no-]implementation-evidence-present` | yes | ✓ | ✓ | ✓ | Options exist (l.1007-1024). The loop never sends the two bool guard flags |
| `append-history --actor --note` | yes | ✓ | ✓ | ✓ | Since 1.39.0 it does not refuse an unplaced Mission (ledger) |
| `accept-mission` | **no** | ✓ (labelled experimental) | ✓ | ✓ | Unused |
| `merge-mission` | **no** | **absent** | absent | absent | Renamed `consolidate-mission` (`rc9:consolidation.py` l.1302: "renamed from ``merge-mission``"). That verb is gated behind `SPEC_KITTY_ORCHESTRATOR_EXPERIMENTAL` (`experimental.py::_GATED`). Stale, but in dead code |
| `answer-decision` | **no** | ✓ | ✓ | **withdrawn** | Not used by the orchestrator, so the withdrawal does not touch it |
| CLI guidance `spec-kitty merge --mission` | printed to the user | **no such command** (`spec-kitty merge --help`: "No such command 'merge'") | not registered (`cli/commands/__init__.py` has `consolidate`, no `merge`) | same | **The live stale instruction.** It should name `spec-kitty consolidate` |

### 5.3 The coverage notes, re-checked

| Note | Verdict | Evidence |
|---|---|---|
| README states "contract ≥ 1.3.0" against Core 2.0.0 | **True as text, and not a refusal.** The floor passes against 1.40.0 and 2.0.0. The risk is the opposite one: nothing stops a provider written for 1.x running against a different 2.0.0 | §5.1 |
| "RC9 refuses it" | **True, but it is about governing the repository, not about the API.** The source is "RC9 refuses repositories last upgraded by an older line: … spec-kitty-orchestrator at 2.0.1" (Wayfinder `operation-front-door-2026-12/evidence/source-custodian-lab-handover.md` l.153), and `.kittify/metadata.yaml` reads `version: 2.0.1`. At runtime, RC9 answers the orchestrator's handshake | §1, live output. A related runtime gate: RC9 classes the mutating orchestrator-api verbs UNSAFE "under a schema mismatch or the upgrade floor" (`rc9:compat/safety_modes.py` l.118-160), so a *target* project not at RC9's schema would refuse them ([Observed] classification; the gate's effect not traced) |
| `merge-mission` call is stale | **True, but the call is dead code.** The live stale thing is the printed `spec-kitty merge` | §5.2 |
| Saving Grace withdraws `answer-decision` | **True at lane-a** (`commands.py`, `envelope.py`, `runtime_next.py`, `docs/api/orchestrator-api.md` l.1044). Planning spec: "WP05 T048 retires … `orchestrator-api answer-decision` … The orchestrator-api contract takes a major version bump" (`origin/planning:kitty-specs/core-consumes-only-01MA3P9W/spec.md` l.381) | §5.2 |

### 5.4 Can the Orchestrator work against each state? (as far as reading shows)

- **The protocol can run in all three states.** [Interpretation] The handshake passes, every verb the loop uses exists with the options it passes, and the WP verbs and the FSM are byte-identical across rc9, main and lane-a.
- **A run can reach "all done", but not a landed Mission, through the Orchestrator.** [Interpretation] It never accepts or consolidates, and its instruction for doing so names a command that does not exist.
- **Accept and consolidate would probably refuse an orchestrator-driven Mission.** [Hypothesis, supported, not run] Two independent reasons:
  - (i) Every call carries one actor (`--actor spec-kitty-orchestrator` by default), so the implementer and reviewer identities are equal. Core requires the approver to be "provably independent of every implementer identity" (`rc9:status/review_roles.py::independent_of_implementers` l.427-433, used by `consolidation/preflight.py::_independent_reviewer_confirmed` l.656-677), with refusal `REVIEW_NOT_INDEPENDENT` (ledger 1.21.0).
  - (ii) The reviewer is looked up as the actor on the latest transition into `approved` (`_latest_actor_for_transition(feature_dir, wp_id, "approved")`). The orchestrator goes `in_review → done` and never through `approved`, so that lookup would return `None`, which counts as not independent.
  - Against this: I did not trace whether `done` from `in_review` is projected as an approval anywhere else.
- **lane-a: no blocker found in the verbs.** It is unknown whether lane-a's governance removal (for example `059b20c3` "create refuses an unsupplied Mission Type") stops `mission-state` or `list-ready` in a project with no Charter supplying the type. Not established.

## 6. Overlap with Core

| Capability | Orchestrator | Core | Authority for the decision | Can they disagree? |
|---|---|---|---|---|
| Which WP is next | `select_schedulable_wp_ids`: list-ready order, then orphans in resumable lanes | `list-ready` (advisory), `next`'s `preview_claimable_wp` (`runtime/next/discovery.py` l.199, all states), and the in-lock `dependency_ready` | Core's in-lock guard ([Observed] comment in `list_ready`) | Yes, in ordering and orphan adoption. Core refuses a bad claim, so the result is a refusal, not corruption. [Interpretation] |
| Claim and workspace | Calls `start-implementation`. Creates a detached worktree if the path is missing (`executor.ensure_working_dir`) | `_start_implementation`, which shares `start_implementation_status` with the CLI path | Core | The provider-side `git worktree add --detach … HEAD` is a second allocator for "older hosts" and lies outside Core's lane model. [Interpretation] For a lane WP, `commit_lane_work` then refuses a detached HEAD |
| Starting the implementer | Spawns the harness CLI with autonomy flags | None in Core. Agents self-drive through `next` or `implement` | The Orchestrator alone | No overlap in mechanism. The policy overlaps: Core's banned list against the provider's argv (§7) |
| Committing work | `git add -A; git commit` in the lane worktree | Core's safe-commit machinery for bookkeeping; the agent commits its own code in Core's interactive flow | No one: an `add -A` decided by the provider | Yes. The provider's commit is not scoped to `owned_files`, and Core's evidence axis later judges the owned-file change (ledger 1.21.0, 1.23.0). [Interpretation] |
| Review loop | Same prompt; verdict = exit code; feedback = stdout tail; retry limit; `blocked` | `start-review` and `in_review` guards (ReviewResult required). Independence checked at accept and consolidate. Review skills | Core checks the shape of the verdict. **The Orchestrator decides the verdict**, from an exit code | Yes. Core cannot see that "approved" is an exit status, and records it as a review (`review_result.reviewer = agent id`) |
| Rework | `in_review → in_progress`, then re-run with the feedback appended | `move-task`, `implement --incorporate`, review-cycle doctor | Core for legality, provider for the decision to rework | Low. The provider's decision lies within Core's legal edges |
| Recovery of orphans | Adopts `claimed/in_progress/for_review`; forces `in_review → for_review` when `last_actor` matches | Claim release, doctor families, `implement_recover` | Core for legality; the provider decides takeover with `--force` | Yes. Ownership is the actor string: two orchestrators with the same `--actor` in different clones would each "recover" the other's reviews. The lock is per repository directory only. [Hypothesis] |
| Terminality | `blocked` counts as terminal | `TERMINAL_LANES = {done, canceled}`; `blocked → in_progress` is allowed | Core | Yes, in meaning. The provider's "complete" can leave Core-open WPs. [Observed] both sides; that this matters is [Interpretation] |
| Landing ("second landing executor") | Not called (dead `merge_mission`) | `orchestrator-api consolidate-mission`: "merges lanes with no claim and no gate behind it (and no rollback)" (`{rc9,main,lane-a}:orchestrator_api/consolidation.py` l.692); no `acquire_merge_lock` (0 matches in all three); experimental opt-in. And `spec-kitty consolidate` | The CLI `consolidate` is the supported route (`experimental.py` docstring) | The second executor is **Core's**, not the Orchestrator's. Its only known consumer, this repository, never calls it. [Observed] |

## 7. Policy and guidance: what the Orchestrator declares, and what it does

- The policy the orchestrator declares is false on its face. [Observed] It sends `dangerous_flags=[]` and `network_mode="none"` (`cli/main.py` l.37-46) while launching `--dangerously-skip-permissions` or `--yolo` (§2.2). Nothing enforces `network_mode`. `agent_family` is "claude" even when gemini runs.
- Core cannot detect this. Core rejects a *declared* banned flag (`envelope.py` l.462-466) and records the policy. "The policy object is a declaration by the caller. It is recorded, not verified." ([Reused] Hidden Treasure CC-10, Core `b7b31eceeb`; re-checked: the same validation exists at main.) [Interpretation] So the audit trail Core keeps for orchestrator runs says "no dangerous flags" for runs that used them.
- Guidance. [Observed] The agent receives only the WP prompt file. There is no charter context, profile or action guidance, and the reviewer gets the implementer's prompt. [Interpretation] Anything governance-related reaches the agent only if Core wrote it into the prompt file, or the harness's own project files (AGENTS.md, skills) supply it.

## 8. Earlier investigations and Wayfinder records: what still holds

| Source (revision read) | Claim | Status at the pins |
|---|---|---|
| M6, 2026-11-28, Core head of that day | "`spec-kitty-orchestrator` calls `merge-mission`; core registers `consolidate-mission` and no alias" | **Holds as text, overstated as impact.** The loop never calls it. The live drift is `spec-kitty merge` (§5.2) |
| M6 | "(4.1k lines, 12 tool adapters, last commit 2026-10-23)" | Lines hold (4,125). **There are 11 adapters now.** I cannot check the earlier count (depth-1 clone). Last commit 2026-12-18 (release packaging) |
| M6 §5.5 | API "re-implements the claim … sharing only the status core" | **Partly superseded.** The status-level claim is shared (`start_implementation_status`). Pre-flight, ancestry and allocation remain API-side (`_enforce_claim_ancestry`). This agrees with [Reused] CC-06 ("contradicts the 2026-11-28 assessment's 'claiming: 2 places'") |
| M6 §1, §7 | Executor supervision "is not in core at all"; keep the orchestrator "outside core" | Holds (§4 b, g) |
| M6 §11 R8 | "stopping a running agent (absent)" | Holds for Core, and holds for the Orchestrator too (no external stop; `abort` is a no-op) |
| Unshackled Kitty §F6 (`0c5f0de8`, Core `dfb06b81`) | The second executor has no claim, gate, rollback or merge lock, and is opt-in | **Re-checked, holds in all three states** (l.692, no `acquire_merge_lock`, `experimental.py`). Its framing as an executor "behind the orchestrator API" is right. It belongs to Core, and the external Orchestrator does not use it |
| Hidden Treasure CC-10 (Core `b7b31eceeb`) | 27 verbs; `CONTRACT_VERSION` 1.35.0; "four minor versions in 13 days" | The verb count holds: rc9 and main register 27 (3 decorated plus 24 in `_COMMAND_TABLE`); lane-a registers 26. The version is superseded: 1.40.0 at rc9 and 2.0.0 at main. The drift rate continued |
| Forward Bearings (`docs/research/operation-forward-bearings-2026-12/`, Wayfinder working tree) | "findings concerning Orchestrator" (the commission's phrase) | **None there.** `grep -i orchestrat` gives 0 matches in README, consolidated and charter-addendum. Hidden Treasure carries the orchestrator-API findings |
| Clean Sweep O1 | The only workflow is `publish-pypi.yml` on Blacksmith | **Superseded.** It is now `release.yml` on `ubuntu-24.04`. "No CI at all (no test workflow)" still holds |

## 9. Against Wayfinder's intended architecture [Interpretation unless marked]

**Direction quoted.** [Direction]
- Responsibilities: *Coordinating work* decides "What work there is; who is asked; what may continue; takeover; what follows each ending; to incorporate". *Performing work* "Carries out attempts". *Providing places to work*. *Awareness and presentation* "Decides … Nothing" (`logical-architecture.md` §The responsibilities). **Candidate.**
- "What a performer reports is evidence. It is never authority to move on" (`operational-coordination.md`, Responsibilities, Candidate wording). "A performer's report with a disposition" must not be fused (`logical-architecture.md` §Carried together, Candidate, citing INV-09).
- ADR-0009, **Accepted** 2026-12-18: realisations "without presupposing compulsory mediation by a dedicated orchestration service"; Option A "Build an orchestration service" was "Not chosen".
- Transition authority (**Decided**): operational coordination "Execute[s] undertakings and determine[s] transition legality"; "State names are open identifiers rather than a mandatory global lane enum".

| Wayfinder responsibility | Carried by the Orchestrator's code? | Notes |
|---|---|---|
| Coordinating work: who is asked | **Yes**: agent selection, fallback, reassignment after failure | A fixed ordered list; no authority check |
| Coordinating work: what follows each ending | **Yes**: retry, fallback, rework, `blocked` | Decided by the provider, then submitted to Core for legality |
| Coordinating work: takeover | **Yes**: orphan adoption and forced review recovery | By actor-string match |
| Coordinating work: deciding legality | **No.** It defers to Core, whose WP FSM is hard-coded nine-lane | So the Orchestrator does not fix Wayfinder's "open identifiers" problem; it inherits Core's lanes and hard-codes them again (`RESUMABLE_LANES`, `terminal_lanes`, `"in_review"`) |
| Coordinating work: incorporate | No (it stops before landing) | |
| Performing work | **Yes, in part.** It is the harness launcher, and it **commits the output itself** (`git add -A`) | The commit is a performing act carried by the coordinator |
| Providing places to work | Marginal: a fallback `git worktree add`. Core allocates normally | |
| Delivering guidance to the performer | Thin: the prompt file plus the subtask block. No harness adaptation beyond argv | Wayfinder D3 puts native delivery elsewhere |
| Awareness and presentation | A console table, logs, `append-history` notes | |
| Answering for the Undertaking or fulfilment | No | It does not accept, which is consistent |

**Decisions it takes that Wayfinder gives to someone else.**
1. **Review disposition from an exit code.** The performer's process status becomes the "approved" verdict, which fuses a performer's report with a disposition (Wayfinder INV-09, as quoted above). The reviewer identity recorded is the agent id, under the same actor as the implementer. That conflicts with "independence is relational to work and evidence" (Living Blueprint §5, the UCap-27 line).
2. **Autonomy level of the performer.** It is fixed in code (`--yolo` and the like), declared otherwise to Core, and taken by no one entitled through *Establishing who may decide*.
3. **"Complete"** includes `blocked`. This coordinator's ending is not Core's terminality, which also bears on "Keep ending and fulfilment apart".

**Already carried without an orchestration service** (Living Blueprint §3 table, [Observed] l.140-147, labelled there mostly [Relayed]):

| Aspect | Cloud Kitty arrangement (Living Blueprint) | Orchestrator equivalent |
|---|---|---|
| Decomposition and delegation | Root Dispatcher's `create_session` with a written brief | `start-implementation` + spawn |
| Concurrent work | One session per objective; a claim comment before landing | Semaphore + Core claim |
| Progress monitoring | `ReadNotifications`, `send_message`, reports checked against GitHub | 2 s polling + console |
| Dependencies and sequencing | Dispatcher judgement, landing queues ("Relayed; no record shows it") | `list-ready` |
| Operator decisions | Questions in the session; Markdown handovers | None (`full_auto`) |
| Review, integration, landing | Profile-loaded review squads; Landers rebase-merging | Exit-code review; no landing |

[Interpretation] The agent-session arrangement carries every row the Orchestrator carries, plus operator decisions and landing, which it does not. The Orchestrator's distinctive value is unattended, deterministic, parallel batch execution of WPs inside one repository. Living Blueprint §7 lists only rule-like operations as candidates for a durable realisation (wait for checks, claim before landing, status verification). The Orchestrator automates none of them; it automates decomposition-free dispatch and an exit-code review.

## 10. Verdict, with evidence on both sides (no recommendation to build)

**A usable foundation for higher-level coordination?** [Interpretation]
- *For:*
  - (1) The host/provider split is clean and enforced: subprocess only, no imports, one JSON envelope, typed errors (`host/client.py`). It shows that coordination can live outside Core and talk to an operational API, which is consistent with ADR-0009 and with "no compulsory central orchestrator" (Saving Grace spec l.371, relaying the Architect's 19 December disposition).
  - (2) The provider-local state is honestly scoped ("Lane/status fields are NEVER stored here", `state.py` l.6), so Core stays authoritative.
  - (3) Some small, generic, tested mechanisms: the crash-safe run lock, the stdin-via-file spawn that fixes a concurrency race (`executor.py::spawn_agent` docstring), timeout with terminate-then-kill, failure classification, the stall report.
  - (4) A harness launcher table for 11 CLIs.
- *Against:*
  - (1) Its unit is hard-wired to one software-dev Mission's WP loop. It hard-codes lane names and the implement→review→done shape, so it cannot express a research Op, a release operation or a multi-repository project without being rewritten.
  - (2) No operator decision path, no cross-repository reach, no recursion. One process per repository.
  - (3) Its review semantics (exit code = approval, same prompt, single actor) contradict both Core's independence guard and Wayfinder's evidence/authority separation.
  - (4) Its policy declaration is false.
  - (5) It runs no CI tests, and its README misdescribes its configuration format, acceptance and abort.

**Tied to the incumbent software-development Mission flow.** [Observed] All of `loop.py`, `scheduler.RESUMABLE_LANES`, the `terminal_lanes` set, `_transition_review_*`, the subtask `mark-status` block, `commit_lane_work` (lane branches) and the HostClient verb set (WP lanes, Missions, lanes).

**Stale.** [Observed] `merge_mission` and its fixture; the printed `spec-kitty merge`; the README's YAML config, step 6 "Accept", `abort` semantics, lane path, fixture count and upstream link (`Priivacy-ai/spec-kitty`); `orchestrator_version="0.1.3"` hard-coded in the policy; the e2e assertion that the host is `1.3.0` (`test_contract_smoke.py` l.41), which would fail against any pinned Core if run; unused `workspaces.py` and `detect_installed_agents`; `.kittify` at 2.0.1 (RC9 refuses to govern the repository).

**Domain responsibility, separated from its realisation.** [Interpretation] The responsibilities the code exercises are *coordinating work* (who is asked, what follows an ending, takeover) and part of *performing* (launching and committing). Their present arrangement is a foreground CLI process on one workstation, holding a macOS idle-sleep assertion, in one repository. Nothing in the code requires that arrangement to be a service. Nothing shows that these responsibilities need it to be one: the Cloud Kitty sessions carry the same rows without it (Living Blueprint §3).

## 11. What differs between rc9, main and lane-a (for this topic)

| Item | rc9 → main | main → lane-a |
|---|---|---|
| `CONTRACT_VERSION` | 1.40.0 → 2.0.0 (`origin_binding` removal) | Stays 2.0.0, but the ledger entry is **rewritten** to ruling (c); main's 2.0.0 entry disappears from `envelope.py` and `docs/api/orchestrator-api.md` |
| Verbs | unchanged (27) | `answer-decision` withdrawn (26); `next` loses `--answer` and `--decision-id` |
| `wp_lifecycle.py`, `consolidation.py`, `experimental.py`, `status/wp_state.py` | no diff | no diff |
| `runtime/next/` | small | about 4.8k lines deleted (`git diff --stat`: 24 files, 280+/4,816-) |
| Effect on the Orchestrator | none found | none found in the verbs it calls; the effect of governance removal on its target projects not established |

## 12. Where my lens does not apply / what I could not establish

- I ran no tests and drove no orchestration, against any state. All compatibility statements come from reading. The `REVIEW_NOT_INDEPENDENT` outcome (§5.4) is a hypothesis.
- I did not trace the fields `mission-state` produces (`dependencies`, `last_actor`), nor whether `in_review → done` is projected as an approval anywhere.
- The depth-1 clone has no history. I cannot say when `merge-mission` stopped being called, or whether there were 12 adapters on 2026-10-23.
- I cannot tell whether lane-a's 2.0.0 rewrite is a rebase artefact or intended. The shallow repository has no merge-base. Whether it conflicts at merge is a [Hypothesis].
- Core's own orchestration (`next`, `dispatch`, Ops) is covered here only where it overlaps. Other delegates own Core's execution model.
- I did not read Unshackled Kitty's other five files beyond grep, nor M6's evidence CSV.
- My judgement of fitness for "higher-level coordination" is a researcher's reading. It is not an architectural decision.

## 13. Findings on reused investigations and records (squad form)

- [MEDIUM] `main:docs/reports/architecture-recovery-assessment/2026-11-28/mechanisms/M6.md::"calls \`merge-mission\`"` - The drift it names is in dead code. The user-facing drift is the printed `spec-kitty merge --mission` (absent in rc9, main and lane-a), so the record understates the live breakage and overstates the API one. - Cite `cli/main.py::_print_completion_guidance` alongside it.
- [MEDIUM] `coverage-wayfinder.md::"RC9 refuses the repository"` and `coverage-core.md::"README's contract floor … look stale"` - Both can be read as "RC9 refuses the Orchestrator at runtime". RC9 refuses to *govern* the repository (`.kittify` 2.0.1). At runtime the handshake passes in all three states, and the risk is the missing major-version ceiling. - Qualify both wherever Clockwork reuses them.
- [MEDIUM] `main:M6.md::"re-implements the claim"` - Superseded at the pins: the status-level claim is shared (`start_implementation_status`); only pre-flight and allocation differ. - Reuse only with CC-06's correction.
- [MEDIUM] Hidden Treasure `existing-capabilities-core.md::CC-10 "recorded, not verified"` - Holds. The pinned Orchestrator adds evidence that the recorded declaration is false (`dangerous_flags=[]` with `--dangerously-skip-permissions` and `--yolo` in argv). - Add to CC-10 when reused.
- [HIGH] `lane-a:src/specify_cli/orchestrator_api/envelope.py::"2.0.0 (ruling (c)"` and `lane-a:docs/api/orchestrator-api.md::"\`2.0.0\` — ruling (c)"` - Main's 2.0.0 ledger entry (the `origin_binding` removal) is replaced rather than followed by a new entry, so two different breaking changes share one version, and lane-a's ledger loses one. - Flag to Saving Grace's reviewers (record only; this delegate changes nothing).
- [MEDIUM] `orchestrator:README.md::"Optional YAML config at \`.kittify/orchestrator.yaml\`"`, `::"6. Accept the mission"`, `::"Records the run as aborted"`, `::"13 canonical JSON fixtures … Both the host and provider test suites"` - Each is contradicted by the code (TOML; no accept; no record; 14 fixtures; no host use found). - Do not reuse the README as a capability description without this correction.
- [LOW] `orchestrator:SECURITY-POSITION.md::"Last updated: 2026-02-18"` - Its boundary statements describe Core, not the provider's own flags. The provider sets the autonomy flags it says Core does not. - Read it as Core's position, not the Orchestrator's.
- [LOW] Commission §1 "Forward Bearings, including the findings concerning Orchestrator" - The Wayfinder Forward Bearings records contain no orchestrator findings (0 grep hits). The findings in question are in Hidden Treasure, Unshackled Kitty and M6. - Point to those sources in the deliverable.
- [LOW] Clean Sweep `inventory.md::O1` - Superseded: `publish-pypi.yml` has been replaced by `release.yml` on stock runners. The "no test workflow" part still holds. - Update when reused.

Verdict: the Orchestrator is a small, well-bounded client that proves coordination can sit outside Core behind an operational API. Its domain content is the incumbent software-dev WP loop with exit-code review. It is partly stale, and it is not a foundation for scale-independent coordination without being replaced in substance.
