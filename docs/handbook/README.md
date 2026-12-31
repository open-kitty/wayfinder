---
okf_version: "0.2"
title: Design handbook
description: How the Architect and an adviser develop the intended architecture - designing from the problem, reasoning with evidence, distinctions to preserve and how design sessions work.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Guide
kind: Hub
agent:
  priority: 0.9
---

# Design handbook

The handbook explains how the Architect and an adviser develop the intended
architecture: the way of working and the reasoning habits. It describes how
we design. It adds no procedure. It was prepared from the Architect's
[brief of 2026-12-01](../context/architect-brief-2026-12-01-design-handbook.md).

## Four different things

How we design, what we have designed, what we have decided and what we have
observed are four different things. Keep them apart when reading and when
writing; the [index](../README.md#four-different-things) says where each one
lives. Something observed does not become designed by being written down, and
something designed does not become decided by being published.

## Pages

1. [Design from the problem](./design-from-the-problem.md) — meaning before
   mechanism; domain before responsibilities; iteration, not stage gates.
2. [Reasoning and evidence](./reasoning-and-evidence.md) — seven kinds of
   statement, and why a difference between them is not automatically a defect.
3. [Distinctions to preserve](./distinctions.md) — conceptual distinctions
   to keep during elaboration, and the diagram that relates Objective,
   Undertaking, coordination arrangement, Mission Type, applicable
   governance and fulfilment.
4. [Design sessions](./design-sessions.md) — the working approach, and the
   retired question catalogue and discussion agenda, kept as history.
5. [Architectural approach and evolutionary assessment](./evolutionary-assessment.md)
   — from problem domain to deployed service; a capability need not mean new
   software; seven evolutionary alternatives, assessed with attention to bias.
6. [Failure patterns](./failure-patterns.md) — Historical Calcification, and
   the related patterns it must not be confused with; erosion while
   structure changes, with three guardrail ideas; the three fidelities.
7. [Bounded context canvas template](./bounded-context-canvas-template.md)
   — a reusable canvas for the day a bounded context is drawn. None is
   established today.
8. [Delegating to specialists](./delegating-to-specialists.md) — a
   dispatcher and specialists: what the arrangement buys, what it costs,
   and three distinctions that keep it honest.
9. [Discover the capability before building it](./discover-before-building.md)
   — the operational variation of the Agentic Reasoning Scaffold: realise a
   capability with an agent, guidance and existing tools, learn from real
   work, then decide what to build, if anything.

## Why orientation matters

A contributor needs to know not only what they are trying to accomplish but
also what must remain true while accomplishing it. Whether a lack of that
orientation explains recurring architectural compromise is a working
hypothesis under research, not a finding; see
[architectural coherence under distributed execution](https://github.com/open-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md).

## What the handbook reuses

It does not restate these; it points to them.

| Subject | Home |
|---|---|
| Architectural principles | [Principles](../context/principles.md) |
| The seven-step elaboration model and its diagram | [Architectural elaboration](../plans/architectural-elaboration.md) |
| Scope, authority and architectural views | [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md) |
| Who approves, and how | [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) |
| The question catalogue for design sessions (retired, history) | [Design session companion](../plans/design-sessions.md) |
| The questions the Operation Rosetta research raised | [Synthesis, section 7](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/00-synthesis.md), with the retired [discussion agenda](../plans/discussion-agenda.md); what is open now is on the [worklist](../plans/open-decisions.md) |
| Where semantic boundaries stand | [Logical architecture](../architecture/logical-architecture.md#semantic-boundaries) |
