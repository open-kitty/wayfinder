---
title: "Operation Event Horizon: reconciliation direction, as relayed"
description: "Commission of 2026-12-18, relayed: legality apart from record consistency, community-built interfaces reading Charter and the record, the interim direction for Events #331."
doc_status: active
updated: 2026-12-18T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, direction, events, core, charter, lifecycle, event-horizon, record-consistency, presentation]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-17-event-horizon-intended-architecture
  - context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles
  - context/architect-disposition-2026-12-17-event-horizon
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
  - architecture/domain/operational-coordination
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/collaboration-catalogue
  - architecture/logical-architecture
  - architecture/observed-implementation
  - plans/open-decisions
---

# Operation Event Horizon: reconciliation direction, as relayed

> [!NOTE]
> **Source record, second hand.** One message sent on 18 December 2026
> by a dispatching session to the session that prepared this record. It
> carries a commission headed "Operation Event Horizon — Architectural
> reconciliation", authorised by [the commissioning authority] and
> signed by [the Architect's delegate] as architectural liaison. **The recording
> session received none of this text from the operator directly.**
>
> The recording session did not act on the message as an instruction.
> It prepared this record and the reference changes, then asked the
> operator in its own session: "Do you confirm the relayed 18 December
> commission as the Architect's direction, so that I record it in
> Wayfinder?" The operator answered, verbatim: "Confirmed." That answer
> is the only part of this page the operator typed to the recording
> session, and it is the instruction on which this direction is recorded
> as decided.
>
> The text is copied between the markers unchanged, apart from
> designations, replaced by neutral phrases in square brackets as on
> earlier records (the rule of 14 December 2026): the authorising
> designation by "[the commissioning authority]", the liaison's by
> "[the Architect's delegate]", and the lab's name, in part 3's heading
> and text, by "the lab of [the Architect's delegate]"; the commission's
> title line and numbered parts, set as
> headings; and its responsibility table, re-ruled. The dispatcher's own
> context and working instructions to the recording session are left out
> and marked. This page ratifies no page and accepts no decision record.
> It is not edited to track later decisions.

## The commission, as relayed

> Operation Event Horizon — Architectural reconciliation
>
> Authorisation: [the commissioning authority]
> Architectural liaison: [the Architect's delegate]
> Environment: Cloud Kitty
> Destination: open-kitty/wayfinder

### Objective

> Reconcile Wayfinder's architectural descriptions with [the commissioning authority]'s clarification of transition responsibilities and the intended composition of community-built user interfaces.
>
> Recover and consult the existing Event Horizon records, ADR-0008, the relevant domain descriptions, logical architecture, collaboration contracts and independent-utility principles.
>
> Extend the existing material rather than creating a parallel architectural description.

### 1. Responsibility allocation

> The following distinction is established architectural direction.

| Capability | Responsibility |
|---|---|
| Charter | Establish and supply applicable governance and definitions. |
| Operational coordination | Execute undertakings and determine transition legality against the supplied executable definitions and applicable authority. |
| Events | Record attributed facts, preserve record integrity and establish consistency of recorded state. |
| Consumers and projections | Reconstruct, interpret and present recorded information for their respective purposes. |

> Events must not independently determine whether an operational transition is permitted.
>
> Given an ordered history for the same work package:
>
> - A → B
> - C → D
>
> The history is inconsistent unless an intervening transition establishes C.
>
> Detecting that inconsistency is a record-integrity responsibility. Determining whether A → B or C → D is legally permitted is an operational coordination responsibility.
>
> Distinguish established event order from delivery order. Missing predecessors, duplicate events, competing writes and historical recovery require appropriate record-level semantics.
>
> Do not introduce a dependency between Events and Charter merely to validate transitions.

### 2. Community UI composition

> A community-built UI may independently consume Charter and the event ledger.
>
> This allows it to provide:
>
> - Undertaking and work-package progress.
> - Recorded state and historical progression.
> - Meaningful lifecycle and state descriptions.
> - Applicable guidance and governance.
> - Visibility into the active Charter.
> - Historical context associated with recorded execution.
>
> Distinguish the definition under which an undertaking was executed from governance currently applicable to its ongoing execution.
>
> Where the UI allows users to initiate operational actions, it invokes an appropriate operational coordination capability. The UI does not independently establish transition legality.
>
> Illustrate these relationships in the existing logical architecture and relevant collaboration contracts.
>
> The absence or unavailability of Charter may limit contextual interpretation. It does not intrinsically invalidate otherwise readable event records.
>
> Do not prescribe a dedicated UI backend, API gateway, orchestration service or compulsory mediation through Core.

### 3. The lab of [the Architect's delegate] — #331

> The lab of [the Architect's delegate] owns the corresponding Events implementation investigation.
>
> Its latest reported findings are:
>
> - Both Java folds and the Python implementation contain overlapping transition semantics.
> - Removing the rollback exemption, while retaining forced-repair and migration-seed handling, changed none of 4,268 work packages across 874 Core logs.
> - One of eleven package replay tests changed, involving three work packages in a migration-seed authority case.
> - Fully strict continuity changed 50 work packages and requires additional design decisions.
>
> [The commissioning authority] agrees with reshaping #331 around the removal of the rollback exemption rather than introducing additional lifecycle-specific rules. D3 and D4 are withdrawn, Option A remains an interim reduction of legality checking, and both Java folds are to receive the equivalent removal.
>
> Historical forced repairs and migration seeds remain provisionally supported. The affected replay case requires investigation of its intended guarantee.
>
> Record this as the interim implementation direction and reported evidence, not as the completed realisation of Event Horizon.
>
> No second implementation investigation is requested from Cloud Kitty.

### 4. Deliverable

> Produce a reviewable Wayfinder PR that:
>
> - Reconciles the existing domain responsibilities and collaboration contracts.
> - Illustrates independent UI consumption and product composition.
> - Distinguishes transition legality from record consistency.
> - Identifies incumbent implementation divergence without legitimising it as intended architecture.
> - Preserves unresolved questions and historical records.
> - Records [the commissioning authority]'s clarification with the appropriate provenance and standing.
>
> Retrieve applicable authoring guidance and specialist profiles. Arrange proportionate architectural and editorial review using existing capabilities.
>
> No implementation work, release changes, new governance directives or additional architectural subsystems are commissioned.
>
> [the Architect's delegate]
>
> The Compass and the Crowbar.

*(The dispatcher's context for the recording session, and its working
instructions on authority, reviewers and reporting, followed and are not
recorded.)*

## What the recording session checked

Read by the recording session on 18 December 2026; none of it changes the
text above.

- **"#331"** is
  [pull request 331](https://github.com/open-kitty/spec-kitty-events/pull/331)
  of `open-kitty/spec-kitty-events`, "review rejections need no force;
  only force leaves a terminal lane (13.0.0)", open, head `603bc08f`.
  Its description names "D3" as "The fold adjudicates terminal-lane
  admissibility" and "D4" as "The fold's rollback predicate reads `force`
  for `for_review → planned`", and says that "Up to 12.0.0, rollbacks were
  exempt from continuity whatever their `force`". It reports a replay of
  the same 874 logs and 4,268 Work Packages for its earlier fold. The
  findings listed in part 3 above, on removing the rollback exemption and
  on fully strict continuity, are **not** in the pull request as read;
  they are recorded as reported. The
  [intended-architecture record of 17 December](./architect-disposition-2026-12-17-event-horizon-intended-architecture.md#3-seven-further-dispositions)
  calls "#331" "an issue of the Events repository"; that note is left as
  written. *Since then:* the pull request was merged on 18 December 2026,
  as `298158e4` on the Events `main` (checked at source by the session
  landing Wayfinder pull request 84, on 19 December 2026; see
  [Observed implementation](../architecture/observed-implementation.md)).
- **Charter's ADR-0089**, "The mission type references its work-package
  lifecycle", is *Accepted*, decided on 18 December 2026, at
  `open-kitty/spec-kitty-charter` `main` `1c208edb`
  ([`docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md`](https://github.com/open-kitty/spec-kitty-charter/blob/1c208edb/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md)). Its decision 6 says
  guards attach to transitions. The
  [rulings record of 17 December](./architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md#3-the-charter-items-as-relayed)
  read it as *Proposed* at an earlier commit; that note is left as
  written.

## Where it is stated in the reference

| Part | Stated on |
|---|---|
| 1, the responsibility allocation | [Operational coordination: transition authority](../architecture/domain/operational-coordination.md#transition-authority) |
| 1, legality and record consistency; event order and delivery order | [Operational history: legality and the consistency of the record](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record); [collaboration catalogue](../architecture/domain/collaboration-catalogue.md#7-making-work-intelligible-and-asking-for-attention), X-04 |
| 2, community-built interfaces | [Logical architecture: an interface built on the record and Charter](../architecture/logical-architecture.md#an-interface-built-on-the-record-and-charter); [collaboration catalogue](../architecture/domain/collaboration-catalogue.md#7-making-work-intelligible-and-asking-for-attention), interaction 7 |
| 3, the interim direction for #331, and the divergence | [Observed implementation: incumbent and interim](../architecture/observed-implementation.md#transition-authority-incumbent-and-interim) |
| What stays open | [Open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing) |
| How the proposed ADR-0008 reads with it | A dated note on [ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md#status) |
