---
title: Architect's direction on Core, Charter and Events
description: The Architect's direction of 2026-12-01 that Core is the adapting consumer of the intended Charter and Events contracts, and how an incompatibility is handled.
doc_status: active
updated: 2026-12-01T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, architectural-direction, core, charter, events]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-01-ecosystem-composition
  - plans/strategic-direction
  - plans/charter-integration-dependencies
  - ref: adr/0001-architectural-authority-and-knowledge-lifecycle
    note: How a direction becomes approved architectural knowledge.
  - ref: adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
    note: The direction set down as a proposed decision record.
---

# Architect's direction on Core, Charter and Events

> [!NOTE]
> **Source record.** The Architect's architectural direction of 1 December
> 2026, given to the coordinating agent session. The text is the Architect's,
> unchanged; only its title is set as this page's heading. A follow-up the
> Architect gave later the same day is added below it, also verbatim. This
> page is not edited to track later decisions. It is a later direction of the Architect,
> not a founding source ([source records](./founding-sources.md)). It gives
> direction. It has not been through the approval act of
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md),
> so it is not an accepted decision record, and it changes none. It is set
> down for approval as
> [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md),
> Proposed.

Architectural direction — Core, Charter and Events

Core is the adapting consumer of the intended Charter and Events contracts.

Do not modify Charter or Events semantics merely to accommodate historical Core implementation choices, internal representations, lifecycle assumptions or compatibility difficulties.

When an incompatibility is discovered:

1. Establish the intended contract and the actual consumer behaviour.
2. Identify which component violates its own responsibility.
3. Prefer correcting Core or its adaptation layer where the incompatibility originates in Core.
4. Escalate genuine defects or deficiencies in Charter or Events independently, with evidence of the violated guarantee or unmet product requirement.

Implementation convenience is not sufficient justification for changing an upstream semantic contract.

This direction does not authorise additional service integration into Legacy. Respect the approved release scope and component boundaries.

Preserve the intended architecture, not historical implementation dependencies.

## Follow-up of the same day

Given by the Architect in reply to the coordinating session's question whether
the direction should become a decision record. Verbatim:

"Core adapts" becomes an ADR, it is the most often overlooked planning approach. We should update our docs so the high level approach / planning, decompositions and separation of responsabilities is clarified.

Whether the core will retain it's current shape is another matter, which will likely evolve over time.
