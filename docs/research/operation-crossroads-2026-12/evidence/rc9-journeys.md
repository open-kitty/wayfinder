---
okf_version: "0.2"
title: "Operation Crossroads, evidence: journeys run on released RC9"
description: "A delegate's record of scripted journeys run with the released 4.0.0rc9 CLI, as the baseline for comparison with later builds. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, rc9, journeys, lifecycle, lanes]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the released-RC9 behaviour baseline (profile `python-pedro`; a mid-tier model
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
> **Corrected later, by the lead.** Part B says in four places that `upgrade --dry-run`
> is silent about the stop for in-flight Missions. Its own transcript shows the dry run
> announcing it ("In-flight Missions (…): a real run stops until you choose …"). And
> "no Mission without work packages can be accepted" is shown for the shipped `research`
> and `documentation` types and the unfamiliar definitions, not for `plan`, which was
> refused for other reasons that nobody cleared. The text below is kept as returned.

# RC9 behaviour baseline: eight journeys run with the released CLI

Operation Crossroads, delegate `python-pedro` (profile loaded with `spec-kitty agent profile show python-pedro`;
it is the built-in profile, no project charter exists, so it is advice, not governance in force).
Instrument: `spec-kitty` 4.0.0rc9 (installed, `spec-kitty --version` = `spec-kitty-cli version 4.0.0rc9`).
Run date 2026-12-21. Everything below is **[Observed]** by running the CLI unless marked
**[Read]** (read in source or help text, not run), **[Interpretation]** or **[Hypothesis]**.

Scripts, README and comparison tool: `/tmp/claude-0/s/766853066813/scratchpad/crossroads/journeys/`
(`j1-software-delivery.sh`, `j1b-next-loop-software-dev.sh`, `j2-…`, `j3-…`, `j4-…`, `j5-…`, `j6-…`, `j7-…`, `j8-…`,
`lib.sh`, `run-all.sh`, `compare.sh`, `README.md`). Transcripts: `journeys/out/<journey>/rc9/transcript.txt`
(abbreviated below as `T:j1` etc.); on-disk snapshots: `journeys/out/<journey>/rc9/state/*.txt`.
All eight journeys plus J1b ran to the end. 400-odd commands, none hand-edited except where labelled.
`compare.sh` was checked with a self-comparison (identical after normalisation).

## 0. Headlines

1. **J1 completed end to end** on a default (single_branch) software-dev Mission: init, create, specify,
   plan, two WPs, analysis, implement/review/approve both, accept, consolidate, post-merge review, close.
   It took four gates the happy path does not mention: an **analysis report** before any implement
   (`analysis_report_required`), **review independence** (the implementer's identity cannot approve), **acceptance
   matrix verdicts** per requirement, and **path conventions / contracts** (software-dev expects `src/`, `tests/`,
   `docs/`, `contracts/`). Lane worktrees were never created: at two WPs the Mission is `single_branch`, all work is
   in the repository root checkout on a topic branch `kitty/mission-<slug>`.
2. **The #8382 walk-around reproduces without `--force`**: `planned → blocked → in_progress` on a WP whose dependency is
   still `planned`; `validate-workflow` and `status validate` then report it valid (T:j2 section B).
3. **The doctor's stale-claim advice is worse than Clockwork read it**: the doctor says "release the claim (move back
   to planned)". The move is refused, and **refused with `--force` too**; only `blocked`, `canceled`, `in_progress`
   are legal from `claimed` (T:j2 section F). Clockwork's reading ("needs force") is wrong at rc9.
4. **The `next` loop is not software-development-specific in shape but its guards are.** Built-in `research`,
   `plan`, `documentation` run to `terminal` through the same loop, with no WPs, no worktrees, no review, no accept
   path; but the gating tables are hard-coded per type (`runtime/next/runtime_bridge_cores.py`, [Read]) and two research
   gates (`source_documented` count, `publication_approved`) **cannot be satisfied by any CLI command** (J4).
5. **A project-defined Mission Type runs with no guards at all** (J5): `next --result success` advances every step on the
   agent's say-so; nothing checks that any work happened. A step named `implement` gets "No action mapped for WP
   step 'implement'", blocks once, and the next call skips it.
6. **State-file damage is detected loudly but there is no repair command**: a truncated or garbled
   `status.events.jsonl` makes every status read and write refuse; `next` dies with a Python traceback; the only
   recovery printed is `git checkout HEAD -- <log>` (J6).
7. **A Mission that is not software-dev cannot be accepted, consolidated or closed** by the lifecycle commands
   (`lanes.json is required`, `has not been merged`); `--discard` is the only exit (J4).

## 1. J1 Software-delivery Mission, end to end

Script `j1-software-delivery.sh`; transcript `T:j1`; snapshots `state/01…10`.

What ran, in order, with each gate's observed behaviour:

| Step | Command | What it checked / did | Evidence |
|---|---|---|---|
| init | `init --ai claude --non-interactive` | wrote `.kittify/`, 25 tool surfaces under `.claude/`, one commit "chore: initialize spec-kitty project"; ledger seeded with 37 migration records | `state/01` |
| create | `agent mission create greeter --mission-type software-dev --json` | mints `kitty/mission-greeter-<mid8>`, checks it out, commits scaffold; `meta.json` topology `single_branch`, `topology_settled:false`; events `MissionCreated`, `SpecifyStarted` | `state/02` |
| specify | (script writes `spec.md`, commits) | no CLI step validates spec content; `next --json` says state `not_started`, preview `discovery` | T:j1 |
| plan | `agent mission setup-plan` | writes `plan.md` scaffold; events `SpecifyCompleted`, `PlanStarted` (the spec is judged complete by planning starting) | |
| tasks | `agent mission finalize-tasks` | refuses literal `owned_files` that match no file unless `create_intent` declares them; parses deps; writes `lanes.json` (one `lane-planning`), settles topology by size (`wp_count_le_2` → `single_branch`); events `TasksStarted`, `WPCreated`×2, `TasksCompleted`, `genesis → planned` for each WP | `state/03` |
| gate | `agent action implement WP01` before analysis | **refused** `analysis_report_required`; `next` query says `ANALYSIS_REPORT_MISSING` | |
| analysis | `agent mission record-analysis` | writes + commits `analysis-report.md` | |
| dep gate | `agent action implement WP02` | **refused** `dependencies_not_satisfied: … must be approved or done` | |
| implement | `agent action implement WP01 --agent claude:opus:python-pedro` | `planned → claimed → in_progress` (two events, same instant), plus an annotation recording resolved profile "absent"; workspace is the repo root (`Lane workspace: lane-planning (shared by WP01, WP02)`) | `state/04` |
| review gate | `move-task WP01 --to for_review` with nothing done | **refused**: unchecked subtasks (`T001`) | |
| commit | `safe-commit greet.py …` then `mark-status T001 --status done` | subtask completion is its own event (annotation), not a checkbox | |
| for_review | `move-task WP01 --to for_review` | passes subtask gate, implementation-commit gate (commit touching `owned_files` inside the claim window), "pre-review regression gate: no_coverage" | `state/05` |
| review | `agent action review WP01 --agent codex:gpt:reviewer-renata` | `for_review → in_review` | |
| approve | `move-task WP01 --to approved --agent <reviewer>` | passes; writes and commits `review-cycle-1.md` ("Record review-cycle-1 (approved)") | `state/06` |
| WP02 | same sequence | | `state/07` |
| accept 1 | `accept --mode local` | **refused**: acceptance matrix verdict `pending`; path conventions (no `src/`, `tests/`, `docs/`, `contracts/`) | |
| verdicts | `agent mission acceptance-verdict --criterion FR-00N --result pass` ×2 | one commit each | |
| accept 2 | `accept … --waive-path-conventions --waive-reason` | **still refused**: the `contracts/` deliverable check is not covered by that waiver | |
| accept 3 | meta.json `contracts: none` + rationale, then accept with waiver | passes; three commits ("Accept …", "Record acceptance commit", "Finalize acceptance artifacts"); `accepted_at` in meta | `state/08` |
| consolidate | `agent mission consolidate` | five gates (evidence, risk, dependency, issue_matrix ×2) passed, "Recording merged work packages as done", merge to local `main` (default strategy `merge` here; `--help` of top-level says squash), mission number 1 assigned, reconciliation verified, retrospective captured, mission branch deleted | `state/09` |
| review | `review --mission` | `Verdict: pass (0 findings)`, writes `mission-review-report.md` (untracked) | |
| close | `mission-type close` | "Coordination worktree torn down… Mission closed" (nothing to tear down in single_branch) | |
| terminal | `next --json` | `kind: terminal`-style: `mission_state: done`, reason "All work packages are done"; lifecycle state `recoverable` after merge | `state/10` |

**Events written** (T:j1 `state/10`): 35 lines in `kitty-specs/<slug>/status.events.jsonl`: 8 mission-level events,
2 `genesis→planned`, then per WP `planned→claimed`, `claimed→in_progress`, annotations (profile resolution, subtask `done`,
review claim, note), `in_progress→for_review`, `for_review→in_review`, `in_review→approved`; at consolidation two
`approved→done` events by actor `merge` ("landed on main (single_branch, no lane consolidation)"). `status.json` is
a committed derived view; `.kittify/derived/<slug>/{status,board-summary,progress,lifecycle}.json` are gitignored.
`.kittify/canonical-events.jsonl` held one event (`ProjectInitialized`) throughout: **Mission events do not go there.**
Commit count: about 35 commits on a two-line Mission; most are tool bookkeeping ("status transition", "inner-state
annotation", "mark-status"). Final `git status`: one untracked file, `mission-review-report.md`.

**Surprises (J1).**
- **Accept rewrites the subtask record.** After `accept`, two annotations by actor `migration:backfill_runtime_state` set
  `T001` and `T002` back to `planned` (events 30–31), after they had been `done`. Not investigated further; the later
  `approved→done` events were unaffected. [Hypothesis] a runtime-state backfill running as part of `accept`.
- **Review identity**: `agent action review` lets the *implementer's own identity* claim the review (`for_review → in_review`);
  only `move-task --to approved` refuses (`SINGLE_BRANCH_REVIEW_NOT_INDEPENDENT`). Independence is judged on the
  caller-asserted `--agent tool:model:profile` string; two differing tool names pass. Nothing authenticates it.
- A first claim as bare `claude` warns that a later approval by another bare `claude` will be refused: the identity
  you claim with has to carry model or profile.
- `agent mission consolidate` defaulted to `merge`; `spec-kitty consolidate --help` says default `squash`.
- The default topology produced **no worktrees and no lane branches**. The `lanes`/worktree path, which most of Clockwork's
  traces describe, was **not exercised** (see section 9).
- Planning artifacts are committed on the Mission topic branch, not `main`. `main` first changes at consolidation.

**J1b** (`j1b-next-loop-software-dev.sh`): driving the Mission only with `next --agent … --result success`: every call returns
`kind: step, action: implement, wp_id: WP01, workspace_path: <repo>` and **does not claim the WP**; six calls leave WP01 `planned` and write
six commits "chore(next): record next invocation". In query mode (no `--result`) the same state answers
`reason: dependencies_not_satisfied` while WP01 is `in_progress` (misleading wording). With a second agent while WP01 is
claimed: `blocked`, "…cannot be dispatched again. Resume it: `agent action implement WP01 …`". (`T:j1b`, `T:j6`.)

## 2. J2 Lifecycle refusals and overrides

Script `j2-refusals-overrides.sh`; transcript `T:j2`. Experiments run in `cp -a` copies of a pristine planned repo.

| Probe | Result |
|---|---|
| WP02 `--to claimed` / `--to in_progress` while WP01 `planned` | refused both, same text: "Transition planned -> claimed blocked: unsatisfied dependencies (force with reason to override)" (the `in_progress` request is judged as the `claimed` edge) |
| `agent action implement WP02` | refused `dependencies_not_satisfied` |
| `orchestrator-api start-implementation WP02` | `DEPENDENCIES_NOT_SATISFIED` envelope, after a valid policy is supplied |
| **walk-around** `--to blocked --note probe`, then `--to in_progress` (no `--force`) | both succeed. WP01 `planned`, WP02 `in_progress`. `validate-workflow WP02` → `"valid": true`; `agent status validate` → PASS |
| WP02 then `--to for_review` | refused, **for a different reason**: unchecked subtasks (T002). The commit gate was not reached |
| WP01 `--to for_review`, T001 unchecked | refused "unchecked subtasks" (`--force` offered) |
| WP01 `--to for_review`, T001 marked done, nothing committed | refused: "no implementation commit touching its owned_files on the single_branch mission branch (window <sha>..<branch>)" with a long recovery note |
| same with `--force` and **no reason** | **accepted**; event `force: true`, `reason: null`; pre-review gate recorded `no_coverage`, `force_bypassed: false` |
| same with `--force --note "forced: …"` | accepted; event `force: true`, `reason` = the note, `policy_metadata.pre_review_gate`, `lane_head`; `status.json` `force_count: 1` for the WP; `status validate` PASS |
| reject (`in_review → planned`) with `--note` only | refused: "requires review feedback … cannot be bypassed with --force" |
| reject with `--review-feedback-file` | accepted; subtasks reset to planned ("1 completed in an earlier cycle: re-verify, don't rebuild"); runtime claim released |
| rework: implement again, commit, `for_review`, new review claim, approve | works (second `review-cycle` record) |
| `planned → done`, `planned → approved`, `planned → for_review` with `move-task` | refused with the **implementation-evidence** message ("cannot move into review: no implementation commit…"), not with a state-machine message |
| `agent status emit WP01 --to done` from `planned` | `Illegal transition: planned -> done` (the state machine speaks only here and on `status emit`) |
| `--to flying` | `Invalid lane 'flying'. Expected one of planned, claimed, in_progress, for_review, in_review, approved, done, blocked, canceled.` |
| `claimed → planned` (doctor's advice), plain and `--force` | refused both: "Legal targets from 'claimed': --to blocked, --to canceled, --to in_progress." |
| `agent status doctor --stale-claimed-days -1` | warning `stale_claim`; **doctor exits 1**; action text "…or release the claim (move back to planned)" |

Notes. `--force` demands a reason only for moves out of `in_review` or `approved` (help text for `status emit`); forced
`in_progress → for_review` needs none. [Interpretation] `--force` is therefore a recorded but unreasoned override on the
review gate. The doctor is run with a negative threshold because a fresh claim is zero days old; that is a probe device,
not a user path.

## 3. J3 Governed Op

Script `j3-governed-op.sh`; transcript `T:j3`; snapshot `state/06-final.txt`. Ungoverned: no charter is established, the
governance text is the built-in default ("Template set not selected in charter; fallback 'software-dev-default' applied",
"No activated directive set configured; using built-in catalog default (38 directives)").

- `dispatch "<request>" --dry-run --json`: routes, writes nothing. Router chose `generic-agent`, action `generate`,
  `router_confidence: generic_fallback` for a plain-English request.
- `dispatch "<request>" --json` (no profile): opens an Op, returns `invocation_id`, profile, action, the whole governance
  text inline. Record: `kitty-ops/<ULID>.jsonl` (`started` with request text, actor, hash of governance context,
  `router_confidence`), `kitty-ops/ops-index.jsonl` (gitignored), and per Op a term-extraction file
  `.kittify/events/glossary/profile-invocation-<ULID>.events.jsonl` (one `TermCandidateObserved` per word of the request,
  e.g. "write", "tiny", "help", "script": noise).
- `--profile python-pedro`: profile `python-pedro`, the **same** action `generate`, and a governance text citing about 40
  directives instead of the generic one. `--profile no-such-profile`: `PROFILE_NOT_FOUND`, lists 26 profiles. The request
  says "profile as stated, unverified" is a Saving Grace aim; at rc9 nothing verifies it either (no identity beyond the string).
- `profile-invocation complete --invocation-id … --outcome done --commit <sha> --artifact CHANGELOG.md`: appends `completed`,
  `artifact_link`, `commit_link` events to the same file. `invocations list` shows `open/closed`, outcome, "Closed By" (`agent`).
- **Op left open**: `doctor ops` exits 1 and lists `kitty-ops/<ULID>.jsonl`; `session-start` prints the orientation text *and*
  "⚠ Open Ops (1): … close: `spec-kitty profile-invocation complete …`"; `session-stop` prints a reminder;
  `doctor invocation-pairing` says "no orphan started records (pairing rate: 100%)", which **disagrees** with `doctor ops` about
  the same open Op (different definition of orphan). `doctor ops --close-stale --threshold 0` closes it as `abandoned`,
  `closed_by: doctor_sweep`, writing `kitty-ops/op-closures.jsonl`.
- Op records are plain files; on `main` they are not tracked ("the primary branch (main) tracks no Op records under kitty-ops/");
  on the topic branch `kitty-ops/` stayed **untracked** (no Op commit was made in this run), so an Op lives in the working
  tree of one clone and is not in git history. In J5/J4 the `next` loop opens an Op per call (see below).
- `ops log` is just the git reflog.

## 4. J4 Other built-in Mission Types

Script `j4-mission-types.sh`; transcript `T:j4`; one fresh repo per type. `mission-type list` offers four: `software-dev`
(specify, plan, tasks, implement, review), `plan` (specify, research, plan, review), `research` (scoping, methodology,
gathering, synthesis, output), `documentation` (discover, audit, design, generate, validate, publish, accept), with the line
"Experimental Mission type (research, documentation): known workflow gaps are tracked in #4221, #4034 and #4906; prefer
software-dev for work you need to accept."

Driving each with `next --agent … --result success` (the agent authors the missing artifact when told):

| Type | Steps emitted (each `kind: step`), and guard that blocked | Terminal |
|---|---|---|
| research | scoping → methodology (needs `plan.md`) → gathering (needs `source-register.csv`, then **"Insufficient sources documented (need >=3)"**) → synthesis (needs `findings.md`) → output (needs `report.md`, then **"Publication approval gate not passed"**) → accept | `terminal` "All mission steps completed" |
| plan | specify → research (needs `research.md`) → plan (needs `plan.md`) → review | terminal |
| documentation | discover → audit (`gap-analysis.md`) → design (`plan.md`) → generate (needs a `docs/**/*.md`) → validate (`audit-report.md`) → publish (`release.md`) → accept | terminal |

- The two research gates read `mission-events.jsonl` for `{"type":"source_documented"}` ×3 and `{"type":"gate_passed","name":"publication_approved"}`
  ([Read] `runtime_bridge_composition.py::_count_source_documented_events`, `_publication_approved`). **No CLI command writes
  them** (grep of `src/` finds only readers). The script's PROBE steps hand-append the lines and are labelled in the
  transcript; without them research is stuck at gathering. This is a real, reportable block, not a script artefact.
- No work packages, lanes, worktrees, `lanes.json` or review gates appear for any of the three. Events: only
  `MissionCreated`, `SpecifyStarted` in `status.events.jsonl`; steps are recorded in `mission-events.jsonl`, in
  `kitty-ops/` Op records and in the per-step commits "chore(next): record next invocation for <slug>" (one commit per call).
  `agent tasks status` says "No work packages found". `agent status lifecycle` says `state: recoverable`, `total_wps: 0`.
- Each emission is a prompt file under `~/.spec-kitty/spec-kitty-prompts/<hash>/…` (user-global, outside the repository).
- **After terminal**: `accept` → `ok:false` (`lanes.json is required`, missing `tasks.md`, path conventions "Deep Research Kitty
  expects workspace path docs/research/<slug>/research/", dirty tree); `agent mission consolidate --dry-run` → "lanes.json is
  required"; `mission-type close` → "cannot close: mission … has not been merged … Use `--discard`". So **no non-software
  Mission can reach `done` as a recorded landing** at rc9; "done" is only what `next` reports.
- Specialisation to software-dev: `accept` validators speak of "Software Dev Kitty"/"Deep Research Kitty"/"Planning Kitty"
  path conventions; the consolidate path requires `lanes.json`; guards are keyed by built-in type name ([Read]).

## 5. J5 Custom Mission Type

Script `j5-custom-mission-type.sh`; transcript `T:j5`. **The project may define a type** at
`.kittify/missions/<key>/mission.yaml` (format in `docs/api/missions.md`, [Read]; the one structural rule is a final step with id
`retrospective`, and each step needs exactly one of `agent_profile`/`contract_ref`/`requires_inputs`).

- `mission-type list` and `mission-type show field-study` **do not list or know it**; `agent mission create --mission-type field-study`
  fails "Unknown mission type… Registered types: documentation, plan, research, software-dev". The only entry is
  `mission-type run field-study --mission fs1`, which creates `kitty-specs/fs1/meta.json` (three keys: `mission`, `mission_key`,
  `mission_type`), a run under `.kittify/runtime/runs/<id>/` with a frozen copy of the template, and an entry in
  `.kittify/runtime/feature-runs.json`. No git commit, no Mission branch, no `status.events.jsonl` until `next` runs.
- **frame → investigate → challenge → publish → retrospective** all emit `kind: step` on `next --result success`, one per call,
  then `terminal`. The prompt file for a custom step is two lines: "Perform the `challenge` step for this Mission according to
  its charter and spec. When the step is done, advance with: `spec-kitty next …`". **No guard ran on any step**; no artifact was
  ever written; `--result failed` after terminal changes nothing. Stepping to done required only the agent saying "success".
- A step named `implement` (`impl-study`): the call after `frame` returns `kind: blocked, reason: "No action mapped for WP step
  'implement'"`; the *next* call returns `retrospective`. So `implement` is recognised as a WP-iteration step, cannot be
  dispatched without WPs, blocks once, and is then skipped. [Interpretation] consistent with Clockwork's "iteration requires the literal
  `implement`".
- Refused definitions (all before any run): reserved key `software-dev` → `MISSION_KEY_RESERVED`; no final retrospective →
  `MISSION_RETROSPECTIVE_MISSING`; both bindings → `MISSION_STEP_AMBIGUOUS_BINDING` (exit 2); no binding →
  `MISSION_STEP_NO_PROFILE_BINDING`.
- Overriding a built-in id: `.kittify/overrides/missions/research/mission.yaml` with a `frame` step: `mission-type show research`
  still shows the built-in; a research Mission created afterwards emits `frame` and then is blocked "No guard registered for
  research action: frame" (fails closed, as Clockwork predicted).
- After terminal: `accept` → "Feature 'fs1' has no tasks directory"; `consolidate --dry-run` → "lanes.json is required";
  lifecycle `recoverable`. Same dead end as J4.
- On `main` (section E of the script): first `next` OK, second `blocked: composition crashed for field-study/frame:
  OpWriteRefused: Refusing to open the Op: its Op record would be written … on protected branch 'main'`. In an unscripted
  earlier probe the same custom run completed on `main` (all steps); I did not isolate what differed (a committed `kitty-ops/`
  after the merge in the script is the suspect). Flag as unresolved.

## 6. J6 Continuity and recovery

Script `j6-continuity-recovery.sh`; transcript `T:j6`; snapshots `state/01…03`. State: WP01 `in_progress`, `greet.py` written, not committed.

- Fresh process, same repo: `next` (query) → `implement`, reason `dependencies_not_satisfied` (WP01 in progress, WP02 blocked by it);
  `agent tasks status`, `lifecycle` (`active`), `agent status doctor` (3 global checks fine, no findings: the claim is fresh),
  bare `doctor` (3 of 3 healthy), `doctor workspaces` ("No linked worktrees"), `doctor topology`, `doctor coordination`,
  `doctor mission-state --audit` (5 info `UNKNOWN_SHAPE`), `agent status validate` PASS. `context list` empty,
  `context info` fails ("Not inside a worktree"): the context machinery is worktree-oriented and idle for single_branch.
  `reconcile --mission` → exit 2 "no recorded snapshot to reconcile against". `session-start` prints orientation only.
  **Nothing reports the uncommitted `greet.py`**; only `git status` does.
- Same identity `implement WP01` again: re-claims ("Claimed WP01 … PID …"), idempotent resume. A different identity: refused
  "already claimed for implementation by 'claude'"; with `--force`: "requires a non-blank --note" (ownership change needs a reason).
  `next --result success` from the second identity: `blocked` with the "Resume it" instruction (above).
- **Derived views**: deleting `.kittify/derived/` and the committed `kitty-specs/<slug>/status.json`: `agent tasks status` still renders
  (from the event log); `agent status validate` **fails** ("status.json is missing (run 'spec-kitty agent status materialize')"), exit 1;
  `materialize --mission <slug>` rewrites `status.json`, `board-summary.json`, `progress.json`, `lifecycle.json`;
  regenerated `.kittify/derived/<slug>/status.json` is byte-identical apart from `materialized_at`. (The refusal text names
  `agent status materialize`; the top-level `materialize` is what I ran, both exist.)
- **Truncated last event line** (cut mid-JSON): `agent tasks status`, `agent status validate`, `materialize`, `agent tasks move-task`
  all refuse with "Invalid JSON on line 13: Unterminated string…"; `validate` adds `STATUS_LOG_DROPS_COMMITTED_EVENTS` and prints the repair
  `git -C <repo> checkout HEAD -- kitty-specs/<slug>/status.events.jsonl`; **`next --json` prints a Rich traceback** (from
  `status/store.py::_decode_json_line`) instead of an error; `doctor mission-state --audit` reports `CORRUPT_JSONL` with exit 0 and "TeamSpace
  blockers: 1". After `git checkout --` the committed log is back (that is the only recovery observed). Nothing salvages
  the valid prefix and appends. A **garbled line in the middle** (line 5) behaves the same.
- No `recover`, `salvage` or stale-claim repair for a single_branch Mission appeared in any help list; `agent mission repair`
  is for cross-partition split-brain only ([Read] help), and `doctor mission-state --fix` is for shapes. Not run on the corrupt log.

## 7. J7 Machine interface

Script `j7-machine-interface.sh`; transcript `T:j7`. `orchestrator-api` has 26 commands. Contract version **1.40.0**
(`api_version`, `min_supported_provider_version 0.1.0`), `semantic_contract spec-kitty.orchestrator/2`; a `delivery_profile` enumerates `supported`,
`experimental` (`consolidate-mission` refused, `accept-mission` labelled), and `unavailable` (leases, fences, durable replay, etc.).

- Every call returns one JSON envelope (`contract_version, command, timestamp, correlation_id, success, error_code, data`); exit 0 / 1, usage errors exit 2 with `USAGE_ERROR`.
- Transitions need a **policy JSON** with seven fields; refused: missing policy `POLICY_METADATA_REQUIRED`; `dangerous_flags` containing `--yolo`
  or other banned flags → `POLICY_VALIDATION_FAILED`; any value matching `token|secret|key|password|credential` → the same code
  (a perfectly good `orchestrator_id: "my-token"` is refused). Only `start-implementation`, `start-review`, `transition` take `--policy`;
  `append-history`, `accept-mission`, `consolidate-mission` do not.
- Sequence worked: `mission-state`, `list-ready` (WP01 only), `resolve-workspace` (returns the repository root as workspace),
  `start-implementation` (planned→in_progress; **repeat is idempotent**, `from_lane=to_lane=in_progress`), `append-history`, `transition … for_review`,
  `start-review`, `transition … approved` (**refused** "requires review_result" until `--review-result-json` is supplied; then accepted),
  `list-ready` afterwards shows WP02 ready. `transition WP02 --to done` from planned → `TRANSITION_REJECTED Illegal transition: planned -> done`.
  `next` through the API in query mode returns the same decision as the CLI. `accept-mission` with WP02 incomplete → `MISSION_NOT_READY`;
  `consolidate-mission` → `UNSUPPORTED_CAPABILITY` with `opt_in_env: SPEC_KITTY_ORCHESTRATOR_EXPERIMENTAL` and the host command.
  Unknown mission → `MISSION_NOT_FOUND`.
- The machine path enforces the dependency gate and the evidence gate through the same transition pipeline as the CLI, but the
  actor is whatever string the caller passes. The J6 observation that `claimed→planned` is unreachable holds here too ([Read]: same pipeline).
- `start-implementation` did not run the analysis-report gate in this sequence (the analysis was already recorded; not isolated).

## 8. J8 Upgrade and migration surface

Script `j8-upgrade-migration.sh`; transcript `T:j8`. On a project created by RC9 itself, mid-WP:

- `migrate ledger`: "Setup steps recorded 37 of 40; Not yet applied 3; drift 0". The three: `0.13.1_exclude_worktrees`, `4_0_0rc5_install_lane_tip_recorder`,
  `4.0.0rc7_exclude_spec_kitty` (all clone-local). So a **fresh RC9 init already has pending migrations** on its own version.
- `upgrade --dry-run` (also `--plan-json`, `--project --dry-run`): "4.0.0rc9 → 4.0.0rc9, Migration Plan: 3 of 3 would apply". `upgrade --cli`: empty output.
- `upgrade --yes` on the Mission branch with WP01 in flight, same version: **applied all three** and said "Upgrade complete!". The help describes
  refusals on a Mission branch (`UPGRADE_ON_MISSION_BRANCH`) for upgrades whose commit would escape review; clone-local migrations do not commit, so none fired. Not a cross-version case.
- Backfill commands (`backfill-identity|topology|mission-type|normalize-lifecycle|…`, `activation-ledger`) are idempotent no-ops on an RC9 project
  (`--dry-run`: "Skipped (already set) 1"). `doctor cutover`: "0/1 mission(s) cut over" with reasons ("legacy carries runtime state but snapshot has none…"):
  a freshly created RC9 Mission is not "cut over" by the checker's own criteria. `doctor contracts`: configuration error (no `docs/contracts/contract-registry.yaml`
  in a consumer project: a Core-repo check that ships in the user CLI). `doctor identity`: Mission `pending` (mission number null until consolidation).
- 19 upgrade migration modules are what Saving Grace deletes ([Read], Clockwork); at rc9 they are present and listed by `migrate ledger --json`.
- Cross-build: create with RC9 (label `rc9`), then `J8_REUSE=…/work/j8-rc9 SK=<merged> ./j8-upgrade-migration.sh merged`. Not run here.

## 9. Lifecycle states and moves observed (command that caused each)

Lane transitions (WP-level, `status.events.jsonl`):

| From → to | Caused by | Gate or note observed |
|---|---|---|
| genesis → planned | `agent mission finalize-tasks` (actor `finalize-tasks`, reason "canonical bootstrap") | |
| planned → claimed → in_progress | `agent action implement WPnn --agent …` (two events); or `orchestrator-api start-implementation` | analysis report, dependency gate (approved/done), write-checkout occupancy (`WRITE_CHECKOUT_OCCUPIED`: only one WP `in_progress` in a single_branch checkout) |
| planned → claimed (alone) | `move-task --to claimed` | same dependency gate |
| claimed → in_progress | `move-task --to in_progress` | |
| planned → blocked | `move-task --to blocked --note` | **no guard** |
| blocked → in_progress | `move-task --to in_progress` | **no dependency or claim guard** (#8382) |
| claimed → blocked / canceled | listed legal ("Legal targets from 'claimed'") | not run |
| claimed → planned | refused, also with `--force` | doctor advises it |
| in_progress → for_review | `move-task --to for_review` | unchecked subtasks; implementation commit in the window; pre-review regression gate; `--force` bypasses subtasks/commit, needs no reason; `orchestrator-api transition` same |
| for_review → in_review | `agent action review --agent …`; `orchestrator-api start-review` | no independence check here |
| in_review → approved | `move-task --to approved`; `orchestrator-api transition` with `--review-result-json` | reviewer must differ from implementer; writes `review-cycle-N.md` |
| in_review → planned (reject) | `move-task --to planned --review-feedback-file` | file mandatory, even with `--force`; resets subtasks; releases claim |
| planned → in_progress after rejection | `agent action implement` again | |
| approved → done | `consolidate` (actor `merge`); manual `move-task --to done` also accepted in an exploratory run | |
| planned → done / approved / for_review | refused | evidence gate speaks (via `move-task`), state machine speaks (via `status emit`) |
| any → unknown lane | refused, lists the nine lanes | lanes: planned, claimed, in_progress, for_review, in_review, approved, done, blocked, canceled |
| canceled, `done`→elsewhere | not run | |

Mission-level events and states:

| State / event | Caused by |
|---|---|
| `MissionCreated`, `SpecifyStarted` | `agent mission create` |
| `SpecifyCompleted`, `PlanStarted` | `agent mission setup-plan` |
| `TasksStarted`, `WPCreated`×n, `TasksCompleted` | `agent mission finalize-tasks` |
| `next` state `not_started` (preview `discovery`) → `analyze` (blocked on analysis report) → `implement` (WP01) → `accept` → `done` | derived by `next` from artefacts and lanes, not stored |
| `accepted_at` in `meta.json`, "Accept …" + two follow-up commits | `accept` |
| `mission_number` assigned, `mission_branch` cleared, `RetrospectiveCaptured` | `consolidate` |
| lifecycle state `active` / `recoverable` | `agent status lifecycle` (derived; `recoverable` after merge and for all non-software Missions) |
| closed | `mission-type close` (needs a recorded merge baseline; `--discard` otherwise) |
| Op: `started` → `completed` (done / failed / abandoned) | `dispatch` → `profile-invocation complete` or `doctor ops --close-stale` |
| custom/built-in non-software step states | `next --result success` (mission_state = step id; `terminal`/`done` at end) |

## 10. Where behaviour was specialised to software development

- Analysis-report gate and the implementation-commit window (`owned_files`) are WP-based; accept's path-convention check names
  "Software Dev Kitty" and demands `src/`, `tests/`, `docs/`, `contracts/`.
- Guards for `research`, `plan`, `documentation` are literal artifact names per step name, in code (J4).
- `consolidate`, `accept`, `close`, `lifecycle` all require WPs or `lanes.json`; every non-software Mission ends `recoverable`.
- A step called `implement` is special in any Mission Type (J5).
- Topology settlement is by WP count (`wp_count_le_2`).
- The "experimental" label for research/documentation is printed by `mission-type list/show` itself.

## 11. Not run, and why

- **Lane worktrees / `lanes` / `lanes_with_coord` topologies.** J1 uses the default; WP count ≤ 2 settles to `single_branch`, so no
  worktree appears. A quick attempt with `--topology lanes_with_coord` on `main` refused planning writes ("Refusing to commit planning
  artifacts to the protected branch 'main'"); making it work needs a topic-branch dance I did not complete. Clockwork's lane-based traces are therefore
  **unreproduced** here. This is the largest gap.
- A third WP, parallel WPs, `canceled`, `done → x` forced moves, `--review-feedback` loops over two cycles with `--reset-subtasks`.
- Charter-governed behaviour (none established), network services, `charter` commands, `retrospect`, `intake`, `tracker`, `archive`, `docs`.
- True cross-version migration (J8): only the same-version surface.
- Real agent behaviour: all agent-authored content is fixed text; the `next` prompts were captured but not followed.
- `doctor` repair paths on the corrupted log (`doctor mission-state --fix`), `agent mission repair`.
- The `--origin-check` network behaviour (no remote in scratch repos).
- Unscripted: the J5-on-main difference (section 5) and the `migration:backfill_runtime_state` annotations (section 1).

## 12. Cautions about the evidence

- **Single run each**; flaky behaviour not sampled except J2/J6 (re-run once, same results; the first J2 run was invalid because of a bug in my own copy helper, discarded).
- Identities are my own strings. "Independent" review here means two differing strings.
- Scratch repos had no remote and `main` unprotected by hosting, but RC9 itself treats `main` as protected ("target_protected": true) for planning commits; this shaped J1 (topic branch) and J5-E.
- Bias check: the J1 narrative may under-weight friction that an agent guided by RC9's prompts would have been told in advance (I read help and docs and the first refusal text); the refusals I list are the first-contact ones. Recency: Clockwork's findings primed me to probe `blocked` and `claimed→planned`; both confirmed or sharpened (one corrected). Status quo: I report what RC9 does, not what it should.
- Not every statement from Clockwork was re-run; items marked [Read] are source reading only.

## 13. Guidance artefacts used

- Profile `python-pedro` (built-in; no charter). It said nothing relevant to journey scripting beyond "pytest, ruff, mypy"; of no practical use here.
- Core rc9 `CLAUDE.md` (given in context), `docs/api/missions.md` (custom Mission format: accurate, used), `tests/fixtures/missions/*` (used as the model for custom definitions),
  `execution-traces.md` (used as a map: accurate on `blocked` walk-around and `claimed→planned` refusal, **wrong** that `--force` releases the claim; silent on the analysis gate, accept gates and `consolidate` bookkeeping).
- Not read in full: Wayfinder `AGENTS.md`, `ways-of-working.md`, `evolutionary-assessment.md`, Open Packs (no pack artefact was applicable to a scripted CLI run). Disclosed omission.

---

# Addendum (follow-on): lanes topology, J5 isolation, no-probe J4

Added after the lead's reply. Scripts: `j1l-lanes-delivery.sh`, `j6l-lanes-interruption.sh`, `j5b-main-opwrite.sh`, and J4 re-run
with `J4_PROBE=0` (`journeys/out/j4-noprobe/rc9/`). Transcripts: `journeys/out/j1l/rc9` (conflict), `journeys/out/j1l/rc9-clean`,
`journeys/out/j6l/rc9`, `journeys/out/j5b/rc9`. `run-all.sh` and the README now include all of them. This addendum corrects
section 11 ("lane worktrees not exercised") and the J1 headline 2: lanes were exercised here, on `develop`.

## 14. What makes RC9 allocate lane worktrees (J1L)

- **The difference between `single_branch` and lanes is two things, both visible at `create`.** (1) An explicit
  `--topology lanes`; the default never produces `lanes`. (2) An **unprotected target branch**:
  `agent mission create … --topology lanes` on `main` is refused with `LANES_PROTECTED_TARGET_REFUSED` ("a lanes Mission has no Mission or
  coordination branch, so every status write would land on 'main', which this project protects. Pass --target-branch naming an
  unprotected branch, or pass --topology lanes_with_coord"). I created `develop` and used `--target-branch develop`.
  Size alone does not give lanes: with the default topology, three WPs would settle to `lanes_with_coord` by size
  (`CLAUDE.md` of core-rc9, [Read]); I did not run that arm. `lanes_with_coord` was not exercised (first attempt, section 11, failed on planning writes to protected `main`).
- With `lanes`, `lanes.json` is computed from ownership and dependencies: WP01 → `lane-a`, WP02 → `lane-b` (both `parallel_group 0`),
  WP03 → `lane-c` (`depends_on_lanes: [lane-a, lane-b]`, `parallel_group 1`). One lane per WP here because `owned_files` are disjoint.

## 15. J1L: what happened (clean variant `out/j1l/rc9-clean`, then the conflict variant `out/j1l/rc9`)

| Moment | Branches / worktrees / commits |
|---|---|
| create | branch `kitty/mission-<slug>` (Mission branch, integration point for lanes); current branch stays `develop`; no coordination branch (`coordination_branch: null`) |
| `finalize-tasks` | `lanes.json`; status bootstrap events; three `status transition` commits |
| `implement WP01`, `implement WP02` | worktrees `.worktrees/<slug>-lane-a`, `-lane-b`, each a full checkout on branch `kitty/mission-<slug>-lane-a|b`, cut from the Mission branch tip; a lane-specific test DB name is printed; **status/claim commits ("chore: Start WP01 implementation") are made on `develop`**, i.e. in the repository root checkout, not in the lane worktree; lane worktrees carry no status files (sparse exclusion, [Read]) |
| `implement WP03` before WP01/WP02 are approved | refused `dependencies_not_satisfied` |
| WP work | real commits inside each lane worktree; editing a file outside `owned_files` prints `[spec-kitty guard] WARNING: ACTIVE_WP_SCOPE_VIOLATION … outside active_wp=WP01 owned_files` and is allowed |
| review/approve | as J1; review claim prints a "REVIEW RANGE" of commits; approval writes `review-cycle-1.md` |
| `implement WP03` after approval | allocates `lane-c` and **auto-merges the dependency lanes into it**; WP03's worktree already contains `a.py` and `b.py` |
| accept | same four gates as J1 (verdicts, path conventions, contracts); three accept commits on `develop` |
| `consolidate` (clean) | five gates; "Checking and merging lane-a/b/c" into the Mission branch; Mission branch merged into `develop` (one commit); `approved → done` events; mission number assigned; "Lane cleanup: Removed lane-a/b/c (recreate: `git branch <b> <sha>`)"; afterwards `git worktree list` shows only the root and `git branch -a` shows only `develop`, `main` |

Branches/worktrees created: 1 Mission branch, 3 lane branches, 3 worktrees. All removed by `consolidate`. Events written: 35-line-style log as J1, per WP
the same lane transitions; `approved → done` by actor `merge` at consolidate.

**The conflict (WP01 and WP02 both rewrite `shared.txt`, outside their declared `owned_files`):**
1. Nothing noticed it during implementation or review (only the scope-violation *warning* at commit time, inside the worktree).
2. **First surfaced at `implement WP03`**: "workspace allocation failed: cannot auto-merge dependency lane 'lane-b' … into lane 'lane-c': the merge
   conflicts. merge … manually, resolve the conflicts, commit, then re-run the implement command". Exit 1. The `lane-c` worktree **was created, at the
   base without either dependency's work**. WP03 stayed `planned`. The CLI does not offer a resolution command.
3. Ignoring that and committing WP03's work in `lane-c` anyway (first run): `planned → for_review` was **accepted** (evidence existed) and review/approve passed;
   `accept` passed; `consolidate --dry-run` and `consolidate` then **refused**: `LANE_MOVED_AFTER_APPROVAL: commit 0c9665e ('c.py') … was committed before WP03's
   review window opened`. Nothing was changed. Exit 1.
4. Following the remedy (script: hand-merge `lane-a` clean, hand-merge `lane-b` → conflict in `shared.txt`, resolve to two lines, commit, re-run `implement WP03`): `implement` then succeeds.
   Review, approve, accept pass.
5. **`consolidate` then refused the same line a second time**, at lane-b: "Lane lane-b is stale: overlapping files ['shared.txt'] … the in-run auto-rebase of lane lane-b onto
   kitty/mission-<slug> stopped: no classifier rule matched …". `lane-a` had already been merged into the Mission branch; the run **rolled back**
   (`restored kitty/mission-<slug> 72c134c -> 547ed2a`, others "unchanged") and "Rebaselined the consolidation record". Printed remedy: reopen WP02
   (`move-task WP02 --to planned --review-feedback-file`), `implement WP02`, `implement WP02 --incorporate lane-a` (merge the sibling at its approval stamp), resolve, `for_review`, a new independent approval,
   consolidate again. So: **a conflict between approved parallel lanes costs a re-review of one of them**, even after a human resolved the same conflict in the dependent lane.
6. `consolidate --resume` → "Resume requested (0/3 done)" and the same refusal; `consolidate --abort` → "Aborted merge … State and workspace cleaned up" ("no pre-mutation snapshot was recorded (older record)"). After the refusal the three lane
   worktrees, three lane branches and Mission branch remained.
I did not follow the re-review route to completion (time); the hand-resolution in lane-c is not enough. [Interpretation] the conflict is detected by git, not
by anything that knows the two WPs overlap in intent; declaring `shared.txt` in both WPs' `owned_files` was not tried (finalize-tasks may then place them in one lane or refuse; not run).

## 16. J6L: interruption and damage in a lanes topology

State before the "new session": WP01 claimed, `a.py` untracked in its worktree; WP02 committed then its **worktree directory removed with `rm -rf`**; WP03 committed then
its worktree removed (`git worktree remove --force`) **and the lane branch deleted** (`git branch -D`).

| Surface | What it said |
|---|---|
| `next --json` | `reason: all_wps_in_progress`; nothing about the damage |
| `agent tasks status`, `agent status validate`, `agent status doctor` | normal; "Healthy" / PASS (status is only the event log) |
| bare `doctor` | "3 of 3 checks healthy" |
| `doctor workspaces` | lists only the surviving worktree; no word about the missing one; `git worktree list` marks lane-b `prunable` |
| `doctor coordination`, `doctor topology` | ok / nothing |
| `context list` | the only place the damage appears: WP01 `Active`, WP02 and WP03 **`Orphaned`** |
| `agent context resolve WP02` | success, `workspace_path` the missing directory (does not check it exists) |
| `implement WP01` again | re-claims; the **uncommitted `a.py` is untouched** |
| `implement WP02` again (dir gone, branch intact) | silently **re-creates the worktree from the lane branch** ("Reused lane lane-b"); WP02's commit is present; no warning |
| `implement WP03` again (branch and worktree gone) | **refused** with the recorded lane work tip and two choices: restore with `git branch <lane> refs/spec-kitty/lane-tip/<lane>` or deliberately abandon with `git update-ref -d refs/spec-kitty/lane-tip/<lane>`. Work is never silently dropped. The tip ref `refs/spec-kitty/lane-tip/*` (written by the recorder, and at claim) is what saved it |
| `context cleanup` | cleaned the orphaned context entry for lane-c |
| `doctor coordination --fix` | "ok" (nothing to do for lanes) |
| after restoring the branch (my probe used the saved SHA, which equals the printed ref) then `implement WP03` | "Reused lane lane-c": worktree re-created with the commit |
| `mission-type close --discard --force` with WP01's dirty worktree | partly ran ("Coordination worktree torn down" although there is none), removed lane-b/lane-c worktrees, then **refused** `MERGE_UNSAFE_WORKTREE_DIRTY` for lane-a; lane-a worktree and branch kept; exit 1 |

Summary: damage to lane workspaces is invisible to `next`, status, `doctor`, `doctor workspaces`; `context list` and `implement` find it. Repair is by re-running `implement`
(for a lost directory) or following the printed `git branch … refs/spec-kitty/lane-tip/…` recipe (for a lost branch). Uncommitted work is preserved and blocks teardown.

## 17. J5 isolation: why a custom-type run on `main` is sometimes refused (J5b)

Four runs of the same custom type in one repo (`out/j5b/rc9`): V1 and V2 on `main` ran to `terminal` (4 `next` calls each) while `kitty-ops/` and `kitty-specs/` were **untracked**; after
`git add -A && git commit` of those leftovers on `main` (V3), the first `next` worked and the second and later returned `blocked … OpWriteRefused: Refusing to open the Op: its Op record would
be written … on protected branch 'main', where the record cannot be committed`. V4, on a topic branch, ran clean. So the refusal is triggered by **Op records being tracked on `main`**, not by `main` alone. [Interpretation] the
Op writer first writes untracked records silently on `main`; once records are tracked there, the protection check engages. This also explains why my scripted J5-E (after merging a topic branch with tracked `kitty-ops/`) was refused.

## 18. J4 without the PROBE events (`out/j4-noprobe/rc9`)

Without the hand-written gate events, `plan` and `documentation` still reach `terminal` (they only need agent-authored files); **`research` stops at `gathering`:
"Insufficient sources documented (need >=3)"** (stuck on the second identical block; drive-end `stuck:`). With the PROBE (section 4, `out/j4/rc9`) research reaches `output` and `terminal`. Both records exist per build now (`run-all.sh`).

## 19. What the lanes topology does that `single_branch` does not (observed)

- Creates per-WP **lane branches and `.worktrees/<slug>-lane-<id>` checkouts**, and a Mission branch that lane work merges into; `single_branch` does all work in the one root checkout on the Mission topic branch.
- Computes `lanes.json` from ownership and dependencies, so independent WPs run **in parallel** (`implement WP01` and `WP02` both succeed at once; `single_branch` allows one `in_progress` WP per checkout, `WRITE_CHECKOUT_OCCUPIED`).
- **Auto-merges dependency lanes into the dependent lane at allocation**, and refuses the allocation when that merge conflicts (a conflict check that `single_branch` cannot have).
- Adds consolidate-time machinery: per-lane merge into the Mission branch, stale-lane detection with auto-rebase, `LANE_MOVED_AFTER_APPROVAL` window checks, rollback to a pre-run snapshot with a printed report, `--resume`/`--abort`, lane cleanup with recreate hints.
- Adds recovery state: `refs/spec-kitty/lane-tip/*` refs, `context list` Orphaned entries, `DESTROYED_LANE`-style refusals, reuse of an existing lane branch when its directory is lost.
- Needs an unprotected target branch (`LANES_PROTECTED_TARGET_REFUSED` on `main`); status/claim commits then land on that target branch in the root checkout.
- Costs: conflicts between parallel lanes force a **re-review** of the later lane; the same text conflict is reported twice (at dependent-lane allocation and at consolidation).

## 20. Lifecycle table additions (lanes)

| Move / state | Caused by | Note |
|---|---|---|
| planned → for_review (no claim, no in_progress) | `move-task WP03 --to for_review` in lane-c with a commit present | accepted when implementation evidence exists, even though `implement` failed; gate then fails later at consolidate (`LANE_MOVED_AFTER_APPROVAL`) |
| lane allocated / reused | `agent action implement` (first call creates; later call "Reused lane") | |
| lane worktree orphaned | worktree directory removed by hand | status unchanged; `context list` shows Orphaned |
| lane destroyed | branch + worktree deleted | next `implement` refuses and prints restore / abandon commands |
| lane merged, removed | `consolidate` | worktrees, lane branches, Mission branch removed; recreate hints printed |
| consolidation refused and rolled back | `consolidate` with stale overlapping lane | record "rebaselined"; `--resume` repeats the refusal; `--abort` clears |
| WP reopened for re-review | `move-task --to planned --review-feedback-file` (printed as remedy) | not run to completion |
| Op records tracked on `main` | `git add` of `kitty-ops/` | later custom-type `next` calls refused `OpWriteRefused` |

## 21. Remaining gaps after the follow-on

- The re-review route after a lane conflict (reopen WP02, `--incorporate lane-a`, re-approve, consolidate) was printed but **not run to a successful merge**.
- `lanes_with_coord` / `coord` (coordination branch) not run; whether declaring `shared.txt` in both WPs' `owned_files` forces one lane not run.
- J1L/J6L were run once each (plus the clean J1L). Mission numbers and SHAs differ per run; `compare.sh` normalises them.

---

# Part B: the merged baseline (B1, e7ad884e)

Delegate `python-pedro`, same run method. Under test: `builds/b1-build/.venv/bin/spec-kitty` (reports `4.0.0rc10`), an **editable source build**, not a wheel;
the instrument on PATH stayed `4.0.0rc9`. Sources read: `post-merge/b1.md`, `pr-8393-body.md`, `core-b1/docs/changelog/unreleased/core-consumes-only.breaking.md`
("the changelog" below) and the source lines cited. [Observed] unless marked.

**Runs on record.** `b1-raw`: every original script unchanged (`out/*/b1-raw*/`). `b1ref`: adapted runs (`out/*/b1ref*/`; J4 without PROBE in `out/j4-noprobe/b1ref`).
The label `b1` was left to other delegates who were running my scripts in the same directory. Compare: `./compare.sh j1 rc9 b1ref`; `python3 adapt/cmp.py <rc9 transcript> <b1 transcript> 300` lists exit-code differences.

**Environment caution.** RC9 and B1 both write the user-global `/root/.claude/skills` (and `~/.kittify`). Concurrent runs produced
`global_skills: Global asset inventory changed … re-run the command` refusals. Affected runs (J1L, J2, one J4 command) were repeated, and `lib.sh` now retries that refusal
and writes a `[environment: …]` line. One cosmetic instance may remain in a J4 transcript. My B1 runs also changed that shared skill directory (B1 retires nine skills); the next RC9 run re-writes it. Do not run two CLI versions at once.

## B1. Adaptations needed (each one is something a consumer upgrading from RC9 must change)

| Adaptation | Where | Why |
|---|---|---|
| `mission-type add <Open Packs definition>` + commit, after every `init`, before any create | `lib.sh::b1_supply` (J1, J1b, J2, J4, J6, J7, J8, J1L, J6L) | no Mission Type is bundled; `MISSION_DEFINITION_NOT_FOUND` (changelog). The commit must be on the branch new Missions are cut from (seen in an unscripted probe: supply committed on a Mission branch was "absent" for the next create) |
| Rewrite custom types: `.kittify/missions/<key>/mission.yaml` (`mission:`, `steps[].agent_profile`, final `retrospective`) → `<id>.mission-type.yaml` + `steps/*.prompt.md` | `defs/`, `j5-b1-definitions.sh` | the RC9 format is not found (`MISSION_DEFINITION_NOT_FOUND`, "holds no *.mission-type.yaml"); `agent_profile`, `contract_ref`, `requires_inputs` → `MISSION_DEFINITION_UNSUPPORTED_FIELD` |
| Start a custom Mission with `agent mission create --mission-type`, not `mission-type run <key>` | `j5-b1`, `j5b` | `run` now starts from the definition recorded at create |
| Accept `kind: step` with `guard_failures` as a block (RC9 said `kind: blocked`) | `lib.sh::drive_next` | observed; not found in the changelog |
| `dispatch --dry-run` gone; unknown `--profile` no longer refused | none (J3 runs unchanged, records it) | changelog |
| Commit a recorded definition before creating the next Mission | J8 | `WRITE_CHECKOUT_DIRTY` otherwise |

## B2. Overall table

| Journey | RC9 | B1 unchanged script | B1 adapted | What differs, and why | Class |
|---|---|---|---|---|---|
| J1 delivery | completed | fails at create (40 of 44 steps nonzero) | **completed** | same lanes moves, same `next` states, same 39-line event log. Waiver-only accept now passes (below) | changed on purpose (supply); one difference not explained by the changelog |
| J1b `next` loop | re-emits WP01, no claim | fails at create | same as RC9 | none | same |
| J2 refusals | as section 2 | fails | same refusals and overrides | **#8382 walk-around still works; doctor still advises `claimed→planned`, still refused with `--force`** | same; neither oddity fixed |
| J3 Op | as section 3 | only `--dry-run` fails | = raw | `--dry-run`/`--brief` removed; no routing, `action: dispatch`; no profile → `profile_id: null`; unknown profile **accepted** with `profile_verified: false`; no governance text (`governance_context_available: false`) | changed on purpose (changelog, "`dispatch` records an Op and nothing else") |
| J4 types | research/plan/documentation reach terminal (research only with PROBE) | all creates refused | same, with Open Packs definitions | research still stuck without hand-written events (`source_documented`, `publication_approved`: still no writer in `core-b1/src`); accept now refuses "The recorded runtime declares no review step" (research, documentation); close still impossible | changed on purpose (definitions), limitation unchanged |
| J5 custom | ran, no guards | refused (not supplied) | supplied route works | see B4 | changed on purpose; one surprise (step-name guards) |
| J5b `OpWriteRefused` | refused once Op records tracked on `main` | refused at supply | four runs, all clean, including with committed `kitty-ops/` | [Interpretation] definition steps carry no `agent_profile`, so `next` opened no Op (only `kitty-ops/lifecycle/` records). Explicit `dispatch` on tracked records not tested | not reproduced on this route |
| J6 recovery | as section 6 | fails | same | `next --json` on a corrupt log **still prints a traceback**; `agent status doctor` now exits 1 (B6) | same; one new advice problem |
| J7 machine | contract 1.40.0 | fails | same outcomes call for call | contract **2.0.0**, `answer-decision` gone | changed on purpose |
| J8 upgrade | 3 clone-local migrations, no stop | (original J8 fails at create) | real upgrade, B3 | new | changed on purpose; dry-run gap |
| J1L lanes, clean | completed, all lanes removed | fails at create | **completed**, same | none | same |
| J1L lanes, conflict | refused at WP03 allocation, then at consolidate (stale lane-b), rollback | fails at create | same | none | same |
| J6L lanes damage | as section 16 | fails | same | only `agent status doctor` exit 1 (B6) | same |

**J1 accept waiver.** On RC9, `--waive-path-conventions` still refused for the missing `contracts/` (I had to declare `contracts: none`). On B1 the waiver alone passes. [Read] `core-b1` `acceptance/summary_core.py` still keeps a missing
*Mission artifact* `contracts/` blocking under that waiver. [Interpretation] the Open Packs `software-dev` definition names `contracts/` only as a path convention, not an expected artifact, so it is no longer treated as one. The changelog does not mention it.

## B3. J8: upgrading the real RC9 projects

Source: copies of my RC9 J1 project (Mission finished) and RC9 J6 project (WP01 `in_progress`, `greet.py` uncommitted), in `journeys/keep/`. Transcript `out/j8-b1/b1ref`.

**Finished Mission.** `upgrade --yes`: 4.0.0rc9 → rc10, the three clone-local migrations plus `4.0.0_remove_pack_rendered_commands`; one committed file (`.kittify/metadata.yaml`); a notice that `.kittify/charter/activation.yaml` is kept and no longer read, that `mission_type_activations` is no longer read and `requires_inputs` types are refused.
**History is readable**: status board, `status validate`, lifecycle, `next` (`done`), `orchestrator-api mission-state`, `events tail` all answer the same; `status.events.jsonl` is byte-identical before and after. `mission-type record` also **accepted a finished Mission** (help says "unfinished"). A new Mission is refused until a definition is supplied.

**In-flight Mission.**

| Step | Observed |
|---|---|
| before upgrading, on B1 | `next` refuses (`MISSION_DEFINITION_NOT_FOUND … records no mission-type definition`); **`agent action implement WP01` still resumes and claims** (no definition needed) |
| `upgrade --dry-run` | forecasts the migrations and **says nothing about the in-flight stop** |
| `upgrade --yes` | refused `UPGRADE_IN_FLIGHT_MISSIONS`, "2 of 2 work packages not approved, done or canceled", "Nothing was changed", offers `--in-flight wait|salvage`. Same from the Mission branch and from `main` |
| `upgrade --yes --in-flight wait` | exit 0, "Waiting, as chosen: nothing was changed. Reinstall the earlier spec-kitty CLI …" |
| `upgrade --yes --in-flight salvage` | upgrades and auto-commits; `next` then still refuses until recorded |
| `mission-type record <mission> <software-dev dir>` | writes `kitty-specs/<m>/mission-type/` + `provenance.yaml`, `recorded_after_creation: true`; wrong type → `MISSION_DEFINITION_ID_MISMATCH`; twice → `MISSION_ALREADY_RECORDED` |
| after record | plain `upgrade` no longer stops (unfinished work is fine once a definition is recorded) |
| finish on B1 | **the salvaged RC9 Mission completed**: implement, review, approve both WPs, verdicts, accept, consolidate; lifecycle `recently_completed`, mission number assigned |

Not run: an in-flight Mission whose WPs are all `approved` (the stop should not fire); a lanes Mission in flight; a custom-type Mission in flight; salvage of an RC9 custom-type Mission (`SALVAGE_STEP_NOT_IN_DEFINITION`); `--in-flight` with several Missions.

## B4. J5: supplied definitions on B1 (`j5-b1-definitions.sh`, `out/j5-b1/b1ref`)

Supply refusals: RC9 format `MISSION_DEFINITION_NOT_FOUND`; `agent_profile` / `contract_ref` / `requires_inputs` `MISSION_DEFINITION_UNSUPPORTED_FIELD` (the message lists accepted fields); missing prompt file `MISSION_DEFINITION_REFERENCE_INVALID`; same id twice `MISSION_DEFINITION_DUPLICATE`; create of an unsupplied type `MISSION_DEFINITION_NOT_FOUND`. Create with no `--mission-type` picks `software-dev` when supplied. Each Mission records the definition plus a `provenance.yaml` with a digest.

| Definition | What it did at each step | `accept` / `close` |
|---|---|---|
| field-study (my RC9 type, converted; declares no outputs) | frame, investigate, challenge advance on `success`; **publish blocks "Required artifact missing: release.md"**, which it never declared, **and stays blocked after that file is written and committed**: the Mission cannot finish | refused: no review step, "remaining steps: publish" / "has not been merged" |
| impl-study (step `implement`) | frame; `blocked "No action mapped for WP step 'implement'"`; next call terminal (implement skipped) as on RC9 | refused (no status log, no `lanes.json`) / not merged |
| architectural-research (unfamiliar) | frame-question (needs `research/inquiries/*.md`, `research/question.md`), investigate (`research/evidence/*.md`), challenge-findings (`research/challenges/*/*.review.md`), publish-findings (`research/findings/README.md`), terminal. All declared outputs enforced | refused "declares no review step"; path conventions `research/` / not merged |
| retirement (unfamiliar) | inventory (`retirement/liabilities/*.md`), characterise-guarantees (`retirement/guarantees.md`), **remove (implementer role, no output, advances on say-so)**, qualify-absence (`retirement/absence-report.md`), terminal | same |
| software-delivery (control) | specify, plan (`plan.md`), tasks blocks "Required: at least one tasks/WP*.md file" (my driver does not author WPs) | refused |

- **Declared outputs are now enforced** for unfamiliar types (RC9 ran a custom type with no guards at all). A step that declares none still advances on the agent's word.
- **Guards are also still keyed on step *names*.** [Read] `core-b1` `runtime/next/runtime_bridge_cores.py::STEP_GUARDS`: any definition with a step called `specify`, `plan`, `research`, `scoping`, `methodology`, `gathering`, `synthesis`, `output`, `discover`, `audit`, `design`, `generate`, `validate` or `publish` inherits the built-in file requirement (`publish` → `release.md`), in addition to what it declares. The comment calls this an Operator ruling ("Key guards on step ids"). The pull request body says guards come from "what the definition declares, not from a Mission Type id": true about the id, but a project author cannot see the name-based rules in the definition format.
- No non-work-package Mission can be accepted, consolidated or closed, on either build.

## B5. Per-journey classification of the remaining differences

- **Changed on purpose** (changelog / PR body): no bundled types and supply route; definition format and unsupported fields; `dispatch`; contract 2.0.0; `charter`, `migrate activation-ledger` and related commands gone (the unchanged J4/J8 calls now exit 2); nine skills removed (45 → 36 skill directories in a fresh project); upgrade stop and salvage; `accept` requires a recorded definition.
- **Changed and not explained by the changelog or PR body**: waiver-only accept passing (J1); `kind: step` carrying guard failures; `upgrade --dry-run` silent about the in-flight stop; step-name guards surfacing on project types (explained only in a source comment).
- **Fixed**: neither of the two RC9 oddities. The J5b `OpWriteRefused` no longer arises on the definition route (not the same as a fix, see table).
- **Same**: all lifecycle moves and refusals, lanes and consolidation including both conflict refusals, lane damage and repair, corrupt-log behaviour (traceback included), Op record files, the `migration:backfill_runtime_state` subtask reset on accept, the `claude`-string review identity.
- **Newly broken or suspect**: B6 (the unpassable `publish` step first).

## B6. Suspected new problems (each seen once; not confirmed against a wheel)

1. `agent status doctor` exits 1 with "⚠ 1 shared assets could be migrated. Run 'spec-kitty migrate'" (J2, J6, J6L), while the changelog says bare `migrate` no longer moves shared files and only shows help. [Hypothesis] it is triggered by `~/.kittify` assets left by RC9, which a real upgrader would also have. I did not run the suggested command.
2. `init` from this build placed `.kittify/memory/*.md` (Core's own internal notes, e.g. `058-architectural-review.md`) in the scratch projects. [Hypothesis] an artefact of the editable build reading the build repository's `.kittify/`; **check on a wheel before treating it as a defect**.
3. `upgrade --dry-run` not forecasting `UPGRADE_IN_FLIGHT_MISSIONS` (B3).
4. **A project type with a step named `publish` can never finish.** Observed: `kitty-specs/<m>/release.md` written and committed, `next` still answers "Required artifact missing: release.md" (three times). [Read] `core-b1` `runtime/next/runtime_bridge_io.py::_presence_filenames_for` / `gather_artifact_presence` only looks for files the recorded definition declares (plus the two tasks files), while `STEP_GUARDS["publish"]` requires `release.md` regardless. So the guard can never see a file the definition did not declare. [Interpretation] the same applies to the other name-keyed guards with a fixed filename (`design`, `audit`, `discover`, …) when their file is undeclared; only `publish` was run. Workaround by inference, not run: declare `release.md` as an output of that step, or rename the step. This is the most serious new problem found here.

## B7. Not run, and limits

- Charter-provider governance (none established), `init --mission-type` (I used `mission-type add`), archive/`.zip` supply, `mission-type record` on a custom in-flight Mission, `lanes_with_coord`, the lane re-review route to completion, a wheel build of B1, real agents following the prompts.
- Each adapted journey once (J2 and J1L repeated after the environment refusals). Pre-remediation `main` was not built or read for this part.
- Guidance artefacts: profile as in Part A; the B1 changelog was accurate and used; `b1.md` accurate. No Open Packs procedure used; Open Packs **definitions** were used as inputs.
- Bias check: I went looking for the two known oddities, and may have under-sampled B1-only surfaces (Charter seam, archive supply). "Same" means same exit codes and the outputs I read, not a full diff review of every line.
