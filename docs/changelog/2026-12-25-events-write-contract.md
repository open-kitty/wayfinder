---
title: "The Events write contract: the Architect's rulings recorded"
description: "Rulings on the Events write contract recorded; what a definition-less row carries is decided, and the listing's source narrowed."
doc_status: active
updated: 2026-12-25T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [events, write-service, definition]
related:
  - context/architect-rulings-2026-12-25-events-write-contract
  - plans/open-decisions
---

# 2026-12-25 — The Events write contract: the Architect's rulings recorded

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing.

- **Added** [the rulings](../context/architect-rulings-2026-12-25-events-write-contract.md),
  a source record, confirmed first-hand.
- **Decided** in [the definition a row carries](../plans/open-decisions.md#the-definition-a-row-carries):
  a definition-less row carries a declared `ungoverned` or `user-defined`
  marker. Wayfinder's earlier recommendation is kept as history.
- **Changed** [the Events write port](../plans/open-decisions.md#the-events-write-port-and-cores-append-module):
  service-minted ids, idempotency keys, Mission-level rows, and an optional
  tail check.
- **Narrowed** [where an undertaking's records are kept](../plans/open-decisions.md#where-an-undertakings-records-are-kept):
  the listing comes from the service's own storage.

A Spec Kitty Op (`curator-carla`, `01MAQJX720N4EA9YYHF6NDKBBE`).
