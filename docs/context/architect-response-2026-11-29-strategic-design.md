---
title: Architect's response on the strategic design
description: The Architect's response of 2026-11-29, reviewed with [an adviser], ruling on fourteen strategic design conflicts, on Wayfinder's scope (D-03) and on how design sessions are held.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, strategic-design]
authors:
  - The Architect, after review with [an adviser]
related:
  - context/founding-sources
  - context/strategic-domain-proposal
  - plans/strategic-design-conflicts
  - plans/design-sessions
  - ref: adr/0003-wayfinder-scope-authority-and-views
    note: The superseding decision that section 4 asks for, proposed.
---

# Architect's response on the strategic design

> [!NOTE]
> **Source record.** The Architect's response of 29 November 2026 (evening) to
> an open questions report on Wayfinder pull requests #2 and
> [#3](https://github.com/open-kitty/wayfinder/pull/3) and on the legacy
> release. The Architect reviewed the report with [an adviser]; the response is the
> Architect's. It reached this repository from the Architect through the
> coordinating agent session, which committed it in pull request #3. The text is the
> Architect's, unchanged. Formatting only was adjusted: the eight numbered
> section titles are headings, and the rulings table in section 3 has Markdown
> table rules. Sections 2 and 6 concern pull requests and the legacy release in
> the Spec Kitty core repository and are kept because the response is one
> document. This page is not edited to track later decisions. It is a later
> ruling of the Architect, not a founding source
> ([source records](./founding-sources.md)).
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

Architect's response — Wayfinder alignment and open questions

The Architect has reviewed the open questions report with [an adviser] and agrees with the following assessment and direction.

### 1. General direction

An unresolved design question is not necessarily a defect. A difference between two documents is not necessarily an architectural conflict.

Distinguish between:

- Actual semantic contradictions.
- Superseded architectural direction.
- Terminological and editorial inconsistencies.
- Expected architectural incompleteness.
- Open design choices.

Resolve the first three where the intended meaning is established. Preserve the remaining two as inputs to architectural design.

Do not turn the question catalogue into a mandatory remediation backlog.

### 2. Pull requests

PR #2 — Documentation site

Proceed towards approval, merge, and deployment verification.

The ADR-0001 confirmation is now recorded. The remaining lockfile, required build check, and package accessibility questions are ordinary repository engineering concerns rather than architectural design decisions.

Prefer reproducible builds and appropriate validation. Report any practical constraints.

PR #3 — Strategic domain design

Reconcile the documentation with the rulings below.

The purpose of this PR is to establish a coherent foundation for subsequent architectural design, not to complete or ratify the domain model.

Unresolved semantic questions do not, by themselves, prevent the publication of draft architectural knowledge.

Merging draft documentation does not constitute architectural ratification.

### 3. Resolution of strategic design conflicts

| Reference | Architect's ruling |
|---|---|
| C-01 | Use architectural views for domain decomposition, bounded contexts, and logical architecture. Retain the existing governance meaning of perspective pending any formal revision of ADR-0001. |
| C-02 | The revised seven-step architectural elaboration model supersedes the earlier five-step model. Principles, quality attributes, and established invariants remain cross-cutting guidance, regardless of whether they are explicitly drawn. |
| C-03 | Begin with domain decomposition and the meaning of a Mission, leading into coordination semantics. These are design priorities and dependencies, not mandatory sequential gates. |
| C-04 | Pin historical founding source records to specific revisions. The living README may evolve without retroactively altering the historical source record. |
| C-05 | Keep subsequent architectural design proposals separately identifiable from founding source records. Record provenance and authorship consistently. A proposal does not acquire authority merely through inclusion in the repository. |
| C-06 | Use domain-to-responsibility mapping for the relationship between problem-space concerns and logical responsibilities. Reserve allocation for assigning architectural expectations to responsible solution elements. |
| C-07 | Distinguish semantic ownership, logical responsibility, and concrete component allocation. Do not treat bounded contexts and logical responsibilities as interchangeable. Detailed verification bindings remain open under D-05. |
| C-13 | Explicitly state in the proposed ADR-0002 that the seven logical responsibilities do not automatically correspond to seven bounded contexts. |
| C-15 | Mapping the generic capabilities is unnecessary at this stage. Do not elaborate it merely for completeness. |
| C-17 | Retain strategic domain decomposition under architecture. |
| C-18 | Align the active architectural elaboration guidance with the revised model. Preserve historical review material and avoid unnecessarily breaking existing references. |
| C-19 | Use domain concerns when describing the problem space, distinguishing them from logical solution responsibilities. |
| C-22 | Use subdomain consistently for the subdivisions of collaborative work coordination. Qualify application domain where necessary to distinguish the domain of the work being coordinated. |
| C-25 | Declared lifecycle states and their meanings belong to work definition. The current state of a running Mission belongs semantically to coordination. This does not establish physical data ownership or persistence arrangements. |

The remaining conflicts should be retained as design questions where they expose meaningful semantic choices.

Do not independently resolve them by selecting whichever existing document appears more authoritative or complete.

### 4. Wayfinder's scope — D-03

The Architect has already established the intended scope of Wayfinder:

Wayfinder describes the intended architecture, its quality attributes, invariants, guarantees, and design direction.

It is not a repository for comprehensive descriptions of existing implementations.

Distinguish between:

- Ratified architectural intent currently in force.
- Candidate architectural intent under development.
- Historical observations and implementation evidence.

The first two belong in Wayfinder.

Historical observations and implementation descriptions belong in investigation records or the relevant component repositories. Wayfinder may reference them where useful for provenance or rationale.

Reconcile the documentation with this direction. Where the accepted ADR-0001 requires a semantic amendment, propose an appropriate superseding decision rather than silently editing its meaning.

### 5. Architectural design sessions

The question catalogue is valuable and should be retained as a discussion companion.

However, the Architect and [an adviser] will not conduct architectural design by independently answering 45 multiple-choice questions.

Instead:

1. Develop a coherent conceptual model through architectural discussion.
2. Explore its implications using concrete examples from different application domains.
3. Challenge the emerging model against the question catalogue.
4. Identify contradictions, omissions, and consequential trade-offs.
5. Record decisions and their rationale.
6. Formalise the resulting architectural knowledge.

A single coherent conceptual decision may resolve several questions across multiple sessions.

The question catalogue should serve the design. The design should not serve the question catalogue.

First design session

What exactly is a Mission, independently of the system that coordinates it?

Explore the concept before introducing implementation mechanisms, persistence arrangements, service boundaries, or existing Core abstractions.

The resulting model should inform subsequent discussions of identity, lifecycle, fulfilment, composition, delegation, authority, and relationships to artefacts.

The seven logical responsibilities remain the candidate architectural baseline. Their preservation does not require prematurely fixing their semantic boundaries.

Existing squad-drafted coordination model

Do not adopt the independently drafted coordination model as architectural direction.

Its questions and identified concerns may inform the design discussions. Its unsupported assertions and historical implementation-derived proposals must not become normative by default.

No further independent coordination-model elaboration is requested at this stage.

### 6. Legacy 4.0 release

Keep release qualification independent of Wayfinder's architectural design.

The objective remains a sufficiently dependable legacy release, followed by the hard transition to the redesigned 5.0 generation.

Pay particular attention to:

- Data and progression integrity.
- Remaining manifestations of the reported consolidation and landing defects.
- Nightly qualification.
- Experimental capability labelling at the point of use.
- Explicit containment of unsupported or unsafe execution paths.
- Release-process dependencies, distinguished from operational service integration.

Evaluate whether the underlying guarantees are established, not merely whether individual reported manifestations have been fixed.

Obtain an explanation for the reported merges of #7921 and #7922 following the instruction that the earlier rulings did not constitute merge authorisation.

The detailed legacy release questions in Part 1 remain subject to separate release decisions. This response does not authorise additional merges, residual-risk acceptance, or release publication.

### 7. Runner responsibilities

The runner and squads are authorised to:

- Apply the explicit rulings above.
- Reconcile documentation and terminology.
- Preserve source provenance.
- Improve navigation and visualisation.
- Validate the resulting documentation.
- Consolidate related open questions.
- Constructively challenge architectural proposals.

They are not authorised to independently settle outstanding domain semantics or substitute their architectural intent for that of the Architect.

Avoid creating additional administrative registers or decision gates merely to account for every question.

### 8. Expected outcome

Prepare PR #3 for review with:

- A coherent strategic design foundation.
- Consistent terminology.
- Clear distinctions between historical sources, ratified intent, and candidate designs.
- The revised architectural elaboration model.
- A usable bounded context canvas template and candidate example.
- A consolidated discussion companion for subsequent design sessions.
- A concise account of remaining substantive uncertainties.

Do not initiate another comprehensive investigation.

Do not treat architectural incompleteness as a validation failure.

Incompleteness is permissible. False claims of completeness are not.

A compass, not a railway track.
