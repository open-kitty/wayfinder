---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: five history questions on the boundary with Clockwork"
description: "A delegate's answers to five history questions from Operation Clockwork's follow-up about mechanisms that survive in Core. Evidence, kept as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, clockwork, research-gates, events]
related:
  - research/operation-ancestral-debt-2026-12
  - research/operation-clockwork-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** Operation Clockwork's follow-up,
> the parallel session studying what survives in Core, asked this research
> five history questions about surviving mechanisms: what wrote the events
> two research gates wait for; where the rule that marks a review rejection
> as forced came from; whether a Mission closure event ever existed; whether
> the earlier definition hash was verified; and when Core's status reducer
> moved to the Events library. One delegate of the research session answered
> them on 22 December 2026, after the draft was published, in about
> twenty-five minutes of work. Its text is unchanged; only the front matter
> and this note are added.
>
> The session spot-checked the dated commits of the first, second and fifth
> answers and that no code on Core's main writes the two event rows. Nothing
> else here was verified or reviewed, and none of it is used on the other
> pages. The delegate shares the session's harness and model family: not
> independent corroboration.
>
> **A qualification from the asking session, on the fourth answer.** The
> drift check is still in the code and still blocks on a difference, but
> Operation Clockwork's follow-up reports, from its own reading and a
> governed run at Core `fc3e5231`, that for a run started from a recorded
> definition the path the check is given names no file, so the check is
> skipped and no drift is reported. "Still verified at main" therefore
> holds for the mechanism and for the frozen copy on the query path, and
> not, in practice, for a recorded definition. That is that session's
> finding ([its record](../../operation-clockwork-follow-up-2026-12/README.md))
> and was not re-checked here.
>
> Paths that begin
> `/tmp/claude-0/s/180076782443/scratchpad/` are the session's scratch
> space, which no longer exists.

# Boundary questions from the surviving-machinery session — history answers

Scope: five bounded history questions, answered from Core's history at
`/home/user/open-kitty/spec-kitty` (`origin/main` = `4be28dbbb2`), Open Packs
(`origin/main` = `c29d6da3`), the Wayfinder working tree and Core's GitHub API (read-only,
responses under `/tmp/claude-0/s/180076782443/scratchpad/gh/`). Read-only throughout; nothing
checked out, committed or posted. Saving Grace = `eacde182..e7ad884e`. Labels follow the
common brief. Roles, not names; agent-profile and tool names in commit subjects are not
repeated. About 25 minutes of work, so each section ends with what was not established.

Side effect to disclose: two pickaxe searches in the blobless Open Packs clone fetched
blobs on demand and triggered git's automatic background repack there. No ref, index or
working-tree file changed.

## Q1. Research gates that cannot pass: who wrote `source_documented` / `publication_approved`?

**Answer.** *Never had a command writer; the agent was told, loosely, to "emit" the event.*
No revision of Core on `origin/main` contains code that writes a `source_documented` row or
a `gate_passed`/`publication_approved` row. The gates date from the Mission DSL of
9 February 2026; the only instruction is prose added in April and July 2026 ("emit (or let
your harness emit)", "record … through your harness's review mechanism"), which names no
command and never says "append a JSON line". That prose left Core for Open Packs on
19 October 2026, two months before Saving Grace. Saving Grace deleted no writer and no
instruction; it kept the two readers and the two gates and deleted tests and the old
research templates (which never mentioned the events). The gap was recorded in Core at
least three times before the removal (April, September, December).

### Dated evidence
| Date | Commit / record | What |
|---|---|---|
| 2026-02-09 | `c725036d21` spec(037) | **[Historical record]** `kitty-specs/037-mission-dsl-foundation/spec.md:77`: "guard requires `event_count("source_documented", 3)` — at least 3 sources documented"; `:56`: "**When** a GatePassed event has been recorded for "review_approved"" — the recording party is not named. `:84`: `emit_event` is "a thin boundary for Phase 2 integration". |
| 2026-02-09 | `cf6a6a697d`, `94114bf296` | **[Observed]** guard compiler (`mission_v1/guards.py`: `event_count`, `gate_passed` read `<feature_dir>/mission-events.jsonl`) and `src/specify_cli/missions/research/mission.yaml:44,54` with the two guards. Gates introduced here, by Mission 037. |
| 2026-02-24 (v2.0.0) | `src/specify_cli/mission_v1/events.py` | **[Observed]** a generic `emit_event(type, payload, …)` exists; its only callers emit `phase_entered`, `phase_exited` (`runner.py:72,88`) and `MissionNextInvoked` (`next_cmd.py:75`). It writes `{type, timestamp, mission, payload}`; the `gate_passed` guard reads `entry.get("name")` at top level (`guards.py:~143`). So even a call through this function could not satisfy the publication gate: writer and reader shapes disagree. |
| 2026-04-26 | `5828ac4783` (PR #804; Mission `research-mission-composition-rewrite-v2-01KQ4QVV`, issue #504) | **[Observed]** readers `_count_source_documented_events` / `_publication_approved` added to `runtime_bridge.py`; step contracts say "emit source_documented events for the run engine" and "The `publication_approved` gate is emitted by the run engine, not by this [contract]". No run-engine code emits either. |
| 2026-04-26 | same commit, `mission-review.md:161-165` | **[Historical record]** "RISK-3 (LOW) … a separate JSONL file that is currently not produced by any active runtime path I could identify in 5 minutes of grepping. If no surface in the codebase emits … then those two guard branches will *always* fail closed … operators have no on-ramp to populate the file". Recommendation: wire an emitting surface, re-point to `status.events.jsonl`, "or (c) document the emitter pattern operators must use". "Not a blocker for this mission because (i) the smoke only required advancing through `scoping` and `methodology`". |
| 2026-04-26 | issue #802 (closed, not planned, same day) | **[Historical record]** the integration walk "simulates research integrity guard rejection … by patching `StepContractExecutor.execute()`" rather than firing the predicates. |
| 2026-07-17 | `867a414a94` | **[Observed]** step prompt `…/research/gathering/prompt.md`: "Emit (or let your harness emit) a `source_documented` event for each accepted source; do not rely on the CSV row alone"; output prompt: "record the `publication_approved` gate event through your harness's review mechanism". First and only agent-facing instruction; it names no mechanism. |
| 2026-08-18 | `ebbd860b6a`, `75dc77bb42`, `f9d9d895b5` (Mission `docling-graph-kitty-specs-01M0A0FG`) | **[Observed]** the one research Mission in Core's history that passed both gates. Its `mission-events.jsonl` has runtime rows in the writer's format (spaced JSON, `payload`, microsecond timestamps) and at least 20 `source_documented` rows in a different format (compact JSON, `source_id`, `actor`, timestamps `10:00:00Z`, `10:00:01Z`, … one second apart), placed before a `MissionNextInvoked` row with `decision_kind: "blocked"` at 10:25:46. The `gate_passed` row was committed alone under "chore: record research publication gate" and carries reviewer and digest fields that no reader consumes (the reader checks only `type` and `name`). **[Candidate explanation]** rows written by the agent directly, not by a command; refuted if a tool that emits that compact shape is found. |
| 2026-09-07 | `2f4659c2b5` | **[Observed]** Mission DSL v1 runtime (guard compiler, runner) retired; the Python readers in the runtime bridge stay, as does `mission_v1/events.py` for `MissionNextInvoked`. |
| 2026-09-11 | issue #4221 (open) | **[Historical record]** "`emit_event('gate_passed', {'name': 'publication_approved'}, …)` writes `name` under `payload`, but … `_publication_approved` reads `entry.get('name')` at the top level. No supported source/gate authoring CLI was discoverable." Wanted: "a documented supported way to record source evidence and a real publication review without private Python calls." Narrowed 2026-11-12: content half moved to Open Packs issue 239; Core keeps "runtime guards, the `gate_passed` writer/reader schema, a supported evidence/verdict CLI". |
| 2026-10-14 | Open Packs `ab21a1b9` | **[Observed]** prompts and contracts seeded into Open Packs "from core". |
| 2026-10-19 | `3f6ef61fc3` (#6451) | **[Observed]** packs sourced from Open Packs at a pin; instruction text leaves Core. At `v4.0.0rc9` and `eacde182`, `git grep` in `src` finds only the three reader files. |
| 2026-12-21 | Saving Grace: `35d35f6baf`, `76775a11e1` | **[Observed]** readers and gates kept (`runtime_bridge_cores.py:586,593` at main). Deleted: `tests/runtime/test_bridge_composition.py` (1,189 lines), `tests/specify_cli/next/test_runtime_bridge_research_composition.py` (462), `tests/research/test_research_plan_missions_integration.py` (457), `src/specify_cli/missions/research/**` (templates, no event text). An Open Packs fixture copy of the prompts was added under `tests/_support/fixtures/open_packs/138e9173…/`. |
| 2026-12-22 | issue #8454 (open) | **[Historical record]** "A1. `research` needs events that no command writes … cleared only after three `{"type": "source_documented"}` lines were appended by hand". Operator ruling quoted there: "This is not acceptable behaviour for a stable release." |

- **(a)** **[Observed]** at `eacde182`: no writer in `src`, `tests` fixtures aside.
  `src/specify_cli/cli/commands/research.py`, `src/specify_cli/validators/research.py` and
  `src/specify_cli/missions/research/**` do not contain either string. The only writer to
  `mission-events.jsonl` is `MissionNextInvoked` (`runtime/next/next_invocation_lifecycle.py:474`).
- **(c) tests.** **[Observed]** every test at `eacde182` that passes the gates writes the rows
  in a fixture (`tests/integration/test_research_runtime_walk.py:432-439`,
  `test_runtime_bridge_research_composition.py:85-109`) or monkeypatches the readers
  (`tests/runtime/test_bridge_io.py:1008-1009`). None drives a writer.
- **(d) Open Packs today.** **[Observed]** `packs/foundation/missions/research/steps/gathering.prompt.md:34,82`
  ("follow your harness's event-emission mechanism"), `output.prompt.md:74`,
  `research.mission-type.yaml:295` ("The `publication_approved` gate is emitted by the run
  engine, not by this substep"). No file there mentions `mission-events.jsonl` or a JSON line.
  The "emitted by the run engine" sentence has been untrue of Core at every revision read.

### Counterexamples
- **[Observed]** fail-closed was a deliberate reading at the time: the April review calls it
  "technically the safer behavior" and "preserving v1 semantics, not introducing new gaps".
- **[Observed]** the August Mission passed with real evidence behind the rows (a 25-line
  source register, an independent review verdict); #4221 says "No guard code was bypassed".
  The gate was not empty of meaning, only of a supported writer.

### Not established
- Whether Mission 037's "Phase 2" event store was ever meant to supply these events; the
  spec does not say who records them.
- Who appended the August rows and by what means (inferred from format only).
- Branches other than `origin/main` were not searched for an unmerged writer.
### Commands
```
git grep -l "source_documented\|publication_approved" eacde182   # likewise e7ad884e, origin/main
git log origin/main -S'source_documented' --reverse --format='%cs %h %s'
git log origin/main -G'source_documented|publication_approved' --format='%h' -- 'src/*.py'
git log origin/main -S'let your harness emit' --format='%cs %h %s'
git show v2.0.0:src/specify_cli/mission_v1/events.py ; git grep -n "emit_event" v2.0.0 -- src
git show origin/main:kitty-specs/research-mission-composition-rewrite-v2-01KQ4QVV/mission-review.md | sed -n '161,166p'
git show ebbd860b6a -- '*mission-events.jsonl' ; git show 75dc77bb42
git diff --stat eacde182 e7ad884e -- src/runtime/next tests/research tests/runtime/test_bridge_composition.py
(open-packs) git grep -n "source_documented\|publication_approved" origin/main
curl -sS https://api.github.com/repos/open-kitty/spec-kitty/issues/{4221,8454,802}
```

## Q2. Issue #3307 and `_wire_contract_allows_force_free`

**Answer.** Introduced 15 August 2026 (`7b4f0a63b7`, "fix(#3307)") after ten real
review-rejection events were refused by the hosted ingestion endpoint; the rule asks the
shared Events package whether a backward edge is legal unforced and writes `force: true`
when it is not. The endpoint's client side left Core in two steps (26 August and
14 October 2026, #6164); the rule stayed and was extended in November under a reworded
rationale ("any sync consumer of the log"). Its removal was proposed in issue #8177
(13 December 2026) and decided in principle the same day (the Architect's "Option A");
it is not implemented at `4be28dbbb2`.

### Dated evidence
- 2026-05-18 / 06-14 / 07-19 / 08-05 — **[Historical record]** #3307 body, "Timeline":
  Events PR 33 "establish[es] the four-pair force-required family"; the hosted service
  "implements its ingestion rule against this same doctrine"; Core's FR-015 then makes the
  local state machine accept those edges unforced with evidence — "a **later, unilateral
  change on the CLI side against an already-established shared contract**".
- 2026-08-10 — issue #3307 opened (P0, labels `legacy:sync`, `legacy:hosted`).
  **[Historical record]** "10 real `in_review -> planned` events accumulated locally over the
  last two weeks, all with `force=false`, and all 10 were permanently rejected by the SaaS
  ingestion endpoint". Root cause stated: "two independently-authored `validate_transition`
  functions, same name, opposite answers".
- 2026-08-12 `6552244975` red-first reproduction; 2026-08-15 `7b4f0a63b7` the rule.
  **[Historical record]** commit body: "Fix gates the emit_force decision on BOTH the internal
  FSM and the shared wire contract (_wire_contract_allows_force_free) — force-free only when
  both agree … FSM internals untouched, so no wide blast radius." It also "Reverses the
  FR-015 acceptance tests that asserted the old force-free behavior". No Mission: commits
  are `fix(#3307)` and `fix(landing)`. Closed 2026-08-22.
- 2026-08-26 `66038e2a56`, `522e462a6b` — **[Observed]** sync transport packages removed
  from the CLI. 2026-10-14 `d58e78335b` "refactor(core)!: remove the frozen hosted, sync and
  drain surfaces (#6164)" — touches `status/adapters.py`, `emit.py`, deletes
  `zeitgeist_bridge.py`; does **not** touch `tasks_transition_core.py`.
- 2026-07-27 → 2026-11-08, issue #3010 — **[Historical record]** the forced rewinds raised
  the "hollow review" score; a comment of 2026-08-29 notes "The CLI sets the flag itself."
  Closed by discounting documented rejections from `force_count`
  (`consolidation/preflight.py`), i.e. a compensation downstream of the rule, not its removal.
- 2026-11-03 `c7b0f71045` (#6955), 2026-11-05 `6f3ecf2fbe` (#7080) — **[Observed]** after the
  endpoint was gone, the same contract was applied to three more edges;
  `status/wp_state.py:35-41` at main: "it may not produce an event the shared wire contract
  -- the one any sync consumer of the log enforces -- calls malformed."
- 2026-12-13, issue #8177 (open, P3, milestone "M7 Successor architecture") —
  **[Historical record]** "The comments that justify the deference name "the SaaS ingestion
  endpoint" and rejection "at sync", a transport removed in #6164." Options include
  "Replace the SaaS-era rationale in the comments whatever is decided."
- 2026-12-13 — **[Decision]** by the Architect, recorded in
  `wayfinder/docs/context/architect-confirmation-2026-12-13-option-a.md:40`: "Ordinary,
  legitimate review rejection should not require exceptional force. Preserve applicable
  actor authorisation, reason and review-reference requirements, and assess compatibility
  across consumers." Line 42 adds that "removing the force requirement alone does not
  establish current-state admissibility". #8177 comment of 2026-12-21: "the issue now tracks
  implementing Option A."
- **[Observed]** Saving Grace did not touch `tasks_transition_core.py` or `wp_state.py`.

### Counterexample
**[Observed]** the rule was a proportionate response when written: a real, silent loss of
events, a shared contract that predated Core's change, and a fix confined to one function.
What changed afterwards was the consumer, not the correctness of the August reasoning.

### Not established
The hosted service's and Events' own histories (not local); whether any consumer other than
the removed endpoint ever enforced the rule; the content of the Events draft referred to as
"spec-kitty-events#331".
### Commands
```
git log origin/main -S'_wire_contract_allows_force_free' --reverse --format='%cs %h %s'
git log origin/main --grep='3307' --format='%cs %h %s' ; git show -s 7b4f0a63b7
git log origin/main --grep='6164' --format='%cs %h %s' ; git show --stat d58e78335b -- src/specify_cli/status
git log origin/main -S'the one any sync' --format='%cs %h %s' -- src/specify_cli/status/wp_state.py
curl -sS https://api.github.com/repos/open-kitty/spec-kitty/issues/{3307,3010,6164,8177}[/comments]
```

## Q3. Did a Mission completion or closure event ever exist?

**Answer.** Yes, but only on the hosted-sync path. `FeatureCompleted` (4 February 2026),
renamed `MissionClosed` (6 April 2026), was emitted at merge through the sync emitter, and
`MissionCompleted` (22 April 2026) by the runtime's sync emitter; both emitters were removed
with the sync transport on 26 August 2026 and the last vocabulary went with #6164 on
14 October. Neither was ever one of the types the local lifecycle writer put in
`status.events.jsonl`. The step-named types date from 16–17 May 2026.

### Dated evidence
- 2026-02-04 `a4d7dab12c` — **[Observed]** `FeatureCompleted` in the event factory of the
  sync feature ("Emit FeatureCompleted event (FR-012)"). 2026-04-06 `7428880c4d` renames it
  `MissionClosed` in `sync/emitter.py`.
- v3.2.0 (2026-06-16) — **[Observed]** `cli/commands/merge.py:2914` calls
  `emit_mission_closed(mission_slug, total_wps, mission_id)` after merge cleanup;
  `sync/runtime_event_emitter.py:122` calls `emit_mission_completed`.
- 2026-04-22 `efae5170f8` (#761) — **[Observed]** `MissionCompleted` added.
- 2026-05-16 `498cf69a6f` (#1078) — **[Historical record]** "Persist the full
  project/mission/spec/plan/tasks/WP lifecycle on disk *before* any SaaS fan-out so local
  dashboards and TeamSpace can replay a complete history even when sync is offline …
  `setup-plan` records `SpecifyCompleted` / `PlanStarted` / `PlanCompleted`; `finalize-tasks`
  records `TasksStarted` / `TasksCompleted`". 2026-05-17 `65cd2177fd` (#1067): "defined
  `SPECIFY_STARTED`, but no producer code ever emitted it"; emitted at create from then.
- **[Observed]** `status/lifecycle_events.py` at v3.2.0 names `MissionCreated`,
  `MissionReopened`, `SpecifyStarted/Completed`, `PlanStarted/Completed`,
  `TasksStarted/Completed` — no closing type. `git log -S'MissionClosed' -- src/specify_cli/status`
  finds only the August–September relay bridge.
- 2026-08-26 `66038e2a56`, `522e462a6b` — **[Observed]** emitters and the merge call removed;
  none at `v4.0.0rc1`. Just before #6164, `live_work/capability.py:279` records: "no
  producer: MissionClosed exists in the shared volatile vocabulary with no emitter in this
  repo, and the merge executor records no lifec[ycle]…". Gone after `d58e78335b`.
- **[Observed]** `MissionAccepted` and `MissionMerged` never appear in `src`.

### Counterexamples (qualify "Core has no completion event")
- **[Observed]** at main the run engine still persists and emits `MissionRunCompleted`
  (`runtime/next/_internal_runtime/engine.py:322-326`), in the run's own log, scoped to the
  run, not the Mission record.
- **[Observed]** `MissionReopened` exists at main (`cli/commands/mission_type.py:1470`,
  `status/landing_evidence.py`): a reopening event with no closing counterpart; landing is
  derived instead.

### Not established
Whether the sync emitter's local queue counted as a durable local record of
`MissionClosed`; why no local closing type was added in #1078 (the commit does not say).
### Commands
```
for s in MissionCompleted MissionClosed FeatureCompleted MissionRunCompleted; do
  git log origin/main -S"$s" --reverse --format='%cs %h %s' -- src; done
git grep -n "emit_mission_closed(\|emit_mission_completed(" v3.2.0 -- 'src/*.py'   # none at v4.0.0rc1
git grep -n "MissionClosed" d58e78335b^ -- 'src/*.py'
git show -s 498cf69a6f 65cd2177fd
```

## Q4. Was the earlier (frozen-template) hash verified on read?

**Answer.** Yes, in two places at RC9, and both still exist at main. The frozen template
and its hash are run-level state that Saving Grace kept; the `provenance.yaml` digest is a
second, Mission-level record added on 20 December 2026, and nothing compares it. So the
unverified digest is an addition beside a verified hash, not a verified hash that lost its
check.

### Dated evidence
- **[Observed]** `v4.0.0rc9`, write: `runtime/next/_internal_runtime/engine.py:150-169`
  `_freeze_template` copies the YAML bytes to `<run_dir>/mission_template_frozen.yaml` and
  returns their SHA-256, stored as `snapshot.template_hash` (`schema.py:482`).
- **[Observed]** `v4.0.0rc9`, read 1 (drift): `planner.py:332-345` `_check_template_drift`
  hashes the *live* template file and, if it differs, `plan_next` returns a blocked decision,
  "Template changed during active run. Migration required." It compares the source with the
  recorded hash; it does not check the frozen copy itself, and it is skipped when the live
  file is gone.
- **[Observed]** `v4.0.0rc9`, read 2 (integrity): `runtime_bridge_io.py:963-965`
  (`read_runtime_acceptance_facts`) hashes the frozen copy and raises "Frozen runtime
  template does not match its recorded hash". Added 2026-10-27, `c70231e9a8` ("fix: accept
  completed plan runtimes without fabricated work packages"; no body).
- **[Observed]** the ordinary planning path (`_load_frozen_template`) loads the frozen copy
  without checking its hash, at RC9 and at main.
- **[Observed]** first appearance in Core: `mission_template_frozen.yaml` 2026-03-20
  `a3be0fd141`; `_check_template_drift` 2026-04-25 `fda13faf32` ("internalize runtime,
  consume events/tracker via PyPI"), i.e. the code arrived already written from the separate
  runtime package.
- **[Observed]** main: all of the above survive (`engine.py:131-175`, `planner.py:68-78,108`,
  `runtime_bridge_io.py:700-701`). `runtime/next/mission_definition.py:505-516`
  `freeze_definition` writes `{"id", "sha256": definition.digest, **provenance}` to
  `kitty-specs/<mission>/mission-type/provenance.yaml`; `frozen_definition` (`:545-556`)
  reads the file back into a string map and compares nothing. Introduced 2026-12-20
  `5b9a99c383` (#8334). The digest is also shown in the prompt header (`:586`) and in
  `design/context.py:159`.

### Not established
The stated need for the original hash: its design predates internalisation and lives in the
runtime package's history, which is not local. The one Core record found
(`docs/archive/plans/engineering-notes/runtime_and_state_overhaul/13-dialectic-mission-vs-missionrun.md`,
2026-06-03) only lists `template_hash` as "Run-only state". Whether any code outside
`src/runtime/next` and `src/specify_cli/design` reads `provenance.yaml`'s `sha256` was
checked by grep on `provenance.yaml`, `.digest` only.
### Commands
```
git grep -n -i "frozen\|template_hash" v4.0.0rc9 -- src/runtime        # likewise origin/main
git log origin/main -S'_check_template_drift' --reverse --format='%cs %h %s' -- src
git log origin/main -S'Frozen runtime template does not match its recorded hash' --format='%cs %h %s' -- src
git show origin/main:src/runtime/next/mission_definition.py | sed -n '505,556p'
```

## Q5. Core's reducer and lane table versus the Events package (Core's side only)

**Answer.** Core's reducer fold was replaced by an import of the Events package's reducer on
31 August 2026 (`22df77eff7`). Core's lane transition table never left Core: the state
objects in `status/wp_state.py` remain its authority. The stated need for the reducer import
is in another tracker and could not be read.

### Dated evidence
- 2026-08-31 `22df77eff7` "[#207] Import the shared status reducer" — **[Historical record]**
  "Replace the local reducer fold with spec-kitty-events' diary reducer while retaining CLI
  materialization, retrospective, and cancellation-provenance compatibility seams."
  **[Observed]** `src/specify_cli/status/reducer.py` 788 lines changed; 176 insertions and 686 deletions across
  7 files; merged as `978b3e2f5d`, "Merge pull request #947 from …/issue-207-reducer-unification-step-2".
  At main `reducer.py:17-18` imports `spec_kitty_events.diary.reduce_parsed` and
  `spec_kitty_events.status.reduce`.
- **[Observed]** "#207" and "#947" are not Core's numbers: Core issue 207 is a February 2026
  workflow fix. At that commit `pyproject.toml:95` pinned Events to a git revision of a
  repository marked experimental, so the issue belongs to a sibling tracker.
- 2026-06-08 `832a394d6e` "Canonicalize WP lane state machine (#1775)" adds `wp_state.py`;
  `status/transitions.py` docstring at main: the state objects "are the SOLE authority for
  the transition edge graph … `ALLOWED_TRANSITIONS` is retained ONLY as a non-authoritative
  derived projection". Core consults Events for legality in one place only, the Q2 rule.
- **[Historical record]** #8177 (2026-12-13): Core's derived set has 29 edges, the Events
  mirror 30; "`spec_kitty_events/diary.py:10-14` says it was moved verbatim from the CLI;
  Core kept the originals in `status/models.py`"; "No conversion layer: Core dataclasses are
  passed duck-typed into the Events fold".

### Not established — needs the Events repository
What "#207" asked for and why; what "pin 512567ee" refers to (the string does not occur in
Core's `src`, `docs/context`, `docs/adr` or `pyproject.toml`); when the Events mirror of the
lane machine was written and from which Core revision. Stopped here as instructed.
### Commands
```
git log origin/main -G'spec_kitty_events' --format='%cs %h %s' -- src/specify_cli/status/reducer.py src/specify_cli/status/transitions.py
git show --stat 22df77eff7 ; git grep -n "spec-kitty-events" 22df77eff7 -- pyproject.toml
git show origin/main:src/specify_cli/status/transitions.py | sed -n '1,60p'
git grep -n "512567ee" origin/main -- src docs/context docs/adr pyproject.toml
```
