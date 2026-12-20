---
title: Operational coordination
description: The domain that carries an Undertaking through under any arrangement - Work Packages, allocation, dependencies, what follows each ending, referral and outstanding obligations.
doc_status: draft
updated: 2026-12-20T00:00:00Z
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
serves part of this concern, not the whole of it.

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
depend on Events."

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
[candidate realisation](../candidate-realisations.md); the allocation
holds whatever interprets the definition.

[ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
(proposed, not accepted) gathers this direction into one decision record.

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
- Historical record: the Architect's answers of 7 December on establishment,
  fulfilment and the coordination canvas are in the
  [questions](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md);
  the earlier engine-centred account is in the
  [founding solution architecture](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md).
  This page as it stood before is at [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/operational-coordination.md).
