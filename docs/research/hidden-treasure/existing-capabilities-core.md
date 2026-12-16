---
title: "Hidden Treasure: existing capabilities in Core"
description: What Spec Kitty Core can do at the pin, mapped from its own implementation and records without reading Wayfinder. Research evidence, not guidance.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, hidden-treasure, core, capability-map, historical-evidence]
related:
  - research
  - context/architect-direction-2026-12-11-hidden-treasure
---

# Hidden Treasure: existing capabilities in Core

> [!WARNING]
> **Research evidence. Not guidance, not architecture, not a decision.**
> This is the Core capability line of Operation Hidden Treasure, commissioned
> by the Architect on
> [11 December 2026](../../context/architect-direction-2026-12-11-hidden-treasure.md).
> It read the Core implementation, its documents, its tests and its committed
> operational records at one pinned revision, and ran a few read-only probes.
> It deliberately did **not** read Wayfinder, so that the map is built from
> what Core does and not from what Wayfinder intends. The comparison with
> Wayfinder's intended capabilities is on the
> [capability assessment](./capability-assessment.md). This line shares its
> commission and its clones with the other lines. It is not independent
> corroboration of them.
>
> Nothing on this page is ratified or decided. Recommendations stay
> recommendations. Code and records in Core are cited as **evidence**, never
> as intended architecture. "Draft" above means unapproved. The executive
> debrief and the index of the investigation are on the
> [investigation README](./README.md).

## Pin, labels and classification

**Pin.** Core `open-kitty/spec-kitty` at
`b7b31eceeb1a84342a4707726191bd95f5b69356` (11 December 2026, package version
`4.0.0rc9`). Every `path:line` below is relative to the Core repository root
at that pin, unless another repository is named. Line numbers will drift;
symbol names are the stable part. Numbers such as #7335 are Core issue
numbers.

**Evidence labels.**

| Label | Meaning |
|---|---|
| [O] | Observed in code or documents at the pin |
| [X] | Reproduced by execution (see [how the figures were obtained](#how-the-figures-were-obtained)) |
| [H] | Historical evidence: dated, and may no longer hold |
| [I] | Interpretation |
| [?] | Hypothesis |
| [Rec] | Recommendation |

**Classification.** Each capability gets exactly one class.

| Class | Definition |
|---|---|
| (1) | Does not exist |
| (2) | Exists but is not exposed usefully |
| (3) | Semantics fragmented across several mechanisms |
| (4) | Exists but entangled with unrelated responsibilities |
| (5) | A mechanism that looks able to provide a guarantee but has not been qualified to do so |
| (6) | Already adequate for its purpose |

**Identifiers.** Capabilities are numbered CC-01 to CC-26. The line's own
report numbered them C1 to C26; they are renamed here to avoid collision with
other Wayfinder identifiers. Two numbers are split (CC-02a/b, CC-13a/b), and
CC-16 carries two classes for its two halves.

## Headline findings

1. **The lane state machine and its pure transition pipeline are a class (6)
   asset, and the value is mostly in the knowledge.** One state object per
   lane is the sole authority for edges, guards and force
   (`src/specify_cli/status/wp_state.py:150-330`, `:414-690`).
   `transitions.py` is a thin delegator
   (`src/specify_cli/status/transitions.py:68-100`). `prepare_transition`
   validates and builds the event with no writes, locks, git or fan-out
   (`src/specify_cli/status/transition_pipeline.py:1-35`, `:313`). [O] The
   pinning tests pass at the pin: 264 passed, 4 skipped in the sample run. [X]

2. **State reconstruction from the event log works on the project's own
   records.** Replaying all 860 committed `status.events.jsonl` files (58,935
   rows) through `materialize_snapshot` raised no error. Of the 821 Missions
   that also commit a `status.json`, 657 reproduce it byte for byte, 163
   reproduce every work-package lane but differ in non-lane fields, and 1
   differs in one lane (a migration-synthesised row ordered by wall clock).
   [X] The reducer lives in the `spec_kitty_events` package
   (`src/specify_cli/status/reducer.py:397-433`), so the guarantee is shared
   between two repositories. [O]

3. **The guards are a reference configuration under routine, audited
   override.** 4,284 of 31,925 committed lane transitions (13.4%) carry
   `force`. Agents or operators wrote 3,879 of those, not migrations. The
   forced share fell from 19% (2026-05) to 7% (2026-11). The most forced
   edges include ones the edge graph does not contain (`planned -> done` 421,
   `for_review -> in_progress` 400). [X] Force requires an actor and a reason
   (`wp_state.py:304-310`), so the override is recorded. The guard set did
   not fit practice. [I]

4. **Mission invocation and direct invocation do not share work semantics,
   and direct invocation is the dominant mode in the project's own
   practice.** The repository holds 4,045 Op records against 864 Mission
   directories. In 2026-10 it opened 2,145 Ops and 209 Missions. An Op is a
   started/completed pair with outcome, profile and governance-context hash
   (`src/specify_cli/invocation/record.py:45-81`). It has no decomposition,
   lanes, claim, review, dependency or acceptance. None of the 4,032
   `started` rows carries `mission_id` or `wp_id`, although the model allows
   both (`record.py:59-60`). [X][O]

5. **An execution attempt is not a first-class record.** A claim is a lane
   (`claimed`) plus annotation fields riding the transition (`shell_pid`,
   `lane_head`, `wp_window`). Liveness is inferred from commit timestamps and
   process probes (`src/specify_cli/core/stale_detection.py:1-17`). Three
   different recovery actors act on it (CC-06 lists four mechanisms, the
   first of which only reports). Class (3). [O]

6. **Implementer/reviewer independence compares self-declared identity
   strings.** Two identities are independent when their `tool` segments
   differ (`src/specify_cli/status/models.py:411-427`). A Mission landed on
   2026-12-08 records implementer tool `claude` and reviewer tool
   `claude-reviewer`. [X] The mechanism records who claimed to act. It does
   not establish it. Class (5). The code says the same of its protection
   capability: "auditability ... not unforgeability"
   (`src/specify_cli/core/commit_guard.py`, module docstring). [O]

7. **Landing ("consolidate") is the most entangled capability and the place
   defects still recur.** About 38,000 lines in 64 modules
   (`src/specify_cli/consolidation/`); a second executor behind the
   orchestrator API that the code itself says "has no rollback door"
   (`src/specify_cli/orchestrator_api/consolidation.py:586-603`); and 14 of
   the 26 `fix` commits among the 95 commits since 2026-11-28 name
   consolidation or landing. [O] The guarantee it protects ("what lands is
   what review approved"; ADR `docs/adr/4.x/2026-10-04-5-...`) is valuable
   and well stated. The implementation is the liability. [I]

8. **The repository carries an unusually strong verification and knowledge
   estate.** 283 architectural test files (`tests/architectural/test_*.py`),
   4,391 test files in all, ADRs that state guarantees as numbered
   obligations (for example O1 to O8 for destructive operations), and
   current-state maps that name their own gaps
   (`docs/architecture/event-ledger-writers-and-readers.md`). These are class
   (6) as knowledge. Many gates are shrink-only allowlists that the project
   itself calls "priced debt" (`docs/adr/4.x/2026-09-30-1-...`). [O]

9. **Grouping by mechanism rather than purpose recurs outside migrations**,
   in `doctor`, `meta.json`, `status.events.jsonl`, `finalize-tasks` and
   `tests/architectural`. In two of the five cases an adverse consequence is
   demonstrated; in one the grouping is beneficial. See
   [grouping by mechanism](#grouping-by-mechanism-rather-than-by-purpose-and-lifetime).
   [O][I]

10. **Earlier findings mostly still hold at this pin.** 144 registered
    migrations reach back to `0.2.0`, with no 3.2.7 upgrade floor in code.
    Three status-read doors coexist, with 33 legacy reads on a shrink-only
    allowlist due to drain by 2026-12-31. Two "landed" signals (`merged_at`,
    `baseline_merge_commit`) are both read. `MissionTopology` has four
    members. See
    [the state of earlier findings](#state-of-four-earlier-findings-at-the-pin).
    [O]

## Method and sources

- **Read.** Module docstrings and the cited functions in
  `src/specify_cli/{status,invocation,consolidation,orchestrator_api,lanes,coordination,git,decisions,upgrade,core}`,
  `src/mission_runtime`, `src/runtime/next` and `src/kernel`;
  `docs/architecture/*.md`; ADRs under `docs/adr/3.x` and `docs/adr/4.x`
  (five read in part); `docs/api/orchestrator-api.md`; `tests/architectural`
  (seven files read, all names listed).
- **Operational records.** Every `kitty-specs/*/status.events.jsonl` and
  `meta.json`, and every `kitty-ops/*.jsonl`, by script.
- **Executed.** The CLI in a throwaway repository; a read-only replay of the
  committed logs; 268 tests.
- **Historical.** Core's own
  `docs/reports/architecture-recovery-assessment/2026-11-28/`, a closed
  investigation by the project, 13 days before the pin. It was used as a
  locator and is cited as [H]. Every claim taken from it that matters here
  was re-checked or is marked as not re-checked. Below, "assessment `NN`"
  and `20-closure.md` name files in that directory.
- **Independence.** This line is not independent of the other lines: same
  commission, same clones.

## Capability map

Each entry gives, where it applies: purpose, consumers, inputs and outputs,
authority, guarantees and what enforces them, the class, and where the value
lies.

### CC-01. Undertaking representation and identity: class (3)

- **What exists.** Three kinds of undertaking. [O]
  - *Mission*: a directory `kitty-specs/<slug>-<mid8>/` with `meta.json`.
    Identity is `mission_id` (a ULID); `mid8` and slug are handles
    (`src/specify_cli/meta_keys.py:8-9`; `docs/architecture/status-model.md`,
    terminology note). Scope is carried as prose (`purpose_tldr`,
    `purpose_context`, `spec.md`) plus `mission_type` and `target_branch`.
  - *Work package*: `tasks/WP##-*.md` frontmatter (`work_package_id`,
    `dependencies`, `requirement_refs`, `subtasks`) plus lane membership and
    `write_scope` in `lanes.json`.
  - *Op*: `kitty-ops/<ULID>.jsonl`, identity `invocation_id`. Scope is
    `request_text` plus `action`.
- **Consumers.** Every command. `--mission` accepts id, `mid8` or slug.
- **Guarantee.** A created Mission gets a ULID, a topic branch and its first
  events. [X] Identity collisions across slugs are handled by keying locks on
  the directory name (`src/specify_cli/status/locking.py`, lock rule (c)). [O]
- **Fragmentation.** `meta.json` is one file for at least six kinds of fact
  (see [`meta.json`](#metajson-recurs-adverse-consequence-demonstrated)). Two
  aggregate keys appear in one log: the `MissionCreated` row uses the ULID as
  `aggregate_id`, the `SpecifyStarted` row beside it uses the slug. [X] There
  is no representation of an objective above a Mission, or of a relation
  between Missions other than `FollowUpRecorded` and `MissionReopened` events
  (`src/specify_cli/status/lifecycle.py:183-214`). [O]
- **Value.** The identity decision (ULID as machine identity, human handles
  as selectors) is sound and worth carrying forward as knowledge. The
  `meta.json` shape is not.

### CC-02a. Direct governed operation (Op) and its trail: class (6)

- **Purpose.** Record that a governed piece of work was requested, under
  which profile and governance context, and how it ended
  (`docs/architecture/trail-model.md`).
- **Consumers.** `spec-kitty dispatch`, `profile-invocation complete`,
  `invocations`, session hooks, `doctor ops --close-stale`.
- **Inputs and outputs.** Request text, profile and actor go in. One JSONL
  file comes out: `started`, optional `glossary_checked`, `artifact_link` or
  `commit_link`, and `completed` with `outcome` (`done|failed|abandoned`) and
  `closed_by` (`agent|doctor_sweep`) (`record.py:45-81`).
- **Authority.** Technical: a protected-branch admission check before the
  write (`src/specify_cli/invocation/op_custody.py:44-46`). Decision
  authority: none recorded; `actor` is the harness key.
- **Guarantees and enforcement.** Exclusive create and locked appends
  (`event-ledger-writers-and-readers.md`, writers table;
  `invocation/writer.py`). The record is committed with the checkout it was
  done in (`op_custody.py:1-19`). Records are an immutable archive root
  (`trail-model.md`, "Records written before #7013"). [O]
- **Evidence of fitness.** 4,032 started, 4,024 completed (3,983 `done`, 31
  `abandoned`, 6 `failed`); 16 closed by `doctor_sweep`; 8 open; 246 link a
  commit. [X]
- **Value.** Both knowledge and implementation: a small, stable record that
  has carried heavy real use.

### CC-02b. Common work semantics across Mission and direct invocation: class (1)

- A Mission's unit has a lane lifecycle, a claim, review evidence,
  dependencies and acceptance. An Op has none of them. The only shared
  vocabulary is the profile and the `action` token. Ops use `implement`
  (693), `review` (717), `specify` (870) and `plan` (860), all with
  `mode_of_work: task_execution`. [X]
- The link from an Op to a Mission is optional and, in the committed records,
  never present (0 of 4,032). 53 Op files mention a work-package id in free
  text. [X] A separate per-step record written by `next` does carry
  `mission_id` and `wp_id` (`src/specify_cli/invocation/lifecycle.py:1-40`;
  561 legacy rows). [O]
- **Consequence.** Work done as an Op is not reviewed by another actor, not
  gated at landing, and not visible on any board. In this repository that was
  the majority of governed work in 2026-10 and 2026-11. [X][I] Whether that
  is a defect or the intended light path is not something the code states.
  [?]

### CC-03. Work decomposition (`finalize-tasks`): class (4)

- **Purpose.** Turn authored `tasks.md` and work-package files into a
  finalised plan.
- **Consumers.** `spec-kitty tasks`, `agent mission finalize-tasks`,
  `agent tasks finalize-tasks`, orchestrator-api `tasks`: the same operation
  under four names. [X]
- **What one invocation does.** [O] It parses dependencies and requirement
  references; seeds `genesis -> planned` events (`status-model.md`,
  "canonical bootstrap point"); computes lanes and write scopes
  (`src/specify_cli/lanes/compute.py`); settles the Mission's topology once,
  by size (`meta_keys.py:36-47`, ADR `2026-11-06-3`); pins a planning commit;
  and refuses a re-finalise that would move a started work package to
  another lane (`src/specify_cli/lanes/frozen_membership.py:1-17`).
- **Entanglement.** Decomposition (a planning fact) is bound to workspace
  shape (a technical choice) and to git state. Nine `mission_finalize*.py`
  modules under `cli/commands/agent/` carry it. A change to its JSON payload
  broke the orchestrator API contract test on `main`
  (`tests/architectural/test_orchestrator_api_per_pr_claim.py:1-10`). [O]
- **Value.** The frozen-membership rule and the dependency model are
  knowledge worth keeping.

### CC-04. Work-package progression, legality of a move: class (6)

- **Purpose.** Decide whether a unit of work may move from one lane to
  another.
- **Model.** Nine displayed lanes plus `genesis` (seed source) and
  `uninitialized` (read sentinel) (`src/specify_cli/status/models.py:29-45`;
  lanes derive from the events package,
  `src/specify_cli/status_lanes.py:17-28`). The edges are in the table below
  (`wp_state.py:414-690`). [O]

  | From | To |
  |---|---|
  | `planned` | `claimed`, `blocked`, `canceled` |
  | `claimed` | `in_progress`, `blocked`, `canceled` |
  | `in_progress` | `for_review`, `approved`, `planned`, `blocked`, `canceled` |
  | `for_review` | `in_review`, `blocked`, `canceled` |
  | `in_review` | `approved`, `done`, `in_progress`, `planned`, `blocked`, `canceled` |
  | `approved` | `done`, `in_progress`, `planned`, `blocked`, `canceled` |
  | `blocked` | `in_progress`, `canceled` |
  | `done`, `canceled` | terminal |

- **Guards.** Actor required to claim; workspace context required to start;
  dependencies ready; subtasks complete and implementation evidence present
  before review; reviewer evidence for `approved` and `done`; `review_ref` on
  rejection edges. [O]
- **Force.** Overrides edge and guard, requires actor and reason, cannot
  create a `genesis` target and cannot waive a required `review_ref`
  (`wp_state.py:244-302`). [O]
- **Separate distinctions worth keeping.** Terminality, acceptability and
  provenance are three predicates, not one. `canceled` is terminal but an
  acceptable ending only with operator-authored provenance
  (`status_lanes.py:36-78`). [O]
- **Enforcement.** One call to `validate_transition` per emit
  (`transition_pipeline.py:17`). Refusal of illegal moves was reproduced
  (`genesis -> in_progress` refused). [X]
- **Caveat.** Headline finding 3: about one transition in eight is forced.
- **Value.** In the knowledge: the distinctions, the force contract, the
  purity discipline. The nine-lane set is called a "reference configuration"
  in the project's own closure record (`20-closure.md`, "Earlier decisions
  that stand"). [H]

### CC-05. Recording a move (the write path): class (3)

- **What exists.** Two composition shells around the pure pipeline: the flat
  shell (`src/specify_cli/status/emit.py:903`) and the transactional shell
  that also commits on the coordination branch
  (`src/specify_cli/coordination/transaction.py`, docstring: "acquire →
  policy gate → append → materialize → commit → outbound → release", with
  surgical-truncate rollback). Both reach an EventBridge port
  (`src/runtime/next/event_bridge.py`; local adapter
  `src/specify_cli/events/event_bridge.py`). [O]
- **Guarantees.** Per-Mission lock with bounded timeouts
  (`src/specify_cli/status/locking.py`); atomic append with readback
  (`src/specify_cli/status/store.py:379`, `:535`); raw append primitives
  importable only from an allowlisted set
  (`src/specify_cli/status/_unsafe.py`), gated by
  `tests/architectural/test_status_events_writes_gate.py`, which passes. [X]
- **Fragmentation.** The project's own map counts "about fifteen append
  implementations ... at least six row shapes" across the logs and records
  the single-writer target as not reached
  (`event-ledger-writers-and-readers.md`, "What does not hold"; dated
  2026-10-22). [H] A lane mirror is still written into work-package
  frontmatter on some paths (`emit.py:844`, `:900`). [O]
- **Value.** The locked, atomic, verified append and the gate that fences it
  are worth keeping. The two-shell arrangement exists because status lives in
  the working tree of a branch. [I]

### CC-06. Execution attempts, claims, interruption and resumption: class (3)

- **What records an attempt.** There is no attempt entity. A claim is
  `planned -> claimed -> in_progress` with `policy_metadata` (`agent`,
  `shell_pid`, `shell_pid_created_at`, `lane_head`, `wp_window`) and an
  annotation row. [X] A claim conflict is typed
  (`src/specify_cli/status/work_package_lifecycle.py:60-81`). Both the agent
  command and the orchestrator API claim through one function,
  `start_implementation_status` (`work_package_lifecycle.py:288`; callers
  `cli/commands/implement_claim.py:522`,
  `cli/commands/agent/workflow_executor.py:963`,
  `orchestrator_api/wp_lifecycle.py:814`). [O] This contradicts the
  2026-11-28 assessment's "claiming: 2 places" at the status level: a
  historical claim [H] that the observation at the pin [O] does not support.
- **When an actor disappears.** Four mechanisms, each with its own actor: [O]
  1. Stale detection reads commit timestamps and process liveness and
     reports (`core/stale_detection.py`).
  2. `implement --recover` rebuilds worktrees and contexts and catches status
     up, never past `in_progress`, as the system actor `recovery`
     (`src/specify_cli/lanes/recovery.py:1-12`, `:46`).
  3. A move to `planned` releases the claim through one shared delta
     (`src/specify_cli/status/claim_release.py:1-19`), with a documented
     residual (#7794).
  4. `doctor ops --close-stale` closes Ops and step records as `abandoned`
     (`invocation/lifecycle.py`, "Pairing semantics").
- **Not present.** No lease, expiry or heartbeat event. `claimed` has no edge
  back to `planned` except by force. [O] A reclaim is therefore an operator
  act with a reason.
- **Other attempt records.** Landing has its own resumable attempt record
  (`.kittify/runtime/merge/<mission_id>/state.json`,
  `src/specify_cli/consolidation/state.py`) and a rollback authority
  (CC-18). The `next` run has a third
  (`.kittify/runtime/runs/<id>/state.json`, gitignored [X]).
- **Consequence.** "Is someone working on this?" has no single answer. The
  three attempt records cannot be joined. This is change cost and
  unintelligibility, not a demonstrated loss. [I]
- **Value.** The conservative-recovery rule (never advance past
  `in_progress`; act as a named system actor) is knowledge worth keeping.

### CC-07. Actor identity and implementer/reviewer independence: class (5)

- **What exists.** A structured actor `{tool, role, profile, model}`. Role
  comes from the hop, never from the profile
  (`src/specify_cli/status/actor.py:1-22`, `:70-80`). Nothing is synthesised.
  Independence is one comparison used by `move-task` and the landing evidence
  axis (`models.py:411-427`; six call sites in `status/review_roles.py`). A
  `ReviewerSelfApproval` event exists (18 rows). [O][X]
- **Authority.** Asserted by the caller's `--agent` or `--actor` option. No
  authentication.
- **Why (5).** The rule is conservative about unknowns ("unknown counts as
  the same") but accepts a different tool string as proof. `claude` and
  `claude-reviewer` satisfy it. [X]
- **Value.** The rule's shape (role from action; unknown is not independent;
  one comparison) is sound knowledge. Qualifying it needs an identity the
  tool can verify, which Core does not have.

### CC-08. Actor selection and agent profiles: class (3)

- 27 built-in profiles (`packs/built-in/agent_profiles`). A router picks a
  profile for a dispatch (`src/specify_cli/invocation/router.py`, 944
  lines). A work package names `agent_profile` in frontmatter and records a
  resolved binding at claim. [O] The two selection paths are separate. Not
  examined in depth; the class is assigned with low confidence. [I]

### CC-09. Next-step coordination (`next`): class (3)

- **Purpose.** Tell an agent what to do next and advance the Mission's step
  cursor (`docs/architecture/runtime-loop.md`).
- **Consumers.** Agents in a loop; `orchestrator-api next`; a read-only query
  mode.
- **Outputs.** A `Decision` envelope (`src/runtime/next/decision.py`): kind,
  action, work package, workspace path, prompt file, guard failures,
  `next_command`. Reproduced on a fresh Mission: `mission_state: not_started`,
  `preview_step: discovery`. [X]
- **Guarantees.** Advancing a run is serialised by a sidecar lock and a
  compare-and-swap on the evaluated step (`src/runtime/next/run_lock.py:1-30`;
  ADR `2026-10-08-1`). [O]
- **Fragmentation.** Mission position is held twice: the run cursor
  (clone-local, gitignored) for non-work-package steps, and the status board
  for work-package steps. A second clone has the board but not the cursor.
  The gitignore is observed and reproduced [O][X]; the analysis is the
  assessment's (`01`, rule 22). [H]
- **Value.** The decision envelope and the "query never mutates" rule are
  good interface knowledge.

### CC-10. Orchestrator API (external machine contract): class (4)

- **Purpose.** Let an outside program drive a Mission by contract
  (`docs/api/orchestrator-api.md`).
- **Shape.** 27 verbs; one JSON envelope for success and failure;
  `error_code` as the stable discriminator; a `--policy` declaration on
  run-affecting verbs, with secret-like values rejected
  (`src/specify_cli/orchestrator_api/envelope.py:360-440`); a startup
  `contract-version` probe. [O]
- **Authority.** The policy object is a declaration by the caller. It is
  recorded, not verified.
- **Entanglement.** Several verbs pass the host command's JSON through as
  `data`, so an internal payload change is a contract change.
  `CONTRACT_VERSION` is `1.35.0` (`envelope.py:277`). It was 1.31.0 on
  2026-11-28 [H]: four minor versions in 13 days. Its landing verb has weaker
  guarantees than the CLI's (CC-19). [O]
- **Value.** The envelope discipline and the version ledger are worth
  keeping. The verb surface mirrors the CLI's internal structure and is not.

### CC-11. Recipe (mission type) discovery, selection and application: class (3)

- **Intended path.** "doctrine offers → charter activates → core consumes",
  with one resolver returning a `ResolvedMissionType`
  (`docs/architecture/mission-type-resolution.md`). [O]
- **At the pin.** Each built-in type has two definitions: `mission.yaml` and
  a `mission-runtime.yaml` that calls itself "transitional"
  (`packs/built-in/missions/software-dev/mission-runtime.yaml:1-22`). Derived
  copies remain under `src/specify_cli/missions/<type>/`. The literal
  `"software-dev"` occurs on 176 lines in 74 source files. [O] Selection is
  per Mission (`mission_type` in `meta.json`). Step order for the built-in
  type is `discovery → specify → plan → tasks → analyze → implement →
  review`. [O]
- **Consequence.** The 2026-11-28 assessment reports seven step lists that
  disagree and a research Mission blocked by a guard whose events nothing
  writes (`02`, statement 4). [H] Not re-checked.
- **Value.** The step-contract idea and the resolver seam are sound.
  Built-ins do not yet use the extension path.

### CC-12. Decision referral (Decision Moments): class (3)

- **What exists.** A ledger with `open / resolve / defer / cancel`, statuses
  `open|resolved|deferred|canceled`, and an index folded from
  `DecisionPointOpened` and `DecisionPointResolved` rows
  (`src/specify_cli/decisions/service.py:1-17`, `models.py:45-51`). The
  committed logs hold 956 opened and 983 resolved rows. [O][X] A
  `doctor decisions` command repairs divergence between index and log.
- **Second mechanism.** `next` writes its own `decisions.events.jsonl` for
  `DecisionInputRequested` and `DecisionInputAnswered` and commits on each
  answer (`src/specify_cli/events/decision_log.py`). [O]
- **Authority.** Not established: any caller may resolve. The record says who
  answered.
- **Value.** "A question is a durable, addressable record that blocks a step
  until answered" is a good model. Two logs for one concept is the defect.

### CC-13a. Protected-destination decision: class (6)

- One pure function decides whether a commit may land on its destination
  (`src/specify_cli/core/commit_guard.py`, `evaluate`). Capability is an
  explicit typed parameter at the call site, never derived from message text
  or environment. The protected set has one resolver
  (`src/specify_cli/git/protection_policy.py`). [O] The module states its own
  limit: auditability, not unforgeability. Adequate for the stated purpose.

### CC-13b. Human approval and acceptance authority: class (5)

- Acceptance records `accepted_by`, `accepted_at`, `accept_commit`,
  `accepted_from_commit` and a history list in `meta.json`. [X] The identity
  is supplied by the caller. Attestations exist for three cases the gates
  cannot prove (`consolidation/approved_attestation.py`,
  `canceled_attestation.py`, `no_implementation_attestation.py`) and are
  written as status events by the system actor "on the operator's behalf"
  (`status/actor.py:55-61`). [O]
- **Distinction worth stating.** The code separates technical permission (may
  this commit land here) from review evidence (was this approved). It has no
  representation of *decision authority*: who is entitled to approve or
  accept. Every such fact is an asserted string. [I]

### CC-14. Operational history and state reconstruction: class (6)

- **Purpose.** The current state of every unit is a fold of an append-only
  log.
- **Consumers.** All CLI readers, the orchestrator API, the consolidation
  gate.
- **Guarantees.** Deterministic fold; `status.json` is derived and rewritten
  only on change (`reducer.py:435-449`); read-only commands do not dirty the
  tree (`status-model.md`, "Read-only commands stay read-only"); replay on
  real records as in headline finding 2. [O][X]
- **Known limits, stated by the project.** Ordering is wall clock then
  `event_id`, not Lamport (`status-model.md`, "Known limitations"). A
  migration-synthesised row with a later timestamp changed one replayed lane.
  [O][X] The derived snapshot is committed, so 164 of 821 no longer match a
  fresh replay byte for byte; the differences are in `mission_type`,
  `mission_number`, claim and profile fields. [X] ADR `2026-10-11-1` accepts
  this ("verifies reducer outcome not byte identity"). [O]
- **Value.** In both the model and the records: 58,935 rows of real history
  replay cleanly.

### CC-15. Event distribution to other consumers: class (2)

- An in-process fan-out seam with no handler registered in open core
  (`src/specify_cli/status/adapters.py`;
  `event-ledger-writers-and-readers.md`, "Produce seam"); a cursor tail over
  `status.events.jsonl` only (`cli/commands/events.py`); a pinned Java read
  service that no CLI command starts (`pins/read-service.source.yaml`; same
  document, "The read API contract"). [O]
- The history exists and is good (CC-14). Nothing outside the process
  consumes it by contract today.

### CC-16. Dependency readiness: class (6); continued availability: class (5)

- **Readiness.** One predicate: a dependency is satisfied at `approved`,
  `done`, or `canceled` with operator provenance
  (`src/specify_cli/core/dependency_graph.py:35-75`). It is a guard on claim
  and start (`wp_state.py`, `PlannedState` and `ClaimedState`). [O]
  Lane-level dependencies are in `lanes.json` (`depends_on_lanes`). [X]
- **Continued availability.** What stops a needed thing being removed:
  - a routing gate with no allowlist forbids destructive git literals and
    bare `shutil.rmtree` outside one guard module
    (`tests/architectural/test_destructive_op_routing.py:1-30`; passes [X]);
  - eight named proof obligations before a worktree or branch is removed:
    clean tree, no live process, landed against a named remote, reflog-only
    commits kept under a ref, compare-and-swap deletes, proof for rebase
    landings, never `--force`, a recreate hint (ADR `2026-11-06-1`);
  - a hidden per-lane work-tip ref, so a destroyed lane's commits stay
    reachable (`src/specify_cli/lanes/lane_tip.py:1-12`);
  - started work packages keep their lane (`frozen_membership.py`).
- **Why (5) for availability.** The ADR says the full obligation list "binds
  `doctor workspaces --prune` now"; consolidate cleanup, the teardown late
  window, lane release and lane teardown "adopt it in their own slices". [O]
  The mechanism is able. It is qualified for one caller.
- **Not present.** No availability relation between Missions, or between a
  Mission and a pack or recipe version it was planned under, other than
  version pins. [I]

### CC-17. Workspace and destination resolution: class (3)

- **Model.** Artifact kind × topology → surface, in five named layers with
  one entry object (`docs/architecture/artifact-placement-seam.md`, layer
  table; `src/mission_runtime/artifacts.py:63-103`;
  `src/mission_runtime/resolution.py`). Four topologies (see
  [the state of earlier findings](#state-of-four-earlier-findings-at-the-pin)).
  A status read door with five declared sources
  (`src/specify_cli/status/read_surface.py:1-28`, `:72-84`). [O]
- **Guarantees.** The seam asserts the partition invariant at construction.
  An unreadable worktree registry fails closed. [O]
- **Fragmentation.** Three ways to find the status source coexist, with 33
  allowlisted legacy reads. The project's own page lists the bypasses and
  says "This is the intent, not a landed invariant"
  (`artifact-placement-seam.md`, "Both composition roots"). [O] A reader that
  found its own source showed a different log than the door (#7335, cited in
  `tests/architectural/test_status_read_single_door.py:4-6`). [O] The defect
  class is demonstrated.
- **Value.** "Callers name a kind, never a path" and the split between
  declared and materialised surface are sound. The grid of four shapes
  exists because status is a tracked file on branches that also carry code.
  That is the assessment's reading (`02`, "One root cause") [H]; this line
  agrees on the evidence it read. [I]

### CC-18. Contribution production and preservation: class (6)

- **`safe_commit`.** Commits exactly the requested files to a declared
  destination; checks the destination shape, worktree membership and HEAD
  before touching the index; refuses a directory argument; uses
  `commit --only` so the operator's index is untouched
  (`src/specify_cli/git/commit_helpers.py:1956-2016`). [O]
- **Rollback authority for landing.** One pre-mutation snapshot;
  compare-and-swap ref restore; a branch not in the snapshot is never moved;
  a tip this run did not write is `NOT_RESTORED`
  (`src/specify_cli/consolidation/rollback.py:1-30`). [O] Fixed again on
  2026-12-08 ("a rollback never overwrites a foreign commit", commit
  `e740c6ed`). [O]
- **Refuse before destroy.** See CC-16.
- **Tests.** Tests exist per guarantee
  (`tests/consolidation/test_rollback_authority.py`,
  `tests/specify_cli/git/test_destructive_guard.py`,
  `tests/git/test_ref_advance_cas.py`). They were not run in this line.
- **Value.** The guarantees are the asset. `safe_commit` is also a good
  implementation. The rollback code is sound in statement and still being
  corrected in practice.

### CC-19. Incorporation, reconciliation and publication (`consolidate`): class (4)

- **Purpose.** Land a Mission's lanes on its target so that only reviewed
  work lands, with preview, resume and undo.
- **Guarantees, as stated.** The approval stamp (`policy_metadata.lane_head`
  on the approval event) bounds what was approved. A commit after it is
  refused (`LANE_MOVED_AFTER_APPROVAL`), as is a missing stamp
  (`APPROVAL_STAMP_MISSING`) (ADR `2026-10-04-5`;
  `src/specify_cli/consolidation/approved_bound.py`). Evidence gates check
  origin freshness and never read a failed contact as "absent"
  (`src/specify_cli/git/origin_freshness.py`). Gate, then mutate, with
  rollback (ADR `docs/adr/3.x/2026-09-19-1-terminus-safety-invariant.md`).
  [O]
- **Entanglement.** 64 modules. The approved claim, bookkeeping projection,
  status writes, branch moves, teardown and retention run in one command
  because the status record lives in the trees being merged. [O][I]
- **Second executor.** `orchestrator-api consolidate-mission` sequences its
  own lane merge from pieces of `consolidation/*`, defaults to `merge` where
  the CLI defaults to squash, and has no rollback door
  (`orchestrator_api/consolidation.py:586-603`, `:1234-1296`, imports at
  `:855-861`). [O]
- **Adverse consequence, demonstrated.** Recurring corrective work (headline
  finding 7); two data-loss defects recorded as known on 2026-11-29 (#7300,
  #7887; `20-closure.md`, R2) [H]; the #7887 recovery text was still being
  fixed on 2026-12-08 (commit `0c3c8fac`). [O]
- **Publication.** `--push` exists on the landing commands. There is no
  separate publish step. [O]
- **Value.** The stated guarantees are among the most valuable knowledge in
  Core. The arrangement that realises them is the strongest candidate for
  reconsideration.

### CC-20. Verification, assessment and acceptance: class (4)

- **Review.** Review cycles as artifacts (`src/specify_cli/review/cycle.py`);
  a pre-review regression gate that runs the tests a change can affect beyond
  its owned files and distinguishes "no coverage" from "clean"
  (`src/specify_cli/review/pre_review_gate.py`); an arbiter override recorded
  as an event (`review/arbiter.py`). [O]
- **Acceptance.** `accept` computes readiness (lane gates, acceptance matrix,
  issue matrix) and records it (`src/specify_cli/acceptance/`). The
  orchestrator API applies the same verdict since contract 1.7.0
  (`envelope.py`, version notes). [O]
- **Entanglement.** What an approval *means* is enforced only at landing,
  through the stamp; review itself records a verdict. Each completion command
  once computed "terminally ready" differently (ADR `2026-09-19-1`, Context)
  [H]; the shared predicate is now `is_acceptable_ending`. [O]
- **Value.** "Empty scope is not verified clean" and the approval-stamp idea
  are worth keeping.

### CC-21. Retirement, cleanup and archive: class (5)

- `archive`, `mission close/reopen/follow-up`, lane teardown,
  `doctor workspaces --prune`, and retention flags on create
  (`--retain-branches`, `--retain-worktrees`). [X] Reopen is event-sourced: a
  Mission is merged only while no `MissionReopened` postdates `merged_at`
  (`src/specify_cli/status/lifecycle.py:295-318`). [O] The proof obligations
  are qualified for prune only (CC-16). The project's own map found no local
  retention policy for run journals
  (`event-ledger-writers-and-readers.md`, G-9) [H]; a `doctor event-logs`
  prune now exists. [X]

### CC-22. Diagnosis and repair (`doctor`): class (4)

- 25 subcommands under one verb. [X] See
  [`doctor`](#doctor-recurs-adverse-consequence-partly-demonstrated).

### CC-23. Upgrade and migration: class (4), prior finding confirmed

- Ledger-diff selection, an order manifest, supersession and two ledger
  partitions (`src/specify_cli/upgrade/migrations/README.md`;
  `order_manifest.txt`; `src/specify_cli/upgrade/supersession.py:29-41`).
  `init` on a new project seeds 141 ledger records (127 committed, 14
  clone-local). [X] The mix of purposes under "migration" is visible in the
  manifest itself: ledger backfill, bundle format upgrade, gitignore edits,
  merge-driver seeding, provenance healing. [O]

### CC-24. Shared kernel: class (6)

- One door for cross-process locks, with a repository-wide ban on raw
  primitives (`src/kernel/locks.py`;
  `tests/architectural/test_lock_primitive_ban.py`); atomic writes, clock,
  no-follow reads, a git runner. The layering
  `kernel <- charter <- glossary/runtime/mission_runtime <- specify_cli` is
  tested (`tests/architectural/test_layer_rules.py:1-9`; passes [X]). This is
  shared machinery, not entanglement.

### CC-25. Refusal with a named remedy: class (3)

- The convention is real: refusals carry a code, a message and a next step
  (`orchestrator_api/consolidation.py:583`,
  "`{error_code}: {message} Next step: {next_step}`"; the recreate hint,
  obligation O8). [O] The JSON shape had six or more variants. One contract,
  which the ADR names "C2" (`{"ok": false, "error": {"code", "message"}}`),
  is adopted for owned-checkout refusals only (ADR `2026-10-27-2`). The probe
  saw a seventh shape, `{"error": "Illegal transition: ..."}`; its exit
  status was not captured. [X]
- **Value.** The convention (refuse, say why, say what to run) is knowledge
  to carry forward.

### CC-26. Architectural and contract tests as a verification asset: class (6) as knowledge

- 283 files. Forms include routing gates with no allowlist, shrink-only
  allowlists with an owner and a drain date, non-vacuity self-tests ("planted
  violation" arms), and a state-surface registry of 62 entries
  (`src/specify_cli/state/contract.py`). [O] They encode which invariants the
  project learned to care about, often with the issue that taught it.
- **Caveat.** The project's closure decision 9 says tests are "evidence of
  past intent and behaviour, not requirements on the successor". [H] Many
  gates pin the present arrangement (module names, call shapes), not a
  guarantee. Each needs sorting into "guards a guarantee" or "guards an
  arrangement" before reuse. [Rec]

## Class summary

| Class | Capabilities |
|---|---|
| (6) adequate | CC-02a Op trail · CC-04 transition legality · CC-13a protected-destination decision · CC-14 history and replay · CC-16 readiness · CC-18 contribution preservation · CC-24 kernel · CC-26 verification estate (as knowledge) |
| (5) not qualified | CC-07 independence · CC-13b approval and acceptance authority · CC-16 continued availability · CC-21 retirement |
| (4) entangled | CC-03 decomposition · CC-10 orchestrator API · CC-19 landing · CC-20 review and acceptance · CC-22 doctor · CC-23 migration |
| (3) fragmented | CC-01 undertaking representation · CC-05 write path · CC-06 attempts and claims · CC-08 actor selection · CC-09 next-step coordination · CC-11 recipes · CC-12 decisions · CC-17 placement · CC-25 refusal contract |
| (2) not exposed usefully | CC-15 event distribution |
| (1) absent | CC-02b common work semantics across Mission and Op |

[I] The (6) set is the part that is independent of where files live:
legality, history, the kernel, the commit primitive. Every (3) and (4) entry
except CC-12 and CC-25 touches workspace shape or git placement. That pattern
is evidence for the first working hypothesis (see
[evidence against the working hypotheses](#evidence-against-the-working-hypotheses)),
and it is the project's own diagnosis too. [H]

## Grouping by mechanism rather than by purpose and lifetime

The earlier finding about migrations recurs. Five further places follow, each
with a verdict.

### `doctor`: recurs; adverse consequence partly demonstrated

One verb holds environment diagnostics (`bytecode`, `channel`, `env-file`),
retention and garbage collection (`event-logs`), a destructive cleanup
(`workspaces --prune`), integrity audit and repair of domain records
(`identity`, `topology`, `mission-state`, `decisions`), closing abandoned
attempts (`ops --close-stale`), and a one-off transition check tied to a past
work package (`review-cycle-reconcile`, "ahead of WP13's
consumer-unification"). [X]

The grouping is "anything that inspects and may repair". Lifetimes range from
permanent to single-release. Consequences: the destructive member needed its
own ADR after three follow-up defects in a week (ADR `2026-11-06-1`, Context)
[O]; and an attempt-lifecycle act (abandon) is reachable only through a
diagnostic verb. [I] ADR `2026-10-07-1` ("upgrade never runs mission-state
repair") shows the project already separating repair from upgrade. [O]

### `meta.json`: recurs; adverse consequence demonstrated

One file per Mission holds identity (`mission_id`, `mid8`, slug), intent
(`purpose_*`), recipe choice (`mission_type`), workspace shape and its
settlement (`topology*`, `mission_branch`, `create_return_branch`,
`mission_base_sha`, `flattened`), landing facts (`merged_at`,
`merged_commit`, `baseline_merge_commit`), acceptance history, retention and
PR binding, a VCS lock, and a migration phase (`status_phase`). A recent
Mission has 33 keys. [X]

These have different writers and lifetimes: identity is write-once; landing
facts are written by consolidate and cleared by reopen. Consequences: two
landing signals in one file (see
[the state of earlier findings](#state-of-four-earlier-findings-at-the-pin));
a squash landing rewrote other Missions' state (#7887) [H]; fail-closed meta
readers are needed everywhere
(`tests/architectural/test_lifted_root_meta_fail_closed_census.py`). [O]

### `status.events.jsonl`: recurs; mostly harmless today, a stated risk

Fifteen row kinds share one file: lane transitions (31,925), annotations
(18,619), `WPCreated`, Mission step lifecycle (`SpecifyStarted` to
`TasksCompleted`), decision points, retrospective capture. There are three
envelope generations (`schema_version` absent on 20,558 non-lane rows,
`5.0.0` on 5,969, `1` on 483) and two aggregate keys. [X]

The grouping is "facts about this Mission that must be committed". The reader
partitions by shape (`store.py:633-700`) and replay works (headline finding
2), so the harm is latent. The project's map records that a reducer change in
the library changed landing verdicts and snapshots four times in two months
(`event-ledger-writers-and-readers.md`, "Why event changes are risky"). [H]

Counter-view: one ordered file per Mission is what makes whole-Mission replay
and git merge of history simple. Partly beneficial.

### `finalize-tasks` and the `agent tasks` group: recurs; adverse consequence demonstrated

`agent tasks` holds a state transition with gates (`move-task`), subtask
bookkeeping (`mark-status`), narrative notes (`add-history`), traceability
(`map-requirements`), decomposition bootstrap (`finalize-tasks`), and three
read views. [X] The grouping is "commands that touch files under `tasks/`".
`finalize-tasks` alone binds five responsibilities (CC-03). Consequence: an
orchestrator contract break from a payload change. [O]

### `tests/architectural`: recurs; beneficial as a mechanism, mixed as a set

One directory and one marker hold domain invariants (transition guards shrink
only), layering, CI topology and shard routing (`test_ci_*`,
`test_module_shard_registry.py`), documentation hygiene
(`test_adr_hygiene_*`, `test_docs_cli_reference_parity.py`), terminology
bans, and performance budget authority. [O]

The grouping is "checks that scan the tree". It is beneficial operationally:
the battery runs on every pull request, which is why a routing fix was placed
there on purpose (`test_orchestrator_api_per_pr_claim.py:12-16`). The cost is
that guarantees and arrangements are not distinguishable by location (CC-26).

### Counterexamples: grouped by purpose, and it shows

- `kernel/` groups by guarantee (locking, atomicity, time) and is clean
  (CC-24).
- `consolidation/rollback.py` and `git/destructive_guard.py` each own one
  guarantee across callers.
- The `kitty-ops/` family separates record kinds by lifetime: one file per
  Op, one file per step record since ADR `2026-11-01-2`, a closure spine. The
  legacy shared log is kept read-only. [O]
- `kitty-specs/<mission>/` mixes intent (`spec.md`, `plan.md`), state
  (`status.*`), evidence (review cycles, acceptance matrix) and learning
  (`retrospective.yaml`) in one directory. This is a grouping by owner (the
  Mission), and for a human reader it is helpful. The harm comes only from
  the placement of the state files on code branches (CC-17). Harmless as a
  grouping. [I]

## State of four earlier findings at the pin

These are facts at the pin about four findings of earlier investigations:
the migration estate, the status-read doors, the landed signals and the
topology set.

| Item | Fact at the pin | Where |
|---|---|---|
| Number of migrations | 144 `m_*.py` modules; 144 ids in the order manifest | `src/specify_cli/upgrade/migrations/` (counted [X]); `order_manifest.txt` (144 non-comment lines) |
| Oldest migration | `0.2.0_specify_to_kittify` is still registered and ordered | `order_manifest.txt:22` |
| 3.2.7 upgrade floor | **Not enforced.** No floor, minimum-version or "too old" check in `upgrade/runner.py`, `detector.py`, `compat.py`, `registry.py` or `cli/commands/upgrade.py`. The only version-shaped guard is a pre-3.0 layout refusal that tells the user to run `upgrade`. A floor of "3.2.x" was a proposal (D9) | grep [X]; `src/specify_cli/upgrade/pre30_guard.py:30-45`; assessment `06-capability-dispositions.md`, D9 [H] |
| Superseded migrations | Recorded as no-ops through one table, never edited | `src/specify_cli/upgrade/supersession.py:29-41` |
| Status-read door 1 | `resolve_status_read`, "the one status read door" by ADR `2026-11-06-2`; 35 call lines in 30 files | `src/specify_cli/status/read_surface.py:222` |
| Status-read door 2 | `PlacementSeam.read_dir(STATUS_STATE)` and `resolve_partition_read_dir(..., STATUS_STATE)`; 14 direct `read_dir(MissionArtifactKind.STATUS_STATE` lines | `src/mission_runtime/resolution.py:2829`; for example `src/specify_cli/acceptance/__init__.py:1240`, `cli/commands/accept.py:1223` |
| Status-read door 3 | `resolve_status_surface` and `resolve_status_surface_with_anchor` now delegate the source decision to door 1 and project a path; 4 and 3 call lines | `src/specify_cli/coordination/surface_resolver.py:1326`, `:1370` |
| Gate over the doors | 33 legacy reads allowlisted, shrink-only, drain by `2026-12-31`; 6 modules pinned door-only; live-hit floor 33 | `tests/architectural/test_status_read_single_door.py:51`, `:204-262` (passes [X]) |
| Landed signal 1 | `merged_at`, reopen-aware, through `mission_has_landed` → `is_mission_merged`; read by the status door and by PRIMARY placement | `src/mission_runtime/landing.py:27-42`; `src/specify_cli/status/lifecycle.py:295-318` |
| Landed signal 2 | `baseline_merge_commit`, read by the lifecycle-phase probe and by target-branch reads; 135 source lines mention it | `src/mission_runtime/lifecycle_phase.py:135-172`, `:263-286`; `src/specify_cli/core/paths.py:943` |
| Both written together | "written by `consolidation.baseline.record_baseline_merge_commit` beside `baseline_merge_commit`"; a recent Mission carries `merged_at`, `merged_commit` and `baseline_merge_commit` | `landing.py:12-17`; [X] |
| `MissionTopology` | Four members: `SINGLE_BRANCH`, `LANES`, `COORD`, `LANES_WITH_COORD`. `FLATTENED` is a provenance flag, not a member. Default create is provisional `single_branch` on a topic branch, settled at first `finalize-tasks` | `src/mission_runtime/context.py:44-62`; `meta_keys.py:11-17`; probe `meta.json` [X] |

## Sound models and assets worth carrying forward

"Both" means the value lies in the knowledge and in the implementation.

| Asset | Where | Value lies in |
|---|---|---|
| Lane state machine as state objects; force contract; terminal, acceptable and provenance as separate predicates | `status/wp_state.py`, `status_lanes.py` | knowledge (the lane set itself is a reference configuration) |
| Pure prepare, impure shell | `status/transition_pipeline.py` | knowledge and implementation |
| Append-only log, deterministic fold, derived snapshot, read-only reads | `status/store.py`, `status/reducer.py`, events package | both; 58,935 real rows replay |
| Role from the action, never from the profile; unknown is not independent | `status/actor.py`, `status/models.py:411` | knowledge |
| Approval stamp: an approval names the commit review saw | ADR `2026-10-04-5`, `consolidation/approved_bound.py` | knowledge |
| Proof obligations before destruction (O1 to O8) | ADR `2026-11-06-1`, `git/destructive_guard.py` | knowledge; implementation for one caller |
| Compare-and-swap rollback from a pre-mutation record | `consolidation/rollback.py` | knowledge |
| `safe_commit`: exact paths, declared destination, index untouched | `git/commit_helpers.py:1956` | both |
| One pure protection decision with explicit capability | `core/commit_guard.py` | both |
| Op record: one file per act, started/completed, immutable | `invocation/record.py`, `kitty-ops/` | both |
| Decision envelope; query never mutates | `runtime/next/decision.py`, `runtime-loop.md` | knowledge (interface) |
| Orchestrator envelope, error-code discriminator, version ledger, declared policy | `orchestrator_api/envelope.py` | knowledge (interface) |
| Artifact kind, not path; declared versus materialised surface | `mission_runtime/artifacts.py`, `artifact-placement-seam.md` | knowledge |
| Refuse, name the code, name the remedy | throughout | knowledge |
| Shrink-only gates with owner and drain date; non-vacuity arms | `tests/architectural/*` | knowledge (method) |
| ADRs as numbered guarantees with residuals; self-critical current-state maps | `docs/adr/4.x`, `docs/architecture` | knowledge |
| Kernel: one lock door, atomic write, clock, no-follow | `src/kernel` | both |

## Entanglement and fragmentation with concrete consequence

| Area | Consequence observed | Kind |
|---|---|---|
| Status record lives in the working tree of code branches | four topologies, three read doors, two write shells, a merge driver for a derived file; #7335 (two readers, two logs) | defect class and change cost [O][H] |
| Landing | recurring fixes; second executor without rollback; two known data-loss defects on 2026-11-29 | defect class [O][H] |
| `meta.json` | two landing signals; cross-Mission rewrite on squash (#7887) | defect class [H] |
| Orchestrator API pass-through | contract red on `main` from an internal payload change; four minor versions in 13 days | change cost [O] |
| Attempt records in three stores | no single answer to "is this being worked on" | unintelligibility [I] |
| Recipes in two YAML files plus Python literals | 176 literal lines; built-ins bypass the extension path | change cost [O] |
| Reducer in another repository | a library patch release changes Core's landing verdicts and snapshots | defect class [H] |

**Appears harmless:** fifteen row kinds in one log (the reader partitions
cleanly); `kitty-specs/<mission>/` as an owner-grouped directory; the kernel
as shared machinery.

## Evidence against the working hypotheses

The commission states two working hypotheses and says neither is an
established conclusion. The first is that substantial capital already exists
but that some of its utility has been obscured by implementation entanglement
and accumulated adaptations. The second is that the evolutionary direction
from Wayfinder and the remediation direction may converge. The class summary
above gives evidence for the first. This section gives the evidence against
both.

**Against the first hypothesis (capital obscured by entanglement).**

- A good deal of the capital is not obscured at all. It is written down,
  cited and tested (CC-04, CC-14, CC-16, CC-18, the ADRs). The project's own
  documents name most of the entanglements listed here. What is missing is
  not discovery but a decision about arrangement. [O]
- Some "adaptations" are the capital. The steelman in the 2026-11-28
  assessment found that 7 of 36 proposed removals would bring back a recorded
  failure (`02`, "Two limits"). [H] The approval stamp and the
  destructive-operation obligations were each learned from a reproduced
  defect.
- The forced-transition data (headline finding 3) can be read the other way:
  the guards are not adequate capital to preserve as they stand. [X][I]

**Against the second hypothesis (Wayfinder and remediation converge).**
Wayfinder was not read here, so only Core-side evidence is given.

- The dominant real workload is the Op, which has none of the work semantics
  the Mission machinery protects. Simplifying Mission machinery
  (remediation) does not by itself answer what direct governed work should
  guarantee. That is a design question, not a remediation one. [X][I]
- Several class (5) gaps (independence, approval authority) cannot be closed
  by simplification. They need an identity and authority model Core does not
  contain. [I]
- The project's closure separated "legacy line: freeze" from "4.x:
  remediate", and ruled that the investigation's catalogue is evidence, not
  the design baseline (`20-closure.md`, decisions 11 and 15). [H] That is a
  decision that the two directions have different starting points.

## Recommendations

These are this line's recommendations. None is ratified or decided.

- [Rec] Treat the following as guarantees to preserve regardless of
  arrangement, each with its existing statement as the starting text:
  transition legality with audited override; replayable history; approval
  names a commit; proof before destruction; exact-path commit to a declared
  destination; compare-and-swap rollback from a record; refusal with a
  remedy.
- [Rec] Decide explicitly whether direct governed work (Op) should carry any
  of review, independence or acceptance. The records show it is the main
  path; the code is silent.
- [Rec] Before reusing an architectural test, classify it as guarding a
  guarantee or guarding an arrangement.
- [Rec] Do not carry forward as qualified: implementer/reviewer
  independence, acceptance identity, and the destructive-operation
  obligations beyond `prune`.
- [Rec] Study the forced transitions by edge before fixing a lane set. They
  show which guards practice rejected.

## Limits

- **Not read.** `src/charter` (77,697 lines) beyond a directory listing;
  `glossary`; `retrospective`; `tracker`; `dossier`; `tool_surface`, `skills`
  and `session_presence` beyond docstrings; the command templates and
  prompts; `acceptance` and `review` beyond docstrings; the Java services; CI
  workflow files. CC-08 and the prompt layer of CC-11 are therefore thin.
- **Not executed end to end.** No lane, claim, review or landing flow was
  run. The probe stopped at Mission creation, refused transitions and a
  `next` query. Guarantees in CC-16, CC-18 and CC-19 are read from code, ADRs
  and test names, not reproduced. The consolidation, rollback and
  destructive-guard tests were not run.
- **Replay is not independent.** The replay probe compares the reducer with
  snapshots the same reducer family wrote. It shows stability and absence of
  errors, not independent correctness.
- **One repository's practice.** Record statistics describe this one
  repository, which is the tool developing itself.
- **Drift.** Line numbers are at the pin and will drift; symbol names are the
  stable part.
- **Historical claims.** Claims marked [H] from the 2026-11-28 assessment
  were not re-derived unless a second label says so.
- **Wayfinder not read.** Nothing here compares Core with Wayfinder's
  intent. That comparison is on the
  [capability assessment](./capability-assessment.md).

## How the figures were obtained

All probes ran in a throwaway directory. The Core clone was not modified
(`git status --short` was empty after every run).

1. **CLI surface.** `spec-kitty --version` gave `4.0.0rc9`.
   `spec-kitty doctor --help` listed 25 subcommands. `agent tasks`,
   `agent mission`, `agent status`, `migrate` (14 subcommands) and `mission`
   were enumerated from `--help`.
2. **Init.** `spec-kitty init` in a new git repository reported "Seeded
   migration ledger (141 records)": 127 lines in
   `.kittify/migration-ledger.jsonl` and 14 in
   `.kittify/migrations/clone-local.jsonl`. The generated `.gitignore` lists
   `.kittify/runtime/`, `.kittify/derived/` and `kitty-ops/ops-index.jsonl`.
3. **Mission create.** `spec-kitty agent mission create` returned a ULID
   `mission_id`, a slug with `mid8`, a checked-out topic branch, and a
   `meta.json` with `topology: single_branch`, `topology_settled: false`,
   `topology_source: default`. The new `status.events.jsonl` held
   `MissionCreated` (aggregate id the ULID) and `SpecifyStarted` (aggregate
   id the slug).
4. **Refused transitions.** `spec-kitty agent status emit WP01 --to
   in_progress` returned `{"error": "Illegal transition: genesis ->
   in_progress"}`; `--to claimed` was refused in the same shape.
5. **Next query.** `spec-kitty next --mission <m> --json` returned
   `kind: query`, `mission_state: not_started`, `preview_step: discovery`,
   and a `next_command` naming the advance command.
6. **Replay.** A read-only script over 860 Mission directories with a log:
   58,935 rows in 2.5 s; 657 byte-identical, 163 with equal lanes and
   differing bytes, 39 with no snapshot, 1 with a differing lane, 0 errors.
   The differing lane is `coord-commit-integrity-01KY5JS8` WP03: committed
   `approved`, replayed `done`; the log ends with a
   `migration:verdict_provenance_backfill` row timestamped after the merge.
   Top-level differences were in `mission_type` (141) and `mission_number`
   (120).
7. **Log census.** A script over `kitty-specs/*/status.events.jsonl` gave
   the row kinds and counts. Forced transitions: 4,284 of 31,925; by writer,
   agent or operator 3,879, migration 404, merge 1; by month, 379 of 1,963 in
   2026-05 and 227 of 3,126 in 2026-11.
8. **Op census.** A script over `kitty-ops/01*.jsonl`: 4,032 `started`,
   4,024 `completed`, 322 `artifact_link`, 255 `commit_link`; no `started`
   row has a `mission_id` or `wp_id` key. Per month: 141 in 2026-06, 2,145 in
   2026-10, 1,398 in 2026-11, 11 in 2026-12. Missions created per month, from
   `meta.json`: 209 in 2026-10, 116 in 2026-11, 2 in 2026-12.
9. **Tests.** `pytest` on
   `tests/architectural/test_destructive_op_routing.py`,
   `tests/status/test_transition_pipeline.py`,
   `tests/architectural/test_status_read_single_door.py`,
   `tests/architectural/test_status_events_writes_gate.py`,
   `tests/architectural/test_migration_order_manifest.py`,
   `tests/architectural/test_layer_rules.py` and
   `tests/architectural/test_transition_guard_shrink_only.py`: 264 passed, 4
   skipped.
10. **History.** `git log --since=2026-11-28` gave 95 commits;
    conventional-commit scopes were counted from the subjects.
