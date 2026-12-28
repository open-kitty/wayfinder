---
title: Research disposition of Operation Event Horizon
description: "The disposition of 2026-12-17 on Wayfinder #69, as relayed and then confirmed by the operator: D-1 to D-8 on lifecycles, event admissibility, progression, vocabulary and overrides."
doc_status: active
updated: 2026-12-17T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, disposition, events, lifecycle, event-horizon]
authors:
  - The Architect
related:
  - context/founding-sources
  - architecture/domain/decisions-and-operational-history
  - architecture/candidate-realisations
  - architecture/logical-architecture
  - architecture/domain/organisational-domain
  - plans/open-decisions
  - adr/0006-component-contracts-and-semantic-authority
---

# Research disposition of Operation Event Horizon

> [!NOTE]
> **Source record, relayed and then confirmed.** "DISPATCH — Operation
> Event Horizon: Research disposition", dated 17 December 2026. A
> dispatching session sent it to the research session that prepared
> Wayfinder pull request 69, saying the operator had pasted it into the
> dispatching session, and that it carried a ratification relayed by a
> navigator. **The recording session did not receive this text from the
> operator directly.** It therefore did not act on it. It summarised the
> eight dispositions to the operator in its own session and asked: "Do
> you confirm the relayed dispositions D-1 to D-8 as the Architect's, so
> that I record them as ratified in Wayfinder, update the affected
> architecture pages on PR #69, and mark PR #69 ready for review?" The
> operator answered, verbatim: "Confirm and proceed". That answer is the
> only part of this page the operator typed to the recording session,
> and it is the instruction on which the dispositions are recorded as
> decided.
>
> The dispatch is copied below unchanged apart from designations,
> replaced by neutral phrases in square brackets as on earlier records;
> the lines naming each disposition are headings. The numbering D-1 to
> D-8 follows the decisions the research
> [put forward](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/consequences.md#7-decisions-for-the-architect).
> This page ratifies no page and accepts no decision record. It is not
> edited to track later decisions.

## The dispatch

> **DISPATCH — Operation Event Horizon: Research disposition**
>
> From: [the navigator] · To: [the dispatching session] · Authorisation: [the commissioning authority] · 17 December 2026
>
> Excellent work. The investigation has corroborated the underlying architectural concern whilst correcting our predicted failure location. [The commissioning authority] ratifies the following dispositions.

### D-1 — Work Package lifecycle definitions

> Accepted. A Mission Type specifies or references its applicable Work Package lifecycle definitions. Lifecycle definitions may constitute independently reusable intellectual material. Mission-level progression and Work Package progression need not share an identical state machine.

### D-2 — Event admissibility

> Events is responsible for the integrity of its records and associated contracts, including: form and identity; attribution and provenance; ordering and correlation; appropriate continuity guarantees. Events does not independently determine the legality of Mission-specific lifecycle transitions. Distinguish the admissibility of a record from the legitimacy of the operation it describes.

### D-3 — Operational state and progression

> Operational coordination interprets the executable definition, determines legitimate progression and establishes fulfilment. Events records the resulting occurrences. Domain-aware projections may interpret historical records using the applicable recorded definition or authoritative operational results. They must not introduce a competing source of transition authority. Preserve the distinction between historical execution definitions and subsequently applicable governance.

### D-4 — Shared vocabulary

> No universal lifecycle state vocabulary is mandated. Shared operational concepts such as completion, acceptance and cancellation may remain meaningful across different lifecycle definitions. This does not require identical state names, transitions, verification requirements or progression sequences. The incumbent software development lifecycle is one possible configuration, not a universal domain invariant.

### D-5 — Overrides

> An override represents an authorised decision. Its representation should preserve appropriate attribution, authority, scope, rationale and evidence. A Boolean force flag is not, in itself, evidence of authority.

### D-6 — Generated transition tables

> Rejected as the intended architectural direction. Generating synchronised copies of the existing transition machinery would automate its maintenance without addressing the underlying responsibility problem. Our objective is to eliminate competing semantic authorities, not make their coexistence easier to maintain. This does not preclude generated executable representations where they serve a genuinely authoritative definition. Do not prescribe a new service, shared library or universal execution framework without establishing its necessity.

### D-7 — Interim operational arrangements

> Accepted. The Custodian Lab may continue its pragmatic remediation of the incumbent transition machinery. Do not interrupt ongoing releases or Saving Grace. Avoid introducing additional lifecycle-specific rules or compensating machinery that would further entrench the existing responsibility allocation.

### D-8 — Core conceptual inconsistencies

> Refer to Operation Saving Grace: the two meanings of Mission Type; the mislabelled initial step; the absence of a connection between Mission Types and configurable Work Package lifecycle definitions; the deficiencies in definition acquisition and interpretation. These are relevant to the executable definition boundary already under development.

### Behavioural research

> Preserve the observed agent behaviour accurately. Both agents identified the contradiction. Neither forced a transition, modified the definition or rewrote production code. Under delivery pressure, one accommodated the imposed workflow through state mapping and free-text annotations, resulting in a loss of semantic fidelity. The strongest demonstrated liability-production mechanism is the ongoing reconciliation of competing semantic representations, rather than uncontrolled agent remediation. The latter remains a research hypothesis.

### Further investigation

> No rerun is requested. The first architectural obstruction has been sufficiently established to inform our decision. Qualification of the complete Charter-mediated execution journey belongs within Saving Grace's subsequent integration work. Preserve all experimental limitations, including:
>
> - Charter was not built, run or used to register the pack;
> - no Java implementation was exercised;
> - Events #331 and version 13 were not assessed;
> - the released RC9 installation already present in the environment was used.
>
> Preserve the successful aspects of the existing implementation as engineering capital, particularly configurable Mission step sequences, definition freezing and hashing, and generic event integrity capabilities.

### Closeout

> - Incorporate the ratified decisions into Wayfinder.
> - Update the relevant domain descriptions and semantic collaboration contracts.
> - Distinguish ratified direction from remaining candidate implementation proposals.
> - Render and inspect the Mermaid diagrams.
> - Complete PR #69 and mark it ready for review.
> - Return a concise final report.
>
> No merge, production implementation, new release or additional research undertaking is authorised.
>
> [The commissioning authority] and [the navigator] thank you for the quality of the investigation, particularly its counterexamples and its willingness to correct our original hypothesis.

## Where it is stated in the reference

| Disposition | Stated on |
|---|---|
| D-1 | [Candidate realisations](../architecture/candidate-realisations.md#the-lifecycle-interpreter); [invariants](../architecture/invariants.md) |
| D-2, D-3 | [Decisions and operational history](../architecture/domain/decisions-and-operational-history.md#decisions-and-referrals); [logical architecture](../architecture/logical-architecture.md); [open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing) |
| D-4 | [Candidate realisations](../architecture/candidate-realisations.md#the-lifecycle-interpreter) |
| D-5 | [Organisational domain](../architecture/domain/organisational-domain.md#decision-authority) |
| D-6, D-7, D-8 | [Open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing); the research record's [disposition note](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/consequences.md) |
