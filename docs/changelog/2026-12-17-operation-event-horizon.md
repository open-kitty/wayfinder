---
title: "Operation Event Horizon: transition authority, research and disposition"
description: "A research record on where transition authority is realised, and the disposition of 17 December recorded on the architecture pages."
doc_status: active
updated: 2026-12-17T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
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
| D-6 to D-8, and what stays open | [Open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing), whose holder is now decided |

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

## Review at landing

A pre-merge review squad (procedure `adversarial-squad-deployment`;
profiles reviewer-renata, researcher-robbie, and architect-alphonso as
the opposed lens) read the change on 17 December 2026. This section
approves nothing. The lander folded in:

- Named the two agent trials and their differences (sources, the
  editor's sentence, a status log) instead of "delivery pressure", and
  said that one run per arm cannot attribute the difference to it.
- Called the payload offered to the Events wire model "an equivalent
  payload", and dropped "forced or not": only the forced variant was
  offered.
- Relabelled the control after the hand-written row as a forced request
  for another Work Package.
- Marked the `service status` answer and the Step 1 schema output as
  observed in session, not in the kept transcript.
- Made the "written down five times" heading agree with "six", and
  pointed the alternatives page to the revisions table.
- Noted that the negative control N gets the same refusal as T1, and
  that the pack Mission Type has three steps, the Core `mission.yaml` four.
- Marked the "third alternative" reading in open decisions and the gloss
  on D-1 in the invariants as the recording session's reading.
- Added "Not confirmed in a public record" to the disposition's row in
  the source records.

Left to the Architect or the author:

- The disposition says "No merge, production implementation, new release
  or additional research undertaking is authorised". The change lands on
  the operator's later instruction of 17 December 2026 in the landing
  session ("Land them too"). Whether that supersedes it is the
  Architect's to confirm.
- Whether the operator's "Confirm and proceed" is the Architect's act, as
  the disposition record and its source-records row attribute it.
- The ADR-0001 §2 confirmation still outstanding on the pull request.
- In open decisions: whether the earlier "Decided in part" block should
  be labelled superseded, and the stale "lane machine, held twice" bullet.
