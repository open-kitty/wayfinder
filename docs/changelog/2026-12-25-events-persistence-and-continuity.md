---
title: "Events persistence and continuity: the Architect's rulings recorded"
description: "Five rulings recorded, confirmed first-hand; they supersede the caller-named ledger location, the committed mission-events.jsonl and the configured root of issue 404."
doc_status: active
updated: 2026-12-25T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [events, persistence, continuity, record]
related:
  - context/architect-rulings-2026-12-25-events-persistence-and-continuity
  - plans/open-decisions
---

# 2026-12-25 — Events persistence and continuity: the Architect's rulings recorded

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing, and every page touched is a draft. The earlier source records are
> not edited.

## Added

- **[Events persistence and continuity: the Architect's rulings](../context/architect-rulings-2026-12-25-events-persistence-and-continuity.md)**,
  a source record. It was given in the Core S1b and Events sessions,
  relayed by the Root Dispatcher, and confirmed first-hand, together with
  which earlier records it supersedes.

## Changed

Each carries a dated note; the superseded text stays visible:

- **[Who owns step position](../plans/open-decisions.md#who-owns-step-position)**:
  - the committed `mission-events.jsonl` and the fresh-clone point give way
    to the Events service's ownership of persistence;
  - continuity is essential, and portability depends on the arrangement.
- **[The Events write port](../plans/open-decisions.md#the-events-write-port-and-cores-append-module)**:
  - the caller-named location and the configured root give way to
    service-owned placement and `mission_id` addressing;
  - Core does no git work for status.
- **[Where an undertaking's records are kept](../plans/open-decisions.md#where-an-undertakings-records-are-kept)**:
  the configured root is replaced. The question about the read listing
  stays open.
- **[Operational coordination](../architecture/domain/operational-coordination.md#supply-consumption-and-recording)**:
  the recording link and the durability point.

A Spec Kitty Op (`curator-carla`, `01MAQEXG4N0ZC8DZM68BZ6EY3A`).
