---
okf_version: "0.2"
title: "Operation Clockwork: implementation archaeology of Core and the Orchestrator"
description: "Whether Core and the Orchestrator are a suitable foundation for definition-driven execution and higher-level coordination: assessment, comparison, model, alternatives. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, core, orchestrator, mission-type, lifecycle, saving-grace, keystone]
related:
  - research/operation-clockwork-2026-12
  - research/operation-clockwork-2026-12/execution-traces
  - research/operation-clockwork-2026-12/original-commission
  - architecture/domain/operational-coordination
  - architecture/domain/work-packages-and-execution
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0009-discover-the-operational-capability-before-its-software-realisation
---

# Operation Clockwork: implementation archaeology of Core and the Orchestrator

*Research evidence, 20 December 2026. Evidence about existing software,
with candidate readings. Not architecture and not a decision. Core and
the Orchestrator were read from source at pinned commits; nothing from
the examined checkouts was installed, imported or run. No repository but
this one was changed. This is the second part of
[Operation Clockwork](./README.md): the part of the
[original commission](./original-commission.md) that the first record
did not cover.*

| Page | Holds |
|---|---|
| This page | The assessment, the comparison, a candidate model with scenarios, alternatives for existing machinery, findings for Operation Keystone, questions for the Architect, dissent and limits |
| [Core and the Orchestrator as they are](./execution-traces.md) | The evidence: the three states of Core, the traces hop by hop, the inventories, the Orchestrator, and earlier claims re-checked, each with its source reference |
| [The record](./README.md) | The first part: scale, recursion and the four external systems |

**Labels.** The commission asks to "Distinguish observed behaviour,
interpretation, hypothesis, candidate design and established
architectural direction."

| Label | Means |
|---|---|
| **[Observed]** | Read in source at a pinned commit by a delegate. The citation is on [the evidence page](./execution-traces.md). |
| **[Verified]** | Observed, and also re-read by the coordinating session at the pinned commit. |
| **[Interpretation]** | A reading of what was observed. The coordinating session's unless a delegate is named. |
| **[Hypothesis]** | Plausible and not established. Nothing was run. |
| **[Candidate design]** | Something that could be, offered for the Architect to judge. Not a proposal to build. |
| **[Direction]** | A statement of Wayfinder's, with the standing Wayfinder gives it: Decided, Candidate, open, or an accepted or proposed ADR. |
| **[Relayed]** | Received by message from the dispatcher. |

## Short answer

The commission's question: do the existing Core and Orchestrator
implementations "provide a suitable foundation for definition-driven
undertaking execution and higher-level operational coordination"?

**In part for the first, and not for the second.** All of it
**[Interpretation]**, from what is observed below.

- **Core sequences steps from a definition. It does not take its
  lifecycle from one.** At the centre of the "next" loop is a generic
  planner over a list of steps. Since current `main` a Mission can carry
  its own recorded definition, and on the Saving Grace lane that is the
  only source. The work-package lifecycle is another matter: one state
  machine, written in code, the same at all three states examined, with
  a second copy of its edge table in the Events package. No definition
  reaches it.
- **The Architect's suspicion of hard-coding holds for lifecycle
  semantics and holds in part for Mission Type behaviour.** The
  lifecycle is fixed in code throughout. Mission Type behaviour is
  mixed: step order and prompts follow the definition; guards for the
  four built-in types, the iteration over work packages and the commit
  gate follow literals in code.
- **Core has a general sequencing mechanism inside a software-
  development workflow.** It is not a general-purpose execution
  mechanism. A Mission Type with other step names gets ordering and
  prompts, and loses work packages, worktrees and gates unless it names
  a step `implement`.
- **Saving Grace removes the governance engine and leaves the execution
  machinery almost untouched.** About 150,000 lines go; the lifecycle
  code does not change at all. At the lane tip there is no Charter
  client, so a governed project cannot create a Mission there yet.
- **Little is reusable as it stands outside Missions and work
  packages.** The Op record is. The status log, the git primitives and
  the harness projection would be after separation from their Mission
  and work-package shape. Lanes, consolidation, review and the
  orchestrator API are tied to the incumbent workflow.
- **The Orchestrator is a foreground loop for one software-development
  Mission.** It is small, works through Core's programmatic interface,
  and holds no model of an undertaking beyond that. It decides a review
  from an agent's exit code and launches agents with autonomy flags
  that Core's interface bans. Its boundary with Core is a usable
  pattern. Its substance is not a foundation for coordination at other
  scales.
- **Higher-level coordination has no software foundation today, and
  the evidence does not show that it needs one.** What the Orchestrator
  does is already done in the Cloud Kitty arrangement by agent sessions
  and the operator, with no orchestration service.
- **What is missing for definition-driven execution is narrow and
  already recorded as future work**: a lifecycle read from a
  definition. The roadmap's future undertaking for definition-driven
  transition execution is where it belongs. Nothing here is a 4.0.0
  matter.

## 1. The commission and the unit of work

**The commission** is the original commission of Operation Clockwork,
recovered on 20 December and kept [as relayed](./original-commission.md).
The Operator authorised this part the same day: "Proceed with the
remaining implementation archaeology under Operation Clockwork, using
the original commission supplied below. Reuse the existing
investigations where their evidence remains applicable. Concentrate new
research on the current implementation, Saving Grace, the separate
Orchestrator repository and reconciliation with Keystone." And: "No new
implementation or 4.0.0 prerequisite is authorised." **[Relayed]**

**Unit of work: a governed Op.** **[Self-attested]** Spec Kitty Op
`01MA9TCW1S8FQW1KRD6B1GPB00` (profile `architect-alphonso`), on its own
branch. The released CLI 4.0.0rc9 was the operational instrument, kept
apart from the builds under examination: it was used for dispatch and
for loading profiles, and by one delegate for one read-only query
(`spec-kitty orchestrator-api contract-version`, which answered
`1.40.0`).

**What was read, pinned.** **[Verified]**

| What | Repository | State | Commit | Commit date |
|---|---|---|---|---|
| Core, released | `open-kitty/spec-kitty` | tag `v4.0.0rc9` ("rc9") | `5876f31f3ab1673f5182929af76f9cb31aa7e864` | 2026-12-16 |
| Core, current | the same | `main` | `0a610f50efd39932ee4ed68ebb7310f99f021088` | 2026-12-20 |
| Core, Saving Grace | the same | branch `kitty/mission-core-consumes-only-01MA3P9W-lane-a` ("the lane") | `059b20c3392b4ce73d38b8a5f3b52324fd5b1850` | 2026-12-20 |
| Saving Grace's specification, plan and research | the same | its planning branch | `4a6dea37` | 2026-12-20 |
| The Orchestrator | `open-kitty/spec-kitty-orchestrator` | default branch | `55df93b12bb8afea93ad1729681b8646685915eb` | 2026-12-18 |
| Intended architecture | Wayfinder | this branch's base | `a5602fc` and the two commits after it | 2026-12-20 |
| Operation Keystone | `open-kitty/spec-kitty-charter` | branch `op/keystone-charter-coherence` | `64f2002da` | 2026-12-20 |

**Saving Grace was in flight.** It is Core's Mission
`core-consumes-only-01MA3P9W`, unmerged, and its lane moved while this
was written. The pin is the lane as it stood at 13:20 UTC. The lane is
based on commit `bd614669`, not on current `main`, so the clean
comparison is rc9 against the lane. **[Verified]** Saving Grace was
read from its pushed branches only. No message was sent to its session.

**Guidance.** Wayfinder's `AGENTS.md` and
[ways of working](../../operations/ways-of-working.md) were applied by
reading them. `spec-kitty charter context` returns the tool's built-in
default here, since Wayfinder has established no Charter of its own.

## 2. Method, evidence standing and independence

**Evidence standing.** Source was read at pinned commits and diffed
between them. Nothing was executed, so every statement about behaviour
is a statement about what the code says. Wayfinder was read first, for
intent, and nothing about intent is inferred from the code.

**The squad** was commissioned by reference, as the commission asks:
each delegate was pointed at Open Packs'
`packs/foundation/procedures/adversarial-squad-deployment.procedure.yaml`
(at `780a158`) and at one common brief with the pins and the evidence
rules, loaded its own profile with the released CLI, and wrote a report
with a source reference per claim. **[Self-attested]**

| Work | Profile | What it read |
|---|---|---|
| The intent sheet: what Wayfinder intends, as fifteen tests the implementation can be held to | `architect-alphonso` | Wayfinder only, and Keystone's note |
| Mission Type loading, interpretation and the "next" loop, with traces | `python-pedro` | Core at the three states |
| The work-package lifecycle and every other lifecycle representation, with traces | `python-pedro` | Core at the three states; the Events package as installed with RC9 |
| The three-way delta, the module map and what survives Saving Grace | `python-pedro` | Core at the three states; Saving Grace's planning branch |
| The Orchestrator and its contract with Core | `researcher-robbie` | The Orchestrator; Core's programmatic interface at the three states |
| The evidence page | `scribe-sally` | The four source reports |
| Opposed review; verification | See [section 11](#11-dissent-and-what-the-review-changed) | The draft and its sources |

**First-hand checks.** The coordinating session re-read the load-bearing
claims of each source report at the pinned checkouts before using them.
Those are the statements marked **[Verified]** here and on the evidence
page. The rest is a delegate's observation.

**Independence, by relationship.** Every delegate was commissioned and
briefed by the coordinating session, on models of one family chosen for
the task. The source delegates worked apart, each on its own topic, and
did not see one another's reports; where two of them touched the same
code they agree, which is weak corroboration and no more. The intent
delegate read no source and the source delegates were not given its
sheet, so the comparison in section 5 was made after both were done.
The synthesis is one session's. Nobody outside the commissioning
arrangement has reviewed this page.

**Two disclosures.** One delegate saved a scratch copy of Keystone's
note outside its report file, against its brief, and deleted it. One
kept scratch tables in a working directory. Neither touched a
repository.

## 3. Core as it is

The evidence for this section is on
[the evidence page](./execution-traces.md). What follows is the
assessment the commission's section 2 asks for.

### 3.1 Three states, one execution engine

| | rc9 | `main` | The Saving Grace lane |
|---|---|---|---|
| Local governance engine (`src/charter`) | 77,678 Python lines **[Verified]** | 77,154 lines **[Verified]** | Absent **[Verified]** |
| Where a governance read goes | The local engine | A provider seam first, then the local engine | The provider seam only |
| A Charter client | None | None | None: the seam's one question always answers "client missing" **[Verified]** |
| A Mission's own recorded definition | No | Yes, opt-in (`runtime/next/mission_definition.py`) **[Verified]** | Yes, and the only source |
| The work-package lifecycle code | — | Identical to rc9 **[Verified]** | Identical to rc9 **[Verified]** |

**[Observed]** From rc9 to the lane, source loses about 153,000 lines
and gains about 3,800. What goes is the governance engine and what
hung on it: the glossary, the charter runtime, pack handling, step
contracts, calibration, provisioning. The execution packages (status,
lanes, consolidation, coordination, workspace, mission runtime) change
by a few lines.

**[Interpretation]** Saving Grace is what its name says for this
purpose. It moves one responsibility out and does not redesign
execution. Its specification says so: constraint C-005 is titled
"Lifecycle untouched" and reads "The work-package lifecycle stays
Core's one configured lifecycle (R-1)" **[Verified]**. Anything this
page finds about the lifecycle is therefore true before and after it.

**At the lane tip, a governed project stops at the door.**
**[Observed]** With no pointer to a provider, Core works ungoverned and
prompts carry no governance. With a pointer, creating a Mission is
refused, because Core "does not yet obtain inputs from a provider". The
client that would ask Charter is not on the lane. Keystone reports one
on two open pull requests, which were not read here
([section 9](#9-findings-for-operation-keystone)).

### 3.2 How a Mission Type is loaded, interpreted and bound

| Question (the commission's) | rc9 and `main` | The lane |
|---|---|---|
| Where definitions come from | The built-in pack and Python tables; on `main` also a definition the project supplies, copied into the Mission at creation | Only that copy, supplied by hand. There is no default and no provider input |
| What interprets them | A generic planner over a graph of steps **[Observed]** | The same planner, fed a strict sequence: dependencies between steps cannot be expressed **[Observed]** |
| What is definition-driven | Step order; prompts; on `main` the declared blocking outputs of a recorded definition | Step order; prompts; declared blocking outputs |
| What is fixed in code | Guards for the four built-in type ids, in a table of Python functions that takes precedence **[Verified]**; iteration over work packages, worktree allocation and commit gates, keyed on the step ids `implement` and `review`; several branches on the literal `software-dev`; aliases that map research and plan steps onto software-development templates | The same guard table **[Verified]**; the same step-id keys; fewer `software-dev` branches. "Code producing" now means "declares a step named `implement`" |
| What binds a running Mission to its definition | `meta.json` records the type's name. An absent type defaults to `software-dev` | The same, plus the copied definition directory. No source revision is recorded: no pack commit, no Charter revision. The copy is re-read on every call and can be edited **[Observed]** |

**[Interpretation]** Three things follow.

- **The planner is the general part.** It knows no step name. A
  definition with other steps is sequenced and prompted correctly.
- **The meaning of a step is not in the definition.** That a step
  iterates over work packages, needs a worktree or passes a commit gate
  follows from its name. A custom type gets none of it unless it names
  a step `implement`; reusing a built-in type id with other step names
  fails closed. **[Hypothesis]**, from reading: nothing was run.
- **Core's own note is wrong about itself.** Core's
  `docs/architecture/mission-type-resolution.md` says the state machine
  "holds no hardcoded per-type knowledge" **[Verified]**. The guard
  table and the `software-dev` branches contradict it at all three
  states.

### 3.3 The lifecycle: one machine, and nineteen other vocabularies

The commission asks to "Distinguish the nine-lane machine observed
during Event Horizon from other historical or incumbent lifecycle
representations." A delegate counted twenty representations in all.
**[Observed]** The ones that matter:

| Representation | What it is | From a definition? |
|---|---|---|
| **The work-package state machine** | An enumeration of eleven members, nine of them displayed lanes (`planned` to `canceled`) and two internal (`genesis`, `uninitialized`), with 29 allowed edges **[Verified]** for the enumeration | No. Written in code |
| **The Events package's copy** | Its own lane enumeration, edge table and validation, and a reducer. Core consults this table to decide whether a backward move is recorded as forced | No |
| **A lane order in the command line**, and an old five-lane chain kept by a migration | The same order a third and fourth time | No |
| **Mission-level lifecycle** | Seven states of a Mission as a whole | No |
| **Consolidation and acceptance phases** | The stages of landing | No |
| **`workflow.phases` in a Mission Type** | Descriptive phases in the type's own file | Yes, and descriptive only |
| **The "next" loop's steps** | The step sequence of section 3.2 | Yes |
| **Execution lanes** | Groups of worktrees. Another sense of the word "lane" | — |
| **Open Packs' `work-package.lifecycle.yaml`** | An authored lifecycle definition | It exists, and Core reads it at no state **[Verified]** |

**[Observed]** A transition is requested through the command line or
the programmatic interface, checked once against the state machine's
edges and guards, and appended atomically to the Mission's status log.
Review, rework, approval and "done" at merge are edges of that machine.
The two traces are on the evidence page, with every point where
legality is decided.

**[Interpretation]**

- **Event Horizon's finding stands, with one qualifier.** That Core
  decides "from one hard-coded machine of 11 state classes with no
  Mission Type input"
  ([findings](../operation-event-horizon/findings.md)) is true of the
  edges and guards at all three states. Whether a particular move goes
  through is also touched from outside the machine: the Events table
  sets the force flag on backward moves, and one edge
  (`in_progress` to `for_review`) passes a gate that depends on the
  Mission Type.
- **The lane is where the names live.** Roughly a dozen lists across
  the command line, merge, progress and the "next" loop repeat lane
  names. The Orchestrator repeats them again.
- **The machine is one fixed software-development lifecycle.** It is
  well factored, so replacing it is conceivable. It is not general: no
  other lifecycle can be supplied to it.

### 3.4 The hypothesis of hard-coding

The commission: "The Architect suspects considerable hard-coding of
lifecycle semantics and Mission Type behaviour. Investigate that
hypothesis rather than treating it as established fact."

| | Evidence for hard-coding | Evidence against |
|---|---|---|
| **Lifecycle semantics** | The state machine, its edges and guards are code, identical at three states. A copy sits in Events. Lane names recur in a dozen lists. An authored lifecycle file exists and nothing reads it. | None found at any state. Saving Grace's specification intends to *refuse* a definition that declares a work-package lifecycle; that refusal was not visible at the lane pin. |
| **Mission Type behaviour** | Guards for four type ids in a Python table that wins over a definition. Work-package iteration, worktrees and commit gates keyed on step names. Branches on `software-dev`. A missing type defaults to `software-dev`. | A generic planner. Recorded definitions on `main` and the lane that drive order, prompts and declared outputs. Fewer literals on the lane than at rc9: a delegate counted behavioural comparisons on the type falling from 7 to 4, and tables keyed by type from 7 to 3. |

**Verdict.** **[Interpretation]** The hypothesis is borne out for
lifecycle semantics and in part for Mission Type behaviour. The
direction of travel from rc9 to the lane is towards the definition for
sequencing and away from it for nothing; the lifecycle has not moved.

### 3.5 What survives Saving Grace, and what is reusable

A delegate's judgement, module by module, with its evidence on the
evidence page. **[Interpretation]**, the delegate's.

| | Capabilities |
|---|---|
| **Reusable as they are** | The Op record (its Mission reference is optional and it imports only kernel and git code); the kernel's primitives; the reader of a recorded definition; the provider seam, which is a contract only until a client exists |
| **Reusable after separation** from their Mission and work-package shape | The status log; git commit primitives; the machinery that projects guidance into a harness's native form; coordination, where worktree teardown is bundled with other things |
| **Tied to the incumbent workflow** | Consolidation; lanes; review; acceptance; decisions; workspace; the programmatic interface for orchestrators, whose verbs are named after software-development steps |

**[Observed]** None of these imports the governance engine on `main`.
What ties them is their shape, not governance.

**Wayfinder's separability checks** are five things a realisation can
be asked to do alone
([logical architecture](../../architecture/logical-architecture.md#five-separability-checks),
**Candidate**). Read against the lane **[Observed]**:

| Check | At the lane |
|---|---|
| Record an attempt without a Mission | Yes, as an Op |
| Incorporate a contribution without Mission bookkeeping | No |
| Retire a place without an incorporation | No for the coordination worktree; not established for lane worktrees |
| Write a coordination fact without writing the target | Yes for Missions; no for Ops, whose records are committed to the checked-out branch |
| Ask what applies without invoking work | Yes in structure. It can only answer "not established" or "client missing" |

**Ops and Missions are two stores.** **[Observed]** An Op is recorded
in `kitty-ops/` through one append routine, a Mission's work packages
in its own status log through another. They meet in one place. The
small end and the large end of the scale are recorded by parallel
code.

## 4. The Orchestrator as it is

**What it is.** **[Verified]** for the size, the contract floor and the
flags; the rest **[Observed]**. A Python command-line program of 4,125
source lines at version 0.1.3. A run is one foreground process that
polls every two seconds and launches agent subprocesses. It is not a
service. It reaches Core only through `spec-kitty orchestrator-api`,
and also commits in lane worktrees itself.

**What it does, against the commission's eight aspects.**

| Aspect | The Orchestrator | Core |
|---|---|---|
| Undertaking and execution representation | One Mission and its work packages, as Core reports them. Run state of its own that defers to Core's. No Objective, no Undertaking beyond the Mission | Missions, work packages, lanes, the status log |
| Delegation, scheduling and dispatch | Launches one of eleven agent tools per work package with a prompt | Decides which work package is next, through its dependency guard |
| Dependencies and concurrent execution | Follows Core's readiness; runs work packages in parallel up to a limit | The dependency graph and the claim |
| Progress observation and communication | Polls; a stall report; a console | The status log and read commands |
| Operator decisions and escalation | None in the loop. It never calls the decision verbs | Decision records; `answer-decision`, withdrawn on the lane |
| Recovery, cancellation and reconciliation | A run lock; timeouts; resume from its own state. `abort` records nothing and stops nothing | Stale-claim handling; takeover; consolidation |
| Native agent harness integration | A launcher table for eleven tools, each with an autonomy flag (`--dangerously-skip-permissions`, `--full-auto`, `--yolo`) | Projection of guidance into each harness's native form |
| Coordination across repositories, environments and instruments | None. One repository, one Mission, one host | None |

**The contract with Core.** **[Verified]** for the versions. Core
serves contract `1.40.0` at rc9 and `2.0.0` on `main` and the lane. The
Orchestrator checks only a floor of `1.3.0`, with no ceiling on the
major version, so it passes the handshake against all three.
**[Observed]** The eight verbs its loop uses exist with the same
options at all three states. It could therefore drive a Mission against
any of them, as far as reading shows.

**Where it and Core could disagree.** **[Observed]**, except as marked.

- **The review verdict is the Orchestrator's, and it is an exit code.**
  A review "passes" when the reviewer agent exits with zero. Core
  checks the shape of the verdict and cannot tell.
- **It goes from `in_review` straight to `done`**, never through
  `approved`, and every call carries one actor. **[Hypothesis]** Core's
  acceptance would then refuse the Mission as reviewed by its own
  implementer. Not run.
- **It counts `blocked` as finished.** Core's terminal lanes are `done`
  and `canceled`.
- **It declares a policy with no dangerous flags and passes the flags
  Core bans.** Core records the declaration and cannot check it.
- **Its closing message names a command that does not exist** at any of
  the three states (`spec-kitty merge --mission`) **[Verified]**, and
  its README documents a configuration file the code does not read
  **[Verified]**.

**Against Wayfinder's allocation.** **[Interpretation]**

- It carries part of *coordinating work* (who is asked, what follows a
  failure) and part of *performing work* (launching agents, committing
  their output). It leaves transition legality to Core, which is where
  Wayfinder puts it.
- It takes three decisions that Wayfinder gives to someone else: an
  acceptance, from a performer's own report ("What a performer reports
  is evidence. It is never authority to move on"); a level of autonomy,
  fixed for everyone; and what "complete" means.
- It needs no running service, and neither does the same coordination
  in Cloud Kitty, which
  [Operation Living Blueprint](../operation-living-blueprint-2026-12/README.md)
  records as carried by agent sessions, existing tools and the operator.
  The Operator has since said of that arrangement that it is
  "observational evidence, not a prescribed architecture" **[Relayed]**.

**One thing the commission expected and Wayfinder does not hold.** The
commission asks for "Forward Bearings, including the findings
concerning Orchestrator". Wayfinder's Forward Bearings record contains
none. **[Observed]** What Wayfinder holds on orchestration in Core is
in [Hidden Treasure](../hidden-treasure/README.md), on the programmatic
interface and its second landing executor. On the Orchestrator
repository it holds passing mentions only.

## 5. Responsibility and capability comparison

**The intended allocation**, as the commission's section 5 puts it and
as Wayfinder holds it. **[Direction]**

| The commission says | Wayfinder's statement | Standing |
|---|---|---|
| Open Packs authors reusable definitions | Authoring lifecycle definitions falls to the author of the recipe, and the Charter domain supplies them: "Mission Types specify or reference reusable Work Package lifecycles. Charter supplies applicable definitions for governed operation" | **Decided** (17 December) |
| Charter establishes and supplies definitions and governance | "Establish and supply applicable governance and definitions." | **Decided** (18 December) |
| Operational coordination and execution interprets definitions, determines progression and coordinates execution | "Execute undertakings and determine transition legality against the supplied executable definitions and applicable authority." | **Decided** (18 December). Wayfinder keeps *performing* work apart from coordinating it, and names "applicable authority"; the commission's line folds the first in and leaves the second out |
| Events records attributable facts and keeps record-level consistency | "Record attributed facts, preserve record integrity and establish consistency of recorded state." | **Decided** (18 December) |
| Wayfinder preserves architectural understanding | ADR-0001, ADR-0003 | Accepted |

**The implementation, held to the intent.** The intent delegate derived
fifteen tests from Wayfinder; the source delegates' reports answer
them. The tests are **[Interpretation]**; the answers are **[Observed]**
unless marked.

| Test | Intent it comes from | Core, at all three states unless said | The Orchestrator |
|---|---|---|---|
| Is the work-package state vocabulary taken from an authored definition? | "State vocabulary belongs to the authored lifecycle definition" (**Decided**) | No. An enumeration in Core and another in Events | No. It repeats Core's lane names |
| Does the transition decision take a definition as input? | "Operational coordination interprets the executable definition" (**Decided**) | No | Leaves it to Core |
| Are guards read from declarations on transitions? | D-1b: coordination interprets "transitions, guards, actions and applicable verification" (**Decided**) | No. Guards are code, per lane edge and per built-in type | — |
| Are terminal outcomes declared by the definition? | "favour declared terminal outcomes, defined per lifecycle by its definition" (**Decided**) | No. Fixed terminal lanes | Its own, which differ from Core's |
| Does behaviour branch on literal Mission Type identifiers? | The software-development lifecycle is one possible configuration (**Decided**) | Yes; fewer on the lane | The whole loop is the software-development flow |
| Is the consumed definition recorded with its provenance? | ADR-0007: its "identity, revision and provenance … must remain distinguishable" (Accepted) | In part. The type's name; on `main` and the lane a copy. No revision, and the copy is mutable | — |
| Does one executor serve governed and ungoverned supply, with no silent fallback? | ADR-0007, D-1a (Accepted) | rc9: local only. `main`: provider first with a local fallback. Lane: one path; governed creation refused | — |
| Does a Mission run with no provider, and are "none" and "unavailable" told apart? | "Standalone undertaking execution without requiring an active external service" (**Decided**) | Yes on the lane, with distinct outcomes | — |
| Does the Events library adjudicate legality on Core's path? | "Events must not independently determine whether an operational transition is permitted" (**Decided**) | In part. Its edge table decides whether a backward move is recorded as forced. Read in the Events version installed with RC9 only | — |
| Is an override an attributed, authorised decision? | "A Boolean force flag is not, in itself, evidence of authority" (**Decided**) | A force flag exists; rejection in review sets it from the Events table | — |
| Are work package and attempt kept apart, takeover explicit, nothing closed by age? | The five rules on silence, takeover and exclusivity (**Decided**) | Not established. Two things to check are on the evidence page | Timeouts end runs by age |
| Is "done" kept apart from acceptance and fulfilment? | Ending is not fulfilment (I-01) | Acceptance is a separate phase after `done` | No: an exit code is its approval and `blocked` is finished |
| Can dependencies be stated, including across Missions? | UCap-14 (**Candidate**) | Within a Mission, yes. Across Missions, a search by the coordinating session found no mechanism; not exhaustive | No |
| Does an orchestrator hold its own lifecycle or a second landing executor, or need a service? | "No compulsory central runtime orchestrator is implied" (**Decided**) | Core's interface has a second landing executor with no claim, gate or rollback, as Hidden Treasure found; its one known client does not call it | No service. Its own notion of complete |
| Can a work package be fulfilled through a further Mission? | INV-08 (**Candidate**); the Operator's answer 2 (**[Relayed]**) | A search by the coordinating session found no mechanism; not exhaustive | No |

**[Interpretation]** Read down the Core column: the responsibilities
are in the right place, and the definitions are not. Core decides
transitions, as intended. It decides them from its own code, where the
intent has it decide them from a supplied definition. That is one gap,
seen from six of the fifteen tests.

## 6. A candidate model for coordination at any scale

The commission asks for "a candidate conceptual model for
scale-independent undertaking coordination" and warns: "Do not
introduce a mandatory hierarchy, universal lifecycle vocabulary or
compulsory central coordination mechanism without demonstrating a
need." The [first record](./README.md#4-findings-on-the-domain) found
that the reference already holds one model. This section states it
compactly as a **[Candidate design]**, in Wayfinder's own terms, and
adds no concept.

**What stays the same at every scale.** **[Direction]**, each already
Decided or Candidate in the reference.

1. **One set of work semantics.** Intended work, attempts at it, what
   they contribute and what is decided about that, mean the same under
   any arrangement (**Decided**).
2. **A report is evidence.** It is never authority to move on
   (**Candidate**, INV-09).
3. **Ending is not fulfilment.** A lifecycle reaching its last state
   does not show that an Objective was met (I-01).
4. **Governance is consulted, and applies to every subject.**
5. **Facts are recorded; standing is decided.** The keeper of the
   record does not decide whether a move was legal (**Decided**).
6. **Silence, takeover and exclusivity** follow the five rules
   (**Decided**).

**Three relations between pursuits.** All three are in the reference.
None is a level.

| Relation | What it says | Who may bring it about |
|---|---|---|
| **Pursues** | An Undertaking pursues an Objective. Several may pursue one | Whoever may establish Undertakings |
| **Fulfils, by delegation** | A further pursuit fulfils a Work Package. Its outcome is evidence for that Work Package. It is an Undertaking of its own only where one was separately established, with "its own identity, objective and applicable authority" (the Operator's answer 2, **[Relayed]**) | Whoever holds the Work Package, within what was delegated to them |
| **Depends on** | One piece of work needs something of another, for ordering or for availability, and can release the need | Whoever coordinates the dependent work |

**What legitimately varies.** **[Direction]**

- **How the work is arranged**: planning depth, orchestration,
  concurrency, isolation, formality, durability, traceability
  (**Decided**: they vary independently).
- **What informs the arrangement**: nothing, a recipe, or an executable
  lifecycle definition (**Decided**: a Mission Type is not a
  prerequisite).
- **Who coordinates**: a person, an agent, a mechanism, or several.
- **What carries it out**: a person, an agent, deterministic software,
  an external orchestrator. All are realisations.
- **The state vocabulary**, which belongs to the definition where there
  is one.

**The six distinctions the commission names**, and where each stands.

| Distinction | In the reference | In Core |
|---|---|---|
| Objectives from the undertakings commissioned to fulfil them | Stated (**Decided** in part) | Absent. A Mission is the top unit |
| Reusable definitions from execution instances | Stated (**Decided**) | Present for sequencing: a definition, and a Mission's frozen step template. Absent for the lifecycle |
| Decomposition from delegation | Stated (page text, D-22; the Operator's answer 2) | Decomposition into work packages only. No delegation to a further pursuit was found |
| Lifecycle terminality from objective fulfilment | Stated (I-01) | Terminal lanes, then a separate acceptance. No Objective to fulfil |
| Operational state from recorded facts | Stated (**Decided**) | A status log of events and a snapshot reduced from it. The Events package also carries a copy of the rules |
| Recursive composition of instances from recursive execution of definitions | The first record, section 4.2 | Neither exists |

**[Interpretation]** The model needs no layer for "operation" or
"project". A project is a context. An operation, as this ecosystem
uses the word, is several Undertakings related by the three relations
above. What scale changes is how many relations there are and how much
must be remembered about them.

## 7. Scenarios

Five scenarios, chosen to cover the commission's four examples ("A
feature implementation, research undertaking, release operation and
multi-repository project") and its kinds of execution. Each is read
with the model, then against what exists. The second column is
**[Candidate design]**; the third is **[Observed]** or, where marked,
**[Interpretation]**.

| Scenario | In the model | What carries it today |
|---|---|---|
| **1. A bounded piece of work.** Someone asks an agent to correct stale statements on one page. | One act is Objective, Undertaking and Work Package. One attempt, one contribution, a disposition by whoever asked. No definition. | A governed Op: one record, no Mission. This is the one case the existing machinery carries without software-development assumptions. |
| **2. A feature implementation.** A governed Mission of the software-development type. | An Undertaking under an arrangement informed by an executable definition. Several Work Packages with dependencies; attempts by agents; review as a disposition by someone other than the performer. | Core, at all three states. This is what it was built for, and the fit is good. The Orchestrator can drive the middle of it. |
| **3. A research undertaking**, such as this one: a commission, several readers, a synthesis, an opposed review, a landing. | The same semantics. Work Packages are briefs. A different lifecycle: no code, no worktree, review that returns findings and not a verdict. | In part. Core's research type gets a step sequence and prompts, and its steps are mapped onto software-development templates by aliases at rc9 and `main`. Its work packages, if any, would go through the software-development lane machine. In practice this Operation ran as an Op, with the coordination carried by a session and its delegates. |
| **4. A multi-stage operation across repositories**, such as retiring one responsibility from one component while another component qualifies its replacement. | Several Undertakings pursuing one Objective, in different places, with dependencies between them ("this lands after that"). Each has its own arrangement and its own lifecycle. | No software. Dependencies across Missions were not found in Core, and the Orchestrator knows one repository and one Mission. In Cloud Kitty a dispatching session and the operator hold the relations, by messages ([Living Blueprint](../operation-living-blueprint-2026-12/README.md)). |
| **5. Recursive decomposition.** A release operation whose "qualify" Work Package is itself carried out as a Mission, under the same recipe or another. | The Mission fulfils the Work Package by delegation. Its outcome returns as evidence. It is a separate Undertaking only if someone established one. A person, an agent, software or an external orchestrator may carry either level. | Nothing. No mechanism for a work package to be fulfilled through a further Mission was found. Where it happens today, an actor holds the link. |

**[Interpretation]** Read down the third column. The existing
machinery carries scenario 2 well and scenario 1 simply. From scenario
3 onwards, what carries the work is an actor with guidance, which is
the provisional realisation that
[ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md)
recommends. The commission's sentence, that these cases "should not
intrinsically require four different orchestration models", is met
today in concept and by people and agents. It is not met by the
software, which has one model, for one of the four.

## 8. Alternatives for existing machinery

The commission asks for "alternatives for retaining, adapting,
composing, extracting, replacing or retiring existing machinery". For
each mechanism the table gives the alternatives that the evidence
leaves open. All of it is **[Candidate design]**. None is recommended
as a decision, none is commissioned, and none bears on 4.0.0.

| Mechanism | Alternatives | What bears on the choice |
|---|---|---|
| **The work-package state machine** | *Retain* as the software-development lifecycle, in code. *Adapt*: read the lane set, edges and guards per Mission from its recorded definition, with today's machine as the first definition. *Replace* with an interpreter of lifecycle definitions. | It is identical at three states and Saving Grace leaves it alone. The roadmap records a [future undertaking](../../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution) whose qualification "must demonstrate materially different lifecycles". A delegate lists what adapting would touch: about a dozen lists of lane names, and the Events table. **[Hypothesis]** |
| **The Events package's copy of the lane table** | *Retain* as a wire vocabulary. *Retire* its use in deciding a forced move. *Make it neutral* to state names. | "Events must not independently determine whether an operational transition is permitted" (**Decided**). Any change crosses the Events contract. Read at one Events version only. |
| **The planner and a Mission's recorded definition** | *Retain*. *Adapt*: record the definition's revision and source; stop re-reading a mutable copy; allow dependencies between steps again. | The general part of Core. ADR-0007 asks that the consumed definition's "identity, revision and provenance" stay distinguishable. |
| **Guard tables keyed by Mission Type, and behaviour keyed by step name** | *Retain* for the built-in types. *Replace* with guards and capabilities that the definition declares. *Retire* once definitions carry them. | Whether step and lifecycle semantics enter the packs and the service contract is Keystone's open decision D8. Until then, Core's conventions are the only place they exist. |
| **The Op record** | *Retain*. *Compose* with the status log, so that the small and the large end are recorded by one routine. | It is the one record usable without a Mission. Wayfinder's composability quality (D-12) is what two parallel stores fall short of. |
| **The provider seam** | *Retain*. It needs a client to be more than a contract. | The client is prospective, on pull requests not read here. |
| **Lanes, consolidation, review, acceptance, workspace** | *Retain* as the machinery of the software-development arrangement. *Extract* the git primitives beneath them. | Tied to their shape, not to governance. Nothing else needs them today. |
| **Core's programmatic interface for orchestrators** | *Retain* the envelope discipline and the version ledger. *Adapt*: one landing executor behind both doors. *Retire* the second landing verb. | Hidden Treasure gave these options on 11 December; they stand. The one known client does not use the second executor. |
| **The Orchestrator repository** | *Retain* as it is, for driving one software-development Mission. *Adapt*: correct what is stale, and take the review verdict from someone entitled to give it. *Keep as a reference* for the boundary between a driver and Core. *Retire*. | Its loop is the incumbent flow and its lane names are Core's. Its coordination is already carried in Cloud Kitty without it. ADR-0009: "Retaining the agentic realisation is legitimate. Understanding permits automation; it does not oblige it." |
| **Higher-level coordination** (scenarios 4 and 5) | *Retain* the agentic realisation and keep observing it. *Build* nothing yet. | "No compulsory central runtime orchestrator is implied" (**Decided**). The evidence for the agentic realisation is "one environment, about two days and one coordinating session". |

**What deserves to survive, what is missing, and what to build, if
anything.** The commission ends on that question. A candid answer,
**[Interpretation]**:

- **Deserves to survive:** the planner and the recorded definition; the
  Op record; the status log's append-and-reduce design; the provider
  seam; the envelope and version ledger of the programmatic interface;
  the Orchestrator's boundary with Core, as a pattern.
- **Is missing:** a lifecycle that comes from a definition; a record of
  which definition, at which revision, a Mission consumed; a client for
  the provider seam; any carrier for relations between Undertakings.
- **To build:** nothing that is not already recorded as future work.
  The first two gaps are the subject of the roadmap's future
  undertaking. The third is in flight. For the fourth, the evidence
  does not yet show that software is needed. In the commission's words,
  this investigated the clockwork and found no case for another clock
  factory.

## 9. Findings for Operation Keystone

The commission asks Clockwork to "Exchange findings with the Keystone
investigation" and to "Surface disagreements and missing conceptual
distinctions jointly", on six topics. Keystone ran in another
environment and had finished; its assessment is the note cited in
section 1. This section is written for it. The exchange is one-way
until Keystone's side answers. Clockwork changes nothing in Charter's
domain model or contracts.

Keystone's findings on Core were read from `main` at the same commit
as here (`0a610f50`) and from two pull-request heads and the Saving
Grace lane at an earlier tip. Clockwork read the lane at `059b20c3` and
did not read the pull requests.

| Topic | What Clockwork observed in Core | How it meets Keystone |
|---|---|---|
| **Undertaking and Mission Type definitions** | On the lane, a definition reaches Core only as a copy in the Mission, supplied by hand. Creating a Mission in a governed project is refused, and there is no Charter client at the lane tip. | Keystone reports a provider on pull requests #8334 and #8373 that asks Charter for the effective Mission Type, step and skeleton. The two are consistent if the client lives only on those pull requests. Worth confirming which branch carries what. |
| **Steps, actions and executable lifecycles** | Core reads a step sequence. It reads no lifecycle definition at any state, though Open Packs ships one. Saving Grace's specification intends to refuse a definition that declares one. | Keystone lists "Lifecycles declared, not run" as no discrepancy for Charter. From Core's side there is more to say: declared, not run, and not consumed by the only executor. This is Keystone's D8 seen from the consumer. |
| **Guard placement and interpretation** | For the four built-in types, guards are Python functions in Core that take precedence over what a definition declares. One lane edge passes a gate that depends on the type. | Keystone: "Guards declared, not run". Clockwork adds that for built-in types the declared guard is not what the executor evaluates. A missing distinction, below. |
| **Definition composition and references** | On the lane, steps run as a strict sequence. Dependencies between steps cannot be expressed, and the aliases and composition that rc9 had are gone. Core resolves no reference from one definition to another. | Keystone does not report on composition in Core. Nothing to reconcile; a gap to note before D8 is ruled. |
| **Contract representations and API boundaries** | The workspace pointer `.kittify/charter/charter-service.json` is what the provider seam reads. The programmatic interface is at contract `2.0.0` on `main` and on the lane; a delegate reports that the lane rewrites `main`'s `2.0.0` ledger entry where it could have added one, so two breaking changes would share a version. | The pointer confirms Keystone's K13 and bears on D7. The ledger observation is Core's own matter and is passed on separately. |
| **Definition revision, execution continuity and applicable governance** | A Mission records its type's name and, on `main` and the lane, a copy of the definition. It records no revision and no source. The copy is re-read on every call and can change under a running Mission. | Keystone lists "the recorded consumed definition (ADR-0007 I-1)" among what to preserve on Core's side, as prospective. At the lane pin the record falls short of that: no provenance, and not fixed. |

**Where Clockwork disagrees with Keystone, or would scope it
differently.**

1. **K13, on `code_producing`.** Keystone: "In Saving Grace's lane-a,
   `code_producing` is inferred from a step named `implement`." That
   holds on the lane. It should not be read back onto rc9 and `main`,
   where `code_producing` is a declared capability with a fallback
   table keyed by type, and what is inferred from step names is whether
   a step iterates over work packages. **[Observed]**, a delegate's.
2. **K13, on what a second executor would need.** Keystone names two
   pieces of knowledge "no contract owns": the workspace pointer and
   the executable meaning of step ids. Clockwork would add a third and
   a fourth: the work-package lifecycle, which no definition carries to
   Core at all, and the guards for built-in types.
3. **K11, on the size of the duplication.** Keystone's count of the
   local engine on `main`, 77,154 lines, is confirmed. **[Verified]**
   No disagreement.
4. **Phase 5 of Keystone's sequence**, which names an "R-1 lifecycle
   successor issue". In Wayfinder's roadmap "R-1" is the ruling on
   Core's release gate. The other sense is defined in Saving Grace's
   own specification, whose register has "R-1 (relayed by the
   dispatcher as the Operator's direction, 2026-12-18): no lifecycle
   transfer in 4.0" **[Verified]**, and Core's code on the lane speaks
   of "the lifecycle transfer (R-1)" **[Verified]**. Whether that
   register is where the second sense began was not established. The
   two registers need one name each.

**Conceptual distinctions that neither side yet has in one place.**
**[Interpretation]**

- **Step, state and lane.** A *step* of a Mission Type, a *state* of a
  lifecycle and a *lane* of a work package are three things. Core has
  the first from a definition and the third in code, and the second
  nowhere.
- **A guard declared, a guard evaluated, and a gate.** Charter declares
  guards. Core evaluates checks of its own. A gate on an edge is a
  third thing. Which of these a definition's "guard" is meant to be is
  not stated on either side.
- **What a step does**, as against what it is called. Whether a step
  iterates over work packages, produces code or needs a place to work
  is today a convention on its name.
- **Supplying a definition, recording the one consumed, and its
  provenance.** Three acts. Charter has the first by revision. Core has
  a copy for the second and nothing for the third.
- **An Op and a Mission** as two records of the same kind of thing.

## 10. Questions reserved for the Architect

None needs an answer before Core 4.0.0.

- **Q1. The lifecycle as a definition.** Is today's nine-lane machine
  to become the first lifecycle definition, read by an interpreter, or
  is it to be kept in code as the software-development lifecycle beside
  an interpreter for others? The roadmap's future undertaking leaves
  this open, and D-12 holds that "a lighter second path beside a heavy
  one" falls short of composability.
- **Q2. What a step means.** Should what a step *does* (iterates over
  work packages, produces code, needs a place) be declared by the
  definition, and so enter the packs and the service contract, or stay
  Core's convention? This is Keystone's D8, with the evidence from
  Core.
- **Q3. Binding a Mission to its definition.** What must a Mission
  record of the definition it consumed, and may that record change
  under running work? ADR-0007 and the open decision on work in flight
  both bear on it.
- **Q4. The Orchestrator repository.** Keep it as a driver for one
  Mission, keep it as a reference, or retire it? The same coordination
  is carried in Cloud Kitty by agent sessions.
- **Q5. A verdict asserted by a program.** May an outside program
  assert a review verdict through Core's interface on the strength of
  an agent's exit code, and under one actor for implementer and
  reviewer? Who may accept is the organisational domain's question.
- **Q6. The Events copy of the rules.** Is the lane table in the
  Events package a wire vocabulary only, or does its use in deciding a
  forced move fall under "Events must not independently determine
  whether an operational transition is permitted"?
- **Q7. One record for the small end and the large end.** Should an Op
  and a Mission's work be recorded by the same means?

**Observations passed on, not questions.** Five things read in Core
that belong to Saving Grace's reviewers or Core's maintainers. They
were read from code and not run, and are passed through the dispatcher
without comment to the Saving Grace session:

- the lane rewrites `main`'s `2.0.0` entry in the contract ledger;
- the specification's refusal of a definition that declares a
  work-package lifecycle was not visible at the lane pin;
- a test in the specification edits the project's copy of a
  definition, where the "next" loop re-reads the Mission's own;
- the path `planned` to `blocked` to `in_progress` appears to reach
  implementation without the claim and dependency checks;
- the doctor's advice for a stale claim names a move the state machine
  does not allow without force.

## 11. Dissent and what the review changed

*Pending: completed after the opposed review and the verification.*

## 12. Limits

- **Nothing was run.** Every statement about behaviour is a reading of
  source. Statements marked **[Hypothesis]** in particular were not
  tested.
- **Three commits, no history.** Core was read at three pinned commits
  from a shallow clone. How it came to be so was not read.
- **Saving Grace was moving.** The lane is pinned at one tip. Its
  specification was read on its planning branch at one commit. What is
  intended and not yet done is distinguished where a delegate could
  tell.
- **Pull requests #8334 and #8373 were not read.** The Charter client
  and provider that Keystone reports on them are outside this page.
- **The Events package** was read only in the version installed with
  RC9. `main` requires a later one.
- **The built-in Mission Type definitions** were read from the RC9
  wheel, since the pinned Open Packs commit was not at hand.
- **Two searches were the coordinating session's own and were not
  exhaustive**: for a mechanism by which a work package is fulfilled
  through a further Mission, and for dependencies across Missions.
- **Counts of literals** differ by what is counted. The evidence page
  gives each count with its method.
- **One session's synthesis**, from five delegates' reports, in an
  afternoon. The intent tests of section 5 are one delegate's
  derivation.
- **The Keystone exchange is one-way.** Keystone's side has not seen
  section 9.
