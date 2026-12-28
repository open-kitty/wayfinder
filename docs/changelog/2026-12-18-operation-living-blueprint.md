---
title: "Operation Living Blueprint: discover the capability before building it"
description: "A handbook pattern, ADR-0009 (accepted), the commission and the Architect's confirmation as a source record, and the Cloud Kitty coordination evidence."
doc_status: active
updated: 2026-12-18T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [handbook, pattern, adr, agentic-learning-scaffold, agentic-reasoning-scaffold, living-blueprint]
related:
  - handbook/discover-before-building
  - adr/0009-discover-the-operational-capability-before-its-software-realisation
  - context/architect-commission-2026-12-18-living-blueprint
---

# 2026-12-18 — Operation Living Blueprint: discover the capability before building it

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. The work was commissioned by [the Architect], with [the
> Architect's delegate] as liaison, and relayed by the Cloud Kitty Root
> Dispatcher.

## Handbook

- **[Discover the capability before building it](../handbook/discover-before-building.md)**,
  a new page. It sets out the operational variation of an earlier pattern
  of [the Architect]'s. The commission names that pattern the Agentic
  Learning Scaffold, and a relayed account the Agentic Reasoning Scaffold.
  The page covers it under the principle "Discover the operational
  capability before committing to its software realisation". In the
  variation, an agent provisionally realises a capability with guidance
  and existing tools; what real work teaches is kept; and any durable or
  software realisation is decided from that. The page covers context,
  problem, forces, the seven steps (not phases), heuristics, consequences, limitations,
  examples, counterexamples, five distinctions and the neighbouring
  patterns. Recommended practice; Candidate.

## Decisions

- **[ADR-0009](../adr/0009-discover-the-operational-capability-before-its-software-realisation.md)**,
  Accepted by the Architect on 18 December 2026. It records the decision to recommend the commission's seven
  steps as architectural practice, grounded in ADR-0005: agent-performed
  realisations of coordination responsibilities are accommodated without
  compulsory mediation by an orchestration service; no directive,
  enforcement or mandatory phase. It does not approve the handbook page.

## Context

- **[Operation Living Blueprint: commission, as relayed, and confirmation](../context/architect-commission-2026-12-18-living-blueprint.md)**,
  a source record: the relayed commission, and the Architect's first-hand
  answer approving use of the pattern, with six directions from [the
  Architect's delegate]. The directions are applied across the pages:
  the lineage is kept, step 7 is a contextual decision, the landing
  arrangement and the relay burden are recorded as directed, and the
  closing line is kept as an epigraph. The Architect then gave the final
  confirmation, and ADR-0009 is Accepted.

## Glossary

- **Agentic Reasoning Scaffold** (also *agentic proxy*), with the
  commission's name for it and the operational variation, added to the
  candidate patterns.

## Research added

- **[Operation Living Blueprint](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-living-blueprint-2026-12/README.md)**,
  kept with the research evidence and not published on the site. It
  records how the Root Dispatcher and Lander sessions carried out
  coordination in Cloud Kitty, with what worked, what failed, what each
  failure became and what remains, including that landings go through the
  operator's account under a review bypass. Mostly relayed, with what
  GitHub records checked. It does not show event-mediated coordination.
  It also records the review squad's findings and their disposition.

## Review at landing

A review squad from the landing session (procedure
adversarial-squad-deployment; reviewer-renata, with architect-alphonso as
the opposed lens on authority) read the change on 18 December 2026. The
Architect confirmed ADR-0009's acceptance as theirs in the landing session
on 18 December 2026; the landing comment on the pull request records it,
with the preparing session in which the earlier answers were given. This
section approves nothing.

Folded in:

- The handbook page's related note no longer says how its approval
  "would be" recorded.
- The research page no longer describes a "(proposed)" navigation label
  that the ADR-0009 entry does not carry.
- The `updated` dates of the founding sources and the handbook hub,
  which this change edits, are brought to 18 December 2026.

Questions for the Architect:

- ADR-0009's Decision says the provisional realisations "are not
  'native' in the harness-adaptation sense of UCap-29", where the
  commission asked to "accommodate these native realisations". Is that
  reading of the commission's word intended?
- ADR-0009's related note still says "how its approval would be
  recorded"; the record is accepted, so the lander left it.
- The glossary row for the Agentic Reasoning Scaffold sits under
  "Patterns and anti-patterns", whose introduction says none is
  established, while ADR-0009 now records the pattern as accepted
  practice. Move, label, or reword the introduction?
- Does a confirmation recorded in a pull request's own change satisfy
  ADR-0001 §2's "in the pull request that introduces them" in general,
  or only here?

