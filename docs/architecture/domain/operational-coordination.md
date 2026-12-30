---
title: Operational coordination
description: The domain that carries an Undertaking through under any arrangement - Work Packages, allocation, dependencies, what follows each ending, referral and outstanding obligations.
doc_status: active
updated: 2026-12-30T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-29T14:52:30Z
type: Architecture
kind: Explanation
tags: [domain-architecture, operational-coordination, intended-architecture]
audience:
  - profile: architect
    guidance_text: The responsibilities are stated for any arrangement. Test them against one direct request and against a large coordinated effort.
  - profile: software-engineer
    guidance_text: This is the problem that lifecycle machinery addresses for some work. The machinery is a candidate mechanism and is described elsewhere.
  - profile: kitty-maintainer
    guidance_text: Read the exclusions. Coordinating work is kept apart from defining it, authorising it and doing it.
related:
  - context/architect-disposition-2026-12-25-events-402-undertaking-progression
  - context/architect-rulings-2026-12-25-events-persistence-and-continuity
  - architecture/domain
  - architecture/domain/strategic-coordination
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/collaboration-catalogue
  - architecture/candidate-realisations
  - context/glossary
  - context/architect-disposition-2026-12-17-event-horizon
  - context/architect-disposition-2026-12-17-event-horizon-intended-architecture
  - context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles
  - context/architect-direction-2026-12-18-event-horizon-reconciliation
  - context/architect-handover-2026-12-21-keystone-consolidated
  - context/architect-answers-2026-12-21-keystone-reconciliation
  - context/architect-disposition-2026-12-30-execution-service
  - architecture/observed-implementation
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: Decisions 1 and 3, and section 3.1.
sidebar:
  order: 3
---

# Operational coordination

*View: domain decomposition.*

Operational coordination is the concern of carrying an Undertaking through:
keeping the work coherent and moving towards what was sought, however that
work is arranged.

Standing: that this concern is distinct from strategic coordination, that an
Undertaking is independent of its coordination arrangement, and the shared
work semantics it relies on are **Decided**. The responsibilities below are
**Candidate** in their wording and placement.

## Purpose and scope

Once an Undertaking exists, someone has to keep it coherent: know what it is
for and where it stands, what work is intended, who has taken which part,
what depends on what, and what to do when a piece of work ends in a way
nobody planned. That concern is the same for a book, a safety programme and
a software release. It exists whether or not any software supports it.

It is also the same for one direct request and for many Work Packages under
a recipe. Mission-based coordination and a Governed Operation are two
[coordination arrangements](./undertakings-and-coordination.md#coordination-arrangements)
among others. The arrangement varies; the concern does not. Whoever
coordinates may be a person, an agent, a mechanism or several of these, and
an agent coordinates within the authority delegated to it.

## Boundaries

| | |
|---|---|
| **Included** | Holding the Undertaking; stating Work Packages; allocating or offering them; dependencies; deciding what follows each ending; referring decisions; outstanding obligations; relating evidence to fulfilment. |
| **Excluded** | Deciding what to pursue ([strategic coordination](./strategic-coordination.md)). Saying which ways of working apply, and offering recipes ([Charter domain](./charter-domain.md)). Saying who holds authority ([organisational domain](./organisational-domain.md)). Performing the work ([collaborative execution](./collaborative-execution.md)). Holding what the work needs and produces ([work context](./work-context.md)). Showing where things stand ([operational awareness](./operational-awareness.md)). Any knowledge of the subject matter of the work. |
| **Neighbours** | All six other domains. |

Coordinating is not deciding everything. This concern decides how the work
is organised and what happens next to a Work Package. It does not decide
what the rules are, who holds authority, whether a contribution is accepted
where that needs an authority it lacks, or what is worth pursuing.

## Responsibilities

They hold under any arrangement. A simple invocation may meet all of them in
one lightweight record, or in the head of the person who asked.

- **Hold the Undertaking.** Know its Objective and scope and where it
  stands. If the Objective changes, the Undertaking may stay the same
  Undertaking; authorised actors decide whether to amend it or establish
  another (Decided).
- **State the intended work as Work Packages.** A
  [Work Package](./work-packages-and-execution.md#work-package) may exist
  before anyone is allocated and survives interruption, reassignment and
  further attempts. A Work Package may be fulfilled through a further pursuit, which is an Undertaking only where one is separately established; how far the same semantics recur at each level is open, on
  the [worklist](../../plans/open-decisions.md#left-to-solution-design).
- **Allocate or offer the work.** Work may be allocated, offered and taken
  up, or held jointly. No cardinality is universal. Allocation confers no
  decision authority
  ([who answers, who decides, who acts](./organisational-domain.md#who-answers-who-decides-who-acts)).
- **Keep dependencies.** Establish, change and discharge each
  [dependency](./work-packages-and-execution.md#dependencies): who needs
  what, and until when. A dependency that was never established cannot be
  protected by anyone.
- **Decide what follows each ending.** An interrupted attempt, a refusal or
  a contribution that was not accepted leaves a decision: resume, reassign,
  change the Work Package or abandon it
  ([endings and what follows](./work-packages-and-execution.md#endings-and-what-follows)).
  What a performer reports is evidence. It is never authority to move on.
- **Refer decisions.** Notice when a decision is needed that coordination
  may not make, and refer it to whoever may
  ([decision authority](./organisational-domain.md#decision-authority)). A
  pending referral is not an approval.
- **Keep outstanding obligations visible.** After partial success, hold what
  was accomplished apart from what is still owed, so that recovery neither
  repeats nor undoes independent work
  ([partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery)).
- **Keep ending and fulfilment apart.** That an arrangement reached its last
  step does not establish that the Undertaking fulfilled its Objective, and
  the outcome of a delegated pursuit does not by itself fulfil the Work Package it served.
  *Candidate*, accepted in principle by the Architect on 20 December 2026
  ([rulings](../../context/architect-rulings-2026-12-20-outstanding-decisions.md#108--clockwork); [answer 2](../../context/architect-answers-2026-12-20-clockwork.md#the-operators-message-on-the-research), relayed).

**Mechanisms.** A state machine that interprets a lifecycle, and execution
mediated by events, are candidate mechanisms for these responsibilities.
They suit some work and are required for none. They are described once, as
[candidate realisations](../candidate-realisations.md), and that design
serves part of this concern, not the whole of it. *Since 21 December
2026:* for Core's executor, a non-preconfigured, definition-driven state
machine is the direction (**Decided**, Keystone D8); elsewhere this
concern stays mechanism-neutral
([definition-driven execution](#definition-driven-execution)).

## Transition authority

**Decided**
([agreed design of 17 December 2026](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md),
as relayed and confirmed; with the
[research disposition](../../context/architect-disposition-2026-12-17-event-horizon.md)
of the same day). Where work is coordinated through a lifecycle, deciding
whether a change of standing is legitimate is part of this concern.
"A component responsible for recording what happened need not decide
whether it should have happened."

| Responsibility | Who | In the words of the decision |
|---|---|---|
| Author and supply lifecycle definitions | The author of the recipe; the Charter domain supplies | "Mission Types specify or reference reusable Work Package lifecycles. Charter supplies applicable definitions for governed operation; ungoverned operation uses explicitly supplied definitions." |
| Interpret and execute transitions | Operational coordination | It "applies the executable definition and relevant conditions, evaluates the actor's authority and establishes the operational outcome." |
| Record progression facts | The record's keeper | "Events records attributable outcomes and relevant context, including a reference to the executable definition. State names are open identifiers rather than a mandatory global lane enum." |
| Interpret history | Readers of the record | "Consuming projections interpret recorded facts and, where needed, historical definition references. They do not adjudicate transitions afresh." |

The flow is "Definition → operational coordination → progression fact →
Events → consumers", and it is "a semantic flow, not a prescribed
synchronous transport or deployment topology". Five things follow, each
**Decided** by the record it cites:

- **The lifecycle definition is executable.** **Decided**
  ([rulings on executable lifecycles](../../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md),
  D-1b, as relayed and confirmed): "Mission Types specify or reference
  executable lifecycle definitions. Operational coordination interprets
  them, including transitions, guards, actions and applicable
  verification. Charter supplies the applicable definition in governed
  operation. Ungoverned operation supplies a definition explicitly,
  through the same executor boundary." The authored definition is what
  runs. It is not a description of a machine that lives elsewhere.
- **Coordination needs the whole definition.** "Operational coordination
  must obtain a sufficiently complete executable definition." A Mission
  Type supplied without the Work Package lifecycle it uses is not one.
- **The state vocabulary is the definition's.** "State vocabulary belongs
  to the authored lifecycle definition … Neither Charter, Core nor Events
  owns a mandatory universal lane vocabulary."
- **Recording is not authorising.** "Acceptance of an event record is not
  an authorisation to change operational state." A disallowed transition
  "is refused by operational coordination".
- **The software that executes a transition does not hold the decision
  right.** "The organisational decision rights remain with authorised
  actors, not with the software that interprets and executes the
  transition" ([decision authority](./organisational-domain.md#decision-authority)).

**Ruled out** by the same record: a "required global lane taxonomy,
generated duplicate state machines, runtime Charter lookup by Events for
legality, or permanent compatibility validator"; a dependency from the
record's keeper on Charter; and a new deployable service. "Events does
not consult Charter to accept a progression fact, and Charter does not
depend on Events." *Since 30 December 2026* the last exclusion is read with
the Architect's later direction: "a persistent operational execution service"
is the intended direction. The allocation in this section does not change
([design article](../../design/execution-domain-and-undertaking-custody.md);
[source record](../../context/architect-disposition-2026-12-30-execution-service.md)).

**Left to design** by it: "The precise event representation, projection
semantics, concurrency and delivery arrangement remain design work."

**Decided** (clarified on 18 December 2026;
[reconciliation direction](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md),
as relayed and confirmed). The allocation, restated with the readers of
the record added:

| Capability | Responsibility, in the words of the direction |
|---|---|
| Charter | "Establish and supply applicable governance and definitions." |
| Operational coordination | "Execute undertakings and determine transition legality against the supplied executable definitions and applicable authority." |
| Events | "Record attributed facts, preserve record integrity and establish consistency of recorded state." |
| Consumers and projections | "Reconstruct, interpret and present recorded information for their respective purposes." |

Two questions are asked of a change of standing, and they have different
holders:

- **Is it legal?** Whether a move is permitted is decided here, against
  the definition and the authority that apply. "Events must not
  independently determine whether an operational transition is
  permitted."
- **Is the history consistent?** Whether the recorded moves of one Work
  Package follow on from each other is the record's own question, not
  this concern's; see
  [legality and the consistency of the record](./decisions-and-operational-history.md#legality-and-the-consistency-of-the-record).

**An action started from elsewhere comes here.** An interface that lets
people initiate an operational action "invokes an appropriate
operational coordination capability". It "does not independently
establish transition legality"
([an interface built on the record and Charter](../logical-architecture.md#an-interface-built-on-the-record-and-charter)).
The same for any other consumer, and that reading the record
establishes no legality either, are **Candidate**. Nothing is prescribed
in between, there or here.

This section states the intended allocation. What existing software does
instead, and the interim arrangement, are kept apart as
[observation](../observed-implementation.md#transition-authority-incumbent-and-interim).
That a state machine is the mechanism stays a
[candidate realisation](../candidate-realisations.md) for coordination in
general; the allocation holds whatever interprets the definition. For
Core's executor the direction is now set
([definition-driven execution](#definition-driven-execution)).

[ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
(proposed, not accepted) gathers this direction into one decision record.
Its substance is confirmed by Keystone D8 of 21 December 2026, below; its
standing is unchanged.

## Definition-driven execution

**Decided** (Keystone D8, in the
[consolidated handover of 21 December 2026](../../context/architect-handover-2026-12-21-keystone-consolidated.md),
confirmed first-hand as the Architect's direction; read with the
[Architect's answers of the same day](../../context/architect-answers-2026-12-21-keystone-reconciliation.md),
answers 2 and 4). This section is the reference's one account of D8; other
pages point here. It extends [transition authority](#transition-authority)
from Work Package transitions to the whole definition an arrangement runs.

"Core should be a non-preconfigured FSM loop defined by the supplied
configuration from Charter." "Avoid coupling between systems and ensure
that current Core does not accidentally take over the successor design."
The direction is for **Core's executor**; elsewhere this concern stays
mechanism-neutral (answer 2; ADR-0005, decision 1, read with D8). People,
agents, deterministic tools and external systems may coordinate: "Human,
agent, deterministic and external execution remain legitimate" (D8).

**What the definition carries, and what the executor does.** "Authored
undertaking definitions and Charter's published contract carry executable
steps, progression arrangements, applicable lifecycle semantics (states,
transitions, terminal outcomes), guards, actions and fulfilment
conditions." D8's "fulfilment conditions" are read as the definition's
declared *completion* conditions; fulfilment of the Objective stays with
the accountable party (answer 4).

| Concern | The supplied definition says | The executor |
|---|---|---|
| Steps | Which steps exist and what they represent | Executes or facilitates them |
| Progression | Permitted sequences and dependencies | Determines the available next moves |
| Lifecycle | States, transitions and terminal outcomes | Maintains operational state |
| Guards | Conditions applicable to transitions | Evaluates them, or obtains their results |
| Actions | What a step or transition entails | Invokes available execution capabilities |
| Completion | Declared completion conditions | Judges whether those conditions hold |

- **No hard-coded identifiers.** Core "must not infer undertaking
  semantics from hard-coded Mission Type, step or state identifiers".
  Declared conditions and actions are kept apart from the capabilities
  that implement them; "no arbitrary-code execution requirement or
  universal workflow language follows".
- **Actions run before the progression is recorded.** Direction for Core's
  implementation ([rulings of 28 December 2026](../../context/operator-rulings-2026-12-28-core-transition-actions.md),
  2 to 4). Guards are evaluated; the authored actions are established as
  executable; they run in authored order; their actual outcomes are recorded;
  the progression is recorded "only once all required actions succeeded".
  "An earlier success beside a later failure keeps its evidence beside the
  refused progression."
  "An unchanged lifecycle state does not imply an unchanged world": recovery
  recognises a `land` that already occurred "rather than executing it again".
  A transition whose `emit` nothing can carry yet is refused, naming the
  action and the event, before any other action on that edge runs. *Interim:*
  for coordination-backed Missions, recording a landing on the Mission branch
  before it merges onto the target is accepted for now. What stays open is in
  [the record](../../context/operator-rulings-2026-12-28-core-transition-actions.md#what-each-settles-and-leaves-open)
  and on the [worklist](../../plans/open-decisions.md#questions-from-core-s1b-α).
- **Completion is the definition's, fulfilment is not.** The executor
  judges only the definition's declared completion conditions. Whether
  the Objective is fulfilled stays with the accountable party (answer 4;
  [keep ending and fulfilment apart](#responsibilities)).
- **What an "undertaking definition" is.** The executable definition an
  arrangement runs: a Mission Type in executable form. It is not the
  Undertaking, which stays independent of its arrangement, and a Governed
  Operation may need none (answer 4).
- **Events records continuity, not legality.** "Charter supplies
  definitions; Events validates record continuity, not transition
  legality. Core owns the operational decision." No dependency from
  Events to Charter is needed to validate transitions
  ([legality and the consistency of the record](./decisions-and-operational-history.md#legality-and-the-consistency-of-the-record)).
- **Same mechanism, different undertakings.** The handover's software and
  research examples "illustrate configurations, not mandatory stages or
  canonical state names". Work Package decomposition is contextual, and
  delegating work does not by itself establish another Undertaking
  ([decomposition](./work-packages-and-execution.md#decomposition-and-execution-arrangement)).
- **A separate capability only on its merits.** "If a separate
  transition management capability is later useful, consider it on its
  own merits." This qualifies the earlier preference for "a dedicated
  operational module" (above).
- **What the recorded definition allows.** A recorded executable
  definition may permit progression without a fresh call to Charter
  where no applicable obligation requires one (Keystone D7; the
  [contracts and the direction of adaptation](../logical-architecture.md#contracts-and-the-direction-of-adaptation)).
  Automatic adoption of guidance "does not by itself authorise
  swapping a running undertaking's recorded executable definition"
  (Keystone ruling Q4). What running work keeps is stated
  [below](#work-in-flight-keeps-its-recorded-definition).

### Supply, consumption and recording

The chain in one picture, for a reader who needs all of it at once. The
allocation is **Decided** and is stated under
[transition authority](#transition-authority); what the executor does
with the definition is stated under D8 (above). This subsection adds no
decision of its own. Each link has one holder.

```mermaid
flowchart LR
  A["Authored definition<br/>Mission Type and its lifecycle,<br/>guards, steps"]
  C["Charter<br/>validates, binds and serves<br/>the complete definition"]
  X["Operational coordination<br/>(Core's executor)<br/>records it, interprets it,<br/>decides each move"]
  E["Events<br/>records the progression fact;<br/>checks continuity, not legality"]
  P["Readers and projections<br/>interpret the record"]
  A --> C --> X --> E --> P
```

| Link | Holder | What it promises | Settled by |
|---|---|---|---|
| Author the definition | The recipe's author; a pack | A Mission Type that names its work-package lifecycle, if it has one. Absence means none, not a default | Charter's own record, evidence of its contract: [ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/203b78a47f273fd8202450c03e621db70af07ee4/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md), decisions 1 and 2 |
| Supply it | The Charter domain | "The charter serves the complete definition a governed executor interprets": steps, their transitions, the referenced lifecycle and its guards. Ungoverned operation supplies a definition explicitly, through the same executor boundary | The allocation: [D-1b](#transition-authority). The fields: Charter's own records, evidence of its contract: ADR-0089 decision 11; ADR-0050 decisions 8 to 17 |
| Record and interpret it | Operational coordination | Records the definition it consumed, with truthful provenance; interprets steps, progression, lifecycle, guards, actions and completion; decides legality; infers nothing from hard-coded names | D8 (above); [work in flight](#work-in-flight-keeps-its-recorded-definition) |
| Record what happened | Events | An attributable progression fact that references the definition, at every scope. State names are open identifiers. Continuity and integrity, not legality. The Events service owns where ledgers live and their persistence, configured by the consumer; Core reads and writes only through its clients | [Agreed design of 17 December](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md); [disposition of Events 402](../../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md), E; [rulings on persistence and continuity](../../context/architect-rulings-2026-12-25-events-persistence-and-continuity.md); [legality and the consistency of the record](./decisions-and-operational-history.md#legality-and-the-consistency-of-the-record) |
| Interpret history | Readers | Reconstruct from recorded facts and definition references; do not adjudicate moves afresh | The same |

The chain keeps two things apart. A **work-package lifecycle** governs the
standing of each Work Package. An undertaking's own **progression and
completion** are the definition's steps, their transitions and its
declared completion conditions. One does not imply the other, and an
undertaking without Work Packages is legitimate
([decomposition](./work-packages-and-execution.md#decomposition-and-execution-arrangement)).

**An undertaking's own progression.** **Decided**
([disposition of Events 402](../../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md), 25 December 2026, given first-hand by
the Operator, confirmed with the Navigator):

- **Two scopes, each recorded.** "An undertaking has its own lifecycle.
  Where work packages exist, each has its own lifecycle." Charter
  provisions both graphs, and Core "interprets them independently,
  respecting any relationships expressly declared in the definition".
  "Both scopes possess their own recorded progression" (A1). "An
  undertaking's position is not derived from its work packages" (A2).
  The position is coordination's to decide and Events' to record
  ([who owns step position](../../plans/open-decisions.md#who-owns-step-position)).
- **No phase model.** An illustrative undertaking lifecycle,
  "preparation → ready → doing → concluded", "is not a mandatory
  vocabulary, canonical graph or additional abstraction". "Recover the
  existing Charter Mission Type step graph and lifecycle capabilities
  first."
- **Cancellation.** "An appropriately authorised operator must be able to
  cancel an active undertaking at any point, without requiring pack
  authors to declare a cancellation edge from every state." "Core effects
  the discontinuation; Events records its occurrence." It "does not undo
  work already performed, imply fulfilment or rewrite historical facts",
  and no universal authored state named "cancelled" is mandated.
- **Archival is not progression.** It "concerns custody, retention and
  availability of records". "Do not introduce 'archived' as a lifecycle
  state. An archived undertaking retains its operational history and
  outcome."
- **What is recorded.** "Distinguish step issuance, progression,
  reaching the end, acceptance, fulfilment and outcome. None automatically
  implies the others." A transition is recorded with its source,
  destination, triggering event, attribution and definition provenance
  (B2). An authored backward transition or reopening "is ordinary
  lifecycle progression"; exceptional overrides "remain a separate
  concern" (D4).
- **Durability.** "A fresh clone must reconstruct its operational standing
  from the authoritative history it received. Clone-local runtime state is
  a reconstructible cache" (C2). "A run identifies an execution or attempt
  within an undertaking. Restarting an executor must not implicitly reset
  the undertaking's progression" (C3). *Superseded in part later the
  same day* ([rulings on persistence and continuity](../../context/architect-rulings-2026-12-25-events-persistence-and-continuity.md)): continuity,
  recovering authoritative history through the configured Events service,
  is essential. Portability with a clone "depends on the selected
  arrangement".

Deferred, as the disposition says: concurrent Mission-level positions (B3),
exceptional overrides, and the broader custody and placement decisions.

**Outcomes and capabilities.** **Decided** in direction
([Architect's ruling of 22 December 2026](../../context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md),
given first-hand and relayed, and confirmed first-hand by the Operator
the same day):

- "Lifecycle definitions may declare optional, author-defined terminal
  outcome identifiers. No universal outcome vocabulary is mandated." The
  elaboration adds that terminality alone does not establish fulfilment,
  authorised acceptance, integration or realised benefit (compare
  [endings and what follows](./work-packages-and-execution.md#endings-and-what-follows)).
- "Formal lifecycle representations identify initial and terminal
  states, transitions, applicable guards and declared operational
  behaviour."
- "Existing template, asset and guard artefact kinds provide the means to
  express associated material and executable behaviour. Recover these
  mechanisms before proposing new ones." Pack authors may bundle
  specialised checks, scripts and references to capabilities of the
  execution environment.
- Core may offer "reusable, methodology-neutral execution and
  verification primitives", such as checking that an explicitly declared
  artefact exists. They "are invoked by the applicable authored
  definition. They must not become implicitly applied, hard-coded Mission
  Type or step-specific governance." *Wayfinder's reading:* this is D8's
  rule of no hard-coded identifiers (above), applied to what the executor
  can do.
- "Existing trust, executable-asset integrity and execution-authority
  decisions remain applicable"
  ([executable assets](../logical-architecture.md#executable-assets-trust-and-authority)).
  Registering or adopting a pack confers no authority to execute: "one
  does not intrinsically confer the next"
  ([rulings of 21 December 2026](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md)).

Field names, identifiers and the invocation contract are left to
solution design.

**Not decided by any record yet:** how work units come into being, and
an undertaking's own completion (its progression, above, is decided). Whether a consumer needs to tell how a
Work Package ended without reading its state's name, which Charter
ADR-0089 decision 12 raises, is not ruled. They are on the
[worklist](../../plans/open-decisions.md#questions-left-by-operation-crossroads).

*Incumbent, as evidence.* What was observed of this chain, at stated
revisions, and what has changed since is on
[historical implementation evidence](../observed-implementation.md#definition-supply-and-consumption-after-saving-grace).
The work itself is on the
[roadmap](../../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution).

### Work in flight keeps its recorded definition

**Decided** (the Architect's rulings of 21 December 2026,
[section 2](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md),
confirmed first-hand). This answers the question that
[ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md#5-two-principles-that-the-implementation-decisions-serve),
section 5, left open: the consumed definition stays distinguishable
from later governance, and running work is ordinarily *interpreted*
against it.

- **Continuity is the ordinary case.** "An underway undertaking
  ordinarily continues under the executable definition and referenced
  lifecycle revisions recorded when established." Adopting updated
  governance, or a new definition becoming available, "does not silently
  replace those recorded execution semantics". New undertakings may use
  the newly adopted revision.
- **The definition and the lifecycles it references.** The principle
  covers both the undertaking definition and the Work Package lifecycle
  definitions it references ([D-1b](#transition-authority)).
- **Live guidance still reaches running work.** "Live applicable guidance
  and recorded execution semantics are distinct." *Wayfinder's reading,*
  drawing on Keystone D8's list ([the sequence](#definition-driven-execution)):
  what is kept is the executable semantics, such as steps, progression,
  lifecycle, guards, actions and completion conditions; whether a
  definition's guards bind the arrangement that runs it stays open
  (Keystone research Q11). The guidance that applies to the work stays
  live, as the [Charter domain](./charter-domain.md#live-governance-and-historical-provenance)
  states. *Wayfinder's reading:* a revision a medicines committee applies
  at once ([scenario 6](./scenarios.md)) is not held back by this rule.
- **A deliberate change is possible.** "An authorised decision may
  deliberately move existing work onto a different executable definition
  if operational integrity, legitimate existing outcomes, relevant
  obligations and revision provenance can be preserved." The ruling's
  diagram illustrates the other case: where that is not established, the
  work keeps its definition or the decision is referred. History is not
  rewritten: "Historical facts and decisions are not rewritten to pretend
  that the undertaking always used the new definition."

The reason given: "repeatable interpretation and continuity are
valuable; permanently prohibiting deliberate adaptation is unnecessary."

**Deferred**, by the same ruling: the mechanisms, compatibility mapping,
representation and implementation of a definition change. No generic
migration framework, salvage automation or additional release
prerequisite follows, and nothing here restores RC9's partial
definition-driven layers. The rule is separate from the transitional
upgrade safety and salvage of Operation Saving Grace, which are Core's.
The Architect's answer of 18 December 2026 on in-flight Missions,
"Warn the operator, do not proceed until they have decided"
([governance-transfer research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/governance-responsibility-transfer-2026-12/proposal.md)),
is, on *Wayfinder's reading*, one way such a decision is reached across
an upgrade.

**Open**, and not answered by the ruling: who holds the authority to
move running work onto another definition, which turns on
[who answers for an Undertaking](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result).

**The evolutionary sequence.** *Candidate*, in D8's words "not a
production commission", and "not a new 4.0.0 gate":

1. Complete Saving Grace and the current 4.0.0 Charter qualification.
2. Recover requirements from contrasting real journeys; specify the
   minimum expressive definition semantics, "not an ambitious generic
   workflow platform".
3. Assess surviving Core capabilities for retention, adaptation,
   replacement or retirement. "Do not presume restoration of RC9's
   partial definition-driven layers or preservation of current Core."
4. Reconcile Open Packs and Charter's contract, then retire hard-coded
   progression in favour of definition interpretation.
5. Qualify meaningfully different undertaking definitions through the
   same generic mechanism; remove obsolete special cases and assurance
   machinery.

What is kept throughout is a set of guarantees, not mechanisms:
"Preserve operational integrity, recorded-definition continuity and
relevant governance obligations. Avoid introducing compulsory runtime
mediation or importing the incumbent design into new services." The
undertaking is held on the
[roadmap, section 8](../../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution).
So is [Operation Crossroads](../../plans/roadmap.md#operation-crossroads-the-yardstick-first),
which recovers the yardstick before the assessment.

*Since 22 December 2026*, as relayed in the handover after Crossroads
and endorsed by the Operator
([source record](../../context/architect-disposition-2026-12-22-crossroads.md),
sections 4 and 5): Charter's lifecycle provision comes first, and Core's
receiving side follows once there is a usable supplying contract. The
route is chosen by what those find, with no second executor or
comparative experiment (Q1, Q2;
[the next work](../../plans/roadmap.md#after-crossroads-the-next-work)).
*Wayfinder's reading:* Crossroads carried out steps 2 and 3, and the two
undertakings are step 4.

**Incumbent, as evidence.** Operation Clockwork read Core at three pins:
the released RC9 (`5876f31f`), `main` (`0a610f50`) and the Saving Grace
lane (`059b20c3`). It found the Work Package lifecycle fixed in code at
all three, with a second copy of its edge table in the Events package;
partial definition-driven layers in RC9 that the lane mostly removes;
and work packages, worktrees and gates obtained only by naming a step
`implement`. These are observations at those revisions, not intended
architecture, and a moving lane is not characterised by one pin
([observed implementation](../observed-implementation.md#definition-driven-execution-incumbent)).

*Note, 27 December 2026.* Events 13.0.0 no longer applies the incumbent
mechanisms it carried, and its contract names none of them
(`open-kitty/spec-kitty-events`
[`COMPATIBILITY.md`](https://github.com/open-kitty/spec-kitty-events/blob/f141778e/COMPATIBILITY.md) at `f141778e`, "Retired mechanisms
are not moved to Core"; evidence). They include:
- an approval lift;
- review-state behaviour;
- approval bounds and evidence windows;
- claim sidecars and special transition rules;
- cancellation and review-independence assumptions;
- lane-name keying.

As relayed, the Operator's revision of 26 December 2026 says this "does not
constitute a commission to reproduce them in Core". A guarantee behind one is
established first and, where necessary, realised through definition-driven
execution. A mechanism that merely preserves incumbent methodology is
retired. Core recorded its own outcome (relayed).

**Still open.** *Since 22 December 2026*, the questions Operation
Crossroads left, with the handling given for each, are gathered on the
[worklist](../../plans/open-decisions.md#questions-left-by-operation-crossroads).

- How far completion and terminal outcomes are shared across
  definitions: answer 4 settles whose judgement completion is, not the
  minimal shared outcomes (Keystone research
  [Q10](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md#16-questions-requiring-architectural-judgement-d5-to-d9)).
  *Since 22 December 2026*, answered in part, for terminal outcomes:
  they are optional and author-defined, and no universal vocabulary is mandated
  ([outcomes and capabilities](#supply-consumption-and-recording)).
- Whether a definition's guards bind the arrangement that runs it, and
  whether a closed built-in guard list is part of Charter's contract
  (research Q11). *Since 22 December 2026*, in part: Core's generic
  primitives are invoked by the definition and never applied implicitly;
  whether they form a closed list in Charter's contract is not ruled
  ([outcomes and capabilities](#supply-consumption-and-recording)).
- Whether ADR-0008 is extended for D8 or D8 is recorded apart, which
  turns on the standing of stale and Proposed records (Keystone research
  question 17; KD11).
- *Since 21 December 2026*, whether pack-supplied executable code is
  trusted is decided in direction
  ([executable assets](../logical-architecture.md#executable-assets-trust-and-authority));
  its residue is on the
  [worklist](../../plans/open-decisions.md#whether-and-how-pack-supplied-executable-code-is-trusted).

## Collaboration

Operational coordination takes part in most of the
[principal interactions](./collaboration-catalogue.md#principal-interactions).
Not every exchange is an asynchronous event; a question and its answer are
as legitimate.

- **Strategic coordination** hands over an established Undertaking and gets
  outcomes and evidence back. Coordination establishes no follow-on
  Undertaking.
- **The Charter domain** says what applies; coordination applies it to one
  Undertaking. What happens when expectations change during the work is on
  [contextual governance](./contextual-governance.md#when-expectations-change-during-work).
- **The organisational domain** says who may decide. Coordination meets the
  moment when a decision is needed; it owns neither the rule nor the
  authority.
- **Collaborative execution** is asked for work and says what happened.
  Performers do not decide that the work moves on.
- **Work context** is asked for what the work needs and says whether an
  established dependency is still available.
- **Operational awareness** makes the standing of the work intelligible and
  may ask for attention. It decides nothing.

## Example

**The packing line.** The retraining Undertaking is established.
Coordination states one Work Package per shift, notes that the night shift
cannot be trained until the new procedure is signed off, and asks a trainer
to take the sessions. The trainer is called away half-way through the late
shift; coordination asks a second trainer to finish from the first one's
notes. The Work Package is the same and nothing is repeated. When every
session has been held, the work is complete. Whether injuries fell is asked
later, in strategic coordination.

**Coordination added.** A department books a hall for a lecture with one
request. A week later there are four pieces of work and an ordering between
two of them. Coordination has been added. The Undertaking and the booking
already made are unchanged (scenario 2 of the [scenarios](./scenarios.md)).

**A referral.** A release reaches a point that the applicable governance
says needs architectural approval. Coordination cannot give it. It refers
the decision to whoever holds that authority and does not proceed on
silence.

## Sources

- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decision 1 (arrangements; candidate mechanisms),
  Decision 3 (shared work semantics) and section 3.1.
- [Baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
  and [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  of 11 December 2026: the Undertaking and its independence from the
  arrangement.
- [Design handover](../../context/architect-direction-2026-12-07-operation-cartography.md)
  of 7 December 2026, sections 3.2, 3.3 and 3.5: the concern and its
  distinction from strategic coordination; ending and fulfilment.
- [Consolidated handover of 21 December 2026](../../context/architect-handover-2026-12-21-keystone-consolidated.md),
  Keystone D7 and D8, with the
  [Architect's answers of the same day](../../context/architect-answers-2026-12-21-keystone-reconciliation.md),
  answers 2 and 4: definition-driven execution.
- Historical record: the Architect's answers of 7 December on establishment,
  fulfilment and the coordination canvas are in the
  [questions](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md);
  the earlier engine-centred account is in the
  [founding solution architecture](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md).
  This page as it stood before is at [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/operational-coordination.md).
