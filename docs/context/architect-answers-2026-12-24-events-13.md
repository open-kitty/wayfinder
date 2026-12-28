---
title: "Events 13: the Architect's answers of 24 December 2026"
description: "Events 13's service contracts carry open state names, its write service records only, and the Events service is a Java backend with an OpenAPI and a generated client."
doc_status: active
updated: 2026-12-24T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, answers, events, record, contract, openapi]
authors:
  - The Architect
related:
  - context/founding-sources
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
  - architecture/logical-architecture
  - architecture/domain/decisions-and-operational-history
---

# Events 13: the Architect's answers of 24 December 2026

> [!NOTE]
> **Source record.** Answers the Operator, who also holds the Architect
> role, gave on 24 December 2026 in the session implementing Events 13
> (`session_019C2Tk5r51pcGV4wfDCWWnD`), through its question tool. The
> Root Dispatcher relayed them to that session's implementer, who sent
> them to the Wayfinder lander (`session_019C2Tk53DTh9D7u6SzgbjoQ`) as a
> proposal. Neither recipient saw the original questions, as the implementer
> reports. The lander then
> put the answers, as relayed, to the Operator in its own session, and the
> Operator confirmed them there first-hand. That confirmation, quoted
> below, is this record's source.
>
> **Standing.** The Architect's direction, which applies from the moment
> it is given
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2). It accepts no decision record and approves no page. The Events
> releases it names are cited as reported by the implementer and are not
> verified from here: this session has no access to `spec-kitty-events`.
> Not edited to track later decisions.
>
> **What it bears on.**
> [ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
> §8, which carries a dated pointer note; the
> [contracts and the direction of adaptation](../architecture/logical-architecture.md#who-holds-which-contract),
> which carries a note on Events; and the open item on
> [the consistency of the record](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record).

## The answers, as relayed

The labels of the answers, as the implementer reported them:

- "Yes, in this work": the service contracts carry open state names.
- "Recorder only": the write service records with representation checks
  only, and legality stays in Core.
- "Operational facts in Events 13".
- The Events service is the Java backend with an OpenAPI, and a client is
  generated from it as Charter's is, which Core may use. (Reported as given
  in the implementer's session; no label was relayed.)

## The confirmation, first-hand

The lander's two questions and the Operator's answers, as given in the
lander's session on 24 December 2026:

```text
Question: The Events 13 implementer proposes a Wayfinder note recording three of your 24 Dec answers. All three reached me relayed twice, so I haven't seen them first-hand:
(1) the Events service contracts carry open state names ('Yes, in this work');
(2) the Events write service is 'recorder only': representation and record-continuity checks, legality stays in Core, and command-cli's LaneMachine is not extended;
(3) 'Operational facts in Events 13': admission, contribution boundary, landing and progression outcome are recorded, not adjudicated.
Are these yours as Architect?
Answer: Yes, all three

Question: If they're yours: should I author and land a small Wayfinder PR? It would add a source record of the three answers; a dated pointer note on ADR-0008 §8, which is Proposed, saying the freeze stands and the incumbent machinery's reach narrows; and a changelog entry. Optional extras:
- a note on the open record-integrity item, citing Events 13's interim choices as evidence;
- your direction that the Events service is the Java backend with an OpenAPI and a generated client, as Charter's is, which no Wayfinder record yet states.
Answer: Include Java backend
Option as described: All of the above plus the Java-backend/OpenAPI/generated-client direction, as yours, confirmed here.
```
