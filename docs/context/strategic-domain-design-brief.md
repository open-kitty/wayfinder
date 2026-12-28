---
title: Strategic domain design brief
description: The Architect's assignment of 2026-11-29 to prepare Wayfinder's documentation for strategic domain design, kept as a source record.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, strategic-design]
related:
  - context/founding-sources
  - context/strategic-domain-proposal
  - ref: plans/strategic-design-conflicts
    note: Ruling C-05 keeps the proposal this record came with separately identifiable from the founding source records.
---

# Strategic domain design brief

> [!NOTE]
> **Source record.** The assignment "Wayfinder — Strategic domain design
> preparation", supplied by the Architect on 29 November 2026 together with the
> [strategic domain decomposition proposal](./strategic-domain-proposal.md),
> which it calls "attached". The text is the Architect's, unchanged, except that
> the lines that stand alone as titles (the assignment's title, its section
> titles and its numbered task titles) are headings. This page is not edited to
> track later decisions. Under the Architect's ruling C-05 of 2026-11-29
> ([response](./architect-response-2026-11-29-strategic-design.md), section 3)
> the proposal it came with is an architectural design proposal, kept
> separately identifiable from the founding source records, and "does not
> acquire authority merely through inclusion in the repository". This record
> is the assignment that came with that proposal; it is not a founding source.
> It is listed among the [source records](./founding-sources.md#architectural-design-proposals)
> beside the proposal. The PDF of the proposal that came with it is not
> committed.
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

## Wayfinder — Strategic domain design preparation

### Context

Following the architectural inception and subsequent alignment review, the Architect and [an adviser] have developed an additional architectural design proposal: Wayfinder — Strategic domain decomposition, attached to this assignment.

This proposal extends the founding architectural direction with explicit problem-space decomposition, semantic boundaries, and traceability to logical architectural responsibilities.

The objective is to reduce interpretative ambiguity during architectural elaboration and subsequent implementation.

This is not an assignment to independently complete the domain model.

### Architectural direction

Distinguish three architectural perspectives:

1. Domain decomposition: concerns that exist independently of the software implementation.
2. Bounded contexts: semantic boundaries within which particular concepts, models, and rules apply.
3. Logical architecture: the allocation of responsibilities to logical components.

These perspectives must be traceable to one another but need not correspond one-to-one.

Do not mechanically equate subdomains, bounded contexts, components, repositories, or deployable services.

The attached proposal contains a candidate decomposition of the overarching domain of collaborative work coordination, together with an illustrative responsibility mapping and a candidate Mission Coordination bounded context canvas.

These are architectural proposals, not ratified decisions.

### Assignment

#### 1. Reconcile the documentation structure

Inspect the current Wayfinder repository and its documentation conventions.

Prepare the documentation structure required to accommodate:

- Strategic domain decomposition.
- Domain language and semantic relationships.
- Context mapping.
- Individual bounded context canvases.
- Domain-to-logical-responsibility allocation.
- Progressive architectural elaboration.

Adapt the proposed file structure to the existing Doc Kitty conventions. Reuse existing pages where appropriate.

Do not introduce competing glossaries, duplicated architectural descriptions, or parallel sources of authority.

#### 2. Preserve the architectural proposal

Transcribe the attached proposal into the appropriate documentation pages.

Preserve the distinctions, terminology, qualifications, and explicit exclusions.

In particular:

- Retain the proposed core, supporting, and generic classifications as candidates.
- Do not silently promote the proposed subdomains into established bounded contexts.
- Preserve the seven existing logical architectural responsibilities.
- Represent the domain-to-responsibility mapping as illustrative, not as an approved allocation or runtime dependency graph.
- Retain the Mission Coordination canvas as a worked candidate example.
- Record unresolved semantic and boundary questions explicitly.

Where existing documentation conflicts with the proposal, identify the conflict and present it for architectural resolution. Do not silently reconcile competing meanings.

#### 3. Establish a reusable bounded context canvas

Use the DDD Crew Bounded Context Canvas as a reference:

https://github.com/ddd-crew/bounded-context-canvas

Adapt the template to Wayfinder, covering:

- Purpose and strategic classification.
- Domain role.
- Owned concepts and ubiquitous language.
- Decision authority.
- Inbound and outbound communication.
- Business rules and candidate guarantees.
- Explicit exclusions and non-responsibilities.
- Assumptions.
- Boundary verification and observable acceptance.
- Open design questions.
- Related architectural decisions and source records.

Keep the underlying canvas human-readable Markdown.

Populate the Mission Coordination example using the supplied proposal. Do not invent additional completed canvases.

#### 4. Update the architectural elaboration model

Incorporate the revised architectural elaboration diagram into the documentation site and repository README.

Use the supplied Mermaid source.

Explain that the diagram represents design dependencies and priorities, not a mandatory phase-gated development process.

Architectural principles, quality attributes, and established invariants remain cross-cutting guidance throughout.

#### 5. Documentation site presentation

Prepare a coherent, navigable presentation of the strategic design views.

Where supported by the existing documentation toolkit, explore a visual presentation of bounded context canvases inspired by the DDD Crew example.

The presentation must derive from the same underlying architectural knowledge as the Markdown documentation.

Do not introduce manually maintained duplicate canvas data.

Apply the operator-experience principles to the documentation site itself:

- Progressive disclosure.
- Interaction economy.
- Expressive coherence.
- Deliberate friction.
- Interaction continuity.
- Enjoyability.

Prefer clear visual hierarchy, navigable relationships, and concise architectural summaries over densely packed administrative registers.

Do not introduce unnecessary framework changes or rendering dependencies. Report limitations and propose alternatives where necessary.

#### 6. Prepare the architectural design sessions

The Architect and [an adviser] will undertake the actual semantic design work together.

Prepare a concise set of discussion questions derived from the proposed decomposition and existing open decisions.

The first design session will begin with:

What exactly is a Mission, independently of the system that coordinates it?

Subsequent discussions will address lifecycle definitions, coordination semantics, execution outcomes, authority, recursion, and context boundaries.

Questions should expose meaningful design choices, not impose artificial administrative gates.

### Authority and constraints

- The Architect retains architectural decision authority.
- New architectural knowledge remains draft until explicitly approved.
- Do not modify the semantics of accepted ADRs.
- Do not derive normative design from historical implementation observations.
- Do not independently resolve outstanding architectural decisions.
- Do not modify Core, Charter, Events, open-packs, or other component repositories.
- Do not initiate another comprehensive investigation.
- Do not treat incomplete architectural elaboration as a defect requiring immediate remediation.
- Keep this assignment independent of the legacy 4.0 release closeout.

The squad is authorised to formalise, organise, visualise, validate, and constructively challenge the supplied architectural direction.

It is not authorised to substitute its own architectural intent.

### Deliverables

1. Updated Wayfinder documentation structure and navigation.
2. Candidate strategic domain decomposition and illustrative responsibility mapping.
3. Reusable bounded context canvas template.
4. Candidate Mission Coordination canvas.
5. Updated architectural elaboration diagrams.
6. Documentation site presentation improvements, where supported.
7. Concise architectural discussion agenda.
8. Validation report and explicit list of unresolved inconsistencies or decisions.

### Validation and delivery

Use the existing Doc Kitty validation and site-build workflows.

Validate frontmatter, internal references, anchors, Mermaid rendering, and built-site links.

Visually inspect the rendered architectural diagrams and canvas presentation.

Open a draft PR for architectural review. Do not merge or ratify the proposed architecture.

Report what was transcribed, what was adapted for documentation conventions, what remains unresolved, and which decisions require the Architect.

### Guiding principles

Incompleteness is permissible. False claims of completeness are not.

Expose the complexity of the problem, not the complexity of its implementation.
