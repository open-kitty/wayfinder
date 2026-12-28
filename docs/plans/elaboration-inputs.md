---
title: Elaboration inputs
description: Observations from the inception review about design not yet done, kept as historical review material grouped by the five steps of the superseded model. Not a backlog.
doc_status: deprecated
updated: 2026-11-29T00:00:00Z
type: Plan
kind: Planning
tags: [elaboration, review, inputs]
related:
  - plans/architectural-elaboration
  - plans/open-decisions
  - ref: context/architect-rulings-2026-11-29
    note: Section 2 separates documentation defects from design not yet undertaken.
  - context/inception-dossier
sidebar:
  order: 5
---

# Elaboration inputs

*Plan.*

> [!NOTE]
> **A record from before the reconciliation of 11 December 2026.** This page
> was written for earlier design sessions and is kept as it was. Identifiers
> such as `D-nn` and `DA-nn`, and phrases such as "seven logical
> responsibilities", refer to the reference as it stood then. The current
> reference starts at the [architecture overview](../architecture/README.md);
> what is undecided is on the one [worklist](./open-decisions.md). This page
> decides nothing.

This page keeps observations about design that is not done yet: terms used
and not defined, statements that no register entry carries, and the like. Use
an entry as input when you work on the topic it concerns. The Architect ruled
on 2026-11-29 that such observations are input to later architectural work
and are not turned into remediation tasks
([rulings](../context/architect-rulings-2026-11-29.md), section 2). So this
is not a backlog, and nothing here has to be closed.

The observations come from the alignment review of the inception, made on
2026-11-29 against `main` at commit `be193ef`. The review is not committed to
this repository; "Finding" gives its finding number. "Dossier" names the section
of the [inception dossier](../context/inception-dossier.md) that holds source
material, where the review named one.

**Historical review material.** This page predates the seven-step model of
[architectural elaboration](./architectural-elaboration.md), which superseded
the five-step model (ruling C-02,
[response](../context/architect-response-2026-11-29-strategic-design.md)
section 3). Its groups follow the five earlier steps and are kept as they are,
so that references to them keep working (ruling C-18). The two new steps,
domain decomposition and context boundaries, have no group here. Use an entry
when you work on the topic it concerns. When the design has taken an entry up,
note where; do not delete it.

## 1. Mission definition

| Observation | Finding | Dossier |
|---|---|---|
| "External tracker mappings do not define the domain model" is on no page. | 2.5 (c) | [04](../context/inception-dossier.md#04-generic-coordination-and-recursive-composition) |
| The terms "terminality", "session", "execution attempt", "principal", "agent" and "actor" are used and not defined. | 4.1 | [04](../context/inception-dossier.md#04-generic-coordination-and-recursive-composition) |
| "Progression" is defined for a Mission; pages and the dossier also apply it to work packages. | 4.2 | [04](../context/inception-dossier.md#04-generic-coordination-and-recursive-composition) |

## 2. Coordination semantics

| Observation | Finding | Dossier |
|---|---|---|
| "Pending work must not require a blocked thread" is one bullet on [coordination semantics](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md). No register entry carries it. | 1.8 | [05](../context/inception-dossier.md#05-event-mediated-execution) |
| "Keep mission, work package, execution attempt and session distinct. Preserve principal and agent attribution" is one bullet on the same page. No register entry carries it. | 1.8 | [04](../context/inception-dossier.md#04-generic-coordination-and-recursive-composition) |
| "Evidence" has three senses: what the engine evaluates, investigation findings, and verification evidence. "Outcome" has two: an execution report, and fulfilled versus unfulfilled. | 4.2 | [05](../context/inception-dossier.md#05-event-mediated-execution) |
| D-06 and D-08 carry questions that come only from the investigation: the end state of today's built-in guards, and who certifies the guarantees of a custom mission type. They are labelled with their origin. | 2.7 | none |

## 3. Execution and outcomes

| Observation | Finding | Dossier |
|---|---|---|
| "Integration and landing must preserve work and mission integrity" is one sentence on [coordination semantics](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md). It has no invariant, and the matching candidate scenario was left out (Q-06). | 1.8 | [06](../context/inception-dossier.md#06-persistence-harnesses-and-operator-experience), [08](../context/inception-dossier.md#08-candidate-acceptance-scenarios) |
| A tension on [quality attributes](../architecture/quality-attributes.md#tensions-to-review) refers to "the guarantees of the reference provider". No page states such a guarantee. | 1.10 | [06](../context/inception-dossier.md#06-persistence-harnesses-and-operator-experience) |
| "Event model" in the glossary and the Events responsibility have the same purpose in different words. INV-03 says "the event model"; INV-04 says "Events". "Ledger", "event record" and "event history" are used and not defined. | 4.1, 4.2 | [03](../context/inception-dossier.md#03-logical-architecture) |
| D-10, on the neutral state readout, comes only from the investigation. | 2.7 | none |

## 4. Responsibility allocation

| Observation | Finding | Dossier |
|---|---|---|
| INV-10, INV-11, INV-13 and AS-09 are allocated to "every component" or to "Wayfinder". Neither is one of the seven responsibilities, and "component" is not defined. | 1.7 | [09](../context/inception-dossier.md#09-architectural-authority-and-evolution) |
| "Visible hierarchy must not limit underlying capability" is on no page. | 1.8 | [06](../context/inception-dossier.md#06-persistence-harnesses-and-operator-experience) |
| "Mission planning artefacts are not operational state" is one bullet on [logical architecture](../architecture/logical-architecture.md). No register entry carries it. | 1.8 | [06](../context/inception-dossier.md#06-persistence-harnesses-and-operator-experience) |
| "Stable references", listed under Presentation, is on no page. | 2.5 (d) | [06](../context/inception-dossier.md#06-persistence-harnesses-and-operator-experience) |
| The seven responsibility names, and "component", "responsibility" and "bounded context", are not glossary terms. How the three differ is not stated. | 4.1 | [03](../context/inception-dossier.md#03-logical-architecture) |
| Some scenarios name fewer responsibilities than the invariants they exercise are "upheld by": AS-08 against INV-07 (Charter), AS-07 against INV-05 (Mission Engine; AS-07 adds Presentation), AS-03 against INV-09 (Execution Providers). | 1.6 | none |
| D-03 comes only from the investigation, and D-05 adds its question on resolving a public pointer to a promise in a private store. | 2.7 | none |

## 5. Architectural assurance

| Observation | Finding | Dossier |
|---|---|---|
| INV-13 serves no quality attribute, and no scenario exercises it. | 1.1 | [09](../context/inception-dossier.md#09-architectural-authority-and-evolution) |
| No scenario from the founding sources exercises INV-12. QA-11 lists INV-12 and AS-07, but AS-07 exercises INV-05. A candidate from the advisers' collection, AS-10, was added on 2026-12-01 with no trace drawn up. | 1.2 | none |
| QA-10, QA-12 and QA-13 have no invariant. QA-13 has no scenario. | 1.3 | [07](../context/inception-dossier.md#07-quality-attributes-and-assurance-philosophy) |
| Scenarios claim a quality attribute that none of their invariants serves: AS-05 (QA-04), AS-06 (QA-01, QA-02), AS-07 (QA-11, QA-12), AS-01 (QA-12). | 1.4 | none |
| Scenarios exercise an invariant and omit the attribute it serves: AS-03 (INV-09, QA-05), AS-07 (INV-05, QA-09), AS-08 (INV-07, QA-02), AS-09 (INV-11, QA-01). | 1.5 | none |
| The three assurance layers (Product Promises, Wayfinder, component assurance) were on no page when this was written. Only "Product Promise" was in the glossary. The draft [assurance](../architecture/assurance.md) page now describes them. | 2.5 (a) | [07](../context/inception-dossier.md#07-quality-attributes-and-assurance-philosophy) |
| The "Reconstruct assurance" direction is on no page: change agent testing doctrine early, classify tests by the guarantee they protect, and do not equate green historical tests with architectural fitness. | 2.5 (b) | [07](../context/inception-dossier.md#07-quality-attributes-and-assurance-philosophy) |
| "Portable intent does not require implementation-blind verification" is on no page. QA-10's wording, "without depending on another component's internal structure", is this knowledge base's own and may lean the other way. | 2.5 (e) | [07](../context/inception-dossier.md#07-quality-attributes-and-assurance-philosophy) |
| "Quality attribute", "invariant", and "acceptance scenario" against "acceptance criterion" are not defined. "Ratified", "approved" and "accepted" are used side by side; ADR-0001 defines only "approved". D-04 comes only from the investigation. | 4.1, 2.7 | none |

## Across the steps

| Observation | Finding | Dossier |
|---|---|---|
| "Operator" has two senses: the user of Spec Kitty, and the person who answered the inception questions. Its relation to "owner", "Architect" and "Human in Charge" is not stated. | 4.1 | none |
| "Founding baseline", "steer", "legacy release", "successor", "reference provider" and "obstacle" are not glossary terms. | 4.1 | none |
| The glossary defines intended architecture as "the desired structure and approved evolution"; ADR-0001 §4 has "the desired structure and its evolution". With the glossary's wording, "intended architecture, proposed" reads oddly. | 4.2 | [09](../context/inception-dossier.md#09-architectural-authority-and-evolution) |
| The legacy-track constraints are on no page: keep open-packs pinned before Charter contract alignment, and do not activate incompatible pack or event contracts early. They concern the legacy release, not the intended architecture. | 2.5 (f) | [10](../context/inception-dossier.md#10-two-independent-development-tracks) |
| `docs/architecture/` holds proposed design, where the Doc Kitty convention places present design. The [architecture index](../architecture/README.md) says so, and D-03 covers part of it. | 6.1 | [11](../context/inception-dossier.md#11-founding-documentation-and-publication) |
| The dossier page is longer than the convention's guide of about 300 lines. It is a source record, and the guide is advisory here ([answer Q-14](./open-decisions.md#settled-earlier)). | 6.2 | none |
| ADR-0001 uses the convention's `verified` field as the approval stamp, which changes its usual meaning. ADR-0001 lists this as a risk; D-12 holds the alternative. | 6.3 | none |
