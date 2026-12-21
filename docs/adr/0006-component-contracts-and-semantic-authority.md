---
title: "ADR-0006: Component contracts and semantic authority"
description: "A component owns its technical contract, a domain responsibility owns the meaning it expresses; reconciles ADR-0001, ADR-0004 and ADR-0005."
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-11T00:00:00Z
type: ADR
kind: ADR
tags: [authority, contracts, components, event-mediation, charter]
related:
  - ref: context/architect-disposition-2026-12-11-clear-deck
    note: The source of the direction this record carries, section 3, verbatim.
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - architecture/logical-architecture
  - architecture/candidate-realisations
  - plans/open-decisions
---

# ADR-0006: Component contracts and semantic authority

## Status

Accepted on 2026-12-11 by the Architect, `@stijn-dejongh` (`human:stijn-dejongh`),
on the Architect's instruction.

The direction this record carries was approved by the Architect in the
[disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md)
of 11 December 2026, section 3, which also asks: "Explicitly reconcile the
accepted decision records with this direction. Preserve their historical
provenance and identify any superseded obligations." This record is that
reconciliation. Asked on 11 December 2026 what status the record should
carry, the Architect answered "Record as Accepted now"
([the Architect's answers](../context/architect-answers-2026-12-11-clear-deck.md#5-adr-0006)).
The marker was entered by the agent session running Operation Clear Deck on
that instruction, which was given before the Architect had read the
record's text. Confirmation in the pull request that introduces the marker,
which [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md)
§2 provides for, is given by the Architect's review of pull request 28.

> Note, 21 December 2026: section 1 is read with Keystone disposition D1,
> confirmed as the Architect's direction
> ([source record](../context/architect-handover-2026-12-21-keystone-consolidated.md)).
> Charter, as the component, owns and publishes the authoritative
> technical contract of each release; Wayfinder describes the intended
> domain semantics and collaboration contracts the contract expresses.
> Where they diverge, the published contract is corrected in Charter,
> and consumers do not keep corrected copies of their own. The row on
> ADR-0004 Part A in section 4 is read with the pointer note of the same
> date on ADR-0004. Read with the
> [logical architecture](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation). This note is
> a pointer added on the Architect's instruction (Q6); the record's text
> is unchanged.

**Editorial corrections.** Recorded as the Architect's
[rulings](../context/architect-rulings-2026-11-29.md) of 2026-11-29,
section 1, require. No decision text changed.

| Date | Correction | Where |
|---|---|---|
| 2026-12-21 | A pointer note added to Status: section 1 is read with Keystone disposition D1. No decision text changed. | On the Architect's instruction, Keystone ruling Q6: "Qualify Wayfinder ADR-0004 and ADR-0006 through dated pointers to D1", confirmed first-hand as the Architect's direction in the recording session on 21 December 2026 ([source record](../context/architect-handover-2026-12-21-keystone-consolidated.md)) |
| 2026-12-13 | A `verified` stamp added to the frontmatter (`human:stijn-dejongh`, 2026-12-11), recording the acceptance stated under Status, so that the check that every `active` page carries `verified` passes. The acceptance time was not recorded; the stamp reads midnight UTC of the acceptance date. No decision text changed. | The Architect's instruction in the dispatching session ([recorded on the pull request](https://github.com/open-kitty/wayfinder/pull/43#issuecomment-7671475589)), 2026-12-13: "enforce verified on active pages through that follow-up PR"; [open-kitty/wayfinder#43](https://github.com/open-kitty/wayfinder/pull/43) |

## Context

Two accepted records say that a component keeps authority over its own
contracts. ADR-0001 §7 gives work in a component repository authority "Over
that component's contracts only".
[ADR-0004](./0004-core-adapts-to-the-intended-charter-and-events-contracts.md)
A5 says: "Each component keeps authority over its own contracts and
design".

[ADR-0005](./0005-problem-space-direction-and-authority-over-meanings.md),
Decision 2, says that authoritative meanings and contracts are established
"according to domain responsibility, rather than existing repository
boundaries or implementation ownership", and that "ownership of an event
envelope or delivery mechanism does not establish ownership of the domain
meaning conveyed by an event".

Read without a distinction, the two conflict: a component that holds a
contract could claim the meaning the contract carries. A review of the
reconciled reference found the conflict, and the reference recorded it as
an open matter. The Architect's disposition resolves it.

Two neighbouring matters were open with it. Earlier solution-space
descriptions, confirmed between 29 November and 1 December 2026, made
event-mediated execution part of the architecture. And the direction of
1 December 2026 that "The Charter service is authoritative" for what is in
force could be read as moving authority today, while an existing Core
ledger still holds it in operation.

## Decision

The words in quotation marks are the Architect's, from section 3 of the
disposition.

### 1. A component owns its technical contract; a domain responsibility owns the meaning

"A component owns its technical contract. A domain responsibility owns the
semantic meaning that the contract expresses."

"Component autonomy remains desirable."

"A component may determine its internal design, technical interfaces,
transport mechanisms and implementation-specific guarantees within the
applicable architectural constraints."

"It may not independently redefine shared domain semantics merely because
it implements, stores or communicates information concerning those
semantics."

"For example, Kitty Events may own its event envelope, transport interface
and delivery guarantees. It does not thereby acquire authority to redefine
the meaning of Work Package acceptance."

"Equally, Wayfinder should not prescribe Kitty Events' internal
implementation where the relevant architectural guarantees and
collaboration contracts are satisfied."

### 2. Event mediation is a candidate realisation

"The earlier commitment to event-mediated execution is not to remain an
unconditional architectural requirement. Event mediation remains a
candidate realisation."

### 3. Intended authority is not operational authority

"Distinguish intended architectural authority from current operational
authority."

"An architectural decision concerning the intended authority of the Charter
service does not itself transfer operational authority from an existing
Core ledger."

"The current authority remains in effect until an authorised transition
establishes its successor and preserves the applicable guarantees."

"Do not interpret architectural reconciliation as authorisation to perform
that transition."

### 4. How the accepted records read with this direction

No accepted record's text changes. Each keeps its provenance. The table
says how each provision is read, and names what no longer holds.

| Record and provision | Reading | Standing |
|---|---|---|
| ADR-0001 §7: work in a component repository confers authority "Over that component's contracts only" | The component's technical contracts and its design: interfaces, transport, internal design, implementation-specific guarantees. | Stands. |
| ADR-0004 A5: "Each component keeps authority over its own contracts and design" | The same: technical contracts and design. | Stands. |
| Either provision, read as giving a component authority over shared domain semantics because it implements, stores or communicates them | No such authority follows. | **Superseded** as a reading. Neither record states it; it is named here because it could be inferred. |
| ADR-0005, Decision 2: authority over meanings and contracts follows domain responsibility | Meanings and semantic collaboration contracts follow domain responsibility. Technical interface and transport contracts are the component's, within the applicable architectural constraints. | Stands, read with section 1. |
| ADR-0004, Part A: Core adapts to the intended Charter and Events contracts | The Charter obligation stands as written. The Events obligation is qualified by ADR-0005: Core is not required to conform to an intended Events contract that has not been sufficiently described. | Stands as qualified. |
| ADR-0004, Part B: the intended, governed contract takes precedence over incidental implementation constraints | Unchanged. It is not a licence for Wayfinder to prescribe a component's internal implementation where the guarantees and collaboration contracts are satisfied. | Stands. |
| "The Charter service is authoritative" ([direction of 1 December 2026](../context/architect-direction-2026-12-01-wayfinder-and-charter.md); stated on the [Charter domain page](../architecture/domain/charter-domain.md) and the [worklist](../plans/open-decisions.md#settled-earlier)) | Intended architectural authority. It transfers no operational authority. The current authority remains until an authorised transition establishes its successor and preserves the applicable guarantees. | Stands as intended authority. |
| The confirmations of 29 November to 1 December 2026 that execution is mediated through events ([founding solution architecture](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/README.md)) | Historical. Event mediation is described as a [candidate realisation](../architecture/candidate-realisations.md). | **Superseded** as an unconditional architectural requirement, by section 2 and by ADR-0005, Decision 1. |

**Superseded obligations, named.** Two, and only these: any obligation on a
realisation to mediate execution through events because the architecture
requires it; and any claim by a component to settle shared domain semantics
by owning the contract that carries them. Nothing else in ADR-0001,
ADR-0003, ADR-0004 or ADR-0005 is superseded by this record.

### 5. Records held by component repositories

Component repositories hold accepted records of their own on these
subjects. They are those repositories' records, made under their own
governance. Wayfinder does not rewrite them, and this record does not
change them. They are cited here as **evidence**, at the revisions
examined by Operation Hidden Treasure, never as intended architecture.

| Subject | Evidence | How this direction bears on it |
|---|---|---|
| Event-native execution and a canonical event writer | Core `open-kitty/spec-kitty` at `b7b31eceeb1a84342a4707726191bd95f5b69356`: `docs/adr/4.x/2026-10-14-1-event-native-core-one-canonical-event-writer.md`, `docs/adr/4.x/2026-10-22-1-the-java-write-service-is-the-canonical-event-writer.md`, `docs/adr/4.x/2026-10-13-2-the-event-ledger-is-the-publication-seam-default-on-with-local-retention.md`. Kitty Events `open-kitty/spec-kitty-events` at `86df42496c945afbc9cf9c55063edcb431db72ed`: `docs/adr/0001-cloudevents-envelope.md`. | A component's choice of mechanism and of technical contract, which is its own to make. Under this direction it is one candidate realisation; the architecture does not require it of every arrangement. |
| Authority for activation staying with an existing ledger until a cutover | Core at the same revision: `docs/adr/4.x/2026-10-16-1-extract-charter-offering-first-activation-rework-post-ga.md`, the amendment of 2026-10-20. | A description of current operational authority. It stands until an authorised transition. The intended authority of the Charter service does not contradict it. |

The records were located at those paths at those revisions. Their contents
were sampled by the review of the reconciled reference, not read in full
for this record.

## Consequences

### Positive

- The two rules that looked contradictory now divide the ground: meaning to
  the domain responsibility, technical contract to the component.
- A component keeps real autonomy, and it is stated: internal design,
  interfaces, transport and implementation-specific guarantees.
- Intended authority and operational authority are no longer confused. A
  decision about where authority is meant to sit moves nothing by itself.
- Event mediation can be used where it fits without being owed everywhere.

### Negative

- For each shared meaning, someone must still say which domain
  responsibility holds it and which copy is the record. This record gives
  the rule, not the allocation.
- A component's records that commit to event mediation now describe a
  candidate, which their own text does not say.

### Risks

- "Shared domain semantics" has no listed extent. Whether a given meaning is
  shared will be argued case by case until the meanings are allocated.
- "Within the applicable architectural constraints" could be stretched to
  prescribe a component's implementation. Section 1 guards against it in
  words only.
- An intended authority with no authorised transition can stay intended
  indefinitely.

## Not decided here

- Which domain responsibility holds each shared meaning, and which
  repository, package or service holds each contract
  ([left to solution design](../plans/open-decisions.md#left-to-solution-design)).
- The transition of operational authority to the Charter service: whether,
  when and by what authorisation
  ([the contracts Core adapts to](../plans/open-decisions.md#the-contracts-core-adapts-to)).
- What makes a contract "sufficiently described".
- Acceptance of this record.

## Alternatives considered

### Option A: Leave the conflict on the worklist

Not chosen. The disposition asks that material contradictions in accepted
decision records be addressed before the reconciliation lands.

### Option B: Notes on the accepted records only, with no new record

Not chosen as the only step. Pointer notes are added to ADR-0001 and
ADR-0004, but a note cannot carry a reconciliation table or name what is
superseded, and accepted records are not edited to say new things.

### Option C: Supersede ADR-0001 §7 and ADR-0004 A5

Not chosen. Both provisions stand under the distinction. Superseding them
would remove component autonomy that the Architect says "remains
desirable".

## References

- [Architectural disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md), section 3.
- [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md), §2 and §7.
- [ADR-0004](./0004-core-adapts-to-the-intended-charter-and-events-contracts.md), Part A (A5) and Part B.
- [ADR-0005](./0005-problem-space-direction-and-authority-over-meanings.md), Decisions 1 and 2.
- [Logical architecture](../architecture/logical-architecture.md), authority over meanings and contracts.
- [Candidate realisations](../architecture/candidate-realisations.md).
