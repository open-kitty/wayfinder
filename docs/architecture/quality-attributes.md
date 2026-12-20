---
title: Quality attributes
description: The thirteen quality attributes, QA-01 to QA-13, by which the architecture's fitness is judged, each marked Decided or Candidate, with the tensions between them.
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Architecture
kind: Reference
tags: [quality-attributes, register]
related:
  - architecture/invariants
  - architecture/acceptance-scenarios
  - ref: architecture/assurance
    note: How the registers connect, and the Airlock Problem behind QA-11.
  - ref: architecture/domain/guarantees
    note: The design qualities D-01 to D-27 and the four guarantees cited here.
  - ref: context/principles
    note: The six operator-experience principles that refine QA-11 to QA-13.
sidebar:
  order: 6
---

# Quality attributes

*View: logical architecture.*

A quality attribute is a property by which the architecture's fitness is
judged, such as modularity or recoverability. This page holds thirteen,
QA-01 to QA-13.

The register as a whole is **Candidate**: priorities, stakeholders and
measurable criteria are not set. Where an entry states approved direction
it says **Decided** and names the source; the sources are linked under
[Sources](#sources). The founding sources name modularity, orthogonality,
independent evolvability, interoperability and integrity as initial
candidate priorities. That ordering is a candidate too.

Identifiers are stable and never reused. *Invariants* refers to
[guarantees and invariants](./invariants.md), *Scenarios* to the
[acceptance scenarios](./acceptance-scenarios.md), *Guarantees* to
[the four guarantees](./domain/guarantees.md#the-four-guarantees) and
*Desiderata* to the
[design qualities D-01 to D-27](./domain/guarantees.md#design-qualities-d-01-to-d-27).
The trace is incomplete: QA-10, QA-12 and QA-13 have no invariant, and
QA-13 has no scenario.

## Register

### QA-01 Modularity

**Candidate.** Each responsibility can be understood, changed and replaced
within its boundary. *Invariants:* INV-01, INV-11. *Scenarios:* AS-01,
AS-06.

### QA-02 Orthogonality

**Candidate.** One concern has one owner: a rule or decision is held in one
place, and changing one concern does not force a change in another.
*Invariants:* INV-02, INV-07. *Scenarios:* AS-02, AS-06.

### QA-03 Independent evolvability

**Candidate.** Components evolve, are released and are operated
independently within their contracts. Wayfinder is never needed to build or
run them. *Invariants:* INV-10, INV-11. *Scenarios:* AS-09.

### QA-04 Interoperability

**Candidate.** Responsibilities, performers, harnesses and surfaces
interact through explicit contracts. A semantic collaboration contract says
what may be relied on; a technical interface contract says how it is carried; the two are not
confused. Interoperating with an outside system by contract is not an
officially supported integration
([domain hub](./domain/README.md#domains-are-not-components)). *Invariants:* INV-06, INV-11.
*Scenarios:* AS-05, AS-08.

### QA-05 Integrity

**Decided** in direction (disposition, sections 3.2 and 3.4), except its
first sentence, which is **Candidate**.

What is recorded about work prevails about the facts it holds
([open](../plans/open-decisions.md#what-operational-history-is-authoritative-for)).
Loss or inconsistency is detectable against expected evidence and an integrity
witness. Independent contributions are protected within supported
operations. The limits of each protection are stated, and no representation
claims more than its sources support. *Invariants:* INV-03, INV-09.
*Guarantees:* history integrity; protection against silent overwrite.
*Scenarios:* AS-04. *Desiderata:* D-07, D-08.

### QA-06 Recoverability

**Decided** in direction (disposition, Decision 4). Recovery by replaying
an event record is one
[candidate realisation](./candidate-realisations.md).

After an interruption, a refusal or a partial success, it can be
established what was accomplished and what remains outstanding, and the
work can be continued or recovered without silently duplicating,
overwriting or reversing independent work. *Invariants:* INV-03, INV-06.
*Guarantees:* protection against silent overwrite; continued availability.
*Scenarios:* AS-04. *Desideratum:* D-09.

### QA-07 Observability

**Candidate**; the last clause is **Decided** (disposition, section 3.4).
Context, intent, progress, decisions and their evidence can be seen and
traced to origin and attribution. What is shown as current says how far it
can be relied on. *Joyful observability* stays an exploratory quality:
watching capable collaborators work together may itself be valuable.
*Invariants:* INV-03, INV-04. *Scenarios:* AS-05. *Desideratum:* D-13.

### QA-08 Composability

**Candidate** (desideratum D-12, agreed design direction; the second sense
was confirmed on 29 November 2026 in its earlier form, worded on Missions).

Two senses. Capabilities such as coordination, isolation, incorporation,
assurance and durable history are useful singly and can be combined when
needed; taking one does not bring the rest. And work composes: a Work
Package may delegate its fulfilment to a further pursuit, with no special
entity per organisational level. *Invariants:* INV-08. *Scenarios:* AS-03.

### QA-09 Adaptability

**Candidate.** New application domains, coordination arrangements, Mission
Types, storage arrangements, harnesses and surfaces are accommodated by
configuration or by a new provider, without changing the shared work
semantics. *Invariants:* INV-01, INV-02, INV-05. *Scenarios:* AS-01, AS-02,
AS-06. *Desiderata:* D-14, D-16.

### QA-10 Testability

**Candidate.** Each guarantee can be verified at the boundary of the
responsibility that provides it, without depending on another component's
internals. Verification may include behavioural scenarios, structural
fitness checks, isolated installation, recovery experiments and fault
injection; a pairing of kinds of verification with kinds of claim is on
[assurance](./assurance.md#a-kind-of-verification-for-each-kind-of-claim).
*Scenarios:* all, through their evidence.

### QA-11 Usability

**Candidate**; the quoted sentence is retained as intended direction by
the Architect (29 November 2026).

The complexity an operator sees reflects the work, not the implementation.
Deliberate friction is preserved where judgement, safety or governance
requires a stop; fewer interactions is not a goal in itself.

"The operator should not need to understand worktrees, event persistence,
internal lifecycle transitions, or service deployment merely to commission
straightforward work."

A stop is useful only if the choice it presents is intelligible
([the Airlock Problem](./assurance.md#the-airlock-problem)). *Refined by:*
[progressive disclosure](../context/principles.md#progressive-disclosure),
[interaction economy](../context/principles.md#interaction-economy),
[expressive coherence](../context/principles.md#expressive-coherence),
[deliberate friction](../context/principles.md#deliberate-friction),
[interaction continuity](../context/principles.md#interaction-continuity).
*Invariants:* INV-12. *Scenarios:* AS-07, AS-10. *Desideratum:* D-18.

### QA-12 Adoptability

**Candidate.** Only the last sentence of the next paragraph is **Decided**
(disposition, Decision 3: progressive formalisation).

A new user, team or domain can start with little set-up and grow into the
system's capability. Simple work stays simple. Work can acquire more
coordination as it needs it, without unnecessarily restarting it or
duplicating its history. *Refined by:*
[progressive disclosure](../context/principles.md#progressive-disclosure),
[expressive coherence](../context/principles.md#expressive-coherence).
*Scenarios:* AS-01, AS-07. *Desiderata:* D-01, D-24.

### QA-13 Enjoyability

**Candidate.** Working with the system is pleasant in its own right: an
independent quality, not a by-product of usability. Voluntary human
mediation can be enjoyable without becoming an operational dependency.
*Refined by:* [enjoyability](../context/principles.md#enjoyability).
*Scenarios:* none yet; how to assess it is not settled.

## Tensions to review

- **Usability against deliberate friction.** Interaction economy must not
  remove a stop that governance or safety needs (QA-11, INV-12). The
  reverse failure: stops so frequent or so opaque that approval becomes
  ceremonial.
- **Integrity against adaptability.** A guarantee available only through
  one arrangement must be stated for that arrangement, not assumed of all
  (QA-05, QA-09, INV-05).
- **Independent evolvability against interoperability.** Independent
  releases depend on how contracts evolve (QA-03, QA-04).

## Sources

- [Architectural disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decisions 1, 3 and 4 and sections 3.2 and 3.4.
- [Untangled Kitty acceptance material](../context/untangled-kitty-acceptance-material-2026-12-11.md):
  the desiderata, with the Architect's emphasis on D-01 and D-12.
- [Founding sources](../context/founding-sources.md): the thirteen names and
  the candidate priorities.
- [Principles](../context/principles.md#operator-experience): the six
  operator-experience principles, retained as intended direction by the
  [rulings of 29 November 2026](../context/architect-rulings-2026-11-29.md).
- Evidence, not a founding source: those principles and the two retained
  sentences under QA-11 and QA-12 were first recorded in section 9 of a
  steer filed with the architecture-recovery investigation,
  `docs/reports/architecture-recovery-assessment/2026-11-28/direction/steer-2026-11-29.md`
  in `open-kitty/spec-kitty` at commit
  [`b77416b`](https://github.com/open-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/direction/steer-2026-11-29.md#9-operator-experience-and-system-feel).
  Appearing there gives a statement no authority.
- The wording of this page before 11 December 2026 is preserved at
  [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/quality-attributes.md).
