---
okf_version: "0.2"
title: "Operation Crossroads, evidence: what recorded undertakings actually used"
description: "A delegate's counts over the repositories' committed Mission and Op history: types, moves, rework, force, dependencies and Ops. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, recorded-use, missions, ops, force, rework]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the quantitative half of the needs recovery (profile `python-pedro`; a top-tier model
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
> **Names replaced.** Wayfinder records name roles, not people. Four people who appear
> by name in the repositories' logs are given here as maintainer-1 to maintainer-4. Nothing
> else in the record was changed.

# U1 / 02 — What recorded undertakings actually used

Delegate: profile `python-pedro` (analysis scripts in scratch only), with `analyst-annie`'s profile read because this is evidence for a requirements synthesis. Commissioned by the Crossroads lead on 2026-12-21. I share the lead's harness and brief, not the lead's context. Nothing here is a decision.

**What this is.** A count of what the committed records show: Mission status event logs, Mission metadata and work package (WP) front matter, and Op records. It covers five repositories plus Wayfinder's Ops and Saving Grace's Mission. I read Core's code only to decode fields, and say where I did. The interpretation is in section 6, labelled as mine. Everything before section 6 is counts.

**Re-running.** The scripts are in `/tmp/claude-0/s/766853066813/scratchpad/crossroads/u1/mining/`. `lib.py` holds the shared readers. Each script's docstring names the questions it answers. Run `python3 missions.py` first, because `q123.py` reads its output `missions.json`. `trans.py` writes `free_force.json`, which `forcecode.py` and `guards.py` read. `ops.py` writes `op_requests.json`. Saved outputs: `q123.out`, `trans.out`, `sg.out`.

---

## 0. Data, formats and generations

### Coverage

| Repository (revision) | Mission dirs | `meta.json` | Event lines | Unparseable lines | Op invocations |
|---|---|---|---|---|---|
| Core `eacde182` | 866 | 866 | 58,995 | 0 | 4,045 (in 4,047 `.jsonl` files) |
| Charter `e36af03` | 71 | 69 (2 with no meta) | 9,533 | 0 | 182 |
| Doc Kitty `0de4387` | 64 | 64 | 5,991 | **3** (`subprocessor-catalog-01M84X07`) | 64 |
| Events `174aec1` | 40 | 40 | 2,153 | 0 | 68 |
| Open Packs `d62f6a7` | 20 | 20 | 1,980 | 0 | 30 |
| Wayfinder `d01c443` | — | — | — | — | 50 |
| Saving Grace Mission (`core-sg`) | 1 | 1 | 389 | 0 | — |

There are 78,652 event lines across the five repositories, of which 3 fail to parse (0.004%). The lead's counts reproduce exactly.

### Line kinds in `status.events.jsonl`, and how I told them apart

| Kind (how identified) | Lines | Content |
|---|---|---|
| **Transition** (has `from_lane`) | 40,441 | One WP lane move: `actor`, `force`, `reason`, `review_ref`, `evidence`, `review_result`, `policy_metadata`, `execution_mode` |
| **Annotation** (`kind == "annotation"`) | 26,431 | `delta.subtasks` status changes for a WP |
| **Envelope** (has `event_type`) | 11,183 | Mission-level events: `MissionCreated`, `Specify/Plan/TasksStarted/Completed`, `WPCreated`, `DecisionPointOpened/Resolved`, `ReviewerSelfApproval` |
| **Typed** (has `type`) | 594 | `RetrospectiveCaptured` (590), `RetrospectiveCaptureFailed` (4) |

Within these kinds there are field generations. Transitions carry `review_result` on 20,993 lines and lack it on 19,419. `reason_source` appears on 29 lines only. `actor` is a string on 26,859 lines and a structured `{tool, model, profile, role}` object on 13,582. Envelopes appear in three shapes: with `aggregate_*` (7,956), bare (3,224) and with `lamport` (3).

### Two generations that matter

1. **Migrated history.** These events were reconstructed from earlier front-matter state by migration, not recorded at the time. I identify them by an `actor` starting `migration`, or a `reason` starting `historical_frontmatter`. There are **2,391** such transitions. They are mostly forced `planned→done` (436) and `planned→claimed` (1,660). Mission 004, for example, is all `migration`, `force:true`, `historical_frontmatter_to_jsonl:v1`. **Every lifecycle analysis below uses native transitions only: 38,050 of 40,441 (94%).**
2. **Native, with an evolving edge set.** The lanes appeared in the native record in this order: `claimed` 2026-02-09, `approved` 2026-03-18, `in_review` 2026-03-28, `blocked` 2026-05-11, `genesis→planned` seeding 2026-06-07 (before then, WPs were seeded by a forced `planned→planned` "canonical bootstrap", 730 times), and `canceled` 2026-09-21. Before `in_review` existed, review was recorded as a forced `for_review→in_progress` with the reason "Started review via action command" (377 times).

Mission generation, by transitions: native-only 662, mixed native and migrated 278, migrated-only 75, no transitions at all 47.

**Lane graph used for "declared".** This is the graph on current Core `main`, decoded from `allowed_targets()` in `src/specify_cli/status/wp_state.py` (decoding only). Earlier generations allowed different edges, so "not declared now" does not mean "illegal when recorded".

Lanes: genesis, planned, claimed, in_progress, for_review, in_review, approved, done, blocked, canceled (plus a read-only `uninitialized`). `doing` is an alias for `in_progress`.

---

## 1. Mission Types actually used (Q1)

| Repository | software-dev | documentation | research | plan | no meta |
|---|---|---|---|---|---|
| Core | 844 | 8 | 12 | 2 | 0 |
| Charter | 66 | 2 | 0 | 1 | 2 |
| Doc Kitty | 64 | 0 | 0 | 0 | 0 |
| Events | 40 | 0 | 0 | 0 | 0 |
| Open Packs | 18 | 2 | 0 | 0 | 0 |
| Saving Grace | 1 | — | — | — | — |
| **All** | **1,033 (97.3%)** | 12 | 12 | 3 | 2 |

Not `software-dev`: **27 of 1,062 Missions (2.5%)**, plus 2 with no meta. Doc Kitty, the documentation product, recorded **0** documentation Missions.

By creation quarter, the non-software Missions were: research 6 in 2025-Q4 and 1 in 2026-Q1; documentation 3 in 2026-Q1, 2 in Q2, 1 in Q3, 6 in Q4; plan 3 in 2026-Q4; research 5 in 2026-Q4. Over the same period, software-dev Missions numbered 53, 192, 332 and 455 per quarter from 2026-Q1 to Q4.

What the 27 produced, judged from the files present and the WP record:

- **Research, 12.** Six early Core Missions (002–008, 019) have 4–10 WPs, all `done` through migrated history, and spec/plan/tasks files like any software Mission. At least one is code work: `004-modular-code-refactoring` is "refactor `__init__` and dashboard" (source description). The other six have **no WPs** and produced only documents (`research.md`, `findings-and-recommendation.md`, `event-producer-reroute-to-be-design.md`, `spec.md`).
- **Documentation, 12.** Seven have WPs (3–10) that reached `done` or `approved`. They have the same file set as software-dev. One, `charter-end-user-docs-828-01KQCSYD`, has 10 WPs all left in `planned` while its release-handoff and gap-analysis documents exist. Four have no WPs (audit reports and docs folders only).
- **Plan, 3.** None has WPs. Two Core plan Missions (`architecture-recovery-*`) have `plan.md`, `research.md`, `review.md` and `retrospective.yaml`. The Charter one has `architecture.md`, `bdd-scenarios.md` and a decisions ledger. All three produced documents and decisions, no code.

In short, the non-software Missions produced documents, and in the newer ones no WP lifecycle at all.

---

## 2. Shape: WPs, dependencies, subtasks (Q2)

WP counts are distinct WP ids from `tasks/WP*.md` front matter. There were 0 front-matter parse failures.

| Repository | Missions | With 0 WPs | Median WPs | Mean | p90 | Max |
|---|---|---|---|---|---|---|
| Core | 866 | 26 | 4 | 5.0 | 10 | 25 |
| Charter | 71 | 7 | 5.5 | 6.7 | 11 | 30 |
| Doc Kitty | 64 | 0 | 5.5 | 5.5 | 9 | 12 |
| Events | 40 | 1 | 4 | 4.4 | 8 | 10 |
| Open Packs | 20 | 2 | 5 | 5.2 | 7 | 11 |
| **All** | 1,062 | 36 | 5 | 5.2 | 10 | 30 |

WP-count histogram (number of Missions; the last bucket is 15 or more): 0:36, 1:121, 2:168, 3:120, 4:103, 5:120, 6:96, 7:80, 8:55, 9:48, 10:38, 11:25, 12:12, 13:11, 14:6, 15+:23.

**Dependencies** (front-matter `dependencies`):

- **816 of 1,026** Missions with WPs (80%) declare at least one dependency.
- 3,280 of 5,290 WPs have dependencies, with 5,346 edges in total. The most any WP declares is 18. There are 3 dangling references.
- Longest chain (depth): 1:210, 2:252, 3:216, 4:135, 5:89, 6:62, 7:26, 8:6, 9:10, 10:4, 11:8, 12:2, 13:2, 16:2, 18:1, 21:1.
- Width (the most WPs at the same depth): 1:384, 2:281, 3:150, 4:100, 5:45, 6:32, 7–13: 34 in all.
- **263 Missions with more than one WP are a pure chain** (depth equals the WP count). 89 are fully parallel (depth 1).

**Subtasks**: median 5 per WP, mean 4.7. 18 of 5,290 WPs have none.

**`lanes.json`** (execution lanes) is present in 945 of 1,062 Missions.

---

## 3. Outcome and duration (Q3)

There is no explicit "abandoned" or "superseded" field. The only `supersedes` key is in one meta file. I classified from `accepted_at` / `merged_at` in meta and the final lane of each WP.

| Outcome | Core | Charter | Doc | Events | Packs | All |
|---|---|---|---|---|---|---|
| Accepted and merged | 295 | 41 | 39 | 7 | 10 | **393** |
| Accepted, no merge recorded | 140 | 9 | 3 | 7 | 5 | 164 |
| Merged, no acceptance recorded | 32 | 5 | 10 | 1 | 0 | 48 |
| All WPs terminal, neither field recorded | 319 | 8 | 1 | 23 | 1 | 352 |
| Open (some WP non-terminal) | 57 | 1 | 0 | 1 | 0 | 59 |
| WPs but no lane events | 0 | 0 | 11 | 0 | 2 | 13 |
| No WPs (planning or documents only) | 23 | 7 | 0 | 1 | 2 | 33 |

(The Saving Grace Mission, accepted and merged, is in none of these columns.)

- "All terminal, neither field" is largely a format effect. 248 of the 352 are migrated-only or mixed Missions, from before meta carried acceptance fields. Of the 352, 258 end with every WP `done` and the rest have WPs left at `approved` (`q123.py`, `outcome by generation`).
- **Canceled WPs exist in only 8 Missions.** No Mission is recorded as abandoned. The 59 open Missions hold 150 WPs in `planned`, 99 in `approved`, 36 in `in_progress`, 10 in `claimed`, 5 in `for_review`, 3 in `in_review` and 1 in `blocked`. Their last events span 2026-01 to 2026-11, so most are silently left, not ended.
- **Duration** (native or mixed Missions, `created_at` to `accepted_at`, else `merged_at`): n = 590, **median 0.11 days (about 2.6 hours)**, p75 0.30, p90 0.84, max 6.0 days. Per repository, the medians are Core 0.11, Charter 0.18, Doc 0.11, Events 0.13 and Packs 0.05.
- `acceptance_mode`: `pr` 512, `local` 45.
- `accepted_by` (top values): maintainer-1 132, system 107, claude 99, maintainer-2 97, maintainer-3 17, claude-orchestrator 11, reviewer-renata 9, codex 8. Acceptance is recorded under agent or system identities at least as often as under human ones.
- Retrospectives: `retrospective.yaml` in 607 Missions; `RetrospectiveCaptured` events in 588; 4 capture failures.

---

## 4. The WP lifecycle as used

### 4.1 Transition matrix (Q4), native transitions only (n = 38,050)

"Missions" counts distinct Missions in which the move occurred. "Forced" counts events with `force: true`.

| From → To | Count | Missions | Forced | Declared now |
|---|---|---|---|---|
| genesis → planned | 3,835 | 780 | 6 | Y |
| genesis → for_review / approved | 5 / 8 | 2 / 1 | all | N |
| planned → planned | 730 | 125 | 730 | N (bootstrap seed, earlier generation) |
| **planned → claimed** | **5,674** | 895 | 11 | Y |
| planned → in_progress | 180 | 32 | 180 | N |
| planned → for_review | 70 | 30 | 70 | N |
| planned → approved | 21 | 15 | 21 | N |
| planned → done | 37 | 10 | 37 | N |
| planned → blocked | 41 | 30 | 0 | Y |
| planned → canceled | 11 | 8 | 1 | Y |
| **claimed → in_progress** | **5,585** | 896 | 6 | Y |
| in_progress → planned | 107 | 44 | 44 | Y |
| in_progress → claimed | 5 | 4 | 5 | N |
| **in_progress → for_review** | **6,133** | 906 | **701** | Y |
| in_progress → approved | 111 | 39 | 107 | Y |
| in_progress → done | 24 | 14 | 24 | N |
| in_progress → blocked | 7 | 7 | 0 | Y |
| for_review → planned | 173 | 83 | 173 | N |
| for_review → in_progress | 471 | 107 | 471 | N (377 are the pre-`in_review` "Started review") |
| for_review → for_review | 21 | 16 | 21 | N |
| **for_review → in_review** | **5,297** | 844 | 59 | Y |
| for_review → approved | 232 | 67 | 167 | N |
| for_review → done | 86 | 18 | 53 | N |
| **in_review → planned** | **918** | 272 | 843 | Y |
| in_review → in_progress | 44 | 27 | 19 | Y |
| in_review → for_review | 25 | 23 | 25 | N |
| **in_review → approved** | **4,297** | 842 | 426 | Y |
| in_review → done | 3 | 2 | 3 | Y |
| approved → planned | 88 | 51 | 84 | Y |
| approved → in_progress | 107 | 46 | 107 | Y |
| approved → for_review / in_review | 30 / 10 | 21 / 5 | all | N |
| approved → approved | 25 | 11 | 25 | N |
| **approved → done** | **3,524** | 719 | 159 | Y |
| approved → blocked | 1 | 1 | 1 | Y |
| done → planned / in_progress / for_review / approved | 1 / 4 / 2 / 1 | 1 / 3 / 1 / 1 | all | N |
| done → done | 55 | 11 | 55 | N |
| blocked → planned | 17 | 9 | 17 | N |
| blocked → in_progress | 25 | 22 | 6 | Y |
| blocked → claimed / for_review / approved | 2 / 2 / 2 | 2 / 2 / 2 | all | N |
| canceled → canceled | 1 | 1 | 1 | N |

**Entries into each lane (native)**: in_progress 6,417, for_review 6,288, planned 5,869, claimed 5,682, in_review 5,307, approved 4,697, done 3,729, **blocked 49, canceled 12**.

**Lanes almost never entered:**

- `blocked`: 49 entries in at most 38 Missions (the sum of per-edge Mission counts, which may overlap), at most 3.6% of Missions.
- `canceled`: 12 entries in 8 Missions. All carry operator-authored reasons (`reason_source: operator`), such as "Canceled by operator ruling…", "Deferred: waits on PR #5656", "Folded into WP01+WP02", "Split off to #260".
- Declared-now edges with fewer than 10 uses: `in_review→done` 3, `in_progress→blocked` 7, `approved→blocked` 1, `genesis→canceled` 0, `claimed→blocked` 0, `claimed→canceled` 0, `for_review→blocked`/`canceled` 0, `in_progress→canceled` 0, `blocked→canceled` 0.

**Moves that look like workarounds:**

- Straight to `done` or `approved`, skipping review:
  - `planned→done` 37, `in_progress→done` 24, `for_review→done` 86.
  - `planned→approved` 21, `in_progress→approved` 111, `for_review→approved` 232.
  - In all: 511 native moves, 1.3% of transitions.
- Self-moves: `done→done` 55, `approved→approved` 25, `for_review→for_review` 21. These record a note, a re-stamp or a re-attestation without a state change.
- Exits from terminal `done`: 8.
- `blocked` as a route around guards: `blocked` then leads to in_progress 25, planned 17, approved 2, for_review 2, claimed 2. Six of 49 blocked entries end up somewhere other than in_progress or planned. That is weak evidence of `blocked` being used to get round a guard.
- Repeated claims: of 4,379 claimed WPs, 1,001 were claimed more than once (776 twice, 185 three times, 40 four or more). **841 of the 1,001** are explained by the rejection rule: rejected work returns to `planned` and has to be claimed again. The other 160 are not.

### 4.2 Rework (Q5)

A rejection is a move from for_review, in_review or approved back to in_progress or planned.

| Rejection rounds per WP | 0 | 1 | 2 | 3 | 4 | 5+ |
|---|---|---|---|---|---|---|
| WPs (n = 4,762 with native sequences) | 3,390 | 1,066 | 230 | 55 | 10 | 11 |

**1,372 WPs (28.8%) were sent back at least once. 306 (6.4%) went back two or more times.**

The 1,801 rejection moves carry:

- a verdict: `review_result.verdict = changes_requested` on 947 (52.6%);
- a `review_ref` only (usually `review-cycle://<mission>/<wp>/review-cycle-N.md`) on 724;
- nothing on 130.

Their reasons:

| Reason on rejection moves | Count |
|---|---|
| Synthesized by the tool ("backward rewind: …") | 1,151 |
| Other free text | 501 |
| "Force move to …", meaning `--force` with no reason given | 147 |
| None | 2 |

The rejection target used is overwhelmingly `planned`: `in_review→planned` 918, against `in_review→in_progress` 44.

### 4.3 Force and override (Q6)

**4,727 of 38,050 native transitions (12.4%) are forced.** `force` mixes two different things, so I split it by reason.

How I decoded this: `tasks_transition_core.py` (around lines 361–398) synthesizes `"Force move to <lane>"` when `--force` is given with no note. It also *auto-promotes* `force=True`, with a "backward rewind: …" reason, on backward edges that its wire contract will not accept unforced. `work_package_lifecycle.py` writes "Started review via action command". `bootstrap.py` writes "canonical bootstrap".

| Force category (by reason) | Count | Main moves | Main actor kinds |
|---|---|---|---|
| A. Record repair, bootstrap or backfill (tool) | 1,090 | planned→planned 724, planned→in_progress 164 | system command 722, "user" 227 |
| B. Review rejection, force set automatically by the tool | 1,077 | in_review→planned 692, for_review→planned 144, approved→in_progress 82 | agent tool 785, "user" 228 |
| C. Tool review start (pre-`in_review` generation) | 384 | for_review→in_progress 377 | agent |
| D. `--force` with no reason (text synthesized) | 298 | in_review→planned 109, approved→done 46, in_progress→planned 32 | "user" 184, agent 85 |
| E. No reason field at all | 0 | — | — |
| F. `--force` with a free-text reason | 1,878 | in_progress→for_review 639, in_review→approved 393, for_review→approved 153, approved→done 113 | "user" 936, agent 713, profile name 150 |

- **A reason is always present in the record** (category E is 0), but only because the tool writes one. Of the 2,176 forces an operator or agent chose (D + F), **298 (13.7%) gave no reason.**
- The force rate fell over time. As a share of native transitions per month: 2026-02 61%, 03 53%, 04 36%, 05 22%, 06 15%, 07 7%, 08 10%, 09 7%, 10 6%, 11 9%. From 2026-09 onward, most forces are category B, which is the tool's own marker on rejection moves, not an override.
- **What the free-text reasons say** (1,878). The themes are coded by keyword, first match wins, and the coding is rough: I spot-checked 30 at random and judged about 20 correctly themed (`forcecode.py`).
  - Ordinary completion or review statement, no obstacle named: 444.
  - Post-merge reconciliation (merged outside or after the lifecycle, `done` not recorded): 399.
  - Branch, lane, worktree or topology guard misfiring or not fitting: 267.
  - Workaround for a named tool defect: 256.
  - Review-independence or identity guard: 208.
  - Rework after consolidation or re-review: 114.
  - Arbiter or operator authority: 106.
  - Work done outside the WP loop: 25.
  - Other: 59.
- Keyword counts over the same 1,878 reasons are non-exclusive and noisy (`guards.py`). The more reliable ones: merge or landing 399, review independence about 199, lane/branch/topology about 199, subtask or mark-status 86, uncommitted or dirty tree 31. **511 reasons name none of the guard keywords.** The guard that refused a move is usually not stated.
- Examples, verbatim:
  - "Done override: Mission merged via squash commit … to feat/org-doctrine-layer"
  - "SK-… single_branch lane-diff guard unsatisfiable (both compared refs at same sha)"
  - "Review passed (force used ONLY to bypass the REVIEW_NOT_INDEPENDENT provability gate …)"
  - "Arbiter-approved after 3 Codex cycles. Cycle 1 said 'don't change reads'; cycle 3 complains reads are inconsistent with writes. Contradictory feedback."
  - "Subtask flags unrecorded: 'agent tasks mark-status' hangs in an unbounded sync retry loop"
  - "Implemented before the start marker … ready for the in…"
  - "Forced: implemented in a side worktree and cherry-picked, so no claim base was recorded."
  - "WP02 … waits in in_review only because rc9 refuses approval by the same identity, which the charter (2026-12-13) does not require."
- There are also 20 `ReviewerSelfApproval` envelope events. They record a fallback self-review when no independent reviewer was available ("delegated independent reviewer subagent could not be driven to completion (provider task handle lost …)").

### 4.4 Blocked, canceled, takeover, stale claims (Q7)

- `blocked`: 49 entries. What followed: in_progress 25, planned 17, approved 2, for_review 2, claimed 2, still blocked at the end 1.
- `canceled`: 12, all operator-authored (see 4.1).
- Takeover: no dedicated event. I did not identify takeovers beyond the 160 repeated claims not explained by rejection, which is an upper bound and unclassified.
- Stale claims: of the 59 open Missions, 10 WPs are left `claimed` and 36 `in_progress`. Nothing in the record ends or reaps them. (For Ops there is a `doctor_sweep`; see 5.)

### 4.5 Who acted (Q8), native transitions

| Actor kind (from the actor string or `actor.tool`) | Transitions |
|---|---|
| Agent tool name only (`claude`, `codex`, `pi`, `opencode`, `cursor`, …) | 15,513 |
| System command (`finalize-tasks`, `merge`, `implement-command`, `coordinator`, …) | 8,976 |
| **`"user"`, the CLI fallback when no `--agent` is given** (`tasks_move_task.py`: `st.agent or "user"`) | **5,419** |
| Agent tool with model, profile or role (`claude:opus:python-pedro:implementer`, …) | 5,090 |
| Profile or role name only (`reviewer-renata`, `implementer`, …) | 2,790 |
| `unknown` | 154 |
| Migration actors on native lines | 99 |
| Named human | 9 |

- **Identity is effectively unrecorded on 5,573 native transitions (14.6%)** ("user" or "unknown"). The actor field is never empty.
- Over time, "user" falls from 81% of transitions in 2026-02 to 6% in 2026-11, and agent identities rise (monthly table in `trans.out`). Structured actor objects first appear in 2026-04.
- The actor-string formats are not stable. There are 263 distinct string actors and 254 distinct structured combinations, for example `claude:opus-4-7:…`, `claude:opus-4.7:…` and `claude:claude-opus-5-5:…`.
- **Implementer and approver** (the actor entering in_progress compared with the actor approving; n = 4,640 approvals): different identity 3,052; different string with the same tool prefix 1,332; **the same identity string 216 (4.7%)**; no implementer move recorded 40. "Different" is a string comparison, so the same model under two profile names counts as different.

### 4.6 Evidence carried on moves (Q9), native

| Target lane | Moves | Evidence present |
|---|---|---|
| approved | 4,697 | `evidence.review {reference, reviewer, verdict}` 4,597 (98%); `review_result` 3,187; `review_ref` 2,415; `lane_head` commit 1,514; `attestation` 17 |
| done | 3,729 | `evidence.review` 3,686; `merge_phase` (+ target branch) 2,999; `lane_head` 1,230 |
| in_review | 5,307 | `review_ref` 3,930; `lane_head` 1,982 |
| for_review | 6,288 | `pre_review_gate` result 4,361; `lane_head` 2,149 |
| planned | 5,869 | `review_ref` 1,298; `review_result` 921; `rollback_reset` (subtasks reset) 209 |
| claimed / in_progress | 5,682 / 6,417 | `lane_head` 1,974 / 2,114 |

- Commit references (`lane_head`) are present on about 30–35% of moves; they appeared partway through the record.
- `pre_review_gate` usually records `outcome: skipped` ("not declared by this repo"). I did not count the outcomes.
- Free-text reasons often carry the real evidence: test counts, commit SHAs, cycle numbers.

---

## 5. Mission-level progression (Q10, Q11) and Ops (Q12)

### 5.1 Phase events

The record contains Mission-level step events **only for specify, plan and tasks** (`SpecifyStarted/Completed`, `PlanStarted/Completed`, `TasksStarted/Completed`), and these exist in 718 Missions. There is no implement, review, accept or merge *phase* event. I inferred those from the first claim, the first `in_review`/`approved`, and `accepted_at`/`merged_at`.

- 330 of 1,061 Missions have no planning-phase events: the earlier generations.
- Among the 718 with `SpecifyStarted`:
  - **The order differs from specify > plan > tasks > implement > review > accept/merge in only 7.** Examples: implement before tasks (2); review before implement (2); implement before specify (1).
  - Phases absent: plan 46, tasks 40, implement 61, review 72, accept 216, merge 289.
  - Repeated `*Started`: 1 (plan).
  - `PlanCompleted` 507 against `PlanStarted` 680, so 173 plans were started with no completion recorded.
- Decision points (interview questions): 1,591 opened (specify 1,030, plan 561) and 1,633 resolved. Of the resolved, 1,138 have a final answer. 258 were "owner deferred" with no answer, and about 30 carry "Operator ruling/answer …" rationales.
- `mission-events.jsonl` (`MissionNextInvoked`, the `next` loop) appears in 173 Missions, 1,499 lines. Actions recorded: implement 281, review 228, research 156, specify 154, analyze 153, plan 141, tasks 131, accept 92, none 111, tasks-outline/packages/finalize 39, and documentation-type actions `generate`/`discover`/`audit`/`design`/`validate`/`publish` 11 in all.

**Q11, non-software Missions.**

- Documentation Missions *with WPs* show the same phase sequence as software-dev (`specify > plan > tasks > implement > review > accept/merge`, 2 of them) and the same lanes.
- The only differing step vocabulary in the record is 11 `next` invocations in documentation Missions (generate, discover, audit, design, validate, publish) and plan-type step-contract Ops (`plan-specify`, `plan-research`, `plan-plan`, `plan-review`).
- Research and plan Missions in the event record show `specify` only, then stop. Their output is documents outside the lifecycle.
- So the answer is: the same pipeline under another name where there are WPs, and no recorded progression at all where there are not.

### 5.2 Ops (Q12)

**Record format.** One `.jsonl` per invocation. The usual lines are:

- `started`: `profile_id`, `action`, `request_text`, `actor`, `mode_of_work`, `governance_context_hash`, and sometimes `model_id` or `router_confidence`;
- `completed`: `outcome`, `closed_by`, sometimes `evidence_ref`;
- `artifact_link` and `commit_link`.

A completion can be appended to a different invocation's file: `doctor_sweep` closures land in the file being written at the time. I therefore aggregate by `invocation_id`. Core's and Events' `kitty-ops` also hold 583 non-Op lines (`phase`/`canonical_action_id`, Mission-action records) and a `lifecycle/` folder of 1,683 JSON files (Core) of the same kind. These are not Ops, and I excluded them.

**Most Core "Ops" are not requested work.** 3,543 of Core's 4,045 invocations have the request "Execute mission step contract <step> (software-dev/<step>) …". They are per-step records written during Missions, all `done`, all closed within 5 seconds, and none carries an artifact or commit link.

| Repository | Invocations | Step-contract records | **Requested Ops** | Requested: done / abandoned / failed / open / no outcome | Requested with artifact or commit link |
|---|---|---|---|---|---|
| Core | 4,045 | 3,543 | **502** | 455 / 37 / 6 / 0 / 4 | 309 |
| Charter | 182 | 55 | **127** | 122 / 3 / 1 / 1 / 0 | 92 |
| Doc Kitty | 64 | 51 | **13** | 13 / 0 / 0 / 0 / 0 | 11 |
| Events | 68 | 41 | **27** | 27 / 0 / 0 / 0 / 0 | 21 |
| Open Packs | 30 | 0 | **30** | 30 / 0 / 0 / 0 / 0 | 25 |
| Wayfinder | 50 | 0 | **50** | 47 / 0 / 0 / 3 / 0 | 46 |

- `closed_by`: agent, except 22 Core `doctor_sweep` closures, which record abandonment of stale Ops at a median age of 14.7 days.
- Ops left open: 4 (Charter 1, Wayfinder 3), plus 4 Core completions with a null outcome.
- **No Op completion names a `mission_id` or `wp_id`. Op-to-Mission linkage is 0 in all repositories** (the field exists on 7 completion lines, always null).
- `evidence_ref` on completion: Core 139, Charter 36, Wayfinder 5, Events 4, Packs 4, Doc 2.
- Profiles on all Core invocations: architect-alphonso 1,325, researcher-robbie 887, reviewer-renata 744, implementer-ivan 700, python-pedro 272, planner-priti 52. Most of these are the step-contract records' profile bindings.
- Actions on requested Ops: generate, specify, plan, review, implement, audit, classify. Wayfinder's are audit 26, classify 16, analyze 7.
- Duration of requested Ops (Charter): median 13.8 minutes, p90 154 minutes. Packs: median 15.9 minutes.

**What kinds of request are carried as Ops** (requested Ops, first-match keywords): fix or deliver a tracker issue 570 of 749; research, audit or assessment 50; review or land a PR 50; docs or guidance edits 30; release, pin or CI 14; other 35.

A sample of Ops:

- "Fix #5402: test-quality-scan precision …"
- "Settle #171: move CharterArtifact and PackIdentifier to kernel.domain …"
- "Recover the approved, stranded #403 sub-processor catalog onto main via an ordinary PR"
- "Operation Clockwork: architectural research, no implementation …"
- "Rework Wayfinder PR #100 down to the two corrections main still lacks …"

**Ops against Missions, by count.** Requested Ops against Missions created:

| Repository | Requested Ops | Missions |
|---|---|---|
| Core | 502 | 866 |
| Charter | 127 | 71 |
| Doc Kitty | 13 | 64 |
| Events | 27 | 40 |
| Packs | 30 | 20 |

**Over time.**

- Ops start in 2026-06 (Core). Before that there are none.
- Core requested Ops per month: Jun 141, Jul 52, Aug 60, Sep 92, Oct 51, Nov 82. Core Missions created: 77, 105, 77, 120, 209, 116.
- In Charter, Packs and Wayfinder, Ops outnumber Missions from 2026-11. In 2026-12 (to the 21st) there were 126 requested Ops (Core 24, Charter 35, Doc 6, Events 10, Packs 1, Wayfinder 50) against 12 Missions created.

---

## 5.3 Saving Grace's Mission `core-consumes-only-01MA3P9W` (`core-sg` at `47def1b9`)

- **Record.** Created 2026-12-18 04:24, accepted 2026-12-21 09:30 (`accepted_by: system`, mode `pr`), merged 09:40. The log has 389 events: 163 transitions, 201 annotations, 24 envelopes, 1 retrospective. All native. `change_mode: bulk_edit`. The topology decision is recorded as moving from `single_branch` to `lanes_with_coord`.
- **11 WPs, 47 subtasks.** Dependencies are a chain WP01→…→WP05, then WP06→WP07 and WP08 and WP09 in parallel from WP05, with WP10 needing WP06 and WP09, and WP11 needing WP07, WP08 and WP10. Depth is 8.
- **Lanes**: `lane-a` holds WP01–WP10, `lane-b` holds WP11 and depends on lane-a. Execution was in effect serial.
- **Moves**: in_progress→for_review 33, planned→claimed 26, claimed→in_progress 26, for_review→in_review 22, in_review→approved 12, genesis→planned 11, approved→done 11 (all by `merge`, one burst at 09:38–09:40), **in_review→planned 10 (forced)**, **for_review→in_progress 6 (forced)**, **for_review→planned 5 (forced)**, approved→in_progress 1.
- **Rework.** 15 rejections in all (10 in_review→planned, 5 for_review→planned):

  | WP | WP01 | WP02 | WP03 | WP04 | WP05 | WP06 | WP07 | WP08 | WP09 | WP10 | WP11 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | Rejection cycles | 1 | 2 | 2 | 0 | 1 | 2 | 2 | 2 | 0 | 1 | 2 |

  Each rejection carries `changes_requested`, a `review-cycle://…/review-cycle-N.md` reference and a reason summary. Each forced a re-claim: 26 claims for 11 WPs.
- **All 21 forces are tool auto-forces on backward moves.** None is an operator override.
- **What the ordinary lifecycle could not express, and how it was handled:**
  1. **Re-stamping a submission when new commits or Operator rulings arrived mid-review.** This happened six times, as a forced `for_review→in_progress→for_review` with a reason such as "Restamp to include de2c2e9b", "Applying round-7 rulings after for_review", "Round-8 rulings: regen removal (Operator round 8, 2026-12-19) … Restamping so the review range covers it", "Round 11: drop bundled diagram guides" or "Round 12 follow-up". Mid-Mission Operator rulings ("rounds") exist only inside reasons.
  2. **Re-recording an approval with a commit stamp and no rework** (WP04). The approval was taken back (`approved→in_progress`), resubmitted with "Unchanged since the cycle-1 review … resubmitted only to re-record the approval with a lane-head stamp", and approved again with the same text. That is four moves to attach one piece of evidence.
  3. **Handing findings to later WPs**: "findings handed to WP05/WP11 per pending-planning-notes". **Known failures assigned to later WPs**: "Known reds: T022(c) until WP08 (coordinator decision), 2 startup tests until WP09". Both are recorded only in prose.
  4. **Identity fidelity**: "Fix made by the coordinator under the python-pedro profile" (WP06), "Review cycle 2 B2 fixed by the coordinator" (WP08, WP11), and "Disclosure: the rework commits … were made …" (WP08). The recorded actor is not who did the work, and the notes say so.
  5. **3 decision points**, opened and resolved in planning. The R-2 to R-4 answers are recorded in `purpose_context` as "Operator answered R-2, R-3, R-4 as recommended on 2026-12-18".

---

## 6. Interpretation (mine, not counts)

### 6.1 What a definition would have to be able to say

These are the states and moves that carry real work:

- **The spine.** `planned → claimed → in_progress → for_review → in_review → approved → done` carries 36,442 of 38,050 native moves (96%). Each step is used in 719 to 906 Missions.
- **A rejection loop with a verdict and a reference.** 29% of WPs went round it, and 6% twice or more. It is needed in practice, and it carries evidence: a verdict on about half of rejections, a review-cycle reference on most of the rest.
- **Separate submission and review-start points**, so that "submitted" and "being reviewed" are distinguishable. They were introduced in 2026-03 and used from then on in 844 Missions.
- **A dependency graph between WPs.** 80% of Missions declare one, and a quarter of multi-WP Missions are strict chains.
- **Subtasks under a WP**, with a median of 5.
- **Mission planning steps** (specify, plan, tasks) with interview decision points, including an explicit *deferred* resolution (258 cases).
- **Moves must carry structured evidence and free text.** Evidence that was actually attached: the review verdict and reviewer on approval (98%), merge phase and target branch on done (80%), pre-review gate results, commit (lane-head) stamps from mid-2026, and subtask reset on rollback. Free text carried test results, commit SHAs and rulings.
- **Guards that mattered**, judged by how often people forced past them with a stated reason: review independence (about 200 forces plus 20 self-approval fallbacks), branch/lane/topology fit (about 200–270), recording completion after a merge (about 400), subtask and mark-status recording (86), and pre-review test gates (count uncertain).

### 6.2 What recorded use shows is never or almost never used

| Element | Use | My reading of "unused": prevented, unnecessary or worked around? |
|---|---|---|
| `blocked` lane | 49 entries; at most 3.6% of Missions | **Mostly unnecessary.** Real waits were recorded elsewhere instead: "Deferred: waits on PR #5656" was written as a *cancel*, and "Known reds … until WP08" in notes. Partly worked around: 6 of 49 exits go somewhere other than the declared targets. The weak evidence supports *unnecessary as a lane*, with the need for dependency waits met by notes. |
| `canceled` lane | 12 entries, 8 Missions; no Mission abandoned | **Worked around.** 59 Missions are left open, with WPs stranded in `planned`, `approved` or `in_progress`. People simply stopped and recorded no end. The need (end or supersede an undertaking) is real; the state as offered was not used for it. |
| Mission end states (abandoned, superseded) | Not representable; 1 `supersedes` key | **Unmet need**, visible as silent abandonment. |
| Mission-level implement, review, accept or merge *phase events* | None exist | **Not offered** for these steps, so this is not an observation of use. Acceptance and merge live in meta fields that are often absent (352 terminal Missions have neither). |
| Op ↔ Mission linkage (`mission_id`/`wp_id` on Ops) | 0 of 749 requested Ops; 0 step records | **Unnecessary or not yet used.** Ops were overwhelmingly independent issue-sized work. The step-contract records, which *are* Mission work, carry no Mission id either, and appear to be duplicate bookkeeping. |
| Non-software Mission Types | 2.5% of Missions; research and plan Missions have no WPs | **Prevented or unnecessary.** Their real output (documents, decisions) bypassed the WP lifecycle completely. Doc Kitty ran its documentation as software-dev Missions. Little evidence that a distinct type progression was ever exercised. |
| Declared minor edges (`claimed→blocked`/`canceled`, `in_progress→canceled`, `blocked→canceled`, `genesis→canceled`, `in_review→done`) | 0–3 each | **Unnecessary** on this evidence. |

### 6.3 Where the record shows people or agents working around the machine

1. **Post-merge reconciliation.** About 400 free-text forces, plus 55 `done→done` and 37 `planned→done`, with reasons like "Done override: Mission merged via squash…" and "merge command … hung". **Reading: an unmet need.** Landing happened outside the instrument (squash PRs, direct commits, rebases), and `done` had to be reconciled with it afterwards. A definition needs "landed elsewhere, with this reference" as a first-class completion, not as an override.
2. **Review-independence guard.** About 200 forces, 20 `ReviewerSelfApproval` events, and notes such as "rc9 refuses approval by the same identity, which the charter … does not require", "Re-submission as the implementer … so the review is independent", and coordinator fixes "under the python-pedro profile". **Reading: mixed.** The *guarantee* is wanted: people disclose and justify every bypass. The *check* reads identity strings, which are unreliable (14.6% "user"/"unknown"; 263 string forms), so it misfires. That is an over-constraint on the mechanism, not on the purpose.
3. **Branch, lane and topology guards** (about 200–270): "single_branch lane-diff guard unsatisfiable", "flatten misfires lane-purity guard", "implemented in a side worktree and cherry-picked, so no claim base". **Reading: over-constraint, or incidental implementation assumptions.** The guards assume one way of arranging branches, and real work did not always fit it.
4. **Re-stamping and re-attesting** (Saving Grace: 6 forced restamps and one four-move re-approval; corpus: 25 `approved→approved`, 21 `for_review→for_review`). **Reading: an unmet need.** Attaching new evidence (a commit range, a ruling) to a submission or approval without pretending to move backwards.
5. **Rejection returning to `planned`.** This causes 841 of the re-claims. **Reading: an incidental assumption.** It costs a claim cycle per round, and the 44 `in_review→in_progress` moves show the shorter loop was possible.
6. **Unstated guards.** 298 forces with no reason, and 511 free-text forces that name no recognisable guard. **Reading: the record cannot tell over-constraint from carelessness.** Recording which guard refused, and why the override was justified, would make this evidence.

### 6.4 What these records cannot tell us

How strong is the selection effect?

- **100% of recorded Missions and Ops are in Spec Kitty's own ecosystem repositories.** 82% of Missions (866 of 1,062) and 67% of requested Ops (502 of 749) are in Core, the instrument itself.
- **97.3% of Missions are software-dev.** Non-software Missions are 27, most without a lifecycle.
- **The time window is short and recent.** 82% of dated Missions were created between 2026-06 and 2026-11. 44% of native transitions are from October and November 2026. "Longitudinal" here means about ten months of one team's rapid evolution, with formats changing underneath.
- **The actors are mostly agents and a few maintainers.** Named human acceptors are a handful of identities (four, here labelled maintainer-1 to maintainer-4). Agent and system identities perform most moves.
- **Durations are very short** (median 2.6 hours from creation to acceptance), so long-running, multi-person or interrupted undertakings are almost absent.
- **The records hold only work done inside the instrument.** Work that avoided Spec Kitty entirely is invisible, and so are cases where people chose not to use a state.
- **The record mixes generations.** 2,391 migrated transitions are reconstructed, not observed. Edges declared now differ from those declared when the events were written, so "not declared" does not mean "illegal at the time".
- **Force reasons are only partly informative,** because the tool writes reasons for its own forces.

### 6.5 Bias check

- **Recency** pushes toward replacing: the latest guards, such as independence and topology, show the most friction. The force rate *fell* from 61% to 6–9% across the window, which is longitudinal counter-evidence of a machine that people adapted to and that was fixed.
- **Status quo** pushes toward retaining: "the spine carries 96%" partly reflects that the spine was the only well-tooled path.
- **Confirmation**: my themes for the reasons were keyword-coded by me, with about two-thirds precision on a 30-item spot check. Treat the theme counts as orders of magnitude.

---

## Method notes

- Open Packs `foundation/tactics/analysis/forensic-repository-audit.tactic.yaml`: I used its stance (multi-window velocity, findings framed as questions, record exclusions) but not its recipes, which are git-history based and git history is not in these clones.
- I did not read: `decisions/` folders, `retrospective.yaml` content, review-cycle files, `acceptance-matrix.json`, `.kittify/` dossiers, or the `kitty-ops/*.yaml` review-findings files (8 in Core).
- I did not separate takeovers from re-claims.
- I did not count `pre_review_gate` outcomes.
