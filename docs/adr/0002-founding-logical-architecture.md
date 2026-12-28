---
title: "ADR-0002: Founding logical architecture"
description: "Withdrawn in favour of ADR-0005. It proposed the founding sources as baseline, seven logical responsibilities and a generic Mission Engine; never accepted."
doc_status: superseded
updated: 2026-12-11T00:00:00Z
type: ADR
kind: ADR
tags: [baseline, mission-engine, responsibilities, proposal, withdrawn]
related:
  - architecture/logical-architecture
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - context/architect-response-2026-11-29-strategic-design
---

# ADR-0002: Founding logical architecture

## Status

Withdrawn on 2026-12-11 in favour of
[ADR-0005](./0005-problem-space-direction-and-authority-over-meanings.md).
This record was proposed on 2026-11-29 and was never accepted. The Architect
instructed its withdrawal on 11 December 2026, in answer to Operation Clear
Deck's referral.

Why: the Architect's
[disposition of 11 December 2026](../context/architect-disposition-2026-12-11-hidden-treasure.md)
gives the problem-space direction precedence over incompatible earlier
solution-space assumptions. Points 2, 3 and 5 below (a generic state-machine
interpreter, event-mediated execution, authoritative progression in the
event model) are no longer foundations; they are candidate realisations.
ADR-0005 records the direction that replaces this proposal.

The text below is kept as it was proposed. It is a historical record and
carries no authority. Two link targets on the open-decisions page (D-04,
D-06) were repointed when that page was reorganised; nothing else changed.

## Context

Spec Kitty is to be a domain-agnostic system for coordinating and executing work.
Software development is one application. The owner has selected the description
in the [inception dossier](../context/inception-dossier.md) as Wayfinder's
founding baseline, while detailed designs remain subject to explicit approval
(dossier, "Purpose and status"). "The founding direction" below means the four
[founding source records](../context/founding-sources.md) and nothing else.

The existing implementation was studied by an architecture-recovery
investigation, which is reference evidence. The
[inception brief](../context/inception-brief.md#source-authority) rules that the
intended architecture is not assembled from historical code, tests, ADRs, tracker
issues or remediation proposals.

## Decision (proposed)

1. **Seven logical responsibilities**: Mission Engine, Charter, Events, Workspace
   Infrastructure, Harness Adaptation, Execution Providers and Presentation, as
   described in [logical architecture](../architecture/logical-architecture.md).
   They are logical boundaries, not packages, repositories or deployment units.
   **The seven logical responsibilities do not automatically correspond to
   seven bounded contexts.** Bounded contexts are a separate architectural
   view, and the two are not interchangeable (the Architect's rulings C-13 and
   C-07, [response](../context/architect-response-2026-11-29-strategic-design.md)
   section 3). They "remain the candidate architectural baseline. Their
   preservation does not require prematurely fixing their semantic boundaries"
   (response, section 5).
2. **A generic Mission Engine** that interprets configuration-defined state
   machines and knows no domain phases, state names or fixed hierarchy. Charter
   determines the applicable definition.
3. **Event-mediated execution**: requests and correlated outcomes are recorded or
   communicated through Events; outcomes are evidence. No broker, queue, daemon
   or scheduler is implied.
4. **Recursive composition**: a work package may delegate fulfilment to a child
   Mission, with no special entity per organisational level.
5. **Authoritative progression in the event model**; every other view is
   derived.
6. **Git as reference workspace provider**, not an intrinsic domain requirement.

The candidate [invariants](../architecture/invariants.md) restate these as
properties; they are ratified separately
([D-04](../plans/open-decisions.md#which-existing-guarantees-are-supported)).

## Consequences

### Positive

- New domains and lifecycles become configuration work, not engine work.
- Presentation surfaces and workspace providers can vary without a new domain
  model.
- Assurance can be expressed against responsibilities rather than mechanisms.

### Negative

- The engine needs a semantic floor that is general and still sufficient; it is
  not yet defined ([D-06](../plans/open-decisions.md#left-to-solution-design)).
- Existing domain-specific behaviour must be re-expressed as configuration.

### Risks

- The existing implementation differs substantially from this baseline, as the
  historical evidence records
  ([historical implementation evidence](../architecture/observed-implementation.md));
  the distance must be made explicit, not reconciled silently.
- Generality may cost operator experience if Presentation does not supply
  domain terminology well (QA-11).

## Alternatives considered

### Derive the baseline from the existing implementation

Not proposed: the inception brief rules that intended architecture is not
assembled from historical implementation, and the evidence shows several
competing mechanisms per concern
([historical implementation evidence](../architecture/observed-implementation.md); investigation
`21-consolidated-writeup.md` §2.2 and §2.4).

### A software-development engine with domain plug-ins

Not proposed: it makes software development the defining domain, which the
vision rejects.

## References

- Founding direction: the four
  [founding source records](../context/founding-sources.md). They are the
  repository [README](https://github.com/open-kitty/wayfinder/blob/main/README.md), the
  [inception dossier](../context/inception-dossier.md), the
  [inception brief](../context/inception-brief.md) and the
  [Architect's rulings](../context/architect-rulings-2026-11-29.md).
- Historical evidence, referenced for rationale: [historical implementation evidence](../architecture/observed-implementation.md).
- Rulings: the Architect's [response](../context/architect-response-2026-11-29-strategic-design.md) of 2026-11-29, rulings C-07 and C-13.
