---
okf_version: "0.2"
title: "Operation Crossroads: the Core that survives Saving Grace"
description: "What Spec Kitty Core does at its first revision after Saving Grace: capabilities traced and run, what is enforced, and where generic code ends. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, crossroads, core, saving-grace, implementation, evidence]
related:
  - research/operation-crossroads-2026-12
  - research/operation-crossroads-2026-12/commission
  - research/operation-crossroads-2026-12/needs-and-definition-semantics
  - research/operation-crossroads-2026-12/supplying-side
  - architecture/domain/operational-coordination
audience:
  - profile: architect
    guidance_text: What the surviving Core does today, which parts are generic, and which open questions its code has already answered without a decision.
  - profile: kitty-maintainer
    guidance_text: What a consumer meets on Core main after Saving Grace, each observation with its evidence and any change already under way.
  - profile: software-engineer
    guidance_text: Where each capability lives in the code, what is enforced and what is only advised, and the literals that tie it to software delivery.
---

# Operation Crossroads: the Core that survives Saving Grace

*Research evidence, 21 December 2026. It describes one revision of Core as four
delegates of the research session read it and ran it, with the session lead's own
checks. The delegates and this page's author (profile `scribe-sally`) share the lead's
harness and brief, so none is independent. It is not architecture and not a decision.
It compares no options and proposes no release condition.*

This page is the first deliverable of [the commission](./commission.md#the-commission):
"An evidence-based description of the post-Saving Grace implementation". Other pages
hold the rest: the assets one by one, with candidate dispositions, are in the
[capital inventory](./capital-inventory.md); the two options are weighed in the
[comparison](./comparison.md).

| Evidence page | Covers |
|---|---|
| [Surface and intake](./evidence/trace-surface-and-intake.md) | Commands, how a definition gets in, Charter consumption |
| [Progression and lifecycle](./evidence/trace-progression-and-lifecycle.md) | The `next` loop, the work-package state machine, dependencies, the count of identifiers |
| [State, Events and recovery](./evidence/trace-state-events-recovery.md) | Where state lives, the Events package, recovery, migration, Ops |
| [Places, landing and composition](./evidence/trace-places-landing-composition.md) | Places to work, consolidation, distribution, the test estate |
| [Journeys](./evidence/rc9-journeys.md) | The same scripted journeys on released RC9 (Part A) and on this revision (Part B) |
| [The lead's checks](./probes/lead-checks/) | Transcripts of runs the session lead made to settle single points |

**Labels.** **[Run]**: executed on the build of this revision, once unless said
otherwise. **[Read]**: read in the source, not run. **[Interpretation]**: a conclusion
drawn from either. Code is cited as `path::name` under `src/`, linked to the revision
described.

**Words.** The code calls the states of a work package "lanes", and also calls a group
of work packages that share a branch and checkout a "lane". Here **state** means the
first and **lane** the second.

## In short

- **Definitions now come only from outside, through one strict door.** Core ships no
  Mission Type. It refuses by name any *field* it does not know, and records a copy with
  the Mission **[Run]**. Four things it accepts without acting on them (`role`, `content`,
  `substeps`, and the `blocking` mark on an *input* file), and extra files beside the
  definition are taken in without comment and never read.
- **What it executes of a definition is a list of steps with files.** It executes no
  supplied progression, lifecycle, guard or completion condition **[Run]**.
- **The planner is generic; the code around it is not.** Behaviour that used to depend on
  the Mission Type's id now depends on the names of its steps **[Read]**.
- **The work-package state machine, dependencies, places to work and consolidation are
  RC9's, almost unchanged.** Their strengths and their faults both came through.
- **Saving Grace removed about a quarter of the source** (28% of lines against RC9),
  nearly all of it governance machinery and what depended on it.

## 1. What B1 is

**B1** is this research's name for its baseline: Core `main` at
[`e7ad884e`](https://github.com/open-kitty/spec-kitty/commit/e7ad884e81fc68688d7131fc9a81c4669f154c2f), the merge commit
of [pull request 8393](https://github.com/open-kitty/spec-kitty/pull/8393) (Operation
Saving Grace), merged on 21 December 2026 at 20:56:30 UTC. The lead confirmed the
revision from the repository's refs and the pull request's record. The build used for
runs reports `4.0.0rc10`, with the Events package at `12.0.0`. It is an unreleased
working version, not the released rc10.

### Size

Python source only (`src/**/*.py`).

| | Released RC9 (`5876f31f`) | Pre-remediation `main` (`eacde182`) | B1 (`e7ad884e`) |
|---|---|---|---|
| Files | 1,384 | 1,377 | 961 |
| Lines | 514,707 | 512,710 | 372,964 |
| Python files under `tests/` | 4,782 | not counted | 3,647 |

**What went.** This page's count, RC9 to B1, by package:

| Package | RC9 lines | B1 lines | Note |
|---|---|---|---|
| `charter/` and `glossary/` | 84,061 | 0 | Deleted whole |
| `specify_cli/cli` | 108,945 | 88,269 | Commands of the deleted packages |
| `runtime/` | 17,074 | 13,708 | |
| `specify_cli/upgrade`, `migration` | 29,396 | 23,240 | Old migrations removed, one added for 4.0.0 |
| `specify_cli/invocation` | 4,809 | 2,722 | Routing and governance text for Ops |

The Mission's own list also names the built-in pack and its download, nine shipped
skills, agent-profile projection, the template override tier and their tests
([pull request 8393](https://github.com/open-kitty/spec-kitty/pull/8393)).

**What stayed.** These packages are RC9 with small edits:

| Package | B1 lines | Files that differ from RC9 |
|---|---|---|
| `specify_cli/consolidation` | 39,995 | 2 of 68 |
| `specify_cli/status` | 21,222 | 4 of 52 (57 changed lines). The state machine, `wp_state.py`, is identical |
| `specify_cli/lanes` | 17,101 | 3 of 30, and one file gone |
| `specify_cli/coordination` | 15,802 | 0 of 24 |
| `specify_cli/git` | 8,969 | 1 of 18 |
| `specify_cli/workspace`, `decisions` | 3,191 and 3,654 | 0 |

### What was run and what was only read

| Run on B1 | Only read, or not reached |
|---|---|
| Every command's place in the command tree; supplying, refusing and recording definitions | The governed path against a real Charter service. Only Core's own tests and a stand-in provider ran |
| Three unfamiliar Mission Types from first step to refusal at acceptance | Any agent harness opened to see its commands load |
| Refusals, overrides, rework, review independence, the dependency bypass | The coordination-branch arrangements (`coord`, `lanes_with_coord`) |
| Parallel lanes, a conflict and its remedy; content changed after approval; landings made outside the tool | A stop in the middle of a consolidation; attestations; `archive` |
| Races for one work package; damaged logs; two clones; an RC9 project upgraded and salvaged | Core's own test suite as a whole |

## 2. The three states, where the difference matters

The commission asks for released RC9, pre-remediation Core and the surviving
implementation to be distinguished "wherever consequential". RC9 was run. **The middle
column was not built or run.** It is read from the source difference: 132 files under `src/`
differ from RC9, 113 of them Python (`git diff 5876f31f eacde182 -- src`; an earlier working
note of this session said 126, which could not be reproduced and is withdrawn). It is
therefore the least certain column.

| Capability | Released RC9 | Pre-remediation `main` (source difference only) | B1 |
|---|---|---|---|
| **Where a Mission Type comes from** | Four built-in types from a bundled pack. A project's own type goes through a separate file format and command, and `mission-type list` does not know it [Run] | The same, plus an opt-in: a definition placed in the project, or obtained from an established Charter, is used instead [Read] | Only a definition the project supplies, or one obtained from Charter. None is built in [Run] |
| **What a Mission runs from** | The built-in or project template, copied into the run | Its recorded copy if it has one, otherwise as RC9 [Read] | Only the copy recorded in the Mission. Without one, `next` refuses [Run] |
| **Parts of a definition Core does not execute** | Ignored [Read] | No refusal code for an unknown field was found in the reader [Read] | An unknown field is refused by name, `MISSION_DEFINITION_UNSUPPORTED_FIELD`. Four known parts are accepted and not acted on (section 3.2). Extra files are ignored [Run] |
| **What a step must leave behind** | Tables of guards keyed on the four type ids. A project's own type runs with **no check at all** [Run] | RC9's tables; declared blocking files for a Mission with a recorded definition [Read] | One table keyed on **step names**, plus the blocking files any definition declares [Run] |
| **Accepting a Mission without work packages** | Refused: `lanes.json is required` [Run] | The module that decides it is unchanged from RC9 [Read] | Possible in form, and refused unless a step is named `review` [Run] |
| **Governance** | Built into Core: resolves and prints its own guidance, with a built-in default | Built in, and an established Charter is asked before `next`, `implement` and `review` hand out work [Read] | Only an established Charter is asked. With none, the project is ungoverned, which is an ordinary setup [Read; unavailable cases Run] |
| **An Op (`dispatch`)** | Chooses a profile, attaches governance text, records [Run] | As RC9 [Read] | Records the request and the stated profile. Consults nobody [Run] |
| **Work-package states and moves** | One machine in code: 11 states, 29 ordinary moves | Same machine; stricter reading of malformed rows [Read] | Same machine [Run] |
| **Events package** | `>=11.5,<12` | `>=12,<13` | `>=12,<13` |
| **Places to work, consolidation** | As section 3 describes | Two small corrections in each [Read] | Same results as RC9 at every step of the parallel-lanes journey [Run] |

*Clockwork read the same middle state and described it as "an opt-in recorded
definition"
([execution traces](../operation-clockwork-2026-12/execution-traces.md#main-an-opt-in-recorded-definition)).*

### The journeys, RC9 against B1

The scripts of the [journeys record](./evidence/rc9-journeys.md) ran twice on B1. The
**unchanged** scripts fail when they first create a Mission, because no Mission Type is
built in; only the Op journey needs none, and it loses just its `--dry-run` call. The
**adapted** scripts supply one first. Everything below is **[Run]**, one run each unless the
record says otherwise.

| Journey | RC9 | B1, adapted | What differs |
|---|---|---|---|
| J1 Software delivery, end to end | Completes | Completes: accepted, landed, reviewed, closed | The same moves and the same event log. The waiver for path conventions now suffices alone; RC9 still refused for a missing `contracts/`. The changelog does not mention it |
| J1b The same, driven by `next` alone | Keeps offering the package and never claims it | The same | Nothing |
| J1L Parallel lanes, clean | Lands, lanes removed | The same | Nothing |
| J1L Parallel lanes, conflict | Refused at allocation, again at consolidation, rolled back | The same. The places trace then followed the printed remedy to a landing | Nothing |
| J2 Refusals and overrides | Issue 8382's bypass works; the stale-claim advice is refused, with force too | The same | Nothing |
| J3 The Op | Routed, given governance text, recorded. An unknown profile is refused | Recorded. No routing, no governance text. An unknown profile is accepted and marked `profile_verified: false` | On purpose, in the changelog |
| J4 `research`, `plan`, `documentation` | Reach their last step, `research` only with hand-written events. Cannot be accepted | The same, with the Open Packs definitions | All three were refused for path conventions and uncommitted files. `research` and `documentation` were refused as well because they have no step named `review`; `plan` has one. None was taken further |
| J5 A project's own type | Runs with nothing checked. Cannot be accepted | Declared files are checked. Cannot be accepted without a step named `review` | The check is new, and so is the trap in a step named `publish` (section 4) |
| J6, J6L Interruption and damage | Work survives; a damaged log is refused, and `next` answers it with a traceback; no repair command | The same | `agent status doctor` now fails on files that RC9 left in the home directory |
| J7 The machine interface | Contract `1.40.0` | The same outcomes call for call | Contract `2.0.0`; `answer-decision` is gone |
| J8 Upgrade | Same-version surface only | Two real RC9 projects, below | New |

**J8, on copies of two projects made by RC9** **[Run]**:

- *A finished Mission.* The upgrade committed one file. The status log was byte-identical
  before and after, and every reading command answered as before.
- *A Mission under way.* The upgrade was refused with `UPGRADE_IN_FLIGHT_MISSIONS`, naming
  the open packages, and changed nothing. After `--in-flight salvage` and
  `mission-type record`, both packages were implemented, reviewed, approved and landed on
  B1. *So salvage has been taken to a finish, once, on a copy.*

**What a consumer coming from RC9 has to change**, each met while adapting the scripts:

| On RC9 | On B1 |
|---|---|
| `init`, then create a Mission | Supply a Mission Type and commit it on the branch new Missions are cut from; then create |
| A project's own type in `.kittify/missions/<key>/mission.yaml` | Rewrite it as `<id>.mission-type.yaml` with prompt files. `agent_profile`, `contract_ref` and `requires_inputs` are refused |
| Start such a type with `mission-type run` | Start it with `agent mission create --mission-type` |
| Read `kind: blocked` when a step's file is missing | Read `kind: step` with `guard_failures` filled. The delegate did not find this in the changelog |
| `dispatch --dry-run`; an unknown profile is refused | The option is gone; the profile is recorded unverified |
| Upgrade with a Mission under way | Choose `--in-flight wait` or `salvage`, then record a definition in each such Mission |

## 3. The twelve areas

Each section says what can be done and through what code, what is enforced and what is
only advised, and what is generic. "Generic" means that nothing in it assumes a kind of
work. "Specialised" means a legitimate need of software delivery. "Incidental" means an
assumption no need explains, with the literal that makes it. The classes and the row
numbers (R1, S3, E1, U-1 and so on) are those of
[the yardstick](./needs-and-definition-semantics.md).

### 3.1 CLI and native agent interaction

**What can be done.** B1 has 181 distinct commands (RC9: 245 before removing aliases,
B1: 193 on the same count). By the delegate's judgement 35 are generic, 47 specialised to
delivery, 54 maintenance, 36 a machine interface and 9 dead. `init` was run for 16
harness keys. It installs thirteen commands and 36 skills where each harness looks for
them, and an orientation text. `next` then prints the path of a prompt file that any
harness can read, and this is the harness-neutral part **[Run]**. Sixty-six command paths
went and four came; at command level the Mission's own ledgers account for all of them
**[Run]**.

**Traced through.** [`specify_cli/cli/commands/next_cmd.py::next_step`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/cli/commands/next_cmd.py),
[`specify_cli/session_presence/manager.py::SessionPresenceManager`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/session_presence/manager.py),
[`runtime/next/prompt_builder.py::build_prompt`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/prompt_builder.py).

**Enforced or advised.** The prompt is advice. What the performer did is known only from
its next command.

| Class | What |
|---|---|
| Generic | The loop "ask `next`, read the file it names". The rules for each harness's paths and formats |
| Specialised | Most of the content: 20 of the 36 skills mention `implement` |
| Incidental | The orientation describes a full Mission as "spec -> plan -> tasks -> implement -> review -> merge" whatever types the project has. Two shipped skills describe things B1 no longer has. The session hooks exist for Claude Code only |

**The machine interface.** `orchestrator-api` reaches the same transition pipeline. Two
points matter to the separate Orchestrator, with detail on the
[orchestration page](./orchestration.md#correction-of-21-december-2026). Acceptance refuses
its Missions only because it records one identity for implementer and reviewer; going
straight from `in_review` to `done` without force counts as an approval
([`specify_cli/consolidation/preflight.py::_enters_lane`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/consolidation/preflight.py)). And
`mission-state` always answers `last_actor: null`: the field is read in
`specify_cli/orchestrator_api/commands.py`, nothing in Core's source writes it, and the
shipped contract reference documents it with values.

### 3.2 Undertaking and Mission Type interpretation

**What can be done.** Supply a definition with `init --mission-type <path>` or
`mission-type add <path>`; create a Mission from it; record one in an older Mission with
`mission-type record`. The three definitions written for this research and every type in
Open Packs `d62f6a7` that is a definition were accepted **[Run]**.

**Traced through.** [`runtime/next/mission_definition.py::load_mission_definition`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/mission_definition.py) reads
and checks. [`specify_cli/core/mission_creation.py::_require_supplied_definition`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/core/mission_creation.py)
chooses the source. [`runtime/next/mission_definition.py::freeze_definition`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/mission_definition.py) writes the
copy and a `provenance.yaml` with a SHA-256.

**Enforced.** Unknown fields at any level, another schema major, missing or outside
files, a second definition under one id, unsafe archives. Supply is all or nothing. A
recorded definition is never replaced.

**Accepted and not acted on** **[Run or Read]**. The reader's own rule is that what is
available is executed. Four things it accepts are not: `role` (no consumer, and not shown
in the prompt), `content`, `substeps` (carried, not shown), and a *blocking input* file,
which is never checked before the step is issued. A fifth field,
`requires_substantive_spec`, only sets a flag in one readiness report and gates no step.
*Files* that the definition does not name are not refused either: experiment X-A saw a whole
folder beside a definition copied at supply without comment and never read
([X-A record](./evidence/x-a-record.md)).

**The copy's identity is recorded and not compared** (section 5 takes this up as a
guarantee). The recorded digest is written and
never compared again. An edit to a recorded prompt took effect at the next call, with a
new digest printed and the old one still in the record. Clearing `blocking` let a step
pass without its files **[Run]**, by the surface trace and again by the lead
([transcript](./probes/lead-checks/lead-check-triage/transcript-definition-edits.txt)). This page's
author confirmed at the source that
[`runtime/next/mission_definition.py::frozen_definition`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/mission_definition.py) reads the provenance and
compares nothing.

| Class | What |
|---|---|
| Generic | The door, its refusals and the recorded copy |
| Incidental | Creating a Mission without naming a type means `software-dev` (`mission or "software-dev"`), which then has to have been supplied. Every decision event is stamped `software-dev`, whatever the Mission ([`specify_cli/decisions/emit.py::_MISSION_TYPE`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/decisions/emit.py)) **[Run]**. Every Mission gets `spec.md` and `tasks/` |
| Transitional, listed by the Mission | Requirement kinds, a specification check and a deliverables path keyed on the id `research`; seeded state for `documentation` |

The two `software-dev` literals in the "Incidental" row are not on the pull request's list
of transitional limitations.

### 3.3 Execution and progression

**What can be done.** `next` hands out one step at a time, checks what the step should
have left, and moves on when told `--result success`. Four definitions that no
product ships ran this way in the progression trace, three to their last step **[Run]**.
Three were written for this research; the fourth, `field-survey`, was rewritten from Core's
own test fixture. Section 4 takes the loop apart.

```mermaid
flowchart TB
  CLI["spec-kitty next --result success<br/>next_cmd.py"] --> DEC["decide_next_via_runtime<br/>runtime_bridge.py"]
  DEC --> BOOT["Bootstrap: read meta.json,<br/>recorded definition, run cursor, board"]
  DEF[("Recorded definition<br/>kitty-specs/MISSION/mission-type/")] -. "read" .-> BOOT
  BOOT --> Q1{"Is there a step<br/>named implement?"}
  Q1 -->|"yes, and packages exist"| BOARD["Work-package board decides:<br/>implement, review, accept, done"]
  Q1 -->|"no"| GATE
  BOARD -->|"nothing to hand out"| GATE["Step check: table keyed on 19 step names,<br/>then the declared blocking files"]
  GATE -->|"something missing"| AGAIN["Same step again,<br/>with guard_failures"]
  GATE -->|"passes"| PLAN["Generic planner and engine:<br/>first step not completed whose<br/>predecessors are"]
  PLAN --> GOV["Ask the governance provider about the step,<br/>if one is established"]
  GOV -->|"refused, or unavailable under refuse"| BLOCK["blocked, run not moved"]
  GOV -->|"goes on"| COMMIT["Commit the advance under the run lock"]
  COMMIT --> MAP["Name the action:<br/>implement, review and done are special"]
  BOARD -->|"package to hand out"| MAP
  MAP --> OUT["Decision: step, blocked or terminal,<br/>with a prompt file"]
  DEF -. "prompt text" .-> MAP
  classDef generic fill:#d8f0dc,stroke:#2e7d32,color:#111
  classDef named fill:#fde7c8,stroke:#b26a00,color:#111
  class PLAN,COMMIT generic
  class Q1,BOARD,GATE,MAP named
```

*Solid arrows: the order of one advancing call. Dotted arrows: what is read from the
recorded definition. Green boxes know no step name; amber boxes name steps in code.
A package handed out by the board is asked about
when its prompt is built, which the diagram leaves out. Simplified from the ten-stage call path in the
[progression trace](./evidence/trace-progression-and-lifecycle.md).*

**Enforced.** One writer moves the run, and a plan made before someone else's advance is
refused. A step's declared blocking output files must exist, for any type. That is new:
RC9 checked nothing for a project's own type.

**Advised.** That the work was done. The check is that a file is present, not that it
says anything: a step passed on the untouched template that `create` had written
**[Run]**.

| Class | What |
|---|---|
| Generic | [`runtime/next/_internal_runtime/planner.py::plan_next`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/_internal_runtime/planner.py) and the engine beside it. The planner can take steps with several predecessors |
| Specialised | Working through packages inside a step; the meaning of the planning checks, such as every package mapping to a requirement |
| Incidental | The literals `implement`, `review`, `analyze`, `accept`, `tasks`, `done`. The strict sequence: [`runtime/next/mission_definition.py::to_template`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/mission_definition.py) gives each step the one before it as its only predecessor. No going back, no branch, no early end (S3) |

### 3.4 Work-package lifecycles

**What can be done.** Move a package through nine visible states, reject it with
feedback, reopen it after approval, block or cancel it.

**Traced through.** `agent tasks move-task`, `agent action implement`,
`agent action review`, `agent status emit` and `orchestrator-api` all end in
[`specify_cli/status/transition_pipeline.py::prepare_transition`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/transition_pipeline.py), which asks
[`specify_cli/status/wp_state.py::check_transition`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/wp_state.py).

**The machine is code.** Eleven classes, one per state, each with its permitted targets
and its conditions. Its input,
[`specify_cli/status/models.py::GuardContext`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/models.py), has eleven fields and none for a
definition or a type. A definition that names a lifecycle is refused at supply; a state
of its own is refused at the move ("Invalid lane 'investigating'") **[Run]**.

```mermaid
sequenceDiagram
  participant A as Agent or person
  participant M as move-task checks
  participant S as Core state machine
  participant E as Events package 12.0.0
  participant L as status.events.jsonl
  A->>M: move WP01 to a state
  M->>M: twelve ordered checks, first refusal wins
  opt backward move, not forced by the caller
    M->>S: legal without force?
    M->>E: validate_transition, legal without force?
    Note over M,E: If either says no, the move is marked force: true.<br/>Events' answer never refuses it
  end
  M->>L: take the Mission lock, read the whole log
  L->>E: rows folded by reduce_parsed
  E-->>S: the state in force
  S->>S: edge permitted? condition met? dependency ready?
  alt refused
    S-->>A: refusal naming the condition
  else allowed
    S->>L: whole-file replacement, then read back
    L->>E: raw rows folded by the name-checking reduce, to write status.json
    S-->>A: moved
  end
```

*Arrows: calls and replies in the order they happen for one `move-task`. "Mission lock"
is one lock file shared by all checkouts of the repository. Other doors, such as
`agent status emit`, skip the "backward move" box.
Two folds appear: this path decides on typed rows with `reduce_parsed`, which checks no names.
Landing, review evidence, attestation and upgrade decisions do not use it; they read a
snapshot folded by the name-checking `reduce` (section 3.8).*

**Enforced.** The edges and conditions when a move is written. One winner when eight
processes raced to claim a package **[Run]**. Self-approval is refused, and force does
not lift that at acceptance **[Run]**.

**Weak or uneven.**

- *Identity is asserted.* The implementer was refused, then approved the same work by
  changing the profile part of the `--agent` text **[Run]**.
- *`force` says little.* An ordinary rejection through `move-task` is recorded as forced;
  the same move through `agent status emit` is not **[Run]**. S20 asks that a flag not
  stand for authority; here it often records which command was used.
- *Reading does not check legality.* A hand-written `planned → approved` row folds
  without protest; `status validate` reports it and `accept` still refuses **[Run]**.

| Class | What |
|---|---|
| Generic | The shape of the decision: current state, target, facts, answer with a reason. Every refusal has words |
| Specialised | Independent review with evidence before approval; subtasks |
| Incidental | One fixed list of states for every kind of work ([`specify_cli/status/models.py::Lane`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/models.py)); one state for the work, its attempt and its contribution together |

### 3.5 Work decomposition and dependencies

**What can be done.** The performer of the planning steps writes files
`tasks/WP<nn>-*.md` with declared dependencies and owned files. `finalize-tasks` checks
the set and seeds each package. `next` offers a package whose dependencies are met.

**Traced through.** [`specify_cli/core/dependency_graph.py::build_dependency_graph`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/core/dependency_graph.py) and
[`specify_cli/core/dependency_graph.py::dependency_readiness_for_wp`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/core/dependency_graph.py).

**Enforced.** `finalize-tasks` refuses cycles and unknown ids **[Read]**. A package cannot be claimed or started
before its dependencies are approved, done, or cancelled by an operator with a reason.
Four commands refused this **[Run]**.

**The way round it is still there.** `planned → blocked → in_progress` needs no force and
passes with the dependency still unstarted; the validators then report the Mission
healthy **[Run]** ([Core issue 8382](https://github.com/open-kitty/spec-kitty/issues/8382)).
[`specify_cli/status/wp_state.py::BlockedState`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/wp_state.py) permits the move and has no condition of
its own. The rule sits on two edges, not on the fact it protects.

| Class | What |
|---|---|
| Generic | The graph functions, which take any names |
| Specialised | Owned files, requirement mapping |
| Incidental | The name pattern `WP<nn>`; `finalize-tasks` requires `spec.md`. The satisfaction rule is state names in code; a definition cannot change it. A stray `tasks/WP01-*.md` in a finished research Mission turned it back into an unfinished one **[Run]** |

### 3.6 Operational state and continuity

```mermaid
flowchart LR
  subgraph W["Who writes"]
    MOVE["Moves, notes, decisions<br/>(Core, under the Mission lock)"]
    META["create, accept, consolidate, close"]
    CREATE["create, or mission-type record"]
    NEXT["next"]
    OP["dispatch, profile-invocation complete"]
  end
  subgraph G["Committed, travels with a clone"]
    LOG[("status.events.jsonl<br/>AUTHORITY for work-package state")]
    SNAP["status.json<br/>derived"]
    MJ[("meta.json<br/>AUTHORITY for identity, topology,<br/>acceptance, landing")]
    REC[("mission-type/ + provenance.yaml<br/>AUTHORITY for the definition")]
    TRACE["mission-events.jsonl<br/>a trace, not read back"]
    OPS[("kitty-ops/ULID.jsonl<br/>AUTHORITY for an Op")]
  end
  subgraph I["Ignored by git, stays in one clone"]
    CUR[(".kittify/runtime/runs/<br/>AUTHORITY for step position")]
    DER[".kittify/derived/<br/>derived"]
  end
  MOVE --> LOG
  LOG -. "folded by Events" .-> SNAP
  LOG -. "folded by Events" .-> DER
  META --> MJ
  CREATE --> REC
  NEXT --> CUR
  NEXT --> TRACE
  OP --> OPS
```

*Solid arrows: who writes a store. Dotted arrows: a view rebuilt from the log. Cylinders
are the authority for the fact named; plain boxes can be lost and rebuilt, or are never
read back. "Committed" for Op records means tracked when someone commits them: the runs
left some untracked.*

**What holds.** Work-package state rebuilds from the log alone, offline and without the
definition **[Run]**. Every write replaces the whole file and reads the row back
([`specify_cli/status/store.py::append_raw_rows_atomic`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/store.py)). A write that would drop
committed rows is refused.

**What does not.** For a Mission **without** work packages, the step position is only in
the ignored directory. What happens when it is lost depends on what is lost
(lead's check, [transcripts](./probes/lead-checks/lead-check-runloss/), a four-step
Mission driven to its end with its outputs committed) **[Run]**:

| Lost | A query answers | An advancing call |
|---|---|---|
| The whole of `.kittify/runtime`, or a fresh clone of the Mission's branch | `not_started`, no warning | Issues the **first** step again, no warning, exit 0 |
| Only the run's own directory, with the index kept | Refuses: "the run will not be silently restarted". This is plain text even when JSON was asked for | `blocked`, with the same reason |

The outputs already committed were left as they were. In the clone, four advancing calls
with nothing rewritten walked the Mission back to `done`, and the record then shows each
step issued twice. The state trace had seen the first case on a research Mission, whose
committed trace still named the step. Acceptance and landing are not in the log either; they are fields of
`meta.json`.

| Class | What |
|---|---|
| Generic | The lock, whole-file writes, read-back and rollback |
| Incidental | Every Mission's log opens with a "specify started" event, a research Mission's too ([`specify_cli/status/lifecycle_events.py::SPECIFY_STARTED`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/lifecycle_events.py)) **[Run]** |

### 3.7 Charter consumption

**What can be done.** A project that carries a pointer file to a Charter activation is
governed. Core obtains the definition from Charter at creation, and asks for the
applicable guidance before it hands out a step or a package.

**Traced through.** [`specify_cli/core/governance_provider.py::preflight`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/core/governance_provider.py) and
[`specify_cli/core/charter_provider.py::obtain_definition`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/core/charter_provider.py).

**Standing of the evidence.** No Charter service ran. The path is read, with Core's own
tests (98 passed) and a stand-in for the provider. What happens when Charter is missing
was run through the real command line.

**Enforced.** Five answers stay apart: no provider, answered, nothing applies, refused,
unavailable. A definition that cannot be obtained always stops creation, and a local one
is not used in its place **[Run]**. The handshake accepts only the contract Core was
qualified against (`0.2.0rc6`).

**Uneven.** The table shows who asks.

| Operation | Asks the provider? | If the provider is unavailable |
|---|---|---|
| Creating a Mission | Yes | Refuses |
| `next --result`, `agent action implement`, `agent action review` | Yes, before anything moves | Refuses, or under `on_unavailable: report` goes on and says so in the prompt |
| `dispatch` (an Op) | **No**, though its help says "governed Op" | Not asked |
| `accept`, `consolidate`, `move-task`, the machine interface's `start-implementation` and `start-review` | **No** | Not asked |

Under `report` the gap reaches the prompt and the terminal and leaves no durable record
**[Run, provider doubled]**. The Architect has kept `report` for 4.0.0 as an explicitly
transitional arrangement
([disposition of 21 December](../../context/architect-disposition-2026-12-21-unavailable-provider-transitional.md)).
An answer is an index: it names which directives and tactics apply, not what they say
**[Read]**.

*Generic: the seam names no Mission Type, step or state.*

### 3.8 Integration with the Events ledger

**What there is.** No Events service is on any path **[Read]**. Core's Python writes the
log. The Events *package* is imported at 34 places (RC9: 45), and three uses matter:

| Use | What it decides in Core |
|---|---|
| **The fold** ([`specify_cli/status/reducer.py::reduce`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/reducer.py)) | Every work-package state Core reads. This is the dependency that carries weight. Core has no other. It is reached by two routes, below |
| **The names** ([`specify_cli/status_lanes.py::CANONICAL_LANES`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status_lanes.py)) | Which states a command accepts. Core also keeps its own list, and refuses first |
| **Legality** ([`specify_cli/cli/commands/agent/tasks_transition_core.py::_wire_contract_allows_force_free`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/cli/commands/agent/tasks_transition_core.py)) | Only whether a backward `move-task` is marked `force`. It never refuses |

**The two sides already disagree, and nothing stops.** They share the same 29 moves, but
not the rules around them. Over Core's 863 historical logs, Events' own transition
contract refuses 7,458 of 32,107 moves (23%), mostly because approvals lack a field it
requires. All 863 logs still fold **[Run]**.

**Two routes to one fold** **[Read]**. Events offers `reduce_parsed`, which folds rows
already parsed and checks no names, and `reduce`, which parses raw rows and refuses a name
it does not know.

| Core function | Events function | Read by |
|---|---|---|
| [`specify_cli/status/reducer.py::reduce`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/reducer.py) | `reduce_parsed` | `move-task` and claims, the board, `next`, parts of the lanes and consolidation code |
| [`specify_cli/status/reducer.py::materialize_snapshot`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/status/reducer.py) | `reduce` | Writing `status.json`, and decisions: what was approved ([`specify_cli/consolidation/reconciliation_claim.py::build_approved_wp_set`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/consolidation/reconciliation_claim.py)), review evidence, attestations, the Orchestrator's consolidation, the upgrade guard |

So the fold that is open on names does not stand under all of Core's decisions. *Corrected on
21 December: the state trace says Core uses the name-checking fold only to write
`status.json`, and an earlier version of this page repeated the picture. The trace overstated
it. Its evidence page keeps the sentence as returned.* In front of both routes Core parses
each row into its own closed list of states.

**Reading is closed on names.** One row with an unknown state, added by hand, made the
whole Mission unreadable to nearly every command, including commands about other
packages. `next` answered with a raw traceback. The repair command refused the row
**[Run]**.

**Joining two people's records.** The union by event id knows no states. The check that
two clones did not decide opposite things does: it ranks moves by the order in which
Events lists the states. Given two invented states in conflict, it merged them without a
word **[Run]**. That check runs only in git's merge driver, not in the two other places
that join logs **[Read]**.

| Class | What |
|---|---|
| Generic | Union, ordering and continuity in themselves |
| Incidental | The shared fixed list of states, held in three Python enumerations, two of them in Events. The events named after delivery's steps (`SpecifyStarted` to `TasksCompleted`) |

The Architect's direction is that Events "must not independently determine whether an
operational transition is permitted"
([transition authority](../../architecture/domain/operational-coordination.md#transition-authority)).
For legality B1 fits that, except for the `force` mark. For names it does not.

### 3.9 Repository, workspace and worktree management

**What can be done.** B1 has two arrangements in use. For small work there is one shared
checkout on one Mission branch, taken in turn. Otherwise there is a branch and checkout
per lane, joined by merges.

**What chooses.** Unless told otherwise, size: at most two packages, or at most one lane
of code, share a checkout
([`specify_cli/lanes/topology_settlement.py::_WP_COUNT_LIMIT`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/lanes/topology_settlement.py)). So two independent
packages get no isolation and three do **[Run for two; Read for three]**. The definition
has no say.

**Traced through.** [`specify_cli/lanes/compute.py::compute_lanes`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/lanes/compute.py) and
[`specify_cli/lanes/worktree_allocator.py::allocate_lane_worktree`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/lanes/worktree_allocator.py).

**Enforced.** An occupied, dirty or wrong-branch checkout is refused. Uncommitted work is
kept. A lane whose branch was deleted is refused with a recipe, never silently replaced
by an empty one **[Run]**.

**Advised.** Staying inside the declared files: leaving them warns at commit time.

| Class | What |
|---|---|
| Generic | The rule: overlapping scopes share a place and take turns; disjoint ones may be apart (E1) |
| Specialised | A place as a git branch and worktree; a dependency delivered by a merge |
| Incidental | The limits `2` and `1`. Topic keywords such as `dashboard` and `saas` that also group packages ([`specify_cli/lanes/compute.py::_SURFACE_KEYWORDS`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/lanes/compute.py)). The record kept as files on the branches that carry the work, which most of `coordination/` exists to manage **[Interpretation]** |

A place exists only for a Mission's work package. An Op gets none.

### 3.10 Recovery, salvage, migration, and landing

**Landing** (`accept`, then `consolidate`) is where Core is strictest.
[`specify_cli/consolidation/executor.py::_run_lane_based_consolidation_locked`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/consolidation/executor.py) states
what was approved before it changes anything, merges, then reads the target back before
it deletes anything, and restores every branch if a check fails. A refusal before the
change and a rollback after a conflict were both seen **[Run]**. Content changed under a
standing approval was refused, with the commit and file named **[Run]**.

Two things around it are weak.

- **`done` does not mean landed on the default arrangement.** With one shared checkout,
  `move-task WP01 --to done` succeeded, unforced, with nothing on `main` **[Run]**. The
  check compares the Mission branch with whatever branch is checked out, which is the
  same one ([`specify_cli/cli/commands/agent/tasks_shared.py::_ensure_target_branch_checked_out`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/cli/commands/agent/tasks_shared.py)).
  `consolidate` does not rely on that state.
- **A landing made elsewhere cannot be recorded truthfully.** After a squash merge on the
  forge with the branch deleted, every command refused until the branch was recreated.
  With the branch kept, the landing was recorded on that branch and never reached `main`
  **[Run]**.

**Recovery.** 96 interruption and damage commands gave RC9's results; two exit codes
differed, both `agent status doctor`, which now reports files RC9 left in the home
directory **[Run]**. An upgrading user would have those files too. A damaged log is
detected and refused. No command repairs one; the printed remedy is git.

**Salvage and upgrade.** An RC9 project with a Mission under way was refused twice with
reasons, then upgraded with `--in-flight salvage`; the journeys delegate took another to a
landing (J8, section 2). A late definition was recorded and
marked late, a second recording was refused, and the package continued where it stood
**[Run, on a copy; no real salvage is on record]**. Projects older than 3.2.7 have to go
through that release first **[Read]**. No supported route moves a running Mission to
another definition (E8, S21).

| Class | What |
|---|---|
| Generic in method | Refuse before changing; verify before deleting; restore only what nobody else moved |
| Specialised | Everything about merges |
| Incidental | That only a landing the tool performed can be recorded (S24). State names in [`specify_cli/upgrade/in_flight.py::_SETTLED_LANES`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/upgrade/in_flight.py) |

### 3.11 Product composition and distribution

**What an installation is.** One Python package with one command. An ungoverned project
needs nothing else running, but needs a Mission Type from Open Packs or its own hand
before its first Mission; `init` and `create` say so **[Run]**. A governed project
needs the Charter client, a running Charter service (Java 25) with a pack registered, and
an exact contract match **[Read]**. The Events package comes from the project's own
release index, not from PyPI.

**Which released parts fit together.** B1 with Open Packs `d62f6a7`: runs **[Run]**. B1
with Open Packs **v0.3.0**, the latest release: refuses five of its six complete Mission
Types, all for the one field `requirement_kinds` **[Run]**. B1 with Charter service rc.7,
the latest: refused at the handshake, by
the [follow-up session's](./commission.md#the-commission-extension-of-21-december-as-relayed)
account and by reading; not run.

**Shipped and unused.** The code that fetches and launches service builds is reached by
one maintenance command, and the one service its policy would launch has no pinned build
**[Read]**.

*Generic and specialised do not separate here: this is product packaging. What the
repository does as the product's aggregator (index, pins, qualification, user
documentation) is mostly outside the engine, except that launcher.*

### 3.12 Verification and qualification infrastructure

**What there is.** 3,647 Python files and 37,718 test functions (other ways of counting give
37,657 and 37,818), about 2.9 lines of test
for each line of source (static count). There are 72 behaviour scenarios that drive the
real command line, helpers that build real repositories and clones, and 304 files of
architectural rules.

**What it holds true.** The "one owner" rules (one place creates lanes, one place runs
destructive git commands, one place moves branches) keep several guarantees above true today **[Read]**.

**How far it would travel.** By text search, 87% of the test functions sit in files that
import internal modules, 49% in files that touch private names, 20% in files that use a
command runner. *Most of the behaviour is tested through this code's internals*
**[Interpretation]**; experiment [X-D](./experiments.md#x-d-verification-assets) tests that
reading.

**The unfamiliar-type test.** The pull request says the runtime "was qualified with an
unfamiliar, contract-valid type (`field-survey`)". The test covers the plan check and a
label. It never calls `next`, moves a package or accepts a Mission. Run by the delegate,
the same definition reached its last step and was refused at acceptance **[Run]**.

## 4. Where the generic part ends

### The loop

The planner and engine are 722 lines and name no step. Around them, about 9,300 lines
turn their answer into an instruction, and it is there that steps are named. Saving Grace
changed the *key*, not the arrangement: what was selected by Mission Type id is now
selected by step name.

| Name in the definition | What it sets off, whatever the author meant |
|---|---|
| `implement` | The whole work-package mode: the board decides the next step, code gates apply, acceptance follows the package route ([`kernel/mission_runtime_shape.py::step_ids_declare_wp_iteration`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/kernel/mission_runtime_shape.py)) |
| `implement`, `review` | Repeated for each package, with Core's own prompt in place of the definition's **[Read]** |
| `review` | Required for acceptance when there are no packages ([`specify_cli/acceptance/non_wp_runtime.py::collect_non_wp_runtime_facts`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/acceptance/non_wp_runtime.py)) |
| `analyze`, `accept`, `tasks` | Report currency; how a finished board is handled |
| 19 names have an entry in one table; the next table says what each asks for | A built-in check, whatever the definition declares ([`runtime/next/runtime_bridge_cores.py::STEP_GUARDS`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/runtime_bridge_cores.py)) |

The 19 entries are not alike **[Read]**:

| Names | What the entry asks for | Can the performer satisfy it when the definition does not declare the file? |
|---|---|---|
| `specify`, `scoping`, `discover` (`spec.md`); `plan`, `methodology`, `design` (`plan.md`); `research` (`research.md`); `synthesis` (`findings.md`); `audit` (`gap-analysis.md`); `validate` (`audit-report.md`); `publish` (`release.md`); `output` (`report.md`) | One named file | **No.** Core does not look for it |
| `tasks`, `tasks_outline`, `tasks_packages`, `tasks_finalize` | `tasks.md`, `wps.yaml` or the package files, with checks on them | Yes: these are always looked for |
| `generate` | Any Markdown file under `docs/` | Yes: always looked for |
| `analyze` | A current analysis report. No fixed output file | Not a matter of files declared |
| `gathering` | Three recorded sources. No file | Not by any command: the journeys delegate found none that records them |

`output` also asks for a recorded publication approval, which no command writes either.

No message tells an author that these names are taken. In runs:

- **`publish`** was held for `release.md`, which its definition never mentions. Writing and
  committing the file did not help. The journeys delegate saw it first; the lead repeated
  it ([transcript](./probes/lead-checks/lead-check-publish/transcript.txt)).
- **`design`** was held for `plan.md` in the same way, by the surface trace's account. **No
  transcript of that run was kept.** What is kept is a side effect of another check: after
  the lead removed the `design` step from a recorded definition by hand, `next` still asked
  that step for `plan.md`
  ([transcript](./probes/lead-checks/lead-check-triage/transcript.txt)). No file was written
  there, so it shows the table's demand, not that writing the file fails to help.
- *Why neither can go on* **[Read]**: the table asks for a fixed file, but
  [`runtime/next/runtime_bridge_io.py::gather_artifact_presence`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/runtime/next/runtime_bridge_io.py)
  looks only for files the definition declares, plus two task files. By reading, all twelve
  names in the first row above behave alike; the kept runs cover `publish` only.
- A step called `implement` was never handed to the performer ("No action mapped for WP
  step 'implement'") and the next call passed over it. RC9 did the same.

The code cites an Operator ruling, "Key guards on step ids", for this table. The
Architect's direction is that Core "must not infer undertaking semantics from hard-coded
Mission Type, step or state identifiers"
([definition-driven execution](../../architecture/domain/operational-coordination.md#definition-driven-execution)).
The ruling is recorded in Saving Grace's own Mission folder
([`WP07`, lines 132 to 135](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/kitty-specs/core-consumes-only-01MA3P9W/tasks/WP07-closed-world-definitions-and-declared-capabilities.md#L132-L135)):
the Operator's answer of 20 December 2026, that step guards apply when the recorded
definition declares the step and that the Mission Type id table goes, with declared
blocking outputs always checked as well. A coordinator's note beside it states the
consequence: "any definition declaring a step named `validate`, `publish`, `audit` or
`design` gets those steps' guards." So keying on step names is a recorded decision, not
an oversight. The notes do not mention that such a guard cannot be satisfied when the
definition does not declare the file. Whether the decision was meant as transitional is
for the Operator and the Architect to say. *(An earlier version of this page, and the
progression trace, said the ruling's text was not found. A delegate found it on
21 December and the lead read it.)*

### The work-package machine

It takes no definition as input (section 3.4). Its edges can be read as data, but only as
a projection whose own description forbids production code to consult it. No reader of a
lifecycle or guard file exists in B1's source. Of the six built-in guard ids in Charter's
contract, one appears: `spec-kitty-pre-review`, bound to one move by a constant
([`specify_cli/review/gate_bindings.py::PRE_REVIEW_GATE_BINDING`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/specify_cli/review/gate_bindings.py)).
The other
five do not: `transition-context-complete`, `dependency-ready`, `implementation-ready`,
`review-approved` and `review-ref` **[Read, by search]**. *(Corrected: an earlier version said
that none of the six appears.)*

### How many places name a state, a step or a type

| | B1 `src/` | RC9 `src/` |
|---|---|---|
| Unambiguous sites (a name that can mean nothing else) | 1,100 in 158 files | 1,205 in 189 files (from the count, not in the trace's text) |
| All sites, with words such as "done" or "plan" as an upper bound | 1,838 in 242 of 961 files | 2,246 in 330 of 1,384 files |
| Uses of the state enumeration | 638 in 74 files | 635 in 74 files |

About 440 of the unambiguous sites are in code that decides legality, 273 in code that
derives other behaviour, 195 in code that reports, 111 in the vocabulary itself. Migration code holds 68, and 13 are
unclassified.

*Limits of the count.* It is a syntax count, once per place. It misses names built into
identifiers, prompts and YAML, and its classes were assigned by file path, not by reading
each site. It says where names are, not what changing them would cost; experiment
[X-A](./experiments.md#x-a-adaptation) is about that. A second delegate, counting by
other rules, found 619 uses of the enumeration in 72 files.

### How much comes with a part

The lead re-measured what importing one module loads, in a fresh interpreter (no transcript kept):

| Module | First-party modules | Lines |
|---|---|---|
| `kernel.event_log_append` | 8 | 2,036 |
| `specify_cli.status.store` | 161 | 57,902 |
| `specify_cli.core.dependency_graph` | 162 | 58,358 |
| `runtime.next.mission_definition` | 176 | 61,921 |
| `specify_cli.lanes.worktree_allocator` | 330 | 122,387 |

`specify_cli.status` and each module of it that was measured (`store`, `models`,
`transitions`) bring 57,902 lines, because importing any of them runs the whole package's
front door. `core.dependency_graph` brings 58,358, because it imports `status`. The rest of
`specify_cli.core` need not: the package itself loads 6,103 lines, `core.constants` 6,201 and
`core.governance_provider` 6,535 (measured for this page). *These figures measure package
layout, not how much logic a part needs* **[Interpretation]**. The probes are in
[the X-B record](./evidence/x-b-record.md); the traces' own figures differ (section 6).

### Common Ground's four separations

Common Ground describes a candidate anti-pattern,
[apparent versus actual configurability](../common-ground/patterns-and-anti-patterns.md#cg-pat-012-the-configurable-monolith),
through four separations. It is a candidate, not direction.

| Separation | B1 |
|---|---|
| Accepting a new definition / executing it | Accepts new steps and files and refuses fields it does not know. Executes the order, the prompts and the presence of declared outputs. A finished run is not accepted unless a step is called `review` |
| Configuring steps / deriving progression | Steps are configured. Progression is list position, or package counts in code where a step is called `implement`. The planner could take a graph; the reader refuses the field |
| Exposing lifecycle abstractions / interpreting transitions | The abstractions are clean, and have one compiled-in instance. Nothing interprets a supplied lifecycle |
| Accepting state names / using them throughout | Neither. New names are refused, and the fixed ones are used throughout |

In one respect B1 fits the description less well than RC9 did: it **refuses** fields it does
not know, where RC9 accepted and ignored them. The exceptions are in section 3.2.

### Unresolved requirements, and the answer the code already gives

The [yardstick](./needs-and-definition-semantics.md#8-unresolved-requirements-in-one-place)
lists eleven questions no record decides. B1 behaves as if each were answered. That does
not make its answer right or wrong; it makes it visible.

| # | Question | B1's answer |
|---|---|---|
| U-1 | Whose is the step position? | Both, kept in two unconnected places, and once packages exist they win: their counts pre-empt the Mission's cursor. Before that, the cursor drives the planning steps |
| U-2 | What is a dependency on, and what satisfies it? | On another package of the same Mission, by id. Satisfied when approved, done, or cancelled by an operator |
| U-3 | When is a step finished? | When the performer says `success` and the files exist. For `implement` and `review`, when no package still blocks the step. It is never entered again |
| U-4 | Do a step's declared moves restrict when a move may be made? | No. No move looks at the current step |
| U-5 | Which outcomes are shared? | Two for every kind of package, `done` and `canceled`. No unfulfilled ending |
| U-6 | How is evidence attached, and an override represented? | Evidence rides on a move; notes can be added without one. An override is `force` plus free text, and the tool sets it too |
| U-7 | What do guards bind, receive and do when they cannot run? | They are Core's code, tied to state classes and step names, over eleven fixed facts. "Cannot run" has several answers: the dependency check passes, the subtask and evidence checks refuse, the pre-review check passes |
| U-8 | How does a decision bind a running definition? | It does not. A recorded definition cannot be replaced by any command, though an edit to its files takes effect |
| U-9 | Who notices open or forgotten work? | Nobody is told. A silent holder keeps a checkout until someone moves the package. Some `doctor` commands report stale claims and open Ops when asked, and one harness gets a reminder about open Ops |
| U-10 | What does a research or documentation undertaking need? | A list of steps with files, and a step named `review` *(this page's reading of the acceptance rule)* |
| U-11 | How do the work, its attempts and its contributions each have standing? | One state for all three. Attempts are worked out afterwards from the log |

## 5. What a consumer meets today

These are observations, not a repair list and not gates. The Operator asked that such
findings serve "as evidence for Crossroads' assessment of the surviving execution
machinery" and not "prematurely commit us to repairing the surviving implementation"
([instruction, as relayed](./commission.md#the-operators-instruction-on-the-first-findings-as-relayed)).
The last column names work the research knows of; an empty
answer means none is known to it, not that none exists.

### Difficulties

| Observation | Evidence | On RC9 | Being changed elsewhere |
|---|---|---|---|
| **An unfamiliar Mission Type runs its steps and is refused at acceptance** unless a step is named `review`. `next` itself names `accept` as the next command | Two definitions written for this research, one rewritten from Core's test fixture (`field-survey`), and two that Open Packs ships, `research` and `documentation`. The shipped two were refused for path conventions and uncommitted files as well [Run] | Refused too, by another check | None known |
| **Some step names carry checks nobody declared.** A Mission with a step named `publish` could not go on even with the file present; the same is reported for `design` | `publish`: two runners, transcripts kept [Run]. `design`: one runner's account, no transcript kept (section 4) | A project's own type had no checks | None known. The [definition fields that would replace type-keyed rules](https://github.com/open-kitty/spec-kitty-charter/issues/838) are logged at Charter |
| **A change to the recorded definition is not noticed.** Its digest is not compared again, and the one drift check left in the engine cannot fire | [Run] for the edits taking effect; [Read] for the drift check | No digest is recorded | None known |
| **B1 refuses five of the six Mission Types shipped complete in Open Packs v0.3.0** | The lead's run covers `software-dev`; a delegate ran all six, and a second delegate repeated that. With the one key removed, all five load [Run] | Carried its own pack | [Core pull request 8406](https://github.com/open-kitty/spec-kitty/pull/8406), open and unmerged on 21 December (22:28 UTC), accepts and records the field, by its session's account. [Issue 8389](https://github.com/open-kitty/spec-kitty/issues/8389) would then use it |
| **The dependency guard can be walked round through `blocked`** | [Run] | The same | [Core issue 8382](https://github.com/open-kitty/spec-kitty/issues/8382) reports it |
| **`done` can be reached with nothing landed** on a Mission that uses one shared checkout | [Run], and the comparison re-read for this page | Same code [Read] | None known |
| **A landing made outside the tool cannot be recorded truthfully** | Four situations [Run] | Not run | The code names issue 4277 as open work on part of it |
| **One hand-added row with an unknown state makes a Mission unreadable**; no command repairs it. A delegate reports that `mission-type close --discard` still works; its scripted run timed out at the confirmation prompt, and only a backup ref left in the work copy shows a later run succeeding | [Run], except the last clause, which the kept transcript does not show | The same was found by [Event Horizon](../operation-event-horizon/findings.md) in earlier code | None known |
| **Step position of a Mission without work packages stays in one clone**, and its loss there is mostly silent | Two runners [Run] | Not run | None known |
| **The advice on a stale claim cannot be followed.** `doctor` says to move the package back to `planned`; that move is refused, with force too | [Run] | The same [Run] | None known |
| **An Op is described as governed and consults nobody** | [Run] | Governance text was attached | None known |

### Two guarantees behind these observations

The Operator asked that recorded-definition integrity and execution continuity be
examined "as substantive guarantees". What the evidence says about each:

| | Recorded-definition integrity | Execution continuity |
|---|---|---|
| **The guarantee** | Work runs from the definition it was established with, unchanged unless an authorised decision moves it ([E8](./needs-and-definition-semantics.md#6-what-must-come-from-whatever-carries-the-work-not-from-a-definition)) | After an interruption the work continues from where it stood, with no effect silently duplicated or lost (R1, E2) |
| **Who relies on it** | The performer, who is given its prompts. Acceptance, which reads from it what must exist. Anyone who later reads the work against its definition | A later session, another performer, or a second clone that takes the work up |
| **What holds it today** | Core never replaces a recorded copy. Changes to the project's supplied copy do not reach it. It is committed, so git shows an edit to whoever looks. Every call re-checks that it is well formed | With work packages: the committed log, under one lock. Without them: one clone's ignored directory, and a refusal when only part of it is lost |
| **What does not hold it** | Nothing compares the copy with its recorded digest, so a changed copy runs as if it were the original | Nothing committed is read to restore the step. The position returns to the first step and the record shows steps issued twice. No committed work was lost in the run |
| **Shown by** | Surface trace **[Run]** | State trace and the lead's check **[Run]** |

### What B1 does better than RC9

- **A project's own Mission Type is held to what it declares.** Its blocking output files
  must exist. On RC9 every step passed on the performer's word **[Run]**.
- **A field Core does not know, it refuses by name**, before anything is written **[Run]**.
  R10 asks for refusal in place of silent degradation. It is met for fields, and not for the
  four accepted parts or for extra files (section 3.2).
- **There is one way in.** A definition is supplied explicitly or obtained from Charter,
  never found, layered or defaulted to a bundled one, and the Mission keeps a copy with
  its origin **[Run]**.
- **Governance has one seam**, which never takes silence for "nothing applies"
  **[Run in part]**.
- **An older Mission can be brought along.** Upgrade stops for unfinished work and says
  which **[Run]**.

### What works and is strong

- **Writing the record.** One lock per Mission, whole-file writes read back, rollback
  that cuts only its own rows. Races produced one winner **[Run]**.
- **Consolidation.** It refuses before changing, verifies before deleting, and undoes
  only what nobody else moved. The conflict remedy it prints works, at the price of one
  more review **[Run]**. Two qualifications: it omits a step (the reopened package's subtask
  has to be marked done again), and only the review *prompt file* points the reviewer at the
  resolution. The range printed on screen does not show it.
- **Recovery after interruption** matches RC9: uncommitted work survives, the same
  performer resumes, a lost checkout is rebuilt **[Run]**.
- **Upgrade and salvage of an RC9 project** worked on copies: finished history unchanged,
  unfinished work carried to a landing **[Run]**.
- **Refusals carry a reason**, and most a next step. They are not always the right one: a
  move that skips several states is refused for a missing commit by one command and as
  illegal by another **[Run]**.

## 6. Where the sources disagree

Nothing here was reconciled silently.

| Subject | One source | Another | Which is later or better evidenced |
|---|---|---|---|
| Is the fold Core imports closed on state names? | [Supplying side](./supplying-side.md#which-entry-points-enforce-names-and-edges): first said that `diary.reduce` and `reduce_parsed` are both closed; it is now marked corrected | State trace: `reduce_parsed` folds unknown names when given rows already parsed | The trace is later and ran it: `reduce` is closed, `reduce_parsed` is not. The probe used three rows, two of them with unknown names |
| Which of Core's decisions rest on the open fold? | State trace: Core uses it "for its decisions" and the name-checking one "only to write `status.json`" | The code, read by a verifier and the lead, and again for this page: `materialize_snapshot`, which checks names, feeds the approved claim, review evidence, attestation, the Orchestrator's consolidation and the upgrade guard | The code. The trace overstated (section 3.8) |
| The record of removed tests | Pull request: 1,939 records, "each naming the guarantee, its consumers and the consequence of removal" | Places trace: 1,973 records; the three words together in 51 | The trace, re-counted for this page with the same result. A record may give a reason without those words, so the 51 is a word count, not a verdict on each |
| The stale-claim advice | [Clockwork](../operation-clockwork-2026-12/execution-traces.md#reproduction-with-the-released-rc9) read that the move back "needs force" | RC9 journeys and the progression trace: refused with force as well | The two runs |
| "Step guards, the plan check and acceptance's required files come from what the definition declares, not from a Mission Type id" | Pull request | Progression and surface traces: true that no type id is asked; but a code table keyed on step names is asked first, and declared files second | The traces ran it. The second half of the sentence holds; the first half holds in part |
| "Runs only from that copy" | Pull request | Surface trace: true of where Core reads; the copy's identity is not checked | Both, as qualified |
| Is there a drift refusal? | Progression trace: read the refusal text, did not trigger it | Surface trace: the check needs a file path, and is now given `…/mission-type#<digest>`, which is never one | The surface trace, by reading; the runs show only that edits take effect. The code agrees |
| What happens when a run's position is lost? | Surface trace: the Mission "restarted at its first step" | State trace: refused, "will not be silently restarted" | Both, for different losses. The lead's check ran three: a clone, the whole directory removed, and only the run's directory removed (section 3.6) |
| Does `upgrade --dry-run` mention Missions under way? | Journeys record, Part B: it "says nothing about the in-flight stop" | The same run's transcript: "In-flight Missions (…): a real run stops until you choose `--in-flight wait` or `--in-flight salvage`" | The transcript, read for this page; the code prints that line. Part B's statement is mistaken |
| How is an upgrade refused on the Mission's own branch? | State trace: `UPGRADE_ON_MISSION_BRANCH` | Journeys record: `UPGRADE_IN_FLIGHT_MISSIONS`, the same as from `main` | Both are in the code. The first is raised when a commit there would escape review, for example when no package is claimed or in progress; the journey had one in progress **[Read]** |
| Can any Mission without work packages be accepted on B1? | Journeys record: none can, "on either build" | This page: refused in every run, but `plan`, which has a `review` step, was refused only for path conventions and uncommitted files | Open. Nobody has shown one accepted, and nobody removed those two causes and tried again |
| Is a step's `role` used? | Progression trace lists it among what is executed | Surface trace: no consumer | The surface trace, which searched for readers |
| What importing the definition reader loads | Surface trace: 220 modules, 81,259 lines | Lead's re-measurement: 176 and 61,921 | Reconciled by the lead: the traces count the Events package (44 modules) as first-party and the lead's probe counts Core's own packages only. 176 + 44 = 220 |
| What importing the status store loads | State trace: 205 modules. Places trace: 336 to 403 for any landing module, counting imports made inside functions | Lead's: 161 | Different rules. Between 205 and 161 the difference is the Events package again (161 + 44 = 205); the lead ran one probe in both environments and got 161 in each |
| Uses of the state enumeration | Progression trace: 638 in 74 files | State trace: 619 in 72 | Different counting rules; the first is the full count |
| Files that differ, RC9 to pre-remediation `main` | Session's working note: 126 | This page, as first counted: 115 Python files | 113. The working note's figure is not reproducible and is withdrawn. Recounted by the lead with `git diff 5876f31f eacde182 -- src`: 132 files of all types (113 modified, 5 added, 12 deleted, 2 renamed), of which 113 are Python; 134 and 115 when a rename counts as a deletion and an addition |

## 7. Limits

**Not run.** A Charter service. An agent harness. The arrangements with a coordination
branch, one of which Core chooses by itself for larger Missions. Core's test suite as a
whole. A stop inside a consolidation. Two clones over a real remote. `next` told that a
step failed or is blocked.

**Thin.** Each run was made once, on a loaded machine, with two or three small packages in
one clone. Performers were scripts, not agents. Races were made for this purpose. The
builds shared one home directory, and some commands failed because of that and were
repeated.

**An editable build.** The runs used B1 installed from its source directory, not from a
packaged wheel. That makes `init` copy Core's own `.kittify/memory` notes into every new
project. The lead built a wheel of the same revision and its `init` does not **[Run]**. So
every project in this record made with the editable build carries those files. In the
lead's judgement the findings above do not depend on them; that was not tested run by run.

**Read selectively.** About a third of `consolidation`; `coordination` and `acceptance`
mostly through their module descriptions, which are their authors' claims. Pre-remediation
`main` through its source difference only.

**Not independent.** The four tracers and the journeys delegate share the lead's harness, model family and brief,
and were told what earlier operations had found. A verifier (profile
`reviewer-renata`), who is no more independent, checked the page against the sources; its
corrections are applied and the ones that change a statement are marked. This page adds no finding beyond the
size counts, the re-count of removed tests, and the source and transcript checks it names.

**Bias, as each trace states it.**

| Trace | Towards doubt about Core | Towards keeping it |
|---|---|---|
| Surface and intake | The failures come from definitions written to provoke them. Large import figures measure layout, not effort | Three unfamiliar definitions did run to their last step, and B1 checks more than RC9 |
| Progression and lifecycle | "The sequence is in the loop" is easy to overstate: the specific part is about ten functions and two tables | Issue numbers in comments read as earned value; many are repairs to this arrangement's own faults |
| State, Events, recovery | Briefed to find entanglement. Against it: Events' legality decides almost nothing | The same point: many lessons come from keeping a log in git branches |
| Places and landing | Went looking for guards that misfire, and did not ask what faults an alternative would have | 40,000 lines and eloquent comments invite respect for sunk cost |

**What this page cannot say.** Absence of recorded use means nothing for code a day old.
Follow-up changes ([pull request 8406](https://github.com/open-kitty/spec-kitty/pull/8406),
[issue 8389](https://github.com/open-kitty/spec-kitty/issues/8389)) come after B1. The later
composition is the subject of [operational viability](./operational-viability.md).

## Sources

- open-kitty/spec-kitty at `e7ad884e81fc68688d7131fc9a81c4669f154c2f` (B1), `5876f31f3ab1673f5182929af76f9cb31aa7e864`
  (RC9) and `eacde182c899cac434fd64e08293af5fe5b30e51` (pre-remediation `main`).
- open-kitty/spec-kitty-events: the package `12.0.0` that B1 locks, and the checkout at
  `174aec1947fb68a7b236a0bdbd96b9b496f34fe8` (`13.0.0`, unreleased).
- [Pull request 8393](https://github.com/open-kitty/spec-kitty/pull/8393): its body as
  merged, which is that Mission's account of itself.
- Statements about follow-up work are the accounts of the sessions responsible for it,
  received by message on 21 December, except where a run is named.
- The evidence listed at the top, and [the X-B record](./evidence/x-b-record.md).
