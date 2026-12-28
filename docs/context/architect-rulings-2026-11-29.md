---
title: Architect's rulings on the inception review
description: The Architect's rulings of 2026-11-29 on the inception review - editorial corrections, founding sources, inception versus completeness, order of elaboration.
doc_status: active
updated: 2026-11-29T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record]
related:
  - context/founding-sources
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - plans/architectural-elaboration
---

# Architect's rulings on the inception review

> [!NOTE]
> **Source record.** The Architect's reply of 29 November 2026 to a review of the
> inception by three reviewers (pending changes, development level of the design
> pages, alignment). The text is the Architect's, unchanged. Formatting only was
> adjusted: the five numbered section titles are headings, the classification
> table has Markdown table rules, and the two quoted blocks are fenced as text.
> Section 3 concerns the legacy release in the Spec Kitty core repository and is
> kept because the reply is one document. This page is one of the
> [founding source records](./founding-sources.md).

Thank you. This is a useful assessment, particularly the distinction between delivered changes and actual closure of the underlying problems.

### 1. Immediate Wayfinder rulings

- ADR-0001 link corrections: permitted. Editorial corrections that preserve the semantics of an accepted decision are permissible. Record the nature of the correction explicitly. Immutability of architectural decisions should not imply unmaintainability of their documentation.
- ADR-0001 acceptance: I will explicitly reconfirm acceptance of the final merged revision on PR #1.
- Repository governance: verify the actual repository settings and update the governance page accordingly. This may be included in PR #2.
- Founding direction: establish an explicit, finite set of founding source records. Include the inception brief and distinguish source material from ratified architectural knowledge.
- Operator-experience principles: retain these as intended architectural direction. Their authority should derive from explicit architectural ratification, not their inclusion in historical investigation material.

### 2. Architectural inception versus completeness

The initial assignment was architectural inception, not the delivery of a complete architectural specification.

Distinguish actual defects in the existing documentation from architectural work that has not yet been undertaken.

| Finding | Classification |
|---|---|
| Unlabelled architectural relationships | Design elaboration |
| Incomplete coordination semantics | Design elaboration, high priority |
| Acceptance scenarios without observable outcomes | Assurance elaboration |
| Missing quality attribute fit criteria | Stakeholder and architectural elaboration |
| Undefined terminology | Knowledge development |
| Incorrect source attribution | Documentation defect |
| Untraceable approval | Governance defect |
| Unjustified strengthening of source requirements | Semantic alignment defect |

Do not indiscriminately convert all 35 minor findings into a remediation backlog.

Correct actual inconsistencies, misleading claims, and attribution defects. Retain observations about incomplete design as input to subsequent architectural work.

Incompleteness is permissible. False claims of completeness are not.

Wayfinder should facilitate architectural development, not impose an administrative burden upon it. We should avoid recreating the very pathology we are attempting to escape.

### 3. Legacy release qualification

The reported remediation efforts exhibit a recurring pattern: addressing individual manifestations of defects without establishing the underlying guarantees.

In particular:

- Correcting a dry-run forecast does not prevent destructive behaviour during execution.
- Preventing one route to an invalid state does not establish state integrity.
- Changing the nightly recapture mechanism does not establish release qualification.
- Labelling an incomplete capability in documentation does not necessarily inform the operator at the point of use.

Assess the outstanding remediation against the intended guarantees, rather than merely the presence of fixes or passing regression tests.

Do not expand the legacy release closeout into a comprehensive redesign. Establish the critical guarantees or explicitly contain the affected capabilities.

The objective of 4.0 is to provide a sufficiently dependable instrument with which to develop its successor. It is not to perfect the legacy implementation.

Regarding the service dependencies: a dependency declaration does not, by itself, constitute operational integration. Establish whether supported workflows require, invoke, or rely upon the services, and whether their inclusion introduces an operational or distribution dependency.

Regarding #7797: a substantial orchestrator contract change is presumptively outside the scope of a release-and-abandon closeout. Establish whether it is necessary for release qualification before considering inclusion.

Do not interpret this as authorisation to merge the outstanding PRs.

### 4. Architectural elaboration

I agree with the proposed prioritisation of coordination semantics.

We need to establish what coordination means before allocating its responsibilities across components or specifying how to assure those responsibilities.

The architectural elaboration should broadly proceed through:

1. Mission definition: configurable lifecycles and contracts.
2. Coordination semantics: transitions, guards, actions, and evidence.
3. Execution and outcomes: delegation, events, failure handling, and recovery.
4. Responsibility allocation: ownership and boundary contracts.
5. Architectural assurance: invariants and observable acceptance criteria.

This is a design dependency and prioritisation model, not a mandatory phase-gated process. Architectural work may proceed iteratively, and discoveries in one area may inform another.

The existing candidate quality attributes and invariants should inform this work throughout.

Prioritise the resolution of the founding source ambiguity and the elaboration of coordination semantics. Address D-06, D-07, and D-08 in the context of a coherent coordination model rather than as isolated administrative decisions.

### 5. Next steps

- Resolve the editorial corrections and governance alignment for PR #2.
- Reconfirm the acceptance of ADR-0001.
- Establish the founding source records.
- Correct substantive attribution and semantic alignment defects.
- Proceed with architectural elaboration, beginning with coordination semantics.
- Continue legacy release qualification independently.

No further comprehensive investigation cycle is required.

We have sufficient evidence to proceed with design. The objective is now to establish a coherent intended architecture, not to exhaustively catalogue the shortcomings of its predecessor.


* * *

In terms of aporoach, add the following to the repo's README file:

````text
Architectural elaboration

Wayfinder develops the intended architecture of the Spec Kitty ecosystem through progressive elaboration of its semantics, responsibilities, contracts, and guarantees.

Architectural development begins with understanding the problem and establishing the meaning of coordination. Responsibility allocation and implementation decisions follow from that understanding, rather than defining it.

The following model illustrates the primary direction of architectural elaboration:

flowchart TD
    MD["Mission definition<br/>Configurable lifecycles and contracts"]
    CS["Coordination semantics<br/>Transitions, guards, actions and evidence"]
    EO["Execution and outcomes<br/>Delegation, events and recovery"]
    RA["Responsibility allocation<br/>Ownership and boundary contracts"]
    AA["Architectural assurance<br/>Invariants and observable acceptance"]

    MD --> CS
    CS --> EO
    EO --> RA
    RA --> AA

This is a model of design dependencies and priorities, not a mandatory phase-gated development process.

Architectural development is iterative. Discoveries concerning execution, responsibility allocation, or assurance may inform and refine earlier design considerations. Quality attributes, architectural principles, and established invariants inform the entire process.

Wayfinder favours progressive elaboration over premature completeness. Draft architectural knowledge is expected to evolve as understanding develops.

Incompleteness is permissible. False claims of completeness are not.

The purpose of Wayfinder is to provide sufficient architectural direction for coherent, independent evolution without unnecessarily constraining how that evolution takes place.
````

Extended diagram for the documentation site

```text
flowchart TD
    Q["Architectural principles<br/>Quality attributes<br/>Established invariants"]

    subgraph EL["Progressive architectural elaboration"]
        direction TB
        MD["Mission definition<br/>Configurable lifecycles and contracts"]
        CS["Coordination semantics<br/>Transitions, guards, actions and evidence"]
        EO["Execution and outcomes<br/>Delegation, events and recovery"]
        RA["Responsibility allocation<br/>Ownership and boundary contracts"]
        AA["Architectural assurance<br/>Invariants and observable acceptance"]

        MD --> CS
        CS --> EO
        EO --> RA
        RA --> AA

        AA -. "Refine" .-> MD
    end

    Q -.-> MD
    Q -.-> CS
    Q -.-> EO
    Q -.-> RA
    Q -.-> AA
```

Sketch in attachment. Solid arrows represent primary design dependencies. Dashed arrows represent architectural guidance and feedback.
