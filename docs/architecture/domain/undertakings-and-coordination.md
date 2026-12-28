---
title: Undertakings and coordination arrangements
description: An Undertaking is the pursuit of an Objective within an established scope, apart from how it is coordinated; arrangements, their characteristics and Mission Types.
doc_status: active
updated: 2026-12-21T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:58:03Z
type: Architecture
kind: Explanation
tags: [domain-architecture, undertaking, operational-coordination, mission, governed-operation, mission-type, intended-architecture]
audience:
  - profile: architect
    guidance_text: Decided statements are marked and linked to their source record once. Candidate statements are marked. Open matters link to the worklist.
  - profile: kitty-maintainer
    guidance_text: An Undertaking is the pursuit of an Objective within an established scope. Mission and Governed Operation name arrangements; work is not sorted into one or the other.
  - profile: software-engineer
    guidance_text: Nothing here is a component, a record or a state. The arrangements are not engines or modes, and the characteristics are not configuration fields.
  - profile: innocent-bystander
    guidance_text: Deciding to do something is one thing. How the doing is organised is another, and it can change without the first changing.
related:
  - architecture/domain
  - architecture/domain/strategic-coordination
  - architecture/domain/operational-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/domain/contextual-governance
  - architecture/domain/organisational-domain
  - architecture/domain/charter-domain
  - architecture/domain/guarantees
  - architecture/domain/scenarios
  - context/glossary
  - ref: context/architect-direction-2026-12-11-untangled-kitty-baseline
    note: Section 1 decides what an Undertaking is; section 2 asks for modelling restraint.
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: Decision 1 (arrangements, Mission Types, candidate mechanisms) and Decision 3 (progressive formalisation).
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: Section 2, the established direction on Undertakings, arrangements, characteristics and Mission Types.
sidebar:
  order: 18
---

# Undertakings and coordination arrangements

*View: domain decomposition.*

An Objective describes an intended outcome. An Undertaking is the pursuit of
an Objective within an established scope. How that pursuit is coordinated is
a separate matter, and it can change without the Undertaking becoming a
different one. This page describes the Undertaking, the arrangements that
coordinate it, the ways those arrangements differ, and the reusable
knowledge that may inform them.

The marks **Decided** and **Candidate** are explained on the
[hub](./README.md#standing-of-statements). The work that an arrangement
coordinates is on [Work Packages and execution](./work-packages-and-execution.md).

## Objective and Undertaking

**Decided** ([the Architect's decision of 11 December 2026](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking)).
"An Undertaking represents the pursuit of an objective within an established
scope."

- Its objective and scope inform the appropriate coordination arrangement,
  the roles and competencies required, the allocation of responsibilities,
  the applicable decision authority and the execution of the work. All of
  these stay subject to contextual governance and organisational authority.
- It is identifiable and referenceable: it can be pointed at and referred
  to.
- Its objective, scope and arrangements may evolve through legitimate
  operations. Authorised actors determine whether a change amends the
  Undertaking or calls for another.
- Nothing more formal is required: no commitment ontology, no formal
  identity calculus, no elaborate continuity mechanism.

**Decided** ([disposition of 11 December 2026, Decision 1](../../context/architect-disposition-2026-12-11-hidden-treasure.md#decision-1--precedence-of-architectural-direction)).
An Undertaking is independent of its coordination arrangement. The
[established direction](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#2-established-architectural-direction)
of the same day spells this out: it is independent of any Mission Type,
workflow, coordinating actor, topology, storage, degree of formality, and
of the number of actors or Work Packages.
Adding coordination structure does not make it a different Undertaking.

What follows from this, and what does not:

- **An Objective is not an Undertaking.** The Objective is the outcome
  sought. The Undertaking is a pursuit of it, and a pursuit can end without
  the outcome being reached: ending is not fulfilment (I-01, on
  [qualities, invariants and guarantees](./guarantees.md#semantic-invariants-i-01-to-i-08)).
  One Objective may motivate several Undertakings (**Candidate**).
- **A pursuit is taken up, not merely considered** (**Candidate** reading).
  The decision does not use the word "committed" and asks for no model of
  commitment. No rule says which requests are Undertakings: actors decide,
  and for small work the question rarely matters.
- **The concepts are meanings, not records.** For a handful of corrections
  to a text, one sentence from the requester states the outcome wanted,
  takes up the pursuit and asks for the work. Objective, Undertaking and
  Work Package are then three meanings of one act. No concept here requires
  a record, a lifecycle, a containing structure or a service of its own
  ([modelling restraint](../../handbook/design-from-the-problem.md#modelling-restraint)).
- **A Project** is a context in which related Objectives and Undertakings
  are situated. It is not a level every Undertaking must have.

Establishing and revising Objectives is a responsibility of
[strategic coordination](./strategic-coordination.md#responsibilities).
Carrying an Undertaking through is the concern of
[operational coordination](./operational-coordination.md). Who answers for
an Undertaking, and who is authorised to amend one or establish another, is
[not yet decided](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result).

```mermaid
flowchart TD
    G["Governance from several contexts"]
    O["Objective"] --> U["Undertaking"]
    U --> CA["Coordination arrangement"]
    MT["Mission Type (optional recipe)"] -. "may inform" .-> CA
    CA --> WP["Work Package"]
    WP --> X["Execution attempt"]
    X --> C["Contribution"]
    C --> D["Disposition"]
    G -.-> U
    G -.-> CA
    G -.-> WP
    G -.-> X
    G -.-> D
```

*The concepts and how they relate. A solid arrow reads "gives rise to" or
"is organised through". Dashed arrows from governance are a selection:
governance applies to every relevant subject. One Undertaking may have many
Work Packages, a Work Package many attempts. The boxes are meanings, not
records, stages or components.*

## Coordination arrangements

A coordination arrangement is the way an Undertaking is organised and its
progression managed.

**Decided** (disposition, Decision 1). Mission-based coordination and direct
governed invocation are legitimate, non-exhaustive arrangements. The
reference names each; **Governed Operation** is kept as the name of direct
governed invocation
([the Architect's answer](../../context/architect-answers-2026-12-11-clear-deck.md)).
The descriptions are **Candidate**:

- A **Governed Operation** is direct governed invocation. An actor is asked
  directly to perform bounded work, under the governance that applies, with
  no further coordination structure.
- A **Mission** is Mission-based coordination. Several related pieces of
  work are coordinated towards the Objective. A Mission is not necessarily
  informed by a recipe, and it need not involve several actors.

The two names are useful because the arrangements are easy to recognise.
They are not a partition. An arrangement may fit both names or neither, and
work does not have to be classified before it can be done. **Candidate:**
this reference attaches no obligation to either name; precise definitions
and any governance implications remain open. Where governance requires
something of a piece of work, for example that a particular recipe be
followed, the requirement attaches to the work and its context, not to a
category the work is first sorted into. Existing tools use similar words for their own records; those
are implementation terms and do not define the arrangements.

Four recognisable examples, as illustration only:

- **Direct invocation.** An operator asks an editor for an editorial pass
  on an existing document, and supplies the expectations that apply. No
  specification, plan or scaffolding is inherently needed.
- **Human-led coordination.** An operator asks several researchers for
  findings, then asks for a synthesis, an editorial pass and a consistency
  review, and keeps the relationships between them in hand.
- **Autonomous coordination.** A coordinating agent receives an Objective,
  the applicable governance and delegated authority. It decides which
  specialists to invoke and how to divide the work as knowledge emerges.
  The whole of the work need not be known before it starts. Autonomous does
  not mean ungoverned.
- **Recipe-informed coordination.** A reusable Mission Type informs how the
  work is organised. Contextual discretion remains.

These are combinations of independently varying characteristics. They are
not four execution engines or product modes, and a real Undertaking may sit
between them or move as it goes. Other arrangements fit as well: several
people developing one shared result in one place, with no division into one
actor per piece of work, is none of the four.

Three things hold for every arrangement:

- **The work means the same.** Intended work, the attempts to perform it
  and what they produce have the same meaning however the work came to be
  coordinated
  ([three things kept apart](./work-packages-and-execution.md#three-things-kept-apart)).
- **Governance applies.** Which arrangements are appropriate or permitted
  for a piece of work is itself something governance may influence
  ([contextual governance](./contextual-governance.md)).
- **Mechanisms are candidates.** **Decided** (disposition, Decision 1):
  state machines are candidate mechanisms for operational coordination, and
  event-mediated execution is a candidate interaction mechanism. Neither is
  a foundation that every arrangement must rest on. One candidate design is
  described under [candidate realisations](../candidate-realisations.md).
  *Since 21 December 2026:* for Core's executor, a non-preconfigured,
  definition-driven state machine is the direction (**Decided**, Keystone
  D8, read with ADR-0005 as the
  [Architect's answers](../../context/architect-answers-2026-12-21-keystone-reconciliation.md)
  say); for arrangements in general the mechanism stays open
  ([definition-driven execution](./operational-coordination.md#definition-driven-execution)).

## Characteristics that vary independently

**Decided** (established direction of 11 December 2026, as the
[Clear Deck commission](../../context/architect-direction-2026-12-11-clear-deck.md)
restates it). Planning depth, orchestration sophistication,
concurrency, isolation, administrative formality, durability and
traceability are independently variable characteristics of an arrangement.

| Characteristic | What it asks | It varies by itself |
|---|---|---|
| Planning depth | How much is worked out before the work begins. | A single actor may need substantial planning; several actors may need little. |
| Orchestration sophistication | How elaborate the handling of sequence, dependencies and convergence is. | Six pieces of work done one after another need little; two that must converge on one result may need more. |
| Concurrency | Whether pieces of work proceed at the same time. | Three research strands may run at once or in turn, under the same recipe. |
| Isolation | Whether pieces of work need separate places or copies to avoid interfering. | Separate specialists do not by that fact need separate places ([placement roles](./placement-and-lifetimes.md#placement-roles)). |
| Administrative formality | How much ceremony surrounds the work: plans, approvals, documents. | Heavily orchestrated work may need almost none; one piece of work in a regulated setting may need a great deal. |
| Durability | How long, and how reliably, information about the coordination is kept. | A corrected misprint and a regulated release differ here even if each is one piece of work. |
| Traceability | What must stay intelligible afterwards about intent, responsibility, decisions, work and results. | Proportionate to the work ([proportionate traceability](./decisions-and-operational-history.md#proportionate-traceability)). |

Three further things vary in the same way and are not characteristics of
the same kind. *Who coordinates*: an operator, an agent with delegated
authority, a mechanism, or several of these. *Where the approach comes
from*: improvised, the coordinator's judgement, a Mission Type, or a
composition of several. *Whether the work is divided*: done directly, or
stated as several Work Packages.

Heavy orchestration can be administratively light. A recipe does not
dictate topology or administrative structure. The design qualities behind
this are proportionate coordination (D-01: simple undertakings remain
simple) and composability (D-12: coordination, isolation, incorporation and
assurance can each be used without the others). They are listed with the
other [design qualities](./guarantees.md#design-qualities-d-01-to-d-27).
D-12 is the stronger of the two: a lighter second path beside a heavy one
would meet D-01, and would not meet D-12.

"Vary independently" means that none determines another. It does not mean
that every combination is useful (**Candidate**).

## Mission Types

**Decided** (disposition, Decision 1). Mission Types are reusable
coordination recipes, not prerequisites for undertaking work.

An approach may be improvised, taken from a reusable recipe, composed from
several, or developed as the work goes; all are valid. Whether a Mission
Type is available, recommended or required in a context is a matter of
applicable governance
([establishing what applies](./contextual-governance.md#establishing-what-applies)).
It is advisory unless governance requires it. A recipe does not become
binding by being used often. Holding and offering Mission Types is part of
the [Charter domain](./charter-domain.md).

Where a Mission Type is run by an executor, it is run in executable
form: an *undertaking definition*, carrying steps, progression, lifecycle,
guards, actions and completion conditions, which the executor interprets
and does not infer from names (**Decided**, Keystone D8 and the
[Architect's answer 4 of 21 December 2026](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#4-d8-the-executor-judges-the-definitions-conditions)).
The term names that definition, not the Undertaking, and a Governed
Operation may need none
([definition-driven execution](./operational-coordination.md#definition-driven-execution)).

Nor is a recipe a prerequisite for asking what applies. A Mission Type
and its step are contextual inputs to that question, stated when one is
followed, and work outside any recipe is answered from what its actor
states (**Decided**,
[Operation Open Door](../../context/architect-direction-2026-12-15-operation-open-door.md);
[consulting a Charter](./charter-domain.md#consulting-a-charter-with-or-without-an-undertaking)).

An example. An operator repeatedly coordinates writing through research
(corroboration, counterpoints, alternatives), synthesis and drafting, an
editorial pass, layout, and a consistency review that may send the draft
back. Having found the arrangement useful, the operator writes its
collaboration logic down as a recipe. The same shape can still be
coordinated by hand, by a coordinating agent, or with the recipe; the
number of pieces and the amount of iteration stay contextual.

```mermaid
flowchart LR
    P["Practice: pursue an Objective, coordinate and perform the work"] --> R["Reflection: what worked, under which conditions"]
    R --> C["Recipe: codify where useful"]
    C --> S["Selection: choose and adapt for a later Undertaking"]
    S -.-> P
```

*How recipes and practice relate. A recipe may also be designed in advance.
The loop is not a process that must be run: most Undertakings codify
nothing, and no recipe-authoring lifecycle or learning service is implied.*

A useful recipe captures four things, and not the trace of one past run:

- **Collaboration logic:** which kinds of work relate to which, and what
  passes between them.
- **Conditions:** when the approach fits and when it does not.
- **Rationale:** why it is arranged so, so that someone adapting it knows
  what they would give up.
- **Discretion:** what is deliberately left to whoever coordinates.

Three things are easy to run together and are kept apart: that an approach
was used often, that it works, and that anyone is bound to follow it.
Repeated use establishes neither of the other two.

A recipe may contain parts meant to bind and parts meant to advise. How the
two are told apart, and where binding governance sits in relation to
recipes, is
[not yet decided](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter).

## Progressive formalisation

**Decided** ([disposition, Decision 3](../../context/architect-disposition-2026-12-11-hidden-treasure.md#decision-3--shared-work-semantics)).
Progressive formalisation must remain possible without unnecessarily
restarting the Undertaking or duplicating its history.

An Undertaking may acquire coordination as its needs become apparent. An
operator asks an editor for an editorial pass on a paper. The editor
reports that one section rests on an unsupported claim. The operator asks a
researcher to look into it, and then a writer to redraft the section. It is
one Undertaking throughout. The editorial Work Package keeps its identity
and its result. Nothing is restarted, and nothing already done has to be
recorded again because coordination was added. Nothing turns on naming a
moment at which it "became a Mission".

This is possible because the work has the same meaning under every
arrangement: a simple invocation may hold what is needed in one lightweight
record, and a more elaborate arrangement adds information without replacing
it ([three things kept apart](./work-packages-and-execution.md#three-things-kept-apart)).

The word "unnecessarily" matters. The architecture must not impose the cost
of a restart or of duplicated history without need. It does not promise
that a change of arrangement is always free. An Undertaking may equally
shed coordination it no longer needs, or be served by more than one
arrangement at once (**Candidate**: the direction speaks of adding
coordination, and nothing in it excludes the others).

## Sources

- [Architect's decision on Undertaking and direction on modelling restraint](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md),
  11 December 2026.
- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decision 1 and Decision 3. The Architect's
  [answer](../../context/architect-answers-2026-12-11-clear-deck.md) of
  the same day keeps "Governed Operation" as the name of direct governed
  invocation.
- [Established direction of 11 December 2026](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md),
  section 2, and its restatement in the
  [Clear Deck commission](../../context/architect-direction-2026-12-11-clear-deck.md),
  section 4; the [first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md)
  (the illustrative arrangements, Mission Types and the learning loop) and
  the [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
  of the same day, from which the diagrams are redrawn.
- [Acceptance material of 11 December 2026](../../context/untangled-kitty-acceptance-material-2026-12-11.md):
  D-01, D-12, I-01; journeys UJ-01, UJ-03 and UJ-15 probe this page
  ([index of journeys](./scenarios.md#the-journeys-uj-01-to-uj-17)).
- [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md)
  records the four decisions of the disposition.
- Historical record: the page as it stood before this rewrite is at
  [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/undertakings-and-coordination.md). How it was reconciled:
  [Operation Clear Deck](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md).
