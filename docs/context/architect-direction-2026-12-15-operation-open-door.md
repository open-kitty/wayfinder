---
title: "Operation Open Door: commission"
description: "The Architect's commission of 2026-12-15: Charter provides applicable governance without formal Mission participation; mission types and steps are inputs, not prerequisites."
doc_status: active
updated: 2026-12-16T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [commission, source-record, charter, consultation, open-door]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-16-open-door-reconciliation
  - architecture/domain/charter-domain
  - architecture/domain/guidance-collaborations
---

# Operation Open Door: commission

> [!NOTE]
> **Source record.** A commission the Architect gave on 15 December 2026
> by pasting it to [the dispatching session], which relayed it verbatim to
> [the implementing session] in Charter's repository, between the markers
> "COMMISSION (verbatim)" and "END COMMISSION". The session that prepared
> this page copied it from that relay. The text is unchanged. The
> dispatching session's own context, corrections and working rules,
> which preceded the commission, are not part of it and are not
> recorded here; one of them is that the repositories it names moved
> from the organisation `spec-kitty` to `open-kitty`. This page ratifies
> nothing, changes no status and is not edited to track later decisions.
>
> **Confirmed by the Architect** on 16 December 2026, in a
> [comment on pull request 61](https://github.com/open-kitty/wayfinder/pull/61#issuecomment-7782061409): "Passages these records support
> may be marked Decided."
>
> **What it holds.** The objective that Charter provide applicable
> governance "independently of formal Mission participation", the
> contextual dimensions an actor may state, six intended capabilities,
> representative scenarios and constraints. Its outcome was reconciled by
> the [direction of 16 December
> 2026](./architect-direction-2026-12-16-open-door-reconciliation.md).

Operation Open Door — Mission-independent governance resolution

Target repository: "open-kitty/spec-kitty-charter"
Authority: Architect
Nature: Design, implementation and verification

Objective

Enable Charter to provide applicable governance and intellectual guidance independently of formal Mission participation.

Mission types and steps are legitimate contextual inputs, but must not be prerequisites for governance resolution.

Architectural direction

A Charter establishes a way of working pertaining to a particular organisational or operational context. Actors undertaking work within that context must be able to consult it regardless of how their work is coordinated.

Support mission-independent consultation and resolution through appropriate contextual entry points, potentially including:

- Contributor profiles.
- Activities and kinds of work.
- Organisational, project and repository contexts.
- Environmental circumstances.
- Explicit consultation of intellectual material.
- Mission types and steps, where relevant.

These are complementary contextual dimensions, not necessarily separate resolution mechanisms.

Charter remains responsible for deterministic resolution. Consumers remain responsible for interpreting guidance, exercising authorised discretion and performing the work.

Research and grounding

Inspect the existing Charter implementation, contracts, activation arrangements, profile resolution and applicability mechanisms.

Consult the Wayfinder architectural reference and the recent research findings:

- Operation Bike Shed: "claude/bike-shed-research", commit "c3c41b4", "research/bike-shed/README.md".
- Operation Unencumbered Kitty: "claude/unencumbered-kitty-research", commit "61b8f7b", "docs/research/unencumbered-kitty/findings.md".

Both investigations demonstrate useful direct Charter consumption. Bike Shed identifies mission-dependent resolution as a practical limitation.

Determine which existing capabilities can be reused before introducing new abstractions or API operations.

Intended capabilities

1. An actor can consult an established Charter without supplying a Mission type or step.
2. An actor can obtain guidance relevant to a profile and applicable operational circumstances.
3. An actor can combine relevant contextual dimensions without manufacturing a synthetic Mission.
4. Existing legitimate mission-oriented resolution remains supported.
5. Consumers can distinguish applicable governance from merely available intellectual material.
6. Responses retain meaningful provenance and make material uncertainties intelligible.

The concrete API shape and representation are delegated engineering decisions, subject to the intended domain semantics.

Representative scenarios

Exercise the implementation through meaningful examples, such as:

- An architect conducting an ad-hoc architectural assessment.
- An engineer investigating and correcting a defect without a Mission.
- A contributor consulting relevant practices before deciding how to undertake work.
- An actor implementing a work package within a formal Mission.

Use profiles and contextual qualifications where relevant. Include counterexamples demonstrating that unavailable, inapplicable or unspecified guidance is not silently treated as binding.

These scenarios are illustrative, not a compulsory coverage matrix.

Constraints

- Do not require Spec Kitty Core or its CLI.
- Do not introduce synthetic Missions to accommodate ordinary work.
- Do not reproduce historical Core schemas or resolution behaviour merely for compatibility.
- Do not introduce a centralised judgement engine.
- Do not conflate applicability, suitability, normative force and enforcement.
- Do not commission unrelated governance redesign.
- Do not make the empty default preset, historical revision retrieval or governance fingerprint investigation mandatory prerequisites unless a concrete dependency is established.

Identify consequential related defects and refer them separately where appropriate.

Delivery

Produce a coherent, working vertical slice, including proportionate verification, API documentation and any necessary consumer examples.

Update the relevant Charter architectural records and identify any consequential refinements required in Wayfinder or Open Packs.

Report actual demonstrated behaviour, remaining limitations and decisions requiring Architect input.

Prepare a reviewable PR through the ordinary contribution process. Publication and integration into Core remain separate decisions.

The library must be useful without requiring the borrower to participate in a Mission.
