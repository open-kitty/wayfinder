---
title: "Operation Event Horizon: intended architecture, as relayed"
description: "The agreed design of 2026-12-17 adopting options B and C, its cover note and seven further dispositions, as relayed and then confirmed by the operator."
doc_status: active
updated: 2026-12-17T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, disposition, events, core, charter, lifecycle, event-horizon]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-17-event-horizon
  - architecture/domain/operational-coordination
  - architecture/domain/decisions-and-operational-history
  - architecture/candidate-realisations
  - architecture/observed-implementation
  - architecture/acceptance-scenarios
  - plans/roadmap
  - plans/open-decisions
---

# Operation Event Horizon: intended architecture, as relayed

> [!NOTE]
> **Source record, second hand, then confirmed.** Two messages sent on
> 17 December 2026 by a dispatching session to the research session that
> prepared Wayfinder pull request 69. The first carries a cover note and
> a document, "Operation Event Horizon — Intended architecture". The
> second carries seven further dispositions and says the operator gave a
> go in the dispatching session. **The recording session received none
> of this text from the operator directly.**
>
> **The original is a two-page PDF that the operator holds.** The text
> below is the dispatcher's transcription of it, as relayed. The
> recording session has not seen the PDF and cannot vouch for the
> transcription. Where the two differ, the PDF prevails.
>
> The recording session did not act on either message. It summarised
> both to the operator in its own session and asked: "Do you confirm the
> relayed B+C decision and the seven additional dispositions as the
> Architect's, so that I record them in Wayfinder and open a follow-up
> PR stacked on #69?" The operator answered, verbatim: "yes". That
> answer is the only part of this page the operator typed to the
> recording session, and it is the instruction on which this direction
> is recorded as decided.
>
> The texts are copied between the markers unchanged, apart from
> designations, replaced by neutral phrases in square brackets as on
> earlier records, and the document's section titles, set as headings.
> The dispatcher's own requests to the recording session, and its survey
> notes from other sessions, are left out and marked. This page ratifies
> no page and accepts no decision record. It is not edited to track
> later decisions. The earlier
> [research disposition](./architect-disposition-2026-12-17-event-horizon.md)
> of the same day stands beside it.

## 1. Cover note

Headed "COVER NOTE" and attributed to [the commissioning authority] in
the relay.

> Authorisation: [the commissioning authority]. Source: architectural deliberation with [the navigator]. Date: 17 December 2026.
>
> Options B+C from Operation Event Horizon are ratified. The operational responsibility for interpreting, evaluating and executing state transitions belongs to operational coordination, currently realised within Core/CLI. Charter provides the applicable executable definitions. Events records what occurred. Events must not independently determine whether a transition is permitted under an Undertaking's lifecycle. Its current implementation of transition legality is a remnant of the former SaaS architecture and is intended for retirement. Introducing a dependency from Events to Charter, replicating Charter's lifecycle definitions within Events, or generating additional synchronised transition validators would defeat the purpose of the responsibility separation. Should we subsequently decide to extract state-transition management from Core, a dedicated operational module is the preferred direction. This is not a commission to introduce another deployable service.
>
> Interim engineering: do not suspend the ongoing releases or ecosystem overhaul. Proceed pragmatically with necessary interim corrections, without expanding the incumbent architectural liabilities. The interim Events transition corrections are not evidence that Events owns transition legality in the intended architecture. Do not commission additional compatibility machinery merely to reconcile responsibilities whose duplication we have explicitly decided to retire.

## 2. The document: "Operation Event Horizon — Intended architecture"

Described in the relay as: "Agreed design, 17 December 2026 |
[the commissioning authority] and [the navigator] | Source record for
Wayfinder and the [dispatching session]".

### Decision

> Adopt options B+C. Remove Mission-specific transition adjudication from Events. Preserve separate responsibilities for definition, operational execution and recording. A component responsible for recording what happened need not decide whether it should have happened.

### Responsibility allocation

> - Author and supply lifecycle definitions: Mission Types specify or reference reusable Work Package lifecycles. Charter supplies applicable definitions for governed operation; ungoverned operation uses explicitly supplied definitions.
> - Interpret and execute transitions: Operational coordination, currently Core/CLI, applies the executable definition and relevant conditions, evaluates the actor's authority and establishes the operational outcome.
> - Record progression facts: Events records attributable outcomes and relevant context, including a reference to the executable definition. State names are open identifiers rather than a mandatory global lane enum.
> - Interpret history: Consuming projections interpret recorded facts and, where needed, historical definition references. They do not adjudicate transitions afresh.

### Collaboration, not duplicated authority

> Definition → operational coordination → progression fact → Events → consumers. This is a semantic flow, not a prescribed synchronous transport or deployment topology. A governed executor consults Charter; an ungoverned executor uses the supplied definition. Events does not consult Charter to accept a progression fact, and Charter does not depend on Events.
>
> If state-transition management is later extracted from Core, prefer a dedicated operational module. This is not a decision to create another service. The organisational decision rights remain with authorised actors, not with the software that interprets and executes the transition.

### Why this is necessary

> Event Horizon (Wayfinder #69) found that RC9 first refuses a custom Work Package transition in Core, before Events is involved. The custom lifecycle is not delivered end to end; Events is an in-process library on the released path and presents a further obstruction. Six copies of the software-development lifecycle across four repositories are held in alignment, including a 266-case parity suite. Charter and Java were not executed in that investigation.
>
> Having Events adjudicate lifecycle legality would make it require the Undertaking's executable definition, its applicable revision, transition graph, guards and potentially its operational context and authority. Fetching these from Charter, caching them, or generating copies does not eliminate the duplicate responsibility. It recreates the incumbent entanglement as a service-oriented monolith.

### Illustrative acceptance scenario

> A pack introduces a publishing Mission Type with its own Work Package states, for example draft → editorial_review → published. The governed executor obtains the definition through Charter, applies it, and establishes the authorised transition. Events accepts the resulting fact without knowing the publishing lifecycle or requiring a pre-existing software-development lane. A consumer may project the resulting state as "published".
>
> A disallowed transition is refused by operational coordination. Acceptance of an event record is not an authorisation to change operational state. Any override is an attributable, authorised decision with a reason, scope and relevant evidence; it is not merely a force flag.

### Architectural consequences

> Events may protect the guarantees of its own record contract: record form, identity, attribution, provenance, ordering, correlation and continuity where justified by ledger semantics. It must not duplicate lifecycle guards or adjudicate business legality. Preserve the executable definition used at establishment independently of later applicable governance. Do not silently rewrite history.
>
> No required global lane taxonomy, generated duplicate state machines, runtime Charter lookup by Events for legality, or permanent compatibility validator. The precise event representation, projection semantics, concurrency and delivery arrangement remain design work.

### Interim arrangement and dispatcher instruction

> Continue the current release and overhaul work pragmatically. The bounded Events correction (#331) may proceed as necessary, without establishing permanent lifecycle authority; its duplication ends when the operational responsibility is correctly realised.
>
> Record this ratified direction in Wayfinder, reconcile #69 and the domain, logical architecture, contracts and roadmap, preserve the investigation's limitations, and inform relevant Saving Grace, Core, Charter and Events sessions. Report conflicts, outstanding decisions and the contribution reference. No new service, merge, release or interruption to unrelated work is authorised by this handover.

## 3. Seven further dispositions

From the second message, which introduces them as "ADDITIONAL
DISPOSITIONS by [the commissioning authority]", to be recorded verbatim.

> 1. A Mission Type specifies or references its Work Package lifecycle. Reusable lifecycle definitions are preferred. Establish the appropriate contract representation with Charter and Open Packs.
> 2. Operational coordination must obtain a sufficiently complete executable definition. Amend SG-3's provisioning proposal accordingly.
> 3. Events retains responsibility for record integrity, attribution, ordering and record-level continuity. It relinquishes responsibility for operational lifecycle legality, transition guards and adjudication.
> 4. State vocabulary belongs to the authored lifecycle definition. Charter provides applicable definitions; operational coordination interprets them; Events records the resulting facts. Neither Charter, Core nor Events owns a mandatory universal lane vocabulary.
> 5. Freeze proposed work that would extend Events' operational lifecycle semantics. Classify the outstanding issues according to their underlying needs and intended responsibility allocation. Do not discard legitimate problems merely because their proposed solutions belong in the wrong component.
> 6. Continue the agreed interim #331 correction. Do not extend its duplicated semantics into Java.
> 7. Record a separate future undertaking for definition-driven state-transition execution and retirement of the incumbent hard-coded machinery, sequenced with Saving Grace. Its qualification must demonstrate materially different lifecycles, not merely reproduce the existing nine-lane software-development state machine.
>
> Do not interrupt unrelated release or overhaul work.

*(The dispatcher's requests to the recording session, and its survey
notes relayed from other sessions, followed and are not recorded. "SG-3"
is a part of Operation Saving Grace; "#331" is an issue of the Events
repository; "#69" is Wayfinder pull request 69.)*

## 4. Where it is stated in the reference

| What | Stated on |
|---|---|
| The responsibility allocation, and what is ruled out | [Operational coordination](../architecture/domain/operational-coordination.md#transition-authority) |
| What Events keeps and what it relinquishes; what a progression fact carries | [Decisions and operational history](../architecture/domain/decisions-and-operational-history.md#decisions-and-referrals); [collaboration catalogue](../architecture/domain/collaboration-catalogue.md), X-04 |
| Extraction as a module; exclusions | [Candidate realisations](../architecture/candidate-realisations.md#the-lifecycle-interpreter) |
| The acceptance scenario | [Acceptance scenarios](../architecture/acceptance-scenarios.md), AS-11 |
| The incumbent implementation and the interim arrangement | [Observed implementation](../architecture/observed-implementation.md#transition-authority-incumbent-and-interim) |
| The future undertaking (disposition 7), and the freeze (5) | [Roadmap](../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution) |
| What is decided and what stays open | [Open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing) |
