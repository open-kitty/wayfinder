---
title: Rulings on the release runway
description: "The Architect's rulings of 2026-12-12 on Doc Kitty 0.8.0, Charter rc.4 and applicable environments, Charter and Doc Kitty engineering, and delegated authority."
doc_status: active
updated: 2026-12-12T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, enlightened-kitty, release, charter, doc-kitty]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-12-sense-making-and-charter-boundary
  - context/glossary
---

# Rulings on the release runway

> [!NOTE]
> **Source record.** Rulings given by the Architect on 12 December 2026,
> after decision support from [the Architect's delegate], and recorded
> verbatim by [the dispatching session] on its working branch (wayfinder
> `claude/confident-sagan-5q30br` at `8fa30fd`,
> `dispatch/2026-12-12-architect-rulings-release-runway.md`), from which
> the curator session copied them. The record begins at the rulings' own
> first line; the dispatching session's title, front matter and provenance
> line are replaced by this note. The text is otherwise unchanged, except
> that designations of agents and sessions are replaced by neutral phrases
> in square brackets, as for earlier records ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079));
> where an attribution carries authority, the role is kept, so the
> authority line reads "Architect, following decision support from [the
> Architect's delegate]". This page ratifies nothing, changes no status
> and is not edited to track later decisions.
>
> **What it holds.** Rulings on the release runway of Doc Kitty 0.8.0 and
> Charter rc.4, a steer to include the applicable-environment capability
> in rc.4 where reasonably achievable, three Charter and several Doc Kitty
> engineering decisions, and the delegated authority for ordinary
> engineering. Most of it concerns component work, which each component
> plans in its own repository; it is recorded here because it carries the
> Architect's direction, among it that independent deployment is to be
> recorded as the established architectural direction (section 2), as
> decided in the [direction of 12 December
> 2026](./architect-direction-2026-12-12-sense-making-and-charter-boundary.md).

Operation: Enlightened Kitty
Date: 12 December 2026
Authority: Architect, following decision support from [the Architect's delegate]

## 1. Doc Kitty 0.8.0

**R-1 — Release scope.** Approved with qualification. Include the proposed completed and near-completed capabilities and correct the print-route defect. Include #463 if necessary for meaningful qualification against Wayfinder's intended documentation structure. Logical grouping and navigation are important consumer capabilities, not merely cosmetic improvements. Defer other outstanding issues where they do not prevent meaningful qualification.

**R-2 — Publication.** Hold publication until the agreed release scope is implemented, reviewed and qualified against the actual Wayfinder docsite. Continue ordinary engineering and landing activities without further referral where already authorised.

**R-3 — Issue creation.** Authorised. File the eleven identified issue drafts, checking for duplicates and distinguishing defects, capability gaps and design proposals. Recording a product need does not constitute a commitment to implement it.

## 2. Charter rc.4

Proceed with bounded remediation and qualification.

- Review, qualify and land #703 and #708.
- Establish the purpose and existing guarantees relevant to #706 before deciding.
- Assess the actual vulnerability and exposure associated with Sonar S5443.
- Record independent deployment as the established architectural direction.
- Provide the actual O2 release-gate definition for decision.
- Document remaining known limitations.
- Run the appropriate release qualification, including "verifyAll", against the intended release head.

Publication remains subject to separate Architect authorisation.

**Additional Architect steer — applicable environments.** The Architect wishes to include the new applicable-environment capability in the next release candidate if reasonably achievable. This capability materially advances Charter towards its intended purpose and provides actors with intellectual background for assessing applicability and suitability. Treat it as a preferred inclusion for rc.4, not an unconditional release blocker. Prioritise the E1–E3 collaboration accordingly. Seek a coherent increment encompassing:

- Representation of applicable environments and relevant environmental forces.
- Deterministic evaluation of explicitly evaluable applicability conditions.
- Provision of actor-interpretable considerations.
- Preservation of normative character and legitimate discretion.
- Representative updated Open-Packs artefacts.
- Demonstration through an independently useful Charter consumer scenario.

Do not reduce the increment to schema additions without meaningful consumption. Charter's independent utility is an explicit objective. Core integration is a subsequent application of that capability, not its defining purpose. Report the expected implementation effort, dependencies and qualification implications before establishing the final rc.4 scope.

## 3. Charter engineering decisions

**C-1 — Identifier collision.** Establish whether #704 concerns a violation of global identity guarantees or an incompatibility arising during composition. Choose the correction accordingly. Do not prohibit the coexistence of independently valid offerings merely because particular combinations would be invalid.

**C-2 — Profile specialisations.** Provide the relevant ADR-0078 D4 wording, the intended guarantee, representative scenarios and the observed implementation behaviour. Refer the consequential semantic choice before implementation.

**C-3 — Token reshape.** Provide the proposed permission matrix, authentication scenarios and compatibility assessment. Plain bearer tokens with operation-specific scopes appear promising, including "offering:write", but the complete security contract change has not yet been approved.

## 4. Doc Kitty engineering

Authorised:

- Bounded recovery of #459 after 0.8.0.
- Narrowly scoped GitHub Actions permissions for PR creation.
- Visible ADR-index workflow failures.
- Throwaway consumer qualification of token-only installation.
- Non-publishing release rehearsal.

Assess #455's Sonar findings on their merits. Package visibility remains a separate product decision.

## 5. Delegated authority

Continue ordinary engineering within the established objectives, constraints and authorisations. Refer consequential architectural, compatibility, security and publication decisions. Do not require the Architect to approve individual implementation mechanics or routine issue creation. Legacy RC9 qualification remains independent.

## 6. Next decision round

[the Architect's delegate] and the Architect will address applicable-environment semantics, normative character and the associated E1–E4 design questions next. Prepare supporting examples and evidence where requested. Continue unaffected work in parallel.
