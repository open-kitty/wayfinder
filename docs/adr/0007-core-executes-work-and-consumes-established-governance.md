---
title: "ADR-0007: Core executes work and consumes established governance"
description: "Proposed. Core's responsibility is operational interpretation, execution, coordination and native delivery; Mission Types are authored, offered and established elsewhere; three provider situations stay distinguishable; the replacement is done on one evolving line."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: ADR
kind: ADR
tags: [core, charter, open-packs, mission-type, governance, release, authority]
related:
  - ref: context/architect-direction-2026-12-16-bring-down-the-house-extension
    note: Source record for D-3 and D-10, and for D-1 as first restated. Relayed; not confirmed in a public record.
  - ref: context/architect-correction-2026-12-16-bring-down-the-house-d1
    note: Source record for D-1 as corrected. Typed to the session directly; not confirmed in a public record.
  - research/operation-bring-down-the-house/extension
  - research/operation-bring-down-the-house/findings
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0006-component-contracts-and-semantic-authority
  - context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout
---

# ADR-0007: Core executes work and consumes established governance

## Status

Proposed.

Prepared on 16 December 2026 by the session running Operation Bring Down
the House, as the reconciliation the
[experimental extension](../context/architect-direction-2026-12-16-bring-down-the-house-extension.md)
asks for ("Reconcile relevant architectural decision records, clearly
distinguishing agreed direction from prospective implementation and
release decisions").

**This record is not Accepted and carries no approval.** Its Decision
section restates direction given in two source records. One was relayed by
a dispatching session and one was typed to the preparing session; neither
is yet confirmed by the Architect in a public record. Approval is the
Architect's act alone
([ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md)).
Until then the passages below are direction *as recorded in those
sources*, and the accepted records they touch read as they did.

## Context

Core carries its own governance machinery: a Python package of about
65,000 lines that resolves, activates, compiles and renders governance,
with about 20,000 more lines around it. The Charter service is the
intended authority for the same responsibilities
([ADR-0004](./0004-core-adapts-to-the-intended-charter-and-events-contracts.md)
A1, [ADR-0006](./0006-component-contracts-and-semantic-authority.md) §3).
The closeout of 14 December set the first increment (establish in
Charter, consult from Charter, deliver to operational consumers), required
one unambiguous provider per project, and left adoption of Charter as a
product dependency to a later decision.

[Operation Bring Down the House](../research/operation-bring-down-the-house/README.md)
then ran the removal. Its evidence, in one paragraph: with the machinery
deleted, Core coordinates a whole Mission with no provider; with First
Contact's adapter and a small integration it does the same with Charter's
answer in the prompts; the three provider situations can be told apart by
one tracked file; the latest Charter release cannot read current packs;
and most of what the first pass kept as "Core's process definition" is
offering, acquisition, composition and establishment work bound to a
format Open Packs no longer authors.

Three questions were open and received direction on 16 December: who owns
process definition (D-1), what Core does when a provider cannot be asked
(D-3), and on which line and for which release the replacement is done
(D-10).

## Decision

### 1. Core's responsibility (D-1, as corrected)

Agreed direction, from the
[correction](../context/architect-correction-2026-12-16-bring-down-the-house-d1.md):

> Mission Types are not intrinsically Core's responsibility. Core's
> responsibility is the operational interpretation, execution and
> coordination of work.

Five responsibilities are distinguished, and assets are allocated by them,
not by where a module sits or by what Core happens to consume, distribute
or require today:

1. Authored Mission Type definitions and reusable process material.
2. Offering, discovery and distribution of that material.
3. Establishment, selection and contextual applicability.
4. Operational interpretation and execution.
5. Native delivery of relevant material to actors and harnesses.

Core holds the fourth and the fifth. "Relocation may be a useful
evolutionary intervention, but it is not evidence of correct architectural
allocation."

### 2. Governance provider availability (D-3)

Agreed direction, from the
[extension](../context/architect-direction-2026-12-16-bring-down-the-house-extension.md):

| Situation | Intended behaviour |
|---|---|
| No provider established | Core operates normally without external governance. |
| Established provider responds | Core delivers applicable guidance through native mechanisms. |
| Established provider unavailable | Core explicitly reports unavailability. Continuation depends on the applicable obligation and operation. |

"Provider unavailability must not silently become absence of established
governance. Conversely, an unavailable provider should not unnecessarily
prevent unrelated operations. No shadow resolver, internal fallback
governance engine, compulsory external governance or unnecessary central
mediation."

### 3. Evolutionary strategy (D-10)

Agreed direction: one evolving product line, ordinary topic branches,
coherent capability replacement, no long-lived successor branch. Charter
keeps its independent utility; inclusion in the product composition does
not imply compulsory use or central mediation.

### 4. What is prospective, and not decided by this record

- **That Charter integration is part of stable 4.0.0.** The extension
  calls it "the Captain's preferred prospective direction", to be included
  "if the experimental evidence and transition assessment support that
  decision", and says "the final release decision remains with the
  Captain".
- **Any implementation.** "Production demolition, implementation landing
  and release publication are not authorised."
- **What Core executes when no provider is established** (D-1a of the
  research record), and the other open decisions listed there.

### 5. How the accepted records read with this direction

- **ADR-0004 A1** ("Core is the adapting consumer") is unchanged, and
  sections 1 and 2 above say what consuming means.
- **ADR-0004 A4** says "No additional service integration is to be
  introduced into Legacy merely to satisfy the successor architecture."
  The prospective direction of section 4 would place Charter integration
  on the line that releases 4.0.0. If that direction is taken, A4 needs
  the Architect's reconciliation: either the integration is no longer
  "merely to satisfy the successor architecture", or A4 is amended. This
  record does not resolve it and does not edit ADR-0004.
- **ADR-0006 §3** ("Intended authority is not operational authority")
  is unchanged. The per-project pointer of the research record is one way
  to make the transition of authority explicit project by project.
- **The closeout of 14 December**, which leaves adoption of Charter as a
  product dependency to "an explicit subsequent Architect decision", is
  unchanged. Section 4 is that decision still pending.

## Consequences

### Positive

- One statement of what Core is for in this area, against which the
  retained code can be judged.
- "Core useful without Charter" and "governance is Charter's" stop
  pulling against each other at the level of principle.
- A governed project can tell a broken provider from an absent one, which
  the incumbent does not.

### Negative

- Core's executor needs an adapter from the authored Mission Type format
  to what it runs on. Nobody has written it.
- Core's distribution loses intellectual material that no pack carries
  yet.
- A governed Core takes a runtime dependency on a service it does not
  start.

### Risks

- With Mission Types not Core's, what an ungoverned Core executes is
  undecided. A wrong answer either re-creates an offering inside Core or
  makes "independently useful" hollow.
- No Charter release can read current packs. A release direction that
  depends on Charter depends on Charter's release cadence.
- Proportionate delivery of guidance is a principle with no demonstrated
  realisation.

## Not decided here

The open decisions of the research record, section 7: D-1a, D-1b, D-3a,
D-2, D-4 to D-9 and D-11.

## Alternatives considered

### Core owns process definition (the first D-1)

Proposed by the research session on the strength of the removal
experiment and rejected by the correction: the experiment shows the
machinery separates from governance, not that Core should own it.

### Refuse every command when an established provider is unavailable

Simple, and contradicts "an unavailable provider should not unnecessarily
prevent unrelated operations". The experiment shows only the hand-offs
need to ask.

### Keep a resolver in Core as a fallback

A second governance authority, excluded by the commission, the extension
and Charter's ADR-0011.

## References

- [Operation Bring Down the House, findings](../research/operation-bring-down-the-house/findings.md)
  and [extension](../research/operation-bring-down-the-house/extension.md).
- Charter ADR-0011, ADR-0084, ADR-0086, ADR-0088, in
  `open-kitty/spec-kitty-charter` at `7c0ff2f`: evidence of Charter's own
  decisions, not Wayfinder architecture.
