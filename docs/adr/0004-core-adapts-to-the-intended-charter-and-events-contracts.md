---
title: "ADR-0004: Core adapts to the intended Charter and Events contracts"
description: "Accepted - Core adapts to the intended Charter and Events contracts; the wider principle behind it is adopted with a qualification and kept distinct."
doc_status: active
updated: 2026-12-01T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-01T00:00:00Z
type: ADR
kind: ADR
tags: [contracts, responsibility, adaptation, core, charter, events, planning]
related:
  - ref: context/architect-direction-2026-12-01-core-adapts
    note: The Architect's direction on Core, Charter and Events, verbatim.
  - ref: context/architect-direction-2026-12-01-coherence
    note: Section 1 carries the clarifications and the wider formulation.
  - ref: context/architect-direction-2026-12-01-reconciliation
    note: Section 3 confirmed the scope as Core, Charter and Events and left the wider principle pending.
  - ref: context/architect-direction-2026-12-01-principle-views-authorisation
    note: Adopts the wider principle with a qualification and keeps it distinct from the specific decision.
  - ref: context/architect-direction-2026-12-01-final-wording
    note: Retains the five categories and gives the wording of step 2.
  - ref: context/architect-interview-2026-12-01
    note: Answer 7 says the Architect's direction applies from the moment it is given.
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0002-founding-logical-architecture
  - architecture/logical-architecture
  - plans/strategic-direction
---

# ADR-0004: Core adapts to the intended Charter and Events contracts

## Status

Accepted on 2026-12-01 by the Architect, `@stijn-dejongh` (`human:stijn-dejongh`),
holder of the role per [`.github/CODEOWNERS`](https://github.com/open-kitty/wayfinder/blob/main/.github/CODEOWNERS). The
Architect first approved the record in principle, "subject to final
inspection and explicit acceptance of the wording"
([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
section 1), and then gave the acceptance in these words, to the coordinating
agent session, in the preparation of
[open-kitty/wayfinder#6](https://github.com/open-kitty/wayfinder/pull/6):
"Agreed on ADR. You may mark ready."
([record](../context/architect-acceptance-2026-12-01-adr-0004.md))
[ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2 asks
for confirmation in the pull request that introduces the record. The Architect
confirmed the acceptance on 2026-12-01 in the maintainer landing pass of
[#6](https://github.com/open-kitty/wayfinder/pull/6), and this is recorded in
[this comment](https://github.com/open-kitty/wayfinder/pull/6#issuecomment-7328376560).

> Note, 11 December 2026: Part A is qualified by
> [ADR-0005](./0005-problem-space-direction-and-authority-over-meanings.md)
> for the Events contract only; the Charter obligation and Part B stand.
> This note is a pointer added on the Architect's instruction; the record's
> text is unchanged.

> Note, 11 December 2026: A5 ("Each component keeps authority over its own
> contracts and design") is read with
> [ADR-0005](./0005-problem-space-direction-and-authority-over-meanings.md)
> and the proposed
> [ADR-0006](./0006-component-contracts-and-semantic-authority.md): a
> component owns its technical contract; a domain responsibility owns the
> semantic meaning it expresses. This note is a pointer; the record's text
> is unchanged.

> Note, 16 December 2026: A4 ("No additional service integration is to be
> introduced into Legacy merely to satisfy the successor architecture") is
> read with
> [ADR-0007](./0007-core-executes-work-and-consumes-established-governance.md),
> section 7: with one evolving product line, A4 does not constrain the
> governance capability replacement on that line; it still keeps
> integration out of the RC9 baseline when architecture is its only
> reason. This note is a pointer; the record's text is unchanged.

> Note, 17 December 2026: Part A ("Core adapts to the intended Charter and
> Events contracts") is read with the
> [agreed design of 17 December 2026](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md)
> for transition legality: operational coordination, currently realised
> in Core, interprets and executes transitions, and Events records them
> without deciding whether they are permitted. On that matter Core does
> not adapt to a lifecycle rule held in the Events contract. The Charter
> obligation and Part B stand. This note is a pointer added on the
> Architect's instruction; the record's text is unchanged.

> Note, 21 December 2026: Part A's Charter obligation is read with
> Keystone disposition D1, confirmed as the Architect's direction
> ([source record](../context/architect-handover-2026-12-21-keystone-consolidated.md)).
> Wayfinder describes the intended semantics; Charter owns and publishes
> the authoritative technical contract of each release; Core adapts to the
> supported published contract, through instruments such as generated
> clients. Where that contract fails to represent the intended semantics,
> Charter is corrected, not Core's duplicated representation. A release
> contract binds interaction with that release and is not an immutable
> architectural commitment; there is no parallel canonical schema. A
> narrow, temporary adaptation in a consumer is permitted only as
> disposition Q5 bounds it. Read with the
> [logical architecture](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation). This note is
> a pointer added on the Architect's instruction (Q6); the record's text
> is unchanged.

The record carries two things at different levels of abstraction, and the
Architect asks that they stay distinct:

- **Part A, the specific strategic decision.** Core (the existing spec-kitty
  implementation, which today carries several responsibilities at once)
  adapts to the intended Charter and Events contracts. Given as direction
  on 2026-12-01; accepted with this record.
- **Part B, the broader architectural principle.** The intended, governed
  contract takes precedence over incidental implementation constraints,
  throughout the ecosystem. The Architect adopted it on 2026-12-01 "with a
  qualification"
  ([direction](../context/architect-direction-2026-12-01-principle-views-authorisation.md)).
  Before that it stood as an adviser's recommendation.

**Editorial corrections.** Recorded as the Architect's
[rulings](../context/architect-rulings-2026-11-29.md) of 2026-11-29,
section 1, require. No decision text changed.

| Date | Correction | Where |
|---|---|---|
| 2026-12-11 | The pointer note to ADR-0005 added to Status, on the Architect's instruction given in answer to Operation Clear Deck's referral. | Operation Clear Deck ([commission](../context/architect-direction-2026-12-11-clear-deck.md)) |
| 2026-12-11 | A second pointer note added to Status: A5 is read with ADR-0005 and ADR-0006, as the Architect's disposition of Operation Clear Deck, section 3, asks ("Explicitly reconcile the accepted decision records with this direction"). No decision text changed. | Operation Clear Deck ([disposition](../context/architect-disposition-2026-12-11-clear-deck.md)) |
| 2026-12-11 | The target of the D-05 link in A5 changed to `#left-to-solution-design`, because the open-decisions page was reorganised into one worklist. Link text and wording unchanged. | Operation Clear Deck ([commission](../context/architect-direction-2026-12-11-clear-deck.md)) |
| 2026-12-16 | A third pointer note added to Status: A4 is read with ADR-0007, section 7 (proposed when the note was written; accepted by the Architect later the same day, and the note's wording updated to match). Added in the pull request that reconciles ADR-0007 for Operation Saving Grace, whose commission asks to "Reconcile ADR-0004 A4 and your proposed ADR-0007 with this direction" and to make sure the Legacy restriction "does not accidentally constrain the successor direction on the single product line". The commission was relayed by a dispatching session and the operator confirmed the work in the recording session; the note awaits the Architect's review in that pull request. No decision text changed. | Operation Saving Grace SG-6 ([record](../context/architect-direction-2026-12-16-saving-grace-sg6.md)) |
| 2026-12-17 | A fourth pointer note added to Status: Part A is read with the agreed design of 17 December 2026 for transition legality. That design reached the recording session by relay and was confirmed there by the operator, as its [record](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md) states. The note's wording was drafted by the agent session preparing [open-kitty/wayfinder#71](https://github.com/open-kitty/wayfinder/pull/71), and the note awaits the Architect's review in that pull request. No decision text changed. | On the Architect's instruction, given to the agent session preparing [open-kitty/wayfinder#71](https://github.com/open-kitty/wayfinder/pull/71) on 17 December 2026 in these words: "add the pointer notes to ADR-0007 and ADR-0004" |
| 2026-12-21 | A fifth pointer note added to Status: Part A's Charter obligation is read with Keystone disposition D1. No decision text changed. | On the Architect's instruction, Keystone ruling Q6: "Qualify Wayfinder ADR-0004 and ADR-0006 through dated pointers to D1", confirmed first-hand as the Architect's direction in the recording session on 21 December 2026 ([source record](../context/architect-handover-2026-12-21-keystone-consolidated.md)) |
| 2026-12-13 | A `verified` stamp added to the frontmatter (`human:stijn-dejongh`, 2026-12-01), recording the acceptance stated under Status, so that the check that every `active` page carries `verified` passes. The acceptance time was not recorded; the stamp reads midnight UTC of the acceptance date. No decision text changed. | The Architect's instruction in the dispatching session ([recorded on the pull request](https://github.com/open-kitty/wayfinder/pull/43#issuecomment-7671475589)), 2026-12-13: "enforce verified on active pages through that follow-up PR"; [open-kitty/wayfinder#43](https://github.com/open-kitty/wayfinder/pull/43) |

## Context

Spec Kitty has capabilities that others consume through contracts. Charter and
Events are two of them. The component called Core coordinates work and is
today a consumer of both.

Core is older than those contracts. It carries its own representations,
lifecycle assumptions and implementation choices. When Core and a contract
disagree, the easy path is to bend the contract until Core fits. Each such
bend makes Charter or Events carry a piece of Core's history, and the contract
stops describing what the capability is meant to do.

The Architect gave a direction on this on 2026-12-01, titled
[Core, Charter and Events](../context/architect-direction-2026-12-01-core-adapts.md),
and called "Core adapts" "the most often overlooked planning approach".

A wider formulation followed the same day, in the direction titled
[ADR-0004, Wayfinder's purpose and architectural coherence](../context/architect-direction-2026-12-01-coherence.md),
section 1. A later direction, on the
[reconciliation](../context/architect-direction-2026-12-01-reconciliation.md),
stated that the confirmed scope was Core, Charter and Events, and that the
wider formulation was an adviser's recommendation pending explicit approval.
The Architect then
[adopted the wider principle](../context/architect-direction-2026-12-01-principle-views-authorisation.md)
with a qualification, and asked that the specific decision and the principle
stay distinct: "They operate at different levels of abstraction."

## Part A: the specific strategic decision

Quoted text is from the directions.

### A1. Who adapts

"Core is the adapting consumer of the intended Charter and Events contracts."

"Do not modify Charter or Events semantics merely to accommodate historical
Core implementation choices, internal representations, lifecycle assumptions
or compatibility difficulties."

"Implementation convenience is not sufficient justification for changing an
upstream semantic contract."

"Preserve the intended architecture, not historical implementation
dependencies."

### A2. When an incompatibility is discovered

1. "Establish the intended contract and the actual consumer behaviour."
2. "Determine the nature of the incompatibility and which responsibilities,
   contracts, implementation constraints, or product needs are implicated."
3. "Prefer correcting Core or its adaptation layer where the incompatibility
   originates in Core."
4. "Escalate genuine defects or deficiencies in Charter or Events
   independently, with evidence of the violated guarantee or unmet product
   requirement."

"An incompatibility need not imply that either component has violated its
responsibilities." Step 2 is the Architect's
[later wording](../context/architect-direction-2026-12-01-final-wording.md).
The first direction read "Identify which component violates its own
responsibility", which presupposed a violation. The kinds of incompatibility
that step 2 distinguishes are in B3.

Genuine upstream defects remain open to challenge; step 4 is the route.

### A3. Direction of adaptation, not implementation topology

"The existing Core implementation is not an architectural commitment."

"Whether its current responsibilities remain together, are decomposed, migrate
to another implementation, or are realised through different components
remains an architectural and engineering question."

"We are designing the intended ecosystem, then determining how to get there."

"The decision establishes the direction of adaptation, not the eventual
implementation topology."

### A4. The legacy release

"No additional service integration is to be introduced into Legacy merely to
satisfy the successor architecture."

"Charter and Open Packs are not required to maintain compatibility with the
rc9 distribution. Current Core mainline may be examined for integration
assessment and research, without granting its implementation normative
authority over the intended contracts."

"Legacy qualification remains a separate undertaking." "Respect the approved
release scope and component boundaries."

### A5. What Part A does not settle

- **Activation authority.** "Do not treat ADR-0004 as implicitly resolving the
  conflicting records concerning activation authority." The passages of those
  records are set out, without a reconciliation, in the
  [research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md).
- **Allocation.** It assigns no logical responsibility to any component.
  Allocation stays open
  ([D-05](../plans/open-decisions.md#left-to-solution-design)).
- **Any component's authority.** Each component keeps authority over its own
  contracts and design
  ([ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §7).

## Part B: the broader architectural principle

Adopted by the Architect on 2026-12-01, with a qualification. B1 and B2 give
the adoption in the Architect's words first, then the fuller wording of the
earlier direction that first carried the principle.

### B1. The principle

"The intended, governed contract takes precedence over incidental
implementation constraints."

"This should apply throughout the ecosystem, not exclusively to Core, Charter,
and Events."

Earlier wording, kept for context; not part of what the Architect adopted:
"Where a capability publishes an intended, governed
contract, consumers should adapt to that contract rather than treating their
existing implementation as the default authority over its design." It named
"Core in its current form", "Future realisations of Core's responsibilities",
"Other consumers of Charter and Events" and "Other ecosystem capabilities
publishing governed contracts".

### B2. The qualification

"However, consumers may expose legitimate deficiencies in a contract.
Adaptation is not blind compliance, and publishing a contract does not confer
unlimited architectural authority upon its publisher."

The earlier wording: "The principle does not imply that every published
contract is correct, immutable, or exempt from constructive challenge."
"Consumer experience may expose genuine omissions, contradictions, usability
problems, or inappropriate responsibility allocations. Such findings should
inform the evolution of the contract through the appropriate design and
governance process."

### B3. Kinds of incompatibility

"Do not automatically classify incompatibility as a defect in either party."
"Distinguish:

- Consumer non-conformance.
- Contract deficiencies.
- Incorrect responsibility allocation.
- Integration and migration difficulties.
- Legitimate changes in product needs."

The Architect has confirmed these five categories are retained.

## Consequences

### Of Part A

- One default answers a question that otherwise gets argued case by case:
  when Core and an intended Charter or Events contract disagree, Core's
  existing implementation is not the default authority over the contract.
- Charter and Events can be designed and judged against what they are meant to
  do, independently of Core's history.
- Plans can start from the intended contract: what does the contract intend,
  and what must Core change to use it, before what must the contract become
  so that Core need not change (the editors' framing).
- Core carries the cost of adapting. An adaptation layer may grow and has to
  be maintained.
- Step 1 needs the intended contract to be knowable. Where a published
  contract and the intent behind it differ, the intent has to be established
  before the steps can be followed.

### Of Part B

- The same default holds for every consumer of an intended, governed
  contract, and for capabilities beyond Charter and Events.
- A publisher does not gain unlimited authority by publishing. A consumer
  that finds a legitimate deficiency raises it; it does not comply blindly
  and does not bend the contract on its own.
- "Governed contract" needs to be understood; it is not defined here.
- Read generally, the principle could be taken to imply a settled
  integration topology. It does not: A3 applies to the principle as well. It
  fixes a direction of adaptation, not a topology.

### Risks

- Part A could be read as "Core is always wrong". It is not: steps 1 and 2
  come first, an incompatibility need not be anyone's violation, and step 4
  exists.
- The principle could be read as "the publisher is always right". B2 is the
  guard.
- The two parts could be merged in a reader's mind. Part A is a decision
  about three named components now; Part B is a principle for the ecosystem.

## Not stated here

Which process is "the appropriate design and governance process" for a given
challenge is not stated. Where the challenge is an incorrect responsibility
allocation, more than one capability is concerned.

Where the intended Charter and Events contracts are written down is not
stated in Wayfinder. Wayfinder does not hold or restate component contracts.

## Alternatives considered

### Change the upstream contract when Core cannot easily follow it

Rejected by the direction: "Implementation convenience is not sufficient
justification for changing an upstream semantic contract."

### Decide each incompatibility on its merits, with no default

Not proposed. It leaves the same question to be argued each time. The
Architect called "Core adapts" "the most often overlooked planning approach".

### Record only the general principle, or only the specific decision

Set aside. The Architect asks to "keep the distinction between the specific
strategic decision and the broader architectural principle".

## References

- The Architect's directions of 2026-12-01:
  [Core, Charter and Events](../context/architect-direction-2026-12-01-core-adapts.md);
  [ADR-0004, Wayfinder's purpose and architectural coherence](../context/architect-direction-2026-12-01-coherence.md),
  section 1;
  [the reconciliation](../context/architect-direction-2026-12-01-reconciliation.md),
  section 3;
  [the general principle, the three views and authorisation integrity](../context/architect-direction-2026-12-01-principle-views-authorisation.md);
  [the wording of step 2 and the five categories](../context/architect-direction-2026-12-01-final-wording.md).
- [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2
  (approval) and §7 (component authority).
- [Logical architecture](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation),
  "Contracts and the direction of adaptation".
- [The activation authority records](https://github.com/open-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md).
