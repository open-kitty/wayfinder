---
title: "The Events ledger and the write route: the Architect's rulings of 25 December 2026"
description: "Events is a simple ledger; every row carries its definition; the caller names the ledger location; once a route exists, Core writes Mission-level rows only through it."
doc_status: draft
updated: 2026-12-25T00:00:00Z
type: Context
kind: Reference
tags: [source-record, rulings, events, record, write-service, mission-level]
authors:
  - The Architect
related:
  - context/founding-sources
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
  - context/architect-answers-2026-12-24-events-13
  - plans/open-decisions
---

# The Events ledger and the write route: the Architect's rulings of 25 December 2026

> [!NOTE]
> **Source record.** Four rulings the Operator, who also holds the
> Architect role, gave on 25 December 2026 for `spec-kitty-events` issue
> 402 (Mission-level rows). The Root Dispatcher
> (`session_019C2Tk4FVcpEaNNTZmcgAVV`) relayed them to the Wayfinder session
> that wrote this record (`session_019C2Tk2cpxGRZRmyxXTGNoq`), in its
> commission of the same day. The recording session did not see the
> original words. It put the four rulings, as relayed, to the Operator in
> its own session through its question tool, and the Operator confirmed
> them there first-hand. That confirmation, quoted below, is this record's
> source.
>
> **Standing.** The Architect's direction, which applies from the moment
> it is given
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2). It accepts no decision record and approves no page. Not edited to
> track later decisions.
>
> **What it bears on.**
> [ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
> §3, which it narrows; the
> [Events 13 answers](./architect-answers-2026-12-24-events-13.md), which it
> extends to Mission-level rows; and the deferred worklist entries
> [who owns step position](../plans/open-decisions.md#who-owns-step-position)
> and
> [the Events write port](../plans/open-decisions.md#the-events-write-port-and-cores-append-module).

## The rulings, as relayed

As the commission gives them:

1. "Events is a simple ledger: ledger checks only; no state logic or
   calculated state. Core decides; Charter supplies definitions; Events
   records."
2. "Every row carries `definition`, Mission-level rows included."
3. "The caller names the ledger location. The services never resolve it
   from Core's layout."
4. "Services only": "once a route exists, Core writes Mission-level rows
   only through the write service."

The commission also states the need the rulings answer, as input and not
as a ruling: Core's rebuild needs to record, for an undertaking without
work packages, first its creation and its step progression; these are its
only record, and a later stage must read them back from a fresh clone.
Landing and acceptance come later, then outcomes once Charter issue 883
can express them.

## The confirmation, first-hand

The recording session's question and the Operator's answer, as given in
that session on 25 December 2026:

```text
Question: The Root Dispatcher relayed four rulings of 25 Dec for spec-kitty-events#402: (1) Events is a simple ledger: ledger checks only, no state logic or calculated state; Core decides, Charter supplies definitions, Events records. (2) Every row carries `definition`, Mission-level rows included. (3) The caller names the ledger location; the services never resolve it from Core's layout. (4) 'Services only': once a route exists, Core writes Mission-level rows only through the write service. Are these yours as Architect, so that I may record them in Wayfinder as a source record?
Answer: Yes, all four
```
