---
title: Operation Clear Deck
description: The architectural reference is reconciled into one current account; ADR-0005 is recorded as accepted; one worklist replaces three registers; retired pages move to research.
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [clear-deck, reconciliation, adr-0005, worklist]
related:
  - context/architect-direction-2026-12-11-clear-deck
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/architect-answers-2026-12-11-clear-deck
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - architecture
  - plans/open-decisions
---

# 2026-12-11 — Operation Clear Deck

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing beyond what the Architect instructed for ADR-0005. Every
> architecture page touched is a draft. **Addresses change**: pages were
> retired and anchors renamed.

The Architect's
[commission of 11 December 2026](../context/architect-direction-2026-12-11-clear-deck.md)
asks for the Wayfinder reference to be reconciled into one concise and
coherent account of the intended architecture, applying the
[disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md).
It authorises rewriting, consolidating, relocating and retiring pages. It
authorises no implementation change and no ratification of open decisions.
The work started from revision `173498b`. The debrief is in the
[undertaking record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md).

## What was added

- **Three source records** under context, unchanged: the commission, the
  disposition, and the
  [Architect's four answers](../context/architect-answers-2026-12-11-clear-deck.md)
  to the undertaking's referral.
- **[ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)**,
  recorded as accepted on the Architect's instruction. It carries the four
  decisions of the disposition.
- **[Qualities, invariants and guarantees](../architecture/domain/guarantees.md)**:
  the one home of D-01 to D-27, I-01 to I-08 and the four guarantees with
  their conditions and limits.
- **[Candidate realisation](../architecture/candidate-realisations.md)**:
  the lifecycle interpreter, event-mediated execution and event-derived
  progression, as one candidate design.
- **The undertaking record** under research: the debrief, the triage of
  every register entry, and the glossary as it stood.

## What was changed

- **Decision records.** ADR-0002, proposed and never accepted, is
  withdrawn in favour of ADR-0005. ADR-0004 has a dated pointer saying
  Part A is qualified for the Events contract only; its text is unchanged.
  Links in ADR-0001, ADR-0003 and ADR-0004 were repointed.
- **Every architecture page was rewritten** to describe the architecture,
  with a Sources section in place of running provenance. Three marks show
  standing: Decided, Candidate, and open matters linked to the worklist.
- **The domain pages** now state the Undertaking, coordination
  arrangements, the three-part work semantics, authority, contextual
  governance, history, placement and custody as current direction.
  Custody is seated in work context as a candidate.
- **The [logical architecture](../architecture/logical-architecture.md)**
  names ten responsibilities derived from the capability view.
- **[Invariants](../architecture/invariants.md).** INV-01, INV-02, INV-03,
  INV-08 and INV-11 are restated; each says which wording it replaces.
- **The [capability view](../architecture/domain/capabilities-and-realisations.md)**
  has rows to UCap-27 and sorts existing realisations into five readings.
  The
  [collaboration catalogue](../architecture/domain/collaboration-catalogue.md)
  has ten principal interactions, each with its semantic contract.
- **[Representative scenarios](../architecture/domain/scenarios.md)**: ten
  scenarios and the index of journeys UJ-01 to UJ-17.
- **[Open decisions](../plans/open-decisions.md)** is the one worklist:
  four decisions before solution design (since ruled on, see below), eight
  that can wait, and a list left to design. It replaces the UK, DA and D registers.
- **The [glossary](../context/glossary.md)** was rewritten to the current
  terms.
- **The handbook** gained the
  [bounded context canvas template](../handbook/bounded-context-canvas-template.md)
  and, on [failure patterns](../handbook/failure-patterns.md#erosion-while-structure-changes),
  the erosion patterns and guardrail ideas that stood on the assurance
  page, and a page on
  [delegating to specialists](../handbook/delegating-to-specialists.md),
  guidance that stood on the Work Packages page.
- **The vision's three clauses** are read in mechanism-neutral terms, and
  the roadmap and strategic direction carry the Events-only qualification
  of ADR-0004. Five plan pages from earlier design sessions carry a note
  saying what they are.
- Links in earlier changelog entries and handbook pages were repointed.

## What was retired

Kept as written in the research collection, and no longer part of the
current reference:

- to [`research/untangled-kitty`](https://github.com/open-kitty/wayfinder/tree/main/docs/research/untangled-kitty):
  the Untangled Kitty reconciliation, its critical review, the capability
  and collaboration views, and the coordination scenarios;
- to [`research/cartography`](https://github.com/open-kitty/wayfinder/tree/main/docs/research/cartography):
  the domain questions, interaction semantics, Charter collaboration,
  Charter scenarios, behavioural influence, Chain of Accountability,
  perspectives, the earlier reconciliation and generic capabilities;
- to [`research/founding-solution-architecture`](https://github.com/open-kitty/wayfinder/tree/main/docs/research/founding-solution-architecture):
  coordination semantics, the bounded contexts hub and the Mission
  Coordination canvas, domain decomposition, domain language, the
  domain-to-responsibility mapping and the Charter overview.

Copies as at `173498b` of the logical architecture, invariants, assurance,
the capability page and the glossary are kept beside them.

## What was not changed

- Nothing in any other repository. No implementation, remediation or
  release change.
- ADR-0001 and ADR-0003, apart from link repair. The text of ADR-0004.
- The source records, apart from link targets.
- The acceptance material: the desiderata, invariants, journeys and their
  85 criteria keep the standing the Architect gave them.
- No open decision was ratified. The
  [question triage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/question-triage.md)
  shows where each earlier question went.

## After the Architect's disposition

The Architect's [disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md) was applied
before landing.

- The disposition is kept as a source record.
- ADR-0005's Status records the Architect's confirmation.
- [ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)
  is accepted on the Architect's instruction: a component owns its technical contract, a domain
  responsibility owns the meaning it expresses. It reconciles ADR-0001,
  ADR-0004 and ADR-0005 and names the superseded obligations. ADR-0001
  and ADR-0004 gain pointer notes; their text is unchanged.
- The reference marks as Decided what sections 2.2 to 2.6, 3 and 4
  settle: accountability and acceptance, the custody seat, established
  dependencies, where combining expectations belongs, the ten candidate
  responsibilities, and existing guarantees. Continued availability is
  now stated at one strength on every page.
- The [worklist](../plans/open-decisions.md) carries each ruling with the
  narrower question it leaves for solution design.

Solution architecture is not part of this change; it is the next
undertaking, Operation First Assembly.

## Standing

ADR-0005 is recorded as accepted on the Architect's instruction and was
confirmed by the Architect in the
[disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md). Everything else is a draft. A statement marked
Decided on a page rests on the writer's reading of the source record it
links. The pages were rewritten by parallel agent writers briefed from one
coordinating session; they are not independent of one another. What review
was done is stated in the
[undertaking record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md#review).
