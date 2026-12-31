---
okf_version: "0.2"
title: Architecture
description: The intended architecture of Spec Kitty, in three views, with a reading order, the standing of statements, and where evidence and earlier descriptions are kept.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Architecture
kind: Hub
agent:
  priority: 0.9
---

# Architecture

*View: index of the architectural views.*

These pages describe the intended architecture of Spec Kitty: an ecosystem
for coordinating collaborative work, in software and outside it. They
describe one current direction. They do not describe the code as built.

## The direction in brief

- Work is pursued as an **Undertaking**: the pursuit of an Objective within
  an established scope. It is independent of how it is coordinated.
- Coordination arrangements vary. A Mission and a Governed Operation are two
  of them, and a Mission Type is a reusable recipe, never a prerequisite.
- Under every arrangement work has the same meaning: a **Work Package** is
  intended work, an **Execution attempt** is an occurrence of performing it,
  and a **Contribution and its disposition** are what results and what is
  decided about it.
- Where things are placed, who keeps them and how an interrupted operation
  recovers are stated as logical roles and guarantees, with their conditions
  and limits.
- Authority over a meaning follows domain responsibility, not the repository
  that holds a copy. State machines, event mediation and particular storage
  are candidate mechanisms, with three directions decided. Core's executor is
  to run supplied definitions, with no preconfigured methodology
  ([definition-driven execution](./domain/operational-coordination.md#definition-driven-execution)).
  It is to be offered as a persistent service, with Core's CLI as a client
  ([approval of 30 December](../context/architect-approval-2026-12-30-execution-service.md)); its design is a candidate
  and nothing is commissioned. Events owns the persistence
  of what it records
  ([rulings of 25 December](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md#2-confirmed-reading-and-immediate-boundary)).
- The ecosystem is made of independently useful components. Open Packs and
  other authors write reusable material; Charter establishes and supplies
  governance and executable definitions and publishes its contract; Core
  executes work on supplied definitions; Events records facts, not
  legality; presentation and product composition add no authority of
  their own ([who owns what](./logical-architecture.md#who-owns-what-in-the-ecosystem)).
  What Open Kitty maintains, incubates, archives or keeps restricted is
  Operator-endorsed portfolio direction
  ([ecosystem portfolio](./ecosystem-portfolio.md)).
- A consumer adopts Charter's published contract and gets Charter
  corrected rather than compensating; an unavailable provider is reported,
  and what needs it is refused
  ([contracts](./logical-architecture.md#contracts-and-the-direction-of-adaptation)).
  A partial resolution is returned and reported as partial, and the
  consumer judges whether it suffices
  ([incomplete resolution](./logical-architecture.md#incomplete-resolution)).
- Running work keeps the executable definition recorded when it began,
  unless an authorised decision moves it with integrity preserved; the
  guidance that applies stays live
  ([work in flight](./domain/operational-coordination.md#work-in-flight-keeps-its-recorded-definition)).
- Registering, adopting, trusting, authorising and running an executable
  asset are five distinct things; execution authority is the consuming context's
  ([executable assets](./logical-architecture.md#executable-assets-trust-and-authority)).
- Interfaces share HTTP conventions, applied proportionately: standard
  semantics, resources and discovery, RFC 9457-inspired problem
  descriptions, and a partial result as a success that says it is partial
  ([shared interface conventions](./logical-architecture.md#shared-interface-conventions)).
- A pack is a pack: precedence follows dependency, an author's protections
  (open, extendable, locked) bind within what a consumer adopted, and a
  revision is adopted by the consumer's choice
  ([composing packs](./domain/knowledge-establishment-and-guidance.md#composing-packs)).

**How current this is.** The lines above run to 30 December 2026. They
include the Keystone dispositions and rulings of 20 and 21 December, confirmed as the Architect's
direction ([consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md)),
and the [rulings of 21 December on definition continuity, execution trust and API semantics](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md).
Where an older record says otherwise, it carries a dated pointer. The page
each line links to says what is decided, what is incumbent implementation,
what is a permitted interim arrangement and what is open; lines without a
link have their home on the
[domain hub](./domain/README.md#the-architecture-in-one-screen).

## Three views

The architecture is described in three views
([ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md)). They can
be traced to one another, but they do not match one to one. Each page names
its view in its first line.

| View | Question it answers | Where |
|---|---|---|
| **Domain decomposition** (problem space) | What is the work about, which concerns does it raise, and what passes between them? | [Domain architecture](./domain/README.md) |
| **Bounded contexts** (semantic boundaries) | Where does a meaning start and stop? | None is established yet: [semantic boundaries](./logical-architecture.md#semantic-boundaries) |
| **Logical architecture** (solution space) | Which responsibilities provide the capabilities, and what must hold of them? | [Logical architecture](./logical-architecture.md) and the pages after it below |

## Reading order

Problem before solution; what must hold before how it might be built.

1. [Domain architecture](./domain/README.md). The domains, how work is
   coordinated and carried out, the capability view, the collaboration view
   and representative scenarios. Its own hub lists its pages.
2. [Information ownership and worked collaborations](./domain/information-ownership.md).
   Who is the authority for each operational fact, and three collaborations
   walked step by step. A builder reads it before the solution space.
3. [Logical architecture](./logical-architecture.md). The responsibilities
   and what each does not own, the separations between them, authority over
   meanings and contracts, and the direction of adaptation.
4. [System context of Core](./system-context.md). A proposed context
   view: Core, its users and the components around it. A proposal, not
   yet accepted.
5. [Guarantees and invariants](./invariants.md). `INV-01` to `INV-13`, and
   the four guarantees as they bind the logical architecture. The semantic
   invariants `I-01` to `I-08` and the design qualities `D-01` to `D-27`
   are on [qualities, invariants and guarantees](./domain/guarantees.md).
6. [Quality attributes](./quality-attributes.md). `QA-01` to `QA-13` and
   the tensions between them.
7. [Acceptance scenarios](./acceptance-scenarios.md). `AS-01` to `AS-11`:
   checks at the level of the ecosystem. The journeys `UJ-01` to `UJ-17`
   are indexed on
   [representative scenarios](./domain/scenarios.md#the-journeys-uj-01-to-uj-17).
8. [Assurance and effective human governance](./assurance.md). How a
   quality becomes a claim with evidence, what an assurance claim
   establishes, and the Airlock Problem: consent asked for without an
   intelligible choice.
9. [Arrangement statements](./arrangement-statements.md). What an
   arrangement declares it provides, the faults in scope, and the existing
   Git arrangement as evidence.
10. [Charter realisations against the guidance responsibilities](./candidate-realisations.md#charter-realisations-against-the-guidance-responsibilities).
    A section of the candidate realisations page: what carries the
    responsibilities around ways of working today, what is a consumer's own and
    the evolutionary alternatives. The evidence is kept as
    [research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/charter-realisations/README.md).
    With it, for the problem:
    [knowledge, establishment and guidance](./domain/knowledge-establishment-and-guidance.md)
    and
    [collaborations around ways of working](./domain/guidance-collaborations.md).
11. [Candidate realisation](./candidate-realisations.md). A lifecycle
    interpreter with event-mediated execution, as one candidate design, with
    the arrangements it fits and those it does not.
12. [Observed implementation](./observed-implementation.md). Pointers to
    evidence about existing software. Evidence, not architecture.

Terms are defined once, in the [glossary](../context/glossary.md).
The Architect's [Sense-making meta model](../context/sense-making-meta-model.md)
is a conceptual foundation for the whole reference: a way of thinking
about circumstances, values, creeds, behaviours and effects, not a view of
the architecture and not a component model.
Decisions and their reasons are in the [decision records](../adr/README.md).

## Standing of statements

A page here is a draft unless its metadata says otherwise. Only an
accepted decision record or an approved page is ratified
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
Within the pages three marks are used, sparingly: **Decided**,
**Candidate**, and a link to the one worklist for an open matter. They are
defined on the
[domain hub](./domain/README.md#standing-of-statements). Decisions are in
the [decision records](../adr/README.md), chiefly
[ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md);
open matters are on the [worklist](../plans/open-decisions.md).

What a designer is free to decide is listed there too, under
[left to solution design](../plans/open-decisions.md#left-to-solution-design).

An unmarked statement on a page explains or connects; it decides nothing.
Evidence about existing implementations is cited by path and commit and is
never intended architecture. Questions of realisation are left to each
component and to solution design, and are said to be so.

## Evidence and earlier descriptions

- [Observed implementation](./observed-implementation.md) points to what is
  known about existing software.
- [Research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md)
  is the research collection. It is kept in the repository and is not
  published on the site, so the link leaves the site.
- For the definition chain (Charter supplies, Core interprets, Events
  records), the intended design is
  [supply, consumption and recording](./domain/operational-coordination.md#supply-consumption-and-recording),
  and what Operation Crossroads found is curated in a
  [synthesis for implementors](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crossroads-synthesis-2026-12.md)
  (research, off the site).
- Earlier descriptions of the architecture, and the records of the reviews
  and reconciliations that led here, are kept as written in the research
  collection. They are listed under [sources](#sources). They explain; they
  do not bind.

## Sources

- [Disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md)
  and
  [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md):
  the current direction.
- [The Undertaking decision](../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
  and the
  [established direction](../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  of 11 December 2026.
- [Acceptance material](../context/untangled-kitty-acceptance-material-2026-12-11.md):
  design qualities, semantic invariants, journeys and their criteria.
- [Architect's answers of 12 December 2026](../context/architect-answers-2026-12-12-first-assembly.md)
  and the
  [disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md):
  what is decided of the solution design, and what it was asked to be.
- [Founding sources](../context/founding-sources.md): the index of source
  records.
- Kept as written, in the research collection:
  - [the founding solution architecture](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/README.md)
    of 29 November to 1 December 2026: coordination semantics, the bounded
    context canvas, the domain-to-responsibility mapping, the first domain
    decomposition and domain language;
  - [the domain pages of 7 to 9 December 2026](https://github.com/open-kitty/wayfinder/tree/main/docs/research/cartography);
  - [the reconciliation record and critical review of 11 December 2026](https://github.com/open-kitty/wayfinder/tree/main/docs/research/untangled-kitty);
  - [Operation Hidden Treasure](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/README.md):
    the assessment of existing capabilities against this architecture;
  - [the record of this reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md):
    what was moved, merged and retired;
  - [Operation First Assembly](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md):
    the design lines and synthesis behind the solution design.
