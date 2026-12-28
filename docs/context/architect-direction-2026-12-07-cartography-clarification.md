---
title: Operation Cartography architectural clarification
description: The Architect's clarification of 2026-12-07 - ecosystem coherence over implementation completeness, guides, signposts, signals and guards, and emphasis on collaboration semantics.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, domain-architecture, operation-cartography]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-07-operation-cartography
  - architecture/domain
---

# Operation Cartography architectural clarification

> [!NOTE]
> **Source record.** The addendum "Operation Cartography — Architectural
> clarification", given by the Architect on 7 December 2026 to the agent
> session that prepared the
> [domain architecture pages](../architecture/domain/README.md), after the
> draft of pull request #8 was reported. It came with the instruction: "Then
> consider the addendum included. Action it, add to the open PR branch." The
> text is unchanged, except that lines that stand alone as titles are
> headings. It adds to the
> [commission and design handover](./architect-direction-2026-12-07-operation-cartography.md)
> of the same day. It is a direction, not an accepted decision record, and it
> ratifies nothing. This page is not edited to track later decisions.

## Operation Cartography — Architectural clarification

### Ecosystem coherence over implementation completeness

Domain descriptions and ecosystem capabilities must remain independent of their technical realisations.

Identifying a domain or capability does not imply a requirement to build a dedicated software component, service, subsystem or data model.

The architectural objective is to understand how complementary capabilities contribute to the ecosystem as a whole.

Existing tools, external services, human practices, configuration and custom software are equally legitimate candidate realisations.

For example:

- Strategic coordination may be adequately supported through issue trackers and design documentation.
- Organisational governance may be supported through existing organisational management tools, team topology and responsibility allocations.
- Guards may be realised through hooks, builds, checks, branch protection, log analysis engines or human review.
- Signals may originate from internal system events, external measurements or human observations.

Do not mistake the absence of a Spec Kitty implementation for the absence of an ecosystem capability.

### Behavioural influence

Preserve the following semantic distinctions:

- Guide: Knowledge or advice assisting a participant in determining how to conduct work.
- Signpost: A contextual reference directing a participant towards potentially relevant knowledge, resources or courses of action.
- Signal: An indication that something has occurred or that a condition has been observed or measured.
- Guard: A governing mechanism that evaluates signals against established conditions and enforces a prescribed consequence.

Signals do not inherently prescribe responses.

Guards may prevent actions, require actions, or condition their permissibility. They are not restricted to Mission lifecycle transitions.

A guard requiring a particular consequence need not prescribe the manner of its fulfilment.

Distinguish measurement, signalling, governance, enforcement and execution. Do not infer that these responsibilities require separate components.

### Architectural emphasis

Prioritise the design of collaboration semantics and interfaces over the internal design of tactical solutions.

For each capability and cross-domain interaction, establish:

- Its purpose and contribution.
- Semantic inputs and outputs.
- Meaning and provenance of exchanged information.
- Responsibility and decision authority.
- Applicable guarantees.
- Failure and uncertainty semantics.
- The degree of participant autonomy retained.

Do not prematurely prescribe transport protocols, event schemas, APIs, persistence mechanisms or deployment boundaries.

Distinguish semantic contracts from their eventual technical representations.

### Complementary architectural perspectives

Prepare the domain documentation so that it can subsequently be correlated with:

1. An ecosystem capability map.
2. EventStorming-style event and interaction flows.
3. Guides, signposts, signals and guards.
4. Systems thinking and causal relationship diagrams.

Reference: https://patterns.sddevelopment.be/concepts/systems_thinking/

These perspectives should help reveal missing capabilities, inappropriate responsibility allocations, unintended coupling and systemic feedback effects.

They are complementary analytical lenses, not mandatory procedural stages.

### Realisation assessment

When describing potential capability realisations, distinguish:

- Existing and adequate.
- Existing but potentially inadequate.
- Available through external tools or human practices.
- Not yet demonstrated.
- Genuinely missing.
- Unresolved.

These are illustrative assessment categories, not a mandatory classification scheme.

Do not propose new software merely to make the architecture diagram appear complete.

### Review emphasis

Challenge tactical overdesign and interface underdesign.

A proposed mechanism should be justified by the capability it provides, the guarantees it supports, and the inadequacy of simpler alternatives.

The ecosystem should permit independent evolution and substitution of mechanisms wherever their collaboration semantics allow it.

Preserve unresolved architectural questions for Architect review.

No implementation, new service allocation, integration work or independent ratification is commissioned by this clarification.
