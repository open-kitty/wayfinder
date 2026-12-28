---
title: Architect's strategic direction - from preparation to composition
description: The Architect's strategic direction of 2026-12-01 making Charter stability the immediate priority and ecosystem integration a near-term objective.
doc_status: active
updated: 2026-12-01T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, strategic-direction, charter, integration]
authors:
  - The Architect
related:
  - context/founding-sources
  - plans/strategic-direction
  - plans/roadmap
  - plans/charter-integration-dependencies
  - plans/composition-experiment
---

# Architect's strategic direction - from preparation to composition

> [!NOTE]
> **Source record.** The Architect's strategic direction update of 1 December
> 2026, "From architectural preparation to ecosystem composition", given to
> the coordinating agent session. The text is the Architect's. Formatting only
> was adjusted: the five numbered section titles are headings. One sentence is
> shortened at the Architect's request, and the place is marked. This page is
> not edited to track later decisions. It is a later direction of the
> Architect, not a founding source ([source records](./founding-sources.md)).
> It sets strategic direction; it ratifies no design and changes no accepted
> ADR.

Operation Rosetta and Operation First Light have materially improved our understanding of the ecosystem's current capabilities and architectural needs.

First Light has demonstrated that Charter can operate independently of Spec Kitty Core, compose independently authored packs, manage an Active Charter and resolve contextual guidance with provenance.

Our immediate priority is now to establish Charter as a stable, independently useful capability and proceed towards meaningful ecosystem integration as soon as responsibly possible.

## 1. Update Wayfinder's strategic direction

Reconcile the current architectural direction, roadmap and relevant planning documents with the following priorities:

* Charter service stability, accessibility and practical utility constitute the immediate engineering priority.
* Independent capability maturity precedes automated composition.
* Ecosystem integration is an explicit near-term objective, not something deferred until the entire successor architecture has been specified.
* Wayfinder provides architectural guidance throughout this work, rather than functioning as a prerequisite for all implementation.
* Practical experience informs further architectural elaboration.

Preserve the established architectural authority model. Distinguish this strategic direction from unresolved semantic decisions and implementation proposals.

Do not rewrite historical records or accepted ADRs.

## 2. Coordinate with Operation First Light

Review the First Light findings and coordinate with the Charter dispatcher.

Support the shortest credible route towards a stable, independently usable Charter distribution:

* Compatible Open Packs content.
* Reproducible service distribution.
* Straightforward standalone operation.
* Accessible guidance consumption by humans and agents.
* Demonstrated correctness of the capabilities required for initial practical use.

Reuse the existing foundation and architecture packs where appropriate. Wayfinder-specific guidance should complement those packs rather than duplicate their contents.

Identify architectural questions that genuinely obstruct these objectives. Defer questions that do not materially affect the immediate operating envelope.

Do not initiate another comprehensive research exercise.

## 3. Prepare for practical composition

[The opening words of this sentence are left out at the Architect's request.] [...] support a joint experiment using independently qualified Charter and Spec Kitty Core rc9 distributions.

Select a meaningful undertaking unrelated to developing either product.

Initially, compose their capabilities manually:

* Retrieve applicable guidance through Charter.
* Coordinate the undertaking through Spec Kitty.
* Observe which information must cross the boundary, when, why, under whose authority and with what evidence.
* Record benefits, limitations, interventions and coordination overhead.

Use this experience to identify the smallest meaningful automated integration.

Manual composition is an investigative technique, not a mandatory waiting period. Proceed towards automation when the relevant interaction and guarantees are sufficiently understood.

## 4. Architectural conditions for integration

The first automated integration should demonstrate coherent responsibility allocation.

In particular:

* Charter retains authority over its applicable guidance and governance resolution.
* The Mission coordination capability consumes Charter's capabilities without unnecessarily reproducing them.
* Integration should reduce, rather than increase, competing semantic authorities.
* Relevant provenance, failure behaviour and operational guarantees must be understood.
* Avoid speculative integration infrastructure and compatibility machinery without demonstrated need.

Do not assume that the first integration must target Legacy Core. Assess the appropriate consumer against the emerging architecture, operational evidence and cost of responsibility transfer.

## 5. Expected outcome

Provide:

* Updated Wayfinder strategic direction and roadmap.
* A concise account of the architectural dependencies relevant to Charter stability and initial integration.
* Identification of genuine blockers and decisions requiring the Architect's involvement.
* Coordination with the Charter dispatcher to avoid duplicated investigation or competing assignments.

Keep the existing discussion agenda available for subsequent architectural sessions. It is not a checklist that must be completed before integration can begin.

The objective is to move from architectural preparation towards useful, coherent system composition.

Do not expand the architectural scope, introduce new approval gates or independently ratify unresolved design decisions.
