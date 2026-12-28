---
title: "Event Horizon: the intended architecture for transition authority"
description: "The agreed design of 17 December adopting options B and C, recorded and reconciled across the domain pages, scenarios, roadmap and worklist."
doc_status: active
updated: 2026-12-17T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [events, core, charter, lifecycle, architecture, plans, research]
related:
  - context/architect-disposition-2026-12-17-event-horizon-intended-architecture
  - context/architect-disposition-2026-12-17-event-horizon
  - context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0007-core-executes-work-and-consumes-established-governance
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
> page is marked `active` and no decision record is accepted. Two accepted
> records each gained a pointer note, on the Architect's instruction
> given in the recording session; their decision text is unchanged.

## Source record added

- **[Operation Event Horizon: intended architecture, as relayed](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md)**:
  the cover note, the document and seven further dispositions.

- **[Operation Event Horizon: rulings on executable lifecycles, as relayed](../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md)**:
  D-1b agreed and five further rulings, relayed and confirmed the same
  way; the D-1b text is quoted from an Open Packs comment the recording
  session cannot read.

## Decision record proposed

- **[ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)**,
  *Proposed*, drafted on the Architect's instruction given in the
  recording session ("draft an ADR for the B+C direction and D-1b"). It
  gathers the direction of the three source records of 17 December into
  one decision, says how ADR-0004 to ADR-0007 read with it, and lists
  what it does not decide. It is not accepted and carries no approval
  marker.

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
| [Operational coordination](../architecture/domain/operational-coordination.md#transition-authority), [open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing) | D-1b: lifecycle definitions are executable, and operational coordination interprets them |
| [Candidate realisations](../architecture/candidate-realisations.md#the-lifecycle-interpreter) | Terminal outcomes are declared per lifecycle, not inferred by a universal rule |
| [Work Packages and execution](../architecture/domain/work-packages-and-execution.md#decomposition-and-execution-arrangement) | Decomposition is contextual |
| [Roadmap](../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution), section 8 | What is deferred to the future undertaking |
| [Operation Bring Down the House, extension](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/extension.md), the D-1b row | Its recommendation struck and marked superseded, as its D-2 row was; kept as written |
| The [research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/README.md) | Notes only: which of its alternatives were adopted and which ruled out. Otherwise kept as written, with its limits: Charter and Java were not executed |

## Content that contradicts the allocation

Found while reconciling. The first four are in Wayfinder; the rest are
in other repositories and are listed as observation.

| Where | What it says | What was done |
|---|---|---|
| [Roadmap](../plans/roadmap.md), section 5 | The legality of a change of standing "is Events' and Core's" | Corrected in this change |
| [Open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing), Option A | "The Events contract conforms to the coordinating software's rule", confirmed on 13 December as the approved direction for one rule | Kept as written and marked an interim alignment, not the direction |
| [Candidate realisations](../architecture/candidate-realisations.md#event-derived-progression) | "the event record is the authoritative account of how a Mission progressed", which could be read as authority over progression | A clarifying sentence added |
| [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md), Part A | "Core adapts to the intended Charter and Events contracts" | A pointer note added to its Status on the Architect's instruction of 17 December 2026. No decision text changed |
| [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md), "Not decided here" | Lists D-1b as open | A pointer note added to its Status on the same instruction. No decision text changed |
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
  [source records](../context/founding-sources.md), a row in the
  [ADR index](../adr/README.md) and four lines in the site navigation.

## Review at landing

A pre-merge review squad (procedure `adversarial-squad-deployment`;
profiles `architect-alphonso`, `reviewer-renata` and, as the opposed
lens, `curator-carla`) read this change on 17 December 2026. It approves
nothing. The lander folded in:

- ADR-0008, section 1 and the ADR-0007 row of section 9: the record now
  records the decision of D-1b by the rulings of 17 December 2026,
  rather than deciding it.
- ADR-0008, section 9: "No accepted record's decision text changes";
  the pointer notes on ADR-0004 and ADR-0007 are named.
- ADR-0008, Status: section 9 added to the table of kinds of statement,
  as the drafting session's reading with no standing of its own.
- ADR-0004 and ADR-0007, the correction rows this change adds: the
  note's wording is said to be drafted by the session preparing #71 and
  to await the Architect's review in that pull request.
- Operational coordination: "Five things follow", matching the five
  bullets, each **Decided** by the record it cites.
- Operational coordination, roadmap section 8 and observed
  implementation: a one-line pointer to ADR-0008, proposed, not
  accepted.
- This entry: its related records, its indexes and its "Not done".

Left to the Architect:

- Whether the instructions recorded as "the Architect's" in ADR-0008's
  Status and in the ADR-0004 and ADR-0007 notes were the operator's
  confirmations, and whether the operator acts as Architect for them.
- Whether to record those instructions publicly, as a comment on #71.
- Whether the "Decided further" and "D-1b is decided" quotations on the
  worklist should shrink to links (suggested; not applied).
- Roadmap section 8 nearly duplicates ADR-0008 section 8 (not cut).

## Not done

- Charter's own decision records (items L-1 to L-7, as relayed) are not
  Wayfinder's to change and were withdrawn from this session's scope.
- No decision record was accepted, and none had its decision text
  amended. ADR-0008 awaits the Architect. Whether the draft is accepted
  is the Architect's.
- Informing the Saving Grace, Core, Charter and Events sessions is the
  dispatching session's.
