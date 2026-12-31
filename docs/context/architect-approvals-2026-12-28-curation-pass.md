---
title: "Approvals of the curation pass: the Architect's answers of 28 December 2026"
description: "The Architect approves 273 pages in five batches, rules that Candidate marks do not bar approval, settles D-12 points 1, 3 and 4 for these pages, and retires six."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, approval, d-12, curation, publication]
authors:
  - The Operator, as the Architect, first-hand
related:
  - context/founding-sources
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - plans/open-decisions
---

# Approvals of the curation pass: the Architect's answers of 28 December 2026

> [!NOTE]
> **Source record.** The Operator, who also holds the Architect role, gave
> these answers first-hand on 28 December 2026, in the question dialog of
> the curation session (`session_01E5wJUBaSaErHdzGFPPA8RU`). That session ran
> the curation pass the Operator commissioned that day (Spec Kitty Op
> `01MAXQYJ1DRCPHC24GGZR07HNA`), and wrote this record. The questions are
> quoted below as the session put them, with each answer exactly as chosen.
> The first four were answered at 07:56:50 UTC and the last two at
> 07:58:03 UTC; these are the times the session received the answers. The
> `verified` stamps carry them.
>
> The text inside the block hashes to SHA-256
> `6ae9a59d211a7f9a97fed569e8f2062f9d5803b1e43d8c2786a72b04984a0e61` (UTF-8, one trailing newline).
>
> **Standing.** The Architect's approval of the pages listed below, by the
> act of [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2, with the markers entered on his explicit instruction (`AGENTS.md`). It
> also records his rulings on three points of
> [D-12](../plans/open-decisions.md#approval-in-wayfinder-beyond-adr-0001)
> for these pages. This record itself approves nothing further and is not
> edited to track later decisions.

## The questions and answers, first-hand

```text
Question (B1 records): Batch B1, Wayfinder curation pass: 129 source records and 123 changelog entries (252 pages) are faithful and well formed after the fixes in draft PR #179. They are drafts, so they get no comments. ADR-0001 leaves open which pages that hold no architectural knowledge may leave draft, and by what act (D-12 points 3 and 4). Making a record `active` with a `verified` stamp would read as approving it, which contradicts each record's own "approves no page". Full rationale: https://github.com/open-kitty/wayfinder/blob/docs/curation-publish-pass/docs/research/curation-publish-pass-2026-12/README.md. How should these 252 pages leave draft?
Options: New record status (Recommended) | Active with accuracy stamp | Keep them draft
Option "Active with accuracy stamp" read: All 252 pages become `active` with your `verified` stamp. You rule (D-12 point 3) that on these pages the stamp means "checked as a faithful record", not architectural approval.
Answer: Active with accuracy stamp

Question (B2 hubs): Batch B2, Wayfinder curation pass: publish these 8 hub and operations pages as `active`, with your `verified` stamp? They are README.md (home), adr/README.md, context/README.md, context/audience/README.md, operations/README.md, operations/repository-governance.md, handbook/README.md and plans/README.md. They hold no architectural knowledge. Each now lists its section correctly, and repository governance matches the files it describes (fixed in draft PR #179). Approving them also answers D-12 point 3 for hubs and operations pages.
Answer: Publish all 8

Question (B3 handbook): Batch B3, Wayfinder curation pass: approve these 4 handbook pages as `active` (an approval of the design guidance): bounded-context-canvas-template, design-from-the-problem, distinctions and reasoning-and-evidence? After the fixes in draft PR #179, the opposed reviewer found them consistent with the methodology, the ways of working and the accepted ADRs.
Answer: Approve all 4

Question (B4 ruling): Ruling B4, Wayfinder curation pass: may a page be `active` while it explicitly marks some of its own statements Candidate? Almost every architecture, plans and context-knowledge page does (D-12 point 1, read broadly). Approving such a page would approve its Decided and unmarked text and the statement "X is Candidate", not X. Every later edit would need re-approval. Ruling yes lets me bring you the 10 strongest pages next: six domain pages, the sense-making meta model, discover-before-building, the vision and the architecture hub.
Answer: Yes, Candidate marks allowed (Recommended)

Question (B4 pages): Batch B4, Wayfinder curation pass, following your ruling that Candidate marks are allowed: approve these 9 pages as `active`? Each keeps its explicit Candidate marks, which stay proposals; what is approved is its Decided and unmarked text. The pages: operational-awareness, collaborative-execution, strategic-coordination, work-context, undertakings-and-coordination and contextual-governance (all six in architecture/domain/); the sense-making meta model (only your diagram is yours; the reading is marked Candidate); discover-before-building (ADR-0009 covers the seven steps; the rest is Candidate); and the vision (its reading table is unmarked, and UK-43 stays explicitly unconfirmed). The opposed reviewer found each consistent with the rulings to 27 December. The architecture hub is held back: its reading order lacks the ecosystem portfolio, and its 'How current' note is stale. Reasons per page are in the inventory of draft PR #179.
Answer: Approve all 9

Question (B5 retire): Batch B5, Wayfinder curation pass: retire these 6 pages? (1) ADR-0002 (founding logical architecture) becomes `superseded`, with ADR-0005 in `related`. You already withdrew it on 11 December, so only its doc_status catches up. (2) Five plans pages from before the reconciliation of 11 December become `deprecated`: design-sessions, discussion-agenda, elaboration-inputs, strategic-design-conflicts and strategic-design-validation. Each already says 'A record from before the reconciliation of 11 December 2026', and their open items are mapped to the worklist in the Clear Deck question triage, so nothing is lost. Note: ADR-0001 §5 has no route from a never-approved page to `deprecated`; your answer settles that for these pages.
Answer: Retire all 6
```

## What was decided

- **Records and changelog entries may be `active` (D-12 points 3 and 4).**
  On a source record or a changelog entry, the `verified` stamp means
  "checked as a faithful record", not architectural approval. No status of
  their own is added. A record keeps its own standing: an `active` source
  record approves no page and accepts no decision record beyond what it
  says itself.
- **Hubs and operations pages may be `active` (D-12 point 3),** by the same
  act as a knowledge page.
- **Candidate marks do not bar approval (D-12 point 1, read broadly).** A
  page may be `active` while it explicitly marks some of its own statements
  *Candidate*. Approval covers its Decided and unmarked text and the
  statement that X is Candidate, not X itself. The marks stay proposals,
  and every later edit to the page needs re-approval.
- **A never-approved page may be retired directly** to `deprecated` or
  `superseded`, for the six pages of batch B5.
- **The pages, as fixed in
  [pull request 179](https://github.com/open-kitty/wayfinder/pull/179):**

### B1: source records and changelog entries (252 pages), `active`, accuracy stamp

- `changelog/2026-11-29-architectural-inception.md`
- `changelog/2026-11-29-publication.md`
- `changelog/2026-11-29-strategic-domain-design.md`
- `changelog/2026-12-01-design-handbook.md`
- `changelog/2026-12-01-strategic-direction.md`
- `changelog/2026-12-03-charter-proposal-and-composition.md`
- `changelog/2026-12-07-domain-architecture.md`
- `changelog/2026-12-07-site-navigation.md`
- `changelog/2026-12-08-charter-cartography.md`
- `changelog/2026-12-08-operation-crime-scene.md`
- `changelog/2026-12-08-purpose-before-proxy.md`
- `changelog/2026-12-09-independent-lives-write-up.md`
- `changelog/2026-12-09-organisational-domain.md`
- `changelog/2026-12-10-directive-056.md`
- `changelog/2026-12-11-operation-clear-deck.md`
- `changelog/2026-12-11-operation-hidden-treasure.md`
- `changelog/2026-12-11-untangled-kitty-and-ocdd.md`
- `changelog/2026-12-12-afternoon-decision-sheet.md`
- `changelog/2026-12-12-ai-assisted-establishment.md`
- `changelog/2026-12-12-dispatcher-habits.md`
- `changelog/2026-12-12-knowledge-establishment-and-guidance.md`
- `changelog/2026-12-12-operation-first-assembly.md`
- `changelog/2026-12-12-rulings-b2-b3.md`
- `changelog/2026-12-12-rulings-enlightened-kitty.md`
- `changelog/2026-12-12-sense-making-and-charter-boundary.md`
- `changelog/2026-12-13-clear-bearings-reconciliation.md`
- `changelog/2026-12-13-doc-kitty-0-8-0.md`
- `changelog/2026-12-13-option-a-confirmation.md`
- `changelog/2026-12-13-proportionate-review-and-corroboration.md`
- `changelog/2026-12-13-verified-on-active-pages.md`
- `changelog/2026-12-14-cartographers-compass.md`
- `changelog/2026-12-14-designations-and-drawbridge.md`
- `changelog/2026-12-14-roadmap-reconciled.md`
- `changelog/2026-12-16-open-kitty-org-move.md`
- `changelog/2026-12-16-operation-bring-down-the-house.md`
- `changelog/2026-12-16-operation-native-kitty.md`
- `changelog/2026-12-16-saving-grace-sg6-reconciliation.md`
- `changelog/2026-12-17-event-horizon-intended-architecture.md`
- `changelog/2026-12-17-first-contact-write-rule.md`
- `changelog/2026-12-17-governance-responsibility-transfer.md`
- `changelog/2026-12-17-operation-event-horizon.md`
- `changelog/2026-12-17-operation-front-door.md`
- `changelog/2026-12-17-operation-loose-ends.md`
- `changelog/2026-12-17-operation-open-channel.md`
- `changelog/2026-12-17-standing-orientation.md`
- `changelog/2026-12-17-ways-of-working-and-spec-kitty.md`
- `changelog/2026-12-18-event-horizon-guards-note.md`
- `changelog/2026-12-18-event-horizon-reconciliation.md`
- `changelog/2026-12-18-front-door-trials.md`
- `changelog/2026-12-18-operation-false-dawn.md`
- `changelog/2026-12-18-operation-living-blueprint.md`
- `changelog/2026-12-19-clear-bearings-register-reconciliation.md`
- `changelog/2026-12-19-establishment-by-interview.md`
- `changelog/2026-12-19-front-door-conclusion.md`
- `changelog/2026-12-19-landing-confirmation-ruling.md`
- `changelog/2026-12-19-native-distribution-direction.md`
- `changelog/2026-12-19-native-distribution-research.md`
- `changelog/2026-12-19-operation-open-reach.md`
- `changelog/2026-12-19-provisioning-and-product-composition.md`
- `changelog/2026-12-19-reconciliation-event-research.md`
- `changelog/2026-12-19-release-build-margin.md`
- `changelog/2026-12-19-senses-of-skill.md`
- `changelog/2026-12-19-standing-practice.md`
- `changelog/2026-12-20-clockwork-q5-answer.md`
- `changelog/2026-12-20-clockwork-reconciliation-applied.md`
- `changelog/2026-12-20-clockwork-reconciliation.md`
- `changelog/2026-12-20-deferred-release-statements.md`
- `changelog/2026-12-20-front-door-reach.md`
- `changelog/2026-12-20-g11-dispositions.md`
- `changelog/2026-12-20-keystone-clockwork-handover.md`
- `changelog/2026-12-20-keystone-d1-d4.md`
- `changelog/2026-12-20-keystone-q1-q4.md`
- `changelog/2026-12-20-operation-canary.md`
- `changelog/2026-12-20-operation-clockwork-answers.md`
- `changelog/2026-12-20-operation-clockwork-archaeology-debrief.md`
- `changelog/2026-12-20-operation-clockwork-archaeology.md`
- `changelog/2026-12-20-operation-clockwork.md`
- `changelog/2026-12-20-operation-forward-bearings.md`
- `changelog/2026-12-20-release-conditions-1-and-4.md`
- `changelog/2026-12-20-release-descriptions-pointed-at-a2.md`
- `changelog/2026-12-20-roadmap-corrective-rc9.md`
- `changelog/2026-12-20-rulings-on-outstanding-decisions.md`
- `changelog/2026-12-21-common-ground-catalogue.md`
- `changelog/2026-12-21-definition-continuity-execution-trust-api.md`
- `changelog/2026-12-21-doc-kitty-0-9-0.md`
- `changelog/2026-12-21-keystone-gap-rulings.md`
- `changelog/2026-12-21-keystone-reconciliation.md`
- `changelog/2026-12-21-operation-clockwork-working-files.md`
- `changelog/2026-12-21-operation-crossroads.md`
- `changelog/2026-12-21-unavailable-provider-transitional.md`
- `changelog/2026-12-22-ancestral-debt-follow-up.md`
- `changelog/2026-12-22-common-ground-decision-solicitation.md`
- `changelog/2026-12-22-crossroads-curation.md`
- `changelog/2026-12-22-crossroads-worklist-homes.md`
- `changelog/2026-12-22-operation-ancestral-debt.md`
- `changelog/2026-12-22-operation-clockwork-follow-up.md`
- `changelog/2026-12-22-shared-label-taxonomy.md`
- `changelog/2026-12-23-afterimage-dispositions.md`
- `changelog/2026-12-23-operation-afterimage.md`
- `changelog/2026-12-24-events-13-answers.md`
- `changelog/2026-12-24-operation-front-door-ii.md`
- `changelog/2026-12-25-architectural-affordances.md`
- `changelog/2026-12-25-ecosystem-evaluation.md`
- `changelog/2026-12-25-events-ledger-rulings.md`
- `changelog/2026-12-25-events-persistence-and-checkout-independence.md`
- `changelog/2026-12-25-events-persistence-and-continuity.md`
- `changelog/2026-12-25-events-reads-and-storage-boundary.md`
- `changelog/2026-12-25-events-write-contract.md`
- `changelog/2026-12-25-macos-expected-not-qualified.md`
- `changelog/2026-12-25-orchestrator-api-withdrawal.md`
- `changelog/2026-12-25-system-context-reconciliation.md`
- `changelog/2026-12-25-undertaking-progression-reconciled.md`
- `changelog/2026-12-26-delivery-and-preservation.md`
- `changelog/2026-12-26-doc-kitty-0-9-1-open-kitty-theme.md`
- `changelog/2026-12-26-events-full-cut.md`
- `changelog/2026-12-26-ghost-town.md`
- `changelog/2026-12-26-operation-open-reach-landed.md`
- `changelog/2026-12-26-spec-kitty-org-references-retired.md`
- `changelog/2026-12-27-eupl-licensing-decisions.md`
- `changelog/2026-12-27-kitty-variation-home-correction.md`
- `changelog/2026-12-27-labels-six-tracker-conventions.md`
- `changelog/2026-12-28-doc-kitty-0-10-0-page-comments.md`
- `changelog/README.md`
- `context/architect-acceptance-2026-12-01-adr-0004.md`
- `context/architect-acceptance-2026-12-16-adr-0007.md`
- `context/architect-answer-2026-12-20-clockwork-q5.md`
- `context/architect-answers-2026-12-11-clear-deck.md`
- `context/architect-answers-2026-12-12-first-assembly.md`
- `context/architect-answers-2026-12-18-front-door.md`
- `context/architect-answers-2026-12-19-senses-of-skill.md`
- `context/architect-answers-2026-12-20-clockwork.md`
- `context/architect-answers-2026-12-21-keystone-reconciliation.md`
- `context/architect-answers-2026-12-24-events-13.md`
- `context/architect-authorisation-2026-12-12-enlightened-kitty-i1.md`
- `context/architect-brief-2026-12-01-design-handbook.md`
- `context/architect-clarification-2026-12-12-ai-assisted-establishment.md`
- `context/architect-closeout-2026-12-16-bring-down-the-house.md`
- `context/architect-commission-2026-12-18-living-blueprint.md`
- `context/architect-commission-2026-12-19-clear-bearings.md`
- `context/architect-commission-2026-12-20-keystone-clockwork.md`
- `context/architect-commission-2026-12-21-common-ground.md`
- `context/architect-commission-2026-12-21-wayfinder-reconciliation.md`
- `context/architect-commission-2026-12-23-afterimage-retirement.md`
- `context/architect-confirmation-2026-12-05-markers-and-personas.md`
- `context/architect-confirmation-2026-12-13-option-a.md`
- `context/architect-correction-2026-12-16-bring-down-the-house-d1.md`
- `context/architect-correction-2026-12-27-kitty-variation-home.md`
- `context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md`
- `context/architect-definition-2026-12-13-proportionate-review-and-corroboration.md`
- `context/architect-direction-2026-12-01-coherence.md`
- `context/architect-direction-2026-12-01-core-adapts.md`
- `context/architect-direction-2026-12-01-ecosystem-composition.md`
- `context/architect-direction-2026-12-01-final-wording.md`
- `context/architect-direction-2026-12-01-principle-views-authorisation.md`
- `context/architect-direction-2026-12-01-reconciliation.md`
- `context/architect-direction-2026-12-01-research-placement.md`
- `context/architect-direction-2026-12-01-wayfinder-and-charter.md`
- `context/architect-direction-2026-12-03-charter-proposal.md`
- `context/architect-direction-2026-12-05-charter-undertaking.md`
- `context/architect-direction-2026-12-07-cartography-clarification.md`
- `context/architect-direction-2026-12-07-navigation.md`
- `context/architect-direction-2026-12-07-operation-cartography.md`
- `context/architect-direction-2026-12-08-charter-cartography.md`
- `context/architect-direction-2026-12-08-purpose-before-proxy.md`
- `context/architect-direction-2026-12-09-organisational-domain.md`
- `context/architect-direction-2026-12-11-clear-deck.md`
- `context/architect-direction-2026-12-11-hidden-treasure.md`
- `context/architect-direction-2026-12-11-historical-calcification.md`
- `context/architect-direction-2026-12-11-ocdd.md`
- `context/architect-direction-2026-12-11-untangled-kitty-baseline.md`
- `context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md`
- `context/architect-direction-2026-12-11-untangled-kitty.md`
- `context/architect-direction-2026-12-12-operation-enlightened-kitty.md`
- `context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md`
- `context/architect-direction-2026-12-14-cartographers-compass.md`
- `context/architect-direction-2026-12-15-operation-open-door.md`
- `context/architect-direction-2026-12-16-bring-down-the-house-extension.md`
- `context/architect-direction-2026-12-16-open-door-reconciliation.md`
- `context/architect-direction-2026-12-16-operation-native-kitty.md`
- `context/architect-direction-2026-12-16-saving-grace-sg6.md`
- `context/architect-direction-2026-12-18-event-horizon-established-patterns.md`
- `context/architect-direction-2026-12-18-event-horizon-reconciliation.md`
- `context/architect-direction-2026-12-18-native-distribution.md`
- `context/architect-direction-2026-12-18-reconciliation-research.md`
- `context/architect-direction-2026-12-19-implementing-sessions.md`
- `context/architect-direction-2026-12-19-jlink-and-events-gating.md`
- `context/architect-direction-2026-12-20-canary-mutation-signal.md`
- `context/architect-direction-2026-12-22-charter-supplies-the-definition.md`
- `context/architect-direction-2026-12-25-architectural-affordances.md`
- `context/architect-disposition-2026-12-11-clear-deck.md`
- `context/architect-disposition-2026-12-11-hidden-treasure.md`
- `context/architect-disposition-2026-12-16-native-kitty.md`
- `context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md`
- `context/architect-disposition-2026-12-17-event-horizon.md`
- `context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md`
- `context/architect-disposition-2026-12-19-provisioning-and-product-composition.md`
- `context/architect-disposition-2026-12-20-forward-bearings.md`
- `context/architect-disposition-2026-12-20-g11.md`
- `context/architect-disposition-2026-12-20-keystone-d1-d4.md`
- `context/architect-disposition-2026-12-20-keystone-q1-q4.md`
- `context/architect-disposition-2026-12-21-unavailable-provider-transitional.md`
- `context/architect-disposition-2026-12-22-crossroads.md`
- `context/architect-disposition-2026-12-24-front-door-ii.md`
- `context/architect-disposition-2026-12-25-events-402-undertaking-progression.md`
- `context/architect-disposition-2026-12-26-ghost-town.md`
- `context/architect-guidance-2026-12-26-delivery-and-preservation.md`
- `context/architect-handover-2026-12-20-keystone-clockwork.md`
- `context/architect-handover-2026-12-21-crossroads-saving-grace.md`
- `context/architect-handover-2026-12-21-keystone-consolidated.md`
- `context/architect-interview-2026-12-01.md`
- `context/architect-interview-2026-12-04-wayfinder-charter.md`
- `context/architect-notes-2026-12-07-independent-lives-supporting-material.md`
- `context/architect-ratification-2026-12-05-ways-of-working.md`
- `context/architect-response-2026-11-29-closeout.md`
- `context/architect-response-2026-11-29-strategic-design.md`
- `context/architect-response-2026-12-07-cartography-and-independent-lives.md`
- `context/architect-ruling-2026-12-18-installer-placement.md`
- `context/architect-ruling-2026-12-18-landing-confirmation.md`
- `context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md`
- `context/architect-ruling-2026-12-26-events-full-cut.md`
- `context/architect-rulings-2026-11-29.md`
- `context/architect-rulings-2026-12-12-afternoon-decision-sheet.md`
- `context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md`
- `context/architect-rulings-2026-12-12-applicable-environment-semantics.md`
- `context/architect-rulings-2026-12-12-b2-b3.md`
- `context/architect-rulings-2026-12-12-intellectual-representation.md`
- `context/architect-rulings-2026-12-12-release-runway.md`
- `context/architect-rulings-2026-12-14-roadmap-and-integration.md`
- `context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md`
- `context/architect-rulings-2026-12-20-outstanding-decisions.md`
- `context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md`
- `context/architect-rulings-2026-12-21-keystone-gaps.md`
- `context/architect-rulings-2026-12-25-events-ledger-and-write-route.md`
- `context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md`
- `context/architect-rulings-2026-12-25-events-persistence-and-continuity.md`
- `context/architect-rulings-2026-12-25-events-reads-and-storage-boundary.md`
- `context/architect-rulings-2026-12-25-events-write-contract.md`
- `context/charter-composition-brief.md`
- `context/charter-composition-follow-up-brief.md`
- `context/delegate-response-2026-12-16-saving-grace-sg6.md`
- `context/design-debrief-2026-12-11-ocdd.md`
- `context/design-debrief-2026-12-11-untangled-kitty.md`
- `context/design-debrief-2026-12-12-capability-before-integration.md`
- `context/design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md`
- `context/inception-brief.md`
- `context/operational-debrief-2026-12-12-recover-the-purpose.md`
- `context/operator-answers-2026-12-22-wayfinder-labels.md`
- `context/operator-decision-2026-12-27-eupl-licensing.md`
- `context/operator-decisions-2026-12-25-orchestrator-api-withdrawal.md`
- `context/operator-evaluation-2026-12-25-ecosystem-curation.md`
- `context/strategic-domain-design-brief.md`
- `context/untangled-kitty-acceptance-material-2026-12-11.md`

### B2: hubs and operations (8 pages), `active`

- `README.md`
- `adr/README.md`
- `context/README.md`
- `context/audience/README.md`
- `operations/README.md`
- `operations/repository-governance.md`
- `handbook/README.md`
- `plans/README.md`

### B3: handbook guidance (4 pages), `active`

- `handbook/bounded-context-canvas-template.md`
- `handbook/design-from-the-problem.md`
- `handbook/distinctions.md`
- `handbook/reasoning-and-evidence.md`

### B4: pages with explicit Candidate marks (9 pages), `active`

- `architecture/domain/operational-awareness.md`
- `architecture/domain/collaborative-execution.md`
- `architecture/domain/strategic-coordination.md`
- `architecture/domain/work-context.md`
- `architecture/domain/undertakings-and-coordination.md`
- `architecture/domain/contextual-governance.md`
- `context/sense-making-meta-model.md`
- `handbook/discover-before-building.md`
- `context/vision.md`

### B5: retired (6 pages)

- `superseded`: `adr/0002-founding-logical-architecture.md`, by ADR-0005
- `deprecated`: `plans/design-sessions.md`, `plans/discussion-agenda.md`, `plans/elaboration-inputs.md`, `plans/strategic-design-conflicts.md`, `plans/strategic-design-validation.md`

## What it does not decide

- **Every other page stays a draft.** That includes the architecture hub,
  the glossary, the methodology, the principles, the roadmap, the
  open-decisions worklist, and the Proposed decision records ADR-0008 and
  ADR-0011.
- **No status of its own for records.** A `record` status was offered and
  not chosen; the docs charter is unchanged.
- **Delegating approval** (D-12 point 2) stays open.
