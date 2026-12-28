---
title: Architectural elaboration
description: The order of architectural elaboration, from domain decomposition to assurance, as design dependencies and priorities, not phase gates.
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Plan
kind: Planning
tags: [elaboration, priorities]
sidebar:
  order: 1
related:
  - ref: context/strategic-domain-proposal
    note: Section 7 gives this model.
  - ref: context/architect-rulings-2026-11-29
    note: Section 4 gave the earlier five-step model, now superseded.
  - ref: context/architect-response-2026-11-29-strategic-design
    note: Rulings C-02, C-03 and C-18 on this model.
  - plans/design-sessions
  - plans/strategic-design-conflicts
  - plans/open-decisions
  - plans/elaboration-inputs
  - architecture/quality-attributes
  - architecture/invariants
---

# Architectural elaboration

*Plan.*

This page gives the order in which the intended architecture is worked out:
seven steps, from domain decomposition to assurance, and which step depends
on which. Design starts with understanding the problem and what coordination
means. Allocating responsibilities and deciding implementation follow from
that understanding and do not define it.

The model is the Architect's and an adviser's. The diagram is the Mermaid source of
section 7 of the
[strategic domain decomposition proposal](../context/strategic-domain-proposal.md),
used exactly, as the
[assignment](../context/strategic-domain-design-brief.md) (item 4) instructs.
It replaces the five-step model of the
[rulings](../context/architect-rulings-2026-11-29.md) §4, given earlier the
same day: "The revised seven-step architectural elaboration model supersedes
the earlier five-step model." (ruling C-02,
[response](../context/architect-response-2026-11-29-strategic-design.md) section 3).

The [strategic direction](./strategic-direction.md) of 2026-12-01 adds that
practical experience informs this elaboration, and that Wayfinder's guidance
accompanies engineering work and is not a prerequisite for it. The design
handbook places this model in the wider design method:
[design from the problem](../handbook/design-from-the-problem.md).

```mermaid
flowchart TD
    DOM["Domain decomposition<br/>Concerns and ubiquitous language"]
    DEF["Mission definition<br/>Configurable lifecycles and contracts"]
    SEM["Coordination semantics<br/>Transitions, guards, actions and evidence"]
    EXE["Execution and outcomes<br/>Delegation, events and recovery"]
    CTX["Context boundaries<br/>Models, authority and collaboration"]
    LOG["Responsibility allocation<br/>Logical architecture and contracts"]
    ASS["Architectural assurance<br/>Invariants and observable acceptance"]
    DOM --> DEF
    DOM --> CTX
    DEF --> SEM
    SEM --> EXE
    SEM --> CTX
    EXE --> CTX
    CTX --> LOG
    LOG --> ASS
    ASS -. Refine .-> DOM
    ASS -. Refine .-> SEM
```

Solid arrows are primary design dependencies. Dashed arrows are feedback.
"Principles, quality attributes, and established invariants remain cross-cutting
guidance, regardless of whether they are explicitly drawn." (ruling C-02). The
diagram does not draw them.

## How to read it

- **Design dependencies and priorities, not phase gates.** "This is a design
  dependency and prioritisation model, not a mandatory phase-gated process."
  Work may proceed iteratively, and a discovery in one area may inform another.
- **Assurance informs earlier design; it is not postponed until the end.** The
  two "Refine" edges return from assurance to domain decomposition and to
  coordination semantics.
- **Guidance runs throughout.** The [principles](../context/principles.md),
  the candidate [quality attributes](../architecture/quality-attributes.md) and
  the [invariants](../architecture/invariants.md) inform every step, drawn or
  not.
- **Context boundaries have three inputs.** They follow from domain
  decomposition directly, and from coordination semantics and from execution and
  outcomes. Which boundaries can be drawn early is a question in the
  [discussion companion](./design-sessions.md#questions-the-proposal-raises).
- **Incompleteness is permissible. False claims of completeness are not.**
  Draft knowledge is expected to change as understanding develops.

## Where the steps stand now

The step names predate the Architect's direction of 11 December 2026 and
the reconciliation of the reference that followed. "Mission definition" and
"coordination semantics" describe one candidate design, now on
[candidate realisations](../architecture/candidate-realisations.md); the
current account of how work is coordinated starts at the
[domain architecture](../architecture/domain/README.md). Undecided matters
are on the one [worklist](./open-decisions.md). The next step is solution
design from the reconciled reference.

## Priorities

"Begin with domain decomposition and the meaning of a Mission, leading into
coordination semantics. These are design priorities and dependencies, not
mandatory sequential gates." (ruling C-03, [response](../context/architect-response-2026-11-29-strategic-design.md) section 3). The
first design session asks "What exactly is a Mission, independently of the
system that coordinates it?"
([discussion companion](./design-sessions.md#the-first-session)). The rulings
of the inception review ask to "Address D-06, D-07, and D-08 in the context of
a coherent coordination model rather than as isolated administrative decisions"
([rulings](../context/architect-rulings-2026-11-29.md#4-architectural-elaboration),
section 4). D-06 to D-08 are identifiers of the earlier register; their text
is at
[revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/plans/open-decisions.md),
and what became of each is in the
[question triage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/question-triage.md).

## Inputs from the inception review

The inception review made observations about design that is not done yet. They
are not defects. [Elaboration inputs](./elaboration-inputs.md) keeps them as
historical review material, grouped by the five steps of the superseded model;
they are not regrouped, so that references to them keep working (ruling C-18:
"Preserve historical review material and avoid unnecessarily breaking existing
references").
