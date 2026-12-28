---
title: Architect's direction on ADR-0004 and ADR-0005 wording, public wording and research
description: The Architect's direction of 2026-12-01 on the five categories and step 2 of ADR-0004, clarification over supersession, public wording, and the handover hypothesis.
doc_status: active
updated: 2026-12-01T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, adr-0004, adr-0003, research, publication]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-01-principle-views-authorisation
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0003-wayfinder-scope-authority-and-views
---

# Architect's direction on ADR-0004 and ADR-0005 wording, public wording and research

> [!NOTE]
> **Source record.** The Architect's direction of 1 December 2026, given to
> the coordinating agent session after the reconciliation was reported. The
> text is the Architect's. Formatting only was adjusted: the topic lines are
> headings. This page is not edited to track later decisions. It is a later
> direction of the Architect, not a founding source
> ([source records](./founding-sources.md)). It edits no accepted ADR.

Thank you. The reconciliation and research findings are useful, particularly the explicit evidence limitations.

## ADR-0004

Retain the five categories of incompatibility.

Replace the wording of step 2, which currently presupposes a violation of responsibility, with:

"Determine the nature of the incompatibility and which responsibilities, contracts, implementation constraints, or product needs are implicated."

An incompatibility need not imply that either component has violated its responsibilities.

Preserve the distinction between the specific Core alignment decision and the broader adopted architectural principle.

Present the resulting ADR wording for final approval.

## ADR-0005

Prefer clarification rather than supersession.

The distinction between maintaining architectural knowledge and referencing implementation evidence appears consistent with ADR-0003.

Present the exact sentence of ADR-0003 that may require supersession, the proposed replacement, and the substantive difference in meaning. Do not create another ADR merely to explain an existing decision.

## Public wording

Replace private Databank references with neutral descriptions of internal architectural reference material where appropriate.

Replace incidental scratch-directory paths with meaningful evidence references, preserving information necessary for reproducibility.

An architectural adviser's attribution is not inherently unsuitable for publication. Assess its actual wording and relevance.

Preserve the intentional expressive character of source material. Do not silently sanitise quotations. Restore the original intensifier in the source record unless there is a substantive publication concern.

Operation Dung Heap may retain its name as a historical investigation. Its findings belong in research material, not normative architectural descriptions.

## Research

The findings concerning narrow delegation are appropriately qualified.

Retain the new handover hypothesis: successive delegation may preserve the objective whilst progressively losing surrounding architectural context.

Distinguish scope of responsibility from scope of understanding.

A contributor may have a narrow execution responsibility whilst requiring broad architectural understanding to exercise sound judgement.

Investigate whether this distinction helps explain the existing evidence. Consider a conceptual diagram illustrating progressive context loss through delegation, explicitly labelled as a hypothesis rather than measured behaviour.

Do not infer that narrow assignments are inherently detrimental.

The cases where relevant constraints were available but disregarded are particularly important. They suggest that improved architectural knowledge availability alone may be insufficient.

Continue distinguishing knowledge availability, retrieval, comprehension, authority, and application.

Include the runner's identification and escalation of contradictory instructions as a positive counterexample.

Do not introduce mandatory context-propagation mechanisms, handover formats, consultation workflows, or approval gates on the basis of these preliminary findings.

## Remaining reconciliation points

The five-neighbour picture and seven logical responsibilities need not have identical cardinality. Establish what each diagram represents before treating the difference as a contradiction.

Preserve the distinction between a child Mission's outcome and fulfilment of the parent's objective or work package. The former may provide evidence for the latter without automatically establishing it.

Additional deviation fields remain candidates unless already supported by accepted architectural decisions. Do not promote them implicitly.

The five-node and six-node feedback-loop diagrams are alternative levels of explanatory detail. Prefer a single coherent representation that preserves the meaningful relationships, rather than maintaining competing versions.

## Repository status

Keep PR #6 in draft pending review of the remaining substantive points.

Present PR #5's final review status and any outstanding publication concerns for merge approval.

The intended branch protection includes both docs-validate and docs-build.

Restate the two outstanding tag and branch commands, including their purpose and consequences, before execution.

No additional administrative mechanism is needed.
