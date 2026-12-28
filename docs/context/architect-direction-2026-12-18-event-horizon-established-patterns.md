---
title: "Operation Event Horizon: supplementary architectural references"
description: "The operator's direction of 2026-12-18, typed into the recording session: four established event patterns to weigh for reconstruction, correction and reconciliation."
doc_status: active
updated: 2026-12-18T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [direction, source-record, events, reconstruction, reconciliation, event-horizon]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-18-event-horizon-reconciliation
  - architecture/domain/decisions-and-operational-history
---

# Operation Event Horizon: supplementary architectural references

> [!NOTE]
> **Source record.** A direction typed by the operator into the session
> preparing Wayfinder pull request 84 on 18 December 2026, after the
> [reconciliation direction](./architect-direction-2026-12-18-event-horizon-reconciliation.md)
> of the same day had been confirmed there. Unlike that direction, the
> session received this one directly, not through a relay. The text is
> unchanged, its title line and bullet list kept as typed.
> It is attributed to the Architect as the operator's own direction, as
> the [correction of 16 December](./architect-correction-2026-12-16-bring-down-the-house-d1.md)
> was; it was not separately confirmed as the Architect's.
>
> **It asks for research, and it decides nothing in the reference.** Its
> analytical statements are carried into the
> [research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/established-patterns.md)
> as direction for that research. Nothing in Wayfinder is marked
> Decided on its strength. This page ratifies nothing and is not edited
> to track later decisions.

## The direction

> Event Horizon — Reconciliation: supplementary architectural references
>
> Please incorporate the following established patterns into the existing reconciliation investigation:
>
> * Martin Fowler — Event Sourcing: https://martinfowler.com/eaaDev/EventSourcing.html
> * Martin Fowler — Domain Event: https://martinfowler.com/eaaDev/DomainEvent.html
> * Martin Fowler — Audit Log: https://martinfowler.com/eaaDev/AuditLog.html
> * Martin Fowler — Retroactive Event: https://martinfowler.com/eaaDev/RetroactiveEvent.html
>
> Retroactive Event is particularly relevant to the proposed reconciliation mechanism.
> Investigate the applicability of established approaches to historical reconstruction, snapshots, replay, retrospective correction and reconciliation of divergent state.
> Distinguish derived state snapshots from authoritative state assertions and attributed reconciliation decisions.
> Unlike an incorrect historical event, two conflicting operational decisions may both have been legitimate when made. Preserve that distinction and the original records.
> Consider broader applications beyond work-package transitions, without prematurely generalising the event schema or implementation.
> Eventual consistency does not require the event ledger to own domain-level conflict-resolution policy. The responsible domain determines the legitimate resolution; Events records it and supports consistent reconstruction.
> Recover existing approaches before inventing new ones. Do not introduce a universal reconciliation engine or a full event-sourcing framework merely because these patterns are relevant.
> Include the references, their applicability and limitations in the existing Wayfinder research contribution. No additional implementation commission is implied.

## Where it is taken up

| What | Where |
|---|---|
| The references, their applicability and limits; existing approaches recovered | [Established patterns](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/established-patterns.md), in the Event Horizon research record |
| A pointer from the open record-level questions | [Operational history: legality and the consistency of the record](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record) |
