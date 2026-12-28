---
title: "Undertaking progression: the worklist reconciled with the disposition of Events 402"
description: "Step position decided, the Events write port decided in direction, the progression fact narrowed, the definition a row carries raised, and two architecture pages reconciled."
doc_status: active
updated: 2026-12-25T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [events, progression, mission-level, record, open-decisions]
related:
  - plans/open-decisions
  - context/architect-disposition-2026-12-25-events-402-undertaking-progression
  - context/architect-rulings-2026-12-25-events-ledger-and-write-route
---

# 2026-12-25 — Undertaking progression: the worklist reconciled with the disposition of Events 402

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft, and no ADR changes.

The [disposition of Events 402](../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md)
asks that Wayfinder's register be reconciled with it, and the affected
architecture pages with it. The first four entries are in
[open decisions](../plans/open-decisions.md).

## Changed

- **[Who owns step position](../plans/open-decisions.md#who-owns-step-position)**:
  decided ("U-1 is resolved"). It moved from the deferred section to the
  decided matters that keep a residue. Concurrent Mission-level positions and
  the broader placement stay deferred. The evidence about the incumbent is
  marked out of date at Core `5b203a2e`.
- **[The Events write port and Core's append module](../plans/open-decisions.md#the-events-write-port-and-cores-append-module)**:
  decided in direction and moved the same way. It covers the ledger's
  checks, the route through the service and its client, the Architect's
  clarification that a consumer may write its own client, the ledger
  location the caller names, and the retirement of Core's competing append
  machinery. The gap is cited as evidence at stated revisions.
- **The representation of a progression fact**, in the table under
  [who holds the legality of a change of standing](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing):
  the progression fact is decided in direction at every scope. Exceptional
  overrides stay deferred, and a refusal stays open. The row on record-level
  semantics is narrowed.
- **[Reconciling diverging records of progression](../plans/open-decisions.md#reconciling-diverging-records-of-progression)**:
  a dated note. It stays deferred.

- **[Operational coordination](../architecture/domain/operational-coordination.md#supply-consumption-and-recording)**:
  an undertaking's own progression, as decided. It covers the two
  recorded scopes, no phase model, cancellation at any point, archival as
  custody and not progression, what is recorded, and durability. The
  recording link names the caller's ledger location.
- **[Legality and the consistency of the record](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record)**:
  a dated note that the direction holds at every scope, with the ledger's
  checks and the state-valued continuity the Architect chose. The
  record-level semantics stay open.

## Added

- **[The definition a row carries](../plans/open-decisions.md#the-definition-a-row-carries)**,
  under a new heading for 25 December 2026. What a row made under an
  executable definition carries is decided. What a legitimate definition-less
  operation's row carries is open for the Architect, with the Architect's
  suggestion of declared standard values and a recommendation.

A Spec Kitty Op (`architect-alphonso`, `01MAPPNW8B46A5JY53TB531JD1`).
