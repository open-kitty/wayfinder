---
title: Architect's direction on the general principle, the three views and authorisation integrity
description: The Architect's direction of 2026-12-01 adopting the wider principle of ADR-0004 with a qualification, on the three views, on authorisation integrity and on page length.
doc_status: active
updated: 2026-12-01T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, adr-0004, assurance, authorisation]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-01-reconciliation
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0003-wayfinder-scope-authority-and-views
  - architecture/assurance
  - architecture/invariants
---

# Architect's direction on the general principle, the three views and authorisation integrity

> [!NOTE]
> **Source record.** The Architect's direction of 1 December 2026, given to
> the coordinating agent session in reply to the points the reconciliation
> had left open. The text is the Architect's. Formatting only was adjusted:
> the topic lines are headings and the list of views is a table. This page is not edited to
> track later decisions. It is a later direction of the Architect, not a
> founding source ([source records](./founding-sources.md)). It edits no
> accepted ADR.

## ADR-0004 — General applicability

Adopt the wider principle, with a qualification.

The intended, governed contract takes precedence over incidental implementation constraints.

This should apply throughout the ecosystem, not exclusively to Core, Charter, and Events.

However, consumers may expose legitimate deficiencies in a contract. Adaptation is not blind compliance, and publishing a contract does not confer unlimited architectural authority upon its publisher.

I'd keep the distinction between the specific strategic decision and the broader architectural principle. They operate at different levels of abstraction.

## The three views

I don't see an inherent contradiction with ADR-0003.

| View | Responsibility |
|---|---|
| As-designed | Wayfinder's intended ecosystem architecture. |
| As-built | Component-local documentation and implementation evidence. |
| As-planned | Wayfinder's strategic trajectory, complemented by component-local engineering plans. |

Wayfinder may reference as-built evidence when explaining decisions, without becoming responsible for maintaining descriptions of existing implementations.

The distinction is between using knowledge and owning its maintenance.

There is no need to reopen ADR-0003 on that basis.

## The Airlock example and the candidate invariant

The example serves a serious architectural purpose: demonstrating the difference between nominal human authorisation and meaningful human governance.

As for the candidate invariant, I recommend keeping it separate.

Human authority: establishes who has the right to decide.

Authorisation integrity: establishes what a particular authorisation actually permits.

A system can respect the first whilst violating the second.

For instance, an authorised human may approve an operation whose actual consequences extend beyond the scope presented to them. The system has obtained permission from the correct person but has failed to preserve the integrity of that permission.

That distinction deserves explicit architectural attention.

## Document length

Three hundred and fifty lines is not an architectural defect.

If the page contains several independently meaningful concerns, separate them. If it contains repetition, remove it. If it presents one coherent argument that requires 350 lines, leave the bloody thing alone.

We should not encourage local optimisation against document length whilst commissioning research into the dangers of local optimisation.

Update docs according, add to PR branch.
