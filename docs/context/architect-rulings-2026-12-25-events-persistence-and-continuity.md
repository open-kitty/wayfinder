---
title: "Events persistence and continuity: the Architect's rulings of 25 December 2026"
description: "The Events service owns where ledgers live and their persistence; continuity is essential, portability depends on the arrangement; mission_id addressing; default persistence."
doc_status: draft
updated: 2026-12-25T00:00:00Z
type: Context
kind: Reference
tags: [source-record, rulings, events, persistence, continuity, portability]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-rulings-2026-12-25-events-ledger-and-write-route
  - context/architect-disposition-2026-12-25-events-402-undertaking-progression
  - context/architect-rulings-2026-12-25-events-reads-and-storage-boundary
  - plans/open-decisions
---

# Events persistence and continuity: the Architect's rulings of 25 December 2026

> [!NOTE]
> **Source record.** Five rulings the Operator, who also holds the Architect
> role, gave on 25 December 2026 in the Core S1b session
> (`session_019C2Tk3Ai76yPcSxrPgCnHz`) and the session implementing Events
> (`session_019C2Tk5r51pcGV4wfDCWWnD`). The Root Dispatcher
> (`session_019C2Tk4FVcpEaNNTZmcgAVV`) relayed them to the Wayfinder session
> that wrote this record (`session_019C2Tk2cpxGRZRmyxXTGNoq`). The recording
> session put them, as relayed, to the Operator in its own session, with the
> question of which earlier records they supersede. The Operator answered
> both first-hand. The answers, quoted below, are this record's source.
>
> **Standing.** The Architect's direction, which applies from the moment it
> is given
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2). It accepts no decision record and approves no page. Not edited to
> track later decisions.
>
> **What it supersedes**, as the Operator answered. The earlier records are
> not edited. Each place that carries them has a dated note.
>
> 1. "The caller names the ledger location" (ruling 3 of the
>    [rulings and answers of 25 December 2026](./architect-rulings-2026-12-25-events-ledger-and-write-route.md)),
>    and section F of the
>    [disposition of Events 402](./architect-disposition-2026-12-25-events-402-undertaking-progression.md):
>    "The caller supplies the ledger location within the service's
>    authorised storage boundary".
> 2. The ruling of 23 December 2026, that "authoritative Mission
>    progression belongs in the committed 'mission-events.jsonl'", and
>    disposition C2, that "A fresh clone must reconstruct its operational
>    standing from the authoritative history it received".
> 3. The storage boundary of `spec-kitty-events` issue 404, "a configured
>    root, with no git"
>    ([rulings on reads and the storage boundary](./architect-rulings-2026-12-25-events-reads-and-storage-boundary.md)).

## The rulings, as relayed

1. **The Events service owns where ledgers live, and owns persistence,
   including how history reaches a fresh clone.** Consumers choose the
   arrangement through service configuration. Core reads and writes only
   through the clients, and does no git work for status: no ledger paths,
   commits, merge drivers or branch projections.
2. **Continuity versus portability.**
   - Continuity, where another checkout or performer recovers authoritative
     history through the configured service, is essential.
   - Portability, where history travels with a clone independently of the
     original service or storage, depends on the selected arrangement.
     Git-backed persistence may give both; centrally hosted storage may give
     continuity only.
3. **Addressing.** Both Events contracts switch to addressing by
   `mission_id`, with storage the service configures, in 13.0.0.
4. **Default persistence for 13.0.0:** "Repository folder for now. We will
   add options (and event service side git interaction if required) later
   on."
5. **`spec-kitty-events` issue 417**, one service shared by several projects
   with registration by activation, is design-first future work.

## The confirmation, first-hand

```text
Question: The Root Dispatcher relays rulings of yours from 25 Dec (Core S1b and Events sessions): (1) The Events service owns where ledgers live and owns persistence, including how history reaches a fresh clone; consumers choose the arrangement through service configuration; Core reads and writes only through the clients and does no git work for status (no ledger paths, commits, merge drivers or branch projections). (2) Continuity (another checkout or performer recovers authoritative history through the configured service) is essential; portability (history travels with a clone, independent of the original service) depends on the arrangement. (3) Both Events contracts switch to addressing by mission_id, with storage the service configures, in 13.0.0. (4) Default persistence for 13.0.0: 'Repository folder for now. We will add options (and event service side git interaction if required) later on.' (5) events#417 (one service shared by several projects) is design-first future work. Are these yours, as worded, for Wayfinder to record?
Answer: Yes, as worded

Question: Which earlier records do these supersede? Wayfinder holds: (a) ruling 3 of 25 Dec, 'The caller names the ledger location', and disposition F, 'The caller supplies the ledger location within the service's authorised storage boundary'; (b) the confirmed 23 Dec ruling, 'authoritative Mission progression belongs in the committed mission-events.jsonl', and disposition C2 on a fresh clone reconstructing from the history it received; (c) the #404 ruling of a 'configured root, with no git'.
Answer: (a) caller-named location, (b) committed mission-events, (c) configured root
```

## Where they were first given

*Evidence, not this record's source.* The Events implementer sent the
recording session the texts of two questions, as its question tool showed
them on 25 December 2026 at about 20:36 UTC, both asked in one tool call:

```text
Question: Your 25 Dec rulings in Core's session: the Events service owns where ledgers live, and requests address a ledger by mission_id. #416, now under squad review, still has Core send missionDirectory relative to a root. How should the switch be made?
Options offered: "Land #416, follow up (Recommended)" — Land #416 as reviewed: it already removes Git, the kitty-specs scan, meta.json identity and Core's lock path. Then a separate PR in 13.0.0, before the release, makes both contracts address by mission_id with storage the service configures. Core targets that PR's contract. | "Rework #416 first" — Hold #416 and rework it to address by mission_id before it lands. The current review restarts.
Answer: Land #416, follow up (Recommended)

Question: For 13.0.0, what default persistence arrangement should the service apply when it maps a mission_id to storage? Continuity is required. Portability (history in a fresh clone) depends on this choice, and Core does no git work for status.
Options offered: "Repository folder (Recommended)" — The service is configured with a storage directory, by default inside the repository (for example .kittify/ledgers/<mission_id>/), and stores each ledger there. History reaches a clone through the project's ordinary commits, and Events runs no git. Other storage types come with #417. | "Service-private store" — The service keeps ledgers outside the repository, in a per-user data directory. That gives continuity on this machine only; a fresh clone has no history until #417 adds a portable arrangement. | "Events commits ledgers" — The service stores ledgers in the repository and commits them itself, so the service does Git work.
Answer (the Operator's own text, not an offered option): Repository folder for now. We will add options ( and event service side git interaction if required ) later on.
```

The details of the "Repository folder" option, such as the example path and
history reaching a clone through the project's ordinary commits, are the
option's text. The Operator answered in their own words and did not choose
that option. As the implementer reports, rulings 1 and 2 were given in Core
S1b's session, and the point on issue 417 reached it from the Root
Dispatcher as an Operator point. The texts from Core S1b's session had not
reached the recording session when this section was written. The
implementer's follow-up pull request for `mission_id` addressing in 13.0.0
is to quote the rulings.
