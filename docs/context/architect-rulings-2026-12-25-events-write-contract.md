---
title: "The Events write contract: the Architect's rulings of 25 December 2026"
description: "Service-minted event ids, Mission-level rows, declared markers for definition-less rows, an optional tail check, idempotency keys, and listing from the service's own storage."
doc_status: draft
updated: 2026-12-25T00:00:00Z
type: Context
kind: Reference
tags: [source-record, rulings, events, write-service, mission-level, definition]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-rulings-2026-12-25-events-ledger-and-write-route
  - context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence
  - plans/open-decisions
---

# The Events write contract: the Architect's rulings of 25 December 2026

> [!NOTE]
> **Source record.** Rulings the Operator, who also holds the Architect
> role, gave on 25 December 2026 in the #402 session
> (`session_019C2Tk5MbVqgVHD9eqd4Mj6`) and the session implementing Events
> (`session_019C2Tk5r51pcGV4wfDCWWnD`). The Root Dispatcher
> (`session_019C2Tk4FVcpEaNNTZmcgAVV`) relayed them to the Wayfinder session
> that wrote this record (`session_019C2Tk2cpxGRZRmyxXTGNoq`). The recording
> session put them, as relayed, to the Operator, who confirmed them there
> first-hand, as worded. That confirmation, quoted below, is this record's
> source.
>
> **Standing.** The Architect's direction, which applies from the moment it
> is given
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2). It accepts no decision record and approves no page. Not edited to
> track later decisions.
>
> **What it settles.** In
> [the definition a row carries](../plans/open-decisions.md#the-definition-a-row-carries),
> the open question of what a definition-less row carries. In
> [where an undertaking's records are kept](../plans/open-decisions.md#where-an-undertakings-records-are-kept),
> where the listing comes from.

## The rulings, as relayed

Given in the #402 session:

1. The service mints event ids on all routes.
2. Mission-level rows extend Core's `mission_next` rows with `mission_id`,
   `definition` and from/to/event.
3. Definition-less rows carry a declared `ungoverned` or `user-defined`
   marker, plus an optional label.
4. The tail check is optional, with validity by from/to continuity.
5. Retries use an optional idempotency key.

Given in the Events implementer's session, at about 21:50 UTC:

6. Every write route takes the optional idempotency key, and a client-sent
   `event_id` is no longer accepted.
7. The key is recorded in the row it produced.

Also relayed: the listing comes from the service's own storage.

## The confirmation, first-hand

```text
Question: The Root Dispatcher relays Events write-contract rulings of yours from 25 Dec (#402 and Events sessions): the service mints event ids on all routes, and a client-sent event_id is no longer accepted; Mission-level rows extend Core's mission_next rows with mission_id, definition and from/to/event; definition-less rows carry a declared 'ungoverned' or 'user-defined' marker plus an optional label; the tail check is optional, with validity by from/to continuity; every write route takes an optional idempotency key, recorded in the row it produced; the listing comes from the service's own storage. Are these yours, as worded, for Wayfinder to record?
Answer: Yes, as worded
```
