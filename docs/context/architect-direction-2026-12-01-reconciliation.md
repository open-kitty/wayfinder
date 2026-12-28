---
title: Architect's direction on the architectural reconciliation
description: The Architect's direction of 2026-12-01 to reconcile a curated collection into Wayfinder, with the confirmed scope of ADR-0004 and the continuation of the coherence research.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, reconciliation, strategic-direction]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-01-coherence
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - plans/strategic-direction
---

# Architect's direction on the architectural reconciliation

> [!NOTE]
> **Source record.** The Architect's direction of 1 December 2026, "Wayfinder
> — Architectural reconciliation and research continuation", given to the
> coordinating agent session with a curated collection of architectural
> material. The text is the Architect's. Formatting only was adjusted: the
> eight numbered section titles are headings. Editorial substitutions are
> made, each in square brackets: a private reference store is named by a
> neutral phrase, and the designation of one adviser is replaced by one. The designations
> K1 and K6 are the original's; the Architect's informal designation is replaced by "[the Architect]", at the Architect's instruction ([pull request #35](https://github.com/open-kitty/wayfinder/pull/35#issuecomment-7654392671)). The collection itself is not committed: it is "a curated input to
> Wayfinder, not a new normative authority", it carries private provenance,
> and its content is integrated into the existing pages, each statement with
> its standing. This page is not edited to track later decisions. It is a
> later direction of the Architect, not a founding source
> ([source records](./founding-sources.md)). It ratifies no design and changes
> no accepted ADR.
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

Attached: [a collection of documents]

This collection has been prepared by [an adviser] and independently reconciled against [internal architectural reference material] by K6. ( [the adviser] and K6 are external llm design systems, reviewing your work and reports )

It consolidates recent architectural discussions, strategic direction, conceptual models, research hypotheses, evidence qualifications, and outstanding design questions.

## 1. Objective

Reconcile this material into the existing Wayfinder documentation and documentation site.

The objective is a coherent, independently usable architectural reference compendium, not an additional collection of documents competing with existing architectural records.

Wayfinder provides architectural savoir: the map, the compass, and the rationale behind both.

Charter provides applicable savoir-faire.

The human remains in charge.

## 2. Reconciliation approach

Review the complete collection against the current repository, including existing branches, pull requests, accepted ADRs, draft architectural material, research records, and planning documents.

The collection is a curated input to Wayfinder, not a new normative authority.

- Integrate material into existing documents where appropriate.
- Introduce new documents where they represent genuinely distinct concerns.
- Resolve unnecessary duplication.
- Preserve conceptual distinctions, rationale, and meaningful diagrams.
- Identify substantive contradictions rather than silently choosing between competing interpretations.
- Preserve the distinction between confirmed direction, accepted decisions, candidate designs, historical evidence, and unresolved questions.

Follow existing Doc Kitty conventions and Wayfinder's established documentation structure.

Do not mechanically reproduce the archive's file structure.

## 3. Architectural direction

Pay particular attention to:

- Wayfinder's responsibility as an independently deployable architectural reference compendium.
- The separation between architectural knowledge and applicable ways of working.
- The direction of adaptation expressed by ADR-0004.
- Core's future implementation shape remaining open.
- Domain decomposition and separation of responsibilities.
- Mission definition, coordination, delegation, and fulfilment.
- Human authority, the Airlock Problem, and architectural assurance.
- The distinction between strategic dependencies and mandatory procedural gates.
- Independent Charter utility, exploratory composition, and subsequent integration.
- The separation between Legacy qualification and successor architecture.

[The Architect]'s confirmed direction is that Core adapts to the intended Charter and Events contracts.

[The adviser]'s proposed generalisation to other consumers and governed ecosystem contracts remains a recommendation pending explicit approval. Do not silently broaden the accepted scope.

Wayfinder should communicate strategic direction without prescribing contributors' working methods. Those belong to Charter.

## 4. Architectural coherence research

Launch the focused research squad described in "behavioural-research.md".

Correlate the working hypothesis and feedback-loop diagram against evidence already collected through Wayfinder, Rosetta, First Light, Legacy, and relevant historical investigations.

An additional observation from K1 warrants investigation:

«Increasingly narrow delegation may be an amplifier of architectural deterioration, rather than merely a consequence of it. An agent may fulfil every explicit obligation within an assignment whilst contributing to systemic deterioration.»

Investigate whether contributors possess sufficient architectural context, authority, and opportunity to challenge assignments whose completion would compromise wider architectural responsibilities.

Distinguish:

- Insufficient architectural knowledge.
- Inadequate access to available knowledge.
- Misunderstood or contradictory guidance.
- Inappropriately narrow assignments.
- Insufficient authority to challenge an assignment.
- Failure to exercise available judgement.
- Legitimate engineering trade-offs.

Also examine how experiential knowledge informs the evolution of both Wayfinder's architectural understanding and Charter's applicable guidance, whilst preserving their distinct responsibilities.

Seek counterexamples and alternative explanations. Do not assume the proposed feedback loop has been established.

The research should investigate whether a coherent, accessible architectural reference compendium could mitigate some of these problems independently of any integration with Charter.

Do not introduce mandatory consultation workflows, new approval gates, or speculative governance mechanisms as part of this research.

## 5. Diagrams and documentation site

Preserve and integrate the Mermaid diagrams where they materially improve understanding.

In particular, retain:

- Wayfinder and Charter as independent, complementary capabilities.
- The hypothesised architectural debt feedback loop.
- Mission and coordination relationships.
- Architectural assurance and design dependencies.

Distinguish conceptual relationships from runtime dependencies, deployment topology, and mandatory process sequencing.

Ensure the resulting documentation is discoverable and understandable through both the repository and the deployed documentation site.

The site is a useful architectural reference capability in its own right.

## 6. Evidence, provenance, and publication

The archive contains an "internal/" directory with K6's reconciliation report.

Use it to understand provenance and reconciliation decisions. Do not commit the internal report or expose private [links to internal reference material] in public documentation.

Review all material for public suitability.

Repository, PR, CI, and release statuses in the archive are dated reports, not independently verified current facts. Verify them against the relevant repositories before presenting them as current.

Preserve accepted ADRs. Where reconciliation requires changing an accepted architectural decision, propose an explicit amendment or superseding ADR.

Do not treat unresolved design questions as preconditions, approval gates, or mandatory research assignments.

## 7. Coordination

Coordinate with the existing Wayfinder strategic-direction branch and PR #5. Establish their current status before deciding how best to incorporate the material.

Avoid parallel documentation baselines and overlapping work assignments.

The research squad may operate independently of the documentation reconciliation. Neither should obstruct practical Charter development, Open Packs work, or ongoing architectural design discussions.

## 8. Expected outcome

Provide:

- A reconciled Wayfinder documentation update in a draft PR.
- Integrated and validated diagrams.
- A concise account of material additions, corrections, and contradictions.
- Any architectural decisions genuinely requiring [the Architect]'s judgement.
- A research synthesis correlating the behavioural hypothesis with existing evidence, including counterexamples and evidence limitations.

Use proportionate independent review and existing documentation validation.

No implementation changes, architectural ratification, Legacy scope expansion, or merge authority are implied by this assignment.

Do not introduce additional administrative mechanisms merely to organise the reconciliation.

The collection should improve Wayfinder's coherence and usefulness, not increase its documentary mass for its own sake.

Remember: the map and compass support the navigator. They do not command the ship.
