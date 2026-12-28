---
title: Rulings on applicable-environment semantics
description: "The Architect's rulings D1 to D4 of 2026-12-12: conditional obligations, environmental information, undetermined applicability, adoption and operational applicability."
doc_status: active
updated: 2026-12-12T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, enlightened-kitty, applicability, environmental-forces, charter]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-12-sense-making-and-charter-boundary
  - context/glossary
---

# Rulings on applicable-environment semantics

> [!NOTE]
> **Source record.** Rulings given by the Architect on 12 December 2026,
> after decision support from [the Architect's delegate], and recorded
> verbatim by [the dispatching session] on its working branch (wayfinder
> `claude/confident-sagan-5q30br` at `e661fe3`,
> `dispatch/2026-12-12-architect-rulings-applicable-environment-semantics.md`),
> from which the curator session copied them. The record begins at the
> rulings' own first line; the dispatching session's title, front matter
> and provenance line are replaced by this note. The text is otherwise
> unchanged, except that designations of agents and sessions are replaced
> by neutral phrases in square brackets, as for earlier records ([pull
> request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079));
> where an attribution carries authority, the role is kept, so the
> authority line reads "Architect, following decision support from [the
> Architect's delegate]". This page ratifies nothing, changes no status
> and is not edited to track later decisions.
>
> **What it holds.** Four rulings, D1 to D4, on conditional obligations,
> environmental information, undetermined applicability, and adoption
> against operational applicability. They set the semantic direction for
> design questions of Operation Enlightened Kitty (E1 D1 to D4 and E2-1,
> E2-2), whose
> [commission](./architect-direction-2026-12-12-operation-enlightened-kitty.md)
> is recorded beside them. The
> terms they use are in the
> [glossary](./glossary.md#environmental-forces-and-judgement); the
> boundary they keep is in the [direction of 12 December
> 2026](./architect-direction-2026-12-12-sense-making-and-charter-boundary.md).

Operation: Enlightened Kitty
Date: 12 December 2026
Authority: Architect, following decision support from [the Architect's delegate]

## D1 — Conditional obligations

Approved.

Applicability conditions may define the scope of binding obligations.

Distinguish:

- An applicable obligation.
- An inapplicable obligation.
- An obligation whose applicability remains undetermined.
- An authorised exception to an applicable obligation.
- Unauthorised circumvention.

Inapplicability is not an exemption.

Providing accurate information about the current environment does not inherently constitute an attempt to relax governance.

## D2 — Environmental information

Approved.

Combine established and operational environmental information.

Distinguish:

- Refinement of established information.
- Contradiction.
- Unauthorised alteration of established facts or constraints.

Do not impose a universal rule that requester-supplied information may only tighten applicability.

The concrete mechanism for protecting established information remains open. Protected and releasable facets are candidate mechanisms, not approved architectural requirements.

## D3 — Undetermined applicability

Approved.

Preserve uncertainty explicitly.

Do not silently discard potentially applicable obligations when information is insufficient.

Equally, do not automatically treat undetermined applicability as established applicability.

Provide sufficient information for actors to resolve uncertainty or refer decisions where necessary.

Charter remains deterministic. Actor judgement remains external to the service.

## D4 — Adoption and operational applicability

Approved.

Separate established adoption from operational applicability.

An adopted artefact may remain part of an established Charter without pertaining to every activity.

Changing activities need not change the activation.

Use the COBOL analysis, Java implementation and book-writing scenario to demonstrate this distinction.

## Consequences

These rulings establish the semantic direction for E1 D1–D4 and E2-1/E2-2.

Update the relevant Wayfinder problem-domain descriptions, semantic collaboration contracts and candidate solution designs accordingly.

Proceed with implementation preparation.

Do not interpret these rulings as approval of a particular schema, facet grammar, migration mechanism or API change.

Prioritise a coherent applicable-environment increment for possible inclusion in rc.4, as previously instructed.
