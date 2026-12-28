---
title: Architect's closeout of the preparatory phase
description: The Architect's response of 2026-11-29 closing the architectural preparation phase, with direction on ADR-0003, the open questions and the unadopted coordination branch.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, strategic-design, closeout]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-response-2026-11-29-strategic-design
  - plans/strategic-design-conflicts
  - plans/design-sessions
  - ref: adr/0003-wayfinder-scope-authority-and-views
    note: The proposed wording that section 1 asks for.
---

# Architect's closeout of the preparatory phase

> [!NOTE]
> **Source record.** The Architect's response of 29 November 2026 (late
> evening) to the report that pull request
> [#3](https://github.com/open-kitty/wayfinder/pull/3) was ready for review. It
> reached this repository from the Architect through the coordinating agent
> session, which committed it in pull request #3. The text is the Architect's,
> unchanged. Formatting only was adjusted: the seven numbered section titles are
> headings. This page is not edited to track later decisions. It is a later
> ruling of the Architect, not a founding source
> ([source records](./founding-sources.md)).
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

Wayfinder — Preparatory phase closeout

## 1. ADR-0003

Preferred direction: replace the architectural perspectives in ADR-0001 §4 that conflict with the established scope of Wayfinder.

Do not merely append a scope statement that requires readers to reconcile contradictory provisions.

Preserve ADR-0001 as a historical decision and explicitly identify the provisions superseded by ADR-0003.

Distinguish:

- Architectural scope: intended architecture.
- Architectural authority: candidate or ratified intent.
- Architectural views: domain decomposition, bounded contexts, logical architecture, and other appropriate representations.

Historical observations and implementation evidence may be referenced as sources and rationale. They are not architectural descriptions that Wayfinder is responsible for maintaining.

Prepare the final proposed wording for explicit Architect approval.

## 2. Remaining semantic uncertainties

Retain C-08 through C-12, C-20, C-21, C-23, and C-24 as open design questions.

No independent resolution is requested.

For subsequent discussion, distinguish semantic ownership, decision authority, information stewardship, and physical persistence.

These are candidate conceptual distinctions, not newly ratified architectural invariants.

The bounded context canvases will be elaborated through architectural design sessions led by the Architect and [an adviser].

## 3. Placement decisions

The three reported placement decisions are provisionally acceptable.

Verify that:

- Pinned founding records identify the actual relevant historical revisions.
- Subsequent editorial changes cannot silently alter the historical source record.
- Page names and README navigation remain consistent with repository conventions and the intended reading experience.

Do not initiate another comprehensive review solely to reconsider these choices.

## 4. PR #3

Complete the remaining scope reconciliation.

Preserve the draft status of candidate architectural knowledge.

Perform proportionate visual verification:

- GitHub-rendered README diagrams.
- Representative non-canvas pages at mobile width.
- Canvas readability and navigation.
- Documentation site deployment after merge.

Report any verification that cannot be performed.

Prepare the PR for final Architect review and merge. Outstanding domain semantics are not merge blockers for explicitly draft documentation.

## 5. PR #4

Proceed towards ordinary review and merge of the reproducible site build changes.

Verify that the lockfile does not contain credentials or environment-specific configuration that prevents reproducibility.

The Architect will arrange for "docs-build" to become a required check alongside "docs-validate".

Coordinate the merge order of PRs #3 and #4 as necessary, and rerun affected validation after integration.

## 6. Coordination semantics branch

Do not merge "claude/wayfinder-coordination-semantics".

Preserve its head commit through an explicitly labelled archival reference, identifying it as an unadopted exploratory design.

Ensure useful open questions have been retained in the discussion companion.

Once preservation is verified, delete the working branch.

Do not maintain a parallel architectural baseline.

## 7. Conclusion of preparatory work

Following integration and deployment verification, conclude the architectural preparation phase.

Do not independently initiate further domain decomposition, coordination semantics design, or component allocation.

The next architectural work will originate from design sessions between the Architect and [an adviser].

The squads will subsequently assist with formalisation, constructive challenge, traceability, visualisation, and validation.

The objective is to enable architectural design, not to indefinitely prepare for it.

No additional merge or architectural ratification authority is implied by this response.
