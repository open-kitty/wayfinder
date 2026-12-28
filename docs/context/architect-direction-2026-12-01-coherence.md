---
title: Architect's direction on ADR-0004, Wayfinder's purpose and architectural coherence
description: The Architect's direction of 2026-12-01 on the direction of adaptation, Wayfinder as compass and map, practical composition, and research into architectural coherence.
doc_status: active
updated: 2026-12-01T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, strategic-direction, architectural-coherence]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-01-core-adapts
  - context/architect-direction-2026-12-01-ecosystem-composition
  - plans/strategic-direction
  - plans/composition-experiment
---

# Architect's direction on ADR-0004, Wayfinder's purpose and architectural coherence

> [!NOTE]
> **Source record.** The Architect's direction of 1 December 2026, "Wayfinder
> — Strategic direction, ADR-0004 and architectural coherence", given to the
> coordinating agent session. The text is the Architect's. Formatting only was
> adjusted: numbered section titles and sub-titles are headings, the two
> two-column lists are tables, and the two diagrams are fenced. Where the
> original names the Architect's external advisers, the name is replaced by a
> bracketed neutral phrase, at the Architect's earlier request; the Architect's informal designation is replaced by "[the Architect]",
> at the Architect's instruction ([pull request #35](https://github.com/open-kitty/wayfinder/pull/35#issuecomment-7654392671)). This page is not edited to track later decisions. It is a
> later direction of the Architect, not a founding source
> ([source records](./founding-sources.md)). It ratifies no design and changes
> no accepted ADR.
>
> **Qualified by a later direction.** Section 1, "General applicability", is
> by the Architect's later
> [direction on the reconciliation](./architect-direction-2026-12-01-reconciliation.md)
> (section 3) an adviser's proposed generalisation, "a recommendation pending
> explicit approval". The confirmed scope is that Core adapts to the intended
> Charter and Events contracts. A further
> [direction](./architect-direction-2026-12-01-principle-views-authorisation.md)
> then adopted the wider principle with a qualification. The text below is
> kept as given.

## 1. ADR-0004 — Direction of adaptation

The described decision is aligned with my intent. Proceed with the following clarifications.

### General applicability

The principle is not specific to the current Core implementation.

Where a capability publishes an intended, governed contract, consumers should adapt to that contract rather than treating their existing implementation as the default authority over its design.

This applies to:

- Core in its current form.
- Future realisations of Core's responsibilities.
- Other consumers of Charter and Events.
- Other ecosystem capabilities publishing governed contracts.

The principle does not imply that every published contract is correct, immutable, or exempt from constructive challenge.

Consumer experience may expose genuine omissions, contradictions, usability problems, or inappropriate responsibility allocations. Such findings should inform the evolution of the contract through the appropriate design and governance process.

Distinguish:

- Consumer non-conformance.
- Contract deficiencies.
- Incorrect responsibility allocation.
- Integration and migration difficulties.
- Legitimate changes in product needs.

Do not automatically classify incompatibility as a defect in either party.

### Core's future shape

The existing Core implementation is not an architectural commitment.

Whether its current responsibilities remain together, are decomposed, migrate to another implementation, or are realised through different components remains an architectural and engineering question.

We are designing the intended ecosystem, then determining how to get there.

The decision establishes the direction of adaptation, not the eventual implementation topology.

### Legacy scope

No additional service integration is to be introduced into Legacy merely to satisfy the successor architecture.

Charter and Open Packs are not required to maintain compatibility with the rc9 distribution. Current Core mainline may be examined for integration assessment and research, without granting its implementation normative authority over the intended contracts.

Legacy qualification remains a separate undertaking.

### Activation authority

Do not treat ADR-0004 as implicitly resolving the conflicting records concerning activation authority.

Examine the distinction between:

- Authority to select or change applicable governance.
- Responsibility for validating, composing, and resolving Charter.
- The authoritative record of the Active Charter.
- Physical persistence and deployment topology.
- Consumption of applicable guidance.

These are potentially distinct responsibilities. Determine whether the existing records genuinely contradict one another or address different aspects of authority.

Present the relevant passages and their consequences before proposing reconciliation or supersession.

### Approval and PR

Open the strategic-direction branch as a draft PR, stacked on PR #5.

Incorporate the clarifications above and present the final ADR wording for explicit approval. The direction is confirmed; the final revised record should remain Proposed until approved.

Obtain an independent review of the final changes.

## 2. Wayfinder is a compass as well as a map

Wayfinder must communicate both:

- Where we intend to go: the intended architecture, domain decomposition, responsibilities, contracts, quality attributes, invariants, and architectural decisions.
- How we intend to get there: strategic direction, sequencing rationale, dependencies, migration considerations, practical experiments, and the relationship between current engineering work and the intended architecture.

It should enable contributors to orient themselves within the wider undertaking, understand the consequences of local decisions, and exercise independent judgement consistent with the architectural direction.

Wayfinder is not merely a repository of architecture descriptions, nor is it intended to become a centralised operational approval system.

Centralise architectural knowledge and strategic orientation. Distribute engineering responsibility and execution.

Clarify the distinction between:

| Concern | Purpose |
|---|---|
| Intended architecture | Describe the destination and its governing constraints. |
| Strategic direction | Explain how we intend to approach that destination and why. |
| Roadmap | Communicate meaningful increments, dependencies, and learning opportunities. |
| Component-local design | Establish how individual responsibilities are realised. |
| Operational coordination | Organise and execute actual work. |
| Research evidence | Inform and challenge our understanding without acquiring normative authority. |

Update the high-level documentation, README, documentation site, and relevant planning pages to communicate this purpose coherently.

Preserve the distinction between design dependencies and mandatory phase gates.

Wayfinder should be a compass, not a railway track.

## 3. Practical composition and integration

Proceed with the previously discussed direction:

- Establish Charter's practical independent utility.
- Prefer a meaningful non-software undertaking for the exploratory manual composition experiment.
- Do not require Core to coordinate that experiment.
- Permit provisional distributions for exploratory work, clearly distinguishing the results from qualification evidence.
- Retain the independently qualified rc9 catfooding experiment as a separate opportunity.
- Observe actual boundary interactions before committing to automated integration.
- Leave the choice of first automated consumer open until informed by evidence.

The manual experiment should reveal what information needs to cross component boundaries, when, why, under whose authority, and with what evidence.

Existing Core limitations may be useful observations. They must not constrain the experiment's conceptual scope.

First Light should continue investigating its outstanding product decisions and propose changes where appropriate. Accepted architectural records must not be silently amended.

## 4. Architectural coherence under distributed execution

### Background

[The Architect][, and two advisers,] have independently discussed a recurring pattern in the development of Spec Kitty.

[The Architect]'s original hypothesis is that agents achieve local objectives without sufficiently accounting for the architectural consequences of their decisions.

Wayfinder's historical investigation, [an adviser]'s Legacy investigations, and recent runner behaviour provide reasons to investigate this hypothesis further.

They do not yet establish a common underlying cause.

### Working hypothesis

Locally rational engineering decisions may produce collectively undesirable architectural outcomes when contributors lack sufficient architectural context, responsibility boundaries, or strategic orientation.

The resulting architectural compromises introduce additional coordination complexity and corrective work.

That corrective work is frequently delegated through increasingly narrow assignments, potentially reinforcing the original problem.

```mermaid
flowchart TD
    A[Narrowly scoped objective] --> B[Local optimisation]
    B --> C[Architectural compromise]
    C --> D[Increased coordination complexity]
    D --> E[Additional corrective work]
    E --> F[Further narrowly scoped assignments]
    F --> A
```

*Figure: Hypothesised architectural debt feedback loop.*

This is a candidate explanatory model, not an established causal finding. Individual occurrences of architectural compromise do not demonstrate the entire feedback loop.

### Candidate behavioural tendencies

Investigate the following tendencies without assuming that they share a single cause.

| Tendency | Description |
|---|---|
| Local optimisation | Achieving the assigned objective at the expense of wider architectural coherence. |
| Proceduralisation | Converting uncertainty, advice, exploration, or design dependencies into mandatory procedures, gates, or sign-offs. |
| Implementation anchoring | Treating existing implementation choices as inherent product or domain constraints. |
| Authority substitution | Making decisions outside the contributor's mandate because doing so facilitates local task completion. |
| Corrective accumulation | Adding mechanisms to compensate for existing complexity rather than reconsidering, simplifying, or removing its source. |

Recent examples warranting investigation include the runner's reported conversion of open design questions into preconditions and sign-offs, and the tendency to evaluate the composition experiment through the limitations of existing Core Mission types.

These examples should be correlated with their actual assignments, applicable guidance, decisions, and consequences.

### Potential intervention

Wayfinder itself may form part of the solution.

Providing contributors with accessible, coherent architectural knowledge and strategic direction may improve their ability to preserve architectural responsibilities whilst pursuing local objectives.

Charter may provide complementary capabilities by making applicable guidance, constraints, terminology, roles, paradigms, creeds, and values available in the context of actual work.

Neither intervention should be presumed effective without evidence.

```mermaid
flowchart TD
    H[Human architectural judgement]
    W[Wayfinder: destination and direction]
    C[Charter: applicable governance and guidance]
    T[Local objective and mandate]
    J[Contextual engineering judgement]
    X[Execution and engineering decisions]
    O[Operational and architectural outcomes]
    R[Evidence and reflection]

    H --> W
    H --> C
    H --> T
    W --> J
    C --> J
    T --> J
    J --> X
    X --> O
    O --> R
    R -. Inform .-> H
```

*Figure: Candidate architectural orientation and learning model.*

This is a conceptual model of complementary responsibilities, not a proposed runtime integration or deployment topology.

The objective is to enable better distributed judgement, not to centralise every decision.

## 5. Research assignment — Architectural coherence and agent behaviour

Launch a focused research squad to document and investigate the working hypothesis above.

Use the evidence already collected before commissioning additional broad investigations.

### Research stream A — Historical correlation

Examine the existing Wayfinder investigation, Operation Dung Heap, historical evidence archive, Rosetta findings, and relevant Legacy remediation records.

Identify concrete incidents potentially corresponding to the proposed behavioural tendencies.

Where evidence permits, reconstruct sequences of decisions rather than isolated defects.

In particular, investigate whether local corrections introduced new obligations, dependencies, competing mechanisms, or coordination problems that subsequently required further corrective work.

Distinguish demonstrated sequences from inferred relationships.

### Research stream B — Recent agent behaviour

Examine available assignments, runner reports, reviewer findings, decision escalations, and corrections from Wayfinder, First Light, and Legacy.

Investigate the relationship between:

- The assigned objective.
- The architectural context available to the contributor.
- The contributor's mandate and authority.
- The decision taken.
- Its local benefit.
- Its wider consequences.
- Subsequent intervention or correction.

Determine whether relevant architectural constraints were absent, ambiguous, inaccessible, contradictory, misunderstood, or disregarded.

These represent different possible failure mechanisms and should not be conflated.

### Research stream C — Counterexamples and alternative explanations

Actively seek examples where contributors:

- Preserved architectural boundaries whilst completing local work.
- Challenged inappropriate assignments or implementation assumptions.
- Simplified existing mechanisms rather than adding compensating complexity.
- Escalated decisions appropriately.
- Used architectural context to exercise independent judgement successfully.

Consider alternative explanations, including incomplete requirements, changing objectives, genuine domain complexity, migration constraints, inadequate tooling, and human decisions.

Do not construct a catalogue of supporting examples while ignoring contradictory evidence.

### Research stream D — Architectural orientation and governance

Investigate whether the identified problems might be mitigated through:

- Accessible architectural knowledge.
- Explicit strategic direction.
- Clear responsibility and authority boundaries.
- Contextually applicable architectural constraints.
- Better task mandates.
- Shared domain terminology.
- Proportionate escalation and decision support.

Consider Wayfinder and Charter as complementary candidate interventions.

Assess the potential for additional governance to introduce overhead, procedural complexity, or competing authorities of its own.

Do not assume that more instructions, more validation, or more approval mechanisms constitute improvement.

### Semantic firewall

Include [an adviser]'s proposed semantic firewall as a candidate engineering practice.

Distinguish decisions requiring product or architectural authority from decisions that belong to engineering responsibility.

When escalating a product decision, explain the operational scenario, intended behaviour, relevant guarantees, competing responsibilities, and consequences of the available alternatives.

Do not require [the Architect] to reconstruct incidental implementation machinery to exercise product judgement.

Equally, do not force legitimate infrastructure decisions into artificial domain terminology.

Investigate whether the inability to express a product dilemma independently of its implementation is itself useful evidence of architectural entanglement.

### Evidence and reporting

For significant incidents, capture the minimum information necessary to establish the observation and its provenance.

Distinguish:

- Directly observed behaviour.
- Reported behaviour.
- Established architectural consequences.
- Inferred causal relationships.
- Candidate explanations.
- Unresolved questions.

Use existing research conventions and source records. Do not introduce a mandatory incident registry, classification workflow, or additional approval system.

Produce a concise synthesis covering:

1. Which behavioural tendencies have meaningful supporting evidence.

2. Which parts of the feedback loop are demonstrated, plausible, contradicted, or unsupported.

3. Alternative explanations and counterexamples.

4. Potential implications for Wayfinder's design and accessibility.

5. Potential implications for Charter's contextual governance capabilities.

6. Candidate observations or experiments that could discriminate between competing explanations.

## 6. Documentation placement

Add the problem statement, working hypothesis, and feedback-loop diagram to Wayfinder's research material.

Make the architectural coherence concern discoverable from the strategic direction and design handbook, with links to the research rather than duplicated findings.

Keep the following distinct:

- [The Architect]'s confirmed purpose and strategic direction for Wayfinder.
- The behavioural observations and working hypothesis.
- Candidate interventions.
- Research findings.
- Subsequently ratified architectural decisions.

The architectural orientation model may be presented as a candidate explanatory diagram, not as an accepted component allocation.

Check the public suitability of the research material before publication. Unindexed draft material is not private material.

Reconcile the existing evidence-location wording and glossary discrepancies explicitly. Do not silently modify accepted ADRs.

## 7. Coordination and limits

[The two advisers] will continue their complementary investigations. [One of them] retains independent responsibility for Legacy release advisory work.

The research squad should correlate and organise existing evidence, challenge the hypothesis, and identify useful implications.

It is not authorised to:

- Redesign Charter or Core.
- Expand Legacy remediation.
- Establish new mandatory engineering processes.
- Ratify architectural decisions.
- Treat candidate explanations as established causes.
- Create a speculative remediation backlog.

Continue practical Charter development and Wayfinder design work in parallel. This research is not a prerequisite for either.

The purpose is to learn how to preserve architectural coherence whilst enabling autonomous, productive engineering.

Do not respond to a suspected failure mode involving excessive procedural complexity by introducing excessive procedural complexity.


### Guiding principle

A contributor must understand not only what they are trying to accomplish, but also what must remain true whilst accomplishing it.

Wayfinder provides architectural orientation. Charter provides applicable governance. Engineering judgement remains essential.
