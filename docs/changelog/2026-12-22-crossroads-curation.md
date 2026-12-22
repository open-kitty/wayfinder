---
title: "Operation Crossroads curated into the reference"
description: "Operation Crossroads and the dispositions of 22 December reconciled with the reference: the definition chain, the next work, the qualification correction, a synthesis."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Changelog
kind: Changelog
tags: [reconciliation, crossroads, definition-driven, charter, core, qualification]
related:
  - context/architect-disposition-2026-12-22-crossroads
  - architecture/domain/operational-coordination
  - architecture/observed-implementation
  - plans/roadmap
  - plans/open-decisions
---

# 2026-12-22 — Operation Crossroads curated into the reference

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page added or changed is a draft, and no decision record
> changes status.

## Source record added

- **[Operation Crossroads: the dispositions of 22 December 2026 and the curation commission, as relayed](../context/architect-disposition-2026-12-22-crossroads.md)**.
  The handover written by [the Architect's delegate] after Crossroads, as
  relayed and endorsed by the Operator: Q1 and Q2 disposed, Q3 to Q11
  given handling directions, and the qualification correction. With it,
  the Operator's authorisation of this curation, and the Architect's
  rulings of the same day on Charter issue 434, as relayed.

## Ruling recorded, later the same day

- **[Lifecycle outcomes and executable capabilities: the Architect's ruling](../context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md)**,
  given first-hand to the Custodian Lab dispatcher and relayed. Terminal
  outcomes are optional and author-defined, and no universal vocabulary
  is mandated. Existing template, asset and guard kinds are recovered
  before new ones. Core's methodology-neutral primitives are invoked only
  by the authored definition. Trust and execution-authority decisions
  still apply. It is reflected in
  [supply, consumption and recording](../architecture/domain/operational-coordination.md#supply-consumption-and-recording),
  the [worklist entry](../plans/open-decisions.md#questions-left-by-operation-crossroads)
  and the [next work](../plans/roadmap.md#after-crossroads-the-next-work).
  The Crossroads source record also notes the original handover file,
  found later, with its diagram.

## Diagrams drawn with PlantUML, at the Operator's request

- The ruling's elaboration is kept as a
  [Markdown rendering](../context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md#the-elaboration-rendered-from-the-original),
  not as a PDF. Its two illustrations are redrawn as PlantUML sources with
  their generated SVGs beside them.
- **The site now draws diagrams at build time.** The `docs-build` job runs a
  self-hosted PlantUML server, pinned by digest, and installs Playwright's
  Chromium. Doc Kitty's build mode draws PlantUML and Mermaid as inline SVG.
  Mermaid moves to build mode with it, because the toolkit has a single mode
  for both. The job also checks that each committed SVG matches its `.puml`
  source. Local instructions are in
  [CONTRIBUTING](https://github.com/open-kitty/wayfinder/blob/main/CONTRIBUTING.md#diagrams).

## Reference reconciled

- **[Supply, consumption and recording](../architecture/domain/operational-coordination.md#supply-consumption-and-recording)**:
  a new subsection that draws the whole chain once, from the authored
  definition through Charter and the executor to Events and readers, with
  the holder and deciding record of each link. It keeps a work-package
  lifecycle apart from an undertaking's own progression and completion.
  The evolutionary sequence and "Still open" carry dated notes.
- **[Historical implementation evidence](../architecture/observed-implementation.md#definition-supply-and-consumption-after-saving-grace)**:
  the Crossroads observations at Core `e7ad884e` as evidence. Four rows were
  rechecked at Core `9d9cb7f1` and Charter `203b78a` and had not changed.
  Clockwork's wording "a lifecycle file that nothing reads" is corrected
  to *validated by Charter, consumed by nothing*.
- **[After Crossroads: the next work](../plans/roadmap.md#after-crossroads-the-next-work)**:
  the dispositions, Charter's lifecycle provision followed by Core's
  receiving side, and the governed 4.0.0 qualification on its own track.
  Crossroads holds no evidence that counts for it. Section 8's
  "Depends on" row is updated.
- **[Questions left by Operation Crossroads](../plans/open-decisions.md#questions-left-by-operation-crossroads)**:
  one worklist entry mapping Q1 to Q11 to the entries that already hold
  them. It adds no new question.

## Research added

- **[Operation Crossroads: a synthesis for implementors](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crossroads-synthesis-2026-12.md)**,
  kept with the research evidence and not published on the site. One page
  covers the findings, their strength and limits, recoverable capital,
  the experiments, the corrections and dissent, and the bearing on Common
  Ground. It links into the Crossroads record at the head of
  [pull request 136](https://github.com/open-kitty/wayfinder/pull/136),
  which was still a draft. Once that pull request merges, the pinned links
  can be switched to `main`.

## What did not change

No decision record. ADR-0008 stays Proposed. The Crossroads record itself
is not edited. No release prerequisite is added, and no product
implementation is authorised.
