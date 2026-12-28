---
title: "Events 402, undertaking progression and record ownership: the disposition of 25 December 2026"
description: "An undertaking's own recorded progression, its representation, record ownership and durability, applicable definitions, Events' responsibilities and the ledger location."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, disposition, events, progression, mission-level, record]
authors:
  - The Operator, acting as Architect, and the Navigator
related:
  - context/founding-sources
  - context/architect-rulings-2026-12-25-events-ledger-and-write-route
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
  - plans/open-decisions
  - context/architect-rulings-2026-12-25-events-persistence-and-continuity
  - context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence
---

# Events 402, undertaking progression and record ownership: the disposition of 25 December 2026

> [!NOTE]
> **Source record.** A document the Operator pasted, as their own message,
> into the Wayfinder session that wrote this record
> (`session_019C2Tk2cpxGRZRmyxXTGNoq`), on 25 December 2026. It states that
> it is "confirmed by the Operator and Navigator". It answers
> `spec-kitty-events` issue 402. The text inside the block below is the
> document as received, with its last line ("Please continue the
> implementation.") addressed to the session. It hashes to SHA-256
> `13e3c423c2963fe771b5c6a0fa32bb2d728f5c399867d47dbe8fe7838f075c55`
> (UTF-8, one trailing newline). No hash of the original exists.
>
> **The Operator's own record.** As the Root Dispatcher relays it, the
> Operator also recorded the dispositions in a page of their own, "Wayfinder's
> Central Databank page", under "25 December — Mission and work-package
> progression". Neither the Dispatcher nor the recording session can read
> that page, so the two have not been compared.
>
> **Standing.** The Architect's direction, given first-hand in the recording
> session by the Operator, who also holds the Architect role, with the
> Navigator. It applies from the moment it is given
> ([glossary](./glossary.md#authority-and-architectural-knowledge)). It accepts no decision record and approves no page. Not edited to
> track later decisions.
>
> **How it reads with the rulings of the same day.** The four
> [rulings and the answers of 25 December 2026](./architect-rulings-2026-12-25-events-ledger-and-write-route.md)
> came first. Two questions on how they read with this document, and the
> Operator's answers, are recorded there: on D1 against "Every row carries
> `definition`", a suggestion of declared standard values such as
> "user-defined" or "ungoverned"; on E3, "Both: E3 is the default", so an
> in-process binding of the same contract remains admissible.
>
> **What it bears on.** The worklist entries
> [who owns step position](../plans/open-decisions.md#who-owns-step-position),
> which it resolves ("U-1 is resolved"), and
> [the Events write port](../plans/open-decisions.md#the-events-write-port-and-cores-append-module);
> the representation row under
> [who holds the legality of a change of standing](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing);
> and [ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
> §3, which it extends to every scope. It asks that the worklist be
> reconciled with it; that is done apart from this record.

> [!NOTE]
> **Superseded in part** (pointer added on 28 December 2026). The later
> rulings of 25 December 2026 on checkout independence supersede "the
> committed-file placement and Core status Git publication aspects" of
> section C of this disposition, and the "caller-supplied physical ledger
> location in that disposition's section F"; the persistence and continuity
> rulings of the same day name "disposition F" and "disposition C2" among the
> records they supersede. See
> [Events persistence and checkout independence](./architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md)
> and [Events persistence and continuity](./architect-rulings-2026-12-25-events-persistence-and-continuity.md).
> This note is a pointer; the record above is unchanged.

## The disposition, as received

```text
Events #402 — Undertaking progression and record ownership

Disposition: confirmed by the Operator and Navigator, 25 December 2026.

The open questions have been reconciled against Event Horizon, Clockwork, Crossroads, Keystone D8 and our subsequent architectural decisions.

The governing principle remains:

- Charter supplies the definitions.
- Core interprets and executes them.
- Events records what happened.

A — Progression scope and lifecycles

An undertaking has its own lifecycle. Where work packages exist, each has its own lifecycle.

Charter provisions the applicable authored undertaking progression graph and work-package lifecycle graph. Core interprets them independently, respecting any relationships expressly declared in the definition.

- A1: Both scopes possess their own recorded progression.
- A2: An undertaking's position is not derived from its work packages.
- A3: Undertakings without work packages are entirely legitimate.
- A4: A work package progresses through its applicable lifecycle. No separate work-package step mechanism is required without a demonstrated consumer need.

An illustrative undertaking lifecycle might be:

"preparation → ready → doing → concluded"

This is not a mandatory vocabulary, canonical graph or additional abstraction.

Do not introduce a separate phase model merely to accommodate incumbent software-development conventions. Recover the existing Charter Mission Type step graph and lifecycle capabilities first.

Cancellation

An appropriately authorised operator must be able to cancel an active undertaking at any point, without requiring pack authors to declare a cancellation edge from every state.

Core effects the discontinuation; Events records its occurrence.

Cancellation does not undo work already performed, imply fulfilment or rewrite historical facts. No universal authored state named "cancelled" is mandated.

Archival

Archival concerns custody, retention and availability of records. It is not undertaking progression.

Do not introduce "archived" as a lifecycle state. An archived undertaking retains its operational history and outcome.

B — Representation of progression

- B1: Record actual progression facts. The latest recorded destination is a factual projection, not a lifecycle judgement.
- B2: Record the source, destination and triggering event of an actual transition, together with attribution and applicable definition provenance.
- B3: Defer concurrent Mission-level positions until an actual definition and consumer require them.

Distinguish step issuance, progression, reaching the end, acceptance, fulfilment and outcome. None automatically implies the others.

Events may retrieve recorded positions. It does not determine the appropriate position or next action.

C — Record ownership and durability

- C1: Mission and work-package progression belong to the undertaking's coherent operational history. This does not require merging the existing physical ledger files.
- C2: A fresh clone must reconstruct its operational standing from the authoritative history it received. Clone-local runtime state is a reconstructible cache.
- C3: A run identifies an execution or attempt within an undertaking. Restarting an executor must not implicitly reset the undertaking's progression.
- C4: Retain existing supported record placement. The broader custody and placement decisions need not block this work.

The confirmed 23 December ruling remains applicable: authoritative Mission progression belongs in the committed "mission-events.jsonl".

Service-backed recording does not transfer Git commit or publication responsibilities to Events.

D — Applicable definitions

- D1: Progression under an executable definition carries its actual definition identity and revision. Do not fabricate definition references for legitimate definition-less operations.
- D2: Preserve recorded-definition continuity. A different definition may be adopted only through an authorised change that preserves historical provenance. Do not silently reinterpret previous events.
- D3: Core determines whether the authored conditions for progression are satisfied.
- D4: An authored backward transition or reopening is ordinary lifecycle progression. Exceptional overrides remain a separate concern.

Events does not consult Charter to evaluate transitions.

E — Events responsibilities and service integration

- E1: Retain structural validation, identity, attribution, ordering, correlation, idempotency, concurrency, durable append, retrieval and record-level continuity checks.
- E2: A previous-event identifier or expected-tail precondition is legitimate where required by a real consumer. Scope it to the relevant progression or resource. Do not introduce a mandatory global event chain.
- E3: Mission-level recording is performed through the intended Events service and generated client once the route is available. Retire competing Core append machinery when its consumers have transferred and its legitimate guarantees are recovered.
- E4: Serve progression history and useful factual projections, including the latest unambiguous recorded position. Report inconsistencies without adjudicating conflicting operational outcomes.

Do not calculate lifecycle legality, methodological completion, recommended actions or undertaking status from work-package states.

F — Ledger location and #404

The caller supplies the ledger location within the service's authorised storage boundary.

Events must not discover its records by interpreting Core's directory conventions, "meta.json", or Git topology.

The lock protects the actual ledger resource, not an incidental representation of Core's workspace arrangement.

The reported read-side correction in #387 is consistent with this direction. Preserve the existing coordination with #404 for the residual write-side work. Do not duplicate the remediation.

Implementation direction

Proceed with #402 on this basis.

Use S1b's actual consumer requirements and recover existing event contracts before introducing new ones. Add only the representation required to record and retrieve genuine undertaking-level progression.

Coordinate with the Core rebuild session so that S6 demonstrates:

- Actual execution of an unfamiliar Charter-provisioned undertaking.
- Mission-level progression without work packages.
- Durable recording and retrieval through Events.
- Recovery of the undertaking's position from its authoritative history in a fresh clone.

Where work packages exist, demonstrate that their progression remains independent of Mission progression.

Reconcile these dispositions with Wayfinder's existing open-decisions register. U-1 is resolved; broader placement, exceptional overrides and concurrent progression remain deferred.

No additional research programme, universal phase model, compatibility layer, storage system or speculative release prerequisite is commissioned.

The distinction between recording progression and deciding progression applies equally at every scope.

Please continue the implementation.
```
