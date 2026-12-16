---
title: "ADR-0007: Core executes work and consumes established governance"
description: "Proposed. Core executes, coordinates and delivers natively; Mission Types are authored, offered and established elsewhere; three provider situations stay distinguishable."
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
  - ref: context/architect-closeout-2026-12-16-bring-down-the-house
    note: Source record naming D-1, D-1a, D-3 and D-10 as agreed direction. Typed to the session directly. Instructs no acceptance.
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

Revised the same day after the
[research closeout](../context/architect-closeout-2026-12-16-bring-down-the-house.md),
which names "the agreed D-1, D-1a, D-3 and D-10 direction" and asks that
the proposed records distinguish "accepted direction from outstanding
implementation and release decisions". Section 6 of the Decision does
that.

**This record is not Accepted and carries no approval.** Three source
records give the direction it restates. One was relayed by a dispatching
session and two were typed to the preparing session. They agree, and the
closeout calls the direction agreed. None of them instructs that this
record be marked Accepted, and approval of a record is the Architect's
explicit act
([ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md)).
Until that instruction is given and recorded, the accepted records this
one touches read as they did.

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

[Operation Bring Down the House](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/README.md)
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

The correction gives Core the fourth. This record proposes the fifth as
well, on the strength of D-3's "Core delivers applicable guidance through
native mechanisms". "Relocation may be a useful
evolutionary intervention, but it is not evidence of correct architectural
allocation."

### 1a. What Core executes with no provider established (D-1a)

Agreed direction, named in the
[closeout](../context/architect-closeout-2026-12-16-bring-down-the-house.md)
and not restated there. The wording below is the research record's, which
was the only formulation on record when the closeout named it; **it awaits
the Architect's confirmation or replacement**:

> With no provider established, Core executes pack material present in
> the installation or project, read directly in the packs contract's
> format, with no layering and no selection: what is present is what is
> available. Which packs are present is product composition, outside Core.

The two alternatives the research record set beside it (Core executes
nothing without a provider; Core carries one minimal workflow of its own)
are in Alternatives considered.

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
  calls it "[the Architect]'s preferred prospective direction", to be included
  "if the experimental evidence and transition assessment support that
  decision", and says "the final release decision remains with the
  [the Architect]".
- **Any implementation.** "Production demolition, implementation landing
  and release publication are not authorised."
- **The other open decisions of the research record** (D-1b, D-3a, D-2,
  D-4 to D-9, D-11).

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

### 6. Accepted direction, and what is outstanding

| | Standing | Source |
|---|---|---|
| D-1, Core's responsibility (section 1) | Agreed direction | Correction; closeout |
| D-1a, execution with no provider (section 1a) | Agreed direction; wording awaits confirmation | Closeout (named); research record (wording) |
| D-3, three provider situations (section 2) | Agreed direction | Extension; closeout |
| D-10, one evolving line (section 3) | Agreed direction | Extension; closeout |
| Charter integration in stable 4.0.0 | **Outstanding release decision.** [The Architect]'s | Extension |
| Any implementation | **Outstanding.** Not authorised by these records; taken forward by Operation Saving Grace | Extension; closeout |
| Acceptance of this record | **Outstanding.** The Architect's explicit act | ADR-0001 |
| ADR-0004 A4 against the 4.0.0 direction | **Outstanding reconciliation.** The Architect's | Section 5 |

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

- D-1a keeps a reader of pack material in Core. Kept small it is input
  parsing. Allowed to grow layering or selection, it re-creates an
  offering inside Core.
- No Charter release can read current packs. A release direction that
  depends on Charter depends on Charter's release cadence.
- Proportionate delivery of guidance is a principle with no demonstrated
  realisation.

## Not decided here

The open decisions of the research record, section 7: D-1b, D-3a, D-2,
D-4 to D-9 and D-11. The release and implementation decisions of section
6.

## Alternatives considered

### Core owns process definition (the first D-1)

Proposed by the research session on the strength of the removal
experiment and rejected by the correction: the experiment shows the
machinery separates from governance, not that Core should own it.

### With no provider, Core executes nothing, or its own minimal workflow

The two alternatives to D-1a. The first makes coordinating a Mission
require a provider, which narrows "independently useful" to Core's
work-package, lane, review and consolidation machinery. The second gives
Core a second representation of process, however small. The removal
experiment showed the executor needs only a readable definition, which is
what D-1a supplies.

### Refuse every command when an established provider is unavailable

Simple, and contradicts "an unavailable provider should not unnecessarily
prevent unrelated operations". The experiment shows only the hand-offs
need to ask.

### Keep a resolver in Core as a fallback

A second governance authority, excluded by the commission, the extension
and Charter's ADR-0011.

## References

- [Operation Bring Down the House, findings](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/findings.md)
  and [extension](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/extension.md).
- Charter ADR-0011, ADR-0084, ADR-0086, ADR-0088, in
  `open-kitty/spec-kitty-charter` at `7c0ff2f`: evidence of Charter's own
  decisions, not Wayfinder architecture.
