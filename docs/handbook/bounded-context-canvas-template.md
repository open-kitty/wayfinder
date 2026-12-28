---
title: Bounded context canvas template
description: A reusable canvas for describing one candidate bounded context, for the day one is drawn. No bounded context is established today.
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Guide
kind: Reference
tags: [bounded-context-canvas, template, handbook]
related:
  - handbook
  - handbook/design-from-the-problem
  - architecture/logical-architecture
  - context/strategic-domain-design-brief
  - adr/0001-architectural-authority-and-knowledge-lifecycle
sidebar:
  order: 7
---

# Bounded context canvas template

> [!NOTE]
> **A template, not a canvas, and not architecture.** No bounded context is
> established in the reference today
> ([semantic boundaries](../architecture/logical-architecture.md#semantic-boundaries)).
> This page is kept for the day one is drawn. Until then nothing has to be
> filled in, and filling it in decides nothing.

## When to use it

Use the canvas when the Architect and an adviser decide to draw a bounded
context: a boundary inside which one model and its language hold. That
comes after the domain concerns and their collaboration are understood
([design from the problem](./design-from-the-problem.md)). A domain concern
is not yet a bounded context, and naming one builds nothing.

The canvas asks thirteen questions of one candidate, in a fixed order. It
is a way to find out what is not yet known about a boundary. An empty
section is a finding. The sections follow, each with one line saying what
belongs there. [How to use this template](#how-to-use-this-template) is at
the foot of the page.

The template adapts the
[DDD Crew Bounded Context Canvas](https://github.com/ddd-crew/bounded-context-canvas).
Its section list, order and headings follow item 3 of the Architect's
[assignment](../context/strategic-domain-design-brief.md) of 2026-11-29;
only "Purpose and strategic classification" is split into two headings. The
one canvas drawn so far, Mission Coordination, described a lifecycle
interpreter as a context. It is kept as written in the
[founding solution architecture](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md)
record and is not current.

## Purpose

*Why the context exists, in one or two sentences, without naming a mechanism.*

## Strategic classification

*Core, supporting or generic capability, always marked as a candidate until approved.*

## Domain role

*The role the context plays, in a few words, for example coordination or enforcement.*

## Owned concepts and ubiquitous language

*A table of the concepts this context owns. Say which kind of ownership is meant: authority over a meaning, a logical responsibility or allocation to a component. They are different things ([authority over meanings and contracts](../architecture/logical-architecture.md#authority-over-meanings-and-contracts)). Columns: Concept, Meaning. Link the [glossary](../context/glossary.md) entry when it defines that exact term. Otherwise write "named, not defined". Never define a term here.*

## Decision authority

*What this context alone decides, and on what basis.*

## Inbound communication

*A table of what other contexts or actors send in. Columns: Message, Counterpart. Write "Not yet stated" for a counterpart nobody has named. If no message has a named counterpart, use the Message column alone and end the table with a row that says so.*

## Outbound communication

*A table of what the context sends out. Columns: Message, Counterpart. Same rule as inbound.*

## Business rules and candidate guarantees

*A table. Columns: Kind, Statement. Kind is "Business rule" or "Candidate guarantee". A candidate guarantee is a candidate. The kinds of guarantee are told apart on [qualities, invariants and guarantees](../architecture/domain/guarantees.md#kinds-of-statement); who ratifies one is [open](../plans/open-decisions.md#which-existing-guarantees-are-supported).*

## Explicit exclusions and non-responsibilities

*A list of what the context does not do. Exclusions are as binding as responsibilities, so state them.*

## Assumptions

*What the canvas takes for granted and has not verified.*

## Boundary verification and observable acceptance

*How anyone could observe that the boundary holds. Link an acceptance scenario once one exists.*

## Open design questions

*A list of the questions the Architect and an adviser must still answer. Do not answer them here.*

## Related architectural decisions and source records

*A list of the ADRs, open decisions, rulings, remaining uncertainties and source records this canvas depends on or came from.*

## How to use this template

- This section is guidance. Leave it out of a copied canvas.
- Copy the section headings into a new page of the architecture reference. Where canvases live is settled when the first one is drawn; the folder that held the earlier canvas was retired. Open the page with what the context is, then its view: *View: bounded contexts.*
- Fill only what is known. Write "Not yet stated" for the rest. An empty section is honest. An invented one is not.
- Keep the section headings and their order unchanged. The site shows a page with these headings as panels, from a stylesheet alone ([`site/src/styles/canvas.css`](https://github.com/open-kitty/wayfinder/blob/main/site/src/styles/canvas.css)). A renamed heading drops the page to a plain stacked layout, which still reads correctly. This page has the headings, so the site may show it as panels too.
- Put one block (one paragraph, one table or one list) under each heading, so each panel stays whole.
- A canvas is a candidate until the Architect approves it under [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).
- One canvas describes one candidate context. A candidate subdomain is not yet a bounded context.
- Do not complete a canvas without the Architect.
