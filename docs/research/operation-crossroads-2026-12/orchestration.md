---
okf_version: "0.2"
title: "Operation Crossroads: orchestration and coordination"
description: "Coordination needs stated before technology, the Orchestrator run and read at a pinned commit, Clockwork reconciled, and what bears on Options A and B. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, crossroads, orchestration, coordination, orchestrator, external-systems, evidence]
related:
  - research/operation-crossroads-2026-12
  - research/operation-crossroads-2026-12/commission
  - research/operation-crossroads-2026-12/needs-and-definition-semantics
  - research/operation-crossroads-2026-12/comparison
  - research/operation-clockwork-2026-12/implementation-archaeology
  - research/operation-clockwork-2026-12/execution-traces
  - research/operation-clockwork-2026-12/external-systems
  - research/operation-clockwork-2026-12/candidate-relationships
  - adr/0009-discover-the-operational-capability-before-its-software-realisation
  - architecture/domain/operational-coordination
  - architecture/domain/work-packages-and-execution
audience:
  - profile: architect
    guidance_text: Which coordination needs are real, what the Orchestrator guarantees and breaks, and what any option must keep in Core; the Orchestrator's future role is argued on the comparison page.
  - profile: kitty-maintainer
    guidance_text: What was run against released RC9, why acceptance refuses an Orchestrator-driven Mission (with a correction), and what held on the merged baseline.
  - profile: software-engineer
    guidance_text: The Orchestrator's size, one traced run, its eight-verb coupling to Core across revisions, and which parts are generic machinery.
---

# Operation Crossroads: orchestration and coordination

*Research evidence, 21 December 2026, for commission §5B. Not architecture
and not a decision. The Orchestrator was read at `55df93b` (version 0.1.3)
and run in scratch against the released Spec Kitty 4.0.0rc9 (RC9): its unit
and conformance tests, its deterministic end-to-end tests, and a landing
probe. After Saving Grace merged the same day, the end-to-end tests and
the landing probe were repeated against a build of the merged revision,
`e7ad884e` (**B1**, the baseline), and controls were added
([section 6](#6-results-on-the-merged-baseline-b1)). Core was also read at
pre-remediation `main` and at the Saving Grace branch before it merged
(`47def1b9`, now historical); neither was run. **This page corrects an
earlier version of itself** ([section 2](#correction-of-21-december-2026)).
The findings come from a delegate of the research session (profile
`researcher-robbie`); this page restates them. Part of
[Operation Crossroads](./README.md).*

## How to read this page

**Labels.** As in the source record:
**[Observed]** or **[Read]** read at source at the pinned commit;
**[Run]** executed in scratch, by the delegate unless the text says the
research lead; **[Relayed]** from a record that is itself a relay;
**[Interpretation]** the delegate's reading; **[Hypothesis]** unsourced.

**Frame.** [ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md)
(Accepted): discover the operational capability with an agent and guidance
before committing to its software realisation. Its step 7 is "a contextual
architectural decision"; "Building software is not a mandatory conclusion";
"Retaining the agentic realisation is legitimate." The commission (as
relayed): "Investigate actual capability needs before selecting
technologies", and "A dedicated orchestration service is not a
predetermined outcome." Logical-architecture material quotes the
Architect's disposition of 19 December: "No compulsory central runtime
orchestrator is implied"
([open decisions](../../plans/open-decisions.md)).

**Pinned revisions.**

| What | Repository | Commit |
|---|---|---|
| Orchestrator, 0.1.3 | `open-kitty/spec-kitty-orchestrator` | `55df93b12bb8afea93ad1729681b8646685915eb` (one commit in the clone, 2026-12-18) |
| Core, released RC9 | `open-kitty/spec-kitty`, tag `v4.0.0rc9` | `5876f31f3ab1673f5182929af76f9cb31aa7e864` |
| Core, pre-remediation `main` | `open-kitty/spec-kitty` | `eacde182c899cac434fd64e08293af5fe5b30e51` |
| **Core, the merged baseline (B1)** | `open-kitty/spec-kitty`, `main` after Saving Grace | `e7ad884e81fc68688d7131fc9a81c4669f154c2f` (the build reports 4.0.0rc10) |
| Core, Saving Grace before the merge, **historical** | `open-kitty/spec-kitty`, `feat/core-consumes-only` | `47def1b96f0fc362f6c98f18f8285bb0ef599a5b` |
| Open Packs | `open-kitty/open-packs` | `d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f` |

**Standing of the Orchestrator.** "It is not a 4.x commitment yet" (the
Operator, 20 December, **[Relayed]**). The Architect's disposition of 21
December, in the dispatcher's summary (**[Relayed]**, not a quotation; [as relayed](./commission.md#the-architects-dispositions-of-21-december-as-relayed)):
"Orchestrator guide: Saving Grace corrects it in closeout
(experimental/unqualified; the acceptance refusal recorded; review
independence not weakened). Its future role belongs to your assessment."
Saving Grace has since made that correction
([below](#the-documentation-discrepancy)). This page leaves the
Orchestrator's future role to [the comparison](./comparison.md).

**Where the detail is.** File-by-file tables, the full trace and the
commands run are in the [evidence record](./evidence/orchestration.md).

## Who coordinates what today

```mermaid
flowchart TB
  P["The person who decides<br/>(Operator / Architect)"]
  D["Dispatcher session"]
  U1["Session per undertaking<br/>(Mission or Op)"]
  U2["Session per undertaking"]
  G1["Delegates<br/>(profile-loaded subagents)"]
  L["Lander session<br/>(one per repository)"]
  GH[("GitHub: issues, pull requests<br/>the only durable shared record")]
  CR[("Core's record per Mission<br/>status log, lanes")]
  O["Orchestrator 0.1.3<br/>drives one Mission's work packages"]
  AG["Harness agents<br/>(launched by the Orchestrator)"]

  P -- "commissions, steers, consents" --> D
  D -- "creates session, relays steers" --> U1
  D -- "creates session, relays steers" --> U2
  U1 -- "delegates; report returns as evidence" --> G1
  U1 -- "opens pull request" --> GH
  U2 -- "records Mission moves" --> CR
  L -- "rebases, reviews, hands off" --> GH
  P -- "merges" --> GH
  U1 -. "reports" .-> D
  D -. "relays for decision" .-> P
  O -- "eight orchestrator-api verbs" --> CR
  O -- "launches, reads exit code" --> AG
```

*Arrows show who acts on whom or writes where, as recorded in Operation
Living Blueprint, the Open Packs coordination procedures and this
session's own arrangement. Dotted arrows are reports and relays.
Observational evidence, not prescribed architecture (scoping answer 3,
**[Relayed]**).* The Orchestrator sits beside the agent arrangement, not
inside it: it knows one repository and one Mission. No software spans
undertakings.

## 1. Coordination needs, stated without technology

Read against ADR-0009. Capability rows cited as UCap-nn are those of the
[capability view](../../architecture/domain/capabilities-and-realisations.md)
(draft, Candidate). Rows S0, E5, E7, R6 and R7 are on
[needs and definition semantics](./needs-and-definition-semantics.md).

### Summary

| Distinction | Evidence the need is real | Met today by | What a deterministic realisation would have to guarantee that an agent with guidance does not |
|---|---|---|---|
| 1.1 Operational execution | Every journey; Clockwork's traces 3–4; the Orchestrator's loop; this session | Mostly an agent with Core's skill `spec-kitty-implement-review`; the Orchestrator for software-development work packages only; Core launches no performer | Declared latitude equals granted latitude; performer recorded distinct from coordinator; endings that obey the five rules (a timeout is an observation, not a closure by age); repeatability |
| 1.2 Several performers and undertakings | Living Blueprint §3 and §6; False Dawn §7.1–7.4; Open Packs `cloud-session-dispatch` | A dispatcher agent with procedures, the Operator as relay, GitHub as the only durable record | A durable, shared, queryable record of allocations and claims that outlives a session; collision detection before the collision; a channel with known delivery to a named addressee, apart from decisions that need the Operator |
| 1.3 Delegated fulfilment, recursive composition | Clockwork scenario 5; this session (Operator → dispatcher → lead → delegate) | Actors holding links in their own context | A link from delegating work to delegated pursuit; outcome returns as evidence, never as an automatic state change; bounds on depth and cycles; delegated authority no wider than the delegator's |
| 1.4 Scheduling, dispatch, dependencies | Core's in-lock guard and its bypass (#8382); the Orchestrator's scheduler; Living Blueprint's sequencing row | Software within a Mission; an agent with guidance across Missions; nothing records cross-undertaking dependencies | Within a Mission it exists (Core's); across undertakings, dependencies established, changed and discharged explicitly, never by age, with authority to start held by whoever coordinates |
| 1.5 Agent-mediated, native capabilities | Practised and already distilled in Open Packs and in two of Core's shipped skills | Agents with harness tools and procedures | Not a deterministic need in itself; see the observation below |
| 1.6 Deterministic opportunities | Listed in 1.6 | Mostly existing settings or Core checks | None proposed for building |

The "what a deterministic realisation would have to guarantee" column is
**[Interpretation]** throughout.

### 1.1 Operational execution

**Need.** Carry out an attempt at a Work Package: put the work, its context
and guidance before a performer; bound what the performer may do; observe
the attempt end (finish, fail, time out, be interrupted); keep its
Contribution; say truthfully who performed it and under what latitude
(UCap-06, UCap-24, UCap-27, UCap-28).

**Met today by.** Mostly an agent in a harness, guided by Core's own shipped
skill `spec-kitty-implement-review` (1,052 lines; at RC9 under
`src/charter/offering/skills/`, on B1 under
`src/specify_cli/assets/skills/`), which dispatches implementers and
reviewers per Work Package with
`spec-kitty agent action implement|review --agent <tool> --profile <profile>`.
In software: the Orchestrator, for software-development work packages only.
Core itself launches no performer (Clockwork, re-checked there at three
states). **[Observed]**

**What software would add.** Repeatability, which the Orchestrator has. It
fails the other three guarantees in the table (section 2).
*Counterpoint* from the record: the agentic realisation is not better by
default. False Dawn records sessions satisfying "read the charter" with
`wc -l` (report §1.3). Guidance encodes a guarantee; whether it is honoured
is not repeatable.

### 1.2 Coordination of several performers and undertakings

**Need.** Know who is doing what, where, towards which Objective; prevent
collisions on the same material; reintegrate fragmented work; route steers
and reports between performers and the person who decides; survive the
coordinator's loss of context (UCap-02, 05, 10, 12, 13, 25, 28).

**Evidence.**

- [Living Blueprint](../operation-living-blueprint-2026-12/README.md) §3: a
  Root Dispatcher, a Lander per repository, a session per undertaking,
  coordinating through session tools and the Operator; "No events are used."
  §6: the Operator is "the single point of relay and of consent"; "no
  durable coordination record beyond pull requests, issues and session
  transcripts".
- [False Dawn](../operation-false-dawn-2026-12/README.md) §7.1–7.4:
  objectives fragmented across sessions with the dispatcher "the only
  integration point"; crossed messages; unverified "ready" claims passed
  on; mechanism M1, "objective-to-unblock translation at the coordination
  layer", ranked strongest.
- Open Packs
  [`cloud-session-dispatch`](https://github.com/open-kitty/open-packs/blob/d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f/packs/internal/procedures/cloud-session-dispatch.procedure.yaml):
  at most three runners with open pull requests per repository; "never put
  two runners on the same file family at once"; a fleet record kept "from
  actual runner reports". This is coordination knowledge already distilled
  (ADR-0009 step 6).
- Recorded use ([evidence](./evidence/recorded-use.md), §5.2): no Op
  completion names a `mission_id` or `wp_id`; Op-to-Mission linkage is 0 in
  all six repositories. Open and forgotten work exists: 59 open Missions and
  an Op open five weeks (row E5; who notices is unresolved).

**Met today by.** An agent with procedures, the Operator as relay, GitHub as
the only durable shared record. Core's `delivery_profile.unavailable` lists
`leases`, `watch` and `cross_clone_provenance` (Clockwork, execution traces).

**What software must not take over.** Decomposition and the reintegration of
objectives, which False Dawn shows fail by judgement, not by bookkeeping.
**[Interpretation]** No measurement shows the record is the binding
constraint; Living Blueprint §8: "No coordination capability was measured."

### 1.3 Delegated fulfilment and recursive composition

**Need.** A Work Package may be fulfilled through a further pursuit whose
outcome returns as evidence, not fulfilment; that pursuit is a separate
Undertaking only where one is separately established "with its own
identity, objective and applicable authority"; recursion is possible, not
imposed (the Operator's [answer 2 of 20 December](../../context/architect-answers-2026-12-20-clockwork.md#the-operators-message-on-the-research), **[Relayed]**;
[Work Packages and execution](../../architecture/domain/work-packages-and-execution.md),
draft; I-07 in [guarantees](../../architecture/domain/guarantees.md#semantic-invariants-i-01-to-i-08):
capability is not authority to delegate). Row E7.

**Met today by.** Actors holding links in their own context (session ids,
hand-back reports). No software in Core or the Orchestrator represents a
delegation link (Clockwork section 5: "A search … found no mechanism; not
exhaustive"; not re-searched).

**[Interpretation]** No recorded failure would have been prevented by a link
record; the need for software here is not shown. Kestra's two separate
recursion guards are the reference for bounding depth and cycles (section 4).

### 1.4 Scheduling, dispatch and dependency management

**Need.** Decide which work may start now and which must wait; start it
within capacity; hold a dependency until it is discharged (UCap-14); within
a Mission, refuse a start whose dependencies are unmet. Scheduling matters
"insofar as [it illuminates] responsibility allocation" ([scoping answer 1](../../context/architect-answers-2026-12-20-clockwork.md#the-scoping-answers),
**[Relayed]**).

**Evidence.**

- Within a Mission, Core holds a dependency graph and an in-lock guard;
  `list-ready` is labelled "Pre-flight UX only … The authoritative
  dependency gate is `GuardContext.dependency_ready`". The guard is
  bypassable through `planned → blocked → in_progress` (Clockwork,
  reproduced there; filed as open-kitty/spec-kitty#8382, **[Relayed]**, the
  issue not read).
- The Orchestrator trusts `list-ready` order, bounds concurrency with a
  semaphore (default 4), adopts orphans in `claimed`, `in_progress` and
  `for_review`, and declares deadlock after three empty polls. **[Observed]**
- Across Missions: Living Blueprint's row "Dependency and sequencing
  management … The Dispatcher's own judgement, and landing queues in each
  Lander. Relayed; no record shows it."
- Time-based activation exists in the harness (scheduled tasks), not in
  Core or the Orchestrator.
- Taking work on (row R7): of 5,585 claim-then-start pairs the median gap is
  about zero seconds and none exceeds an hour. The need for a visible claim
  is real; a separate state for it is not shown. Silence and takeover (row
  R6, the five Decided rules): no takeover in any record; 46 work packages
  sit in `claimed` or `in_progress` in Missions nobody ended.

**[Interpretation]** Within a Mission the deterministic realisation exists
and belongs with transition legality (Core's, Decided by Keystone D8, see
[operational coordination](../../architecture/domain/operational-coordination.md#definition-driven-execution)).
Across undertakings, a clock is the least of it.

### 1.5 Agent-mediated coordination using native capabilities

**Need.** Let an agent coordinate with the tools its harness already has
(spawn a session or subagent, message it, read its state, hand back,
schedule a wake-up), guided by authored procedures, with no coordination
service. This is not "native" in the harness-adaptation sense of UCap-29.

**Already practised and distilled** (Open Packs at `d62f6a7`, **[Observed]**):

| Artefact (pack) | Coordination it carries |
|---|---|
| `internal/procedures/cloud-session-dispatch` | dispatching runners, capacity, collisions, relaying steers, replacing blocked sessions, the fleet record |
| `internal/procedures/semi-auto-delivery` | runner-side standing orders; "pause-and-escalate" on decision classes owned by the Operator |
| `internal/procedures/issue-to-mission-delivery`, `mission-wrap-up-sequence` | one Mission from issue to a pull request the Operator merges |
| `internal/procedures/landing-contributor-prs` | the Lander's role |
| `foundation/procedures/adversarial-squad-deployment` | parallel, profile-loaded delegates; synthesis; checking claims first-hand |
| `foundation/procedures/commission-by-reference` | delegate the undertaking, not the operating manual |
| `foundation/procedures/op-or-mission-lifecycle`, `rehydrate-an-undertaking` | choosing the unit; resuming from records after context loss |
| `foundation/tactics/model-task-routing` | matching model strength to judgement weight (advisory) |
| `internal/directives/cloud-session-orchestration` | integrity rules for parallel runners |

Core also ships agent-mediated counterparts of the Orchestrator:
`spec-kitty-implement-review` (one Mission's work-package loop) and
`spec-kitty-program-orchestrate` (several repositories and Missions,
"background sub-agents" and "a pulse-heartbeat safety net"), at RC9 and on
B1. **[Observed]**

Recorded use bears on the unit, not on coordination software: 749 requested
Ops, against which work is often recorded under no executable definition
(row S0); in December to the 21st there were 126 requested Ops against 12
Missions created. Of Core's 4,045 Op invocations, 3,543 are automatic
per-step records written during Missions, closed within 5 seconds, with no
artefact or commit link: they are not requested work
([evidence](./evidence/recorded-use.md), §5.2).

**The guidance realisation keeps two guarantees that the software
realisation of the same loop breaks.** **[Observed]**

| Guarantee | Core's skill `spec-kitty-implement-review` (RC9) | The Orchestrator 0.1.3 |
|---|---|---|
| No elevated latitude without the Operator | "Never add a flag that turns the sandbox or approvals off (a "yolo", "force", "allow all", "bypass" or full-access mode) … Elevated dispatch is the operator's decision alone" ([SKILL.md](https://github.com/open-kitty/spec-kitty/blob/5876f31f3ab1673f5182929af76f9cb31aa7e864/src/charter/offering/skills/spec-kitty-implement-review/SKILL.md), "Every dispatch keeps the harness's sandbox and approvals on") | Launches with `--dangerously-skip-permissions` ([`agents/claude.py`](https://github.com/open-kitty/spec-kitty-orchestrator/blob/55df93b12bb8afea93ad1729681b8646685915eb/src/spec_kitty_orchestrator/agents/claude.py)), `--full-auto` (`agents/codex.py`) and `--yolo` (gemini, qwen, kilocode, copilot, letta) by default |
| Each performer recorded under its own identity | Records each performer with `--agent <tool> --profile <profile>` | Records one actor for both roles; RC9 and B1 refuse to accept the result (section 2) |

**[Interpretation]** A counterexample to "deterministic is safer": here the
software froze an earlier, looser practice and the guidance moved on. It
does not show guidance is generally more reliable (False Dawn shows
otherwise); it shows the software was not maintained against current
guarantees. **Limit:** this rests on one skill's text, not on observed runs
of that skill.

### 1.6 Opportunities for deterministic implementation

Ordered by how well understood and repeatable the operation is (ADR-0009
step 7). None is proposed for building. **[Interpretation]** except where
the evidence column says otherwise.

| Operation | Evidence | Realisation already available |
|---|---|---|
| Do not land before the checks the landing relies on finish | Living Blueprint §5: a pull request merged with `docs-build` queued broke `main` | A repository setting (required check); no new software |
| Refuse to land work without an independent review of record | Core `consolidation/preflight.py::_independent_reviewer_confirmed`; refusal reproduced (section 2) | **Already deterministic in Core** at accept and consolidate. It compares recorded identities; it cannot tell whether a review took place |
| Declared performer latitude equals actual latitude | The Orchestrator declares `dangerous_flags=[]` and launches flags Core bans | Derive the declaration from the argument list, or let Core receive it; matters only if a driver is retained |
| Dependency guard on every entry into implementation | #8382 path through `blocked` | Core's guard, extended to that edge |
| Collision check between concurrent runners | `cloud-session-dispatch`, repeated per dispatch | A dispatcher's reading of open pull requests; mechanical in part, "file family" is judgement |
| Read status back from source before relaying it | Living Blueprint §4: a stale "Accepted" caught | A query, not a service |
| Keep authorisation, execution and authenticated identity apart in the record | Living Blueprint §6, direction 3 | Record discipline |
| Decomposition, sequencing, independence judgements, commissioning | Living Blueprint §7; False Dawn M1 | None; judgement stays with an actor |

In general, software gives repeatability, no bypass by forgetfulness,
survival across context loss, and a check a third party can rely on; an
agent with guidance gives judgement under novelty and cheap revision. The
Orchestrator shows a property software does not give by itself: staying
true to current guarantees. **[Interpretation]**

## 2. The Orchestrator as it is (`55df93b`, 0.1.3)

### Correction of 21 December 2026

An earlier version of this page, already pushed on the pull request's
branch, was wrong on two points. The corrected statements are in place
below; the [evidence record](./evidence/orchestration.md) keeps the
original wording.

**1. Why acceptance refuses.** *The page said* that Core reads the approver
from the move into `approved`, that the Orchestrator never makes that move,
and that this, together with the single recorded actor, causes
`REVIEW_NOT_INDEPENDENT`. It also said that `in_review → done` does not
count as an approval. *What is true:* the single recorded identity is the
cause. Going straight from `in_review` to `done` is not a cause: Core
counts that move as an approval. The refusal itself is unchanged.

How it was established:

- **[Read]** The delegate had read
  `_independent_reviewer_confirmed` but not the helper beneath it.
  [`_enters_lane`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/consolidation/preflight.py) says: "an
  unforced ``in_review -> done`` also enters ``approved``". The file is
  byte-identical at RC9 and B1. The research lead read it at both.
- **[Run]** Controls that issue Core's own commands on the same test
  project, without the Orchestrator, changing the identities and the final
  move:

| Implementer and reviewer identity | Final move | Run on | Refused for independence? |
|---|---|---|---|
| One | `in_review → done` | RC9 and B1 (the Orchestrator itself); B1 (control, by the lead) | **Yes** |
| One | `in_review → approved` | B1 | **Yes** |
| Distinct | `in_review → approved` | RC9 and B1 | No |
| Distinct | `in_review → done` | RC9 and B1; repeated on B1 by the lead | **No** |

The scripts and transcripts are kept as [probe files](./probes/orchestrator/).

**The same wrong cause is in Core's merged documentation**, in four places
([listed below](#the-documentation-discrepancy)). Core's guide names the
same versions and commit as this research's probe, so these texts may rest
on the earlier report; whether they do was not established. They are not independent
confirmation. The lead has sent the correction to the dispatcher.

**2. Recovery on restart.** *The page said* that on restart the
Orchestrator force-moves its own `in_review` work packages back to
`for_review`. *What is true:* its code intends that, and it does not happen
against RC9 or B1. The code acts only where the host's `last_actor` equals
its own actor, and Core's `mission-state` returned `last_actor: null`.
**[Run]** on both: with a work package left in `in_review` under the
Orchestrator's own actor, a new run stops with "Orchestration stalled …
Stuck WPs: WP01(lane=in_review)". **[Read]** In Core's Python
source at both revisions, the only mention of `last_actor` is the line that
reads it from the status snapshot; nothing writes it. (Two documents shipped
with Core's skills, the machine-interface operator skill and its contract
reference, also mention the field and show it with values.) The Orchestrator's own test of this
recovery passes because its stand-in host supplies the field.

### What was run, and what was only read

| Step | Result | Label |
|---|---|---|
| Unit and conformance suite, `pytest -m "not e2e"` | **139 passed**, 14 deselected | [Run] |
| Deterministic end-to-end suite (fake `claude`, `codex`, `opencode` binaries; the real RC9 host in throwaway repositories) | **9 passed, 1 failed**, 5 min 50 s. The failure, `tests/e2e/test_contract_smoke.py::test_host_client_contract_version_works_against_real_spec_kitty`, asserts `api_version == "1.3.0"`; RC9 answers `"1.40.0"`. The happy paths, reject-and-rework, blocked implementation and `status`/`resume`/`abort` pass: **the Orchestrator drives a one-work-package software-development Mission to `done` on RC9** | [Run] |
| Landing probe: in a copy of a finished project (implementer `claude-code`, reviewer `codex`, both fakes), `spec-kitty accept --mission 099-orchestrator-e2e --lenient --json` | Refuses with **`REVIEW_NOT_INDEPENDENT`**: "WP01 was approved without a confirmable independent review (the implementer of record and the approving actor are the same identity, or one of them is not recorded) … No attestation lifts this." The research lead re-ran the probe on the scratch project and got the same code and message; that transcript and the Mission's status log are kept as [probe files](./probes/orchestrator/) | [Run], twice |
| Status log of those runs | Every transition carries actor `{role, tool: "spec-kitty-orchestrator", profile: null, model: null}`; `policy_metadata.agent_family` is `"claude"` and `dangerous_flags` is `[]` on every event, including the run where `codex` implemented | [Run] |
| Real-agent end-to-end tests | Not run (no credentials; out of scope). The autonomy flags were seen in source and unit tests, not on a real launch | — |
| The end-to-end suite, the landing probe and the controls on B1 | See [section 6](#6-results-on-the-merged-baseline-b1) | [Run] |
| Anything against pre-remediation `main`, or the Saving Grace branch before the merge | Not run; read only | [Observed] |

### Size and shape **[Observed]**

`src/`: 29 files, **4,125 lines**; `tests/`: 18 Python files, 2,927 lines,
14 JSON fixtures. Dependencies `filelock`, `typer`, `rich`, `pydantic`. One
workflow (`release.yml`); no test workflow. Its
[`SECURITY-POSITION.md`](https://github.com/open-kitty/spec-kitty-orchestrator/blob/55df93b12bb8afea93ad1729681b8646685915eb/SECURITY-POSITION.md)
(dated 2026-02-18) says autonomous orchestration was "externalized behind a
host CLI contract": the repository is already the product of an extraction.

By the delegate's approximate split **[Interpretation]**, about a third is
generic machinery (launching eleven harnesses, process supervision,
retry and fallback, concurrency, run lock) and two thirds is the
software-development flow and Core's contract (the loop in `loop.py`, 954
lines; lane git work; the Core client). The split by file is in the
[evidence record](./evidence/orchestration.md#21-size-and-shape).

### One run, traced

In short (the full trace is in the evidence record): **[Observed]** unless
marked.

1. Poll `list-ready` and `mission-state` every 2 s; take ready work packages
   in Core's order, then orphans; never re-drive one that failed in this
   process.
2. `start-implementation` (Core allocates the lane and checks ancestry).
3. Launch the implementer with the work package's prompt file and nothing
   else (no charter context, profile or action context), timeout 3,600 s.
4. On exit 0, `git add -A` and commit in the lane; `transition --to for_review`.
5. `start-review`; launch the reviewer with **the same prompt text**; only
   the tool allowance differs (still with `--dangerously-skip-permissions`).
6. Decide the verdict from the exit code. A clean exit is an approval: Core
   records `in_review → done` with
   `review_result_json {"reviewer": <agent id>, "verdict": "approved", …}`.
   **Any non-zero exit of the reviewer, including an authentication failure,
   rate limit or timeout, is recorded as `changes_requested`.** The verdict
   is wrong in both directions. Rework path **[Run]**.
7. Rework up to `max_retries` (2), then `transition --to blocked`.
8. Every transition is recorded in Core under one actor and a constant policy.
9. Finish when every work package is in `{done, canceled, blocked}` (Core's
   terminal set is `{done, canceled}`). It prints "Run: `spec-kitty merge
   --mission …`", a command absent at every Core revision read, B1 included. It never
   calls `accept-mission`; its `merge_mission` calls a verb absent at all
   of them (renamed `consolidate-mission`) and is dead code.
10. One Orchestrator per repository (a lock). On restart it is meant to
    force-move its own `in_review` work packages back to `for_review`; against
    RC9 and B1 it does not, and the run stalls **[Run]**
    ([corrected](#correction-of-21-december-2026)). `abort` stops nothing.
    Timeouts end an attempt by age.

### What it assumes

- **About Core:** the lane names; the edge `in_review → done`; that one
  actor may stand for both roles; that `mission-state` reports a
  `last_actor`. Core accepts the caller's word on who reviewed at transition
  time. Its landing check does not use that word: it compares the actor
  recorded on the approving move with the actors recorded as implementers
  ([`_independent_reviewer_confirmed`](https://github.com/open-kitty/spec-kitty/blob/5876f31f3ab1673f5182929af76f9cb31aa7e864/src/specify_cli/consolidation/preflight.py)).
  An unforced `in_review → done` counts as the approving move. The
  Orchestrator records `spec-kitty-orchestrator`, with no profile or model,
  on every move, so the two cannot be told apart. **That is why acceptance
  refuses.** **[Read]**, refusal and controls **[Run]**.
  ([Corrected](#correction-of-21-december-2026).)
- **About the Mission:** one prompt file per work package; code as output (a
  work package with no commit fails as "implementation produced no
  committable changes"); review as a pass/fail gate. A research or
  documentation work package whose output is not a commit would be refused.
  **[Interpretation from code]**

### Its tests

- The 139 unit and conformance tests assert, among other things, that the
  autonomy flags *are* on the command line (`tests/test_agent_invokers.py`):
  the suite preserves the integrity finding as intended behaviour. **[Observed]**
- The one failing end-to-end test hard-asserts host contract 1.3.0; it fails
  on RC9 and on B1, which serves 2.0.0 **[Run]**.
- The deterministic end-to-end suite is real capital: it seeds a minimal
  project, drives the real host through claim, review, rework and block, and
  reads Core's status log. It is the cheapest existing behavioural check of
  the `orchestrator-api` work-package lifecycle from outside Core. It does
  not test landing; had it, it would have found the refusal.
  **[Interpretation]**

### Coupling to Core's interface, across revisions

The whole interface it uses: eight `orchestrator-api` verbs
(`contract-version`, `mission-state`, `list-ready`, `resolve-workspace`,
`start-implementation`, `start-review`, `transition`, `append-history`),
policy JSON on mutations, `SPECIFY_REPO_ROOT`, and a contract floor of 1.3.0
with no ceiling. It never sends `--provider-version`. **[Observed]**

| | RC9 `5876f31f` | Pre-remediation `main` `eacde182` | Saving Grace branch `47def1b9` (historical) | **B1, merged** `e7ad884e` |
|---|---|---|---|---|
| `CONTRACT_VERSION` | 1.40.0 | 2.0.0 | 2.0.0; also withdraws `answer-decision` | 2.0.0; also withdraws `answer-decision` |
| `orchestrator_api/` lines | 6,491 | 6,495 | 6,216 | 6,230 |
| Verbs | 27 | 27 | 26 | 26 |
| `wp_lifecycle.py` (the five write and workspace verbs the loop uses) | — | identical to RC9 | identical to RC9 | identical to RC9 |
| `BANNED_FLAGS`, policy validation | present | unchanged | unchanged | unchanged |
| Orchestrator handshake (floor 1.3.0) | passes **[Run]** | passes **[Observed]** | passes **[Observed]** | passes, silently **[Run]** |
| Docs call it "the supported automation model" | yes | yes | yes | **no** |

*The `47def1b9` column records what was read before the merge. It is kept
for traceability and describes no current state.*

**[Interpretation]** The coupling is narrow (eight verbs) and stable at the
verb level, but semantically deep: lane names, edge choices, the
review-result shape and the actor model. A definition-driven lifecycle (D8)
would break the loop at the semantic level even if every verb survived. The
major bump to 2.0.0 passes silently, which is the wrong failure mode for a
client.

### The documentation discrepancy

**Corrected in Core by Saving Grace, except for the stated cause.** At RC9,
at pre-remediation `main` and on the branch at `47def1b9`, Core's guide
[`run-external-orchestrator.md`](https://github.com/open-kitty/spec-kitty/blob/5876f31f3ab1673f5182929af76f9cb31aa7e864/docs/guides/how-to/collaboration/run-external-orchestrator.md)
said "This is the supported automation model" (`doc_status: active`), while
the released instrument refuses to accept what the Orchestrator produces.
**[Observed]**, refusal **[Run]**.

On B1 that sentence is gone.
[The guide](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/docs/guides/how-to/collaboration/run-external-orchestrator.md)
now says **[Read]**:

> The external Orchestrator is **not a supported automation route for Spec
> Kitty 4.0.0**. No release of `spec-kitty-orchestrator` has been verified as
> compatible with this release, and the one checked cannot bring a Mission
> through acceptance.

It says of the independence requirement: "That requirement is not relaxed
for the external Orchestrator, and no attestation lifts it." It commits
instead to "the host contract, `spec-kitty orchestrator-api`", keeps the old
steps under "Historical workflow (unverified on 4.0.0)", and leaves the
Orchestrator's future role "to a later architectural assessment, not to the
4.0.0 release".

**What is still wrong there.** Four pages give the skipped `approved` move
as a cause of the refusal: that guide,
[`orchestrator-quickstart.md`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/docs/guides/tutorials/orchestrator-quickstart.md),
[`build-custom-orchestrator.md`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/docs/guides/how-to/collaboration/build-custom-orchestrator.md)
and [`multi-agent-orchestration.md`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/docs/architecture/multi-agent-orchestration.md).
The guide adds that a provider "must record a review approval (a move into
`approved`)". Acceptance does not require that move
([correction](#correction-of-21-december-2026)). The pages' conclusion stands:
experimental, unqualified, refused at acceptance. Separately,
`build-custom-orchestrator.md` still shows `merge-mission`, a verb no
revision read here registers.

### Candidate dispositions

The delegate's candidates, each with the argument against it. **None is
recommended here.** The research session's recommendation on the
Orchestrator is made on [the comparison](./comparison.md). The B1 results
changed the arguments, not the list.

| Candidate | What it would mean | Argument against |
|---|---|---|
| Retire | Stop providing it | Loses the only external, tested driver of the work-package lifecycle. Core's docs no longer promise it, so they are no longer an argument either way |
| Retain as is | Keep 0.1.3 as an unsupported driver | Ships a declaration Core records as true and is not; produces Missions RC9 and B1 refuse to accept; Core no longer documents it as a supported route |
| Adapt | Make declared policy true; record performer identity per role; a structured verdict from a reviewer prompt; make restart recovery work; accept and consolidate or stop honestly; cap the major version. For the acceptance refusal alone, separate identities per role are enough; going through `approved` is not needed ([corrected](#correction-of-21-december-2026)) | A distinct reviewer label alone would satisfy Core's check without making the review real. Every fix binds it tighter to Core's incumbent lane model, which D8 directs Core away from; re-implements in software what Core's skill carries as guidance; no owner commitment |
| Keep as a reference | Read for its boundary pattern (subprocess-only access, envelope parsing, no host imports, a boundary test) | A reference that is not run decays; Core now warns "Do not copy its review step"; its boundary was not honoured for git (it commits) |
| Replace | An agent with `spec-kitty-implement-review` as the realisation of the single-Mission loop | Guidance is not repeatable; False Dawn shows guidance consulted thinly; unattended runs are what the Orchestrator offered and an agent session does less reliably **[Hypothesis]** |

Separable parts (launcher table, process supervision, the Core client, the
loop, the end-to-end suite, Core's policy declaration) have their own
candidates in the [evidence record](./evidence/orchestration.md#26-candidate-dispositions-the-delegates-none-recommended-as-a-decision).
The one that recurs whichever way: extract the deterministic end-to-end
suite and fixtures into an interface qualification check; its fixtures pin
1.3.0 and the incumbent lanes and would need regenerating. Unedited, the
suite qualified B1's work-package interface in about twelve minutes, which
strengthens that candidate. **[Interpretation]**

## 3. Reconciliation with Clockwork

Against [implementation archaeology](../operation-clockwork-2026-12/implementation-archaeology.md#4-the-orchestrator-as-it-is)
and [execution traces](../operation-clockwork-2026-12/execution-traces.md).
Clockwork read the Orchestrator; this research also ran it.

| Clockwork finding | Here | Note |
|---|---|---|
| Declared policy (`dangerous_flags=[]`, `network_mode="none"`) differs from the autonomy flags at launch; Core checks only the declaration | **Confirmed** at source and at run time (the recorded `policy_metadata`, even for codex-performed work) | Extended: Core's own skill forbids the same flags. Held as an integrity finding against a non-committed component |
| Review passes on an exit code under one actor; Core cannot tell | **Confirmed**, and **changed**: a reviewer crash is recorded as `changes_requested`, so the verdict is wrong in both directions | — |
| Hypothesis: accept and consolidate would refuse an Orchestrator-driven Mission | **Changed from hypothesis to reproduced** on RC9 (`REVIEW_NOT_INDEPENDENT`), with different agents for implementation and review; re-run by the lead with the same result | The same on B1. Cause: one recorded identity for both roles. An earlier version also named the missing move into `approved`; that is wrong ([correction](#correction-of-21-december-2026)) |
| Core's docs call it "the supported automation model" | **Confirmed** at RC9, pre-remediation `main` and the branch at `47def1b9`; **no longer so on B1** | Corrected by Saving Grace, except for the stated cause |
| Handshake passes at all three; no major ceiling | **Confirmed**; RC9 and B1 **[Run]** | Passes silently against 2.0.0 |
| `wp_lifecycle.py` identical at three states | **Confirmed** by diff at `47def1b9` and on B1 (Clockwork read the branch at an earlier commit) | — |
| Never accepts or consolidates; dead `merge_mission`; prints a nonexistent `spec-kitty merge`; README names `.yaml`, code reads `.toml`; `abort` stops nothing | **Confirmed**; `abort` exercised **[Run]** | — |
| End-to-end tests assert host 1.3.0 | **Confirmed by running**: the only failing test | — |
| Limit: "No orchestration was driven" | **Lifted** for the deterministic suite on RC9 and B1 | Real agents still not driven |
| Treats `blocked` as terminal; Core's terminal set is `{done, canceled}` | Confirmed at source | — |
| Whether `in_review → done` counts as approval | **Settled: it does**, at accept, if unforced **[Read]**, **[Run]** | An earlier version said the opposite ([correction](#correction-of-21-december-2026)) |
| Higher-level coordination is carried by actors; "neither need nor sufficiency of software is shown" | Not re-measured; nothing contradicts it | Added: the same coordination is now distilled in Open Packs procedures (1.5) |
| Governance removal may stop the verbs without a supplied Mission Type | **Not borne out** on B1: the verbs work in an ungoverned project with no Mission Type supplied **[Run]** | `accept` does need a recorded definition ([section 6](#6-results-on-the-merged-baseline-b1)) |
| Comparison with Cloud Kitty is limited (different grain) | Agreed | Scoping answer 3: observational evidence |

## 4. Kestra, Garrison, Muster and Studio

Restated from Clockwork's [external systems](../operation-clockwork-2026-12/external-systems.md);
not re-researched. **No adoption is proposed.** Current standing of all
four, by the Architect's ruling of 20 December (first-hand to the landing
session; [source record](../../context/architect-rulings-2026-12-20-outstanding-decisions.md#109--external-systems)):
"Accept architectural reference as the current standing of all four
systems. … No officially supported integration is established." The
ruling preserves Muster's behavioural research separately from its Spec
Kitty adapter, and Studio's potential as an independent presentation
consumer.

The three relationships kept apart
([candidate relationships](../operation-clockwork-2026-12/candidate-relationships.md#the-three-relationships-as-read-here)):
**architectural reference** (read; nothing depends on it);
**contractual interoperability** (two independent things meet through a
published contract, which requires a contract of ours that is one);
**officially supported integration** (none).

| System | Clockwork's finding, in short | Relationship now | Bears on |
|---|---|---|---|
| Kestra | YAML-flow orchestrator; two separate recursion guards; a durable wait for a person; plumbing declared inside its flows, so taking plumbing without semantics "is not cleanly achievable"; as our coordination's realisation, our lifecycle would "exist twice" | Architectural reference | 1.3 (recursion guards), 1.4 (triggers, retries, waits), 1.6 (what an engine's conveniences cost against the five rules) |
| Garrison | One person's agent-subprocess orchestrator; outbox-and-listen activation, capacity, scoped environments, a sealed tool surface; completion is the performer's own statement | Architectural reference | 1.1 (sealed tool surface against the Orchestrator's open flags; completion by self-report is the same flaw as exit-code review), 1.2, 1.4 |
| Muster, Spec Kitty adapter | Validates agent profiles against a schema pinned by commit and digest, differing from RC9's | Architectural reference "for now"; contractual interoperability only if the profile schema is offered as a contract (open) | 1.5 (profiles are how agent-mediated coordination casts performers) |
| Muster, behavioural research | How a checking tool guards against its own false assurance: controls that must fail, markers on replayed results, a register of its own gaps | Architectural reference | 1.6 and 1.1 (a deterministic check must not become false assurance, as the Orchestrator's flag-asserting tests did) |
| Studio | Web components for Mission screens; pins a status contract not on Core's `main`, with lanes and phases as closed lists | Architectural reference "for now"; prospective independent presentation consumer | 1.2 (progress observed by independent consumers); a closed lane list conflicts with D8's open vocabulary |

Clockwork's note is kept: Muster and Garrison share an origin, so "the
four are closer to two sources than to four".

## 5. What bears on the comparison of Options A and B

The delegate's reading, **[Interpretation]**, of D8 (Decided) and the
logical architecture. The comparison itself is on
[comparison.md](./comparison.md).

### What Core keeps, whichever option

- **Transition legality, including review independence at landing.**
  `_independent_reviewer_confirmed` is the one guarantee in this area that is
  deterministic, current and shown effective: it refused the Orchestrator's
  Mission on RC9 and on B1, where its code is byte-identical. It compares
  recorded identities; it does not establish that a review took place. Under A it is retained; under B it must be re-provided against
  definition-declared roles, not hard-coded lane names. Enforcement is
  partial in the other direction too: recorded use has 216 approvals (4.7%)
  by the same identity string as the implementer and 20 self-approval
  records ([needs and definition semantics](./needs-and-definition-semantics.md),
  section 7).
- The in-lock dependency guard on every edge into implementation (#8382).
- Claim and exclusivity; takeover by attributed decision; no closure by age.
- A programmatic surface for external drivers and agents that versions
  honestly. On B1, Core's `orchestrator_api/` is 6,230 lines and 26 verbs
  (RC9: 6,491 and 27); the only known external client uses eight. Whether other
  clients use the rest was not established. The interface's verb set is not
  a guarantee on this evidence ("not a 4.x commitment yet").
- Recording a performer's identity distinct from the coordinator's, and a
  declared latitude Core can at least label as unverified.

### What belongs outside Core, whichever option

- Launching and supervising performers, and bounding their latitude (the
  harness, or a driver).
- Coordination of several performers and undertakings across repositories:
  the fleet record, collision avoidance, relaying steers and reports,
  delegation links (1.2, 1.3).
- Any external driver like the Orchestrator. "No compulsory central runtime
  orchestrator is implied."

### What needs no software, on present evidence

- Decomposition, sequencing across undertakings, independence judgements,
  commissioning.
- Landing only after checks: a repository setting.
- The single-Mission implement-review loop, which already has a guidance
  realisation that respects Core's rules. That realisation keeps the two
  guarantees the software breaks (1.5). **Limit:** one skill's text, not
  observed runs.

### Where the options differ, and where they do not

Orchestration and coordination do **not** discriminate strongly between A
and B: what must be in Core is a few transition-level guarantees, and both
options must provide them. Where they do discriminate: (i) A inherits a
6-thousand-line interface whose semantics are lane-named; (ii) B must
re-provide the landing-independence guarantee, which A already has intact
after Saving Grace, and could recover the Orchestrator's end-to-end harness and fixtures as qualification assets;
(iii) neither is helped by retaining the Orchestrator's loop, which is the
incumbent methodology in code. **[Interpretation]**

The dispatcher, Lander and session-per-undertaking arrangement, and this
research session itself, already realise coordination of several
performers, delegated fulfilment two levels deep and agent-mediated
dispatch, with harness tools, Open Packs procedures and the Operator. They
also carry the recorded costs: relay through one person, no durable record
beyond GitHub and transcripts, continuity by summary, and the failures
False Dawn names. This is different work at a different grain from the
Orchestrator's, so it does not show the Orchestrator unneeded; and it was
not measured.

## 6. Results on the merged baseline (B1)

B1 is Core `main` at `e7ad884e`, after Saving Grace merged. The
Orchestrator is unchanged (`55df93b`) and its source was not edited. Runs
are the delegate's unless marked as the research lead's.

**In short.** Saving Grace neither broke nor repaired the Orchestrator. It
still drives a work package to `done`, and acceptance still refuses the
Mission.

### What was re-read **[Read]**

| Item | RC9 | B1 | Result |
|---|---|---|---|
| `CONTRACT_VERSION` | 1.40.0 | 2.0.0, with two ledger notes: `specify` loses `origin_binding`; the runtime decision-input mechanism is retired | Changed |
| `MIN_PROVIDER_VERSION`, `BANNED_FLAGS`, policy validation | 0.1.0; four flags | the same | Same |
| Verbs, from live `--help` **[Run]** | 27 | 26 | Changed |
| `answer-decision` and its five error codes | present | withdrawn: "No replacement is offered" | **Gone** |
| `next` | has `--answer`, `--decision-id` | both removed, with the `decision_required` kind and four fields | Changed |
| Option names of the other 25 verbs **[Run]** | — | identical | Same |
| `accept-mission` and `check-prerequisites` failures | — | may add `definition_error_code` | Changed, additive |
| `wp_lifecycle.py`; `experimental.py` | — | byte-identical | Same |
| Independence and role code: `consolidation/preflight.py`, `consolidation/wp_evidence.py`, `status/review_roles.py`, `status/actor.py`, `status/review_result_parse.py` | — | byte-identical | Same |
| `status/wp_state.py`, including the `blocked → in_progress` edge of #8382 | unguarded | byte-identical | Same |
| `status/models.py`, read side | coerces | refuses non-string and float ids; nothing the Orchestrator writes | Changed |
| `mission-state`'s `last_actor` **[Run]** | null | null | Same ([effect](#correction-of-21-december-2026)) |
| `spec-kitty-implement-review`: the no-elevation rule | present | present, in a new location | Same rule |
| Core's contract test `test_orchestrator_api.py` | — | drops `answer-decision`; follows the moved skill | Changed to match |

### Contract check

All eight verbs the Orchestrator uses exist on B1 with the same option
names. No verb, option or field that was withdrawn is one it uses. The
Orchestrator's own client parsed B1's live answers to `contract-version`,
`mission-state`, `list-ready` and `resolve-workspace`; the end-to-end suite
exercises the verbs that change state. **[Run]**

Its version check passes silently against 2.0.0: a floor with no ceiling
gives no signal for a major change. That did no harm here, because nothing
removed was in use. **[Run]**

### End-to-end suite

**9 of 10 deterministic tests pass; 1 fails.** The failure asserts
`'2.0.0' == '1.3.0'`; the same test fails on RC9. The suite was run in two
parts, because the first reached a time limit after nine tests. **[Run]**

**The path reaches `done` with or without a recorded Mission Type
definition. [Run]** B1 bundles no Mission Type, so the setup was expected to
fail. It does not: the harness writes the Mission's files directly and calls
`finalize-tasks`. It never calls `agent mission create`, where Core requires
a supplied definition. Creating a Mission the ordinary way was not tested
here. With the Open Packs `software-dev` definition recorded first
(`spec-kitty mission-type record`), the run ends the same way.

**[Interpretation]** On this path the recorded definition does not drive the
work-package lifecycle. That bears on definition-driven execution more than
on the Orchestrator.

### Acceptance probe

`spec-kitty accept --lenient` refuses with `REVIEW_NOT_INDEPENDENT` after
every Orchestrator run on B1: with no recorded definition, with one recorded
afterwards, and with one recorded first. **[Run]** The recorded policy still
says `dangerous_flags: []` and `agent_family: "claude"`, also where `codex`
implemented. **[Run]**

The controls that isolate the cause are
[in section 2](#correction-of-21-december-2026). Two things they add:

- With distinct identities and no recorded definition, B1 passes the
  independence check and then refuses with `MISSION_DEFINITION_NOT_FOUND`.
  **[Run]**, by the lead.
- With distinct identities, a recorded definition, and the test project's
  acceptance matrix and metadata filled in, B1 recorded the acceptance after
  a direct `in_review → done`. The command then exited 1 on a further gap in
  the test project (no `mission_id`). **[Run]** So the direct move does not
  prevent acceptance, but no complete landing was achieved.

## Limits

- Real-agent end-to-end tests were not run; the fake agents exercise the
  contract, not agent behaviour.
- The detached-worktree fallback and the
  timeout-kill path were not traced beyond Clockwork's reading.
- open-kitty/spec-kitty#8382 and the Orchestrator's own issues were not read.
- Every accept probe used `--lenient` on a one-work-package test project; a
  fully conforming Mission was not built and no complete landing was reached.
- `consolidate` was only dry-run, on the control with distinct identities.
  Its independence check is the same function, read and not triggered.
- The verb comparison covers option names, not types, defaults or help text.
- The stalled restart was run with a work package placed in `in_review` by
  script, not by killing a live run.
- An earlier version of this page gave a wrong cause because a helper
  function was not read. The controls were run only after publication. Other
  statements marked [Observed] or [Read] rest on reading alone.
- Wayfinder pages on logical architecture and open decisions, and several
  research records, were read in part, by search.
- Counts of Core test files are by file name.
- Statements about the Saving Grace branch at `47def1b9` are historical. B1
  is the baseline, and is not the last revision before 4.0.0.

## Bias check

From the source record:

- *Recency:* the `REVIEW_NOT_INDEPENDENT` reproduction is one fresh, vivid
  result about one non-committed tool; it is not evidence about Core's
  quality (the refusal is Core working).
- *Confirmation:* Clockwork was read first; the two "changed" rows are where
  the delegate could disagree and did. The wrong cause was Clockwork's
  hypothesis, taken over with the refusal that seemed to confirm it.
- *Status quo and sunk cost:* the Orchestrator's 4 thousand lines and Core's
  6-thousand-line interface are spent cost; the end-to-end harness is the
  part with prospective value.
- *Novelty:* the guidance realisation's apparent superiority rests on one
  skill text, not on observed runs.
- A retire-leaning reading is pushed by the integrity findings; the counter
  is that a ten-test end-to-end suite against the live host is rare capital.

## Sources

- [Evidence record: orchestration and coordination](./evidence/orchestration.md) (written before the correction; its account of the cause and of restart recovery is superseded here)
- [Probe files](./probes/orchestrator/): the landing probe, the controls and the restart probe
- [Evidence record: recorded use](./evidence/recorded-use.md), §5.2
- [Needs and definition semantics](./needs-and-definition-semantics.md), rows S0, E5, E7, R6, R7 and section 7
- [The commission and the dispositions of 21 December](./commission.md), as relayed
- [ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md) (Accepted)
- [Operational coordination](../../architecture/domain/operational-coordination.md) (draft; D8 Decided within it)
- [Operation Clockwork: implementation archaeology](../operation-clockwork-2026-12/implementation-archaeology.md), [execution traces](../operation-clockwork-2026-12/execution-traces.md), [external systems](../operation-clockwork-2026-12/external-systems.md), [candidate relationships](../operation-clockwork-2026-12/candidate-relationships.md)
- [Rulings of 20 December 2026](../../context/architect-rulings-2026-12-20-outstanding-decisions.md)
- Orchestrator at [`55df93b`](https://github.com/open-kitty/spec-kitty-orchestrator/tree/55df93b12bb8afea93ad1729681b8646685915eb) (evidence)
- Core at [RC9 `5876f31f`](https://github.com/open-kitty/spec-kitty/tree/5876f31f3ab1673f5182929af76f9cb31aa7e864), [`main` `eacde182`](https://github.com/open-kitty/spec-kitty/tree/eacde182c899cac434fd64e08293af5fe5b30e51), [the merged baseline B1 `e7ad884e`](https://github.com/open-kitty/spec-kitty/tree/e7ad884e81fc68688d7131fc9a81c4669f154c2f), [Saving Grace before the merge, historical, `47def1b9`](https://github.com/open-kitty/spec-kitty/tree/47def1b96f0fc362f6c98f18f8285bb0ef599a5b) (evidence)
- Open Packs at [`d62f6a7`](https://github.com/open-kitty/open-packs/tree/d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f) (evidence)
