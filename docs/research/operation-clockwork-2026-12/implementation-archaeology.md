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
the examined checkouts was installed, imported or run. After the page
was written, two observations were tried with the released RC9 in a
scratch project
([section 13](#13-dispositions-received-after-the-page-was-written)). No
repository but this one was changed. This is the second part of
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
| **[Reproduced]** | Run by the coordinating session with the released RC9 in a scratch project, outside every examined repository. [Section 13](#13-dispositions-received-after-the-page-was-written). |
| **[Candidate design]** | Something that could be, offered for the Architect to judge. Not a proposal to build. |
| **[Direction]** | A statement of Wayfinder's, with the standing Wayfinder gives it: Decided, Candidate, open, or an accepted or proposed ADR. |
| **[Relayed]** | Received by message from the dispatcher. |
| **[Self-attested]** | The coordinating session's statement about its own conduct. |

## Short answer

The commission's question: do the existing Core and Orchestrator
implementations "provide a suitable foundation for definition-driven
undertaking execution and higher-level operational coordination"?

**For the first, in part, and less on the Saving Grace lane than in the
released RC9. For the second, no, and it is not shown that software is
what is missing.** All of it **[Interpretation]**, from what is observed
below.

- **The work-package lifecycle is fixed in code, and has been
  throughout.** One state machine, identical at the three states
  examined, with a second copy of its edge table in the Events package.
  No definition supplies its states, its edges or its guards.
- **Around that fixed lifecycle, RC9 had several partial,
  definition-driven layers.** An authored graph of steps with
  dependencies. Step contracts, as data, that said what a step does.
  A workflow that a Mission could select and a project could override,
  with declared initial and terminal actions. One lifecycle gate bound
  to its edge by pack data, through a registry of named handlers. A run
  template frozen and hashed per Mission.
- **The Saving Grace lane removes most of those layers, together with
  the governance engine they lived in or leaned on.** It is in flight,
  about a third done at the pin, and it says these are interim choices.
  At the pin the lane keeps the fixed lifecycle, runs steps as a strict
  sequence, and replaces the declared gate binding with a constant. In
  return it makes a definition recorded in the Mission the only source.
- **So the Architect's suspicion is borne out for lifecycle semantics,
  and in part for Mission Type behaviour at every state.** In some
  respects the lane at the pin is more fixed than RC9 was.
- **Core is a software-development tool with a general sequencer in
  it.** It is not a general-purpose execution mechanism. A Mission Type
  with other steps is ordered and prompted; it gets work packages,
  worktrees and gates only by naming a step `implement`, which is a weak
  form of declaration.
- **Several of Core's mechanisms are reusable; few are without
  separation** from their Mission and work-package shape.
- **The Orchestrator does what it says**, which is to drive the
  work-package loop of one software-development Mission. It is small,
  works through Core's programmatic interface, and is not a foundation
  for coordination at other scales, which it does not claim to be. It
  has defects that matter: a review "passes" on an agent's exit code,
  and it declares a policy with no dangerous flags while launching
  agents with autonomy flags, which Core records and cannot check.
  **[Relayed]** The Operator has since said of it: "It is not a 4.x
  commitment yet." So these are findings against the Orchestrator, not
  defects in a supported 4.0.0 journey.
- **Higher-level coordination has no software foundation today.**
  Whether it needs one is not shown either way. The only evidence about
  doing without is one short, unmeasured observation, whose own record
  includes a failure that a deterministic check would have prevented.
- **Two readings of the same evidence are both defensible**, and
  [section 8](#8-alternatives-for-existing-machinery) names them. This
  page does not choose. What follows from them is put to the Architect
  as [question Q1](#10-questions-reserved-for-the-architect): which
  definition-driven capabilities are required. What RC9 had is evidence
  for that question. It is not a list of things to bring back.

Nothing is proposed for building. One defect was reproduced with the
released RC9 after the page was written and, as the dispatcher relays
it, is filed at the Operator's instruction as
[open-kitty/spec-kitty#8382](https://github.com/open-kitty/spec-kitty/issues/8382)
([section 13](#13-dispositions-received-after-the-page-was-written)).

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
| Saving Grace's specification, plan and research | the same | its planning branch | `4a6dea3755d5fa456c2dd823bf5fbcc1f51232df` | 2026-12-20 |
| The Orchestrator | `open-kitty/spec-kitty-orchestrator` | default branch | `55df93b12bb8afea93ad1729681b8646685915eb` | 2026-12-18 |
| Intended architecture | Wayfinder | this branch's base | `a5602fc` and the two commits after it | 2026-12-20 |
| Operation Keystone | `open-kitty/spec-kitty-charter` | branch `op/keystone-charter-coherence` | `64f2002da1a1241fd57e33034a7aacec197c4e90` | 2026-12-20 |

**Saving Grace was in flight, and every statement about the lane is a
statement about one moment.** It is Core's Mission
`core-consumes-only-01MA3P9W`, unmerged. At the pin its planning status
showed four work packages approved, one in progress and six planned
**[Verified]**. Things this page reports as present or absent "on the
lane" may be on its plan and not yet reached; where a delegate could
tell, the page says so. The lane is based on commit `bd614669`, not on
current `main`, so the clean comparison is rc9 against the lane
**[Verified]**. Saving Grace was read from its pushed branches only. No
message was sent to its session.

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
| Opposed review | `randy-reducer` | The draft, the reports and the source |
| Verification | `reviewer-renata` | Both pages against their sources |

**First-hand checks.** The coordinating session re-read the load-bearing
claims of each report at the pinned checkouts before using them, and
re-read each blocking finding of the opposed review before acting on
it. Those are the statements marked **[Verified]**. The rest is a
delegate's observation.

**Independence, by relationship.** Every delegate was commissioned and
briefed by the coordinating session, on models of one family chosen for
the task. The source delegates worked apart, each on its own topic, and
did not see one another's reports. The intent delegate read no source.
The opposed reviewer read the finished draft and so was anchored on it
and on attack points the coordinating session chose; it read source
itself, went beyond those points, and found three errors of fact that
the draft's own delegates had recorded and the synthesis had dropped
([section 11](#11-dissent-and-what-the-review-changed)). That is
evidence of a real challenge and of the limit of one session's
synthesis. Nobody outside the commissioning arrangement has reviewed
this page.

## 3. Core as it is

The evidence for this section is on
[the evidence page](./execution-traces.md). What follows is the
assessment the commission's section 2 asks for.

### 3.1 Three states

| | rc9 | `main` | The lane, at the pin |
|---|---|---|---|
| Local governance engine (`src/charter`) | 77,678 Python lines **[Verified]** | 77,154 lines **[Verified]** | Absent **[Verified]** |
| Where a governance read goes | The local engine | For prompts, a provider seam first and then the local engine; `charter context` still reads the local engine | The provider seam only |
| A Charter client | None | None | None: the seam's one question always answers "client missing" **[Verified]** |
| The "next" loop (`src/runtime/next`) | — | +455 / −8 lines from rc9 **[Verified]** | +683 / −4,772 lines from rc9; its planner goes from 500 lines to 157 **[Verified]** |
| A Mission's own recorded definition | No | Yes, opt-in **[Verified]** | Yes, and the only source |
| The work-package lifecycle code | — | Identical to rc9 **[Verified]** | Identical to rc9 **[Verified]** |

**[Observed]** From rc9 to the lane, source loses about 153,000 lines
and gains about 3,800. Most of what goes is the governance engine and
what hung on it. The packages for status, lanes, consolidation,
coordination, workspace and mission runtime change by about two
hundred lines (+76 / −132) **[Verified]**.

**[Interpretation]** Two different things are true of Saving Grace, and
they should be kept apart.

- **It leaves the work-package lifecycle alone, by intent.** Its
  specification's constraint C-005 is titled "Lifecycle untouched" and
  reads "The work-package lifecycle stays Core's one configured
  lifecycle (R-1)" **[Verified]**. What this page finds about the
  lifecycle is true before and after it.
- **It cuts the sequencing engine deeply.** The "next" loop loses about
  4,800 lines. What goes with them is in section 3.2.

**At the lane tip, a governed project stops at the door.**
**[Observed]** With no pointer to a provider, Core works ungoverned and
prompts carry no governance. With a pointer, creating a Mission is
refused: Core "does not yet obtain inputs from a provider"
**[Verified]**. The client that would ask Charter is not on the lane.
Saving Grace's specification leaves it to two open pull requests
(#8333 and #8334, "untouched" by its constraint C-002 **[Verified]**),
which were not read here.

### 3.2 How a Mission Type is loaded, interpreted and bound

**What rc9 and `main` have.** **[Observed]**, with **[Verified]** where
marked.

- **A generic planner** over a graph of steps, which traverses whatever
  steps it is given.
- **Authored steps with dependencies**, so that the order is a graph and
  not only a list.
- **Step contracts as data.** A step's actions come from a contract
  file in the pack, run through an executor, before any fallback. The
  research type has its own steps and its own contracts.
- **A workflow a Mission can select.** Where a Mission's metadata names
  a workflow, Core loads it from the project's overrides first and the
  built-ins second, and composes it onto the template. A workflow
  declares its initial and terminal actions. **[Verified]** that the
  mechanism is in the "next" loop at rc9 and `main` and absent on the
  lane. No writer of the selection at Mission creation was found, so it
  is set by hand.
- **One lifecycle gate bound by pack data.** The review step's contract
  declares a gate on the edge `in_progress->for_review` and names its
  handler; Core looks the handler up in a registry. **[Verified]** in
  the pack shipped with RC9 and in Core's `GateBinding` at rc9 and
  `main`.
- **A frozen, hashed run template** per Mission, at every state.
- **And, fixed in code:** guards for the four built-in type ids, in a
  table of Python functions that takes precedence **[Verified]**;
  iteration over work packages, worktree allocation and commit gates
  keyed on the step ids `implement` and `review`; branches on the
  literal `software-dev`; a default to `software-dev` where a Mission
  names no type.

**What `main` adds.** A definition the project supplies, copied into
the Mission at creation, which drives order, prompts and declared
blocking outputs. **[Verified]** that the module exists at `main` and
the lane and not at rc9.

**What the lane has, at the pin.** **[Observed]**

- **The recorded definition is the only source.** It must be supplied
  by hand. There is no default and no provider input yet.
- **Steps run as a strict sequence.** Dependencies between steps cannot
  be expressed.
- **Step contracts, the aliases, workflow composition, audit steps and
  RACI are gone**, with the governance package.
- **The gate binding is a constant.** Core's own comment: "Before the
  deleted governance package went, a gate binding was declared on a
  mission step contract … Core keeps exactly that binding as a
  constant", and "This retention is interim" **[Verified]**.
- **"Code producing" is inferred** from a definition that declares a
  step named `implement`. At rc9 it was a declared capability with a
  fallback table keyed by type.
- **The guard table for the four built-in types is unchanged**
  **[Verified]**. The specification's FR-014 intends capabilities "with
  no table of type ids and no Core-held default" **[Verified]**; that
  work package was still planned.
- **Binding.** A content digest of the definition is recorded with the
  run **[Verified]**. No source revision is: no pack commit, no Charter
  revision. Prompts and blocking outputs are re-read from the Mission's
  copy on every call, and the copy can be edited. The specification
  assigns "provenance recording of a provider-supplied definition" to
  pull request #8334 **[Verified]**, which was not read.

**[Interpretation]**

- **The general part of Core is the planner, and it was more general at
  rc9.** At the lane's pin it traverses a list.
- **The meaning of a step was partly in data at rc9 and is in its name
  on the lane.** That a step iterates over work packages, needs a
  worktree or passes a commit gate follows from what it is called. That
  is an opt-in any definition can satisfy by naming, so it is a weak
  form of declaration and not an absence of one.
- **Core's own architecture note overstates.** Core's
  `docs/architecture/mission-type-resolution.md` calls the runtime
  "semi-prepared" and says it "holds no hardcoded per-type knowledge"
  **[Verified]**. The guard table and the `software-dev` branches are
  per-type knowledge, at all three states.

### 3.3 The lifecycle: one machine, and nineteen other vocabularies

The commission asks to "Distinguish the nine-lane machine observed
during Event Horizon from other historical or incumbent lifecycle
representations." A delegate counted twenty representations in all.
**[Observed]** The ones that matter:

| Representation | What it is | From a definition? |
|---|---|---|
| **The work-package state machine** | An enumeration of eleven members: nine displayed lanes (`planned` to `canceled`) and two internal ones (`genesis`, `uninitialized`), with 29 allowed edges. **[Verified]** for the enumeration | No. Written in code |
| **The Events package's copy** | Its own lane enumeration, edge table and validation, and a reducer. Core consults this table to decide whether a backward move is recorded as forced | No |
| **A lane order in the command line**, and an old five-lane chain kept by a migration | The same order a third and a fourth time | No |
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

- **Event Horizon's finding stands, with a qualifier.** That Core
  decides "from one hard-coded machine of 11 state classes with no
  Mission Type input"
  ([findings](../operation-event-horizon/findings.md)) is true of the
  edges and guards at all three states. Whether a particular move goes
  through is also touched from outside the machine: the Events table
  sets the force flag on backward moves, and the edge `in_progress` to
  `for_review` passes the gate of section 3.2.
- **The lane names live in many places.** About a dozen lists across
  the command line, merge, progress and the "next" loop repeat them.
  The Orchestrator repeats them again.
- **It is one fixed software-development lifecycle.** It is well
  factored, so replacing it is conceivable. No other lifecycle can be
  supplied to it.

### 3.4 The hypothesis of hard-coding

The commission: "The Architect suspects considerable hard-coding of
lifecycle semantics and Mission Type behaviour. Investigate that
hypothesis rather than treating it as established fact."

| | Evidence for hard-coding | Evidence against |
|---|---|---|
| **Lifecycle semantics** | The state machine, its edges and its guards are code, identical at three states. A copy sits in Events. Lane names recur in a dozen lists. An authored lifecycle file exists and nothing reads it. | At rc9 and `main`, one gate on one edge is bound by pack data through a registry of named handlers. Nothing lets a definition change lanes, edges or guards. On the lane the binding is a constant, marked interim. |
| **Mission Type behaviour** | Guards for four type ids in a Python table that wins over a definition. Work-package iteration, worktrees and commit gates keyed on step names. Branches on `software-dev`. A missing type defaults to `software-dev`. | A generic planner. At rc9 and `main`: an authored step graph, step contracts as data, a selectable workflow with declared terminals. On `main` and the lane: a recorded definition that drives order, prompts and declared outputs. Fewer type literals on the lane: a delegate counted behavioural comparisons on the type falling from 7 to 4, and tables keyed by type from 7 to 3. |

**Verdict.** **[Interpretation]** The hypothesis is borne out for
lifecycle semantics at every state. For Mission Type behaviour it holds
in part at every state, and the direction of travel is mixed:

- **towards the definition** for where a definition comes from (one
  recorded copy, no hidden default) and for prompts and declared
  outputs;
- **away from it**, on the lane at the pin, for step dependencies, for
  what a step does, for selecting a workflow, for binding a gate to an
  edge, and for declaring that a type produces code.

Saving Grace makes those removals on purpose and calls them interim:
they go because the governance package goes. That is not a criticism of
it. It is a fact the Architect may want to know before it lands
([question Q1](#10-questions-reserved-for-the-architect)).

### 3.5 What survives Saving Grace, and what is reusable

A delegate's judgement, module by module, with its evidence on the
evidence page. **[Interpretation]**, the delegate's, from imports and
shape. Nothing was reused to test it.

| | Capabilities |
|---|---|
| **Reusable as they are** | The Op record (its Mission reference is optional and it imports only kernel and git code); the kernel's primitives; the reader of a recorded definition; the provider seam, which is a contract only until a client exists |
| **Reusable after separation** from their Mission and work-package shape | The status log; git commit primitives; the machinery that projects guidance into a harness's native form; coordination; the registry of named gate handlers |
| **Tied to the incumbent workflow** | Consolidation; lanes; review; acceptance; decisions; workspace; the programmatic interface for orchestrators, whose verbs are named after software-development steps |

**[Observed]** None of these imports the governance engine on `main`.
**[Interpretation]** What ties them is their shape, not governance.

**Wayfinder's separability checks** are five things a realisation can
be asked to do alone
([logical architecture](../../architecture/logical-architecture.md#five-separability-checks),
**Candidate**). Read against the lane **[Observed]**:

| Check | At the lane |
|---|---|
| Record an attempt without a Mission | Yes, as an Op |
| Incorporate a contribution without Mission bookkeeping | No |
| Retire a place without an incorporation | No for the coordination worktree; not established for lane worktrees |
| Write a coordination fact without writing the target | Yes for Missions with a coordination topology; no for Ops, whose records are committed to the checked-out branch |
| Ask what applies without invoking work | Yes in structure. It can only answer "not established" or "client missing" |

**Ops and Missions are two stores.** **[Observed]** An Op is recorded
in `kitty-ops/` through one append routine, a Mission's work packages
in its own status log through another. They meet in one place.

## 4. The Orchestrator as it is

**What it says it is.** Its README: "Coordinates multiple AI agents to
autonomously implement and review work packages (WPs) in parallel."
**[Verified]** Wayfinder holds no intended design for it. It can be
held to the responsibility allocation and to Decided rules, not to a
list of features.

**Its standing.** **[Relayed]** The Operator, on 20 December, of its standing: "It is
not a 4.x commitment yet."
([Section 13](#13-dispositions-received-after-the-page-was-written).)
What this section finds is therefore held as findings against the
Orchestrator, and none is a defect in a supported 4.0.0 journey.
**[Observed]** Core's released documentation says otherwise: it calls
the external orchestrator "the supported automation model". That
discrepancy is listed in
[section 10](#10-questions-reserved-for-the-architect).

**What it is.** **[Verified]** for the size, the contract floor and the
flags; the rest **[Observed]**. A Python command-line program of 4,125
source lines at version 0.1.3. A run is one foreground process that
polls every two seconds and launches agent subprocesses. It is not a
service. It reaches Core only through `spec-kitty orchestrator-api`,
and also commits in lane worktrees itself.

**What it does, against the commission's eight aspects.**

| Aspect | The Orchestrator | Core |
|---|---|---|
| Undertaking and execution representation | One Mission and its work packages, as Core reports them. Run state of its own that defers to Core's. Nothing above the Mission | Missions, work packages, lanes, the status log |
| Delegation, scheduling and dispatch | Launches one of eleven agent tools per work package with a prompt | Decides which work package is next, through its dependency guard |
| Dependencies and concurrent execution | Follows Core's readiness; runs work packages in parallel up to a limit | The dependency graph and the claim |
| Progress observation and communication | Polls; a stall report; a console | The status log and read commands |
| Operator decisions and escalation | None in the loop. It never calls the decision verbs | Decision records; `answer-decision`, withdrawn on the lane |
| Recovery, cancellation and reconciliation | A run lock; timeouts; resume from its own state. `abort` records nothing and stops nothing | Stale-claim handling; takeover; consolidation |
| Native agent harness integration | A launcher table for eleven tools. Seven are launched with an autonomy flag; four pass none | Projection of guidance into each harness's native form |
| Coordination across repositories, environments and instruments | None. One repository, one Mission, one host | None |

**The contract with Core.** **[Verified]** for the versions. Core
serves contract `1.40.0` at rc9 and `2.0.0` on `main` and the lane. The
Orchestrator checks only a floor of `1.3.0`, with no ceiling on the
major version, so it passes the handshake against all three.
**[Observed]** The eight verbs its loop uses exist with the same
options at all three states. **[Interpretation]** As far as reading
shows, it could drive a Mission against any of them.

**Where it and Core could disagree.** **[Observed]**, except as marked.

- **The review verdict is the Orchestrator's, and it is an exit code.**
  A review "passes" when the reviewer agent exits with zero. Core checks
  the shape of the verdict and cannot tell.
- **It goes from `in_review` straight to `done`**, never through
  `approved`, and every call carries one actor. **[Hypothesis]** Core's
  acceptance would then refuse the Mission as reviewed by its own
  implementer. Not run.
- **It counts `blocked` as finished.** Core's terminal lanes are `done`
  and `canceled`.
- **Its policy declaration is not true of what it does.** It declares
  `dangerous_flags=[]` and launches seven of its eleven agent tools
  with `--dangerously-skip-permissions`, `--full-auto` or `--yolo`
  **[Verified]**. Core rejects a *declared* policy that contains those
  flags **[Verified]**; it has no reach over what a provider actually
  passes. So Core records a declaration it cannot check.
- **Its closing message names a command that does not exist** at any of
  the three states (`spec-kitty merge --mission`) **[Verified]**, and
  its README documents a configuration file the code does not read
  **[Verified]**.

**Against Wayfinder's allocation.** **[Interpretation]**

- It carries part of *coordinating work* (who is asked, what follows a
  failure) and part of *performing work* (launching agents, committing
  their output). It leaves transition legality to Core, which is where
  the Decided direction puts it.
- Read against a **Candidate** statement ("What a performer reports is
  evidence. It is never authority to move on"), its review step treats
  a performer's own exit as an acceptance. It also fixes one level of
  autonomy for every run, and has its own notion of "complete".
- It needs no running service.

**The comparison with Cloud Kitty is limited.** Cloud Kitty's
dispatcher and landers coordinate Ops, reviews and landings across
repositories, by messages and the operator. The Orchestrator runs
implement-and-review loops over the work packages of one Mission, with
retries and timeouts. These are different work at a different grain,
so the one does not show that the other is unneeded. The Operator has
said of the Cloud Kitty arrangement that it is "observational evidence,
not a prescribed architecture" **[Relayed]**.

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

**The implementation, read beside the intent.** The intent delegate
derived fifteen tests from Wayfinder; the source reports answer them.
The tests are **[Interpretation]**. The answers are **[Observed]**
unless marked. The first table holds tests that rest on Decided or
Accepted direction. The second holds tests that rest on Candidate or
relayed statements, which are reference points and not requirements.

*Tests resting on Decided or Accepted direction.*

| Test | Direction it comes from | Core | The Orchestrator |
|---|---|---|---|
| Is the work-package state vocabulary taken from an authored definition? | "State vocabulary belongs to the authored lifecycle definition" | No, at all three states. An enumeration in Core and another in Events | No. It repeats Core's lane names |
| Does the transition decision take a definition as input? | "Operational coordination interprets the executable definition" | No, at all three states | Leaves it to Core |
| Are guards read from declarations on transitions? | Coordination interprets "transitions, guards, actions and applicable verification" | rc9 and `main`: one gate bound to one edge by declaration; otherwise code. Lane: code | — |
| Are terminal outcomes declared by the definition? | "favour declared terminal outcomes, defined per lifecycle by its definition" | For work packages, no: fixed terminal lanes. For a selected workflow at rc9 and `main`, yes | Its own, which differ from Core's |
| Does behaviour branch on literal Mission Type identifiers? | The software-development lifecycle is one possible configuration | Yes at all three states; fewer on the lane | The whole loop is the software-development flow |
| Is the consumed definition recorded with its provenance? | ADR-0007: its "identity, revision and provenance … must remain distinguishable" | In part. A frozen, hashed run template at every state; on the lane a content digest. No source revision; a mutable copy re-read on each call. Source provenance is assigned to a pull request not read here | — |
| Does one executor serve governed and ungoverned supply, with no silent fallback? | ADR-0007, D-1a | rc9: local only. `main`: provider first with a local fallback. Lane: one path; governed creation refused for now | — |
| Does a Mission run with no provider, and are "none" and "unavailable" told apart? | "Standalone undertaking execution without requiring an active external service" | Yes on the lane, with distinct outcomes | — |
| Does the Events library adjudicate legality on Core's path? | "Events must not independently determine whether an operational transition is permitted" | In part. Its edge table decides whether a backward move is recorded as forced. Read in one Events version only | — |
| Is an override an attributed, authorised decision? | "A Boolean force flag is not, in itself, evidence of authority" | A force flag exists; rejection in review sets it from the Events table | — |
| Are takeover and exclusivity explicit, with nothing closed by age? | The five rules on silence, takeover and exclusivity | Not established. Two things to check are on the evidence page | Timeouts end runs by age |
| Does an orchestrator hold its own lifecycle or a second landing executor, or need a service? | "No compulsory central runtime orchestrator is implied" | Core's interface has a second landing executor with no claim, gate or rollback, as Hidden Treasure found; its one known client does not call it | No service. Its own notion of complete |

*Reference points resting on Candidate or relayed statements.*

| Reference point | Where it comes from | Core | The Orchestrator |
|---|---|---|---|
| Is "done" kept apart from acceptance and fulfilment? | Ending is not fulfilment (I-01) | Acceptance is a separate phase after `done` | An exit code is its approval, and `blocked` counts as finished |
| Can dependencies be stated across Missions? | UCap-14 (**Candidate**) | Within a Mission, yes. Across Missions, a search by the coordinating session found no mechanism; not exhaustive | No |
| Can a work package be fulfilled through a further Mission? | INV-08 (**Candidate**); the Operator's answer 2 (**[Relayed]**) | A search by the coordinating session found no mechanism; not exhaustive | No |

**[Interpretation]** Read down the first table. The responsibilities
sit where the direction puts them: Core decides transitions, Events
records. What differs is the source of the decision. The direction has
coordination decide from a supplied definition; Core decides from its
own code. That one gap accounts for the first five rows.

## 6. A candidate model for coordination at any scale

The commission asks for "a candidate conceptual model for
scale-independent undertaking coordination" and warns: "Do not
introduce a mandatory hierarchy, universal lifecycle vocabulary or
compulsory central coordination mechanism without demonstrating a
need." The [first record](./README.md#4-findings-on-the-domain) found
that the reference already holds one model. This section restates and
arranges it as a **[Candidate design]**. It is thin by intent: the
research found nothing to add.

**What stays the same at every scale.** **[Direction]**

1. **One set of work semantics.** Intended work, attempts at it, what
   they contribute and what is decided about that, mean the same under
   any arrangement (**Decided**).
2. **A report is evidence**, never authority to move on (**Candidate**,
   INV-09).
3. **Ending is not fulfilment** (I-01).
4. **Governance is consulted**, and applies to every subject.
5. **Facts are recorded; standing is decided.** The keeper of the
   record does not decide whether a move was legal (**Decided**).
6. **Silence, takeover and exclusivity** follow the five rules
   (**Decided**).

**How pursuits connect.** The reference has three ways, each in its own
place. None is a level.

| Connection | What the reference says | Standing |
|---|---|---|
| An Undertaking **pursues** an Objective | "One Objective may motivate several Undertakings" | **Candidate** |
| A further pursuit **fulfils** a Work Package | "A Work Package may delegate its fulfilment to a further pursuit … The outcome of the delegated pursuit is evidence for the delegating Work Package." Whether that pursuit is "an Undertaking, a nested arrangement or an attempt" is left to solution design | **Candidate** (INV-08); open |
| One piece of work **depends on** another | An ordering dependency or an availability dependency, which can be established, changed and discharged | **Candidate** (UCap-14) |

On the second, the Operator's answer of 20 December reads, in full:
"Delegation of an activity does not intrinsically establish a new
undertaking. A separately established undertaking has its own identity,
objective and applicable authority. Preserve the possibility of
recursive composition without imposing it universally." **[Relayed]**
It says what delegating does not do. It does not say which of the three
readings on the worklist is right, and this page does not either.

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
  is one (**Decided**).

**The six distinctions the commission names.**

| Distinction | In the reference | In Core |
|---|---|---|
| Objectives from the undertakings commissioned to fulfil them | Stated | Absent. A Mission is the top unit |
| Reusable definitions from execution instances | Stated (**Decided**) | Present for sequencing: a definition, and a Mission's frozen step template. Absent for the lifecycle |
| Decomposition from delegation | Stated (page text; the Operator's answer 2) | Decomposition into work packages only. No delegation to a further pursuit was found |
| Lifecycle terminality from objective fulfilment | Stated (I-01) | Terminal lanes, then a separate acceptance. No Objective to fulfil |
| Operational state from recorded facts | Stated (**Decided**) | A status log of events and a snapshot reduced from it. The Events package also carries a copy of the rules |
| Recursive composition of instances from recursive execution of definitions | The first record, section 4.2 | Neither exists |

**What this does and does not show.** **[Interpretation]**

- **The evidence is consistent with shared *semantics* across scales.**
  The reference states them, and nothing read in Core contradicts them.
- **It is silent on whether one *orchestration model* across scales is
  desirable.** The commission holds that a feature implementation, a
  research undertaking, a release operation and a multi-repository
  project "should not intrinsically require four different orchestration
  models". This research did not test that. A release operation, which
  is irreversible and heavy with gates, and a research undertaking,
  which diverges and whose reviews return findings, may legitimately be
  coordinated differently under the same semantics. Forcing one model
  would tax the common case, which Core serves well.
- **A project needs no layer.** The reference: "A Project is a context
  in which related Objectives and Undertakings are situated. It is not
  a level every Undertaking must have."

## 7. Scenarios

Five scenarios, covering the commission's four examples and its kinds
of execution. The second column is **[Candidate design]**. The third is
**[Observed]**, except the one sentence marked.

| Scenario | In the model | What carries it today |
|---|---|---|
| **1. A bounded piece of work.** Someone asks an agent to correct stale statements on one page. | One act is Objective, Undertaking and Work Package. One attempt, one contribution, a disposition by whoever asked. No definition. | A governed Op: one record, no Mission. The one case the existing machinery carries without software-development assumptions. |
| **2. A feature implementation.** A governed Mission of the software-development type. | An Undertaking under an arrangement informed by an executable definition. Several Work Packages with dependencies; attempts by agents; review as a disposition by someone other than the performer. | Core, at all three states. **[Interpretation]** This is what it was built for, and it fits. The Orchestrator can drive the middle of it. |
| **3. A research undertaking**: a commission, several readers, a synthesis, an opposed review, a landing. | The same semantics. Work Packages are briefs. A different lifecycle: no code, no worktree, review that returns findings and not a verdict. | At rc9 and `main`, Core's research type has its own steps and its own step contracts, run before any fallback onto software-development templates. On the lane those contracts are gone. At every state its work packages, if any, would go through the software-development lane machine. **[Self-attested]** This Operation ran as Ops, with the coordination carried by a session and its delegates. |
| **4. A multi-stage operation across repositories**, such as retiring one responsibility from one component while another component qualifies its replacement. | Several Undertakings pursuing one Objective, in different places, with dependencies between them. Each has its own arrangement and its own lifecycle. | No software. Dependencies across Missions were not found in Core, and the Orchestrator knows one repository and one Mission. In Cloud Kitty a dispatching session and the operator hold the links, by messages ([Living Blueprint](../operation-living-blueprint-2026-12/README.md)). |
| **5. Recursive decomposition.** A release operation whose "qualify" Work Package is itself carried out as a Mission. | The Mission fulfils the Work Package by delegation, and its outcome returns as evidence. | Nothing. No mechanism for a work package to be fulfilled through a further Mission was found. Where it happens today, an actor holds the link. |

**The same work under four kinds of execution.** The commission lists
"Human, agentic, deterministic and externally orchestrated execution".
For scenario 2:

| Carried out by | What stays the same | What Core assumes today |
|---|---|---|
| A person | The Work Package, the attempt, the review by another | Nothing prevents it. The commands are the same |
| An agent in a harness | The same | Guidance projected into the harness's native form |
| Deterministic software | The same, with the software as the performer | The programmatic interface; a verdict whose basis Core cannot check |
| An external orchestrator | The same, with the orchestrator starting and watching | The programmatic interface. The first record's findings on what such a tool may and may not do apply ([section 4.3](./README.md#43-execution-instrument-is-not-a-term-of-the-reference)) |

**[Interpretation]** The existing software carries scenario 2 well and
scenario 1 simply. From scenario 3 onwards, what carries the work is an
actor with guidance. The commission's sentence about four orchestration
models is met in concept and by people and agents. It is not met by the
software, which has one model, for one of the four. Whether it should
be is the open matter of section 6.

## 8. Alternatives for existing machinery

The commission asks for "alternatives for retaining, adapting,
composing, extracting, replacing or retiring existing machinery". All
of it is **[Candidate design]**. None is recommended as a decision,
none is commissioned, and none bears on 4.0.0.

| Mechanism | Alternatives | What bears on the choice |
|---|---|---|
| **The work-package state machine** | *Retain in code*, as an interim only. *Adapt*: read the lane set, edges and guards per Mission from its recorded definition, with today's machine as the first definition. *Replace* with an interpreter of lifecycle definitions. | The direction is **Decided**: the roadmap records a [future undertaking](../../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution) for "definition-driven state-transition execution and retirement of the incumbent hard-coded machinery", whose qualification "must demonstrate materially different lifecycles". What is open is the order and the first definition. A delegate lists what adapting would touch: about a dozen lists of lane names, and the Events table. **[Hypothesis]** |
| **The Events package's copy of the lane table** | *Retain* as a wire vocabulary. *Retire* its use in deciding a forced move. *Make it neutral* to state names. | "Events must not independently determine whether an operational transition is permitted" (**Decided**). Any change crosses the Events contract. Read at one Events version only. |
| **The planner** | *Retain*. *Provide* dependencies between steps, by any means, if they are required ([Q1](#10-questions-reserved-for-the-architect)). | The general part of Core. At the lane's pin it runs a strict sequence. |
| **Step contracts, selectable workflows and the declared gate binding** (rc9 and `main`) | *Let them go* with the governance package, as the lane does. *Source* what a step does, which workflow applies and which check runs on which move from definitions that Charter supplies, for whichever of these is required ([Q1](#10-questions-reserved-for-the-architect)). *Keep* the registry of named handlers as the seam for the second. | They are what RC9 had of a definition-driven executor, and they lived in the package Saving Grace removes. The lane marks its replacements interim. |
| **A Mission's recorded definition** | *Retain*. *Adapt*: check the recorded digest against drift; stop re-reading a mutable copy. | ADR-0007 asks that the consumed definition's "identity, revision and provenance" stay distinguishable. Source provenance is assigned to a pull request not read here. |
| **Guard tables keyed by Mission Type, and behaviour keyed by step name** | *Retain* for the built-in types, as an interim. *Replace* with what the definition declares. | Saving Grace's FR-014 intends the second for capabilities. Whether step and lifecycle semantics enter the packs and the service contract is Keystone's open decision D8. These checks are Core's to retire, not Charter's to own. |
| **The Op record and the status log** | *Retain* both. *Compose*: one routine for the small and the large end. | The Op record is the one usable without a Mission. Two parallel stores fall short of Wayfinder's composability quality (D-12). |
| **The provider seam** | *Retain*. It needs a client to be more than a contract. | The client is on pull requests not read here. |
| **Lanes, consolidation, review, acceptance, workspace** | *Retain* as the machinery of the software-development arrangement. *Extract* the git primitives beneath them. | Tied to their shape, not to governance. |
| **Core's programmatic interface for orchestrators** | *Retain* the envelope discipline and the version ledger. *Adapt*: one landing executor behind both doors. *Retire* the second landing verb. | Hidden Treasure gave these options on 11 December; they stand. The one known client does not use the second executor. |
| **The Orchestrator repository** | *Retain* as a driver for one software-development Mission. *Adapt*: correct what is stale; make the policy declaration true; take the review verdict from someone entitled to give it. *Keep as a reference* for the boundary between a driver and Core. *Retire*. | It does what it says. Its loop is the incumbent flow and its lane names are Core's. **[Relayed]** The Operator: "It is not a 4.x commitment yet." |
| **Higher-level coordination** (scenarios 4 and 5) | *Retain* the agentic realisation and keep observing it. *Extract* a deterministic check where one failure has already shown the need. *Build* nothing more yet. | "No compulsory central runtime orchestrator is implied" (**Decided**). Living Blueprint: "No coordination capability was measured", and one landing that "broke `main`" is recorded there as a candidate for a deterministic realisation. Neither need nor sufficiency of software is shown. |

**What deserves to survive, what is missing, and what to build, if
anything.** The commission ends on that question. **[Interpretation]**

- **Deserves to survive:** the planner; the recorded definition with
  its digest; the frozen, hashed run template; the registry of named
  gate handlers; the Op record; the status log's append-and-reduce
  design; the provider seam; the envelope and version ledger of the
  programmatic interface; the Orchestrator's boundary with Core, as a
  pattern.
- **Is missing**, with where each is recorded:
  - a lifecycle that comes from a definition (the roadmap's future
    undertaking);
  - a declared account of what a step does (Keystone's open D8; Saving
    Grace's FR-014 in part);
  - dependencies between steps, on the lane at the pin (not recorded
    anywhere found);
  - a client for the provider seam (in flight, on pull requests);
  - a source revision for the consumed definition (assigned to a pull
    request; not verified);
  - one record for Ops and Missions (not recorded anywhere found);
  - any carrier for links between Undertakings (the open cartography of
    higher-level coordination).
- **To build:** nothing is proposed. Most of the list has a home
  already. Two items do not, and both are small.

**Two readings of the same evidence.** Both are defensible, and the
difference matters for what comes after Saving Grace.

- **The harsher reading.** Core is a software-development tool. Its few
  definition-driven layers lived in the governance package and are
  being deleted. It should not be looked to as the seed of a general
  mechanism, and the future undertaking should start from the
  definition contract, not from Core.
- **The kinder reading.** RC9 already had most of the parts of a
  definition-driven executor: an authored step graph, step contracts as
  data, workflows with declared terminals, edge gates bound by
  declaration to registered handlers, frozen and hashed run templates.
  It lacked a declared lane set and edges. On this reading the lane
  removes parts that a future undertaking could have built from.

This page does not choose. That RC9 had a part does not show that the
part is required: that is
[question Q1](#10-questions-reserved-for-the-architect). By the
Operator's disposition of 20 December
([section 13](#13-dispositions-received-after-the-page-was-written)),
discrepancies and candidate limitations are held until the research has
landed and can be assessed against Keystone and the intended domain
allocation.

## 9. Findings for Operation Keystone

The commission asks Clockwork to "Exchange findings with the Keystone
investigation" and to "Surface disagreements and missing conceptual
distinctions jointly", on six topics. Keystone ran in another
environment and had finished; its assessment is the note cited in
section 1. This section is written for it. The exchange is one-way
until Keystone's side answers. Clockwork changes nothing in Charter's
domain model or contracts, and nothing here asks Charter to
accommodate Core's incumbent implementation.

Keystone read Core's `main` at the same commit as here (`0a610f50`)
and two pull-request heads (#8334 and #8373), and refers to Saving
Grace's lane without pinning a commit. Clockwork read the lane at
`059b20c3` and did not read the pull requests.

| Topic | What Clockwork observed in Core | How it meets Keystone |
|---|---|---|
| **Undertaking and Mission Type definitions** | On the lane, a definition reaches Core only as a copy in the Mission, supplied by hand. Creating a Mission in a governed project is refused for now. No Charter client at the lane tip. | Agreement, with a scope note. Keystone reports a provider on pull request #8373 that asks Charter for the effective Mission Type, step and skeleton. Saving Grace's specification leaves #8333 and #8334 untouched. |
| **Steps, actions and executable lifecycles** | Core reads a step sequence. It reads no lifecycle definition at any state, though Open Packs ships one. Saving Grace's specification intends to refuse a definition that declares one; that work package was still planned. | Agreement. Keystone's D8 already asks whether "step and lifecycle semantics enter the packs and service contract". Clockwork supplies the consumer's side: the only executor does not read a lifecycle. |
| **Guard placement and interpretation** | For the four built-in types, guards are Python functions in Core that take precedence over what a definition declares. At rc9 and `main` one gate is bound to one edge by pack data. | An addition. Keystone lists "Guards declared, not run" as no discrepancy for Charter. In Core, checks of its own run ahead of declarations for built-in types. That is Core's to retire. |
| **Definition composition and references** | At rc9 and `main`: an authored step graph, step contracts, a selectable workflow. On the lane: a strict sequence, and none of those. | Keystone does not report on composition in Core. Nothing to reconcile; a fact to have before D8 is ruled. |
| **Contract representations and API boundaries** | The workspace pointer `.kittify/charter/charter-service.json` is what the provider seam reads. The programmatic interface is at contract `2.0.0` on `main` and on the lane. | Agreement. The pointer confirms Keystone's K13 and bears on D7. |
| **Definition revision, execution continuity and applicable governance** | A Mission records its type's name; a frozen, hashed run template; on the lane a content digest of its recorded definition. No source revision. The copy is re-read on each call. | Not comparable as it stands. Keystone lists "the recorded consumed definition (ADR-0007 I-1)" among what to preserve, as prospective, on a pull request. Clockwork read the lane, not that pull request. |

**Where Clockwork disagrees with Keystone.** Two points.

1. **What a step's name implies.** Keystone, K13: step ids "imply work
   packages, lanes and the commit gate". **[Observed]**, a delegate's:
   lanes are not implied by step ids. The lane machine takes no step as
   input at any state. What a step named `implement` implies is that
   the "next" loop iterates over work packages (at every state), and,
   on the lane only, that the Mission is "code producing", which drives
   the commit gate and the pre-review gate. At rc9 and `main`, "code
   producing" is a declared capability with a fallback table keyed by
   type. The two notions are distinct in the code and are one in K13.
2. **The name "R-1".** Keystone's D8 is headed "R-1" and cites
   "Wayfinder roadmap §8", and its phase 5 names an "R-1 lifecycle
   successor issue". In Wayfinder's roadmap, R-1 is the ruling on
   Core's release gate, and section 8 is the future undertaking. The
   other sense is defined in Saving Grace's specification, whose
   register has "R-1 (relayed by the dispatcher as the Operator's
   direction, 2026-12-18): no lifecycle transfer in 4.0"
   **[Verified]**, and Core's code on the lane speaks of "the lifecycle
   transfer (R-1)" **[Verified]**. Whether that register is where the
   second sense began was not established. One label carries two senses.

**Where Clockwork confirms Keystone.** Keystone's count of the local
engine on `main`, 77,154 lines, is confirmed **[Verified]**, as is its
statement that Core on `main` cannot ask Charter.

**Conceptual distinctions that neither side yet has in one place.**
**[Interpretation]** Offered as questions for both investigations, not
as requests of Charter.

- **Step, state and lane.** A *step* of a Mission Type, a *state* of a
  lifecycle and a *lane* of a work package are three things. Core has
  the first from a definition and the third in code.
- **What a step does**, as against what it is called.
- **A guard declared, a check evaluated, and a gate on an edge.** RC9
  had all three, in different places.
- **Supplying a definition, recording the one consumed, and its
  provenance.** Three acts, with three different holders today.
- **An Op and a Mission** as two records of the same kind of thing.

## 10. Questions reserved for the Architect

None needs an answer before Core 4.0.0. Three are new. The rest is
evidence for decisions that are already open, and is listed as that.

**New.**

- **Q1. Which definition-driven capabilities do we require?** The
  table below lists six things a definition could decide. For each it
  gives what RC9 did and what the Saving Grace lane does at the pin, as
  evidence. It is not a list of things to restore: that RC9 had a
  layer does not show that the layer is needed, and one row was never
  built at any state. The question for each row is whether the intended
  domain needs a definition to decide it, and if so who supplies the
  definition. It is brought to the Architect with the rest of the
  Clockwork findings, by the Operator's disposition
  ([section 13](#13-dispositions-received-after-the-page-was-written)).
  It is not a reason to hold Saving Grace, and it is put through the
  dispatcher and not to Saving Grace's session.
- **Q2. The Orchestrator repository.** Keep it as a driver for one
  Mission, keep it as a reference, or retire it? If it is kept, its
  policy declaration and its review verdict are the two things to look
  at first. **[Relayed]** Since this was written the Operator has said
  of it: "It is not a 4.x commitment yet." That gives its standing for
  now and leaves the question open.
- **Q3. One record for the small end and the large end.** Should an Op
  and a Mission's work be recorded by the same means?

**Evidence for Q1.** **[Observed]** in the two evidence columns, from
[section 3](#3-core-as-it-is). The first column is this page's wording
of a capability, **[Interpretation]**, and asserts no requirement.

| A definition could decide | Released RC9 | Saving Grace lane at the pin |
|---|---|---|
| What a step does | Step contracts, as data | The step's name |
| The order of steps, beyond a sequence | An authored graph with dependencies | A strict sequence |
| Which workflow a Mission follows | A Mission selects a workflow; a project can override it; initial and terminal actions are declared | No workflow mechanism |
| Which check runs on which lifecycle move | One gate bound to its edge by pack data, through a registry of named handlers | The same gate, bound by a constant |
| Which definition a run in flight uses | A run template frozen and hashed per Mission | A definition recorded in the Mission as the only source; its digest is recorded and not checked against drift |
| The lifecycle's states and moves | Fixed in code | Fixed in code |

**Evidence for decisions already open.**

| Open decision | What this research adds |
|---|---|
| The roadmap's future undertaking for definition-driven transition execution: its order, and whether today's machine becomes the first definition | Sections 3.3 and 3.4: the machine is identical at three states; a delegate's list of what adapting it would touch; the registry of named handlers as an existing seam |
| Keystone's D8: do step and lifecycle semantics enter the packs and the service contract? | Section 3.2: what a step does is carried by its name on the lane and was partly declared at rc9 |
| [Whether work in flight keeps its definition](../../plans/open-decisions.md#whether-work-in-flight-keeps-its-definition) | Section 3.2: a content digest is recorded and not checked against drift; a mutable copy is re-read on every call |
| [Who answers for an Undertaking and who accepts a result](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result) | Section 4: a program can assert a review verdict through Core's interface on an agent's exit code, under one actor for implementer and reviewer |
| [Who holds the legality of a change of standing](../../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing) | Sections 3.3 and 5: the Events table decides whether a backward move is recorded as forced |

**Observations for Core's maintainers.** Sorted on 20 December as the
Operator asked
([section 13](#13-dispositions-received-after-the-page-was-written)).
The first two items were sent to the dispatcher for the Operator to
judge, and his answers are recorded with them. Everything else is held
here. None was sent to the Saving Grace session.

*Demonstrated, and filed.*

- **[Reproduced]** **A dependency check can be walked around without a
  recorded override.** With the released RC9, a work package whose
  dependency is still `planned` is refused the moves to `claimed` and
  to `in_progress`. Moved to `blocked` and then to `in_progress`, it is
  accepted, with no force recorded, and both validators pass. It stops
  at the next gate: the move to `for_review` is refused for want of a
  recorded claim. So no work reaches review without a recorded force.
  The same cause strands a work package that was blocked while still
  `planned`, which is a legitimate case. The transcript is on
  [the evidence page](./execution-traces.md#reproduction-with-the-released-rc9).
  **[Interpretation]** A real gap in the record, and bounded.
  **[Relayed]** Filed at the Operator's instruction as
  [open-kitty/spec-kitty#8382](https://github.com/open-kitty/spec-kitty/issues/8382),
  with this reproduction. This session did not read the issue: its
  access does not reach that repository's issues.

*An integrity finding against the Orchestrator, held.*

- **[Verified]**, not run. **The Orchestrator declares no dangerous
  flags to Core and launches tools with the flags Core bans.** Its own
  tests assert the flags are on the command line. Core checks only what
  is declared ([section 4](#4-the-orchestrator-as-it-is)). Only the
  pinned source, version 0.1.3, was read; the latest published package
  is 0.1.2.
  **[Relayed]** The Operator, on the Orchestrator's standing: "It is
  not a 4.x commitment yet." So this is not a defect in a supported
  4.0.0 journey. It is held for the coherent assessment, and nothing is
  filed.

*Plausible and not reproduced.*

- **[Hypothesis]** Accepting or consolidating a Mission that the
  Orchestrator drove would be refused as reviewed by its own
  implementer. Not attempted: it needs an Orchestrator run, and
  installing it is outside the commission.
- **[Hypothesis]** The lane's removal of the governance package may
  stop the Orchestrator's verbs in a project where no Charter supplies
  a Mission Type. Not established.

*Drift and discrepancies.*

- **[Observed]** RC9's documentation calls the external orchestrator
  "the supported automation model" and names `spec-kitty-orchestrator`
  (`docs/guides/how-to/collaboration/run-external-orchestrator.md`),
  and ships an orchestrator quickstart marked active. Its security
  position calls it optional. That disagrees with the standing the
  Operator gives it, above. Held with the finding.
- **[Reproduced]** The doctor's advice for a stale claim is to move it
  back to `planned`. RC9 refuses that move: `planned` is not reachable
  from `claimed`. The refusal was reproduced; the advice was read in
  code.
- The Orchestrator's closing message names a command that does not
  exist, and its README names a configuration file that the code does
  not read, as in [section 4](#4-the-orchestrator-as-it-is).
- Core's page on Mission Type resolution claims more than the code
  does, as in [section 3.2](#32-how-a-mission-type-is-loaded-interpreted-and-bound).
- On the lane only, which is in flight: the contract ledger's `2.0.0`
  entry is rewritten where a new entry could have been added, so two
  breaking changes would share one version; and a test in the
  specification edits the project's copy of a definition, where the
  "next" loop re-reads the Mission's own.

## 11. Dissent and what the review changed

**The opposed review** (`randy-reducer` profile, its bias towards
reduction declared) read the first complete draft of this page and the
evidence page, the delegates' reports, and the source. It made 23
findings: three it rated blocking, one bordering on blocking, eleven
more substantive, six as dissent and two minor. The coordinating session
re-read each blocking finding at the pinned checkouts. All were right,
and all were things the draft's own delegates had recorded and the
synthesis had dropped. The reviewer's report was a working file when
this was written. It is now kept, as written and not corrected, among
the [working files](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/working-files/reports/archaeology-opposed-review.md).

**What changed in response.**

| The draft said | The reviewer found | Now |
|---|---|---|
| Saving Grace "leaves the execution machinery almost untouched". | The "next" loop loses about 4,800 lines from rc9 to the lane, and its planner shrinks from 500 lines to 157. Only the lifecycle is untouched. | Sections 3.1 and 3.2 keep the two apart. Confirmed by `git diff`. |
| Evidence against hard-coding of the lifecycle: "None found at any state". Direction of travel "away from it for nothing". | At rc9 and `main` a gate is bound to a lifecycle edge by pack data through a registry of named handlers. The lane replaces it with a constant, and also removes step contracts, step dependencies and the declared capability. | Section 3.4 is rewritten; the direction of travel is stated as mixed. Confirmed in the pack shipped with RC9 and in Core at the three states. |
| A Mission records "no revision" of its definition; a record of it is "missing". | The lane records a content digest, and every state freezes and hashes the run template. Source provenance is assigned by Saving Grace to a pull request that was not read. | Restated in sections 3.2, 5, 8 and 9. |
| Definitions come from "the built-in pack and Python tables" at rc9. | A Mission can select a workflow that a project can override, with declared initial and terminal actions, at rc9 and `main`. It is gone from the lane's "next" loop. | Added to section 3.2 and to the evidence page, re-read for existence only. |
| Statements about the lane, without qualification. | Saving Grace was about a third done; the removal of type-id tables and the refusal of a declared lifecycle were planned work. | Section 1 says so, and lane statements carry "at the pin". The refusal is no longer listed as an observation to pass on. |
| Higher-level coordination: "the evidence does not show that it needs one", since Cloud Kitty already does what the Orchestrator does. | An argument from absence, against a record that measured nothing and recorded a failure a deterministic check would have prevented. The two coordinate different work. | "Neither need nor sufficiency is shown." The comparison is stated as limited. |
| Keep the state machine "in code as the software-development lifecycle" as an open alternative, and as a question. | The roadmap has **Decided** the "retirement of the incumbent hard-coded machinery". | "Retain in code" is marked an interim only. |
| Seven questions for the Architect. | Four restate decisions that are already open. | Three new questions; the rest listed as evidence for existing open decisions. |
| A model that "adds no concept", with a table of three relations, who may bring each about, and "an Undertaking of its own only where one was separately established". | That hardens the Operator's "does not intrinsically establish" into a rule, which the first record's review had already withdrawn; the authority column is the organisational domain's; "three relations" collides with the three relationships of the first record. | Section 6 restates and arranges, quotes the answer in full, keeps the three readings on the worklist open, and drops the column. |
| The Orchestrator "is not a foundation", and takes decisions "Wayfinder gives to someone else". | It was held to a Candidate statement as if to an allocation, and not to what it says it is for. | Its own statement of purpose is quoted; the comparison is marked Candidate. |
| It "launches agents with autonomy flags that Core's interface bans". | Core rejects a *declared* policy with those flags. It has no reach over what is actually passed. The defect is a declaration that is not true. | Restated. |
| "Is missing": four things; "to build: nothing that is not already recorded". | The list left out gaps the page itself raised, and one item was misfiled. The closing line turned the commission's constraint into a finding. | The list is longer and says where each item is recorded, or that it is not. The line is removed. |
| Five observations "passed … to the Saving Grace session". | That contradicted "No message was sent". Three concern code Saving Grace does not touch; one is a hypothesis. | Addressed to Core's maintainers through the dispatcher, with the hypothesis labelled. |
| Four disagreements with Keystone. | One said "no disagreement"; two mostly restated Keystone; one comparison measured the lane against a claim about a pull request. | Two disagreements, one addition, the rest agreement. |
| Scenario 3: research steps "mapped onto software-development templates by aliases". | At rc9 the research type has its own steps and contracts, run before any alias. | Corrected. The sentence about how this Operation ran is marked self-attested. |
| "Core's own note is wrong about itself." | The note calls the runtime "semi-prepared". "Overstates" is accurate; the rest was a flourish about another team's document. | "Overstates". |

**The verification** (`reviewer-renata` profile) checked the same draft
against its sources. **[Delegate]**

- **This page.** 47 of 48 quotations exact; the one altered was the
  closing line since removed. Every standing attached to a Wayfinder
  statement matched its source. Every **[Verified]** item held at the
  pins. It found two unsupported statements, three stronger than their
  support and four labels that should have been interpretation; all are
  corrected.
- **The evidence page.** About 150 citations were sampled, with seven
  misses and one partial, about 95 per cent. Four misses were of
  substance and are corrected on that page: two traces said every file
  on the path was unchanged across the three states when two files
  differ; one size row mixed two scopes; one row said every agent
  launcher passes an autonomy flag when four pass none. The uncorrected
  remainder of that page has the same expected error rate.

**Where the coordinating session keeps its view.**

- **Length.** The reviewer would cut this page to about 450 lines. The
  commission lists eight deliverables, and the page keeps one section
  for each.
- **The comparison tables stay**, now split by the standing of what
  each test rests on.
- **The scenarios stay**, as the commission asks for them. The reviewer
  finds them thin, and they are: the research found little to put in
  them beyond what the first record holds.

**Dissent, in the reviewer's words.** Written against the first draft.
The paragraphs are reproduced unchanged; the table above says what was
done about each.

> The page's account of direction is wrong. Saving Grace does not move
> Core towards the definition "for sequencing and away from it for
> nothing". At rc9 and main, one lifecycle gate was bound to its edge
> by pack data through a named-handler registry; step actions were run
> from step contracts; a Mission could select a project-overridable
> workflow; steps carried authored dependencies. The lane removes all
> four with the governance package. That is a deliberate interim choice
> of Saving Grace's, and the page should say so rather than report that
> nothing moved away.
>
> "Execution almost untouched" should not stand in a headline. The
> "next" loop, which the page itself calls Core's general part, loses
> about 4,800 lines between rc9 and the lane. The lifecycle is
> untouched; execution is not.
>
> The definition binding is better than the page says. A content digest
> is recorded and the run template is frozen and hashed at every state.
> What is missing is a source revision, which Saving Grace assigns to a
> pull request this research did not read, and an immutable prompt
> source. Filing provenance as a gap for a future undertaking misplaces
> it.
>
> The conclusion that higher-level coordination needs no software rests
> on a two-day, unmeasured observation whose own record includes a
> broken main branch that a deterministic check would have prevented.
> The honest statement is that neither need nor sufficiency is shown.
>
> The model section claims to add nothing and then adds a rule. "Does
> not intrinsically establish a new undertaking" does not mean "is an
> Undertaking only where separately established". The first record's
> review withdrew the same move once; it should not come back as a
> table row.
>
> Two harsher and kinder readings are both supported, and the page
> should name them. Harsher: Core is a software-development tool whose
> few definition-driven layers lived in the governance package and are
> being deleted; it should not be looked to as the seed of a general
> mechanism, and the future undertaking should start from the
> definition contract, not from Core. Kinder: rc9 already had most of
> the parts of a definition-driven executor (an authored step DAG, step
> contracts as data, per-Mission workflows with declared terminals,
> edge gates bound by declaration to registered handlers, frozen and
> hashed run templates), lacking only a declared lane set and edges. On
> that reading Saving Grace is removing scaffolding the future
> undertaking will want back, and that is worth telling the Architect
> before it lands.

**Dissent that stands after the rewrite.**

- **On the commission's premises.** The reviewer holds that the page
  adopted "the same fundamental concepts" at every granularity, and one
  orchestration model for four kinds of work, as yardsticks without
  testing either, and that Core "may simply be the wrong place to look
  for a general mechanism". Section 6 now says the evidence is silent
  on the second. It does not settle the first.
- **On reusability.** The reviewer holds that "reusable" was read from
  coupling and not from any attempt at reuse. That is so, and the
  limits say it.
- **On Keystone.** The reviewer holds that listing Core's own guards
  beside things "no contract owns" frames Charter's concepts by Core's
  incumbent implementation. The section now says these are Core's to
  retire. The reviewer may still find the list of distinctions leans
  that way.

**The reviewers on their own independence.** Both were commissioned and
briefed by the coordinating session, on its choice of what to attack or
check. The opposed reviewer went outside its brief where the source
led. Neither is an outside review.

## 12. Limits

- **Almost nothing was run.** Every statement about behaviour is a
  reading of source, except the two marked **[Reproduced]**, which were
  tried once with the released RC9 in a scratch project after the page
  was written. Statements marked **[Hypothesis]** were not tested.
- **Three commits, no history.** Core was read at three pinned commits
  from a shallow clone. How it came to be so was not read.
- **Saving Grace was moving and about a third done.** The lane is
  pinned at one tip. What is planned and not yet reached is
  distinguished where a delegate could tell.
- **Pull requests #8333, #8334 and #8373 were not read.** The Charter
  client, the provider and the provenance record that Keystone and
  Saving Grace's specification place on them are outside this page.
- **The Events package** was read only in the version installed with
  RC9. `main` requires a later one.
- **The built-in Mission Type definitions** were read from the RC9
  wheel, since the pinned Open Packs commit was not at hand.
- **Two searches were the coordinating session's own and were not
  exhaustive**: for a mechanism by which a work package is fulfilled
  through a further Mission, and for dependencies across Missions.
- **Reusability was judged from imports and shape**, not by reusing
  anything.
- **Counts of literals** differ by what is counted. The evidence page
  gives each count with its method.
- **The commission's own premises were not tested**: that the same
  concepts at every granularity are achievable, and that one
  orchestration model across the four cases is desirable.
- **One session's synthesis**, from five delegates' reports, in an
  afternoon, corrected once by an opposed review. The intent tests of
  section 5 are one delegate's derivation.
- **Two delegates saved scratch files outside their report files**,
  against their brief, and removed or disclosed them. Neither touched
  a repository.
- **The Keystone exchange is one-way.** Keystone's side has not seen
  section 9.

## 13. Dispositions received after the page was written

**[Relayed]** On 20 December 2026 the dispatcher relayed the Operator's
dispositions on this page. There is no first-hand record of them in
this repository. In the Operator's words, as relayed:

> Hold architectural discrepancies and candidate limitations until the
> research lands and we can assess them coherently against Keystone and
> the intended domain allocation.
>
> Escalate demonstrated, consequential defects affecting supported
> consumer journeys promptly. Do not defer genuine integrity issues
> merely because their discovery occurred during architectural
> research.
>
> Bring Q1 to the Architect together with the Clockwork findings.
> Assess which definition-driven capabilities we actually require,
> rather than assuming that RC9's implementation or its feature set
> must be restored.

**What changed in the page.** **[Self-attested]**

- [Q1](#10-questions-reserved-for-the-architect) now asks which
  definition-driven capabilities are required, with a table of evidence
  per capability. It no longer asks whether RC9's layers return.
- The short answer and the two readings of
  [section 8](#8-alternatives-for-existing-machinery) no longer say
  that one reading has a clock on it, or that anything will be wanted
  back. The reviewer's dissent in
  [section 11](#11-dissent-and-what-the-review-changed) is quoted as it
  was written.
- The observations for Core's maintainers are sorted by how far each is
  demonstrated. Two went to the dispatcher. The findings for Keystone in
  [section 9](#9-findings-for-operation-keystone) and the comparison of
  [section 5](#5-responsibility-and-capability-comparison) are held,
  not routed.

**The Operator's answers on the two observations sent to him.**
**[Relayed]** by the dispatcher, later the same day.

- **The dependency check.** Filed at his instruction as
  [open-kitty/spec-kitty#8382](https://github.com/open-kitty/spec-kitty/issues/8382),
  with the reproduction. This session did not file it and did not read
  it.
- **The Orchestrator.** In his words: "It is not a 4.x commitment yet."
  The dispatcher's reading, which this page follows: the declaration
  mismatch is recorded as an integrity finding against the
  Orchestrator, Core's documentation as a discrepancy with that
  standing, both are held for the coherent assessment, and nothing is
  filed.

**What was run.** **[Self-attested]** The dispatcher allowed a cheap
reproduction "with RC9 in a scratch project; nothing in production
repositories". One was made, in the session's scratch directory, in a
new git repository with one Mission and two work packages. It used the
installed Spec Kitty CLI 4.0.0rc9 and nothing from the examined
checkouts. No finding beyond the two marked **[Reproduced]** rests on
it. The Orchestrator was not installed or run.

**The unit of work.** **[Self-attested]** The reproduction and the
message to the dispatcher were made before the Op for this revision was
opened, after the page's own Op had closed. That part is disclosed here
as work outside an Op. The edits to this page and to the evidence page
were made under an Op of their own, and the Operator's answers above
were recorded under a further one.

**Review.** These additions were written without a reviewer. They were
then read in the landing review of the pull request that proposed this
page, by a delegate of the landing session, which checked 18 citations
at the pinned commits and found them sound. On its findings the
Orchestrator's standing is now stated wherever the Orchestrator is
described, and two rows of
[section 8](#8-alternatives-for-existing-machinery) name a capability
where they had named a return.
