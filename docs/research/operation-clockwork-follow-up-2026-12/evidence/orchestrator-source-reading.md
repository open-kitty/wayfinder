---
okf_version: "0.2"
title: "Clockwork follow-up, evidence: the Orchestrator repository"
description: "A delegate's reading of open-kitty/spec-kitty-orchestrator at 55df93b1 and of Core's orchestrator-api at fc3e5231. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, clockwork, orchestrator, core, coordination]
related:
  - research/operation-clockwork-follow-up-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Clockwork follow-up research session: the Orchestrator lens (a general-purpose delegate; source reading only, nothing executed), 22 December 2026. Its text is unchanged
> unless this note says otherwise; the front matter and this note are added. The delegate was
> started by the session's lead with a written brief. It shares the lead's harness, model
> family and brief, not its context or conclusions. It is not independent corroboration,
> and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/948274972839/scratchpad/` are the research session's
> scratch space, which no longer exists. What was kept from it is under
> [probes](../probes/README.txt): `trials/wp/` as `probes/journeys-work-packages/`,
> `trials/nw/` as `probes/journeys-without-work-packages/`, `trials/lead/` as
> `probes/lead/`, `trials/composition/` as `probes/composition/`, `phase2/l3-probes/` as
> `probes/events/`, `phase2/census/` as `probes/census/`; transcripts and outputs are in
> an archive there. The `recovery/` digests of existing Wayfinder pages were not kept:
> the pages themselves are the record. Paths that begin `/home/user/` are the session's
> read-only checkouts of the repositories, at the revisions each record names.

# C — The external Orchestrator and the Core side it talks to (implementation archaeology)

*Read-only archaeology, 22 December 2026. Evidence and classification, not architecture and not a
decision. Nothing in either repository was modified; no package was installed; no orchestration was
run by this pass.*

## 0. Scope, pins, method

| What | Repository | Commit | Notes |
|---|---|---|---|
| Orchestrator, working tree | `open-kitty/spec-kitty-orchestrator` | `55df93b12bb8afea93ad1729681b8646685915eb` (author date 2026-12-17) | `pyproject.toml:7` says 0.1.3. History deepened to full depth (28 commits) with the permitted `git fetch --depth=300 origin main`. |
| Orchestrator, last *tagged* release | same | `6153c40` = tag `v0.1.2` (2026-05-29) | Read only for four greps (section 8). |
| Core | `open-kitty/spec-kitty` | `fc3e52318e202c16074e7ad3d464f53d13a21107` (2026-12-22), `pyproject.toml:3` = 4.0.0rc10 | 400-commit window used for `git log -- <path>`. |
| Core, Saving Grace landing | same | `e7ad884e81fc68688d7131fc9a81c4669f154c2f` (2026-12-21) | Used only as the diff base. |
| Instrument on PATH | `/usr/local/bin/spec-kitty` → `/opt/spec-kitty-cli` | 4.0.0rc9 | Only `--help` was invoked. |

Path prefixes below: **`orch:`** = `src/spec_kitty_orchestrator/` at `55df93b`; **`otest:`** =
`tests/` at `55df93b`; **`core:`** = `src/specify_cli/` at `fc3e5231`; **`ctest:`** = `tests/` at
`fc3e5231`.

**Labels.** **[Read]** = read at source at the pinned commit by this pass. **[Observed]** = a
read-only command or HTTP GET run by this pass (git, grep, `git ls-remote`, the PyPI JSON API, the
release index, `spec-kitty --help`). **[Prior-run]** = executed by the Crossroads research on
2026-12-21 against RC9 and/or `e7ad884e` (B1), not re-executed here. **[Inference]** = a consequence
derived from code that was read but not executed. Every classification marked *(source reading
only)* rests on [Read]/[Inference] and has not been demonstrated by execution.

**What this pass did not do.** It ran no orchestrator code and no Core code other than `--help`. The
orchestrator's unit tests could not be run without installs: the system Python 3.13 lacks `typer`,
`rich`, `filelock`, `pytest-asyncio`, `pytest-mock`; the instrument's interpreter
(`/opt/spec-kitty-cli/bin/python`) lacks `filelock` and `pytest` **[Observed]**. Per the brief, the
tests were therefore read, not run.

---

## 1. Prior findings: what they examined, and what is new here

### 1.1 What the prior pages examined

| Page | Orchestrator commit | Core commits | Read the Orchestrator's own source? | Ran it? |
|---|---|---|---|---|
| `wayfinder:docs/research/operation-crossroads-2026-12/orchestration.md` | `55df93b` (0.1.3), "one commit in the clone" | RC9 `5876f31f` (run); pre-remediation `main` `eacde182` (read); Saving Grace branch `47def1b9` (read, historical); B1 `e7ad884e` (read and run, build reports 4.0.0rc10) | **Yes** (a delegate, profile `researcher-robbie`; file-by-file table, a ten-step trace of `loop.py`) | **Yes**: unit+conformance `pytest -m "not e2e"` 139 passed; deterministic e2e 9/10 on RC9 and on B1; a landing probe (`accept --lenient` → `REVIEW_NOT_INDEPENDENT`); identity/edge controls; a restart probe |
| `…/evidence/orchestration.md` | same | same; also Open Packs `d62f6a7`, Wayfinder `d01c443` | Yes (it is the delegate's record as returned, with two self-corrections) | Yes (same runs) |
| `…/probes/orchestrator/` | same | RC9 and B1 | n/a — `probe.py`, `probe-orphan.py`, eight control transcripts, `accept-probe.txt`, one `status.events.jsonl` | Yes |
| `wayfinder:docs/research/operation-clockwork-2026-12/external-systems.md` | **not examined** | Core `0a610f50` for "one check of its tree" only | **No.** The page covers Kestra (`kestra-io/docs` `78519d72`, engine `cdbbec35`), Garrison (`6f21ab1b`), Muster (`06df647a`), Studio (`485ba73b`). The only "orchestrator" hit is Garrison's self-description (l.235). Clockwork's reading of *our* Orchestrator is on its `implementation-archaeology.md`, not on this page | **No**: "Nothing was installed, built, run or integrated" |

Neither prior page examined Core at `fc3e5231`, the Orchestrator's git history, its tags, or what is
actually published.

### 1.2 Prior findings re-verified at `fc3e5231` by reading (no change)

- The eight verbs the Orchestrator uses exist with the same option names (`core:orchestrator_api/commands.py:411,474,540,609-613`). **[Read]**
- `core:orchestrator_api/` is **byte-identical** between `e7ad884e` and `fc3e5231` (`git diff e7ad884e fc3e5231 -- src/specify_cli/orchestrator_api` is empty; 6,230 lines in both). **[Observed]**
- The independence and state-machine files are unchanged since B1: `consolidation/preflight.py`, `consolidation/wp_evidence.py`, `status/review_roles.py`, `status/actor.py`, `status/review_result_parse.py`, `status/wp_state.py`, `core/dependency_graph.py` (empty `git diff --stat`). **[Observed]**
- `last_actor` is read once (`core:orchestrator_api/commands.py:519`) and written nowhere in `src/specify_cli` (single grep hit). The restart recovery that matches on it (`orch:loop.py:733-737`) therefore cannot fire. **[Read]**; stall **[Prior-run]** on RC9 and B1.
- `_enters_lane` counts an unforced `in_review → done` as entering `approved` (`core:consolidation/preflight.py:625-634`); `_independent_reviewer_confirmed` compares recorded identities (`:656-677`). **[Read]**
- `merge-mission` is registered nowhere (`core:orchestrator_api/commands.py:608-632`; `core:core/upstream_contract.json` `orchestrator_api.allowed_commands`, 26 entries); there is no top-level `spec-kitty merge` (`core:cli/commands/__init__.py:275` registers `consolidate`; RC9 `--help` lists `accept`, `consolidate`, no `merge`). **[Read]**, **[Observed]**

### 1.3 What is new in this pass

| # | New finding | Section |
|---|---|---|
| N1 | **0.1.3 has never been released.** Remote tags are `v0.1.0`, `v0.1.1`, `v0.1.2` only; PyPI serves 0.1.0–0.1.2; the README and the last commit message both say "0.1.3 and earlier remain on PyPI" | 8.1 |
| N2 | The last released version (0.1.2) is a materially different program: contract floor 1.0.0 and `force=True` on its lane moves | 8.1 |
| N3 | Core's docs were corrected after B1 (`d44b1099`): the wrong second cause of `REVIEW_NOT_INDEPENDENT` is gone and `merge-mission` is replaced by `consolidate-mission`. The docs still send readers to PyPI, where the version they name (0.1.3) does not exist | 4.6, 8.1 |
| N4 | **Lane-vocabulary mismatch on `done`.** Core defines `done` as "merged/integrated into the mission target branch … emitted only by the whole-mission merge" and `approved` as "review passed, merge pending"; the Orchestrator writes `done` at review approval, before any merge, and prints that the lanes are "NOT yet merged" | 4.5 (M9) |
| N5 | The Orchestrator has no notion of the `approved` lane: a WP approved by any other actor is neither terminal nor resumable, so the run ends "stalled", and completion guidance requires every WP to be literally `done` | 4.5 (M10) |
| N6 | Error handling gaps: 9 of Core's 78 registered error codes are mapped; unmapped codes surface as base `HostError`, which several call sites do not catch; a host error in the polling loop escapes the CLI's `except` arms; WP-task exceptions are probably never logged | 3.6 |
| N7 | A probable non-terminating poll on `resume` when a WP's implementer list is exhausted in the saved run state | 3.6 |
| N8 | Declared-but-inert machinery: `FallbackStrategy`, `should_fallback`, `RETRY_DELAY_SECONDS`, timing fields, `restart_count`, `workspaces.py`, `detect_installed_agents`, reviewer fallback, `accept_mission`/`merge_mission` | 7.3 |
| N9 | Core always re-infers `subtasks_complete` on an unforced `in_progress → for_review`, so the client's `--subtasks-complete` flag is not authoritative; the Orchestrator's regex roster parser duplicates Core's `authored_subtask_roster` | 4.2, 4.5 (M13) |
| N10 | Seven README statements contradicted by the code or by the Core tree | 7.4 |
| N11 | Version negotiation detail on both sides, incl. a `ValueError` path for a non-numeric version and three unused Core affordances (`--provider-version`, `--require-capability`, `delivery_profile`) | 2.5 |
| N12 | Trial hazard: a real `claude` CLI is on PATH in this sandbox (`/opt/node22/bin/claude`); the Orchestrator's default agent launches it with `--dangerously-skip-permissions` unless a fake shadows it | 8.3 |
| N13 | Core between B1 and `fc3e5231`: 89 commits, none in `orchestrator_api/`; the only change on the claim path is the window-open stamp of #8392 (`status/transition_pipeline.py`, `status/work_package_lifecycle.py`, `status/lane_head.py`) | 4.3, 6.3 |

---

## 2. What the Orchestrator is

### 2.1 Language, packaging, version

- Python ≥ 3.10, hatchling wheel of one package (`pyproject.toml:1-3,5-10,29-30`). Version string `0.1.3` in three places: `pyproject.toml:7`, `orch:__init__.py:7`, and the constant policy `orch:cli/main.py:39`. **[Read]**
- Runtime dependencies: `filelock>=3.13`, `typer>=0.9`, `rich>=13`, `pydantic>=2.0` (`pyproject.toml:12-17`). `tomli` is needed on Python 3.10 to read the config file but is not declared (`orch:config.py:139-147`). **[Read]**
- Size: 29 source files, 4,125 lines; 18 test modules, 14 JSON fixtures (same counts as the prior record; `wc -l`). **[Observed]**
- One workflow, `.github/workflows/release.yml` (85 lines): builds on `release: published`, checks the built version equals the release tag (l.44-55), uploads wheel, sdist and `SHA256SUMS` to the GitHub Release (l.84-85). **It runs no tests**; there is no test workflow. **[Read]**
- The repository carries a `.kittify/` stamped by spec-kitty 2.0.1 (`.kittify/metadata.yaml`), including old in-tree mission definitions under `.kittify/missions/{software-dev,research,documentation}/`. Nothing in `src/` reads them. **[Read]**

### 2.2 Entry points

`spec-kitty-orchestrator = spec_kitty_orchestrator.cli.main:app` (`pyproject.toml:26-27`), a Typer app
with four commands (`orch:cli/main.py`):

| Command | Symbol, lines | What it does |
|---|---|---|
| `orchestrate --mission <slug> [--impl-agent] [--review-agent] [--max-concurrent 4] [--actor spec-kitty-orchestrator] [--repo-root] [--dry-run] [--no-caffeinate]` | `orchestrate`, `:98-190` | Loads config, validates the constant policy, handshakes, takes the repository lock, creates run state, runs the loop, prints guidance |
| `status [--repo-root]` | `status`, `:193-220` | Prints the saved run-state table. Reads no host state |
| `resume [--actor] [--repo-root] [--no-caffeinate]` | `resume`, `:223-276` | Reloads run state (mission and policy from the file, `:244`), **does not handshake**, takes the lock, runs the same loop |
| `abort [--cleanup-worktrees] [--repo-root]` | `abort`, `:279-297` | Deletes the state file or prints a message. Signals no process, records nothing in Core, removes no worktree (the flag name notwithstanding) |

`--dry-run` (`:153-158`) stops after the handshake and prints the agent lists. It does not check that
the mission exists, that any agent binary is installed, or that the policy would be accepted.

### 2.3 Dependency on Core: subprocess only

- Every Core interaction is `subprocess.run([bin, "orchestrator-api", …], cwd=repo_root, env=…SPECIFY_REPO_ROOT…)` in one method, `HostClient._call` (`orch:host/client.py:120-179`). It requires non-empty stdout that parses as JSON into the seven-key envelope (`orch:host/models.py:14-23`) and raises on `success=false` (`client.py:173-177`). The exit code is ignored. **[Read]**
- **No import of Core.** No `specify_cli` or `spec_kitty_events` string occurs in `src/` (grep); `otest:conformance/test_contract.py:540-580` (`TestBoundaryCheck`) asserts it by AST. **[Read]**
- **It does not read Core's event log or status files.** `status.events.jsonl` and `kitty-specs` appear in no source file. (The *test harness* reads `status.events.jsonl` directly: `otest:e2e/harness.py:324-341`.) **[Read]**
- **Exceptions to "all state changes go through HostClient"** (`orch:__init__.py:3-4`), all **[Read]**:
  1. It reads the work package prompt file under `kitty-specs/<mission>/tasks/` directly, at the path the host returns (`orch:loop.py:156`), and parses its YAML front matter with regular expressions (`:638-680`).
  2. It runs git itself in the lane worktree: `rev-parse`, `add -A`, `commit`, `rev-list` (`orch:executor.py:43-66,89-121`), i.e. it writes commits to Core's lane branches.
  3. It can create a detached worktree with `git worktree add --detach <path> HEAD` when the host-returned path does not exist (`orch:executor.py:124-161`).
  4. It writes inside the governed project's `.kittify/`: `orchestrator-run-state.json`, `orchestrator.lock`, `orchestrator.lock.guard`, `logs/*.log` (`orch:config.py:109-113`, `orch:cli/main.py:161`, `orch:run_lock.py:35`).
  5. It tells agents, in the prompt, to call a non-`orchestrator-api` Core command themselves: `spec-kitty agent tasks mark-status <id> --status done --mission <slug>` (`orch:loop.py:699-703`).

### 2.4 Dependency on spec-kitty-events

None. No import, no schema, no event emission, no event consumption. Core's own lifecycle verbs write
the status log; Core's fan-out to an Events transport is a registry that "open-core registers none"
for (`core:status/emit.py:1514-1526`). The Orchestrator is therefore neither a producer nor a consumer
of Events. **[Read]**

### 2.5 Contract pin and version negotiation, both sides

**Orchestrator side** (`orch:host/client.py:35-37,183-203`):

- `_MIN_CONTRACT_VERSION = "1.3.0"`: a floor, compared as integer tuples against `data.api_version`. **No ceiling, no major check.** A host at 2.0.0 passes and the run starts (`orch:cli/main.py:143-146`; **[Prior-run]** on B1: "Host contract version: 2.0.0").
- `tuple(int(x) for x in api_version.split("."))` raises `ValueError` on any non-numeric segment (e.g. a pre-release suffix). `orchestrate` catches only `ContractMismatchError` and `RuntimeError` (`cli/main.py:146-151`), so that would be a traceback. **[Inference]** *(source reading only)*
- The envelope's own `contract_version` field is parsed (`models.py:17`) and never compared, at startup or later.
- `resume` performs no handshake at all (`cli/main.py:223-262`).
- The intent recorded in its own test is narrower than the code: `test_newer_host_version_succeeds` is documented "If host reports a newer version (**same major**), no error is raised" (`otest:conformance/test_contract.py:612-626`), tested with 1.4.0 only.

**Core side** (`core:orchestrator_api/envelope.py:333-334`, `commands.py:411-468`):

- `CONTRACT_VERSION = "2.0.0"`, `MIN_PROVIDER_VERSION = "0.1.0"`.
- Core checks the provider only if the caller passes `--provider-version` (`commands.py:430-453`, `CONTRACT_VERSION_MISMATCH`). The Orchestrator never passes it. Core learns the provider's version only from `policy.orchestrator_version`, which it type-checks and records but does not compare (`envelope.py:462-464`).
- Core offers `--require-capability <verb>` (`commands.py:418-457`, `UNSUPPORTED_CAPABILITY`) and returns a `delivery_profile` naming supported, experimental and unavailable capabilities (`commands.py:356-408`; `unavailable` includes `leases`, `fences`, `watch`, `runtime_epochs`, `durable_operation_replay`, `cross_clone_provenance`). The Orchestrator uses neither; pydantic drops the extra field.
- Core keeps a prose ledger of every contract change in `envelope.py:19-332`. The bump to 2.0.0 is two removals (`:321-332`): `specify`'s `origin_binding`, and the `answer-decision` verb with `next --answer/--decision-id`. Neither is used by the Orchestrator.

**Net:** the handshake is one-directional and floor-only. It cannot signal a breaking change; it
happened to be harmless at 2.0.0 because nothing removed was in use. *Classification: confirmed
limitation (handshake passing at 2.0.0 is* **[Prior-run]** *; the rest source reading only).*

---

## 3. Supported consumer journeys

### 3.1 The one journey: drive one Mission's work packages through implement and review

Preconditions the code assumes but does not create: a Spec Kitty project with a finalized Mission
(`tasks/WP*.md`, dependency graph, lanes), the `spec-kitty` binary on PATH, and agent CLIs on PATH. The
Orchestrator never calls a design-phase verb (`specify`, `plan`, `tasks`, …), never creates a Mission,
and never calls `accept-mission` or `consolidate-mission`.

Exact call sequence for one work package on the happy path (**[Read]**; the same sequence reached
`done` for a one-package Mission on RC9 and B1, **[Prior-run]**):

| # | Orchestrator action | Core call (argv after `spec-kitty orchestrator-api`) | Source |
|---|---|---|---|
| 0 | Handshake (fresh run only) | `contract-version` | `cli/main.py:143-146`, `client.py:190` |
| 1 | Recover interrupted reviews (inert, see 1.2) | `mission-state --mission M`; for each match `transition --mission M --wp W --to for_review --actor A --note … --policy P --force` | `loop.py:719-754` |
| 2 | Poll, every 2 s | `list-ready --mission M`, then `mission-state --mission M` | `loop.py:41,792-793,911` |
| 3 | Pick: ready WPs in host order, then orphans in `claimed`/`in_progress`/`for_review`, minus active and already-driven | — | `scheduler.py:37-81`, `loop.py:799-804` |
| 4 | Choose implementer (first untried in the configured list) | — | `loop.py:829-835`, `config.py:45-61` |
| 5 | Claim | `start-implementation --mission M --wp W --actor A --policy P` → `workspace_path`, `prompt_path`, `lane_branch` | `loop.py:859`, `client.py:242-249` |
| 5′ | (orphan in `for_review`) resolve without claiming | `resolve-workspace --mission M --wp W` | `loop.py:839-855`, `client.py:283-288` |
| 6 | Read prompt file; prepend the subtask protocol | — | `loop.py:156-165,683-711` |
| 7 | Note | `append-history --mission M --wp W --actor A --note "Starting implementation with agent '<id>' (retry #n)"` | `loop.py:181-184` |
| 8 | Launch implementer, wait ≤ 3,600 s | — (agent subprocess; the *agent* is asked to run `spec-kitty agent tasks mark-status …`) | `loop.py:186-192`, `executor.py:297-353` |
| 9 | On exit 0: `git add -A`, `git commit -m "feat(W): implementation by <id>"`, require ≥ 1 commit since the pre-run lane head | — (git, in the lane worktree) | `loop.py:75-108,195-205`, `executor.py:60-121` |
| 10 | Note | `append-history … "Implementation committed and completed by '<id>'"` | `loop.py:207-210` |
| 11 | Hand to review | `transition --mission M --wp W --to for_review --actor A --note … --policy P` | `loop.py:249-254,560-567` |
| 12 | Note | `append-history … "Starting review cycle n with '<id>'"` | `loop.py:276-279` |
| 13 | Claim review | `start-review --mission M --wp W --actor A --policy P --review-ref review-W-cycle<n>-<hex8>`; require `to_lane == "in_review"` | `loop.py:281-293` |
| 14 | Launch reviewer with **the same prompt text** (`role="review"`) | — | `loop.py:296-304` |
| 15a | Reviewer exit 0 ⇒ approve | `transition … --to done --note "Review approved by '<id>'" --policy P --review-ref R --evidence-json {"review":{"reference":R,"reviewer":<id>,"verdict":"approved"}} --review-result-json {"reference":R,"reviewer":<id>,"verdict":"approved"}` | `loop.py:306-318,578-612` |
| 15b | Reviewer non-zero ⇒ reject | `append-history … "Review cycle n rejected. Feedback: …"`; `transition … --to in_progress --note "Review rejected; rework required" --review-ref F --review-result-json {…"verdict":"changes_requested"…}` | `loop.py:325-368,615-635` |
| 16 | Rework: relaunch implementer with prompt + "## Review Feedback", commit, `transition … --to for_review`, back to 12 | as 9, 11 | `loop.py:371-428,433-441` |
| 17 | Give up after `review_retries > max_retries` (2) | `append-history … "FAILED: review retry limit exceeded"`; `transition … --to blocked --note "Review cycle limit exceeded" --review-result-json {…changes_requested…}` | `loop.py:331-350` |
| 18 | Finish when no WP is schedulable, none is active and every lane ∈ `{"done","canceled","blocked"}`; else after 3 empty polls raise "Orchestration stalled" | `mission-state` (final, for guidance) | `loop.py:806-819`, `cli/main.py:63-95` |
| 19 | Print "Run: `spec-kitty merge --mission M`" (a command that does not exist) and exit 0 only if every WP is `done` | — | `cli/main.py:76-84,178-179` |

Verbs used, exhaustively: `contract-version`, `mission-state`, `list-ready`, `resolve-workspace`,
`start-implementation`, `start-review`, `transition`, `append-history` (8 of Core's 26).
`HostClient.accept_mission` and `merge_mission` exist (`client.py:370-407`) and have no caller in
`src/` (grep). `transition` is never sent `--subtasks-complete` or
`--implementation-evidence-present` (the kwargs exist, `client.py:338-345`, and no caller sets them).

**Journey not supported (confirmed limitation):** anything after the last work package. README step 6,
"Accept the mission when all WPs are done" (`README.md:74`), is not implemented. The journey ends at
"work packages `done`, lanes unmerged", and Core then refuses acceptance of the result
(`REVIEW_NOT_INDEPENDENT`, **[Prior-run]** RC9 and B1). That refusal is Core's review-independence
guarantee working as designed; the gap is the Orchestrator's single recorded identity (4.5, M7), not a
defect in the refusal.

### 3.2 State the Orchestrator keeps

| State | Where | Contents | Source |
|---|---|---|---|
| Run state | `<repo>/.kittify/orchestrator-run-state.json`, atomic write (temp + `os.replace`) | `run_id` (uuid hex), `mission_slug`, `started_at`, the full policy, per-WP `implementation_agent`, `implementation_retries`, `review_agent`, `review_retries`, `review_feedback`, `log_file`, `fallback_agents_tried`, `last_error` | `state.py:24-45,89-117` |
| — unused fields | same | `implementation_started_at/_completed_at`, `review_started_at/_completed_at`, `restart_count`: declared, never assigned anywhere in `src/` | `state.py:35-44` (grep) |
| Repository lock | `<repo>/.kittify/orchestrator.lock.guard` (filelock, kernel advisory, `timeout=0`) plus `orchestrator.lock` (diagnostic JSON `{pid, mission}`) | One orchestrator process per repository, whatever the Mission | `run_lock.py:26-52`, `cli/main.py:161,251-253` |
| Agent logs | `<repo>/.kittify/logs/<mission>_<wp>_<role>.log`, opened `"w"` | Command line, exit code, stdout, stderr. The `implementation` log is overwritten by each retry and fallback; `review-<n>` and `reimpl-<n>` are per cycle | `executor.py:181-194,338-347`, `loop.py:177,273,371` |
| In-memory only | — | `driven_ids` (WPs already dispatched by this process), active set, semaphore, `empty_ready_streak` | `loop.py:778-785` |

No lane or status value is stored locally (`state.py:6`). A failed `load_state` returns `None`
silently for any exception (`state.py:146-147`).

### 3.3 Concurrency and scheduling

- One asyncio event loop; one task per work package (`loop.py:892-901`); cap `max_concurrent_wps`, default 4, from `--max-concurrent` or `.kittify/orchestrator.toml` (`config.py:103,169-172`; `cli/main.py:103,116`). `ConcurrencyManager.has_slot` reads the semaphore's private `_value` (`scheduler.py:95-97`).
- **All host calls and all git calls are blocking `subprocess.run` inside coroutines** (`client.py:143`, `executor.py:44`). While one runs, the event loop is stopped; parallelism exists only between agent subprocesses. **[Read]**
- Order is the host's `list-ready` order, then orphans in `mission-state` order (`scheduler.py:62-81`). No priority, no lane awareness, no notion of which work packages share a worktree. Whether two ready work packages of one Core lane can be dispatched into the same worktree concurrently was **not established** (Core's lane allocator was not traced).
- Dependency ordering is entirely Core's: `list-ready` filters on `dependencies_satisfied` (`core:orchestrator_api/commands.py:561-586`) and `start-implementation` re-checks (`core:orchestrator_api/wp_lifecycle.py:749-775`); the Orchestrator holds no graph (it parses `dependencies` from `mission-state` into a model field it never reads: `models.py:31`).
- One Mission per run; one run per repository; nothing spans Missions or repositories.

### 3.4 Agent invocation

Registry of eleven invokers (`orch:agents/__init__.py:24-36`); each builds an argv, the prompt goes on
stdin from a temp file (`executor.py:237-246`) or as an argument; success is `exit_code == 0` in every
invoker (`agents/base.py:106`, and each subclass). Working directory is the lane worktree.

| Agent id | argv (implementation) | Differs for review? | Source |
|---|---|---|---|
| `claude-code` (default for both roles) | `claude -p --output-format json --dangerously-skip-permissions --allowedTools Read,Write,Edit,Bash,Glob,Grep,TodoWrite` | `--allowedTools Read,Glob,Grep,Bash` (still skip-permissions, still Bash) | `agents/claude.py:21-32` |
| `codex` | `codex exec - --json --full-auto` | No | `agents/codex.py:21-27` |
| `gemini` | `gemini -p --yolo --output-format json` | No | `agents/gemini.py:27-33` |
| `qwen` | `qwen -p --yolo --output-format json` | No | `agents/qwen.py:21-27` |
| `opencode` | `opencode run --agent build --format json` | No | `agents/opencode.py:21-26` |
| `kilocode` | `kilocode -a --yolo -j <prompt>` | No | `agents/kilocode.py:21-28` |
| `copilot` | `gh copilot suggest -t shell --yolo -p <prompt>` | No | `agents/copilot.py:39-45` |
| `augment` | `auggie --acp <prompt>` | No | `agents/augment.py:21-26` |
| `cursor` | `timeout 300 cursor agent -p <prompt>` (always 300 s: `get_invoker` passes no timeout) | No | `agents/cursor.py:23,37-42`, `agents/__init__.py:48-49` |
| `pi` | `pi -p --mode json --no-session --tools read,bash,edit,write,grep,find,ls` | `--tools read,grep,find,ls` | `agents/pi.py:20-31` |
| `letta` | `letta -p --output-format json --yolo` | `--permission-mode plan --tools Read,Glob,Grep` | `agents/letta.py:21-31` |

What the performer is given: the work package file's text, plus the subtask protocol, plus (on
rework) the feedback. No charter context, no profile, no action context, no reviewer instructions;
the reviewer receives the implementer's prompt (`loop.py:298`). The agent's identity never reaches
Core as an actor: `--actor` is a single process-wide string (`client.py:116,246,266,324,364`).

`detect_installed_agents` (`agents/__init__.py:52-62`) is never called by the CLI; a missing binary
surfaces as `ProcessSpawnError` (`executor.py:256-260`), which `execute_and_advance` does not catch
(3.6).

### 3.5 Retries, timeouts, resume, cancellation

- **Implementation retry:** classify (`monitor.py:37-70`: exit 124 timeout; exit 41 or "auth" ⇒ auth; exit 42 or "rate…limit"; network keywords; else general). Retry the same agent while `retries < max_retries` (2) unless auth (`monitor.py:73-93`), sleeping `2 s × attempt` (`loop.py:224`). Then fall back to the next configured implementer with the counter reset (`loop.py:228-234`). When the list is exhausted: `transition --to blocked`, any exception swallowed (`loop.py:238-241`).
- **Review "retry":** there is none for reviewer failures. Any non-zero reviewer exit, including timeout, authentication failure or rate limit, takes the rejection branch and is recorded in Core as that reviewer's `changes_requested` verdict (`loop.py:306,324-364`); `classify_failure` is not called on review results. Reviewer fallback is not implemented: `select_reviewer(agent_cfg, impl_agent_id, [])` is called once with an empty tried-list (`loop.py:265`).
- **Timeout:** `asyncio.wait_for(communicate(), 3600)`; on expiry `terminate()`, wait 5 s, `kill()`; returns exit 124 with empty output (`executor.py:265-294`). Only the direct child is signalled (no process group).
- **Resume:** `resume` re-enters the same loop; lane state is re-read from Core. Orphans in `claimed`/`in_progress` are re-claimed (idempotent in Core) and **re-implemented from the start**; orphans in `for_review` go straight to review; orphans in `in_review` are meant to be force-moved to `for_review` and are not (1.2). Retry counters and `fallback_agents_tried` persist across `resume` because the state file is reloaded (`cli/main.py:236`); a fresh `orchestrate` resets them (`cli/main.py:162`).
- **Cancellation:** none by design. `abort` touches only the state file. Ctrl-C saves state and exits 130 (`cli/main.py:186-190`); nothing kills in-flight agents and nothing is recorded in Core. There is no signal handling anywhere in `src/` (grep).

### 3.6 Failure handling gaps found by reading *(source reading only; none executed)*

1. **Unmapped error codes.** `_ERROR_CODE_MAP` has 9 entries (`client.py:82-92`); Core registers 78 codes for this surface (`core:core/upstream_contract.json`). Codes the eight verbs can return and the client does not map include `DEPENDENCIES_NOT_SATISFIED`, `ANCESTRY_NOT_ESTABLISHED`, `LANE_ALLOCATION_FAILED`, `STATUS_LOCK_HELD`, `BOOKKEEPING_FAILED` (a retryable lock timeout among its causes), `HISTORY_COMMIT_FAILED`, `PLACEMENT_RESOLUTION_REQUIRED`, `USAGE_ERROR`, `INVALID_MISSION`, `STATUS_READ_PATH_NOT_FOUND` (`core:orchestrator_api/wp_lifecycle.py:77,225,503,685,767,1227`; `_common.py:88-104`). They become base `HostError`.
2. **Call sites that catch too narrowly.** In `execute_and_advance`, `append_history` is called unguarded ten times (e.g. `loop.py:181,207,276`), `_transition_for_review` is guarded for `TransitionRejectedError` only (`:255,425`), `start_review` for `TransitionRejectedError`/`WPAlreadyClaimedError` only (`:289`). A `BOOKKEEPING_FAILED` or `HISTORY_COMMIT_FAILED` therefore ends the WP task with an exception and no `last_error`.
3. **Task exceptions are probably never reported.** Each task gets `add_done_callback(active_tasks.discard)` (`loop.py:901`), so a finished task has left `active_tasks` before the loop's own scan for `t.done()`/`t.exception()` (`:904-909`) runs. **[Inference]**
4. **A host error in the poll loop is not an `OrchestrationError`.** `list_ready`/`mission_state` (`loop.py:792-793`) raise `HostError` or `RuntimeError`; `orchestrate` catches `OrchestrationAlreadyRunningError`, `OrchestrationError`, `KeyboardInterrupt` (`cli/main.py:180-190`). **[Inference]** A traceback.
5. **Probable non-terminating poll on resume.** If a schedulable WP's `fallback_agents_tried` already contains every configured implementer, `select_implementer` raises `NoAgentAvailableError` and the loop does `continue` without quarantining the WP (`loop.py:828-835`); because `schedulable_ids` is non-empty the stall counter is reset each pass (`:807,820-821`). Reachable after a `resume` when a previously exhausted WP has been moved back to a resumable lane, or when the swallowed `blocked` transition at `:238-241` failed. **[Inference]**
6. **Empty rework is fatal to the WP.** A re-adopted `in_progress` WP whose previous run already committed its work is re-implemented; if the agent adds nothing, `_commit_implementation` returns "implementation produced no committable changes" and the WP is left `in_progress` with `last_error` (`loop.py:106-107,198-205`), then reported stalled. **[Inference]**

---

## 4. The Core side at `fc3e5231`

### 4.1 Command set and envelope

26 verbs (`core:orchestrator_api/commands.py:411,474,540` by decorator plus the 23-row
`_COMMAND_TABLE`, `:608-632`):

| Group | Verbs | Module |
|---|---|---|
| Read | `contract-version`, `mission-state`, `list-ready`, `resolve-workspace`, `design-status`, `artifact-read`, `design-context` | `commands.py`, `wp_lifecycle.py`, `design_*.py` |
| Work-package lifecycle (write) | `start-implementation`, `start-review`, `transition`, `append-history` | `wp_lifecycle.py` |
| Landing | `accept-mission` (labelled experimental, runs), `consolidate-mission` (gated: refuses `UNSUPPORTED_CAPABILITY` unless `SPEC_KITTY_ORCHESTRATOR_EXPERIMENTAL` is truthy) | `consolidation.py:1184,1313-1327`, `experimental.py:23-31` |
| Design phase | `specify`, `plan`, `tasks`, `check-prerequisites`, `record-analysis`, `artifact-submit`, `design-validate`, `interview-record` | `design_phase.py`, `design_authoring.py`, `design_context.py` |
| Decisions ledger | `open-decision`, `resolve-decision`, `defer-decision`, `cancel-decision` | `decision_verbs.py` |
| Runtime | `next` | `runtime_next.py` |

Envelope, every call, success or failure (`core:orchestrator_api/envelope.py:374-399`): `contract_version`,
`command` (`"orchestrator-api.<verb>"`), `timestamp`, `correlation_id` (`"corr-"+uuid`), `success`,
`error_code`, `data`. Failures put the message in `data.message` and exit non-zero
(`_common.py:45-67`); parse errors become `USAGE_ERROR` envelopes through `_JSONErrorGroup`
(`commands.py:207-334`). Outbound payloads are checked against `core/upstream_contract.json`
(`validate_outbound_payload`; required `mission_slug`, forbidden `feature_slug`).

Every mission-scoped success payload carries `mission_slug`, `mission_number`, `mission_type`
(`_common.py:345-352`).

### 4.2 What the eight verbs do, their guards and their records

| Verb | Internals | Guards / refusals | What it records |
|---|---|---|---|
| `contract-version` | `commands.py:411-468` | optional provider floor; optional capability | nothing |
| `mission-state` | reduce of the event log + dependency graph + `tasks/` enumeration (`:474-534`); read-only, does not rewrite `status.json` | `MISSION_NOT_FOUND`, `INVALID_MISSION`, `STATUS_READ_PATH_NOT_FOUND` | nothing. Per WP: `wp_id`, `lane` (default `planned`), `dependencies`, `last_actor` (always `null`, 1.2) |
| `list-ready` | `:540-598`: WPs whose state's `progress_bucket()` is `"not_started"` and whose dependencies are each `approved`, `done`, or canceled with operator provenance (`core:core/dependency_graph.py:41-59`) | as above. Labelled "Pre-flight UX only … The authoritative dependency gate is `GuardContext.dependency_ready`" (`:573-574`) | nothing. Items: `wp_id`, `lane`, `dependencies_satisfied` (no `recommended_base`) |
| `resolve-workspace` | `wp_lifecycle.py:621-656`, read-only mirror of the existing lane assignment | `WP_NOT_FOUND`, `LANE_ALLOCATION_FAILED` (+`workspace_error_code`) | nothing |
| `start-implementation` | `_start_implementation`, `:713-871` → lane allocation (`_resolve_start_workspace`) → `_enforce_claim_ancestry` → `status.start_implementation_status` (`core:status/work_package_lifecycle.py:353`) | seed-shaped actor (`USAGE_ERROR`); policy required and validated; dependency pre-check (`DEPENDENCIES_NOT_SATISFIED`); checkout claim lock (`STATUS_LOCK_HELD`); ancestry (`ANCESTRY_NOT_ESTABLISHED`); claim conflict (`WP_ALREADY_CLAIMED`); `TransitionError` (`TRANSITION_REJECTED`); `BookkeepingError` (`BOOKKEEPING_FAILED`) | `planned → claimed → in_progress` status events under actor `actor_from_option(--actor, IMPLEMENTER)` (`:819`); `policy_metadata` = the policy plus `agent` = `--actor` (`claim_policy_metadata`, `:825`; contract 1.35.0); lane-head and window-open stamps (the #8392 change since B1 is here) |
| `start-review` | `:877-970` → `status.start_review_status` (`work_package_lifecycle.py:531`) | policy required; `review_claim_decision` (reviewer-vs-reviewer collision) → `WP_ALREADY_CLAIMED`; `TRANSITION_REJECTED`; `BOOKKEEPING_FAILED` | `for_review → in_review` under role REVIEWER (`:926`) with the policy; `to_lane` in the reply is the constant `in_review` (`:959`) |
| `transition` | `:1006-1154` → `emit_status_transition_transactional(TransitionRequest(…))` (`:1101-1120`) | lane alias resolution; policy required for targets `claimed`/`in_progress`/`for_review`/`in_review`/`approved` and optional otherwise (`_transition_requires_policy`, `:80-91`); `--evidence-json` and `--review-result-json` shape; **for_review commit gate** (`:976-1003`, at least one commit on the lane); for `--to claimed` allocation + ancestry; then the FSM in `core:status/wp_state.py` (`check_transition`, `:244-301`) | one status event; role derived by `role_for_wp(…, records_review_verdict=…)` (`:1107`), not chosen by the caller |
| `append-history` | `:1160-1243` → `emit_inner_state_changed(… WPInnerStateDelta(note=…))` | `WP_NOT_FOUND`, `HISTORY_COMMIT_FAILED`, the `SAFE_COMMIT_*` family | an `InnerStateChanged` note annotation `- [ts] <actor>: <note>`; does not edit the WP file |

FSM facts that bear on the Orchestrator's sequence (`core:status/wp_state.py`), all **[Read]**:

- Edges: `planned → {claimed, blocked, canceled}` (`:421-422`); `claimed → {in_progress, blocked, canceled}` (`:451-452`); `in_progress → {for_review, approved, planned, blocked, canceled}` (`:478-487`); `for_review → {in_review, blocked, canceled}` (`:531-532`); `in_review → {approved, done, in_progress, planned, blocked, canceled}` (`:556-566`); `approved → {done, in_progress, planned, blocked, canceled}` (`:594-603`); `blocked → {in_progress, canceled}` (`:655-656`); `done`, `canceled` → none (`:633-634,677-678`). Terminal set is `{done, canceled}` (`core:status_lanes.py:35`).
- `in_progress → for_review` requires `subtasks_complete is True` and `implementation_evidence_present is True` (`:496-507`). Core **always** recomputes `subtasks_complete` on an unforced hand-off, from the authored `subtasks:` roster and the event-sourced completion slot (`core:status/transition_pipeline.py:155-174`, `core:status/emit.py:505-551`), and infers evidence only when the caller left it `None` (`:175-177`).
- Every exit from `in_review` requires a structured review result with reviewer, verdict and reference (`:568-577,744-761`); `approved`/`done` additionally require verdict `approved` (`:710-721`); `review_ref` and evidence must agree with the result (`:764-791`).
- `--force` (actor and reason required) overrides a missing edge or a guard (`:262-310`) but not the `review_ref` requirement of the three rewind edges (`:61-67,292-297`), which Core ties to "the pinned `spec_kitty_events` contract" (`:42-46`).

Policy validation (`core:orchestrator_api/envelope.py:434-493`): seven required keys; six must be strings;
`dangerous_flags` a list of strings none of which is in `BANNED_FLAGS = {--full-auto, --yolo,
--dangerously-bypass-approvals-and-sandbox, --dangerously-skip-permissions}` (`:339-346`); no
secret-like string at any depth. Core does **not** validate the enum values of `approval_mode`,
`sandbox_mode`, `network_mode`; only the Orchestrator does, client-side (`orch:policy.py:18-20,52-66`).
Core has no means to verify any of it against what was launched.

### 4.3 Governance and Charter after Saving Grace

- The eight verbs consult **no** governance, Charter or Mission Type definition: there is no such reference in `wp_lifecycle.py`, `commands.py`, `_common.py` or `experimental.py` beyond echoing `mission_type` from `meta.json` (`_common.py:351`), and none in `status/transition_pipeline.py`, `status/work_package_lifecycle.py`, `status/wp_state.py`, `coordination/status_transition.py` (grep). The work-package lifecycle is Core's fixed lane FSM. **[Read]** It ran unchanged with and without a recorded definition on B1 **[Prior-run]**.
- Where Saving Grace changed this surface (three of the seven commits that touch `orchestrator_api/` in the 400-commit window, all 2026-12-21, all ancestors of `e7ad884e`): `35d35f6b` withdrew `answer-decision` and `next --answer/--decision-id` (−277 lines in `decision_verbs.py`); `1f26e0a1` made `accept-mission` refuse a Mission with no recorded definition (`MISSION_NOT_READY` with `data.definition_error_code = MISSION_DEFINITION_NOT_FOUND`, `consolidation.py:1254-1264`); `43d0fce9` added the same code to `design_phase.py`. `wp_lifecycle.py` has one commit in the window (`167fcb57`, #8241, before Saving Grace). **[Observed]**
- So after Saving Grace Core refuses, for want of a supplied definition, at **acceptance** and in the **design phase**, not in the work-package loop. Neither refusal is reachable by the Orchestrator, which calls neither. Whether the loop *should* be definition-driven is an architecture question; the code at `fc3e5231` is not. *Classification: deliberate transition accommodation on Core's side (source reading; B1 run by prior research).*

### 4.4 Landing checks the Orchestrator's output would meet

`accept-mission` (`consolidation.py:1184-1303`): origin gate → every WP at an acceptable ending
(`approved`, `done`, or canceled with operator provenance) → `collect_feature_summary(strict_metadata=True)`
(needs the recorded definition, acceptance matrix, metadata) → `_refuse_unevidenced_acceptance`
(owned-file evidence and **review independence**, `:1277`, `core:consolidation/wp_evidence.py:729-731`)
→ stamp. Independence is `independent_of_implementers(implementers, approver)`
(`core:status/review_roles.py:427-433`) over `actor_identities_independent`
(`core:status/models.py:466-482`): two identities are independent only if their **tools** differ, or
a model/profile segment recorded on **both** sides differs. Core parses `--actor` as a compact
`tool[:model[:profile[:role]]]` string (`core:status/actor.py:182-216`).

`consolidate-mission` merges each lane into the mission branch, integrates into the target, then
marks each WP `done` (`consolidation.py:1052-1074`; `_mark_wp_merged_done` skips a transition already
in the log, `core:consolidation/done_bookkeeping.py:329-339`). It was not executed by anyone on an
Orchestrator-driven Mission (prior research dry-ran it on a control only).

### 4.5 Field-by-field comparison and mismatches

Request side (what the Orchestrator sends vs what Core accepts):

| Verb | Orchestrator sends | Core accepts | Result |
|---|---|---|---|
| `contract-version` | no options | `--provider-version`, `--require-capability` | compatible; affordances unused |
| `mission-state`, `list-ready` | `--mission` | `--mission` | match |
| `resolve-workspace` | `--mission --wp` | same | match |
| `start-implementation` | `--mission --wp --actor --policy` | same | match |
| `start-review` | `--mission --wp --actor --policy --review-ref` | same (`--review-ref` optional) | match |
| `transition` | `--mission --wp --to --actor [--note] [--policy] [--review-ref] [--force] [--evidence-json] [--review-result-json]` | those plus `--subtasks-complete`, `--implementation-evidence-present` | match; policy is sent on every transition, which Core permits |
| `append-history` | `--mission --wp --actor --note` | same | match |
| `accept-mission` (dead) | `--mission --actor` | plus `--origin-check` | would parse |
| `merge-mission` (dead) | `--mission --target --strategy [--push]` | **verb absent**; `consolidate-mission` takes the same options plus `--origin-check` and is gated | **mismatch** |

Response side (pydantic models in `orch:host/models.py`; extra keys are ignored, missing required
keys raise):

| Model | Required keys | Core supplies | Result |
|---|---|---|---|
| `HostResponse` (`:14-23`) | 7 envelope keys | all 7 | match |
| `ContractVersionData` (`:35-39`) | `api_version`, `min_supported_provider_version` | both, plus `delivery_profile` | match |
| `MissionStateData`/`WorkPackageInfo` (`:26-32,42-47`) | `mission_slug`, `summary`, `work_packages[].{wp_id, lane, dependencies, last_actor}` | all; `last_actor` always `null`; plus `mission_number`, `mission_type` | **parses; `last_actor` semantically dead** |
| `ListReadyData`/`ReadyWorkPackage` (`:50-63`) | `wp_id`, `lane`, `dependencies_satisfied`; `recommended_base` optional | first three; never `recommended_base` | match (optional field is vestigial) |
| `StartImplData` (`:66-81`) | `mission_slug, wp_id, from_lane, to_lane, workspace_path, prompt_path, policy_metadata_recorded, no_op`; lane fields optional | all (`wp_lifecycle.py:849-864`) | match |
| `StartReviewData` (`:84-93`) | `mission_slug, wp_id, from_lane, to_lane, prompt_path, policy_metadata_recorded` | all (`:955-963`) | match |
| `ResolveWorkspaceData` (`:96-110`) | `mission_slug, wp_id, workspace_path, prompt_path` | all (`:644-653`) | match |
| `TransitionData` (`:113-120`) | `mission_slug, wp_id, from_lane, to_lane, policy_metadata_recorded` | all (`:1141-1147`) | match |
| `AppendHistoryData` (`:123-128`) | `mission_slug, wp_id, history_entry_id` | all (`:1232-1236`) | match |
| `AcceptMissionData` (`:131-137`, dead) | `mission_slug, accepted, mode, accepted_at` | all plus six more (`consolidation.py:1283-1294`) | would parse |
| `MergeData` (`:140-148`, dead) | `merged, target_branch, strategy, merged_wps, worktree_removed` | n/a | verb absent |

**Candidate interoperability failures** (the list the brief asks for):

| # | Mismatch | Evidence | Classification |
|---|---|---|---|
| M1 | Contract major: client pins floor 1.3.0, host serves 2.0.0; passes silently; fixtures and one e2e assertion still say 1.3.0 | `orch:host/client.py:37,193-201`; `core:…/envelope.py:333`; `otest:e2e/test_contract_smoke.py:40`; 14 fixtures with `"contract_version": "1.3.0"` | **demonstrated defect** in the Orchestrator's test (fails on RC9 and B1, **[Prior-run]**); **confirmed limitation** of the handshake |
| M2 | `merge-mission` does not exist; renamed `consolidate-mission`, gated experimental | `orch:host/client.py:398-403`; `core:…/commands.py:615`, `experimental.py:26-28` | confirmed limitation; dead code today *(source reading only)* |
| M3 | Printed next step `spec-kitty merge --mission …` is not a Core command | `orch:cli/main.py:83`; `core:cli/commands/__init__.py:275`; RC9 `--help` | **demonstrated defect** (wrong guidance; command absent, **[Observed]**) |
| M4 | `last_actor` expected with values; Core always returns `null`; in-review recovery is inert and a restart stalls | `orch:loop.py:733-737`; `core:…/commands.py:519`; fixture `mission_state_success.json` shows `"last_actor": "claude-code"`; Core's own skill docs show values (`core:assets/skills/spec-kitty-orchestrator-api-operator/SKILL.md:180-181`) | **demonstrated defect** (**[Prior-run]** RC9 and B1). Which side is wrong is open: the field is documented with values on Core's side and never populated |
| M5 | `--provider-version` never sent; `MIN_PROVIDER_VERSION` never exercised | `orch:host/client.py:190`; `core:…/commands.py:430-453` | confirmed limitation *(source reading only)* |
| M6 | 9 of 78 error codes mapped; several unmapped codes are uncaught at call sites | 3.6 items 1–4 | design uncertainty → probable defect *(source reading only)* |
| M7 | **One recorded identity for implementer and reviewer.** `--actor` is fixed per process; the agent id travels only in `review_result.reviewer`/`evidence.review.reviewer` and in notes. Core's landing check compares transition actors, so acceptance refuses | `orch:host/client.py:116`; `orch:cli/main.py:36,104`; `core:consolidation/preflight.py:656-677`; `core:status/models.py:466-482` | **confirmed limitation of the Orchestrator**; the refusal is Core's guarantee working (**[Prior-run]** RC9 and B1; not re-run at `fc3e5231`, code unchanged) |
| M8 | Declared policy is a constant that contradicts the launch: `dangerous_flags=[]`, `agent_family="claude"`, `network_mode="none"`, `tool_restrictions=None`, while invokers pass three of Core's four banned flags and Claude is given an explicit tool list | `orch:cli/main.py:37-46,124`; `orch:agents/claude.py:26`, `codex.py:26`, `gemini.py:31`; `core:…/envelope.py:339-346,470-474` | **demonstrated defect** as a recorded untruth (**[Prior-run]**: every event carried it, also when `codex` implemented). Core validates the declaration only; that is a confirmed limitation of the policy mechanism, not a failed check |
| M9 | **`done` means different things.** Core: `approved` = "review passed, merge pending", `done` = "merged/integrated into the mission target branch", "emitted only by the whole-mission merge". Orchestrator: `done` = reviewer exited 0, lanes "NOT yet merged". Downstream, `accept-mission` reports `merge_pending_wps` = approved WPs only | `core:core/dependency_graph.py:46-52`; `core:…/consolidation.py:1070-1074,1291`; `orch:loop.py:597`; `orch:cli/main.py:79-83` | design uncertainty *(source reading only)*. Core accepts the edge and counts it as the approval (`preflight.py:626-634`, a **deliberate transition accommodation** on Core's side), but the record then says "done" for unmerged work. Effect on `consolidate` not executed |
| M10 | `approved` is unknown to the Orchestrator. A WP in `approved` is not in `terminal_lanes`, not in `RESUMABLE_LANES`, and fails the "all `done`" completion test, although Core treats it as an acceptable ending | `orch:loop.py:806-819`; `orch:scheduler.py:37`; `orch:cli/main.py:76`; `core:status_lanes.py:44` | confirmed limitation *(source reading only)* |
| M11 | `blocked` treated as terminal; in Core it is not (`blocked → in_progress`, `canceled`) | `orch:loop.py:806`; `core:status/wp_state.py:655-656`; `core:status_lanes.py:35` | design uncertainty; a run "completes" with blocked WPs and exits 1 via guidance |
| M12 | Verdict fabricated from an exit code: clean exit ⇒ `approved` evidence signed with the agent id; any failure ⇒ `changes_requested` | `orch:monitor.py:32-34`; `orch:loop.py:306,324-364` | design uncertainty, held by prior research as an integrity finding (rework path **[Prior-run]**) |
| M13 | Subtask gate: the Orchestrator neither marks subtasks nor sends the guard flags; hand-off succeeds only if the agent obeyed the injected `mark-status` instruction (or the WP has no `subtasks:` roster). Its roster parser is a second implementation of Core's | `orch:loop.py:638-711`; `core:status/emit.py:505-551`; `core:status/transition_pipeline.py:155-174` | confirmed limitation *(source reading only)*; the e2e fixture has no `subtasks:` front matter, so the gate is vacuous there (`otest:e2e/harness.py:181-193`) |
| M14 | Reviewer gets the implementer's prompt; six invokers ignore the role, so the "reviewer" has full write latitude | `orch:loop.py:298`; 3.4 table | design uncertainty (prior finding; re-read) |
| M15 | Worktree fallback for "older hosts": creates a **detached** worktree; the later commit then refuses ("expected lane branch") | `orch:executor.py:124-161,89-96` | deliberate transition accommodation, self-defeating on a lane WP *(source reading only)* |
| M16 | `_host_transition` retries through `host._call` on `TypeError` "without requiring host/client edits" | `orch:loop.py:449-557` | deliberate transition accommodation (for test doubles with older signatures); 110 lines duplicating `HostClient.transition` |
| M17 | Core docs install path: "published on PyPI", `pipx install spec-kitty-orchestrator`, while naming 0.1.3 as the version checked; PyPI's newest is 0.1.2 | Core repo `docs/guides/how-to/collaboration/run-external-orchestrator.md:25,72-84`; `docs/guides/tutorials/orchestrator-quickstart.md:52-53`; PyPI JSON **[Observed]** | **demonstrated defect** in documentation on both sides (8.1) |

No missing verb, renamed option or renamed field affects the eight verbs in use. The interoperability
failures are semantic (identity, lane meaning, verdict, recovery field) and in what lies beyond the
eight verbs (landing).

### 4.6 Core documentation at `fc3e5231`

`d44b1099` ("docs(orchestrator): give the one cause of the REVIEW_NOT_INDEPENDENT refusal", 2026-12-21,
after `e7ad884e`) and its changelog fragment
(`docs/changelog/unreleased/orchestrator-independence-cause.fixed.md`) correct what the prior page
flagged: the guide now gives one cause, says an unforced `in_review → done` counts as the approval, adds
the caution that "the independence check compares the recorded identity strings, nothing more", and
names `consolidate-mission`. The guide keeps "not a supported automation route for Spec Kitty 4.0.0"
and the old steps under "Historical workflow (unverified on 4.0.0)"
(`docs/guides/how-to/collaboration/run-external-orchestrator.md:17-59`). **[Read]**

---

## 5. Responsibility classification

Legend: **C** coordinates (allocation, delegation, dependency ordering, monitoring, fulfilment
tracking); **X** executes a transition or decides its legality/outcome itself; **T** tracks; **D**
duplicates a responsibility another component holds (Core symbol named).

| Capability | Orchestrator symbol | Class | Remarks |
|---|---|---|---|
| Discover startable work | `run_orchestration_loop` polling `list-ready` (`loop.py:792`) | C (monitoring) | The decision is Core's (`dependency_readiness_for_wp`); the Orchestrator holds no graph |
| Dependency ordering | — | none of its own | Wholly delegated to Core's pre-check and in-lock guard |
| Choose which WP next | `select_schedulable_wp_ids` (`scheduler.py:40-81`) | C (allocation) | Host order + orphans; no policy |
| Adopt interrupted work | `RESUMABLE_LANES` (`scheduler.py:37`), `current_lane == "for_review"` (`loop.py:172,839`) | C + **D** | Encodes which lanes need an implementer or a reviewer: Core's `WPState.progress_bucket`/lane semantics (`core:status/wp_state.py:436-437,463-464,541-542,579-580`) restated as literals |
| Assign a performer to a WP and role | `select_implementer`, `select_reviewer`, `AgentSelectionConfig` (`scheduler.py:128-177`, `config.py:26-85`) | C (allocation, delegation) | **Core has no counterpart.** List order only; no capability, cost or independence reasoning; default is the same agent for both roles (`config.py:38-39`) |
| Bound parallel work | `ConcurrencyManager` (`scheduler.py:84-125`) | C | Core lacks it |
| Launch and supervise a performer | `spawn_agent`, `execute_with_timeout`, `execute_agent` (`executor.py:208-353`); eleven invokers | Operational execution of an attempt (delegation mechanics + monitoring) | **Core launches no performer.** Latitude is hard-coded per invoker |
| Decide implementation succeeded | `is_success` + `_commit_implementation` (`monitor.py:32-34`, `loop.py:75-108`) | **X** | Exit code and "≥ 1 commit"; then asks Core for `for_review` |
| Write the performer's work to the lane | `commit_lane_work` (`executor.py:60-121`) | **X** + **D** | `git add -A` + commit on Core's lane branch, outside `orchestrator-api`; overlaps Core's own lane-commit expectations and its for_review commit gate (`core:orchestrator_api/wp_lifecycle.py:976-1003`) |
| Create a missing worktree | `ensure_working_dir` (`executor.py:124-168`); `workspaces.prepare_wp_worktree` (dead) | **D** | Core's lane allocator (`_resolve_start_workspace`, `wp_lifecycle.py:429`) owns this |
| Decide the sequence of lane moves | `execute_and_advance` (`loop.py:111-430`) | **X** (chooses the transition) + **D** | The order `in_progress → for_review → in_review → done | in_progress | blocked` is Core's incumbent FSM (`core:status/wp_state.py` `allowed_targets`) frozen into control flow. Legality is still decided by Core on each call |
| Decide the review verdict | `is_success(review_result)` → `_transition_review_approved` / `_transition_review_rejected` (`loop.py:306-364,578-635`) | **X** | The Orchestrator authors the `review_result` and `evidence` that Core's guards require from a reviewer (`core:status/wp_state.py:692-721`), in the reviewer's name |
| Decide to give up | review-cycle limit and agent exhaustion → `blocked` (`loop.py:238-239,331-346`) | **X** | A closure decision taken by count |
| Decide "finished" | `terminal_lanes = {"done","canceled","blocked"}` (`loop.py:806`); "all `done`" (`cli/main.py:76`) | **D** (divergent) | Core: `TERMINAL_LANES = {"done","canceled"}` and `is_acceptable_ending`/`mission_terminal_acceptability` (`core:status_lanes.py:35,44,82-90`) |
| Detect a stall | `DEADLOCK_THRESHOLD`, `_describe_stuck_wps` (`loop.py:42,59-72,813-819`) | C (monitoring) | Useful diagnostic; 3 polls × 2 s |
| Parse the subtask roster | `_extract_subtask_ids` (`loop.py:654-680`) | **D** | `core:core/subtask_rows.authored_subtask_roster` (used at `core:status/emit.py:536-542`) |
| Track attempts | `RunState`/`WPExecution`, `status` command (`state.py`, `cli/main.py:193-220`) | T | Retries, agents tried, last error, log path. Not in Core |
| Journal | `append-history` notes (ten call sites in `loop.py`) | T (through Core) | Free text; the only place the performing agent's id is recorded besides review evidence |
| Declare latitude | `_DEFAULT_POLICY` (`cli/main.py:37-46`) | T (declaration) | Constant; untrue (M8) |
| Exclusivity of the coordinator | `orchestration_lock` (`run_lock.py:26-52`) | C | Per repository; unrelated to Core's status and claim locks |
| Retry and fallback | `classify_failure`, `should_retry`, loop fallback (`monitor.py:37-93`, `loop.py:215-244`) | C | Implementation role only |
| Keep the machine awake | `prevent_idle_sleep` (`power.py:53-93`) | operational convenience | macOS only |
| Fulfilment tracking (accept, consolidate, land) | — (`accept_mission`, `merge_mission` uncalled) | **absent** | Ends with printed guidance |
| Cross-Mission / cross-repository coordination, delegation links, steers and reports | — | **absent** | One Mission, one repository, no channel |

**Hard-coded vocabulary** (every literal lane, verdict, role, verb and command in `src/`), **[Read]**:

- Lanes: `"for_review"` (`loop.py:172,567,747,839`), `"in_review"` (`loop.py:284,734`), `"in_progress"` (`loop.py:627`), `"done"` (`loop.py:597`; `cli/main.py:76`), `"blocked"` (`loop.py:239,339,392,408`), `terminal_lanes = {"done", "canceled", "blocked"}` (`loop.py:806`), `RESUMABLE_LANES = frozenset({"claimed", "in_progress", "for_review"})` (`scheduler.py:37`). `"planned"` and `"approved"` never occur as lanes.
- Transition order, in control flow: claim → `for_review` → `start-review` → `done` | `in_progress` → `for_review` … | `blocked` (`loop.py:247-428`).
- Verdicts: `"approved"` (`loop.py:590,605`), `"changes_requested"` (`loop.py:343,632`).
- Roles: `"implementation"`, `"review"` (`loop.py:188,300,377`; branched on in `agents/claude.py:28-31`, `letta.py:27-30`, `pi.py:27-30`).
- Verbs: the ten in `host/client.py:190,211,220,243,263,284,320,361,377,399`; group name `"orchestrator-api"` (`:138`).
- Other Core commands by name: `spec-kitty agent tasks mark-status … --status done --mission …` (`loop.py:701-702`); `spec-kitty merge --mission …` (`cli/main.py:83`).
- Error codes: nine (`host/client.py:82-92`).
- Policy: `agent_family="claude"`, `approval_mode="full_auto"`, `sandbox_mode="workspace_write"`, `network_mode="none"` (`cli/main.py:40-43`).
- Commit message `feat({wp_id}): implementation by {agent_id}` (`loop.py:100`); branch pattern `spec-kitty/orchestrator/{mission}/{wp_id}` in dead code (`workspaces.py:35`).
- **Mission types and step names: none.** `software-dev` occurs only in the test harness (`otest:e2e/harness.py:155`). The software-development assumption is structural (a WP must yield a commit; review is pass/fail), not a literal.

**Reading of the table.** The Orchestrator is a single-Mission work-package *driver*: about half of it
is operational execution and supervision of attempts, a thin slice is coordination in the stated sense
(allocation of agents, a concurrency cap, stall detection, attempt tracking), and its core
(`loop.py`) is the incumbent methodology's transition order plus three decisions (implementation
succeeded, review verdict, give up) that it takes itself and submits to Core as if they were a
reviewer's or implementer's evidence. It decides no legality; Core does, on every call. It performs
none of the coordination between undertakings.

---

## 6. Tests

### 6.1 Orchestrator (`otest:`), by reading

| Suite | What it exercises | Real Core? |
|---|---|---|
| `conformance/test_contract.py` (626 lines) | `HostClient` parsing of 14 hand-written fixtures by patching `HostClient._call`; error-code mapping; argv shape for `transition` (structured review result, forced recovery); version floor (0.9.0 refused, 1.3.0 and 1.4.0 accepted); AST boundary check (no `specify_cli`/`spec_kitty_events` import) | **No.** Fixtures pin `contract_version` 1.3.0. Includes fixtures and tests for `merge-mission` and `accept-mission`, verbs the product never calls and one of which Core does not have |
| `test_resume_orphaned.py` (457) | Scheduler selection; loop behaviour against `_FakeHost`, a hand-written stand-in that **does supply `last_actor`** (`:93-118`), which is why the in-review recovery test passes while the feature is inert against Core | No |
| `test_runtime_compat.py` (240) | Review approve/reject paths against `ReviewLaneHost` (another stand-in); worktree fallback | No |
| `test_commit_lane.py` (281) | `commit_lane_work` against real temporary git repositories | No (git only) |
| `test_agent_invokers.py` (150) | argv of five invokers, asserting that `--dangerously-skip-permissions` (`:35`), `--full-auto` (`:43`), `--yolo` (`:123`) **are present**; output parsing | No |
| `test_cli_wiring.py`, `test_power.py`, `test_run_lock.py`, `test_stdin_delivery.py`, `test_subtask_tracking.py` | CLI wiring, caffeinate, lock, concurrent stdin delivery, roster regex | No |
| `e2e/test_contract_smoke.py` (3 tests) | Real `spec-kitty` subprocess: JSON without `--json`; `HostClient.contract_version()` with a **hard assertion `== "1.3.0"`** (`:40`); `mission-state` and `list-ready` on the seeded project | **Yes** |
| `e2e/test_fake_agent_orchestration.py` (7 tests) | Real `spec-kitty` and real `python -m spec_kitty_orchestrator.cli.main orchestrate`, with **fake `claude`/`codex`/`opencode` executables**: four implementer/reviewer pairings to `done`; reject-then-rework; failing implementer ⇒ `blocked`; `status`/`resume`/`abort` | **Yes**, the host on PATH or `SK_ORCH_E2E_SPEC_KITTY_BIN`/`_REPO` |
| `e2e/test_real_agents.py` | Same journey with real agent CLIs, skipped unless `SK_ORCH_E2E_REAL_AGENTS=1` | Yes, plus credentials |

Shape of the e2e project (`otest:e2e/harness.py:139-209`): the harness writes `meta.json`, `spec.md`,
`tasks.md` and one WP file by hand, commits, and calls `spec-kitty agent mission finalize-tasks`. It
never creates a Mission through Core, has **one** work package, no dependency, no `subtasks:`
roster, and runs with `--max-concurrent 1` (`:314-315`). The fake agent writes one fixed file, commits
it itself, and calls `spec-kitty agent tasks mark-status T001 …` (`:212-283`).

What the e2e suite asserts (`test_fake_agent_orchestration.py:11-26`): final lane `done` read from
`status.events.jsonl`; some event to `in_progress`, `for_review`, `done`; some `policy_metadata`; no
forced event; done evidence verdict `approved`; state file and logs exist. It asserts nothing about
actors, the truth of the policy, acceptance, consolidation, concurrency or dependency order.

Per the prior record: 139 unit/conformance tests pass; deterministic e2e 9 of 10 on RC9 and on B1,
the one failure being the `1.3.0` assertion **[Prior-run]**. Not re-run here.

### 6.2 Core (`ctest:`), by reading

- About 19.7 thousand lines across `ctest:orchestrator_api/` (24 modules), `ctest:specify_cli/orchestrator_api/` (23), `ctest:agent/test_orchestrator_*.py` (6), `ctest:contract/test_orchestrator_api.py`, and doc/CI guards. **[Observed]**
- They drive Core's Typer app in-process with `CliRunner` against temporary Missions ("no subprocess, no git" for most; `ctest:agent/test_orchestrator_commands_integration.py:1-12,34`), per verb: envelope shape, dependency gating, claim conflicts, policy refusal, review-result validation, accept readiness, consolidate refusals, experimental gate, seed-actor refusal, bookkeeping-error envelopes.
- **No Core test imports, installs or runs `spec-kitty-orchestrator`.** The only occurrences of the name in `ctest:` are skill-path constants and a terminology guard (`ctest:contract/test_terminology_guards.py:316`). **[Observed]**
- Core does not hold the Orchestrator's fixtures: no `conformance/fixtures`, `contract_version_success` or `mission_state_success` file exists in the Core tree. The README's "Both the host and provider test suites use these as source of truth" (`README.md:234`) is not true at these commits. **[Observed]**

### 6.3 Is there an end-to-end journey with a real Core at a compatible version?

- **In the repositories: no standing demonstration.** The Orchestrator has no CI that runs anything; its e2e suite is opt-in by environment and asserts a host version that no Core on disk serves; Core never runs the provider.
- **In the research record: a partial one.** The deterministic e2e suite passed 9/10 against RC9 and B1 with fake agents: one work package, serial, to `done`. That is the whole demonstrated journey. It stops before acceptance, which refuses.
- **At `fc3e5231`: nothing was executed by anyone.** `orchestrator_api/` is byte-identical to B1, so the same result is the expectation, not an observation; the #8392 change sits on the claim path (`core:status/transition_pipeline.py:186-197,243-244`; `core:status/work_package_lifecycle.py:342-351,430,459`).
- **Never demonstrated anywhere:** more than one work package, a dependency, parallel dispatch, multi-WP lanes, a real agent, a real review, restart of a live run, acceptance, consolidation.

---

## 7. Reusable capabilities versus dead weight

### 7.1 What it has that Core lacks

| Capability | Where | Sober assessment |
|---|---|---|
| Launching agent CLIs headlessly (eleven argv builders, stdin delivery by temp file to avoid a start-up race) | `agents/*`, `executor.py:208-262` | Real, small, perishable: the flags are each vendor's and were last touched in May–July 2026. Not verified against current CLIs by anyone. The autonomy flags are hard-coded |
| Bounded parallel dispatch | `scheduler.py:84-125` | 40 lines; commonplace |
| Supervision: timeout, terminate/kill, exit code, log capture | `executor.py:265-353` | Commonplace; kills only the direct child |
| Failure classification, retry, agent fallback | `monitor.py`, `loop.py:215-244` | Implementation role only; partly Gemini-specific exit codes |
| Stall detection with a named list of stuck WPs | `loop.py:59-72,813-819` | Useful diagnostic idea, 20 lines |
| Attempt bookkeeping across restarts | `state.py` | Useful; half its fields are never written |
| One-coordinator-per-repository lock | `run_lock.py` | Sound and small |
| A subprocess-only client with typed envelope parsing and an import-boundary test | `host/client.py`, `host/models.py`, `TestBoundaryCheck` | The cleanest part; a pattern more than an asset |
| A deterministic e2e harness: seed project, fake agents on PATH, real host, read the status log | `otest:e2e/harness.py` | **The most reusable thing in the repository.** It qualified the eight-verb lifecycle against two Core revisions unedited (**[Prior-run]**). Single-WP, serial, pins one fixed file |

### 7.2 What merely re-implements Core

The lane vocabulary and transition order (`loop.py`); the terminal set (divergent); the "mission
complete" test (divergent); the subtask roster parser; worktree creation; lane commits; the policy
enum validation Core omits and the secret-pattern check Core repeats (`orch:policy.py:14-16,69-74` vs
`core:…/envelope.py:348,416-431`). Each of these is a second copy of a rule Core owns and has since
changed or may change.

### 7.3 Dead weight (declared, never used; all **[Read]** by grep over `src/`)

- `HostClient.accept_mission`, `HostClient.merge_mission`, `AcceptMissionData`, `MergeData`, `MissionNotReadyError`, `PreflightFailedError` and their two fixtures.
- `workspaces.py` in full (`prepare_wp_worktree` has no caller; `WorkspaceError` unused).
- `monitor.should_fallback`, `RETRY_DELAY_SECONDS`; `executor.ExecutionTimeoutError`.
- `config.FallbackStrategy` and `AgentSelectionConfig.fallback_strategy` (never consulted; behaviour is always "next in list").
- `WPExecution` timing fields and `restart_count`; `InvocationResult.files_modified`, `commits_made`, `warnings` (parsed by every invoker, read by nothing).
- `agents.detect_installed_agents`, `all_agent_ids`, `BaseInvoker.is_installed` (no caller in the CLI).
- `ReadyWorkPackage.recommended_base`; `WorkPackageInfo.dependencies` (parsed, never read).
- `_recover_orphaned_reviews` (live code that cannot match, 1.2).
- `_call_transition_direct` (a compatibility path only test doubles can reach).
- `.kittify/` (a Spec Kitty 2.0.1 project stamp with old in-tree mission definitions).

### 7.4 README statements contradicted at `55df93b` **[Read]** unless marked

| README says | Fact |
|---|---|
| "6. Accept the mission when all WPs are done" (`:74`) | Never calls `accept-mission` |
| "no direct file access" (`:5`), "No direct reads or writes to `kitty-specs/`" (`:202`) | Reads the WP prompt file under `kitty-specs/…/tasks/` (`loop.py:156`) |
| "The orchestrator writes only to `.kittify/orchestrator-run-state.json`" (`:221`) | Also the lock pair, `logs/`, git commits on lane branches, possibly a worktree |
| "Optional YAML config at `.kittify/orchestrator.yaml`" (`:135`) | Code reads `.kittify/orchestrator.toml` (`config.py:134`) |
| "The orchestrator detects installed agents automatically at startup" (`:169`) | No such call |
| "13 canonical JSON fixtures … Both the host and provider test suites use these" (`:234`) | 14 fixtures; Core holds none of them **[Observed]** |
| "0.1.3 and earlier remain on PyPI" (`:37`) | PyPI has 0.1.0–0.1.2 **[Observed]** |
| "`abort` … Records the run as aborted" (`:129`) | Records nothing |

### 7.5 What could remain unchanged if higher-level coordination were done by guided actors

If humans or agents following procedures did the coordination (which Mission, which performer, what
order, when to stop, whether a review was real), then, *as a matter of what the code would still be
good for* and without recommending it:

- **Unchanged and still useful as mechanisms an actor could call:** the launch table and supervision (`agents/`, `executor.spawn_agent`/`execute_with_timeout`/`execute_agent`), the concurrency cap, the run lock, `HostClient._call` and the response models for the eight verbs, the stall report, and the e2e harness. These hold no methodology.
- **Unchanged but would need a truthful input:** `PolicyMetadata` (the mechanism is fine; the constant is not) and `--actor` (already a CLI option; a guided actor could run one process per role with distinct identities, which the single-process loop cannot).
- **Not reusable as is:** `loop.py::execute_and_advance` and `_transition_review_*`. They *are* the higher-level decisions (order of moves, verdict, give-up), so guided coordination replaces them. Core already ships the guidance realisation of the same loop (`core:assets/skills/spec-kitty-implement-review/SKILL.md`, 1,052 lines, with per-performer `--agent <tool> --profile <profile>` and "Every dispatch keeps the harness's sandbox and approvals on", `:83-92`) and a multi-Mission one (`spec-kitty-program-orchestrate`, 426 lines).
- **Dead either way:** 7.3.

This is a statement about separability in the code, not about which realisation is better; no run of
the guided realisation was observed here or in the prior record.

---

## 8. Release state and trial feasibility

### 8.1 What is actually released **[Observed]** 2026-12-22

- `git ls-remote --tags origin`: `v0.1.0` (`8b7addc`), `v0.1.1` (`afea5a3`), `v0.1.2` (`6153c40`). **No `v0.1.3`.**
- `https://pypi.org/pypi/spec-kitty-orchestrator/json`: releases `0.1.0`, `0.1.1`, `0.1.2`; latest `0.1.2`.
- History: 0.1.1 and 0.1.2 each have a `chore: release` commit (2026-05-29). The version string became `0.1.3` inside a feature commit, `eab7f17` (2026-07-09, "Make orchestrate fully resumable … needs spec-kitty 1.2.0"), which also raised the contract floor; four more feature/fix commits followed in July; then a licence commit, a runner migration, and `55df93b`.
- `55df93b` replaced `publish-pypi.yml` with `release.yml`. Its message says the old workflow "would have queued forever" (Blacksmith runners the organisation lacks). `release.yml` fires on a published GitHub Release and refuses a build whose version differs from the tag. With no `v0.1.3` tag there can be no 0.1.3 release for it to have fired on. Whether GitHub Release objects with attached files exist for the three older tags could not be checked (the GitHub API is not enabled for this repository in this session).

**Finding (demonstrated, by observation):** the version everyone has examined, 0.1.3 at `55df93b`,
exists only as source on `main`. It is on neither distribution channel. The README, the commit message
and (by naming 0.1.3 next to a PyPI install command) Core's guide all imply otherwise.

**The newest installable release, 0.1.2 (`6153c40`), is a different program** **[Read]** (four greps):
contract floor `_MIN_CONTRACT_VERSION = "1.0.0"`; its loop passes `force=True` on moves to `blocked`,
`for_review`, `done` and `in_progress`; no lane commit, no orphan adoption, no structured review
result. `src/` differs from HEAD by 943 insertions and 228 deletions over 10 files. What 0.1.2 does
against Core `fc3e5231` was **not established**; note only that Core does not count a *forced*
`in_review → done` as an approval (`core:consolidation/preflight.py:633`).

### 8.2 Is there a dry-run or fake-agent mode?

- `orchestrate --dry-run` validates the constant policy and the handshake and returns (`orch:cli/main.py:153-158`). It launches nothing and tests nothing about the Mission. It is not a rehearsal.
- **There is no fake-agent mode in the product.** No stub invoker, no environment switch. The only way to run without real agent CLIs is the test harness's technique: executables named `claude`, `codex`, `opencode` in a directory placed first on PATH (`otest:e2e/harness.py:121-123,212-289`). Agent ids are a closed registry (`orch:agents/__init__.py:24-36`), so a fake must impersonate one of the eleven binaries.

### 8.3 What a sandbox trial against Core `fc3e5231` would need (described, not run)

1. **A Core build in its own scratch virtualenv**, never over the instrument. `fc3e5231` requires `spec-kitty-events>=12.0.0,<13` (`pyproject.toml:81`), served by the release index `https://open-kitty.github.io/spec-kitty/simple/` (`pyproject.toml:234-236`), which answered HTTP 200 for the events project page from this sandbox **[Observed]**. The local `spec-kitty-events` checkout is 13.0.0, outside the range, and the instrument carries 11.5.0, so neither can stand in. `uv` is present (`/root/.local/bin/uv`). The prior research built B1 the same way.
2. **The Orchestrator from source** (there is no 0.1.3 distribution to install). It need not be installed: the harness runs `python -m spec_kitty_orchestrator.cli.main` with `PYTHONPATH=<repo>/src` (`harness.py:124,303-307`). The interpreter needs `typer`, `rich`, `filelock`, `pydantic`, and `pytest` for the suite; `pytest-asyncio` and `pytest-mock` only for the unit tests. PyPI answered 200 **[Observed]**. A second scratch virtualenv with `pip install -e <copy>[dev]` took "under a minute" in the prior record.
3. **Fake agents first on PATH.** *Hazard specific to this sandbox:* `/opt/node22/bin/claude` is a real Claude CLI **[Observed]**. The default agent for both roles is `claude-code`, launched as `claude -p … --dangerously-skip-permissions`. The harness prepends its fake directory to PATH, which shadows it; any hand-rolled trial that omits a fake for an agent id it uses would start the real binary with permissions skipped inside the trial repository.
4. **Isolation variables** the harness already sets: `SPEC_KITTY_HOME` under the temp directory and `SPEC_KITTY_ENABLE_SAAS_SYNC=0` (`harness.py:125-126`); select the host with `SK_ORCH_E2E_SPEC_KITTY_BIN=<scratch build>/bin/spec-kitty` (`harness.py:82-87`).
5. **Command:** `pytest tests/e2e -m "e2e and not real_agents" --basetemp=<scratch>` from a *copy* of the Orchestrator repository (pytest writes caches). About 6–12 minutes in the prior runs.
6. **For anything past `done`:** a recorded Mission Type definition (`spec-kitty mission-type record` with the Open Packs `software-dev` directory, as the prior probe did), an acceptance matrix and complete `meta.json`; otherwise `accept` stops at `MISSION_DEFINITION_NOT_FOUND` or fixture gaps before or after the independence check.

**Expected outcome, stated as expectation only:** 9 of 10 pass, the failing test being the `1.3.0`
assertion; `accept` refuses `REVIEW_NOT_INDEPENDENT`. Basis: identical `orchestrator_api/` and
independence code to B1. Risk to the expectation: the #8392 claim-path change.

**What such a trial would and would not show.** It would re-qualify the eight-verb lifecycle for one
serial work package at `fc3e5231`. It would say nothing about coordination: the fixture has one work
package, `--max-concurrent 1`, and a fake agent hard-wired to `src/wp01_impl.py`, `T001` and the slug
`099-orchestrator-e2e` (`harness.py:226,256,260`). A trial that exercised allocation, dependency
ordering or parallelism would need a new fixture (≥ 3 work packages, a dependency, ≥ 2 lanes) and a
fake agent generalised by work package; that is new test code, not configuration.

**Feasibility verdict:** a deterministic, credential-free trial at `fc3e5231` is feasible in a scratch
directory with network access to PyPI and the release index, using the Orchestrator's own harness. It
is a *source* trial of an unreleased version, not a trial of a released product; the released product
(0.1.2) is a different program whose behaviour against current Core is unknown.

---

## 9. Findings register

Facts, candidate explanations and remediation ideas are kept apart. "SR" = source reading only, not
executed.

| # | Observed fact | Classification | Candidate explanation (not established) | Remediation idea (not a recommendation) |
|---|---|---|---|---|
| F1 | 0.1.3 is untagged and on no channel; README/commit say it is on PyPI | **demonstrated defect** (release/documentation), observed | The version was bumped inside a feature PR in July and no release was ever cut; the December commit described the intended state | Cut and tag a release, or say plainly that 0.1.3 is source-only; fix both READMEs' install text |
| F2 | Core's guide tells readers to `pipx install spec-kitty-orchestrator` while describing 0.1.3 | **demonstrated defect** (Core documentation), observed | The guide was corrected for cause, not for channel | Point at the repository, or name 0.1.2 as what PyPI serves and say it is unassessed |
| F3 | Acceptance refuses an Orchestrator-driven Mission (`REVIEW_NOT_INDEPENDENT`) | **confirmed limitation** of the Orchestrator; Core's refusal is correct behaviour. [Prior-run] RC9, B1; SR at `fc3e5231` | One `--actor` per process (M7) | Distinct recorded identity per role would pass the check; as Core's guide warns, that alone does not make the review real |
| F4 | Declared policy is constant and contradicts the launch flags | **demonstrated defect** (integrity of record), [Prior-run] | Policy was written once for Claude and never derived | Derive from the argv, or stop passing banned flags; Core could label the field unverified |
| F5 | Restart with a WP in `in_review` stalls; `last_actor` is never populated | **demonstrated defect**, [Prior-run]; owner undetermined | The field was specified in the contract and documented in Core's skill but never written by the reducer | Either populate it in Core or stop relying on it (the claim sidecar's `agent`, contract 1.35.0, records the claimant) |
| F6 | e2e test asserts host contract `1.3.0`; 14 fixtures pin 1.3.0 | **demonstrated defect** (stale test), [Prior-run] | Not maintained since July | Assert a floor; regenerate fixtures from the live host |
| F7 | Guidance prints a non-existent `spec-kitty merge` | **demonstrated defect**, observed | Predates the rename to `consolidate` | — |
| F8 | Handshake is floor-only, one-directional, skipped on `resume`; passes 2.0.0 | **confirmed limitation** ([Prior-run] for the pass; rest SR) | Semver intent ("same major") exists only in a test docstring | Add a major ceiling; send `--provider-version`; use `--require-capability` |
| F9 | `done` written before merge, against Core's stated meaning of `done` | **design uncertainty** (SR) | The Orchestrator predates the `approved` lane becoming first-class | Finish at `approved`; let consolidation mark `done` |
| F10 | `approved` WPs make the run stall; `blocked` counted as terminal | **confirmed limitation** (SR) | Lane set copied at one point in time | Take terminal/acceptable sets from the host, not literals |
| F11 | Verdict from exit code; reviewer infrastructure failure recorded as `changes_requested` | **design uncertainty** (rework path [Prior-run]) | No reviewer prompt or structured verdict was ever designed | A real reviewer prompt and a parsed verdict; classify reviewer failures like implementer failures |
| F12 | Reviewer receives the implementer's prompt; six invokers ignore the role | **design uncertainty** (SR) | — | — |
| F13 | Unmapped error codes; narrow `except` arms; lost task exceptions; uncaught host errors in the poll loop | **design uncertainty**, probable defect (SR) | Client frozen at the nine codes of contract 1.0 | Map by family; catch `HostError` at task and loop level |
| F14 | Possible endless poll on `resume` with exhausted implementer list | **design uncertainty**, probable defect (SR) | `continue` without quarantine | Add the WP to `driven_ids` on `NoAgentAvailableError` |
| F15 | Subtask hand-off depends on the agent obeying an injected instruction; client flags unused and, for subtasks, non-authoritative | **confirmed limitation** (SR) | — | — |
| F16 | No accept, no consolidate, no Mission creation, no cross-Mission scope | **deferred capability** (README promises accept) | — | — |
| F17 | Reviewer fallback, fallback strategies, timing fields, installed-agent detection: declared, inert | **deferred capability** (SR) | — | Delete or implement |
| F18 | `ensure_working_dir` detached-worktree fallback; `_host_transition` TypeError fallback | **deliberate transition accommodation** (Orchestrator side, SR) | Kept for older hosts and older test doubles | Remove once a floor above 1.1.0 is enforced (it is: 1.3.0) |
| F19 | Core counts unforced `in_review → done` as the approval; gates `consolidate-mission` behind an opt-in; keeps the old steps as "historical" | **deliberate transition accommodation** (Core side, SR) | — | — |
| F20 | The work-package lifecycle verbs consult no governance or definition; `accept-mission` and design verbs do | **deliberate transition accommodation** / open architecture question (SR; B1 [Prior-run]) | Saving Grace moved definitions out of Core for mission-level checks first | Out of scope here |
| F21 | No CI runs any Orchestrator test; Core never tests the provider | **confirmed limitation** (SR) | — | — |
| F22 | Real-agent journey, multi-WP, parallel, dependency-ordered, restart-of-live-run, consolidate: never demonstrated | **deferred capability** / not established | — | A generalised fixture (8.3) |

---

## 10. Limits of this pass

- Nothing was executed. Every behavioural statement about `fc3e5231` is an expectation from identical code, not an observation. Items marked [Prior-run] were run by others at RC9 and `e7ad884e`.
- Section 3.6 items 3–6 and F13–F14 are inferences about asyncio and control flow from reading; a ten-line test would settle each.
- 0.1.2 was sampled with four greps and one `diff --stat`, not read.
- GitHub Release objects and assets for the Orchestrator could not be listed; "no 0.1.3 release" rests on the absence of a tag plus the workflow's tag-equality check.
- Core's lane allocator, `start_review_status`, the for_review gate leaf, `consolidate_lane_into_mission` and the Events contract tests were not traced. Whether two work packages of one lane can be dispatched concurrently is open.
- Core's test suites were characterised from file lists, one module header and one list of test names, not read in full.
- The prior Wayfinder pages were read in full (`orchestration.md`, `evidence/orchestration.md`, the probes' README) or by section and search (`external-systems.md`); Clockwork's `implementation-archaeology.md`, where its reading of the Orchestrator lives, was not opened.
