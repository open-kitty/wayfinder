---
title: Architect's brief on evidence preservation and the design handbook
description: The Architect's brief of 2026-12-01 closing Operation Rosetta, asking for a design handbook and a discussion agenda, with eight distinctions to preserve.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, design-handbook, operation-rosetta]
authors:
  - The Architect
related:
  - context/founding-sources
  - handbook
  - handbook/distinctions
  - handbook/design-sessions
  - plans/discussion-agenda
---

# Architect's brief on evidence preservation and the design handbook

> [!NOTE]
> **Source record.** The Architect's brief of 1 December 2026, given to the
> coordinating agent session after the research exercise Operation Rosetta. It
> has two parts: the brief on evidence preservation and the design handbook,
> and the brief on triaging the research question catalogue. The text is the
> Architect's, unchanged. Formatting only was adjusted: every heading is one
> level lower so that it sits under this page's title. This page is not edited
> to track later decisions. It is a later direction of the Architect, not a
> founding source ([source records](./founding-sources.md)). The design
> guidance in its section 3.3 is guidance on distinctions to preserve; it
> ratifies nothing.
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

## Operation Rosetta — Evidence preservation and design handbook

### 1. Close the investigation

Operation Rosetta is complete. The Architect and [an adviser] have received the research findings.

Preserve the consolidated synthesis and all nine assignment reports before the research session is terminated.

Retain:

- The original reports and synthesis, including verification corrections and qualifications.
- The inspected repository revisions.
- Reproducible probe definitions, sample packs, scripts and captured outputs where available.
- The independent verification report, if retained.
- A concise index explaining the investigation's purpose, scope and evidence limitations.

Exclude credentials, machine-specific runtime state, dependency caches and unnecessary generated files.

Do not rewrite the reports to align them with subsequent architectural decisions. They are historical evidence.

Preserve the full catalogue of Architect questions. Do not reduce it to twenty questions or turn it into an issue backlog. [An adviser] and the Architect will use the questions selectively during design sessions.

### 2. Preserve the distinction between evidence and architecture

Prepare a dedicated historical evidence location for Operation Rosetta.

Wayfinder describes the intended architecture. Research into existing implementations must not become part of its normative architectural descriptions.

Prefer a separately identifiable research archive, referenced from Wayfinder. If the evidence is retained in the Wayfinder repository, keep it explicitly outside the normative architecture documentation and normal architectural navigation.

Report the proposed placement before publication.

Do not publish the raw investigation reports to the public docsite without explicit approval.

### 3. Introduce a design handbook

Prepare a small, coherent design handbook within the Wayfinder documentation and docsite.

Its purpose is to explain how the Architect and [an adviser] develop the intended architecture, not to introduce additional procedural gates.

Follow existing Doc Kitty conventions and Wayfinder's established authority model. Reuse existing architectural principles and design-process documentation rather than duplicating them.

The handbook should initially cover the following concerns.

#### 3.1 Design from the problem

- Establish the meaning of the work independently of the system that coordinates it.
- Identify domain concepts and their relationships before allocating software responsibilities.
- Distinguish domain decomposition, bounded contexts and logical architecture.
- Establish desired semantics and guarantees before choosing implementation mechanisms.
- Evaluate existing implementations for suitability against the intended design, rather than deriving the design from implementation constraints.
- Treat architectural elaboration as iterative, not as a mandatory sequence of stage gates.

Retain the existing architectural elaboration diagram and reconcile references to it.

#### 3.2 Architectural reasoning and evidence

Distinguish:

- Intended conceptual semantics.
- Explicitly ratified architectural decisions.
- Published contracts.
- Observed implementation behaviour.
- Consumer behaviour.
- Historical evidence.
- Inference, candidate design and unresolved questions.

A discrepancy between these categories is not automatically a defect in the intended architecture.

Existing implementations may reveal useful capabilities, constraints, failure modes and assumptions. They do not determine the intended model.

Use concrete examples, counterexamples and acceptance scenarios to challenge architectural reasoning.

Prefer guarantees expressed independently of implementation details.

#### 3.3 Conceptual distinctions to preserve

Record the following as design guidance emerging from the Architect's discussions with [an adviser] and the Operation Rosetta research.

These are distinctions to preserve during architectural elaboration. Their detailed semantics and responsibility allocation remain subject to design.

| Distinction | Design guidance |
|---|---|
| Objective and Mission | An objective describes what we seek. A Mission is a particular undertaking in pursuit of an objective. An objective does not intrinsically determine Mission granularity. |
| Mission type and Mission | A Mission type is a reusable definition of how an undertaking may be conducted. A Mission is a particular undertaking, not the reusable definition. |
| Work definition and coordination | Defining how work may be conducted is distinct from coordinating a particular undertaking. |
| Governance applicability and compliance | Establishing that governance applies does not establish that the work complies with it. |
| Guidance and judgement | Guidance and values inform judgement without silently assuming decision-making authority. |
| Competency and authority | Suitability to perform work does not intrinsically confer authority to make decisions. |
| Vocabulary availability and contextual meaning | Access to vocabulary does not establish which meaning applies in a particular context. |
| Lifecycle termination and fulfilment | Reaching a terminal lifecycle state does not establish that the undertaking fulfilled its objective. |

Retain the existing conceptual diagram:

```mermaid
flowchart TD
    O["Objective<br/>What we seek"] -->|motivates| M["Mission<br/>A particular undertaking"]
    T["Mission type<br/>Reusable recipe"] -->|structures| M
    C["Active Charter<br/>Applicable governance"] -->|governs| M
    M -->|assessed for| F["Fulfilment<br/>What was accomplished"]
```

Explain that the diagram expresses conceptual relationships. It does not prescribe cardinality, persistence, runtime dependencies or a mandatory execution sequence.

#### 3.4 Architectural design sessions

Document our working approach:

1. Establish a coherent conceptual model through discussion.
2. Explore concrete examples from different domains.
3. Challenge the model using counterexamples and available evidence.
4. Identify semantic boundaries, guarantees and unresolved choices.
5. Formalise the resulting design and rationale.
6. Obtain explicit ratification where appropriate.

The question catalogue supports this process. It does not dictate its structure.

Use non-software examples where they help expose assumptions inherited from software development.

Retain the Meridian Press publishing experiment as a research reference, with its documented limitations. Do not present it as a demonstration of the Java Charter service or of complete Mission execution.

### 4. Integrate with the docsite

Make the handbook discoverable from the Wayfinder landing page and documentation navigation.

Clearly distinguish:

- How we design.
- What we have designed.
- What we have decided.
- What we have observed.

Use existing documentation tooling and visual conventions.

Prefer a small number of readable pages over a new documentation hierarchy with numerous empty placeholders.

Verify rendered diagrams, navigation, internal links and readability.

### 5. Boundaries of this assignment

This assignment concerns evidence preservation and documentation preparation.

Do not:

- Resolve the fifty Architect questions.
- Independently elaborate Mission or Charter semantics.
- Establish new architectural invariants.
- Change accepted ADRs.
- Treat research findings as ratified requirements.
- Initiate implementation remediation.
- Expand the legacy 4.0 release qualification scope.
- Design the future organisational intelligence capability.
- Merge, publish or ratify on behalf of the Architect.

Where the handbook overlaps existing documentation, propose consolidation rather than introducing competing sources of authority.

### 6. Handover

Prepare a draft PR and report:

- Where the research evidence has been preserved.
- Any evidence that could not be retained.
- The handbook's structure and docsite integration.
- Existing documentation reused or consolidated.
- Any apparent contradictions requiring Architect attention.
- Validation results.
- Decisions requiring explicit approval.

Once this preparation is complete, stop independent architectural elaboration.

The next design work will be conducted by the Architect and [an adviser].

Operation Rosetta — Question catalogue triage
Retain the complete catalogue of fifty questions as historical research evidence.
In addition, prepare a concise architectural discussion agenda. Aim for no more than twenty substantive questions, preferably fewer. Do not achieve the target through arbitrary deletion or by selecting the twenty highest-priority original questions.
Instead, classify the original questions according to whether they are:

* Already answered by established architectural direction or accepted Charter decisions.
* Implementation, compatibility or migration concerns rather than foundational design questions.
* Premature decisions that depend on unresolved conceptual semantics.
* Outside the current architectural scope.
* Duplicates or specific manifestations of a broader design concern.
* Genuine unresolved architectural choices.

For questions that appear answered, cite the relevant established direction or decision. Do not independently ratify an answer.
Group the remaining substantive questions into coherent design conversations. Candidate themes include Mission semantics, coordination, governance composition, governance over time, obligations and assurance, participation and authority, contextual knowledge, and effective human decision support.
For each conversation, provide:

* The underlying problem in plain language.
* Why it matters to the intended architecture.
* A concrete example, preferably independent of software development where appropriate.
* Relevant existing decisions and evidence.
* The genuinely unresolved choices and their consequences, where these can be established without inventing requirements.

Retain traceability to the original questions.
Do not turn this into a decision questionnaire, a remediation backlog or a request for bulk approval. The Architect and [an adviser] will explore these subjects conversationally and may discover that several questions resolve naturally through a coherent conceptual model.
The objective is to reduce cognitive burden, not merely reduce the number of question marks.
