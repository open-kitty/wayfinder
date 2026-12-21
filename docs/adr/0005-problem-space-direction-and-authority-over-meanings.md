---
title: "ADR-0005: Problem-space direction and authority over meanings"
description: "Accepted: the four decisions of 2026-12-11 on direction, authority over meanings, work semantics and placement roles; qualifies ADR-0004 Part A for Events."
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-11T00:00:00Z
type: ADR
kind: ADR
tags: [direction, authority, contracts, work-semantics, placement]
related:
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: The source of the four decisions and of the supplementary direction, verbatim.
  - context/architect-direction-2026-12-11-clear-deck
  - context/architect-disposition-2026-12-11-clear-deck
  - adr/0006-component-contracts-and-semantic-authority
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0002-founding-logical-architecture
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - architecture/logical-architecture
  - architecture/invariants
  - plans/open-decisions
---

# ADR-0005: Problem-space direction and authority over meanings

## Status

Accepted on 2026-12-11 by the Architect, `@stijn-dejongh` (`human:stijn-dejongh`),
holder of the role per [`.github/CODEOWNERS`](https://github.com/open-kitty/wayfinder/blob/main/.github/CODEOWNERS). The
four decisions this record carries were approved by the Architect in the
[disposition of 11 December 2026](../context/architect-disposition-2026-12-11-hidden-treasure.md),
which closes: "The four decisions and supplementary directions above are
approved."

The acceptance marker was entered by the coordinating agent session of
Operation Clear Deck, on the Architect's instruction. The session asked how
the record's status should be handled; the Architect answered "Record as
Accepted (Recommended)", the option described as "ADR-0005 is marked
Accepted, citing your disposition and this instruction. ADR-0002 (still
only Proposed) is withdrawn in its favour. ADR-0004 gets a dated pointer
note saying Part A is qualified by ADR-0005; its text is otherwise
untouched."
([answers of 11 December 2026](../context/architect-answers-2026-12-11-clear-deck.md),
answer 1). [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md)
§2 provides for confirmation in the pull request that introduces the
record. The Architect confirmed the record in the
[disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md)
of 11 December 2026, section 2.1, in these words: "ADR-0005 is confirmed."
The disposition asks that the confirmation be recorded against pull request
[open-kitty/wayfinder#28](https://github.com/open-kitty/wayfinder/pull/28),
which introduces this record.

In a separate answer of the same day (answer 2) the Architect ruled that
the qualification of
[ADR-0004](./0004-core-adapts-to-the-intended-charter-and-events-contracts.md)
is for "Events only". [ADR-0002](./0002-founding-logical-architecture.md)
is withdrawn in favour of this record, as answer 1 states.

> Note, 21 December 2026: Decision 1's "state machines are candidate
> mechanisms" is read with Keystone disposition D8
> ([source record](../context/architect-handover-2026-12-21-keystone-consolidated.md)), as the Architect directed: for Core's executor,
> a non-preconfigured, definition-driven state machine is the direction;
> elsewhere operational coordination stays mechanism-neutral, and an
> arrangement such as a Governed Operation may run with no definition.
> See [definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution).
> This note is a pointer added on the Architect's instruction; the
> record's text is unchanged.

**Editorial corrections.** Recorded as the Architect's
[rulings](../context/architect-rulings-2026-11-29.md) of 2026-11-29,
section 1, require. No decision text changed.

| Date | Correction | Where |
|---|---|---|
| 2026-12-21 | A pointer note added to Status: Decision 1's state machines are read with Keystone disposition D8 for Core's executor. No decision text changed. | On the Architect's instruction given first-hand to the reconciliation session on 21 December 2026 ([answers](../context/architect-answers-2026-12-21-keystone-reconciliation.md), answer 2) |
| 2026-12-13 | A `verified` stamp added to the frontmatter (`human:stijn-dejongh`, 2026-12-11), recording the acceptance stated under Status, so that the check that every `active` page carries `verified` passes. The acceptance time was not recorded; the stamp reads midnight UTC of the acceptance date. No decision text changed. | The Architect's instruction in the dispatching session ([recorded on the pull request](https://github.com/open-kitty/wayfinder/pull/43#issuecomment-7671475589)), 2026-12-13: "enforce verified on active pages through that follow-up PR"; [open-kitty/wayfinder#43](https://github.com/open-kitty/wayfinder/pull/43) |

## Context

Until this record, no accepted decision said anything about the problem
domain. The reference held two layers that judged the same features
differently. The solution-space pages of 29 November to 1 December 2026
treated a generic lifecycle interpreter, event-mediated execution and
event-derived progression as foundations of every piece of work. The
problem-space direction of 7 to 11 December treated them as possible
mechanisms and put the Undertaking, its responsibilities and its guarantees
first.

Accepted ADR-0004 directs Core to adapt to "the intended Charter and Events
contracts", while the intended Events contract has not been described.
Several meanings (work progression, event ordering, Mission Types,
governance artefacts) were held in more than one place, with authority
following whichever repository held a copy.

The Architect's disposition of Operation Hidden Treasure resolves these. Its
section 2 approves four decisions. This record is their durable form; the
disposition remains their source and holds their full text.

## Decision

Quoted text is from the disposition, which holds the decisions in full.

### 1. Precedence of architectural direction

"The current problem-space architectural direction takes precedence over
incompatible historical solution-space assumptions."

"The direction established through Operation Untangled Kitty is the basis
for subsequent architectural reconciliation, subject to the substantiated
corrections and omissions identified through Hidden Treasure."

In particular:

- "Undertakings are independent of their coordination arrangements."
- "Mission-based coordination and direct governed invocation are legitimate,
  non-exhaustive arrangements."
- "Mission Types are reusable coordination recipes, not prerequisites for
  undertaking work."
- "State machines are candidate mechanisms for operational coordination, not
  universal architectural foundations."
- "Event-mediated execution is a candidate interaction mechanism, not a
  mandatory characteristic of collaboration."
- "Domain responsibilities and semantic collaboration contracts precede
  decisions about their technical realisation."

"Reassess earlier solution-space descriptions, including the Mission
Engine, Mission Coordination canvas, applicable invariants and ADR-0004."

"Retain earlier decisions where they remain applicable. Explicitly revise or
supersede those that do not." "Historical provenance must be preserved, but
historical decisions must not retain normative authority merely because they
remain documented."

### 2. Authority over architectural meanings and contracts

"Establish authoritative meanings and contracts according to domain
responsibility, rather than existing repository boundaries or implementation
ownership."

Six things are told apart: architectural meaning and intended guarantees;
semantic collaboration contracts; technical interface and transport
contracts; authoritative operational information; derived representations
and projections; and the implementations that realise a capability.

"For example, ownership of an event envelope or delivery mechanism does not
establish ownership of the domain meaning conveyed by an event."

"Reconcile duplicated definitions concerning work progression, event
ordering, Mission Types and governance artefacts accordingly." "Identify
the appropriate authority for each meaning. Consumers may maintain derived
representations where useful, provided these do not become competing
semantic authorities."

"The concrete repository, package or service responsible for each contract
remains a solution-design decision where not already established."

"Do not require Core to conform to an intended Events contract that has not
been sufficiently described."

### 3. Shared work semantics

"Establish shared work semantics across direct governed invocation and more
elaborate coordination arrangements." Approved "with refinement": "The
investigation's proposed minimum — identity, actor, start, ending with
outcome and governance context — is useful as a starting point for
execution traceability. It must not conflate intended work with its
execution." Three things are kept apart.

- **Work Package.** "A coherent unit of intended work", with enough
  information about its intent, expected outcome, inputs, constraints and
  applicable expectations. It may exist before allocation or commencement,
  and may survive interruption, reassignment and further attempts.
- **Execution attempt.** "An occurrence of performing that work", with
  enough information to establish the actors, the operational and
  governance context, progression, outcome and evidence.
- **Contribution and disposition.** "The results of performing work,
  together with any applicable assessment, acceptance, incorporation,
  publication or preservation decisions."

The arrangements share these semantics "without requiring identical
administrative procedures, records or lifecycle machinery". A simple
invocation may hold the information in one lightweight record. "Progressive
formalisation must remain possible without unnecessarily restarting the
undertaking or duplicating its history." "Do not prescribe universal
allocation cardinalities, mandatory review stages or compulsory artefacts
where the context does not require them."

### 4. Placement of coordination records

"Logical destination roles remain independent of physical placement,
execution topology and storage mechanism."

Three roles are distinguished: the **Target destination**, "where
incorporated work belongs"; the **Contribution destination**, "where
allocated work is performed or recorded"; and the **Coordination
destination**, "where coordination information is maintained". They need
not be separate repositories, branches, workspaces or storage systems.

Co-located and separated arrangements are both supported. "Neither
arrangement establishes universal atomicity." Partial success must be
intelligible and recoverable within the supported operational context:
accomplished effects are told apart from outstanding obligations, and
recovery does not silently duplicate, overwrite or reverse independent
work. "The default placement arrangement is a separate product decision."
"No automated relocation mechanism, speculative migration lifecycle or
universal historical-location search is implied by this direction."

### 5. Effect on earlier records

| Record | Effect |
|---|---|
| [ADR-0002](./0002-founding-logical-architecture.md) (Proposed, never accepted) | **Withdrawn** in favour of this record. Its text is kept as proposed. |
| [ADR-0004](./0004-core-adapts-to-the-intended-charter-and-events-contracts.md), Part B (the direction of adaptation as a principle) | **Stands.** |
| ADR-0004, Part A | **Qualified for Events only.** Core is not required to conform to an intended Events contract that has not been sufficiently described (decision 2). The obligation to adapt to the intended Charter contract stands as written. The rest of Part A stands. |
| The solution-space confirmations of 29 November to 1 December 2026: the lifecycle interpreter, event-mediated execution and event-derived progression as universal foundations | **Keep their historical standing.** They are current only as candidate realisations, where compatible with decision 1. |
| [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md), [ADR-0003](./0003-wayfinder-scope-authority-and-views.md) | **Unaffected.** |

ADR-0004 stays Accepted and its text is unchanged. A dated pointer to this
record is added to its Status, on the Architect's instruction.

Two entries of the invariant register now carry a restated wording under
their old number
([guarantees and invariants](../architecture/invariants.md)). INV-03 read
"Progression is authoritative in the event model"; it now says that derived
representations do not compete with authoritative information. INV-11 read
"Components own their contracts"; it now says that authority over a meaning
follows domain responsibility, which is nearly the opposite of its former
text. How decision 2 sits with each component keeping authority over its
own contracts and design (ADR-0001 §7; ADR-0004, A5) is not decided here
and is on the
[worklist](../plans/open-decisions.md#the-contracts-core-adapts-to).

### 6. Supplementary direction

Sections 3.1 to 3.4 of the disposition (custody, preservation and recovery;
practicable guarantees; decision authority and assurance; historical
evidence and current applicability) are direction, not decisions of this
record. They are read in the disposition and applied in the reference; the
four practicable guarantees are on
[qualities, invariants and guarantees](../architecture/domain/guarantees.md#the-four-guarantees).

## Consequences

### Positive

- One accepted record states the direction the reference describes. A
  reader no longer weighs a source record against an earlier page.
- Work that needs little coordination does not pay for lifecycle
  definition, event mediation or separate storage.
- A meaning held in several places has one authority, found by asking whose
  responsibility it is, not which repository holds a copy.
- Adapting to the Events contract has a precondition that can be checked:
  the contract has been described.

### Negative

- The uniform account of the earlier design (every request through one
  record, all state derived from it, recovery by replay) is no longer an
  assumption. Each guarantee has to be stated with its conditions and
  limits.
- Direct governed invocation and Mission-based coordination must be shown
  to mean the same where they overlap, and semantic collaboration contracts
  have to be written, the Events contract among them. That work is still to
  do.

### Risks

- "Candidate" could be read as "rejected". It is not: the lifecycle
  interpreter and event-mediated execution remain available where they fit.
- "Not sufficiently described" could become a standing reason not to adapt.
  The remedy is to describe the contract.
- The Events qualification could be stretched to Charter. It does not reach
  Charter.
- Where a domain responsibility is still open, authority over the meaning
  is open with it.

## Not decided here

- **The default placement arrangement.** "The default placement arrangement
  is a separate product decision"
  ([worklist](../plans/open-decisions.md#the-default-placement-of-coordination-records)).
- **Who holds each contract.** "The concrete repository, package or service
  responsible for each contract remains a solution-design decision where not
  already established." What remains open about the contracts Core adapts
  to is on the
  [worklist](../plans/open-decisions.md#the-contracts-core-adapts-to).
- **Who provides each guarantee**, under which conditions and with which
  limits
  ([worklist](../plans/open-decisions.md#which-existing-guarantees-are-supported)).
- **Everything else on the [worklist](../plans/open-decisions.md).** The
  disposition leaves detailed solution-design decisions open "where not
  explicitly resolved". It authorises no production implementation, release
  change, withdrawal of a supported guarantee or wholesale replacement of an
  existing component, and neither does this record.

## Alternatives considered

- **Revise ADR-0002 in place.** Not chosen. Three of its six points are no
  longer foundations. Revised, it would be a different decision under the
  same number, and earlier citations of it would change meaning.
- **Leave the decisions in the source record only.** Not chosen. Accepted
  ADR-0004 would stand unqualified among the decision records while the
  reference said otherwise.
- **One record for each decision.** Not chosen. The four decisions were one
  act of the Architect, and their effect on earlier records reads best in
  one place.

## References

- The Architect's
  [disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md)
  of 2026-12-11: section 2, Decisions 1 to 4; section 3; section 7.
- The Architect's
  [commission for Operation Clear Deck](../context/architect-direction-2026-12-11-clear-deck.md).
- [ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2
  (approval) and §4 (withdrawal);
  [ADR-0002](./0002-founding-logical-architecture.md), withdrawn;
  [ADR-0004](./0004-core-adapts-to-the-intended-charter-and-events-contracts.md),
  Parts A and B.
- [Logical architecture](../architecture/logical-architecture.md) and the
  [glossary](../context/glossary.md), for the terms used here.
