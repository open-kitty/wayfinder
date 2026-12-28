---
title: "The Events write contract: the Architect's rulings of 25 December 2026"
description: "Service-minted event ids, Mission-level rows, declared markers for definition-less rows, an optional tail check, idempotency keys, and listing from the service's own storage."
doc_status: active
updated: 2026-12-25T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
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

## Where they were first given

*Evidence, not this record's source.*

**In the #402 session.** That session recorded its questions and the
Operator's answers verbatim. The record was read first-hand at
open-kitty/spec-kitty-events, branch `issue-402-mission-level-rows`,
[`kitty-specs/mission-level-rows-01MAQGRN/research/operator-rulings-2026-12-25.md`](https://github.com/open-kitty/spec-kitty-events/blob/496a8f6/kitty-specs/mission-level-rows-01MAQGRN/research/operator-rulings-2026-12-25.md)
at `496a8f6`. The answers there:
- definition-less rows: "Marker plus free label";
- row shape: "Extend existing rows";
- minting: "All routes, in #418";
- retries: "Client idempotency key".

On the tail check, the Operator answered in their own words:

> "ledger, optional. validity of transition / ledger tail is done primarily
> by state , not by ID. IDs aren't minted by the client, but by the events
> service and are returned on accepting a PUT / POST call. Requiring each
> client to keep track of those IDs seems overly restrictive for our
> current purposes."

**In the Events implementer's session.** The implementer sent the texts as
its question tool showed them. It says they are recorded nowhere durable yet,
and that its pull request for issue 418 will quote them:

```text
Question: In the mission_id follow-up, the service owns ledger storage and Core starts fresh there. The Mission listing (GET /missions) and the unscoped /events stream still scan kitty-specs/, as you asked ('leave them for now'), so they would see none of Core's new Missions. What should they list?
Options offered: "The service's own storage (Recommended)" — Listing and stream enumerate the ledgers in the service's configured storage, one per mission_id, using identity from the rows. They no longer scan kitty-specs/ or read meta.json, so no Core convention remains. A Mission's display fields such as friendly_name come later with the storage domain decision. | "Keep the kitty-specs scan" — Leave them as they are until the architectural decision. They then show only pre-13 Missions, which are refused as Events 12, and none of Core's new ones. | "Remove them for 13.0.0" — Drop the listing and the unscoped stream until the storage domain is decided. Core reads each Mission by its mission_id.
Answer: The service's own storage (Recommended)

Question: #402 relays your ruling that the Events service mints event_id on every write route, returning it in the acknowledgement, and that this is done in #418. Today Core sends each row's event_id and the service detects replays by it. Should #418 also replace that event_id replay detection on every route with the optional client idempotency key?
Options offered: "Yes, key on all routes (Recommended)" — Every write route takes an optional idempotency key. A repeat with the same key and body returns the original acknowledgement and minted id, and appends nothing. A repeat with the same key and a different body is refused. A client-sent event_id is no longer accepted. | "Key on the Mission route only" — Only #402's Mission route uses the key. The WP routes keep the client-sent event_id and today's replay detection, so the write routes behave differently.
Answer: Yes, key on all routes (Recommended)

Question: Where should the service keep the idempotency key so that a retry is recognised even after a restart?
Options offered: "In the row (Recommended)" — The key is recorded as an optional field of the row it produced, in the ledger itself. Replay survives restarts and clones with nothing extra to keep. This adds an optional field to the row format, which goes through the package's compatibility review. | "In the state directory" — The service keeps a key-to-ack index in its own state directory. The row format is unchanged, but the index is not in the repository, so a fresh clone or a lost state directory forgets keys.
Answer: In the row (Recommended)
```

The listing option says that the listing and the stream both enumerate the
service's own storage. So, as the implementer's option describes it, the
unscoped stream follows the listing.
