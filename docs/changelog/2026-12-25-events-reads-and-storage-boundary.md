---
title: "Events reads and the storage boundary: the Architect's rulings recorded"
description: "Two rulings of 25 December 2026 recorded, confirmed first-hand; the write-port entry carries them, and where an undertaking's records are kept is raised."
doc_status: active
updated: 2026-12-25T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [events, read-service, storage, record]
related:
  - context/architect-rulings-2026-12-25-events-reads-and-storage-boundary
  - plans/open-decisions
---

# 2026-12-25 — Events reads and the storage boundary: the Architect's rulings recorded

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing, and every page touched is a draft.

## Added

- **[Events reads and the storage boundary: the Architect's rulings](../context/architect-rulings-2026-12-25-events-reads-and-storage-boundary.md)**,
  a source record. Both rulings were given in the Events implementer's
  session, relayed by the Root Dispatcher, and confirmed first-hand, as
  worded, in the recording session. It has rows in the
  [context index](../context/README.md) and
  [founding sources](../context/founding-sources.md).
- **[Where an undertaking's records are kept](../plans/open-decisions.md#where-an-undertakings-records-are-kept)**,
  a new worklist entry for the decision the second ruling leaves pending:
  the read listing and the unscoped stream, kept as a stated exception. It
  is raised for the Architect, not decided.

## Changed

- **[The Events write port](../plans/open-decisions.md#the-events-write-port-and-cores-append-module)**:
  a dated note. Under "Services only", Core also reads through the read
  service and its client, which narrows "one contract, two bindings" for
  reads. The note also carries the storage boundary of Events issue 404.

A Spec Kitty Op (`curator-carla`, `01MAQ92KGP96AKMTMBW2JJW6E9`).
