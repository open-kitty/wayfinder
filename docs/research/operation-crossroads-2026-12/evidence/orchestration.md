---
okf_version: "0.2"
title: "Operation Crossroads, evidence: orchestration and coordination"
description: "A delegate's record on coordination needs, the Orchestrator repository at a pinned commit, and what was run against released RC9. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, orchestrator, coordination, clockwork]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on commission section 5B (profile `researcher-robbie`; a top-tier model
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
>
> **Corrected later, in this record.** Two statements in the earlier sections are wrong:
> that acceptance refuses because the Orchestrator never moves a work package into
> `approved`, and that the Orchestrator returns its own interrupted reviews on restart.
> The sections near the end, "Correction to the record above" and those after it, give
> what is true and how it was established. The earlier text is kept as returned.

# Crossroads preparation 03: orchestration and coordination (commission §5B)

*Delegate's findings for the Operation Crossroads research session, 21 December 2026.
Research evidence and the delegate's interpretation. Nothing here is a decision,
a disposition or a recommendation in force; every "candidate" is the delegate's.*

- **Profile applied:** `researcher-robbie` (built-in, loaded with
  `spec-kitty agent profile show`), handing off to the architecture lens
  (`architect-alphonso`, read). Wayfinder has no established charter, so the
  profile and pack material are advice read at source, not governance in force.
- **Independence:** I share the lead's harness and the common brief, not its
  context. Everything Clockwork already said about the Orchestrator was read
  before I read the code, so confirmation bias toward Clockwork is possible; I
  tried to counter it by running what Clockwork could only read.
- **Labels:** **[Observed]** read at source at the pinned commit;
  **[Run]** executed by me in scratch (see "What was run"); **[Relayed]** from a
  record that is itself a relay; **[Interpretation]** mine; **[Hypothesis]**
  unsourced. Standing of Wayfinder sources is given where it matters.
- **Pins:** Orchestrator `55df93b` (one commit in the clone, 2026-12-18);
  Core `core-rc9` `5876f31f`, `spec-kitty` main `eacde182`, `core-sg` **in flight at
  `47def1b9`** (last commit 2026-12-21 13:15 UTC); Open Packs `d62f6a7`;
  Wayfinder `d01c443`. Prefixes below: `orch:` = Orchestrator `src/spec_kitty_orchestrator/`,
  `rc9:`/`main:`/`sg:` = Core `src/specify_cli/` at the three revisions.

## What was run

All in `/tmp/claude-0/s/766853066813/scratchpad/crossroads/prep/orch-scratch/`, a copy
of the Orchestrator repository, a separate virtualenv (`pip install -e repo[dev]`,
clean, under a minute, Python 3.13). The installed `spec-kitty` 4.0.0rc9 instrument
was used, never modified. Nothing was run against `core-sg` or `spec-kitty` main.

1. **Unit and conformance suite:** `pytest -m "not e2e"`: **139 passed, 14 deselected**. **[Run]**
2. **Deterministic e2e suite** (`-m "e2e and not real_agents"`, fake `claude`/`codex`/`opencode`
   binaries, the real RC9 host in throwaway git repositories, `SPEC_KITTY_HOME` in scratch):
   **9 passed, 1 failed**, 5 min 50 s. The failure is
   `tests/e2e/test_contract_smoke.py::test_host_client_contract_version_works_against_real_spec_kitty`,
   which asserts `api_version == "1.3.0"`; RC9 answers `"1.40.0"`. The four happy-path pairings,
   the reject-and-rework cycle, the blocked-implementation path and `status`/`resume`/`abort`
   all pass: **the Orchestrator 0.1.3 drives a one-WP software-dev Mission to `done` on released RC9.** **[Run]**
3. **Landing probe** (new; Clockwork could not run it). In a copy of one finished e2e project
   (implementer `claude-code`, reviewer `codex`, both fakes), after committing the status file and
   adding a stub `plan.md`: `spec-kitty accept --mission 099-orchestrator-e2e --lenient --json`
   refuses with **`REVIEW_NOT_INDEPENDENT`**: "WP01 was approved without a confirmable independent
   review (the implementer of record and the approving actor are the same identity, or one of them is
   not recorded) … No attestation lifts this." `orchestrator-api accept-mission` (no `--lenient`) refused
   earlier for unrelated fixture gaps (`MISSION_NOT_READY`: plan.md, path conventions, acceptance matrix),
   and `consolidate --dry-run` refuses with `ACCEPTANCE_NOT_RECORDED`. **[Run]**
4. **The status log of those runs** was read: every transition carries actor
   `{role: implementer|reviewer, tool: "spec-kitty-orchestrator", profile: null, model: null}`;
   `policy_metadata.agent_family` is `"claude"` and `dangerous_flags` is `[]` on every event, including
   the run where `codex` implemented; the agent name appears only in `review_result.reviewer`. **[Run]**

---

## 1. Capability needs, stated without technology

Read against ADR-0009 (Accepted): discover the capability with an agent and guidance before
choosing a durable realisation; step 7 is "a contextual architectural decision", and "retaining the
agentic realisation is legitimate". Capability-row references are Wayfinder's UCap rows
(`architecture/domain/capabilities-and-realisations.md`, Candidate).

### 1.1 Operational execution

**Need.** Carry out an attempt at a Work Package: put the work, its context and the applicable
guidance in front of a performer; bound what the performer may do; observe the attempt end (finish,
fail, time out, be interrupted); keep its contribution; and say truthfully who performed it and under
what latitude (UCap-06, UCap-24, UCap-27, UCap-28).

**Evidence the need is real.** Every journey has it. Recorded instances: Clockwork's four traces
(`execution-traces.md`, Traces 3–4); the Orchestrator's loop (below); Living Blueprint's commissioned
sessions; this session.

**Met today by.** Mostly an agent in a harness, given guidance: Core's own shipped skill
`spec-kitty-implement-review` (rc9 `src/charter/offering/skills/`, sg `src/specify_cli/assets/skills/`,
1,052 lines) tells an agent how to dispatch implementers and reviewers per WP with
`spec-kitty agent action implement|review --agent <tool> --profile <profile>`. In software: the
Orchestrator, for software-dev WPs only. Core itself launches no performer (Clockwork, M6 §1,
re-checked by Clockwork at all three states). Humans can run the same commands.

**What a deterministic realisation must guarantee that an agent with guidance does not.**
(a) The latitude it declares is the latitude it grants: declared policy derived from the actual
launch, not a constant. (b) Attempt identity and attribution: the performer recorded as performer,
distinct from the coordinator. (c) Ending semantics that obey the five Decided rules on silence and
takeover: a timeout is an observation, not a closure by age. (d) Repeatability. The Orchestrator meets
(d) and fails (a), (b) and part of (c) (section 2). **[Interpretation]**

*Counterpoint.* The agentic realisation is not better by default: False Dawn records sessions
satisfying "read the charter" with `wc -l` (report §1.3). Guidance encodes the guarantee; whether it is
honoured is not repeatable.

### 1.2 Coordination of multiple performers and undertakings

**Need.** Know who is doing what, where, towards which Objective; prevent two performers from
colliding on the same material; reintegrate fragmented work; route steers and reports between
performers and the person who decides; survive the coordinator's own loss of context (UCap-02, 05, 10,
12, 13, 25, 28).

**Evidence.**
- Living Blueprint §3: a Root Dispatcher, a Lander per repository, a session per undertaking, coordinating
  by `create_session`/`send_message` and the operator; "No events are used." §6: the operator is "the
  single point of relay and of consent"; "no durable coordination record beyond pull requests, issues and
  session transcripts"; continuity "depends on summaries" after compaction. **[Relayed/Verified as marked there]**
- False Dawn report §7.1–7.4: objectives fragmented across sessions with the dispatcher "the only
  integration point"; crossed messages over "multiple coordination channels"; the dispatcher passing on
  unverified "ready" claims; mechanism M1, "objective-to-unblock translation at the coordination layer",
  ranked strongest. These are coordination failures, i.e. learning signals in ADR-0009's sense.
- `open-packs:packs/internal/procedures/cloud-session-dispatch.procedure.yaml`, step "Check fleet capacity,
  collisions and blockers": at most three runners with open PRs per repository; "never put two runners on
  the same file family at once"; name which runner rebases second. Step "Maintain the fleet record": a
  status table kept "from actual runner reports". Directive `CLOUD_SESSION_ORCHESTRATION`
  (`internal/directives/`): sibling writes routed through the orchestrator, blocked sessions replaced not
  retried. This is coordination knowledge already distilled (ADR-0009 step 6).

**Met today by.** An agent (dispatcher) with procedures, the operator as relay, GitHub as the only
durable record. No software spans undertakings: the Orchestrator knows one repository and one Mission;
Core's `delivery_profile.unavailable` lists `leases`, `watch`, `cross_clone_provenance` (Clockwork
execution-traces, aspect h).

**What a deterministic realisation must guarantee that the agent does not.** A durable, shared,
queryable record of allocations and claims that outlives any one session's context; detection of a
collision before it happens; one channel whose delivery to a named addressee is known (UCap-10), kept
apart from decisions that need the operator (Living Blueprint direction 4). What it must *not* take
over: decomposition and the reintegration of objectives, which False Dawn shows fail by judgement, not
by bookkeeping. **[Interpretation]** No measurement shows the record is the binding constraint; Living
Blueprint §8: "No coordination capability was measured."

### 1.3 Delegated fulfilment and recursive undertaking composition

**Need.** A Work Package may be fulfilled through a further pursuit whose outcome returns as evidence,
not fulfilment; that pursuit is a separate Undertaking only where one is separately established "with its
own identity, objective and applicable authority"; recursion is possible, not imposed (Operator's answer 2,
20 December, **[Relayed]**; `work-packages-and-execution.md`, Candidate accepted in principle; I-07:
capability is not authority to delegate).

**Evidence.** Clockwork's scenario 5 (a release whose "qualify" WP is a Mission): "Nothing. … Where it
happens today, an actor holds the link." This session is a live instance: Operator → dispatcher →
Crossroads lead → this delegate; my report is evidence for the lead, which synthesises; the commission's
authority bounds pass down by reference (`delegate-common.md`), not restated.

**Met today by.** Actors holding links in their own context (session ids, hand-back reports). No
software in Core or the Orchestrator represents a delegation link (Clockwork section 5, "A search … found
no mechanism; not exhaustive"; not re-searched by me).

**What a deterministic realisation would have to guarantee.** A link from the delegating Work Package to
the delegated pursuit; the outcome returning as evidence, never as an automatic state change of the
delegating work (INV-09, "a report is evidence"); a bound on depth and cycles (Kestra's two separate
recursion guards are the reference, section 4); delegated authority no wider than the delegator's (I-07).
**[Interpretation]** No failure has yet been recorded that a link record would have prevented; the need for
software here is not shown.

### 1.4 Scheduling, dispatch and dependency management

**Need.** Decide which work may start now and which must wait; start it within capacity; hold an
availability or ordering dependency until it is discharged (UCap-14); within a Mission, refuse a start
whose dependencies are unmet. Scheduling and triggered activation matter "insofar as they illuminate
responsibility allocation" (scoping answer 1, **[Relayed]**).

**Evidence.**
- Within a Mission, Core holds a dependency graph and an in-lock guard; `list-ready` is labelled
  "Pre-flight UX only … The authoritative dependency gate is `GuardContext.dependency_ready`"
  (`rc9:orchestrator_api/commands.py::list_ready`, per Clockwork). The guard is bypassable through
  `planned → blocked → in_progress` (Clockwork **[Reproduced]**, filed as open-kitty/spec-kitty#8382,
  **[Relayed]**; I did not read the issue).
- The Orchestrator trusts `list-ready` order, adds a semaphore (`orch:scheduler.py::ConcurrencyManager`,
  default 4), adopts orphans in `RESUMABLE_LANES = {claimed, in_progress, for_review}`, and declares
  deadlock after three empty polls (`orch:loop.py::run_orchestration_loop`, `DEADLOCK_THRESHOLD = 3`).
- Across Missions and repositories: Living Blueprint row "Dependency and sequencing management … The
  Dispatcher's own judgement, and landing queues in each Lander. Relayed; no record shows it."
  `cloud-session-dispatch` names "Land shared-infrastructure and pin-bump changes before feature waves."
- Time-based activation exists as a harness capability (this harness's scheduled tasks and `send_later`),
  not in Core or the Orchestrator.

**Met today by.** Software within a Mission (Core decides; the Orchestrator dispatches); an agent with
guidance across Missions; nothing records cross-undertaking dependencies.

**What a deterministic realisation must guarantee.** Within a Mission it already exists and belongs with
transition legality (Core's, Decided). Across undertakings: dependencies established, changed and
discharged explicitly, never by age; the authority to start held by whoever coordinates, not by the
scheduler. **[Interpretation]** A clock is the least of it; the scoping answer warns off designing it.

### 1.5 Agent-mediated coordination using native capabilities

**Need.** Let an agent in its harness coordinate with the tools the harness already has (spawn a
session or subagent, message it, read its state, hand back, schedule a wake-up), guided by authored
procedures, with no coordination service (ADR-0009; UCap-29 is the different sense of "native").

**Evidence that it is already practised and already distilled.** At `open-packs d62f6a7`:

| Artefact (pack) | Coordination it carries |
|---|---|
| `internal/procedures/cloud-session-dispatch` | dispatching a runner, fleet capacity, collisions, relaying steers, replacing blocked sessions, the fleet record |
| `internal/procedures/semi-auto-delivery` | runner-side standing orders: autonomous inside scope, "pause-and-escalate" on six decision classes owned by the operator |
| `internal/procedures/issue-to-mission-delivery`, `mission-wrap-up-sequence` | one Mission from issue to a PR the operator merges; the last mile made "deterministic" as a sequence, by an agent |
| `internal/procedures/landing-contributor-prs` | the Lander's role: claim, isolate, rebase, adjudicate, independent review, hand off |
| `foundation/procedures/adversarial-squad-deployment` | parallel, profile-loaded delegates at a point-cut; synthesis; check claims first-hand |
| `foundation/procedures/commission-by-reference` | delegate the undertaking, not the operating manual (Living Blueprint's distilled habit) |
| `foundation/procedures/op-or-mission-lifecycle`, `rehydrate-an-undertaking` | choosing the unit; resuming from records after a context loss |
| `foundation/tactics/model-task-routing` | matching model strength to judgement weight, advisory |
| `internal/directives/cloud-session-orchestration` | integrity rules for parallel runners |

Core itself ships agent-mediated counterparts of the Orchestrator: `spec-kitty-implement-review` (one
Mission's WP loop) and `spec-kitty-program-orchestrate` (multi-repository, multi-Mission programmes,
"background sub-agents" and "a pulse-heartbeat safety net"), present at rc9 and in `core-sg` (moved to
`src/specify_cli/assets/skills/`; the in-flight diff only removes `retrospect synthesize` lines).
**[Observed]**

**The sharpest observation of this section.** The guidance realisation encodes two guarantees that the
software realisation of the same loop breaks:
- `spec-kitty-implement-review` SKILL.md ~l.83–95 (rc9): "Every dispatch keeps the harness's sandbox and
  approvals on … Never add a flag that turns the sandbox or approvals off (a 'yolo', 'force', 'allow all',
  'bypass' or full-access mode) … Elevated dispatch is the operator's decision alone." The Orchestrator
  launches with `--dangerously-skip-permissions` (`orch:agents/claude.py`), `--full-auto`
  (`orch:agents/codex.py`) and `--yolo` (gemini, qwen, kilocode, copilot, letta) by default.
- The skill records each performer with its own `--agent <tool> --profile <profile>` identity; the
  Orchestrator records one actor for both roles, and RC9 refuses to land the result (What was run, 3).

**[Interpretation]** This is a counterexample to "deterministic is safer": here the deterministic
realisation froze an earlier, looser practice, and the guidance moved on. It does not show guidance is
generally more reliable (False Dawn shows otherwise); it shows the software was not maintained against
the guarantees.

### 1.6 Opportunities for deterministic implementation

Ordered by how well understood and repeatable the operation is (ADR-0009 step 7 criteria). None is
proposed for building.

| Operation | Evidence | Already-available realisation | Note |
|---|---|---|---|
| Do not land before the checks the landing relies on finish | Living Blueprint §5: PR 68 merged with `docs-build` queued, broke `main` | Repository setting (required check) | No new software |
| Refuse to land work without an independent review of record | Core `consolidation/preflight.py::_independent_reviewer_confirmed`; reproduced refusal (run 3) | **Already deterministic in Core** at accept and consolidate | Keep; it is what caught the Orchestrator |
| Declared performer latitude equals actual latitude | Orchestrator declares `dangerous_flags=[]`, launches banned flags | Derive the declaration from the argv; or let Core receive the argv | Only matters if any driver is retained |
| Dependency guard on every entry into implementation | #8382 path through `blocked` | Core's guard, extended to the edge | Core's, whichever option |
| Collision check between concurrent runners (same file family) | `cloud-session-dispatch` rule, repeated per dispatch | Today: a dispatcher's reading of open PRs | Mechanical in part; "file family" is judgement |
| Read status back from source before relaying it | Living Blueprint §4: caught a stale "Accepted" | A query (`gh api`, `mission-state`) | A query, not a service |
| Keep authorisation, execution and authenticated identity apart in the record | Living Blueprint §6, direction 3 | Landing comments (directed) | Record discipline |
| Decomposition, sequencing, independence judgements, commissioning | Living Blueprint §7; False Dawn M1 | None; judgement | Stays with an actor |

**What a deterministic realisation guarantees in general that the agent does not, and the reverse.**
Software gives repeatability, non-bypass by forgetfulness, survival across context loss, and a check a
third party can rely on. An agent with guidance gives judgement under novelty and cheap revision. The
Orchestrator shows a third property that software does *not* give by itself: staying true to the current
guarantees. Its declaration and its review verdict were correct for no version of Core's rules on record
here. **[Interpretation]**

---

## 2. The Orchestrator as it is (`55df93b`, version 0.1.3)

**Standing.** "It is not a 4.x commitment yet" (the Operator, 20 December, **[Relayed]**). Core's
documentation at all three revisions still calls it "the supported automation model"
(`docs/guides/how-to/collaboration/run-external-orchestrator.md` l.19, `doc_status: active`, identical
at rc9, main and `core-sg`). **[Observed]**

**Origin, for context only.** Its `SECURITY-POSITION.md` (dated 2026-02-18) says autonomous orchestration
was "externalized behind a host CLI contract" on that date; Core's `kitty-specs/020-autonomous-multi-agent-orchestrator`
and `021-orchestrator-end-to-end-testing-suite` are the earlier in-Core missions. The repository is
therefore already the product of an *extraction*. The clone has one commit, so its history cannot be read
here. **[Observed]**

### 2.1 Size and shape

- `src/`: 29 files, **4,125 lines**; `tests/`: 18 Python files, 2,927 lines, 14 JSON fixtures (same as
  Clockwork). Dependencies `filelock`, `typer`, `rich`, `pydantic`. One workflow, `release.yml`; no test
  workflow. `.kittify/` stamped by spec-kitty 2.0.1. **[Observed]**
- My split of `src/` by coupling **[Interpretation, approximate]**:

| Part | Files (lines) | Generic or specific |
|---|---|---|
| Harness launchers | `agents/*` (~780) | Generic in kind (argv + output parsing for 11 harnesses); specific in policy (autonomy flags hard-coded) |
| Process supervision | `executor.py::spawn_agent`, `execute_with_timeout`, `execute_agent` (~170 of 367) | Generic: stdin delivery, timeout then kill, log capture |
| Retry and fallback policy | `monitor.py` (154), `config.py` (189) | Generic; failure classes partly Gemini-specific exit codes 41/42 |
| Concurrency, run lock, idle-sleep | `scheduler.py::ConcurrencyManager`, `run_lock.py` (55), `power.py` (93) | Generic |
| Core client | `host/client.py` (421), `host/models.py` (165), `policy.py` (95) | Generic envelope pattern; verbs, error codes and policy shape are Core's |
| The loop | `loop.py` (954) | Specific: implement → for_review → in_review → done/rework, Core lane names, subtask injection of `spec-kitty agent tasks mark-status` |
| Lane git work | `executor.py::commit_lane_work`, `ensure_working_dir`, `workspaces.py` (~180) | Specific to Core's lane branches and worktrees |
| CLI | `cli/main.py` (306) | Mixed; constant policy; closing message names `spec-kitty merge` |

Roughly a third is generic machinery (launch, supervise, retry, bound concurrency, lock); two thirds is
the software-development flow and Core's contract.

### 2.2 One run, traced (re-checked against Clockwork's trace; differences marked)

1. **Discover work.** `orch:loop.py::run_orchestration_loop` polls every 2 s: `list-ready` and
   `mission-state`; `orch:scheduler.py::select_schedulable_wp_ids` takes ready WPs in host order, then
   orphans in resumable lanes, excluding WPs this process already drove (`driven_ids`, so a failed WP is
   quarantined rather than re-tried forever).
2. **Pick and claim.** `start-implementation` (planned → claimed → in_progress, with Core's lane
   allocation and ancestry check); for an orphan in `for_review`, `resolve-workspace` read-only.
3. **Launch.** `orch:loop.py::execute_and_advance` reads the WP prompt file, prepends the subtask
   protocol, `append-history`, then `orch:executor.py::execute_agent` with a 3,600 s timeout. The prompt is
   the WP file's text and nothing else: no charter context, profile or action context (Clockwork, aspect b).
4. **Record implementation.** On exit 0, `orch:loop.py::_commit_implementation` →
   `commit_lane_work` (`git add -A`, commit, at least one commit since `output_base`), then
   `transition --to for_review` through Core's for_review commit gate.
5. **Review.** `start-review --review-ref review-<wp>-cycle<n>-<hex>` (expects `in_review`). The **same
   `prompt_text`** goes to the reviewer with `role="review"` (`loop.py` ~l.296–304); only the tool
   allowance differs (`orch:agents/claude.py`: `Read,Glob,Grep,Bash` for review, still with
   `--dangerously-skip-permissions`).
6. **Decide the review passed.** `orch:monitor.py::is_success`: `exit_code == 0 and success`, where every
   invoker sets `success = exit_code == 0`. Pass → `transition --to done` with
   `review_result_json {"reviewer": <agent id>, "verdict": "approved", "reference": <ref>}`. **New
   observation:** any non-zero exit, including an authentication failure, rate limit or timeout of the
   *reviewer*, takes the rejection branch: Core records `verdict: "changes_requested"` by that reviewer, and
   the feedback is the error list or the last 500 characters of stdout (`monitor.py::extract_review_feedback`).
   The review branch never calls `classify_failure`. So the verdict is wrong in both directions: a clean exit
   is an approval and a crash is a rejection. **[Observed]**, the rework path **[Run]** (e2e rejection test).
7. **Rework and give up.** `transition --to in_progress` with `changes_requested`, re-implement with the
   feedback appended, commit, `for_review` again; after `max_retries` (2), `transition --to blocked`.
   Implementation failures: retry, then the next configured agent, then `blocked`.
8. **Record outcomes.** In Core: every transition, with the constant policy and one actor
   (What was run, 4). Locally: `.kittify/orchestrator-run-state.json` (retries, agents tried, last error,
   log paths), `.kittify/logs/`.
9. **Finish.** When every WP is in `{done, canceled, blocked}` (Core's terminal set is `{done, canceled}`)
   or a stall is declared. It prints "Run: `spec-kitty merge --mission …`", a command that exists at none of
   the three revisions (Clockwork, **[Verified]** there). It never calls `accept-mission`; `HostClient.merge_mission`
   calls `merge-mission`, a verb absent at all three (renamed `consolidate-mission`) and dead code.
10. **Failure and restart.** `orch:run_lock.py::orchestration_lock` allows one orchestrator per repository;
    on start and `resume`, `_recover_orphaned_reviews` force-moves `in_review` WPs whose `last_actor`
    equals this `--actor` back to `for_review` (`--force` with a note). `resume` re-polls; Core holds lane
    state. `abort` deletes or keeps the state file and stops nothing. Timeouts end an attempt by age.

**What it asks of Core** (the whole interface): eight verbs, `contract-version`, `mission-state`,
`list-ready`, `resolve-workspace`, `start-implementation`, `start-review`, `transition`, `append-history`;
policy JSON on mutations; `SPECIFY_REPO_ROOT` in the environment; a floor of contract 1.3.0
(`orch:host/client.py::_MIN_CONTRACT_VERSION`), no ceiling; it never sends `--provider-version`, so Core's
`MIN_PROVIDER_VERSION = "0.1.0"` is never exercised (Clockwork). It never sends
`--[no-]subtasks-complete` or `--[no-]implementation-evidence-present`.

### 2.3 What it assumes

- **About Core:** lane names and the edge `in_review → done` without `approved`; that the caller's word
  on the reviewer is enough (Core accepts it, `rc9:status/review_result_parse.py::parse_review_result_json`
  checks shape only, but Core's landing check reads the *actor* on the transition into `approved`, which
  the Orchestrator never makes: `rc9:consolidation/preflight.py::_independent_reviewer_confirmed`); that a
  worktree path may be created by the provider if missing; that it may run `git add -A` in a lane.
- **About the software-development Mission:** one prompt file per WP; code as output (a WP with no commit
  is a failure: `_commit_implementation`); review as a pass/fail gate; subtasks marked with
  `spec-kitty agent tasks mark-status`. A research or documentation WP whose output is not a commit would
  be refused as "implementation produced no committable changes". **[Interpretation from code]**

### 2.4 Tests

- 139 unit and conformance tests pass. They assert, among other things, that the autonomy flags *are* on
  the command line (`tests/test_agent_invokers.py`, cited by Clockwork l.35/43/123), i.e. the suite
  preserves the integrity finding as intended behaviour. **[Observed]**
- Conformance fixtures still carry `api_version` 1.3.0; one e2e test hard-asserts the host is 1.3.0 and
  fails on every Core revision on disk (fails on RC9 **[Run]**; main and `core-sg` serve 2.0.0 **[Observed]**).
- The deterministic e2e suite is genuinely useful capital: it seeds a minimal project, drives the real host
  through claim, review, rework and block, and reads Core's status log. It is the cheapest existing
  behavioural check of the `orchestrator-api` WP lifecycle from outside Core. **[Interpretation]**
- It does not test landing; had it, it would have found the `REVIEW_NOT_INDEPENDENT` refusal.

### 2.5 Coupling to Core's interface, across the three revisions

| | rc9 `5876f31f` | main `eacde182` | `core-sg` in flight at `47def1b9` |
|---|---|---|---|
| `CONTRACT_VERSION` (`orchestrator_api/envelope.py`) | 1.40.0 | 2.0.0 (removes `specify`'s `origin_binding`) | 2.0.0, ledger entry rewritten: also withdraws `answer-decision` and `next --answer/--decision-id` (ruling (c), 20 December) |
| `orchestrator_api/` lines | 6,491 | 6,495 | 6,216 |
| Verbs in `_COMMAND_TABLE` + 3 decorated | 27 | 27 | 26 |
| `wp_lifecycle.py` (all eight verbs the loop uses, except the three reads) | — | identical to rc9 | identical to rc9 |
| `BANNED_FLAGS`, policy validation | present | unchanged | unchanged |
| Orchestrator handshake (floor 1.3.0) | passes **[Run]** | passes **[Observed]** | passes **[Observed]** |
| Docs "supported automation model" | yes | yes | yes |
| `orchestrator_api/` diff vs rc9 | — | `envelope.py` only | `_common.py`, `commands.py`, `decision_verbs.py` (−277), `envelope.py`, `runtime_next.py` |

Status-layer changes in `core-sg` relevant to the loop: `status/models.py` now refuses float and non-string
`wp_id` and non-boolean `release_runtime_claim` on read (Events contract alignment); `lanes/lane_packs.py`
deleted (−93). Neither touches a field the Orchestrator writes. Whether governance removal in `core-sg` stops
`mission-state` or `list-ready` in a project with no supplied Mission Type remains unestablished (Clockwork's
open hypothesis; not run, by instruction). **All `core-sg` statements: in flight at `47def1b9`.**

**[Interpretation]** The coupling is narrow (eight verbs) and stable at the verb level, but semantically
deep: lane names, edge choices, the review-result shape and the actor model. A definition-driven lifecycle
(D8) would break the Orchestrator's loop at the semantic level even if every verb survived. The major bump to
2.0.0 passes silently, which is the wrong failure mode for a client.

### 2.6 Candidate dispositions (the delegate's; none recommended as a decision)

For the repository as a whole:

| Disposition | What it would mean | Argument against |
|---|---|---|
| **Retire** | Stop providing it; correct Core's docs that call it supported | Loses the only external, tested driver of the WP lifecycle; Core's documented "supported automation model" would have no implementation, so the docs must change too |
| **Retain as is** | Keep 0.1.3 as an unsupported driver | Ships a declaration Core records as true and is not; produces Missions RC9 refuses to land; the docs keep promising it |
| **Adapt** | Make policy true (derive from argv or drop autonomy flags, matching Core's own skill), record performer identity per role (`--actor` per agent, profile, model), route review through a structured verdict from a reviewer prompt, go via `approved`, call accept/consolidate or stop honestly, cap the major version | Every fix binds it tighter to Core's incumbent lane model, which D8 directs Core away from; it re-implements in software what `spec-kitty-implement-review` already carries as guidance; no owner commitment ("not a 4.x commitment") |
| **Keep as a reference** | Read for the boundary pattern: subprocess-only access, envelope parsing, no host imports, AST boundary test | A reference that is not run decays; its boundary was not honoured for git (it commits) |
| **Replace** | An agent with `spec-kitty-implement-review` (exists) as the realisation of the single-Mission loop | Guidance is not repeatable; False Dawn shows guidance consulted thinly; unattended overnight runs are what the Orchestrator offered and an agent session does less reliably **[Hypothesis]** |

For separable parts:

| Part | Candidate | Argument against |
|---|---|---|
| Harness launch table (`agents/`) | **Extract** as a launcher library with latitude declared from what is passed, or **retire** in favour of harness-native subagent spawning | Harness CLIs change flags often (Catception's drift); a table of eleven argv builders is maintenance with no owner |
| Process supervision, retry/fallback, concurrency, run lock | **Extract** or **retain** as reference; generic | Small (~500 lines) and commonplace; extraction cost may exceed value; timeouts-by-age conflict with the five rules unless re-framed as observations |
| `HostClient` envelope parsing + error map | **Retain as reference**/**compose** into any future client of Core's interface | Only useful if Core's interface keeps the envelope (Option A) or a successor adopts it (Option B) |
| The loop (`loop.py`) | **Retire** or **replace** by guidance | It is the incumbent methodology in code: the entanglement K5 describes (handover §5) |
| Deterministic e2e suite and fixtures | **Extract** into an interface qualification check, whichever option | Fixtures pin 1.3.0 and Core's incumbent lanes; would need regeneration from Core's contract |
| `orchestrator-api`'s policy declaration (Core side) | **Adapt** (make it verifiable or say it is unverified) or **retire** | Hidden Treasure CC-10: "recorded, not verified"; removing it loses an audit field some may rely on |

---

## 3. Reconciliation with Clockwork

| Clockwork finding | Re-check here | Where the current reference stands (as amended 20–21 December) |
|---|---|---|
| Declared policy `dangerous_flags=[]`, `network_mode="none"` vs autonomy flags at launch; Core checks only the declaration (`execution-traces.md` "Policy declaration and autonomy flags"; archaeology §10 "integrity finding … held") | **Confirmed at source** (`orch:cli/main.py::_DEFAULT_POLICY`, `agents/claude.py`, `codex.py`; `rc9:orchestrator_api/envelope.py::BANNED_FLAGS`) and **confirmed at run time**: the recorded `policy_metadata` on every event says `dangerous_flags: []`, `agent_family: "claude"` even for codex-performed work. Extended: Core's own skill forbids the same flags | Held as an integrity finding against a non-committed component (Operator, 20 December). ADR-0009 and UCap-27 ("what an assurance claim means") bear on it. No reference page decides it |
| Review passes on an exit code under one actor; Core cannot tell (archaeology §4) | **Confirmed at source** and **[Run]**. **Changed:** a reviewer crash is recorded as `changes_requested`, so the verdict is wrong in both directions | Operational-coordination responsibility "What a performer reports is evidence. It is never authority to move on" (draft page, Candidate). D8 (Decided): Core owns the operational decision and evaluates guards |
| Hypothesis: accept/consolidate would refuse an Orchestrator-driven Mission (`REVIEW_NOT_INDEPENDENT`) | **Changed from hypothesis to reproduced on RC9**: `spec-kitty accept --lenient` refuses with `REVIEW_NOT_INDEPENDENT` after a run with *different* agents for implementation and review. Cause per code: the approver is read from the transition into `approved`, which never happens, and the actor is one identity | **A documented "supported automation model" ends in a refusal on the released instrument.** Per the Operator's disposition of 20 December (escalate "demonstrated, consequential defects affecting supported consumer journeys"; the Orchestrator "not a 4.x commitment"), whether this is a docs defect in a supported journey is for the lead to route. I file nothing |
| Core's docs call it "the supported automation model" | **Confirmed at all three revisions**, including `core-sg` (in flight), `doc_status: active` | Discrepancy held (archaeology §10). Not resolved by Saving Grace as far as `47def1b9` shows |
| Handshake passes at all three; no major ceiling | **Confirmed**; RC9 **[Run]** | — |
| `wp_lifecycle.py` identical at three states; only `answer-decision` withdrawn on the lane | **Confirmed** by diff at `core-sg` `47def1b9` (Clockwork read the lane at `059b20c3`) | Ruling (c) of 20 December |
| Never accepts or consolidates; dead `merge_mission`; prints nonexistent `spec-kitty merge`; README names `.yaml`, code reads `.toml`; `abort` stops nothing | **Confirmed at source**; `abort` behaviour exercised by the e2e test **[Run]** | — |
| e2e tests assert host 1.3.0 | **Confirmed by running**: the only failing test | — |
| "No orchestration was driven" (limit) | **Lifted** for the deterministic suite on RC9 | — |
| Treats `blocked` as terminal; Core's terminal set is `{done, canceled}` | Confirmed at source (`loop.py` `terminal_lanes`) | D8: terminal outcomes come from the definition |
| Overlap table: who decides the next WP, claim, verdict, takeover | Confirmed; `split-brain` reading in §2 adds the reviewer-crash case | D8 responsibility table: executor determines next moves and evaluates guards |
| Higher-level coordination carried by actors; "neither need nor sufficiency of software is shown" (archaeology §8) | Not re-checked as a measurement; nothing new contradicts it. Added: the same coordination is now distilled in Open Packs procedures (1.5) | Handover §5 (draft, consolidated 21 December): "Understanding permits automation; it does not oblige automation." Logical architecture, quoting the Architect's disposition of 19 December: "No compulsory central runtime orchestrator is implied" |
| Fields `mission-state` produces; whether `in_review → done` is projected as approval | Partly settled: for landing it is *not* (accept reads `approved`) **[Run]**. `mission-state` fields not traced | — |
| Governance removal may stop the verbs without a supplied Mission Type | **Not re-checked** (no run against `core-sg`) | Checklist, section 6 |
| Cloud Kitty comparison is limited (different grain) | Agreed; see section 5 | Scoping answer 3: observational evidence |

---

## 4. External systems (restated from Clockwork; not re-researched)

Current standing of all four, by the Architect's ruling of 20 December, as recorded on
`candidate-relationships.md`: **architectural reference**; "No officially supported integration is
established." Prospective uses are preserved separately. The three relationships: architectural reference
(read, nothing depends on it), independent contractual interoperability (two independent things meet through a
published contract; needs a contract of ours that is one), officially supported integration (none). No
adoption is proposed here.

| System | Clockwork's qualified finding | Relationship now | Bears on needs (section 1) |
|---|---|---|---|
| **Kestra** | YAML-flow orchestrator; shows two separate guards on recursion, a durable wait for a person; its plumbing is declared inside its flows, so taking plumbing without semantics "is not cleanly achievable"; as our coordination's realisation, our lifecycle would "exist twice" | Architectural reference; conceivable only as one environment's instrument, outside any ecosystem relationship | 1.3 (recursion guards), 1.4 (triggers, retries, waits), 1.6 (what an engine's conveniences cost against the five rules) |
| **Garrison** | One person's agent-subprocess orchestrator; worked rationale, outbox-and-listen activation, capacity, scoped environments, sealed tool surface; "resembles the dispatcher-and-delegate part of Cloud Kitty"; guarantees rest on its own persistence; completion is the performer's own statement | Architectural reference; nothing speaks for more | 1.1 (sealed tool surface vs the Orchestrator's open flags; completion-by-self-report is the same flaw as exit-code review), 1.2 (supervisor and short-lived agents), 1.4 (activation, capacity) |
| **Muster, static Spec Kitty adapter** | Validates agent profiles against a schema pinned by commit and digest, differing from RC9's | Architectural reference "for now"; would be independent contractual interoperability only if the profile schema is offered as a contract (Keystone D1, open on that point) | 1.5 (profiles are how agent-mediated coordination casts performers: `adversarial-squad-deployment` "profile-LOADED") |
| **Muster, behavioural research** | How a checking tool guards against its own false assurance: controls that must fail, markers on replayed results, a register of its own gaps | Architectural reference | 1.6 (any deterministic check must not become false assurance, as the Orchestrator's tests that assert the flags did); 1.1 (assurance claims, UCap-27) |
| **Studio** | Web components for Mission screens; pins a status contract not on Core's main, with lanes and phases as closed lists | Architectural reference "for now"; prospective independent presentation consumer (the Architect's ruling preserves this) | 1.2 (progress observation by independent consumers); a closed lane list would conflict with D8's open vocabulary |

Clockwork's note that Muster and Garrison share an origin (`@garrison-hq/muster`), so "the four are closer to
two sources than to four", is kept.

---

## 5. What bears on the A-versus-B comparison

**Provided in Core, whichever option** (the delegate's reading of D8, Decided, and the logical architecture):

- Transition legality, including the review-independence check at landing. Core's
  `_independent_reviewer_confirmed` is the one guarantee in this area that is deterministic, current and
  demonstrably effective (it refused the Orchestrator's Mission). Under Option A it is retained; under B it
  must be re-provided against definition-declared roles, not hard-coded lane names.
- The in-lock dependency guard, on every edge into implementation (#8382).
- Claim and exclusivity, takeover by attributed decision, no closure by age.
- A programmatic surface for external drivers and agents that versions honestly. **Observation:** Core's
  `orchestrator_api/` is ~6.2–6.5k lines and 26–27 verbs; the only known external client uses eight.
  Option A carries the whole surface and its tests (by file name, 64 test files, ~20k lines, include
  `orchestrator` at rc9; not all are this interface). Option B could begin from the eight, from Core's
  envelope discipline and version ledger, and from the Orchestrator's fixtures and e2e harness as
  recoverable verification capital. Whether other clients (agents via `spk-integrate-orchestrator-api`,
  CI) use the other verbs was not established.
- Recording a performer's identity distinct from the coordinator's, and a declared latitude Core can at
  least label as unverified.
- Under both options the loop's semantics move to the definition (D8). The `orchestrator-api` verbs
  `start-implementation`, `start-review` and the for_review commit gate are lane-named; under A they must
  be adapted to definition-supplied states; under B they are not reproduced as such.

**Outside Core, whichever option:**

- Launching and supervising performers (the harness, or a driver); bounding their latitude.
- Coordination of several performers and undertakings, across repositories; the fleet record; collision
  avoidance; relaying steers and reports; delegation links (1.2, 1.3).
- Any external driver like the Orchestrator. The responsibility allocation of 21 December says Charter
  "does not own every consumer's … orchestration", and Core "executes work on supplied definitions";
  neither places multi-undertaking coordination in Core. "No compulsory central runtime orchestrator is
  implied" (the Architect's disposition of 19 December, as `logical-architecture.md` and `open-decisions.md` quote it).

**Needing no software, on present evidence:**

- Decomposition, sequencing across undertakings, independence judgements, commissioning (Living
  Blueprint §7; False Dawn M1).
- Land-only-after-checks: a repository setting.
- The single-Mission implement-review loop already has a guidance realisation that respects Core's rules
  (`spec-kitty-implement-review`).

**Observational evidence, not prescribed architecture** (scoping answer 3). The dispatcher/specialist/lander
arrangement in Cloud Kitty, and this very session (an Operator commission relayed by a dispatcher, a research
lead delegating six-part briefs to profile-loaded delegates with a common brief by reference, reports returned
as evidence for synthesis), already realise coordination of multiple performers, delegated fulfilment two
levels deep and agent-mediated dispatch, with harness tools (`create_session`, `send_message`, subagent
hand-back), Open Packs procedures and the operator. It also carries the recorded costs: relay through one
person, no durable record beyond GitHub and transcripts, continuity by summary, and the failure modes False
Dawn names. It is different work from the Orchestrator's (Clockwork: "different work at a different grain"),
so it does not show the Orchestrator unneeded; and it was not measured.

**What this means for A vs B, as the delegate reads it.** Orchestration and coordination do **not**
discriminate strongly between A and B: the capabilities that must be in Core are few and are transition-level
guarantees (legality, dependencies, claims, review independence, an honest interface), and both options must
provide them. Where they do discriminate: (i) A inherits a 6k-line interface whose semantics are lane-named;
(ii) B must re-provide the landing-independence guarantee and should recover the Orchestrator's e2e harness
and fixtures as qualification assets; (iii) neither option is helped by retaining the Orchestrator's loop,
which is the incumbent methodology in code. **[Interpretation]**

**Bias check.** *Recency:* the REVIEW_NOT_INDEPENDENT reproduction is one fresh, vivid result; it is a
property of one non-committed tool, and should not be read as evidence about Core's quality (the refusal is
Core working). *Confirmation:* I read Clockwork first; the two "changed" rows are where I could disagree and
did. *Status quo / sunk cost:* the Orchestrator's 4k lines and Core's 6k-line interface are spent cost; the
e2e harness is the part with prospective value. *Novelty:* the guidance realisation's apparent superiority
here rests on one skill text, not on observed runs of that skill. A retire-leaning reading of the
Orchestrator is pushed by the integrity findings; the counter is that a 10-test e2e suite against the live
host is rare capital.

---

## 6. Checklist for after Saving Grace merges

Re-read at the merged revision of Core `main` (paths under `src/specify_cli/` unless stated):

1. `orchestrator_api/envelope.py`: `CONTRACT_VERSION`, the ledger comment (one 2.0.0 entry or two?),
   `MIN_PROVIDER_VERSION`, `BANNED_FLAGS`, `parse_and_validate_policy`.
2. `orchestrator_api/commands.py::_COMMAND_TABLE`, `contract_version`, `mission_state`, `list_ready`
   (data keys; the "Pre-flight UX only" note).
3. `orchestrator_api/wp_lifecycle.py`: `resolve_workspace`, `start_implementation`/`_start_implementation`,
   `start_review`, `transition`, `append_history`, `_enforce_for_review_commit_gate`,
   `_transition_requires_policy`, `_refuse_seed_actor_or_fail`; confirm still identical to rc9.
4. `orchestrator_api/experimental.py` and `consolidation.py::accept_mission`/`consolidate_mission` (gating).
5. `status/actor.py::role_for_wp`, `role_for_hop`; `status/review_roles.py::independent_of_implementers`;
   `consolidation/preflight.py::_independent_reviewer_confirmed`; `status/review_result_parse.py`;
   `status/wp_state.py` (`InReviewState.allowed_targets`, `BlockedState`, for #8382).
6. `status/models.py` read-side refusals (the float/`wp_id`/`release_runtime_claim` changes in flight).
7. Where governance was removed: whether `mission-state`/`list-ready`/`start-implementation` need a supplied
   Mission Type or Charter in an ungoverned project (Clockwork's open hypothesis).
8. Docs: `docs/api/orchestrator-api.md`, `docs/guides/how-to/collaboration/run-external-orchestrator.md`
   ("supported automation model"), `docs/guides/tutorials/orchestrator-quickstart.md`.
9. Skills: `assets/skills/spec-kitty-implement-review/SKILL.md` (the no-elevation paragraph),
   `spec-kitty-orchestrator-api-operator/references/orchestrator-api-contract.md`,
   `spk-integrate-orchestrator-api`.
10. Core's `tests/contract/test_orchestrator_api.py` and `tests/specify_cli/orchestrator_api/test_contract_version.py`.

**One small contract check, to run in scratch after the merge (described, not run):**

1. Build the merged Core into its *own* virtualenv under the scratch directory (never over the instrument);
   note its `spec-kitty --version` and commit.
2. Static: for each of the eight verbs, capture `spec-kitty orchestrator-api <verb> --help` and compare the
   option names the Orchestrator sends (`orch:host/client.py`, `orch:loop.py::_call_transition_direct`)
   with those accepted; diff the `data` keys of a live `contract-version`, `mission-state` and `list-ready`
   against `tests/conformance/fixtures/*_success.json` (pydantic models in `orch:host/models.py` decide what
   is required).
3. Behavioural: in the existing scratch copy of the Orchestrator, run
   `SK_ORCH_E2E_SPEC_KITTY_BIN=<that build> pytest tests/e2e -m "e2e and not real_agents" --basetemp=<scratch>`.
   Expected: the `1.3.0` assertion fails as on RC9; everything else should pass if the WP lifecycle is unchanged.
4. Landing: in one finished project, `spec-kitty accept --mission 099-orchestrator-e2e --lenient --json` with
   the merged build; expect `REVIEW_NOT_INDEPENDENT` unless the independence rule changed.
5. Ungoverned project: repeat step 3 with no Charter configured, to settle Clockwork's open hypothesis.

Cost: under 15 minutes of machine time; touches nothing outside scratch.

---

## Limits

- Real-agent e2e tests were not run (no credentials; out of scope). The fake agents exercise the contract,
  not agent behaviour; the autonomy flags were not observed on a real argv at run time, only in source and in
  the invokers' unit tests.
- `mission-state` output fields, `executor.py::ensure_working_dir`'s detached-worktree fallback and the
  timeout-kill path were not traced beyond Clockwork's reading.
- Open-kitty/spec-kitty#8382 and the Orchestrator's own issues were not read.
- The accept probe used `--lenient` on a minimal fixture; a fully conforming Mission was not built. The
  refusal code and message are unambiguous, but other refusals could have masked it had they come first.
- Wayfinder sources read in part: `logical-architecture.md` and `open-decisions.md` by search;
  `standing-orientation`, `front-door`, `open-channel`, `pawl-and-claw`, `productivity-stack` by search for
  coordination content only. Pawl and Claw bears only indirectly: deterministic ratchets in Core cost little
  friction (its verdict), which weakly supports cheap deterministic checks over services.
- Counts of Core test files are by file name.

## Open Packs artefacts used, and how useful they were

- `foundation/tactics/analysis/split-brain-authority-detection` (open-packs `d62f6a7`): applied informally to
  "who decides the review verdict" and "diff durable truth against reported truth" (declared policy vs argv;
  recorded verdict vs reviewer crash). Useful as a lens; its vocabulary (epochs, regions) is distributed-systems
  shaped and needed translation to agent coordination.
- `foundation/tactics/analysis/safe-to-fail-experiment`: shaped the accept probe (hypothesis stated first,
  scratch-isolated, negative result acceptable). Useful; thin on how to record the result for others.
- The coordination procedures in section 1.5 were read as *evidence* (what is already distilled), not
  followed. As evidence they were the most useful source in this task. Shortcoming observed: they are
  Spec Kitty-maintainer shaped (`internal` pack, PR-and-runner vocabulary) and say little about delegation
  links or returning outcomes as evidence; `commission-by-reference` and `rehydrate-an-undertaking` are the
  generic ones.
- `forensic-repository-audit` was not applicable: the Orchestrator clone has one commit.

---

# Post-merge: the merged baseline (B1, e7ad884e)

*Added 21 December 2026, after Saving Grace merged. Everything above is as first written; where this
section differs, this section holds. B1 = Core `e7ad884e` (`core-b1`, read) and its build (reports
4.0.0rc10, run). Orchestrator `55df93b`, source unedited. Labels as above. Paths under `src/specify_cli/`
unless stated.*

## Correction to the record above: the cause of `REVIEW_NOT_INDEPENDENT`

The refusal is real and reproduces on B1. **One of the two causes I gave for it is wrong.** I wrote (§2.3,
and two rows of §3) that Core reads the approver from the move into `approved`, which the Orchestrator never
makes, and that `in_review → done` is not projected as an approval. I had read
`consolidation/preflight.py::_independent_reviewer_confirmed` but not the helper beneath it.
`_enters_lane` (l.625) says: "an unforced ``in_review -> done`` also enters ``approved``." The file is
byte-identical at RC9 and B1. **[Observed]**

I then ran controls: the same Core verbs on the same fixture, driven by a script in place of the
Orchestrator, changing one thing at a time. **[Run]**

| Implementer and reviewer identity | Final move | Host | Refused for independence? |
|---|---|---|---|
| one (the Orchestrator itself) | `in_review → done` | RC9, B1 | **yes** |
| one | `in_review → approved` | B1 | **yes** |
| distinct | `in_review → approved` | RC9, B1 | no |
| distinct | `in_review → done` | RC9, B1 | **no** |

**The single recorded identity is the cause. Skipping `approved` is not.** In the last row on B1, after
filling the fixture's acceptance matrix and missing `meta.json` fields, `accept` recorded `accepted_at`; it
then exited 1 on an unrelated fixture gap (no `mission_id` for a later stamp).

**This error may have travelled.** B1's `run-external-orchestrator.md`, `orchestrator-quickstart.md` and
`build-custom-orchestrator.md` state both causes, and say a provider "must record … a move into `approved`".
They cite the same versions and commit as my probe, so they may rest on my report: I have not established
that, and they should not be counted as independent confirmation. That part of the published text does not
match Core's behaviour at accept. The guide's conclusion (experimental, unqualified, acceptance refuses) stands.

## Checklist results

| Item | RC9 | B1 | Result |
|---|---|---|---|
| `CONTRACT_VERSION` | 1.40.0 | 2.0.0 (two ledger notes under 2.0.0: `origin_binding`; ruling (c)) | changed |
| `MIN_PROVIDER_VERSION`, `BANNED_FLAGS`, policy validation | 0.1.0; four flags | the same | same |
| Verbs (from live `--help`) | 27 | 26 | changed |
| `answer-decision` and its five error codes | present | withdrawn, "No replacement is offered" | **gone** |
| `next` | has `--answer`, `--decision-id` | both removed; `decision_required` kind and four fields removed, per the ledger | changed |
| The other 25 verbs' option names | — | identical | same |
| `specify` success data | documents `origin_binding` | field removed | changed |
| `accept-mission`, `check-prerequisites` failures | — | may add `definition_error_code` | changed (additive) |
| `wp_lifecycle.py` | — | byte-identical | same |
| `experimental.py` gating | — | byte-identical | same |
| Independence check: `consolidation/preflight.py`, `consolidation/wp_evidence.py`, `status/review_roles.py`, `status/actor.py`, `status/review_result_parse.py` | — | byte-identical | same |
| `status/wp_state.py`, so the `blocked → in_progress` edge (#8382) | no guard | byte-identical | same |
| `status/models.py` | coerces | refuses float and non-string ids on read; nothing the Orchestrator writes | changed |
| Agent skill `spec-kitty-implement-review`: no-elevation rule | present | present; skill moved to `assets/skills/` | same rule |
| Docs: "the supported automation model" | present | removed (below) | **gone** |
| Ungoverned project, no Mission Type supplied: do the Orchestrator's verbs work? | yes | **yes** [Run] | same; Clockwork's open hypothesis is not borne out |

**What the guide now says** (`docs/guides/how-to/collaboration/run-external-orchestrator.md`): "Status for
4.0.0: experimental and unqualified. The external Orchestrator is **not a supported automation route for Spec
Kitty 4.0.0**. No release of `spec-kitty-orchestrator` has been verified as compatible with this release, and
the one checked cannot bring a Mission through acceptance." "That requirement is not relaxed for the external
Orchestrator, and no attestation lifts it." "The Orchestrator's future role, and the technology chosen for it,
belong to a later architectural assessment, not to the 4.0.0 release." It commits instead to "the host
contract, `spec-kitty orchestrator-api`". The old steps remain under "Historical workflow (unverified on
4.0.0)". Residual drift: `build-custom-orchestrator.md` l.95 and l.141 still show `merge-mission`, which no
revision here registers.

## The contract check

**Static.** All eight verbs the Orchestrator uses exist on B1 with identical option names, and the code behind
the five that carry work-package state is byte-identical. No withdrawn verb, option or field is one it uses.

**End-to-end suite, B1 as host: 9 of 10 deterministic tests pass; 1 fails.** Two invocations: the first
reached my 580 s limit after nine tests, and I ran the tenth separately. The one failure is the assertion
`'2.0.0' == '1.3.0'`; the same test failed on RC9.

- **Setup did not fail**, contrary to what the brief expected. The harness writes its Mission files directly
  and calls `finalize-tasks`; it never calls `agent mission create`, which is where Core requires a supplied
  definition. A Mission created the ordinary way was not tested.
- **With the definition supplied** (`spec-kitty mission-type record` with the Open Packs `software-dev`
  directory, before the loop; no Orchestrator source edited), the run also reaches `done`.
- **[Interpretation]** The work-package loop behaves the same with a recorded definition and with none. On this
  path the definition does not drive the lifecycle. That bears on §5A more than on the Orchestrator.

**Acceptance probe.** Refused with `REVIEW_NOT_INDEPENDENT` on B1 in every Orchestrator run: with no
definition, with one recorded afterwards, and with one recorded first. The recorded events still say
`dangerous_flags: []` and `agent_family: "claude"`, including where codex implemented.

**Version check.** Confirmed: it passes silently against 2.0.0 ("Host contract version: 2.0.0", then the run
starts). A floor of 1.3.0 with no ceiling gives no signal for a major change. Harmless this time, because
nothing removed was in use.

## What this means for the candidate dispositions (observations; the recommendation is the lead's)

- **Nothing in Saving Grace broke the Orchestrator, and nothing repaired it.** It runs to `done` and is refused
  at acceptance, exactly as on RC9.
- **Adapt looks cheaper than I said, for acceptance only.** Recording a separate identity per role is what the
  controls show is needed; routing through `approved` is not. The untrue policy declaration, the exit-code
  verdict, the implementation prompt given to the reviewer and the tie to Core's fixed lanes all remain. Giving
  the reviewer a distinct label would satisfy Core's check **without making the review real**: the check compares
  recorded identities, not whether a review took place.
- **Retain as is** loses its main support: Core no longer documents it as a supported route.
- **Retire** loses one argument against it: the documentation already stands without a supported implementation.
- **Keep as a reference**: Core now warns "Do not copy its review step."
- **Extracting the end-to-end harness** gains support: unedited, it qualified the merged baseline's
  work-package interface in about ten minutes. It needs its version assertion changed and a landing step added.
- **A versus B:** unchanged. The independence check and the eight-verb interface came through the demolition
  intact, so they are available to either option.

## Limits of this section

- Agents were fakes; real harness flags were not observed at launch.
- Every probe used `--lenient` on a one-package fixture. A complete landing was not achieved in any case.
- `consolidate` was only dry-run, and only for the distinct-identity control. Its independence check was read
  (same function), not triggered.
- Option names were compared, not types, defaults or help text. `resolve-workspace` was compared but I did not
  confirm that the suite exercises it.
- Evidence: `prep/orch-scratch/b1/` (`verbs.py`, `probe.py`, `probe-*.log`, `e2e-bare*.log`).

## Second correction (added while drafting the page)

§2.2 step 10 says the Orchestrator recovers its own interrupted reviews on restart. Against RC9 and B1 it does
not. Core's `mission-state` returns `last_actor: null`, and the recovery matches on that field. **[Run]** on
both: a work package left in `in_review` under the Orchestrator's actor ends in "Orchestration stalled".
**[Read]** The only mention of `last_actor` in Core's source is `orchestrator_api/commands.py::mission_state`
reading it from the snapshot; nothing writes it. Logs: `probe-orphan-*.log`.
