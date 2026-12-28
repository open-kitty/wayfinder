---
title: "Events reads and the storage boundary: the Architect's rulings of 25 December 2026"
description: "Core reads status only through the Events read service and its client; Events 404 sets a configured storage root without git, an Events-owned lock and a stated read exception."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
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
  - context/architect-rulings-2026-12-25-events-persistence-and-continuity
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

> [!NOTE]
> **Superseded in part** (pointer added on 28 December 2026). Asked which
> earlier records the persistence and continuity rulings of 25 December 2026
> supersede, among them "(c) the #404 ruling of a 'configured root, with no
> git'", the Operator answered: "(a) caller-named location, (b) committed
> mission-events, (c) configured root". See [Events persistence and
> continuity: the Architect's rulings of 25 December
> 2026](./architect-rulings-2026-12-25-events-persistence-and-continuity.md).
> This note is a pointer; the record above is unchanged.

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

## Where they were first given, and one correction

*Evidence, not this record's source.* After this record was drafted, the
Events implementer sent the recording session the questions and answers as
its question tool showed them on 25 December 2026. It says they are
recorded nowhere durable yet, and that its pull request for issue 404 will
quote them. In its words: "Each answer is quoted as the tool returned it."

```text
Question: Core S1b will write status rows only through the Events write service. Does your 'services only' ruling also cover reads, or may Core keep parsing status.events.jsonl in-process with the Events package (diary.parse_diary)?
Options offered: "In-process reads allowed (Recommended)" — 'Services only' is about writes. Reading through the Events package is the in-process binding of the same contract, which the Architect's 'one contract, two bindings' answer allows. Core reads only complete lines. | "Reads through the service too" — Core reads through the read service and its generated client as well. One access path, but every read needs the service running.
Answer: Reads through the service too

Question: #404 (Events): once the caller names the ledger location, what bounds which locations a service accepts? Wayfinder forbids finding records through Git topology.
Options offered: "Configured root (Recommended)" — The service is started with a root directory and accepts any caller-named ledger path inside it after realpath checks. It runs no git and keeps no per-git-common-dir identity. Core's launcher passes its repository root. | "Git repository" — Keep today's arrangement: one write service per git common dir, verified with git rev-parse at startup. Paths must sit in that checkout. This keeps Git in the service.
Answer: Configured root (Recommended)

Question: #404: where should Mission identity come from, now that Events may not interpret meta.json?
Options offered: "From the rows (Recommended)" — Use the mission_id and mission_slug every row already carries, plus the caller-named location. A request whose id disagrees with the ledger's rows is refused. meta.json is never read, so friendly_name and the meta-based slug leave the read API. | "meta.json at the named path" — Keep reading meta.json at the caller-named location for identity and display fields, but never use it to find records. This keeps friendly_name, but Events still parses a Core file.
Answer: From the rows (Recommended)

Question: #404: what lock should guard appends to a ledger file? Today it is Core's path, <gcd>/spec-kitty-locks/<dir>.status.lock, so Core's direct writers and the service exclude each other.
Options offered: "Events lock by the ledger (Recommended)" — An Events-owned lock scoped to the ledger file itself, such as a sibling <ledger>.lock. Core's direct writers stop being excluded until they write through the service or client, which matches the 'services only' ruling. Core S1 must be told. | "Keep Core's lock path for now" — Keep interop with Core's direct writers until they move to the service, then switch in a later change. This keeps git common dir knowledge in Events for now.
Answer: Events lock by the ledger (Recommended)

Question: #404: what replaces the read listing's kitty-specs/ scan (GET /missions and the unscoped /events stream)?
Options offered: "Caller passes the set (Recommended)" — GET /missions and the unscoped stream take the ledger locations to cover as a parameter, and the service scans nothing. | "Remove both routes" — Drop the listing and the unscoped stream. Callers read each Mission by its location, and Core keeps its own list of Missions.
Answer (the Operator's own text, not an offered option): leave them for now, they will likely move to the mission/undertaking storage domain / module. Still undecided. The specs, plans, etc. are still written as now. Only events are sent to the event service writer ( for now ). pending architectural decision.
```

**The partial last line.** The implementer says that "A partial last line
counts as not yet written" is "not part of any ruling": it is the
implementer's own requirement for issue 404, which follows from ruling 1.
The recording session's question carried the sentence, and the Operator
confirmed it "as worded". Asked how this record should treat it, the
Operator answered first-hand in the recording session:

```text
Question: The Events implementer says 'a partial last line is treated as not yet written' was its own implementation requirement for #404, not part of your ruling. My question to you included that sentence, and you confirmed it 'as worded'. How should the record treat it?
Answer: Mine as well
Option as offered: Keep it as your direction: you adopt it by your confirmation here.
```

It stands as the Architect's direction, adopted by that confirmation. It
originates with the implementer.
