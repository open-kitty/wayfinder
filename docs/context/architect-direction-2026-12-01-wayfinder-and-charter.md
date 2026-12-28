---
title: Architect's direction on Wayfinder and Charter
description: The Architect's direction of 2026-12-01 on PR 6, Charter authority and local copies, live governance and provenance, reconciliation with Charter, and the experiment.
doc_status: active
updated: 2026-12-01T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, charter, governance, provenance, experiment]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-interview-2026-12-01
  - plans/open-decisions
  - plans/composition-experiment
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
---

# Architect's direction on Wayfinder and Charter

The Architect's direction of 1 December 2026, "Architectural direction —
Wayfinder and Charter", given to the coordinating agent session in reply to a
recap of open decisions. The text is the Architect's, unchanged. The direction
came with a picture of the diagram in section 3; the diagram's source is kept
here. This page is a source record and is not edited to track later decisions.

## 1. Wayfinder PR #6

Proceed with the following direction:

- **ADR-0004:** Approved in principle, subject to final inspection and explicit acceptance of the wording. Preserve both the Core-specific decision and the broader principle of governed contract precedence. Adaptation does not mean blind compliance.
- **ADR-0003:** Investigation records may reside within Wayfinder. This is consistent with the distinction between using knowledge and owning its maintenance. No superseding ADR is necessary on this account.
- **PR #6:** Retain the coherent collection as one PR. Move towards final review rather than artificially splitting interdependent documentation.

Do not confuse approval of this direction with acceptance of every architectural proposal contained in the PR.

## 2. Charter — authority and local copies

The Charter service is authoritative.

A local copy may serve discrepancy detection, recovery, comparison, or offline availability. It does not constitute a competing source of authority.

Distinguish:

- Authority over the applicable Charter.
- Responsibility for maintaining local copies.
- Responsibility for detecting and communicating discrepancies.
- Authority to decide how to respond to discrepancies.

The operator deciding how to respond to a discrepancy does not imply that the operator arbitrarily selects which copy is authoritative.

Possible responses include investigating the discrepancy, accepting an intentional change, restoring an earlier configuration through an authorised operation, or suspending affected work.

Do not prescribe that every client must maintain a local copy. Let standalone use and the composition experiment inform responsibility allocation and appropriate mechanisms.

## 3. Live governance and historical reproducibility

Live governance remains the intended direction.

Historical reproducibility and live governance are complementary capabilities, not mutually exclusive alternatives.

Distinguish:

- Governance applicable now.
- Governance applicable when an earlier decision or action occurred.
- Evidence of the decision or action itself.
- The definition of the Mission being undertaken.

We should be able to reconstruct the relevant governance that applied to historical work without requiring that governance remain frozen throughout an undertaking.

A fingerprint alone does not provide reproducibility unless the referenced information remains retrievable.

The following diagram illustrates the conceptual information relationships. It does not prescribe a persistence model, responsibility allocation, or execution sequence.

```mermaid
flowchart TD
    G["Live governance<br/>Applicable guidance now"]
    D["Decision or action<br/>At a particular moment"]
    E["Work evidence<br/>What happened"]
    P["Governance provenance<br/>What applied then"]

    G --> D
    D --> E
    D --> P

    classDef governance fill:#7953b0,color:#fff,stroke:#9971d0
    classDef work fill:#16877d,color:#fff,stroke:#12665f
    classDef provenance fill:#c18a32,color:#fff,stroke:#986c26

    class G governance
    class D,E work
    class P provenance
```

Preserve this distinction in the relevant Wayfinder documentation.

The question of whether and under what circumstances a running Mission's definition can change remains open. Changing applicable governance is not necessarily equivalent to changing the lifecycle of an undertaking already in progress.

Do not prematurely select mechanisms for historical reconstruction.

## 4. Reconciliation with Charter

Raise the authoritative-state and live-governance decisions with the Charter runners now.

Examine the apparent differences with Charter ADR-0033 and other affected accepted records.

The Charter team should:

- Identify the actual semantic differences and their architectural consequences.
- Distinguish genuine contradictions from differences in terminology or implementation assumptions.
- Identify affected contracts and design documents.
- Propose explicit supersession where necessary.

Do not silently reinterpret accepted decisions.

This is not a blanket instruction to suspend Charter development. Continue work that is consistent with the intended direction, while avoiding further entrenchment of contradictory assumptions.

Remember that Core adapts to the intended Charter and Events contracts, rather than those contracts being constrained by the existing Core implementation.

## 5. Composition experiment

Prefer a small, genuine non-software undertaking over a synthetic demonstration.

A candidate is an article intended for publication on Penguin Pragmatic Patterns:

**When Local Success Produces Systemic Failure**

This is a candidate undertaking, not yet a commissioned writing assignment.

The experiment should exercise meaningful objectives, contextual guidance, relevant terminology, editorial judgement, and assessment of the actual outcome.

Observe how standalone Charter supports the undertaking, including:

- Retrieval and application of relevant guidance.
- Governance changes during work.
- Historical provenance.
- Authority and discrepancy handling.
- Contextual judgement.
- Friction, omissions and unnecessary complexity.

Do not turn these observation areas into mandatory lifecycle steps or artificial acceptance gates.

Core integration is not a prerequisite for the manual experiment.

## 6. Remaining editorial and design questions

### Positive counterexample

Retain the runner's escalation of the contradictory ADR-0004 scope instructions as a positive counterexample.

Identify it accurately as self-reported evidence. Do not inflate its evidential strength.

### Glossary

Align Charter-owned terminology, including Pack and Activation, with Charter's glossary.

Wayfinder may reference and contextualise these concepts but should not establish competing definitions.

Successor may be defined locally.

### Open design questions

Retain the following questions for architectural discussion:

- Whether a human participant constitutes an Execution Provider, or whether that abstraction represents the mechanism through which participation is coordinated.
- What messaging means within the Events responsibility, including its intended scope and boundaries.

Do not resolve either question through editorial wording alone.

### Immediate operating envelope

Standalone Charter and manual composition constitute the immediate focus.

This is a statement of strategic priority, not an exhaustive product capability boundary.

### Operation Dung Heap

Retain the historical investigation name.

The original consolidated investigation, verification qualifications and supporting evidence should be incorporated or referenced when made available.

Do not reconstruct missing evidence from recollection or treat historical implementation findings as normative architecture.

### Adviser attribution

Preserve original attribution where appropriate for publication. Explicitly identify editorial substitutions.

## 7. Repository housekeeping

The Architect reports that the requested deletion housekeeping has been performed.

Verify the archive tag and branch state rather than repeating destructive operations.

`docs-build` should be a required check alongside `docs-validate`. Verify the current ruleset and report any outstanding configuration.

## 8. Working approach

We are approaching the point where substantive domain design should take precedence over further preparation of the design environment.

Maintain the distinctions between:

- Architectural knowledge and applicable ways of working.
- Intended architecture and historical implementation evidence.
- Authority and information stewardship.
- Live governance and historical provenance.
- Participants and execution mechanisms.
- Architectural decisions and implementation choices.

Wayfinder is our map and compass. Charter provides applicable savoir-faire.

Both should support contextual understanding and judgement rather than substitute for them.

Human in charge.

Continue with proportionate editorial reconciliation, communicate the relevant decisions to the Charter team, and identify genuine architectural questions that require our attention.

Avoid introducing additional registers, approval gates, mandatory procedures or speculative subsystems merely to accommodate these clarifications.

Report remaining material uncertainties, validation results and any decisions still requiring explicit approval.
