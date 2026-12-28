---
title: Acceptance scenarios
description: The acceptance scenarios AS-01 to AS-11, ten candidate and one decided, by which anyone could observe that the architecture holds, and how they relate to the journeys.
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Architecture
kind: Reference
tags: [acceptance, scenarios, register]
related:
  - context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence
  - architecture/quality-attributes
  - architecture/invariants
  - architecture/observed-implementation
  - ref: architecture/domain/scenarios
    note: The representative scenarios and the journeys UJ-01 to UJ-17.
  - ref: architecture/assurance
    note: The Airlock Problem, which AS-10 illustrates.
sidebar:
  order: 8
---

# Acceptance scenarios

*View: logical architecture.*

An acceptance scenario describes behaviour by which anyone could observe
that the architecture holds. This page holds eleven, AS-01 to AS-11.

AS-01 to AS-10 are **Candidate**; AS-11 is **Decided** as an
illustrative scenario ([notes](#scenario-notes)). They are inputs for review. They are not Product
Promises, and they do not claim that any existing implementation conforms;
obstacles observed in an implementation are
[evidence](./observed-implementation.md) held outside Wayfinder.

| Id | Scenario | Responsibilities | Exercises |
|---|---|---|---|
| AS-01 | Work in a non-software application domain is coordinated, directly or with a newly defined Mission Type, without changing the shared work semantics or the capability that coordinates work. | Establishing what applies; coordinating work | INV-01, INV-02; QA-01, QA-09, QA-12 |
| AS-02 | A Mission Type's lifecycle, where it defines one, changes without changing the shared work semantics. | Establishing what applies; coordinating work | INV-01, INV-02; QA-02, QA-09 |
| AS-03 | A Work Package delegates its fulfilment to a further pursuit; the outcome returns as evidence and does not by itself fulfil the Work Package. | Coordinating work | INV-08, INV-09; QA-08 |
| AS-04 | After an interruption, what was accomplished and what remains outstanding can be established, and the work continues as the same Work Package, without a silently duplicated or lost effect. | Coordinating work; custody of contributions and results; operational record and awareness | INV-03, INV-06; QA-05, QA-06 |
| AS-05 | A different presentation surface is introduced without a new authoritative state model. | Presentation and interaction; operational record and awareness | INV-04; QA-04, QA-07 |
| AS-06 | The storage arrangement changes without changing the shared work semantics, and any guarantee available only through the earlier arrangement is stated. | Custody of contributions and results; coordinating work | INV-05; QA-01, QA-02, QA-09 |
| AS-07 | Straightforward work runs on the reference Git arrangement without the operator manipulating Git directly. | Custody of contributions and results; presentation and interaction | INV-05; QA-11, QA-12 |
| AS-08 | Unsupported or unauthorised execution semantics are refused explicitly instead of silently degraded. | Adapting guidance to the performer; performing work; coordinating work | INV-06, INV-07; QA-04 |
| AS-09 | Components remain independently buildable and operable without Wayfinder being available. | Every component | INV-10, INV-11; QA-03 |
| AS-10 | An operator can ask for an explanation of a consequential decision and deliberate without authorising it; a tentative or accidental response does not authorise a broader action. | Not yet drawn up | QA-11; relates to INV-12 and authorisation integrity |
| AS-11 | A pack introduces a Mission Type with its own Work Package states. The executor obtains the definition, applies it and establishes the transition; the record accepts the resulting fact without knowing that lifecycle or requiring a pre-existing software-development state; a reader may project the state by its own name. A disallowed transition is refused by coordination, and an override is an attributable, authorised decision. | Establishing what applies; coordinating work; operational record and awareness | INV-01, INV-02, INV-06; QA-01, QA-09 |

The identifiers in the last column refer to
[guarantees and invariants](./invariants.md) and
[quality attributes](./quality-attributes.md). QA-10 testability applies to
every scenario through its evidence and is not repeated.

## Scenario notes

**AS-01.** Adding a Mission Type by configuration, without modifying an
engine, is the boundary test of the lifecycle-interpreter candidate
([candidate realisations](./candidate-realisations.md)). A writing,
research or cooking undertaking is a fair case. Fulfilment, not mere
termination, is what the scenario checks.

**AS-02.** It applies only to arrangements that use a Mission Type.

**AS-03.** How the outcome is weighed, and how cycles are prevented, are
left to solution design.

**AS-04.** Recovery by replaying an event record is the candidate's way of
meeting it, not part of the scenario.

**AS-06.** The added clause is from desideratum D-16: storage independence,
with the guarantees of a particular arrangement kept explicit.
[The Architect's later persistence ruling](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md), 25 December,
distinguishes continuity (AS-04: recover the same authoritative history
through the configured arrangement) from portability (history accompanies
a clone and remains accessible without the original arrangement). Core's
checkout location must not determine Events' storage. Qualify the actual
configured arrangement; a storage choice that does not supply clone-local
portability must not be presented as doing so. This clarifies the existing
scenarios, not a new acceptance gate.

**AS-07.** It is read with the sentence quoted under
[QA-11](./quality-attributes.md#qa-11-usability). Deliberate stops that
governance requires still apply.

**AS-08.** A capability a contract can express but no performer supports is
refused, not approximated.

**AS-10.** Added on 1 December 2026; it is not from the founding sources.
The illustration: an operator on a phone receives a consequential decision
request with unfamiliar references and incomplete trade-offs. They can
request an explanation and deliberate without authorising execution. A
tentative or accidental response cannot silently authorise a broader
destructive action. Routine delegated work need not interrupt the operator.
It is a design concern and an illustration, not an implementation
prescription. Background:
[the Airlock Problem](./assurance.md#the-airlock-problem).

**AS-11.** **Decided** as an illustrative acceptance scenario
([agreed design of 17 December 2026](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md),
as relayed and confirmed): "A pack introduces a publishing Mission Type
with its own Work Package states, for example draft → editorial_review →
published. The governed executor obtains the definition through Charter,
applies it, and establishes the authorised transition. Events accepts the
resulting fact without knowing the publishing lifecycle or requiring a
pre-existing software-development lane. A consumer may project the
resulting state as "published"." An ungoverned executor uses an
explicitly supplied definition instead. The identifiers in the last
column are this page's reading and are Candidate. A run of a similar
case on released software, and where it stopped, is
[evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/experiments.md)
held apart. It sharpens AS-01 and answers part of what was asked of the
boundary test: the record's keeper decides no transitions.

## Scenarios and journeys

The seventeen journeys UJ-01 to UJ-17, with their candidate acceptance
criteria, are the acceptance material for operational coordination. They
are indexed at
[the journeys](./domain/scenarios.md#the-journeys-uj-01-to-uj-17) and are
not restated here. The scenarios on this page are checks at the level of
the ecosystem: boundaries, replaceability and independence.

Where the two meet: AS-04 with UJ-08 and UJ-17 (interruption and partial
success); AS-06 with UJ-14 and UJ-15 (other storage and execution
arrangements); AS-01 and AS-07 with UJ-01 (simple work stays simple).

## Refinement

When the Architect accepts a scenario, it is refined with:

1. **Stimulus**: what happens.
2. **Context**: the configuration and state it happens in.
3. **Expected response**: what must be true afterwards.
4. **Measurable criterion**: how pass or fail is decided.
5. **Responsible boundaries**: which responsibilities owe the response.
6. **Verification evidence**: what each responsible component provides, at
   which revision.

A refinement prescribes no mechanism unless the guarantee requires one. It
distinguishes fulfilment from mere termination, and explicit human
authority from mandatory manual approval at every step.

## Sources

- [Inception brief](../context/inception-brief.md#candidate-acceptance-scenarios)
  and [inception dossier](../context/inception-dossier.md#08-candidate-acceptance-scenarios):
  AS-01 to AS-08 in their original form; AS-09 is the dossier's ninth
  scenario. The dossier's tenth, on a qualified release, was left out by
  the Architect on 29 November 2026; AS-10 does not take its place.
- [Reconciliation direction of 1 December 2026](../context/architect-direction-2026-12-01-reconciliation.md):
  the collection from which AS-10 comes.
- [Architectural disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026, and
  [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md):
  the direction that the restated scenarios follow.
- [Untangled Kitty acceptance material](../context/untangled-kitty-acceptance-material-2026-12-11.md):
  the journeys, their criteria and the desiderata.
- The wording of this page before 11 December 2026 is preserved at
  [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/acceptance-scenarios.md).
