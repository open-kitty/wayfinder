---
title: "Operation Bring Down the House: architectural correction to D-1"
description: "The Architect's correction of 2026-12-16: Mission Types are not intrinsically Core's; the retained process-definition machinery is reassessed against five responsibilities."
doc_status: active
updated: 2026-12-16T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [direction, source-record, core, charter, open-packs, mission-type, bring-down-the-house]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-16-bring-down-the-house-extension
---

# Operation Bring Down the House: architectural correction to D-1

> [!NOTE]
> **Source record.** A correction typed by the operator into the session
> running Operation Bring Down the House on 16 December 2026, after the
> [experimental extension](./architect-direction-2026-12-16-bring-down-the-house-extension.md)
> had been relayed and while the Charter-enabled experiment was running.
> Unlike the extension, the session received this directly, not through a
> relay. The text is unchanged. The commission names the operator as the
> Architect.
>
> **It has not been confirmed in a pull request or other public record.**
> Until it is, nothing in Wayfinder is marked Accepted or Decided on its
> strength.
>
> **What it refers to.** "D-1" is the decision of that name in section 7
> of the [initial findings](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/findings.md)
> ("Process definition, Core's") and its restatement in the extension.
> "The retained 26 modules and 153 assets" are those of section 2.2 of the
> findings. "Draft PR #62" is the Wayfinder pull request carrying the
> research. The reassessment it asks for is section 5 of
> [the extension record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/extension.md).
> This page ratifies nothing, changes no status and is not edited to track
> later decisions.

Architectural correction — Operation Bring Down the House

D-1 is not accepted as currently formulated.

Mission Types are not intrinsically Core's responsibility. Core's responsibility is the operational interpretation, execution and coordination of work.

The experiment establishes that process-definition machinery can be disentangled from the incumbent governance implementation. It does not establish that Core is its appropriate architectural owner.

Distinguish:

- Authored Mission Type definitions and reusable process material.
- Offering, discovery and distribution of that material.
- Establishment, selection and contextual applicability.
- Operational interpretation and execution.
- Native delivery of relevant material to actors and harnesses.

Reassess the retained 26 modules and 153 assets against these responsibilities. Do not classify them as Core-owned merely because Core currently consumes, distributes or requires them.

Consult the established Wayfinder architectural direction, Native Kitty, Bike Shed, Open Packs and Charter's offering and establishment semantics.

In particular, investigate whether the retained process-definition machinery represents:

- Legitimate operational execution semantics.
- Independently useful intellectual material.
- Offering, acquisition or composition responsibilities.
- Residual coupling or incomplete responsibility transfer.
- Utilities that should be relocated or eliminated.

Relocation may be a useful evolutionary intervention, but it is not evidence of correct architectural allocation.

Revise D-1, the target architecture and the proposed sequence accordingly. Preserve the original experimental findings.

Continue with the Charter-enabled experiment and the previously commissioned deliverables. Update draft PR #62 rather than opening a competing contribution.

Do not commence production implementation.
