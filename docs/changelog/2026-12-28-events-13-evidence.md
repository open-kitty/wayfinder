---
title: "Events 13.0.0: evidence of the full cut recorded"
description: "Four evidence notes from the Events 13.0.0 full cut at f141778e: one implementation and generated clients, record order and projections, CloudEvents, retired mechanisms."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Changelog
kind: Changelog
tags: [events, evidence]
related:
  - context/architect-ruling-2026-12-26-events-full-cut
---

# 2026-12-28 — Events 13.0.0: evidence of the full cut recorded

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every note is evidence, and the Events rulings it cites are
> relayed.

The Events implementer drafted the notes. The landing session read the
evidence first-hand at `open-kitty/spec-kitty-events` `f141778e`, the merge
of #443 (release v13.0.0-rc.1, tagged at `21994b00`).

- **[The Events write port](../plans/open-decisions.md#the-events-write-port-and-cores-append-module):**
  the cut is realised as one implementation plus generated clients.
- **[Observed implementation](../architecture/observed-implementation.md):**
  - the three divergent folds are gone;
  - CloudEvents is now a convention of the contract. ADR-0006 is not
    edited.
- **[Legality and the consistency of the record](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record):**
  Events 13's record order, duplicates, competing writes and factual
  projections.
- **[Operational coordination](../architecture/domain/operational-coordination.md):**
  mechanisms retired from Events are not moved to Core.
- **[ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md):**
  a pointer note under Status, added on the Architect's instruction. The
  record stays Proposed.

A Spec Kitty Op (`curator-carla`, `01MAY71TG5F3HPSPDTX0XP8ABQ`).
