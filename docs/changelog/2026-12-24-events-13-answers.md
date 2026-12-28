---
title: "Events 13: the Architect's answers recorded"
description: "The Architect's answers on Events 13 recorded and confirmed first-hand, with a pointer note on ADR-0008 and notes on contracts and the record's consistency."
doc_status: active
updated: 2026-12-24T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [events, record, contract, adr-0008]
related:
  - context/architect-answers-2026-12-24-events-13
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
---

# 2026-12-24 — Events 13: the Architect's answers recorded

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft, and ADR-0008 stays Proposed.

## Added

- **[The Architect's answers on Events 13](../context/architect-answers-2026-12-24-events-13.md)**,
  a source record. They were given in the Events 13 session, relayed to the
  Wayfinder lander as a proposal by that session's implementer, and
  confirmed first-hand in the lander's session. It has rows in the
  [context index](../context/README.md) and
  [founding sources](../context/founding-sources.md).

## Changed

- **[ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)**:
  a dated pointer note under Status, read with section 8. The write service
  is "recorder only", the incumbent machinery is not extended and its
  reach narrows, so the freeze stands. Added on the Architect's
  instruction; no decision text changed.
- **[Who holds which contract](../architecture/logical-architecture.md#who-holds-which-contract)**:
  the Events service is the Java backend with an OpenAPI and a generated
  client, as Charter's is. The semantic contract stays undescribed.
- **[Legality and the consistency of the record](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record)**:
  Events 13's interim record-integrity choices for referenced rows, as
  evidence reported by the implementer and not verified here. The item
  stays open.

## Not verified

The Events releases (spec-kitty-events 13.0.0 and its service release)
are cited as the implementer reported them. This session has no
access to `spec-kitty-events`.

A Spec Kitty Op (`curator-carla`, `01MAMHJHPZHRF0SX3X11T6PFZ8`).

Later the same day, the evidence citation was pinned to `COMPATIBILITY.md`
at `a0e23a2`, the merge of Events #378 on `main`, and read first-hand there:
the four choices are as reported. A first version of that pin said the file
does not call them interim; it does ("Interim record semantics", lines 319
to 343), and the page was corrected the same day. A work package's referenced
rows start from `null` only when it has no 12.x history.
