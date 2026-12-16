---
title: "Hidden Treasure: operational evidence"
description: Eight executed probes of the real Spec Kitty CLI at one Core pin, in throwaway repositories. Reports what the CLI did; grades nothing. Evidence, not guidance.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, hidden-treasure, operational-evidence, executed-probes, historical-evidence]
related:
  - research
  - context/architect-direction-2026-12-11-hidden-treasure
---

# Hidden Treasure: operational evidence

> [!WARNING]
> **Research evidence. Not guidance, not architecture, not a decision.**
> This is the empirical line of Operation Hidden Treasure, and deliverable D
> of the commission (representative operational evidence). It ran the real
> Spec Kitty CLI in throwaway git repositories and recorded what happened. It
> read a handful of Core source and test files to anchor explanations. It
> deliberately read no Wayfinder, Kitty Events, Charter or open-packs
> content. It shares the commission's framing with the other lines and is
> not independent corroboration of them.
>
> **Scope of every statement below.** Every probe used one topology
> (`lanes`), one mission type (`software-dev`), two work packages, one clone
> and no remote. Each behaviour was observed once unless stated otherwise.
>
> **This line reports behaviour. It does not grade it against any target
> architecture.** Nothing on this page is ratified or decided; the few
> interpretations are the line's own.
>
> **The probe scripts and raw outputs are not held in this repository.**
> They existed only in the session that ran the probes. The command
> sequences and trimmed outputs below are what was carried over; paths are
> generalised to `<project>` and the mission slug to `<mission>`.
> "Draft" above means unapproved.

The executive debrief and the index of the investigation are on the
[Hidden Treasure README](./README.md).

## Pin, labels and method

**Pin.** Core `open-kitty/spec-kitty` at
`b7b31eceeb1a84342a4707726191bd95f5b69356`. The CLI reports itself as
`0.5.0-dev`. Source and test files are cited as `path:line` under that pin,
as evidence and never as intended architecture. No other repository was
read.

**Evidence labels.**

| Label | Meaning |
|---|---|
| [O] | Observed in code at the pin |
| [X] | Reproduced by execution |
| [H] | Historical evidence |
| [I] | Interpretation |
| [?] | Hypothesis |
| [Rec] | Recommendation |

This page uses [X], [O], [I] and [?]. It makes no recommendation.

**How the probes were run.**

- Throwaway git repositories, a probe-local `HOME`, XDG directories and
  `TMPDIR`, no remote, and `--origin-check off` wherever the CLI would
  otherwise contact `origin`.
- Environment: `SPEC_KITTY_TEST_MODE=1`, `SPEC_KITTY_ENABLE_SAAS_SYNC=0`,
  `SPEC_KITTY_NO_UPGRADE_CHECK=1`, `SPEC_KITTY_TEMPLATE_ROOT` set to the
  Core checkout.
- Explicit `--topology lanes`; work packages WP01 and WP02; target branch
  `work`, which is not a protected branch; default squash strategy.
- Actors were plain strings passed with `--agent` (`agentA`, `agentB`,
  `agentC`, `agentR`). No model or profile was recorded on any claim.
- Transitions were driven by hand with the agent-facing subcommands. No
  language-model agent took part. Reviews were mechanical approvals.

## Findings first

### The ten most consequential observations

| # | Observation | Probe | Label |
|---|---|---|---|
| F1 | The work-package status record is rebuilt deterministically from the event log. The snapshot (`status.json`) has no authority: deleting it, or making it lie, changes no read result, and the next mutating command silently overwrites it. | P-4 | [X] |
| F2 | The event log has no completeness protection that the CLI checks. Removing a middle event or truncating the tail is detected **only** as drift against a snapshot that still happens to exist. Once the snapshot is re-materialised, nothing in the working tree records the loss, and the next mutating command commits the shortened log. | P-4 | [X] |
| F3 | A failed landing rolls every branch back to the pre-run tips and says so ref by ref. This held for a content conflict with the target, for a stale lane, and (through `--abort`) after `SIGKILL`. | P-6, P-5 | [X] |
| F4 | After `SIGKILL` between "squash commit on target" and "record work packages done", the forward path (`--resume`) did not converge. It reported "produced no changes" and rolled the **target branch** back, removing the landed commit. A further plain run then landed again and completed. The end state was correct; the path was abort-and-redo, not resume. | P-6 | [X] |
| F5 | A claim is held by a bare name. A second actor is refused. Nothing detects that the first actor is gone: the dead process id is recorded but not checked, and staleness is "minutes since last commit" on the board and day thresholds in `status doctor`. Takeover needs `--force`, which the refusal text names. | P-1 | [X] |
| F6 | After a forced takeover, the two places that answer "who implemented this?" disagreed. The snapshot kept `implementer_of_record: agentA` (departed), while the landing gate treated the work package as not independently reviewed when `agentB` (the finisher) approved it. The move-time gate let `agentB` approve their own completion with `--force`; the landing gate refused it. | P-1 | [X] |
| F7 | Declared file ownership (`owned_files`) is enforced at planning, where overlap between independent work packages refuses finalisation, and is advisory afterwards. An out-of-scope edit drew a commit-hook warning; the review range offered to the reviewer was path-filtered to the work package's own scope; and the out-of-scope content landed on the target, overwriting the owning work package's reviewed change while that work package was marked `done`. | P-5 | [X] |
| F8 | Retirement is not checked against dependants at the moment of retirement. It is checked at landing. Cancelling an approved work package that an approved dependant was built on proceeded (with `--force`, needed for an unrelated ownership reason). Deleting a lane branch out of band was invisible to the board and to `status doctor`. In both cases `consolidate` then refused, fail-closed, with a specific diagnosis. | P-3 | [X] |
| F9 | Direct governed operations (`dispatch`, producing an Op record) and mission work packages are separate record models with no shared status, review or history. A free-form Op cannot be correlated with a work-package claim. The Op close accepts an unverifiable commit SHA and a non-existent artifact path. Uncommitted Op records then blocked an unrelated mission command with a dirty-tree refusal. | P-2, P-8 | [X] |
| F10 | Governance context is resolved live at each step, not pinned at mission start. Adopting a charter mid-mission changed the routing of an identical `dispatch` request (generic fallback became `ROUTER_AMBIGUOUS` over five profiles), invalidated the analysis report (blocking resumption of an in-progress work package until it was re-recorded), and grew the same work package's implementation prompt from 182 to 619 lines. The status log records nothing about which governance applied. | P-8 | [X] |

### Stable, adequate things

These are findings in their own right.

- **[X]** Project bootstrap through `finalize-tasks` worked first time from
  `--help` text plus one seeded-spec recipe taken from Core's own end-to-end
  test. `init` commits its own writes and honours a redirected `HOME`.
- **[X]** Reducer determinism: the rebuilt snapshot equalled the original
  byte for byte apart from `materialized_at`. Physical reordering of lines
  and a duplicated line changed nothing (P-4, variants G and H). This is
  consistent with **[O]** `src/specify_cli/status/reducer.py:104-108,179-184`
  (sort by `(at, event_id)`, de-duplicate on `event_id`) and with the
  assertion in **[O]**
  `tests/status/test_reducer_recovery_integrity.py::test_duplicated_committed_batch_folds_to_the_same_snapshot`,
  which was read and not run.
- **[X]** A torn trailing line in the log is a hard, precisely located
  refusal for both reads and writes ("Invalid JSON on line 26"), not a
  silent skip (P-4, variant F).
- **[X]** Every landing refusal observed (six distinct ones) left all
  branches at their pre-run commits and printed a per-ref rollback table.
- **[X]** Planning-time ownership analysis did real work. Overlapping scopes
  on independent work packages were refused. Overlapping scopes on a
  dependent pair were collapsed into one shared lane. Disjoint independent
  work packages got two parallel lanes. A dependent work package's lane was
  based on its dependency's lane tip.
- **[X]** Approval events carry the reviewed lane head
  (`policy_metadata.lane_head`). That was sufficient to recreate a destroyed
  lane branch and pass the landing dry run again (P-3).
- **[X]** Remedies printed by refusals were sufficient in five of the seven
  cases where they were followed literally (P-7).
- **[X]** Removal of lane worktrees at landing is conservative. A lane whose
  tip content was not on the target was kept, with a reason code. Lanes
  whose content landed were removed, with a printed recreate command.

### Things that behaved differently from their own text

- **[X]** The stale-lane refusal's recipe says re-entering `agent action
  implement <WP>` "refreshes the lane through auto-rebase; if the
  auto-rebase stops on a conflict, resolve it in the lane checkout the
  command names". On re-entry no rebase was attempted or mentioned, and the
  lane was unchanged. A manual `git merge` of the mission branch in the lane
  worktree was needed (P-6). The differently worded recipe for the
  sibling-lane case (`--incorporate lane-a`) did work as written (P-5).
- **[X]** `TARGET_BRANCH_CONTENT_CONFLICT` says "Update the mission branch
  against the current target branch." Doing exactly that does not resolve
  it: the lane merges were rolled back, so the mission branch no longer
  holds the conflicting content. It produces a second, more accurate refusal
  naming the lane.
- **[X]** `REVIEW_NOT_INDEPENDENT` recovery says to run `agent action review
  <WP> --agent <reviewer>`. That is refused for an `approved` work package,
  with a second remedy (`move-task --to for_review`) that works.
- **[X]** The lock-held message after a hard kill reads "remove the lock
  file manually: spec-kitty consolidate --abort". The stated manual action
  is a command. `--resume` is not reachable while the lock exists. The lock
  carries no process id or host (its content is a mission id and a
  timestamp), so "another merge may be running" cannot be told from "the
  last one died".
- **[X]** `validate` describes a deleted middle event as "a clock-skew
  ordering anomaly … the reducer re-orders it" (a warning, exit 0 once the
  snapshot is refreshed). The reducer did not re-order anything: the
  approval was not applied and the work package read as `for_review`.
- **[X]** `consolidate --abort` printed "state and workspace cleaned up"
  while the temporary merge worktree (`kitty-merge-*` under the temporary
  directory) remained registered in `git worktree list`. It was still
  registered after the mission completed.

## Shared setup, and how intelligible it was

**[X]** The sequence that produced a claimable mission:

```sh
git init -b main <project> && cd <project>
spec-kitty init . --ai claude --non-interactive
# seed src/a/a.py, src/b/b.py, src/shared.py; commit
git checkout -b work
spec-kitty agent mission create demo --mission-type software-dev \
  --topology lanes --target-branch work \
  --branch-strategy already-confirmed --json      # plus name and purpose
# hand-write kitty-specs/<mission>/spec.md (one FR table); commit
spec-kitty agent mission setup-plan --mission <mission> --json
# hand-write tasks.md and tasks/WP01-*.md, tasks/WP02-*.md with
# `owned_files` front matter (src/a/** and src/b/**); commit
spec-kitty agent mission finalize-tasks --mission <mission> --json
printf '# Analysis\n\nNo issues found.\n' |
  spec-kitty agent mission record-analysis --mission <mission> --input-file -
```

One work package, from claim to approval, was then driven as:

```sh
spec-kitty agent action implement <WP> --agent <impl> --mission <mission>
# edit and `git commit` in .worktrees/<mission>-lane-<x>
spec-kitty agent tasks mark-status <T> --wp <WP> --status done --mission <mission>
spec-kitty agent tasks move-task <WP> --to for_review --agent <impl> \
  --mission <mission> --note "Ready"
spec-kitty agent action review <WP> --agent <reviewer> --mission <mission>
spec-kitty agent tasks move-task <WP> --to approved --agent <reviewer> \
  --mission <mission> --note "Review passed"
```

Observations that bear on operational intelligibility:

- **[X]** `finalize-tasks` rewrote the work-package front matter (adding
  `dependencies`, `requirement_refs`, `authoritative_surface`,
  `execution_mode` and branch-strategy prose), wrote `lanes.json`,
  `status.json` and `acceptance-matrix.json`, emitted two `genesis →
  planned` events and made three commits on the target branch.
- **[X]** Two work-package files with identical front matter (`owned_files:
  [src/a/**]`) gave different outcomes depending on body prose. With the
  body "Change files under src/a/." finalisation succeeded
  (`authoritative_surface: src/a/`). With the body "Do the change." it
  refused: "authoritative_surface 'src/a/**/' is not a prefix of any
  owned_files entry: ['src/a/**']". **[?]** The cause was not traced.
  **[O]** `src/specify_cli/ownership/inference.py:221-272` would return
  `src/a/` for that single entry, so another inference path is involved. The
  effect is that a validator rejected a value the tool itself inferred.
- **[X]** The first `agent action implement` is refused with
  `analysis_report_required` and a two-step remedy, which works literally.
  The recorded report accepted three lines of arbitrary text and stored
  `verdict: unknown`, `analyzer_agent: unknown`, empty issue counts, and the
  SHA-256 of spec, plan, tasks and charter. **[I]** In this configuration
  the gate enforces presence and input freshness, not analysis content.
- **[X]** The word "lane" names two different things in one command's
  output: the execution lane (`lane-a`) and the status lane (`planned`,
  `in_progress` and so on). The CLI also prints "moved to 'doing'" for a
  transition recorded as `in_progress`.
- **[X]** Cost of record-keeping on the target branch: a two-work-package
  mission taken straight through produced 32 commits on `work` after the
  seed commit, one of which touched `src/` (the squash). The status log held
  35 lines. Each CLI invocation took roughly 2.5 s of CPU. Building one such
  mission to "both approved" took about a minute of wall time across about
  22 invocations.
- **[X]** With `SPEC_KITTY_TEST_MODE=1` and a redirected `HOME`, the CLI
  still wrote under the system temporary directory
  (`spec-kitty-review-prompts/…`, and two empty directories
  `spec-kitty-pytest-tmp` and `spec-kitty-test-homes`) until `TMPDIR` was
  also redirected. Implementation prompts go to
  `$HOME/.spec-kitty/spec-kitty-prompts/<hash>/`, outside the repository.
- **[I]** No knowledge of internal layout was needed to reach a claimable
  mission. It was needed later, for recovery: which file holds the merge
  lock; that `policy_metadata.lane_head` is where a lost branch tip is
  recorded; that the lane, not the mission branch, is where a target
  conflict must be resolved.

## Probe records

### P-1 Interruption and resumption across execution attempts

**Question.** WP01 is claimed by actor A, who commits part of the work,
leaves one file uncommitted and disappears. What does the record show? Can
actor B resume? Is the earlier attempt distinguishable? Is A's partial work
preserved, attributed or lost? What does recovery require?

**How it was run.** In `<project>`, after the shared setup; `-m` stands for
`--mission <mission>`.

```sh
spec-kitty agent action implement WP01 --agent agentA -m
# in the lane worktree: commit one change as agentA, leave a2.py uncommitted
spec-kitty agent action implement WP01 --agent agentB -m          # refused
spec-kitty agent tasks move-task WP01 --to in_progress \
  --agent agentB --assignee agentB -m                             # refused
spec-kitty implement WP01 -m --recover                            # nothing found
spec-kitty agent tasks move-task WP01 --to in_progress --agent agentB \
  --assignee agentB --force --note "agentA disappeared; agentB takes over" -m
spec-kitty agent action implement WP01 --agent agentB -m          # admitted
# commit as agentB; mark-status T001 done; move-task --to for_review
spec-kitty agent action review WP01 --agent agentA -m             # admitted
spec-kitty agent tasks move-task WP01 --to approved --agent agentA -m   # refused
spec-kitty agent tasks move-task WP01 --to approved --agent agentB -m   # refused
spec-kitty agent tasks move-task WP01 --to approved --agent agentB \
  --force --note "B approves own completion" -m                   # accepted
# drive WP02 to approved (agentC implements, agentR reviews)
spec-kitty consolidate -m --dry-run --origin-check off            # refused
```

**Output (trimmed).**

```text
Error: WP WP01 is already claimed for implementation by 'agentA'
Error: Agent mismatch: WP01 is assigned to 'agentA', not 'agentB'. Use --force to override.
No crashed implementation sessions found.
snapshot after forced takeover: {'actor':'agentB','agent':'agentB','assignee':'agentB',
  'implementer_of_record':'agentA','lane':'in_progress','force_count':1,'shell_pid':<A's pid>}
Error: REVIEW_NOT_INDEPENDENT: WP01 cannot be approved by its implementer (agentA::) ...
✓ Moved WP01 from in_review to approved        (agentB, --force)
Error: Reconciliation would REFUSE (fail-closed): ... REVIEW_NOT_INDEPENDENT: WP01 was approved
  without a confirmable independent review (the implementer of record and the approving actor
  are the same identity, or one of them is not recorded) ... No attestation lifts this.
```

```mermaid
sequenceDiagram
    participant A as agentA
    participant B as agentB
    participant C as CLI and status log
    participant L as Landing gate
    A->>C: implement WP01
    C-->>A: claimed, in_progress, implementer_of_record agentA
    Note over A: one commit, one uncommitted file, then gone
    B->>C: implement WP01
    C-->>B: refused, already claimed by agentA
    B->>C: move-task in_progress --force --note
    C-->>B: accepted, force true, implementer_of_record still agentA
    B->>C: implement WP01, finish, for_review
    A->>C: review claim, then approve
    C-->>A: claim admitted, approval refused REVIEW_NOT_INDEPENDENT
    B->>C: approve --force --note
    C-->>B: accepted, force_count 2
    B->>L: consolidate --dry-run
    L-->>B: refused REVIEW_NOT_INDEPENDENT
```

Further observations **[X]**:

- A's claim wrote events `planned→claimed` and `claimed→in_progress` (actor
  `{tool: agentA, role: implementer, model: null, profile: null}`) and two
  annotations, the second with `shell_pid` and `shell_pid_created_at`. It
  created a lane worktree and branch, and made three commits on the target.
- A's process was dead immediately afterwards. `agent tasks status --json`
  reported `stale: {status: fresh, minutes_since_commit: 0.6}`; `is_stale`
  is derived from last-commit age. `agent status doctor
  --stale-in-progress-days 0 --stale-claimed-days 0` reported "Healthy".
- The forced takeover is recorded as an `in_progress→in_progress` event with
  `force: true` and the reason.
- B's claim reused the same worktree. A's commit was on the lane branch (git
  author agentA). A's uncommitted file was still in the worktree, with
  nothing identifying whose it was.
- The forced approval wrote a review-cycle artifact naming `agentB` as
  reviewer.
- Later, after a rollback to `planned` and a fresh claim by B, the snapshot
  showed `implementer_of_record: agentB`.
- After landing, the target's history contains one squash commit authored by
  the git user. Per-actor git authorship exists only on lane branches, which
  are deleted (a recreate command with the SHA is printed). Per-actor
  attribution survives in the status log.

**Establishes [X].**

- Exclusive claim by name; refusal on conflict; no liveness detection in the
  paths exercised.
- The earlier attempt is distinguishable in the event log (A's claim events,
  B's forced self-transition with reason, B's annotations) and in
  lane-branch git authorship until landing.
- A's committed and uncommitted work were both preserved through takeover,
  by worktree reuse. Only the committed part is attributed.
- Recovery required `--force` plus an operator-supplied note, and nothing
  else.
- Two derivations of "implementer" coexisted after takeover. The move-time
  and landing-time independence gates reached different decisions about the
  same approval; the landing gate was the stricter one.

**Does not establish.** Behaviour when identities carry model and profile
(`tool:model:profile`), which the CLI's warnings recommend. Behaviour of
claims driven by `spec-kitty next`. Whether a rollback to `planned`, rather
than a forced self-transition, is the intended takeover route. What
`--recover` considers a "crashed session". Multi-clone behaviour, with A and
B on different machines.

**Alternative explanations.** (a) [?] `--force` at move time bypasses the
independence check by design, as an operator override, and the landing gate
is the designed backstop. The disagreement would then be layering, not
inconsistency. (b) [O] `status/review_roles.py:108-119` takes the newest
event into `claimed` or `in_progress` by a non-generic actor as the
implementer, which would make B the implementer after the takeover. The
snapshot field `implementer_of_record` evidently follows another rule, since
it stayed A. Which of the two the move-time gate used when it refused A was
not traced. (c) Admitting the displaced implementer's review claim may be
deliberate: the claim is cheap and the approval is gated.

### P-2 Direct invocation versus coordinated pursuit

**Question.** Do a direct governed operation and a mission work package
share work semantics: status, evidence, review, history?

**How it was run.** In a project with WP01 approved and WP02 in progress.

```sh
spec-kitty dispatch "Fix the comment typo in src/shared.py" --json    # Op 1
# edit and commit src/shared.py on the checked-out branch
spec-kitty profile-invocation complete --invocation-id <op1> --outcome done \
  --commit <HEAD> --artifact src/shared.py --evidence <file outside repo> --json
spec-kitty invocations list
spec-kitty dispatch "Refactor src/b for clarity" --json               # Op 2, left open
spec-kitty doctor ops; spec-kitty session-stop
spec-kitty profile-invocation complete --invocation-id <op2> --outcome done \
  --commit deadbeefdeadbeefdeadbeefdeadbeefdeadbeef \
  --artifact does/not/exist.py --evidence ev.txt --json               # accepted
spec-kitty profile-invocation complete --invocation-id <op2> --outcome failed
# in a second project: try to tie a free-form Op to a claim, then issue one step
spec-kitty dispatch "Implement WP01 of mission <mission>: change module a" \
  --profile generic-agent --json                                      # Op 3
spec-kitty agent action implement WP01 --agent agentA \
  --invocation-id <op3> --mission <mission>                           # refused
spec-kitty next --agent agentA --mission <mission> --result success --json
```

**Output (trimmed).** The raw JSON was not carried over; the strings below
are those the line quoted.

```text
dispatch (Op 1): profile generic-agent, router_confidence generic_fallback,
  governance_context_available false
complete (Op 2) with unreachable commit and missing artifact path: accepted
complete (Op 2) a second time: refused, already closed
implement --invocation-id <op3>: Dispatch Op mission identity does not match
  claim target: recorded=None
```

**Observed [X].**

| Aspect | Direct Op (`dispatch` … `profile-invocation complete`) | Mission work package (`agent action implement` … `consolidate`) |
|---|---|---|
| Record | `kitty-ops/<ULID>.jsonl` (events `started`, `completed`, `artifact_link`, `commit_link`) and `kitty-ops/ops-index.jsonl`; evidence copy under `.kittify/evidence/<ULID>/` | `kitty-specs/<mission>/status.events.jsonl` and the derived `status.json`; review-cycle files; `lanes.json` |
| States | `open` → `closed`, with outcome `done`, `failed` or `abandoned` | `planned → claimed → in_progress → for_review → in_review → approved → done`, plus `blocked` and `canceled` |
| Actor | `actor: "claude"`, the configured tool, not the caller-supplied name | the `--agent` string, with a role |
| Where the work happens | whatever is checked out (here the root checkout, on the target branch) | a dedicated lane worktree and branch |
| Review | none | independent-review gate at move time and at landing |
| Evidence | optional file; optional commit SHA and artifact paths, **not verified** (`deadbeef…` and `does/not/exist.py` accepted) | approval carries a review reference and the lane head; landing verifies reachability and attribution |
| Governance recorded | `governance_context_hash` (16 hex digits) and `governance_context_available` at start; the text is not stored | nothing in the status log; the analysis report holds the charter's SHA-256 |
| Committed to git | not in a fresh project (left untracked) | every transition committed on the target branch |
| Abandonment detection | `doctor ops` lists the open Op; `session-stop` prints a close command; `doctor ops --close-stale` exists (24 h default) | none observed short of day thresholds (P-1) |
| Mission log aware of it | no (0 occurrences of the Op id in the mission log) | not applicable |

Further:

- [X] A plain work-package claim created no Op record at all. A project that
  only ran work-package commands had no `kitty-ops/` directory.
- [X] `spec-kitty next --result success` created a third and a fourth
  record: `kitty-ops/lifecycle/<ULID>.json` (`phase: started`,
  `canonical_action_id: implement::implement`, agent, work package) and a
  git-ignored run journal `.kittify/runtime/runs/<run_id>/` holding
  `state.json`, `run.events.jsonl` and `mission_template_frozen.yaml`. It
  also committed a line in `kitty-specs/<mission>/mission-events.jsonl`. It
  left WP01 `planned`: issuing the step is not claiming it.
- [X] Evidence "promotion" of a file outside the repository stored the path
  string as the evidence body. An in-repository file's content was copied.
- [O] Op records are auto-committed only when the primary branch already
  tracks Op records (`src/specify_cli/invocation/op_commit_policy.py:173-185`).
  That explains the untracked state in a fresh project.

**Establishes [X].** At this pin, "a piece of work" is recorded in at least
four differently shaped stores, depending on the entry point: the
work-package status log; the Op record; the `next` lifecycle record with its
mission-events line; and the local run journal. The Op and work-package
models share an identifier field name (`invocation-id`) and a correlation
rule. They do not share states, review, evidence checks or history.

**Does not establish.** How Ops opened by `next`, which carry mission
identity, correlate with claims in a full `next`-driven loop: only the first
step was issued. Whether Op auto-commit, once enabled, changes the
dirty-tree interaction seen in P-8. Whether the unverified commit and
artifact links are checked by some later consumer.

**Alternative explanations.** The separation may be intended, with Ops as a
light audit trail for work not governed by a mission. The unverified links
may be deliberate, for example links to commits that will exist after a
push.

### P-3 Retirement while still needed

**Question.** WP02 depends on WP01. What refuses, proceeds or is lost when
WP01, its lane or its worktree is retired while WP02 still needs the result?

**How it was run.** WP01 approved in `lane-a`; WP02 planned.

```sh
spec-kitty doctor workspaces --prune
spec-kitty agent action implement WP02 --agent agentC -m      # lane-b at lane-a's tip
# commit WP02's change in lane-b
spec-kitty agent tasks list-dependents WP01 -m
git worktree remove --force .worktrees/<mission>-lane-a
git branch -D kitty/mission-<mission>-lane-a
spec-kitty agent tasks status -m --json
spec-kitty agent status doctor -m
# finish, review and approve WP02
spec-kitty consolidate -m --dry-run --origin-check off        # refused
git branch kitty/mission-<mission>-lane-a <lane_head from WP01's approval event>
spec-kitty consolidate -m --dry-run --origin-check off        # passes
spec-kitty agent tasks move-task WP01 --to canceled --agent operator \
  -m --note "no longer wanted"                                # refused (ownership)
# the same with --force                                       # proceeds
spec-kitty consolidate -m --dry-run --origin-check off        # refused
```

**Output (trimmed).**

```text
.worktrees/<mission>-lane-a (...-lane-a): mission_owned — MISSION_LANE: a Mission branch;
  consolidate owns its worktree
0 landed, 1 kept / No landed worktrees to prune.
WP01 Dependency Info:  Depended on by: WP02 / ⚠️ Changes to WP01 may impact: WP02
Mission Status: <mission>  Healthy                      (after lane-a was deleted)
Error: Reconciliation would REFUSE (fail-closed): approved lane lane-a: created branch
  'kitty/mission-<mission>-lane-a' does not exist in git; the lane's work cannot be attributed.
Error: Agent mismatch: WP01 is assigned to 'agentR', not 'operator'. Use --force to override.
✓ Moved WP01 from approved to canceled                  (--force)
Error: Reconciliation would REFUSE (fail-closed): LANE_MOVED_AFTER_APPROVAL: commit fd766f7
  ('src/a/a.py') on branch '...-lane-b' (lane-b) was committed before WP02's review window
  opened, and no work package's newest approval comes before it, so it is in no work
  package's review window
Recovery: ... Take the commit off the branch (for example rebuild the branch without it),
  then send the branch's work packages back for review and approve them again.
```

Further observations **[X]**: claiming WP02 while WP01 was only `approved`,
not `done`, was allowed. After the out-of-band deletion the board still
showed WP01 `approved`, with `worktree_exists: null`. The forced
cancellation showed no dependency warning. `archive create` requires a
`--by` option; the refusal for a non-terminal mission was not reached.

**Establishes [X].** Nothing was physically lost in any variant. The
dependency is not consulted when a work package is cancelled or when a lane
disappears; the consequence is caught at landing, by reconciliation of
attribution and review windows. The read surfaces (board, status doctor) did
not surface a missing lane branch.

**Does not establish.** Whether the `LANE_MOVED_AFTER_APPROVAL` recipe works
when followed; it was not attempted. Behaviour of
`--attest-canceled-superseded`. Cancellation while the dependant is still
`in_progress`. Behaviour under `lanes_with_coord`. Mission-level
cancellation or archive.

**Alternative explanations.** Late detection may be deliberate: cancellation
is cheap and reversible until landing. The diagnostic wording
("LANE_MOVED_AFTER_APPROVAL") describes the mechanism that caught the
situation, not the operator's action (cancelling a dependency), so the cause
has to be inferred.

### P-4 State reconstruction

**Question.** Which of log and snapshot has precedence? Is the log
sufficient? Is its completeness checked? Are gaps detected?

**How it was run.** State before: 25 log lines, 9 of them work-package
transitions; WP01 `approved`, WP02 `in_progress`. Each variant manipulated
`kitty-specs/<mission>/status.json` or `status.events.jsonl` by hand, then
ran the three commands below, then restored the original files.

```sh
spec-kitty agent tasks status --mission <mission> --json     # board (read path)
spec-kitty agent status validate --mission <mission>
spec-kitty agent status materialize --mission <mission>
# "next write" was one of:
spec-kitty agent tasks add-history WP02 --note "probe note" --agent agentC -m
spec-kitty agent action review WP01 --agent agentR -m
```

| Variant | Manipulation | Board (read path) | `agent status validate` | After `materialize` or the next write |
|---|---|---|---|---|
| A | none | approved / in_progress | PASS | not applicable |
| B | delete `status.json` | unchanged | FAIL "status.json is missing (run … materialize)" | rebuilt; equal to the original except the timestamp |
| C | edit the snapshot: WP01 `planned`, WP02 `done` | unchanged (the log wins) | FAIL, two "Materialization drift" errors | an unrelated `add-history` silently rewrote the snapshot to the log's truth |
| D | delete one middle event (WP01 `for_review→in_review`) | WP01 reads `for_review`; the approval is not applied | FAIL on drift against the old snapshot, plus a WARNING "clock-skew ordering anomaly" | after `materialize`: **PASS (1 warning)**; `consolidate --dry-run` then refuses "derived claim is empty while the manifest lists 2 WP(s)" |
| E | truncate the tail (drop 9 lines: the approval and all WP02 activity) | WP01 `for_review`, WP02 `planned` | FAIL on drift against the old snapshot (count, last id) | after `materialize` the snapshot agrees with the truncated log; the next command (`agent action review`) succeeded and **committed** the shortened log |
| F | append half a JSON line | error, no JSON output | FAIL "corrupt: Invalid JSON on line 26" | writes refused with the same message |
| G | duplicate one line | unchanged | PASS with a "clock-skew" warning | not applicable |
| H | swap two lines | unchanged | PASS | not applicable |

**Output (trimmed).**

```text
B  rebuilt == original (ignoring materialized_at): True
C  - Materialization drift: WP01 lane=planned in status.json but reducer says lane=approved
D  - Event <id>: from_lane 'in_review' is not the lane the preceding events produce
     ('for_review') -- a clock-skew ordering anomaly; the reducer re-orders it ...
D  Materialized <mission>: 8 events -> 2 WPs / for_review: 1, in_progress: 1
E  kept 16 of 25
E  Materialized <mission>: 5 events -> 2 WPs / for_review: 1, planned: 1
E  ✓ Claimed WP01 for review (agent: agentR ...)
E  log: chore(spec-kitty): status transition WP01 (kitty-specs/<mission>)
F  Error: Invalid JSON on line 26: Unterminated string starting at: line 1 column 93
```

**Establishes [X].**

- Precedence: log over snapshot, on every path exercised. No read path
  trusted `status.json`.
- Sufficiency: the log alone reproduces the snapshot.
- Completeness: not self-evident from the log. The only witnesses to a
  removed or truncated event were the stale snapshot, until refreshed, and
  the git history of the log file. No commit-time check prevented committing
  a log with nine fewer lines.
- Gap detection: a mid-stream gap surfaces as a mis-described warning (D). A
  tail gap does not surface at all once the snapshot is refreshed (E).
- Corruption, in the form of an unparseable line, is detected and blocks,
  with no automatic repair.

**Does not establish.** Behaviour of the mission-level events in the same
file (`MissionCreated`, `SpecifyStarted` and others), which are not counted
in `event_count` and were not manipulated. Behaviour under
`lanes_with_coord`, where the log lives on a coordination branch. Whether a
remote comparison (`--origin-check enforce`) would catch truncation relative
to `origin`. The separate tail reader's truncation detection: [O]
`tests/status/test_tail_reader_truncation.py` asserts size-based and
hash-based detection for a reader cursor, which is a different mechanism
from validating the log.

**Alternative explanations.** Git may be the intended integrity layer for
the log: every transition is a commit, so loss is recoverable and visible in
`git diff`. That would make an in-file sequence or chain redundant by
design. [O] A text search of `src/specify_cli/status/*.py` for `prev_hash`,
`hash_chain` and `sequence_number` found nothing, which is consistent with
that reading.

### P-5 Concurrent contributions, overlapping versus disjoint

**Question.** The report states none in one sentence. The probe asked what
declared ownership does, at planning, during execution, at review and at
landing, when two work packages' scopes overlap and when they are disjoint.

**How it was run.** Planning variants changed WP02's `owned_files` and
dependency before `finalize-tasks`. The execution variant used disjoint,
independent work packages.

```sh
spec-kitty agent action implement WP01 --agent agentA -m
spec-kitty agent action implement WP02 --agent agentC -m       # second worktree, same base
# lane-a: commit src/a/a.py ("a = 2")
# lane-b: commit src/b/b.py AND src/a/a.py ("a = 777"), with plain `git commit`
# both: mark-status, for_review, review by agentR, approve
spec-kitty consolidate -m --origin-check off --yes             # refused, rolled back
# recovery, as printed by the refusal:
spec-kitty agent tasks move-task WP02 --to planned --review-feedback-file <file> -m
spec-kitty agent action implement WP02 -m --agent agentC
spec-kitty agent action implement WP02 -m --incorporate lane-a --agent agentC  # exit 3
# resolve the conflict in lane-b, keeping "a = 777"; commit the merge
spec-kitty agent tasks move-task WP02 --to for_review -m
# review by agentR, approve
spec-kitty consolidate -m --origin-check off --yes             # succeeds
```

**Output (trimmed).**

```text
[spec-kitty guard] WARNING: ACTIVE_WP_SCOPE_VIOLATION: src/a/a.py is outside active_wp=WP02
  owned_files ['src/b/**']; lane_id=lane-b; context_source=canonical_status
[...-lane-b 80a425c] feat(WP02): b (and a)       2 files changed
REVIEW RANGE (WP02): f89f8d145de6..80a425c0c4b9  [recorded]
  git log --oneline f89f8d1...80a425c... -- 'src/b/**'
  ✓ lane-a → kitty/mission-<mission>
  ✗ lane-b: Lane lane-b is stale: overlapping files ['src/a/a.py']. ... lane lane-b must
    incorporate that branch itself before it is consolidated. ...
    spec-kitty agent action implement WP02 --mission <mission> --incorporate lane-a --agent <agent>
file on target: a = 777  # WP02 strayed here (kept in conflict resolution)
```

**Observed [X].**

- Planning. WP01 and WP02 both owning `src/a/**`, independent:
  `finalize-tasks` refuses ("Overlap: … claim overlapping paths"). The same
  scopes with WP02 depending on WP01: accepted, with one lane `lane-a`
  holding both. Disjoint and independent: `lane-a` and `lane-b`, both in
  `parallel_group 0`.
- Execution. Both work packages were claimed concurrently into separate
  worktrees from the same base. The out-of-scope commit drew the hook
  warning and succeeded.
- Review. The review claim printed a range filtered to `src/b/**` for WP02.
  Nothing mentioned the out-of-scope file. Approval proceeded for both.
- Landing. `lane-a` merged. `lane-b` was refused as stale on `src/a/a.py`,
  with a recipe naming `--incorporate lane-a`. The mission branch was rolled
  back and the target was untouched.
- Recovery, followed literally, succeeded. The conflict was resolved in
  favour of WP02's out-of-scope value.
- End state. The target has `a = 777`, WP02's edit. WP01 and WP02 are both
  `done`. `validate` passes. `lane-a` was **kept**, with
  "NOT_LANDED_ON_NAMED_REMOTE … has work not on refs/heads/work". That was
  the only output indicating that WP01's reviewed content is not on the
  target.

**Establishes [X].** Parallel disjoint work is isolated by worktree and
integrated in order. A textual conflict at incorporation is refused with
full rollback and a working recovery path. Ownership is a planning-time
guarantee and a commit-time advisory; it is not a landing-time guarantee. A
work package can be recorded `done` while its approved content is absent
from the target.

**Does not establish.** The non-conflicting stray case, a new file in
another work package's scope: by construction it would not trip the
stale-lane check, and whether any landing check would catch it was not run.
Behaviour with a configured `review.test_command` or pre-review gate
bindings; none were configured ("NO_COVERAGE: gate contract … declares no
binding"). Whether a human or agent reviewer reading the generated review
prompt would be directed to out-of-scope changes; the prompt file was not
inspected for this.

**Alternative explanations.** The reviewer in this probe approved
mechanically; a real reviewer might run an unfiltered diff. The conflict
resolution was itself an approved, reviewed commit, so "the review approved
it" is a legitimate reading of why it landed. The observation is that no
mechanism connected it back to WP01's ownership or status.

### P-6 Partial success across destinations

**Question.** The report states none in one sentence. The probe asked what
state is left, and what recovery takes, when a landing fails or is killed
part-way across its destinations: the lane branches, the mission branch, the
target branch, the status log and snapshot on the target, the merge state
under `.kittify/runtime/merge/`, a global merge lock and a temporary merge
worktree.

**How it was run.** Three cases, each from "both work packages approved".

```sh
# (a) a step fails: a conflicting hotfix lands on the target first
echo "a = 99" > src/a/a.py; git commit -qam "hotfix on target"
spec-kitty consolidate -m --origin-check off --yes       # refused; rolled back
# literal remedy: merge `work` into the mission branch; re-run
spec-kitty consolidate -m --origin-check off --yes       # refused: lane-a stale
# reopen WP01 with a feedback file; re-enter implement (no rebase happened);
# `git merge kitty/mission-<mission>` in the lane; resolve; re-review; approve
spec-kitty consolidate -m --origin-check off --yes       # succeeds

# (b) and (c): start a real consolidate in the background and SIGKILL its
# process group at a trigger found by polling every 50 ms
#   (b) the mission branch tip has moved
#   (c) the newest commit on `work` is the squash merge
spec-kitty consolidate -m --origin-check off --yes &     # kill -9 at the trigger
spec-kitty consolidate -m --origin-check off --yes       # plain re-run
spec-kitty consolidate -m --resume --origin-check off
spec-kitty consolidate -m --abort
```

**Case (a): a step fails [X].** The lanes merged into the mission branch.
The mission-to-target step refused with `TARGET_BRANCH_CONTENT_CONFLICT`,
naming the path. The printed rollback restored the mission branch. All five
refs were identical to before, the status was unchanged, and the state file
was re-baselined (`completed_wps: []`). Convergence required the lane-level
recovery described under "behaved differently from their own text", and then
succeeded. One lane was kept afterwards because its tip still held a
superseded version of a file.

**Case (b): `SIGKILL` after the first lane merged into the mission branch
[X].** Residue: the mission branch advanced; the lock file present; a state
file with `pre_mutation_refs` for all four branches; the temporary merge
worktree registered. A plain re-run and `--resume` both ended in an uncaught
`MergeLockError` traceback, whose message includes the remedy. `consolidate
--abort` restored the mission branch ("adopted interrupted advance") and
removed the lock; the refs equalled those before. A plain re-run then
completed: both work packages `done`, both lanes removed.

**Case (c): `SIGKILL` after the squash commit reached the target, before the
work packages were recorded done [X].** State: the target contains the
mission's content; the status says both work packages are `approved`; the
lanes and the mission branch are present; the lock is present.

```mermaid
flowchart TD
    K["SIGKILL after the squash commit is on the target"]
    S["Target holds the mission content; status says approved; lock present"]
    R1["consolidate --resume: blocked by the lock"]
    D["Lock file deleted by hand"]
    R2["consolidate --resume: both lanes skipped as already integrated"]
    N["Squash 'produced no changes'"]
    B["Rollback: target moved back to its pre-run commit, mission branch restored"]
    P["Plain consolidate: lands again with a new squash commit"]
    E["Both work packages done; lanes removed"]
    K --> S --> R1 --> D --> R2 --> N --> B --> P --> E
```

**Output (trimmed).**

```text
(a) Error: Default squash integration would conflict with newer target-branch content.
      diagnostic_code: TARGET_BRANCH_CONTENT_CONFLICT ...
      restored kitty/mission-<mission> 2efbf6a -> 867646a
(b) MergeLockError: Merge lock already held for '__global_merge__' (lock file:
      <project>/.kittify/runtime/merge/__global_merge__/lock). Another merge operation may
      be running. If not, remove the lock file manually: spec-kitty consolidate --abort
(c) Resuming merge for <mission> (0/2 WPs already done)
      Skipping lane-a (already integrated into kitty/mission-<mission>)
      Skipping lane-b (already integrated into kitty/mission-<mission>)
      Merging mission branch into work...
    Error: Squash merge of kitty/mission-<mission> into work produced no changes; target may
      already contain this tree. Retry with merge resume if recovering an interrupted merge.
    Rollback to the pre-consolidation snapshot:
      restored   work                          3d5c1f1 -> ba450f4
      restored   kitty/mission-<mission>       433063d -> 8ef139c
      unchanged  ...-lane-a, ...-lane-b
(c) plain re-run:  ✓ kitty/mission-<mission> → work   Commit: 654e7e2
      Recording merged work packages as done...
      Removed lane-a ... (recreate: git branch ...-lane-a dac92f8...)
```

**Establishes [X].**

- For the failure and kill points tried, no end state was corrupt, and
  repeated runs reached the correct terminal state.
- The pre-mutation snapshot of refs is written before mutation and is
  sufficient for rollback after a hard kill.
- Convergence after a hard kill is by rollback and redo. The resume path did
  not complete an already-landed target.
- The target branch can be moved backwards by the recovery path.

**Does not establish.** Behaviour when the landed squash had already been
pushed, or fetched by others, before the rollback. There was no remote, so
the consequence of a backwards move of a published target was not observed.
A kill during the done-recording or cleanup steps. `--strategy merge` or
`rebase`. The exit-75 `COORD_MOVED_AFTER_LANDING` path, which needs a
coordination branch. Concurrent consolidations of two missions under the
global lock. Timing-dependent results depend on where the kill landed.

**Alternative explanations.** The "produced no changes" outcome may be
specific to squash with a mission branch that was merged from the target
earlier. [O] `tests/integration/test_merge_resume.py` (classes
`TestMergeResumeIdempotence` and `TestMergeResumeAfterInterruption`) asserts
that resume skips completed work packages, but its docstring states that the
heavy work is mocked, so it does not contradict the executed result here.

### P-7 Refusals and their stated remedies, followed literally

**Question.** When the CLI refuses and states a remedy, does the remedy,
followed exactly as printed, resolve the refusal?

**How it was run.** No separate script. Each refusal met in P-1 to P-6 and
P-8 was answered first with the remedy as printed, and only then with
anything else. For example, after the landing refusal in P-1:

```sh
spec-kitty agent action review WP01 --agent agentR -m       # refused: lane 'approved'
spec-kitty agent tasks move-task WP01 --to for_review -m    # its own remedy
spec-kitty agent action review WP01 --agent agentR -m
spec-kitty agent tasks move-task WP01 --to approved --agent agentR -m \
  --note "Independent review passed"
spec-kitty consolidate -m --dry-run --origin-check off      # passes
```

**Remedies table [X].** The quoted refusal texts are the output.

| Refusal | Stated remedy | Result when followed literally |
|---|---|---|
| `analysis_report_required` | run analyze; `record-analysis --input-file -` | works (any text accepted) |
| `Agent mismatch … Use --force to override` | add `--force` (and `--note` outside the review lanes) | works; side effects in P-1 |
| missing `status.json` | `agent status materialize` | works |
| `REVIEW_NOT_INDEPENDENT` (landing) | `agent action review <WP> --agent <reviewer>` | refused; its own remedy (`move-task --to for_review`) then works; the rewind is recorded as actor `user`, role `implementer`, `force: true` |
| `TARGET_BRANCH_CONTENT_CONFLICT` | update the mission branch against the target; resolve; re-run | does not resolve; yields a more specific refusal |
| stale lane against the mission branch | reopen the work package; re-enter implement ("auto-rebase"); re-review | re-entry did not rebase; a manual merge in the lane then works |
| stale lane against a sibling lane | reopen; re-claim; `--incorporate lane-a`; resolve; re-review | works exactly as written |
| `MergeLockError` after a kill | "remove the lock file manually: spec-kitty consolidate --abort" | `--abort` works; the remedy is delivered inside a traceback |
| `record-analysis` on a dirty tree | lists the dirty paths; no command | committing the listed paths works |

**Establishes.** [X] The results in the table. [I] Refusal texts are long,
specific and usually name a command. The two that misfire both concern
*where* a conflict must be resolved (mission branch or lane) and *what a
re-entry does*.

**Does not establish.** The report records no separate limits for this
probe. The general limits apply: each remedy was followed once, in one
configuration, and only the refusals that the other probes happened to meet
were tried.

**Alternative explanations.** The report records none for this probe.

### P-8 Governance resolution under changing context

**Question.** The report states none in one sentence. The probe asked what
changes, and what is recorded, when a project adopts a charter while a
mission is under way.

**How it was run.** The project initially had no charter; WP01 approved,
WP02 in progress; the Op records from P-2 were still uncommitted.

```sh
spec-kitty dispatch "Fix the comment typo in src/shared.py" --json   # before (P-2)
spec-kitty charter interview --profile minimal --defaults --json
spec-kitty charter generate --from-interview --json
git commit -m "charter: adopt generated charter mid-mission"
spec-kitty dispatch "Fix the comment typo in src/shared.py" --json   # after
spec-kitty dispatch "Fix the comment typo in src/shared.py" \
  --profile python-pedro --json
spec-kitty agent action implement WP02 --agent agentC -m             # refused
printf '# Analysis\n\nNo issues.\n' |
  spec-kitty agent mission record-analysis -m --input-file -         # refused
git add -A .kittify/charter/interview .kittify/evidence kitty-ops; git commit
# record-analysis again: accepted
spec-kitty agent action implement WP02 --agent agentC -m             # admitted
```

**Output (trimmed).**

```text
before: profile generic-agent, router_confidence generic_fallback,
        governance_context_available false, hash 7dec…; WP02 prompt 182 lines,
        "Charter file not found"
after:  {"error":"routing_failed","error_code":"ROUTER_AMBIGUOUS", ... 5 candidates}
        with --profile: governance_context_available true, hash b966…,
        20 365 characters of governance text
Error: analysis_report_required ... Reason: stale_analysis_report / Stale inputs: - charter
Error: Refusing to record analysis report with pre-existing dirty working tree.
  - .kittify/evidence/  - kitty-ops/
resume: WP02 prompt 619 lines, with "Charter Context (Bootstrap)", a policy summary
        and an "Action Doctrine (implement)" directive list
```

Further observations **[X]**:

- The charter tooling wrote `charter.yaml` and `charter.md` (staged) and
  added a `charter:` pointer to `.kittify/config.yaml` (unstaged).
- The ambiguity was over five implementer profiles matched on the token
  "fix".
- The dirty-tree refusal also listed the interview answers. After the commit,
  `record-analysis` recorded the charter's SHA-256.
- The status log gained one annotation event. It contains no reference to
  charter or governance (0 occurrences).
- Separately, from P-2: a `next` run stores `mission_template_frozen.yaml`,
  a `template_hash` and a `policy_snapshot` in its git-ignored run directory
  at run start.

**Establishes [X].** For work-package prompts and for `dispatch`, governance
is resolved from the project's current state at each invocation. A
governance change mid-mission is noticed through the analysis-report
freshness gate, which blocks further implementation until the report is
re-recorded. Which governance a given work-package transition was performed
under is not recoverable from the status log. It is partially recoverable
from the Op record (a hash only) and from the git history of
`analysis-report.md`.

**Does not establish.** Whether the frozen mission template is what later
`next` steps use when the template file changes; the file was observed, not
exercised. Behaviour for an organisation charter pack, or for a change of
selection among existing packs; only "none to generated" was tried. Whether
already-approved work packages are affected: WP01's approval stood, and
landing was not re-run after the change.

**Alternative explanations.** Live resolution with a freshness gate may be
the intended design ("re-analyse when inputs change"). The routing change is
a direct consequence of profiles becoming available, not of drift.

## Cross-cutting observations

- **[I] Guarantees concentrate at landing.** Independence of review,
  attribution of every commit to an approved review window, presence of lane
  branches, and freshness against the target were all enforced by
  `consolidate`'s reconciliation, fail-closed and before mutation. Earlier
  steps (claim, cancel, commit, approve, out-of-band git) were permissive or
  advisory. This is a description, not an assessment. It means a mission can
  accumulate state that will be refused later, and that the refusal names
  the mechanism that caught it.
- **[I] `--force` is the general-purpose recovery lever**, and the refusals
  themselves name it. It is recorded (`force: true`, `force_count`, a
  reason). In P-1 it carried a self-approval past the move-time gate. In P-3
  it carried a cancellation past an ownership check that was not about the
  dependency at all.
- **[I] Identity is nominal.** Every actor distinction rested on the
  `--agent` string; any caller can present any name. The CLI warns that
  claims without model and profile weaken independence checks.
- **[I] Several record surfaces, one working tree.** The status log, Op
  records, lifecycle records, mission events, run journal, merge state,
  review-cycle files and prompts live in different places with different
  commit policies. They met in P-8, when one surface's uncommitted files
  blocked another surface's command.
- **[X] Reads were consistently log-derived.** No read path trusted
  `status.json`.

## Bearing on the two working hypotheses

Evidence only. This line adjudicates neither hypothesis.

**H1: valuable capital, partly obscured by entanglement.**

- Corroborating: F1, F3 and the landing reconciliation are substantial,
  working guarantees that an operator meets only through long refusal texts
  and knowledge of internal files (the lock path; where the lane head is
  recorded). Four record models for "work" (P-2) and two derivations of
  "implementer" (P-1) are the kind of accumulation the hypothesis describes.
- Contrary: the paths exercised were coherent enough that a newcomer reached
  a landed mission from `--help` in one sitting. Most remedies worked as
  printed. No probe lost or corrupted data through a crash or a failed landing. One
  reviewed change was overwritten silently by an out-of-scope edit that landed
  through a reviewed conflict resolution (F7). Much of the apparent
  complexity observed (attestations, review windows, approval stamps) did
  specific, observable work in P-3, P-5 and P-6, and was not inert.

**H2: the Wayfinder direction and Decalcification converge.** This line did
not read Wayfinder and offers no evidence on convergence. It offers only
inputs that either direction would have to account for: F2 (log completeness
rests on git), F4 (resume is rollback and redo), F7 (ownership is not a
landing guarantee), F9 (Op and work package are separate models) and F10
(governance is live, not pinned).

A caution against reading these as defects to be simplified away: each has a
plausible deliberate rationale, recorded under "alternative explanations",
and none was shown to cause loss.

## Journeys the probed situations resemble

The line read no Wayfinder content, so the report links no probe to any
journey. The pointers below were added when this page was written. Each
rests only on the match between a probe's situation and the journey's stated
title or intent in the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md).
They are aids to navigation [I]. No probe was designed against a journey's
acceptance criteria, and nothing here says a criterion is met or missed.

| Probe | Journey with a similar situation |
|---|---|
| P-2 (the direct operation) | UJ-01, a simple individual undertaking |
| P-5 | UJ-02, parallel independent contributions; UJ-04, incorporating concurrent contributions |
| P-3 | UJ-07, continued work after resource retirement |
| P-6 | UJ-08, interrupted incorporation and concurrent modification; UJ-17, partial success across destinations |
| P-8 | UJ-12, changing expectations during ongoing work |

P-1, P-4 and P-7 are left without a pointer. No journey was matched to them
with enough confidence, UJ-10 included.

## Limits

- **Sources relied on.** The CLI at the pin, executed; its `--help` output;
  a small number of source files read to anchor explanations
  (`status/reducer.py`, `status/review_roles.py`, `status/validate.py`,
  `status/work_package_lifecycle.py`, `ownership/inference.py`,
  `invocation/op_commit_policy.py`); three test files read for fixtures and
  one for a cited assertion. No tests were run. No Wayfinder, Kitty Events,
  Charter-repository or open-packs content was read.
- **Configuration.** One topology (`lanes`), one mission type, two work
  packages, one machine, one clone, no remote, no coordination branch, the
  default squash strategy, no configured test or review gates, no model or
  profile identities, no organisation charter pack, no SaaS sync. Every
  finding is scoped to that configuration.
- **Driving.** Transitions were driven by hand with agent-facing
  subcommands. There was no language-model agent and no `spec-kitty next`
  loop beyond issuing one step. Reviews were mechanical approvals.
- **Not attempted.** `single_branch` and `lanes_with_coord` failure paths;
  `accept`; `archive`; push and origin-freshness checks; mission-level
  cancel; the `--attest-*` options; a kill during done-recording or cleanup;
  concurrent consolidations; the non-conflicting out-of-scope edit;
  modifying a frozen mission template; following the
  `LANE_MOVED_AFTER_APPROVAL` recipe.
- **Repetition.** Each behaviour was observed once. The stale-lane and
  rollback behaviours were observed two or three times, in different
  projects. Timing-dependent results (P-6, cases b and c) depend on where
  the kill landed.

## Hygiene notes

- While probing, the CLI created one prompt directory and two empty
  directories directly under the system temporary directory, before `TMPDIR`
  was redirected. These were removed.
- One probe step reverted and then restored a configuration line written by
  the charter tooling (P-8). The restored state was committed before the
  observations that depend on it.
- The Core clone was not modified; `git status` was clean at the end.
- Identifiers, SHAs and process ids differ per run. The SHAs shown in the
  trimmed outputs are from the runs reported and have no meaning outside
  them.

## How the evidence was obtained

- A shared helper isolated the environment and built each project through
  `finalize-tasks` and `record-analysis`, as shown under the shared setup.
- A second helper drove one work package from claim to approval, or to an
  earlier stop.
- P-1, P-6 case (a), P-7, P-2 and P-8 were run as ordered command
  transcripts. P-3, P-4 and P-5 were scripts whose output was captured. P-6
  cases (b) and (c) used a script that polled for a trigger and sent
  `SIGKILL` to the process group.
- One line per event was rendered from P-1's status log, and the raw CLI
  output of each step was kept alongside. None of this is held in this
  repository.

## Earlier executed evidence

Two earlier investigations also executed the real CLI. They are not repeated
here.

- [Operation Switchyard](../operation-switchyard.md) executed the two
  default happy paths end to end, in throwaway repositories, at Core
  `7b376ae019`. That is a different pin from this page's.
- [Independent Lives](../independent-lives/README.md) holds its probe files
  in the repository, under
  [`probes/wp1b`](../independent-lives/probes/wp1b/), with the findings on
  [acceptance, consolidation and recovery](../independent-lives/wp1b-incidents-8009-7300.md).
