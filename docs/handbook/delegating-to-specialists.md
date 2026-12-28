---
title: Delegating to specialists
description: Guidance on separating coordination from performance with a dispatcher and specialists - what it buys, what it costs, three distinctions and five working habits.
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Guide
kind: Reference
tags: [handbook, delegation, orchestration, coordination]
related:
  - handbook
  - architecture/domain/work-packages-and-execution
  - architecture/domain/organisational-domain
  - architecture/domain/guarantees
---

# Delegating to specialists

*Guidance. It describes one way of arranging work, not a requirement of the
architecture.* What the architecture says about intended work, attempts and
contributions is on
[Work Packages, attempts and contributions](../architecture/domain/work-packages-and-execution.md);
the identifiers D-24, D-27 and I-07 below are design qualities and semantic
invariants on
[qualities, invariants and guarantees](../architecture/domain/guarantees.md).
This guidance sat on the Work Packages page until the reconciliation of
11 December 2026.

One useful arrangement separates coordination from performance. A
coordinating actor (a dispatcher) holds the Objective, the relevant
context, the allocation decisions, the dependencies, the progression and
the synthesis. Specialists each perform bounded work, with the profile and
the expectations that fit it.

```mermaid
flowchart TD
    O["Operator: Objective and authority"] --> D["Dispatcher: purpose, coordination, synthesis"]
    D <--> R["Researcher"]
    D <--> E["Engineer"]
    D <--> V["Reviewer"]
```

*The three specialists are examples. Separate contexts do not imply
separate places.*

The Architect reports that this often improves focus and reduces the loss
of context, including when work is done in sequence. That is one
practitioner's experience, not a measured finding. The arrangement has
costs:

- **Handover loss:** something the dispatcher knew does not reach the
  specialist, or the reverse.
- **Repeated grounding:** each specialist has to learn again what the work
  is about.
- **Latency and expense:** more sessions, more waiting.
- **Coordination complexity:** allocations, dependencies and reports to
  keep straight.
- **Incomplete or misleading reports:** the dispatcher synthesises from
  what it is told, not from what happened. This is why a report is not
  acceptance.

Three distinctions keep the arrangement honest:

- **Separate contexts are not separate places.** A researcher and an editor
  can each work with a clear head on the same shelf of documents. Whether
  they need separate copies is decided by interference and placement, not
  by their being separate sessions (D-27).
- **Sophisticated is not heavy.** A dispatcher with several specialists is
  sophisticated orchestration. It does not follow that plans, records or
  ceremony are needed in proportion (D-24). A short, evidenced conclusion is
  a complete deliverable; ask for analysis only when it would change a
  decision, and do not add a new process where the existing one serves.
- **Capability is not authority.** Being able to start a specialist does
  not establish authority to delegate arbitrary work or to establish
  further Objectives (I-07). A dispatcher delegates within what was
  delegated to it
  ([decision authority](../architecture/domain/organisational-domain.md#decision-authority)).

This page recommends five habits to dispatchers (**Candidate** guidance).
They keep the arrangement productive rather than busy:

- **Calibrate forecasts against what happens.** Check estimates against
  observed execution: an agent-day is not an engineer-day. Where a bounded
  experiment or implementation is safe and authorised, prefer it to a
  forecast of its difficulty.
- **Delegate outcomes, not sequences.** Hand over the purpose, the relevant
  expectations and the authority; let the specialist settle ordinary
  engineering questions.
- **Commission the undertaking, not the operating manual.** A commission
  conveys what the work is for and who decides, and points the specialist
  to the authoritative material instead of retyping it. A retyped rule
  drifts in the relay and goes stale where it was copied, and a commission
  that substitutes for its sources keeps the specialist from finding
  guidance it was never told about. Pointing leaves the specialist
  responsible for retrieving, understanding and applying that material, in
  proportion to the work; nothing here asks it to prove that it did.
  *Delegate outcomes* is about what to hand over; this habit is about how
  to hand over the knowledge the work needs.

  Pointing does not strip obligations. Where an obligation must not be
  missed, or the specialist may be unable to retrieve its source, the
  commission states the obligation itself briefly, with its source.
  Reading the Architect's ruling on
  [native delivery](../context/architect-disposition-2026-12-16-native-kitty.md),
  D4, as applying to commissions too is the Front Door research's
  interpretation.

  How to write such a commission is reusable operational guidance, and its
  home is Open Packs: the procedure
  [`commission-by-reference`](https://github.com/open-kitty/open-packs/blob/71814e0f1eb17c7c8dcbc2da14cd74ab1759f125/packs/foundation/procedures/commission-by-reference.procedure.yaml)
  in the foundation pack. This page keeps the rationale.

  *The principle reflects the Architect's intended direction
  ([answers of 18 December 2026](../context/architect-answers-2026-12-18-front-door.md#3-wayfinder-79)),
  as first agreed on 17 December 2026 in a relayed disposition kept with
  the [Front Door research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/evidence/source-commissioning-disposition.md).
  The page's standing is unchanged: no approval is recorded under
  [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md),
  so the habit remains **Candidate**.*
- **Report what exists.** Keep apart what is implemented and demonstrated,
  what is merged but unshown, and what is only specified, prototyped or
  unmerged.
- **Start work at the pace it can be finished.** *A trial.* Before
  starting more, ask what limits the flow now: a decision, a review, an
  integration, or nothing. If the new work would only
  join that queue, it can wait, and an idle specialist is not a fault. A
  commission need not start the moment it arrives.
  - Prefer small changes that can land on their own. Take turns on a contested
    page or file, and let independent work run side by side. Overlapping files
    are one sign of dependence, not the only one.
  - Check the current state before instructing. Bring decisions prepared and
    grouped, each complete enough to answer. Send a digest at a milestone, not
    a running commentary.
  - Look again when the limit moves, and keep the review that the change
    needs. A shorter queue is not the goal.

  This is judgement, not a limit on work in progress, a schedule or a measure.
  The Architect endorsed it as a trial, as relayed
  ([source record](../context/architect-disposition-2026-12-28-constraint-aware-delivery.md));
  it draws on Drum-Buffer-Rope, explained there. The reusable operating rules
  for dispatching sessions stay in Open Packs, whose
  [`cloud-session-dispatch`](https://github.com/open-kitty/open-packs/blob/d62f6a765c7a60f15ab2d0adab1b1b80b43ce98f/packs/internal/procedures/cloud-session-dispatch.procedure.yaml)
  sets a limit per repository; this habit does not replace it. The evidence so
  far is
  [two dispatchers' accounts](https://github.com/open-kitty/wayfinder/blob/main/docs/research/constraint-aware-delivery-2026-12/README.md)
  over about two days.

A dispatcher that hands the whole of an allocated Work Package to a
specialist stays responsible for it; the specialist performs an attempt
(**Candidate**).
