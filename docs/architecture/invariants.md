---
title: Guarantees and invariants
description: The invariants INV-01 to INV-13 as they bind the logical architecture, each marked Decided or Candidate, with the four practicable guarantees that qualify them.
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Architecture
kind: Reference
tags: [invariants, guarantees, register]
related:
  - architecture/quality-attributes
  - architecture/acceptance-scenarios
  - architecture/logical-architecture
  - ref: architecture/domain/guarantees
    note: The one home of the four guarantees, the semantic invariants I-01 to I-08 and the design qualities.
  - ref: architecture/candidate-realisations
    note: The event-derived form of INV-03 and the other mechanism-bound wordings, as a candidate.
  - ref: architecture/assurance
    note: How a guarantee is traced to evidence, and authorisation integrity.
  - adr/0005-problem-space-direction-and-authority-over-meanings
sidebar:
  order: 7
---

# Guarantees and invariants

*View: logical architecture.*

An architectural invariant is a property that must hold whatever the
implementation. This page holds the thirteen invariants INV-01 to INV-13 as
they bind the logical architecture, and says how the four practicable
guarantees qualify them.

A semantic invariant, a guarantee and an existing supported guarantee are
different kinds of statement. They are defined on
[qualities, invariants and guarantees](./domain/guarantees.md#kinds-of-statement).
Nothing on this page withdraws or weakens an existing supported guarantee.

## How to read an entry

Each entry keeps its identifier; identifiers are never reused
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
Each carries one mark:

- **Decided**: stated by an accepted decision record or by the Architect's
  direction of 11 December 2026, with its source. The sources are linked
  once, under [Sources](#sources).
- **Candidate**: proposed and not decided. Several entries were confirmed by
  the Architect on 29 November or 1 December 2026 in an earlier form, worded
  on an engine or on Missions. Those confirmations keep their historical
  standing
  ([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md));
  the general wording given here is a candidate.

Several entries carry a wording restated under their old number; ADR-0005
lists which. *Upheld by* names the logical responsibilities of the
[logical architecture](./logical-architecture.md) that would carry the
invariant. It allocates nothing to a repository, package or service; that is
solution design. *Serves* names [quality attributes](./quality-attributes.md).

An invariant says what must hold, not how. None is derived from existing
tests or code; guarantees inferred from an implementation are
[evidence](./observed-implementation.md), not entries here.

## The invariants

### INV-01 Coordination holds no application-domain knowledge

**Candidate**. Confirmed on 29 November 2026 in its earlier form (other
domains *must* be expressible); not contradicted by ADR-0005.

The shared work semantics, and whatever coordinates work, contain no
knowledge of the application domain of the work: no names of kinds of work,
phases, lifecycle states or organisational levels. Such names belong to
whoever defines an arrangement or a Mission Type, and to presentation.
*Upheld by:* coordinating work. *Serves:* QA-01, QA-09.

> Note, 21 December 2026: **Decided** for Core's executor
> ([consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md), Keystone D8, confirmed first-hand): it "must not infer
> undertaking semantics from hard-coded Mission Type, step or state
> identifiers", and its future state machine has no preconfigured
> software-development methodology. For coordination generally the
> invariant stays **Candidate**. See
> [definition-driven execution](./domain/operational-coordination.md#definition-driven-execution).

### INV-02 Charter determines what applies

**Decided** in two respects (disposition, Decision 1 and section 3.2): what
applies is resolved from context, and a Mission Type is not a prerequisite.
The rest is **Candidate**, as the founding sources state it.

The expectations that apply to a piece of work are established by resolving
contextual governance. Charter determines which ways of working apply to
work in its context. Neither whoever coordinates the work nor whoever
performs it defines them for itself.

Where a Mission Type is used, the lifecycle definitions, transition
requirements, guards and assets that apply come from that Mission Type,
which Charter holds and offers. Work undertaken without a Mission Type is
legitimate, and still has applicable expectations.

**Decided**
([disposition of Operation Event Horizon](../context/architect-disposition-2026-12-17-event-horizon.md),
17 December 2026, D-1): "A Mission Type specifies or references its
applicable Work Package lifecycle definitions." *Reading:* a Mission
Type offered without them is, to that extent, not the whole definition.

This does not place every source of governance in Charter: who holds
authority is the organisation's to establish. How expectations from several
contexts combine is
[open](../plans/open-decisions.md#how-expectations-from-several-contexts-combine).
*Upheld by:* establishing what applies; coordinating work. *Serves:*
QA-02, QA-09. *Guarantee:*
[applicable expectations](./domain/guarantees.md#applicable-expectations).

> Note, 21 December 2026 ([consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md), confirmed first-hand):
> **Decided** by Keystone D8, an executable definition carries steps,
> progression, lifecycle states, transitions and terminal outcomes,
> guards, actions and completion conditions, not only the four things
> named above. **Decided** by Keystone D7: "Charter determines what
> applies" holds where a provider is established. Where none is,
> operation is "ordinary ungoverned operation" on explicitly supplied
> definitions (ADR-0007, section 2). Where an established provider is
> unavailable, that is reported and never read as absence. Automatic
> adoption of guidance "does not by itself authorise swapping a running
> undertaking's recorded executable definition" (Keystone ruling Q4). See
> [definition-driven execution](./domain/operational-coordination.md#definition-driven-execution)
> and
> [contracts and the direction of adaptation](./logical-architecture.md#contracts-and-the-direction-of-adaptation).
>
> Later the same day (**Decided**, [rulings on definition continuity](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md),
> sections 2 and 4, confirmed first-hand): running work ordinarily keeps
> the executable definition and referenced lifecycles recorded when it
> was established, and an authorised decision may move it to another
> where integrity is preserved; live applicable guidance stays distinct
> from those recorded semantics
> ([work in flight](./domain/operational-coordination.md#work-in-flight-keeps-its-recorded-definition)).
> Where what applies could be resolved only in part, that is reported,
> and nothing whose applicability is undetermined is presented as
> applicable ([incomplete resolution](./logical-architecture.md#incomplete-resolution)).
> The wording of INV-02 above is unchanged: it states what applies, and
> neither ruling changes who determines it.

### INV-03 Derived representations do not compete with authoritative information

**Decided** (disposition, Decision 2 and section 3.4; ADR-0005): derived
representations do not become competing authorities, and a current-state
representation makes no unsupported claim of continuing validity. The
earlier universal claim, that progression is authoritative in and wholly
derivable from an event record, is superseded by ADR-0005.

For each kind of operational information an arrangement keeps, it can be
told which representation is authoritative. Views, projections, readouts,
status documents and copies held by consumers are derived. They may be kept
where useful. They never become competing authorities. A current-state
representation claims nothing about continuing validity or availability
that its sources do not support.

Which representation is authoritative, whether an event record, a
current-state record or another, is a matter of realisation. Progression
derived from an authoritative event record is a **Candidate** realisation,
described on [candidate realisations](./candidate-realisations.md). In what
sense a record is authoritative is
[open](../plans/open-decisions.md#what-operational-history-is-authoritative-for).
*Upheld by:* operational record and awareness; presentation and
interaction. *Serves:* QA-05, QA-07. *Guarantee:*
[history integrity](./domain/guarantees.md#history-integrity).

### INV-04 Presentation holds no authoritative state

**Candidate** (founding sources; an instance of INV-03).

A presentation surface reads state from derived views and submits intent to
whoever is entitled to decide. It creates no competing domain model or
authoritative state store. Different surfaces share operations and
authority and do not implement competing control logic. *Upheld by:*
presentation and interaction. *Serves:* QA-07.

### INV-05 Coordination semantics do not depend on the storage arrangement

**Decided** for placement, topology and storage (disposition, Decision 4).
That Git is a tactical choice is **Candidate**: a confirmation of
29 November 2026 is reported only by the
[founding coordination-semantics page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md);
no committed source record contains it.

The shared work semantics do not change with the storage arrangement, the
physical placement of records and contributions, or the execution topology.
A guarantee that is available only through a particular arrangement is
stated for that arrangement. Git is the existing reference realisation. It
is not a domain requirement. *Upheld by:* custody of contributions and
results; coordinating work. *Serves:* QA-09.

### INV-06 Unsupported or unauthorised semantics are refused explicitly

**Candidate** (founding sources; compatible with the direction).

When a performer, a harness or a deployment cannot support what is asked,
or governance does not authorise it, the request is refused explicitly. It
is never silently weakened. A refusal is a legitimate outcome. It does not
imply that earlier effects are undone. *Upheld by:* adapting guidance to
the performer; performing work; coordinating work. *Serves:* QA-04.

### INV-07 Four separate questions about execution

**Candidate** (founding sources; compatible with the direction).

What a contract can express, what a performer supports, what a deployment
permits and what governance authorises are four questions with four
answers. None is inferred from another. *Upheld by:* establishing what
applies; adapting guidance to the performer; performing work. *Serves:*
QA-02. *Related:* I-07.

### INV-08 Delegated fulfilment uses the same work semantics at every level

**Candidate**. Confirmed in its earlier form, worded on child Missions: no
fixed hierarchy and no entity per organisational level (29 November 2026);
a child Mission's outcome is evidence, not fulfilment (1 December 2026).
The general wording below is not in a source record, except its
sentences on delegation and establishment, which were accepted in principle by the Architect on 20 December 2026 ([rulings](../context/architect-rulings-2026-12-20-outstanding-decisions.md#108--clockwork); [answer 2](../context/architect-answers-2026-12-20-clockwork.md#the-operators-message-on-the-research), relayed). Who may
establish an Undertaking for a delegated pursuit, and how far nesting is
part of the architecture, is
[left to solution design](../plans/open-decisions.md#left-to-solution-design).

A Work Package may delegate its fulfilment to a further pursuit, however
that pursuit is coordinated. The same work semantics apply at every level.
Delegating a Work Package's fulfilment does not by itself establish a
further Undertaking; one that is separately established has its own
identity, Objective and applicable authority. Nothing requires a
delegated pursuit to be an Undertaking, or nesting to occur.
There is no special entity, nesting depth or taxonomy for an organisational
level. The outcome of the delegated pursuit is evidence for the delegating
Work Package. It does not by itself establish its fulfilment. *Upheld by:*
coordinating work. *Serves:* QA-08. *Related:* I-01.

### INV-09 Outcomes are evidence, not authority

**Candidate**, confirmed on 29 November 2026 in its earlier form. Its last
sentence is **Decided** (disposition, section 3.3).

The reported outcome of an Execution attempt, attributed to its origin, is
evidence for whoever is entitled to judge completion, acceptance or
progression. It does not by itself advance the standing of the work. An
actor label supplied by the caller does not establish who decided. *Upheld
by:* coordinating work; performing work. *Serves:* QA-05. *Related:* I-02.

### INV-10 Wayfinder is design-time only

**Candidate** (founding sources).

No component needs Wayfinder at build time or run time, or as a code
dependency. *Upheld by:* every component. *Serves:* QA-03.

### INV-11 Authority over a meaning follows domain responsibility

**Decided** (disposition, Decision 2; ADR-0005) that authority over a
meaning or contract follows domain responsibility and not repository
boundaries or implementation ownership. The earlier wording, "Components
own their contracts", is read with ADR-0005. **Decided**
([disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
section 3; [ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)):
"A component owns its technical contract. A domain responsibility owns the
semantic meaning that the contract expresses." Each component keeping
authority over its own contracts and design (ADR-0001, section 7;
ADR-0004) stands, read as its technical contracts and design.

The meaning of a concept, and the guarantees intended for it, are
established where the domain responsibility lies. A component is
authoritative for the technical interface and transport contracts it
publishes and for its internal design. **Candidate:** the meanings are
stated in Wayfinder (*since 21 December 2026* **Decided**: "Wayfinder
describes intended domain semantics and collaboration contracts",
Keystone D1, [consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md)). Owning an
envelope, a schema or a delivery mechanism does not confer authority over
the meaning carried. Wayfinder holds no technical contract. The kinds are
set out under
[authority over meanings and contracts](./logical-architecture.md#authority-over-meanings-and-contracts).
*Upheld by:* every component; Wayfinder. *Serves:* QA-01, QA-03.

### INV-12 Human in Charge is authority, not a mandatory step

**Decided** as a distinction (direction of 1 December 2026: human
authority is apart from authorisation integrity). The principle's wording
is the [founding principle's](../context/principles.md) and is
**Candidate**.

Humans retain authority over objectives, delegation, governance and
architectural decisions. Human participation in every operation is not
mandatory: explicit human authority is distinct from manual approval at
every step. This says where authority sits. It does not say that an
approval is informed, nor what it permits; that is
[authorisation integrity](./assurance.md#human-authority-and-authorisation-integrity). *Upheld by:* establishing who may decide; coordinating work.
*Serves:* QA-11.

### INV-13 Distribution confers no authority

**Decided**
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md),
section 3).

Distributing an expectation to a component, merging a pull request, closing
an issue or applying a label does not make architectural knowledge
approved. Only the explicit approval act does. *Upheld by:* Wayfinder.

## Candidates without a number

- **Authorisation integrity** (**Candidate**; the Architect recommends
  keeping it apart from INV-12). An authorisation permits what was presented
  to the person and understood, and nothing wider. A tentative or accidental
  response authorises nothing. Its wording and number are
  [not settled](../plans/open-decisions.md#what-an-assurance-claim-establishes).
- **Invalidated attestations** (**Candidate**). Invalidating an attestation
  revokes its authority. It does not erase the record that it was made and
  later invalidated.

## The four practicable guarantees

**Decided** as direction (disposition, section 3.2). History integrity,
continued availability, applicable expectations and protection against
silent overwrite are stated once, with their conditions, limits and
candidate responsible parties, on
[the four guarantees](./domain/guarantees.md#the-four-guarantees). They
qualify INV-03, INV-05, INV-02 with INV-07, and INV-05 with INV-06. The
semantic invariants I-01 to I-08 have their one home
[there too](./domain/guarantees.md#semantic-invariants-i-01-to-i-08).

## Sources

- [Architectural disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decisions 1 to 4 and sections 3.2 to 3.4.
- [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md),
  which records those decisions and lists their effect on earlier wordings.
- [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md):
  INV-13 and stable identifiers.
- [Untangled Kitty acceptance material](../context/untangled-kitty-acceptance-material-2026-12-11.md):
  I-01 to I-08.
- [Founding sources](../context/founding-sources.md) and the
  [vision](../context/vision.md), which records the answer that other
  domains must be expressible.
- The Architect's directions of 1 December 2026 on
  [final wording](../context/architect-direction-2026-12-01-final-wording.md)
  (a delegated outcome is evidence) and on
  [principle, views and authorisation](../context/architect-direction-2026-12-01-principle-views-authorisation.md)
  (INV-12 and authorisation integrity).
- How this page was reconciled:
  [Operation Clear Deck](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md).
  The page as it stood before, as written:
  [historical record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/invariants.md).
