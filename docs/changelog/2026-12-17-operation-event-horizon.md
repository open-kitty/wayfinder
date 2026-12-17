---
title: "Operation Event Horizon: transition authority, research and disposition"
description: "A research record on where transition authority is realised, and the disposition of 17 December recorded on the architecture pages."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Changelog
kind: Changelog
tags: [research, events, core, charter, open-packs, lifecycle]
related:
  - context/architect-disposition-2026-12-17-event-horizon
  - architecture/logical-architecture
  - architecture/invariants
  - architecture/domain/organisational-domain
  - architecture/domain/collaboration-catalogue
  - architecture/candidate-realisations
  - architecture/domain/decisions-and-operational-history
  - plans/open-decisions
  - adr/0006-component-contracts-and-semantic-authority
---

# 2026-12-17 — Operation Event Horizon: transition authority, research and disposition

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft. What is added to the
> architecture is **Decided** only where it quotes the
> [disposition of 17 December 2026](../context/architect-disposition-2026-12-17-event-horizon.md),
> which was relayed to the research session and confirmed there by the
> operator; everything else is Candidate. The research was done under a
> commission relayed by a dispatching session, kept
> [as given](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/commission.md).

## Research added

- **[Operation Event Horizon](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/README.md)**,
  kept with the research evidence and not published on the site. It
  challenges the hypothesis that Events, by embodying one lifecycle,
  refuses legitimate transitions of a configurable Mission Type and so
  keeps producing liabilities. The obstruction is supported; its location
  is not. On the released CLI the first refusal is Core's own, a pack
  cannot bind a lifecycle to a Mission Type, and no Events service is on
  the path. Core and Events hold one software-development lifecycle
  between them, written down six times. Mission-level step sequences are
  already configurable. Of two un-primed agents, neither forced a
  transition or edited code; one translated the recipe's states into the
  incumbent's lanes.
- The record carries a note of the disposition and is otherwise kept as
  written.

## Source record added

- **[Research disposition of Operation Event Horizon](../context/architect-disposition-2026-12-17-event-horizon.md)**:
  D-1 to D-8, with how it reached the recording session and the
  operator's confirmation.

## Decided, and where it is now stated

| Disposition | Page |
|---|---|
| D-1: a Mission Type specifies or references its Work Package lifecycle definitions | [Candidate realisations](../architecture/candidate-realisations.md#the-lifecycle-interpreter); [invariants](../architecture/invariants.md) |
| D-2, D-3: Events answers for the integrity of its records, not for the legality of lifecycle transitions; operational coordination determines legitimate progression; projections are not a competing authority | [Decisions and operational history](../architecture/domain/decisions-and-operational-history.md); [logical architecture](../architecture/logical-architecture.md); [collaboration catalogue](../architecture/domain/collaboration-catalogue.md), X-04 |
| D-4: no universal lifecycle state vocabulary | [Candidate realisations](../architecture/candidate-realisations.md#the-lifecycle-interpreter) |
| D-5: an override is an authorised decision | [Organisational domain](../architecture/domain/organisational-domain.md#decision-authority) |
| D-6: generated copies of the transition tables rejected as the direction | [Candidate realisations](../architecture/candidate-realisations.md#the-lifecycle-interpreter) |
| D-6 to D-8, and what stays open | [Open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing), whose question is now decided |

## Still Candidate

The implementation alternatives, what a progression fact carries, how an
override is represented and whether a refusal is recorded. No
implementation, release or Events integration is authorised by any of
this.

## Indexes

- A row in the [research index](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md),
  the [Context hub](../context/README.md) and
  [source records](../context/founding-sources.md); two lines in the
  site navigation.

## Limits stated by the research

- Charter was not built, run or used to register the pack.
- No Java implementation was exercised.
- `spec-kitty-events` issue 331 and version 13 were not assessed.
- The released RC9 installation already present in the environment was
  used.
- One status row was written by hand, and is marked.
