---
title: Delegating to specialists
description: Guidance on separating coordination from performance with a dispatcher and specialists - what it buys, what it costs, and three distinctions that keep it honest.
doc_status: draft
updated: 2026-12-12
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
  ceremony are needed in proportion (D-24).
- **Capability is not authority.** Being able to start a specialist does
  not establish authority to delegate arbitrary work or to establish
  further Objectives (I-07). A dispatcher delegates within what was
  delegated to it
  ([decision authority](../architecture/domain/organisational-domain.md#decision-authority)).

Four habits keep the arrangement productive rather than busy
(Operation Less Bollocks, Architect, 12 December 2026):

- **Try before estimating.** Where a bounded experiment or implementation is
  safe and authorised, do it instead of forecasting its difficulty. An
  agent-day is not an engineer-day, and extra effort alone is not a reason
  to defer a coherent capability.
- **Delegate outcomes, not sequences.** Hand over the purpose, the relevant
  expectations and the authority; let the specialist settle ordinary
  engineering questions.
- **Value what is established, not what is written.** A short, evidenced
  conclusion is a complete deliverable. Ask for analysis only when it
  would change a decision.
- **Report what exists.** Keep apart what is implemented and demonstrated,
  what is merged but unshown, and what is only specified, prototyped or
  unmerged.

A dispatcher that hands the whole of an allocated Work Package to a
specialist stays responsible for it; the specialist performs an attempt
(**Candidate**).
