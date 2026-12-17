---
title: "Event Horizon: the intended architecture for transition authority"
description: "The agreed design of 17 December adopting options B and C, recorded and reconciled across the domain pages, scenarios, roadmap and worklist."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Changelog
kind: Changelog
tags: [events, core, charter, lifecycle, architecture, plans, research]
related:
  - context/architect-disposition-2026-12-17-event-horizon-intended-architecture
  - context/architect-disposition-2026-12-17-event-horizon
  - architecture/domain/operational-coordination
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/collaboration-catalogue
  - architecture/candidate-realisations
  - architecture/acceptance-scenarios
  - architecture/observed-implementation
  - plans/roadmap
  - plans/open-decisions
---

# 2026-12-17 — Event Horizon: the intended architecture for transition authority

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft. What is marked **Decided**
> quotes the [agreed design of 17 December 2026](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md),
> which reached the recording session by relay, as a transcription of a
> PDF the operator holds, and was confirmed there by the operator. No
> page is marked `active` and no decision record is accepted or changed.

## Source record added

- **[Operation Event Horizon: intended architecture, as relayed](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md)**:
  the cover note, the document and seven further dispositions.

## Reconciled

| Page | What changed |
|---|---|
| [Operational coordination](../architecture/domain/operational-coordination.md#transition-authority) | A new section, the one home of the allocation: who authors and supplies definitions, who interprets and executes transitions, who records, who interprets history; what is ruled out; what is left to design |
| [Decisions and operational history](../architecture/domain/decisions-and-operational-history.md) | What the record's keeper retains and what it relinquishes; what a progression fact carries |
| [Collaboration catalogue](../architecture/domain/collaboration-catalogue.md), X-04 | The fact carries a reference to the executable definition; state names are open identifiers |
| [Candidate realisations](../architecture/candidate-realisations.md) | Extraction, if ever, as a dedicated operational module and not a service; an authoritative record does not make its keeper the judge |
| [Acceptance scenarios](../architecture/acceptance-scenarios.md) | AS-11, the publishing Mission Type |
| [Observed implementation](../architecture/observed-implementation.md#transition-authority-incumbent-and-interim) | Intended, incumbent and interim set side by side, each with its standing |
| [Roadmap](../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution) | Section 8: the future undertaking, its qualification criterion, its dependencies and the freeze. The "who holds the legality" row of section 5 struck as decided |
| [Open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing) | Options B and C recorded; eight questions that stay open and matter to the design |
| The [research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/README.md) | Notes only: which of its alternatives were adopted and which ruled out. Otherwise kept as written, with its limits: Charter and Java were not executed |

## Content that contradicts the allocation

Found while reconciling. The first four are in Wayfinder; the rest are
in other repositories and are listed as observation.

| Where | What it says | What was done |
|---|---|---|
| [Roadmap](../plans/roadmap.md), section 5 | The legality of a change of standing "is Events' and Core's" | Corrected in this change |
| [Open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing), Option A | "The Events contract conforms to the coordinating software's rule", confirmed on 13 December as the approved direction for one rule | Kept as written and marked an interim alignment, not the direction |
| [Candidate realisations](../architecture/candidate-realisations.md#event-derived-progression) | "the event record is the authoritative account of how a Mission progressed", which could be read as authority over progression | A clarifying sentence added |
| [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md), Part A | "Core adapts to the intended Charter and Events contracts" | **Not changed.** ADR-0005 already qualifies it for the Events contract. A pointer note for transition legality needs the Architect's instruction, as the three earlier notes did |
| This research, [consequences](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/consequences.md) | Alternative D (the record evaluates the declared lifecycle); "shared standing" carried on a fact; deriving the copies from the declared lifecycle | Marked as ruled out or not adopted, in notes |
| Events repository, write-service contract | "The service is authoritative: it owns the lane state machine, the guards and dependency gating" (as already quoted on the worklist) | Listed. Not Wayfinder's to change |
| Charter repository, ADR-0050, decision 21 | A lifecycle whose states differ from the event package's lane enum "cannot be used by core without a change on that side" | Listed. An accurate description of the incumbent; it conflicts with the intent only if read as a rule |
| Core repository, `status_lanes.py` | "The `spec_kitty_events` package is the lane authority" | Listed |

Relayed by other sessions and **not verified here**: that Charter issue
338 waits on "agreement with spec-kitty-events on who owns lane names",
which further disposition 4 answers (the authored lifecycle definition
does); and that a Saving Grace provisioning proposal ships Mission Types
without the lifecycles they would reference, which further disposition 2
addresses.

## Indexes

- The [Context hub](../context/README.md),
  [source records](../context/founding-sources.md) and two lines in the
  site navigation.

## Not done

- No decision record was written or amended. Whether this direction
  warrants one is the Architect's.
- Informing the Saving Grace, Core, Charter and Events sessions is the
  dispatching session's.
