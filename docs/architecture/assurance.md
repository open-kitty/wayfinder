---
title: Assurance and effective human governance
description: How a guarantee of the architecture is traced to evidence that it holds, what an assurance practice may not infer, and the Airlock Problem of consent without a choice.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [assurance, human-in-charge, traceability]
related:
  - architecture/quality-attributes
  - architecture/invariants
  - architecture/acceptance-scenarios
  - ref: architecture/domain/organisational-domain
    note: Defines an assurance claim, and who answers, who decides and who acts.
  - ref: context/principles
    note: Human in Charge and deliberate friction, which the Airlock Problem tests.
  - context/architect-disposition-2026-12-11-hidden-treasure
sidebar:
  order: 10
---

# Assurance and effective human governance

*View: logical architecture.*

Assurance is the practice of tracing a guarantee of the architecture from a
quality attribute to evidence that it holds. This page describes that
practice, and the conditions under which human authority over a decision is
real and not merely recorded.

The page describes properties the intended system is meant to have. It sets
no rules for contributors; ways of working belong to Charter. Statements are
**Candidate** unless marked **Decided**. What an assurance claim *is* is
defined once, under
[assurance claims](./domain/organisational-domain.md#assurance-claims).

## What assurance covers

**Candidate.** Wayfinder holds a technology-agnostic account of the
ecosystem: responsibilities, the meanings and guarantees intended, the
[quality attributes](./quality-attributes.md), the
[invariants](./invariants.md) and the
[acceptance scenarios](./acceptance-scenarios.md). A scenario is compiled to
an executable check where that is feasible. The adapter that binds a
scenario to one technology is kept apart from the intent, so the intent
survives a change of technology. No component depends on Wayfinder
operationally (INV-10). Work refers to the constraints and evidence that
apply to it; Wayfinder owns neither its progression nor its acceptance.

Three things are kept apart:

- a **Product Promise**: what a user is promised, held outside Wayfinder.
  Product Promises exist today (confirmed by the Architect). One that is
  supported stays in force until an explicit decision changes it;
- an **invariant** or intended guarantee: what must hold whatever the
  implementation, held here;
- an **implementation test**: how one implementation checks itself, held by
  the component.

## The traceability chain

```mermaid
flowchart LR
    QA["Quality attribute<br/>QA-nn"]
    DEC["Decision<br/>ADR or open decision"]
    INV["Invariant or guarantee<br/>INV-nn"]
    AS["Acceptance scenario<br/>AS-nn"]
    VB["Verification binding<br/>specific to a technology"]
    EV["Evidence<br/>bound to a revision"]
    QA --> DEC
    DEC --> INV
    INV --> AS
    AS --> VB
    VB --> EV
```

An arrow means "is traced to". The diagram shows a conceptual chain, not a
process to follow, a runtime dependency or a mandatory sequence.

For a building: "people are safe in an earthquake" (quality), a braced frame
(decision), "every load has a path to the foundation" (invariant), "the
design earthquake leaves the frame standing" (scenario), the engineer's
calculation for this steel (binding), the signed calculation for drawing
revision C (evidence).

The first four links are held in Wayfinder and its
[decision records](../adr/README.md). The last two are not: evidence stays
with the component, and how an expectation is bound to a component's
verification is not settled ([worklist](../plans/open-decisions.md#left-to-solution-design)).

## A kind of verification for each kind of claim

**Candidate.** No tool is named.

| Claim about | A fitting kind of verification |
|---|---|
| Behaviour | A behaviour scenario |
| Structure | An assertion over the dependency graph |
| Independence | Installing the part alone, in isolation |
| Recovery | Injecting a fault and observing recovery |
| Performance | A benchmark |
| Security | A negative permission test: the forbidden act is tried and refused |

## Intent, implementation and plan

**Decided**
([ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md); direction
of 1 December 2026).
Wayfinder holds the as-designed architecture and the strategic trajectory;
as-built descriptions and evidence stay with the components. Wayfinder may
cite as-built evidence when explaining a decision without becoming
responsible for maintaining it. That intent is never regenerated from
implementation is **Candidate**: neither record states it.

A deviation is explicit and approved
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md),
section 8). **Candidate** addition: it also carries its scope, rationale,
owner and resolution condition.

## Guarantees outlive mechanisms

**Decided** in direction (disposition: "Preserve the purpose. Reconsider
the machinery."); the working rule is **Candidate**.

A guarantee is protected at a stable boundary before the structure behind
it is replaced. Tests and checks that are coupled to a mechanism are
retired together with that mechanism. A replacement is not required to keep
the old internal tests passing unchanged. A successor design does not
inherit the remediation requirements of the existing implementation; what
was learned there is evidence for design, not a requirement.

The order in which kinds of evidence are combined: "Deterministic evidence
first, independent interpretive review second, human authority throughout."

## Who decides what, and what evidence keeps

**Decided** (disposition, sections 3.3 and 3.4). An assurance practice does
not infer more than its evidence supports:

- A caller-supplied actor label does not establish decision authority.
- A different reviewer label does not establish independence.
- A record that work was completed or accepted earlier does not establish
  that its contribution is still present or applicable in the current
  result.
- A claim says what it means, which conditions support it and what limits
  apply. Independent review is used where the context warrants it, not
  everywhere.

The distinctions behind the first two are at
[who answers, who decides, who acts](./domain/organisational-domain.md#who-answers-who-decides-who-acts);
the third is at
[historical evidence and current applicability](./domain/decisions-and-operational-history.md#historical-evidence-and-current-applicability).
What a given claim is taken to establish is
[open](../plans/open-decisions.md#what-an-assurance-claim-establishes).

**Candidate**, from the Architect's advisers:

- **Product authority and technical authority.** The Architect decides
  promises, accepted outcomes and permissible consequences. Engineers
  derive reliable mechanisms.
- **Three things often run together.** A capability that is required, a
  mechanism that provides it, and a combination that is merely permitted.
- **Work and attestation.** Preserving work is distinct from preserving the
  validity of an attestation about it. Invalidating an attestation revokes
  its authority. It does not erase the record that the attestation was made
  and later invalidated. A withdrawn safety certificate stays in the file,
  marked withdrawn.

## The Airlock Problem

The Architect stated this concern on 30 November 2026 as the largest
anticipated failure mode. It is testimony, not a measured frequency.

Decisions put to the person in charge are either trivial or prohibitively
complicated. Issue numbers stand in for explanations. Options come without
trade-offs. Batches of many decisions overwhelm judgement. An accidental or
misregistered approval can have serious consequences.

The Architect's deliberately nonsensical illustration, kept verbatim:

```text
"OPERATOR! A decision is needed! Shall we reverse-distribute the chrystal matrix? The hopscothcety has become entangled with the historical records, and as such the laser grid alignment has consequently shown a deterioration in the artificial gravity enforcement! 

Realign?

a. Yes ( recommended )
b. No
c. other
"

'euhm, yes. I guess'

"THE OPERATOR HAS SPOKEN. AIRLOCK THE ORGANICS!"
```

The Architect's representative response:

> I can not rule on this, you have given me a slew of issue numbers that mean
> nothing to me, you haven´t described the problem, and your suggested options
> do not contain a trade-off description. Try again, interview me on at the
> time, rather than give me 20 decisions to make, give me enough context and
> trade-off descriptions TO ACTUALLY MAKE A FUCKING CHOICE

The example "serves a serious architectural purpose: demonstrating the
difference between nominal human authorisation and meaningful human
governance." The principle:

> Human in charge requires intelligible choices, not merely opportunities to
> consent. A recorded approval is not proof of informed judgement.

Five ways it fails:

| Failure | Plain meaning |
|---|---|
| Manufactured authority | An approval is obtained from someone who could not judge it, then cited as their decision. |
| Implementation jargon | The question is put in the machinery's words, not in terms of what the person cares about. |
| Biased recommendations | One option is marked "recommended" without reasons, so the answer is steered. |
| Scope inflation | A narrow yes is treated as permission for something wider. |
| Accountability laundering | Responsibility passes to the person who approved, away from whoever framed the choice. |

### Human authority and authorisation integrity

**Decided** as a distinction (direction of 1 December 2026):

| | Establishes |
|---|---|
| **Human authority** | "who has the right to decide" |
| **Authorisation integrity** | "what a particular authorisation actually permits" |

"A system can respect the first whilst violating the second. For instance,
an authorised human may approve an operation whose actual consequences
extend beyond the scope presented to them. The system has obtained
permission from the correct person but has failed to preserve the integrity
of that permission."

Human authority is
[INV-12](./invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step).
Authorisation integrity is a separate
[candidate without a number](./invariants.md#candidates-without-a-number);
its wording is not settled.

### Candidate design implications

**Candidate**, stated as properties of the intended system and its
interactions. Mechanisms remain to be designed.

- Routine decisions are delegated within established authority.
- A meaningful decision reaches the person with a plain-language problem,
  its context, the viable options, their trade-offs and consequences, and a
  reasoned recommendation.
- Deliberation can be a conversation, one decision at a time, instead of a
  bulk questionnaire.
- Asking for clarification, deferring and refusing are never read as
  assent.
- An authorisation is bound to the decision and scope that were understood.
- A consequential or irreversible action resists accidental input and
  ambiguous assent.
- Deliberate friction is proportional to consequences. It is not an
  approval stop applied to everything.
- Exploration, deliberation, commitment and execution are distinguished.
- An illustrative statement is not turned into a binding requirement.

Related: the principles
[Human in Charge](../context/principles.md#human-in-charge-and-intelligible-choices)
and [deliberate friction](../context/principles.md#deliberate-friction);
[QA-11 usability](./quality-attributes.md#qa-11-usability); scenario
[AS-10](./acceptance-scenarios.md#scenario-notes); and
[operational awareness](./domain/operational-awareness.md), the concern that
makes a choice intelligible to the person asked.

## Sources

- [Architectural disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: sections 3.2 to 3.4 and its closing line.
- [Reconciliation direction of 1 December 2026](../context/architect-direction-2026-12-01-reconciliation.md):
  the collection prepared by the Architect's advisers, from which the
  traceability chain, the kinds of verification, the Airlock Problem and
  the candidate statements come.
- [Direction of 1 December 2026 on principle, views and authorisation](../context/architect-direction-2026-12-01-principle-views-authorisation.md):
  the three views, and human authority against authorisation integrity.
- [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
  and [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md).
- [Inception dossier](../context/inception-dossier.md#07-quality-attributes-and-assurance-philosophy):
  the three assurance layers.
- Research, not guidance: the
  [semantic firewall](https://github.com/open-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md#a-candidate-practice-the-semantic-firewall),
  a neighbouring candidate practice about how a decision is put to the
  person deciding.
- The wording of this page before 11 December 2026, including the candidate
  guardrail ideas and the table of named failure patterns, is preserved at
  [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/assurance.md).
