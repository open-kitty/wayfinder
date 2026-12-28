---
title: "Events 13.0.0 as a full architectural cut: the Architect's ruling recorded"
description: "Java services become Events' sole implementation behind authoritative OpenAPI contracts; the Python domain package is retired; the in-process binding goes."
doc_status: active
updated: 2026-12-26T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [events, openapi, java]
related:
  - context/architect-ruling-2026-12-26-events-full-cut
---

# 2026-12-26 — Events 13.0.0 as a full architectural cut: the Architect's ruling recorded

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing, and no ADR changes.

- **Added** [the ruling](../context/architect-ruling-2026-12-26-events-full-cut.md),
  a source record. It was confirmed first-hand, with the Architect's answer
  that factual projections are "Projections, not judgement".
- **Changed**, each with a dated note:
  - [the Events write port](../plans/open-decisions.md#the-events-write-port-and-cores-append-module):
    the in-process binding is retired, and custom clients are still
    permitted;
  - the worklist row on retiring the event package's validator;
  - the evidence in [the definition a row carries](../plans/open-decisions.md#the-definition-a-row-carries);
  - [legality and the consistency of the record](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record),
    on factual projections;
  - [who holds which contract](../architecture/logical-architecture.md#who-holds-which-contract).
- **Not changed:**
  - ADR-0008 (Proposed). Its evidence names the event package. A pointer
    note there is the Architect's to instruct.
  - ADR-0010 and issue #165, which this ruling bears on.

A Spec Kitty Op (`curator-carla`, `01MASKEN3968QWCF91232WAF5Y`).

## Later the same day

The Operator confirmed first-hand that Events' ADR-0011 (at `ba656773`)
states the ruling faithfully. The record cites it as that statement, and the
"as relayed" markings on the pages are lifted.
