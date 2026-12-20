---
okf_version: "0.2"
title: "Operation Clockwork: the original commission, as relayed"
description: "The original commission of Operation Clockwork, 20 December 2026, recovered after the first record was written and relayed by the Custodian Lab dispatcher as verbatim."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, clockwork, undertaking, core, orchestrator]
related:
  - research/operation-clockwork-2026-12
  - research/operation-clockwork-2026-12/commission
  - context/architect-answers-2026-12-20-clockwork
---

# Operation Clockwork: the original commission, as relayed

When the [record](./README.md) was written, this commission was
unavailable: it had been given in Cloud Kitty, the dispatcher did not
hold it, and it was not found where searched. The record was written
to the dispatcher's working reading, kept on
[the commission as relayed](./commission.md).

The Operator has since supplied the original. The Custodian Lab
dispatcher (`session_01E5wJU8baCXrqRPo7NdkXTY`) relayed it to the
research session on 20 December 2026, described as verbatim. The
research session did not receive it first-hand, and has not compared
it with a copy held elsewhere. It is kept here as relayed. It is not a
source record and carries no authority of its own.

**How it is reproduced.** The wording is unchanged, except that one
designation is replaced by a neutral phrase in square brackets, as on
earlier records
([open-kitty/wayfinder#51](https://github.com/open-kitty/wayfinder/pull/51)).
The layout is adjusted for Markdown: section titles are set in bold
and blank lines are added between lines that would otherwise run
together.

**What the first record covers of it.** In part, section 4 (in concept
only), and the external assessment that section 6 assigns to [the
navigator]. Not sections 2 and 3, the traces or the deliverables that
depend on them
([the record, section 11](./README.md#what-the-record-does-not-cover)).

## The Operator's instruction to proceed

As the dispatcher relayed it, described as verbatim, with an omission
that the dispatcher marked with an ellipsis:

> Proceed with the remaining implementation archaeology under Operation Clockwork, using the original commission supplied below. Reuse the existing investigations where their evidence remains applicable. Concentrate new research on the current implementation, Saving Grace, the separate Orchestrator repository and reconciliation with Keystone. ... The external systems assessment may land independently as completed research. The implementation archaeology remains part of Clockwork's original scope. No new implementation or 4.0.0 prerequisite is authorised.

## The commission

> Operation Clockwork
>
> Commissioned: 20 December 2026
>
> Environment: Custodian Lab
>
> Coordination: [the navigator] and Operation Keystone
>
> Scope: Architectural research and implementation archaeology
>
> **Objective**
>
> Investigate whether the existing Core and Orchestrator implementations provide a suitable foundation for definition-driven undertaking execution and higher-level operational coordination.
>
> The intended domain model should permit us to describe, execute and coordinate work at different levels of granularity using the same fundamental concepts, including recursive decomposition where appropriate.
>
> A feature implementation, research undertaking, release operation and multi-repository project should not intrinsically require four different orchestration models.
>
> **1. Recover architectural intent**
>
> Consult the current Wayfinder material before examining implementation details, particularly:
>
> - The domain descriptions and collaboration contracts.
> - ADR-0007 and the responsibility allocation established through Saving Grace.
> - Operation Event Horizon and ADR-0008.
> - The intended Undertaking, Mission Type, lifecycle and transition semantics.
> - Forward Bearings, including the findings concerning Orchestrator.
> - The architectural work concerning native execution capabilities and the Agentic Learning Scaffold.
>
> Recover the applicable guidance, specialist profiles and research procedures using the existing ecosystem instruments.
>
> Dispatch a lightweight adversarial research squad. Commission its members by reference rather than reproducing their operating instructions.
>
> **2. Investigate Core**
>
> Examine released RC9, current main and the Saving Grace implementation lane as distinct states of the system.
>
> Establish:
>
> - How Mission Types are loaded, interpreted and instantiated.
> - How steps, actions, work packages, dependencies, guards and transitions are represented.
> - How progression, review, rework, completion and failure are handled.
> - Which elements are definition-driven.
> - Which elements are hard-coded, particularly through lane enumerations, transition tables, Mission Type identifiers and conditional branches.
> - Whether Core possesses a general-purpose execution mechanism or primarily implements the software-development workflow.
> - Which responsibilities and mechanisms survive Saving Grace.
> - Which existing capabilities are genuinely reusable.
>
> Trace representative execution paths through the actual implementation.
>
> The Architect suspects considerable hard-coding of lifecycle semantics and Mission Type behaviour. Investigate that hypothesis rather than treating it as established fact.
>
> Distinguish the nine-lane machine observed during Event Horizon from other historical or incumbent lifecycle representations.
>
> **3. Investigate Orchestrator**
>
> Determine what the Orchestrator repository currently provides, what it intends to provide, and which of its capabilities overlap with Core.
>
> Examine:
>
> - Undertaking and execution representation.
> - Delegation, scheduling and dispatch.
> - Dependencies and concurrent execution.
> - Progress observation and communication.
> - Operator decisions and escalation.
> - Recovery, cancellation and reconciliation.
> - Native agent harness integration.
> - Coordination across repositories, environments and execution instruments.
>
> Distinguish domain responsibilities from their present implementation and deployment arrangements.
>
> Do not assume that higher-level coordination requires a dedicated running service.
>
> **4. Investigate scale-independent undertaking semantics**
>
> Explore a shared conceptual model capable of expressing:
>
> - A bounded, individual undertaking.
> - A governed Mission.
> - A multi-stage operation.
> - A project comprising multiple operations and Missions.
> - Undertakings containing or commissioning further undertakings.
> - Dependencies between independently executed undertakings.
> - Human, agentic, deterministic and externally orchestrated execution.
>
> Examine what remains invariant across those cases and what legitimately varies.
>
> In particular, distinguish:
>
> - Objectives from the undertakings commissioned to fulfil them.
> - Reusable definitions from execution instances.
> - Decomposition from delegation.
> - Lifecycle terminality from objective fulfilment.
> - Operational state from recorded facts.
> - Recursive composition of undertaking instances from recursive execution of workflow definitions.
>
> Do not introduce a mandatory hierarchy, universal lifecycle vocabulary or compulsory central coordination mechanism without demonstrating a need.
>
> **5. Preserve the established responsibility allocation**
>
> The investigation must respect the intended separation:
>
> - Open Packs: authors reusable definitions and intellectual material.
> - Charter: establishes and supplies applicable definitions and governance.
> - Operational coordination and execution: interprets definitions, determines applicable progression and coordinates execution.
> - Events: records attributable facts and maintains record-level consistency without independently deciding lifecycle legality.
> - Wayfinder: preserves architectural understanding and direction.
>
> Investigate the suitability of existing mechanisms for realising these responsibilities, rather than assuming that each responsibility necessarily requires a separate deployable product.
>
> **6. Coordinate with Operation Keystone**
>
> Exchange findings with the Keystone investigation, particularly concerning:
>
> - Undertaking and Mission Type definitions.
> - Steps, actions and executable lifecycles.
> - Guard placement and interpretation.
> - Definition composition and references.
> - Contract representations and API boundaries.
> - Definition revision, execution continuity and applicable governance.
>
> Surface disagreements and missing conceptual distinctions jointly.
>
> Clockwork should not independently amend Charter's domain model or contracts to accommodate the incumbent Core implementation.
>
> [the navigator] will conduct a complementary assessment of external orchestration and agentic systems, including Kestra, Garrison and Ocelle-HQ's tooling.
>
> **7. Expected deliverables**
>
> Prepare a draft Wayfinder research contribution containing:
>
> 1. An evidence-backed assessment of Core and Orchestrator.
> 2. A responsibility and capability comparison.
> 3. Representative execution traces, with source references.
> 4. A candidate conceptual model for scale-independent undertaking coordination.
> 5. Scenarios illustrating simple, composite and recursively decomposed undertakings.
> 6. Alternatives for retaining, adapting, composing, extracting, replacing or retiring existing machinery.
> 7. Findings requiring reconciliation with Keystone.
> 8. Architectural questions reserved for the Architect.
>
> Distinguish observed behaviour, interpretation, hypothesis, candidate design and established architectural direction.
>
> **8. Constraints**
>
> - Research and architectural assessment only.
> - No production implementation or new orchestration infrastructure.
> - No extension of incumbent machinery merely to accommodate a prospective model.
> - No new prerequisites for the current 4.0.0 release.
> - Do not interrupt Saving Grace or the Charter integration qualification.
> - Use released RC9 as the operational instrument, distinct from development builds under examination.
>
> The objective is to understand what deserves to survive, what is missing, and what we should build — if anything.
>
> We are investigating the clockwork, not commissioning another clock factory.
