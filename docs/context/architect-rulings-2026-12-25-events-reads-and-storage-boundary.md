---
title: "Events reads and the storage boundary: the Architect's rulings of 25 December 2026"
description: "Core reads status only through the Events read service and its client; Events 404 sets a configured storage root without git, an Events-owned lock and a stated read exception."
doc_status: draft
updated: 2026-12-25T00:00:00Z
type: Context
kind: Reference
tags: [source-record, rulings, events, read-service, storage, record]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-rulings-2026-12-25-events-ledger-and-write-route
  - context/architect-disposition-2026-12-25-events-402-undertaking-progression
  - plans/open-decisions
---

# Events reads and the storage boundary: the Architect's rulings of 25 December 2026

> [!NOTE]
> **Source record.** Two rulings the Operator, who also holds the Architect
> role, gave on 25 December 2026 in the session implementing Events
> (`session_019C2Tk5r51pcGV4wfDCWWnD`). The Root Dispatcher
> (`session_019C2Tk4FVcpEaNNTZmcgAVV`) relayed them to the Wayfinder session
> that wrote this record (`session_019C2Tk2cpxGRZRmyxXTGNoq`). The recording
> session did not see the original words. It put both rulings, as relayed,
> to the Operator in its own session through its question tool, and the
> Operator confirmed them there first-hand, as worded. That confirmation,
> quoted below, is this record's source.
>
> **Standing.** The Architect's direction, which applies from the moment
> it is given
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2). It accepts no decision record and approves no page. Not edited to
> track later decisions.
>
> **What it bears on.** The first ruling narrows an answer of the same day,
> "One contract, two bindings", for Core's reads
> ([rulings and answers of 25 December 2026](./architect-rulings-2026-12-25-events-ledger-and-write-route.md)).
> The second gives the storage boundary that section F of the
> [disposition of Events 402](./architect-disposition-2026-12-25-events-402-undertaking-progression.md)
> leaves to `spec-kitty-events` issue 404. Both are carried into
> [the Events write port](../plans/open-decisions.md#the-events-write-port-and-cores-append-module);
> the exception the second keeps is raised as
> [where an undertaking's records are kept](../plans/open-decisions.md#where-an-undertakings-records-are-kept).

## The rulings, as relayed

1. **"Services only" covers reads too.** Core reads status through the
   Events read service and its client, not by parsing
   `status.events.jsonl` in-process. A partial last line is treated as not
   yet written. This narrows "one contract, two bindings" for Core's reads.
2. **Events issue 404.**
   - The storage boundary is a configured root, with no git.
   - Identity comes from the rows.
   - The lock is Events-owned and scoped to the ledger file.
   - The read listing and the unscoped stream stay as a stated exception,
     pending an architectural decision (likely an undertaking storage
     domain).

## The confirmation, first-hand

The recording session's questions and the Operator's answers, as given in
that session on 25 December 2026:

```text
Question: The Root Dispatcher relays a ruling of yours from 25 Dec, given in the Events implementer's session: 'Services only' covers reads too. Core reads status through the Events read service and its client, not by parsing status.events.jsonl in-process, and a partial last line is treated as not yet written. This narrows 'one contract, two bindings' for Core's reads. Is this yours, as worded, for Wayfinder to record?
Answer: Yes, as worded

Question: Also relayed, for Events #404: the storage boundary is a configured root, with no git; identity comes from the rows; the lock is owned by Events and scoped to the ledger file; the read listing and the unscoped stream remain a stated exception, pending an architectural decision (likely an undertaking storage domain). Is this yours, as worded, for Wayfinder to record, with that pending decision raised as an open question?
Answer: Yes, as worded
```
