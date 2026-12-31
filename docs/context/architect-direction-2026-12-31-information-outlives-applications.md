---
title: "Information outlives applications: the Architect's direction of 31 December 2026"
description: "The Architect adds a guiding principle, first-hand, and approves the alignment pass of the same day: 31 pages become active and 16 approved pages are re-approved."
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, principles, information, preservation, approval]
authors:
  - The Operator, as the Architect, first-hand
related:
  - context/principles
  - context/founding-sources
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - changelog/2026-12-31-alignment-pass-and-information-principle
---

# Information outlives applications: the Architect's direction of 31 December 2026

> [!NOTE]
> **Source record.** The Operator, who also holds the Architect role, gave
> this direction and this approval first-hand on 31 December 2026, in the
> conversation of the local agent session that ran the alignment pass
> (`de519b7e-7efa-4055-900f-e1b408ea0b4a`), which wrote this record. The
> message is kept whole. Of the session's proposal, the two passages the
> answer rests on are quoted. The `verified` stamps carry the time of the
> answer.
>
> The text inside the block hashes to SHA-256
> `f4c699a31703a3e044236ec8b2239090ed5d9519108c5acd1672683d4c2b6f1e` (UTF-8, one trailing newline).
>
> **Standing.** Direction from the moment it was given, and the Architect's
> approval of the pages listed below, by the act of
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2. The markers were entered on the Architect's explicit instruction
> (`AGENTS.md`). This record approves nothing further and is not edited to
> track later decisions.

~~~~text
Message (Operator and Architect), 2026-12-31T09:00:41Z:

When done, select pages that are incorrectly marked as drafts, flip them to active/published. Also add the following to our guiding principles: ``` 
### Information outlives applications

> Information should outlive the applications entrusted with it.
> Applications should possess sufficient authority to preserve its
> integrity, but no unnecessary authority over its continued existence.

- Distinguish information ownership, custody, domain authority,

  physical persistence, interpretation and presentation.
- Preserve meaningful information independently of the lifetime

  of any particular application or implementation.
- Prefer portability before pluggability. Establish viable access,

  preservation, export, recovery and replacement before introducing
  interchangeable persistence mechanisms.
- Assurance follows authority. Verify guarantees at the responsibility

  that establishes them, rather than duplicating assurance across
  implementations and consumers.
- Operator ownership does not imply unrestricted mutation or

  circumvention of legitimate domain invariants.

This principle establishes neither a preferred storage technology
nor a requirement for universal persistence abstractions.
Legitimate retention, confidentiality and deletion obligations remain.``` . Then: open a PR to main, mark it ready on green, and proceed to land it. Follow the guidance from the repository, and the charter service.

The session's proposal, 2026-12-31T09:14:45Z, the two passages the answer rests on:

## Which drafts to flip
- **Flip (28):** 15 source records, 12 changelog entries and the design discussions page. You ruled on 28 December that these kinds of page may be `active`. Today's record and changelog entry would join them.
- **Keep as drafts:** ADR-0008, ADR-0011, the ADR template and the other knowledge pages.
- **Your call:** the principles page. I'd approve it, since it now holds your new principle.

Do you approve all of the following: writing the source record with its listings; flipping the 28 drafts, today's two new pages and the principles page to active with your approval stamp; renewing your stamp on the 14 active pages I edited and on the Context and Changelog hubs; and committing, pushing, opening the PR to main and merging it once checks are green?

Answer (Operator and Architect), 2026-12-31T10:17:46Z:

yes
~~~~

The message has stray blank lines inside its list items. On the
[principles page](./principles.md#information-outlives-applications) those
lines are joined; no word is changed.

## What was approved

The question named the pages by group and count, not one by one. The session
had made its changes available as a diff. The lists below are the session's,
and match those groups.

- **From draft to `active`, 31 pages.** On source records and changelog
  entries the stamp means "checked as a faithful record", not architectural
  approval
  ([ruling of 28 December 2026](./architect-approvals-2026-12-28-curation-pass.md)).

  Source records:
  - `context/architect-answers-2026-12-28-landing-and-approval.md`
  - `context/architect-answers-2026-12-28-left-luggage.md`
  - `context/architect-approval-2026-12-28-design-studio.md`
  - `context/architect-approval-2026-12-30-execution-service.md`
  - `context/architect-approvals-2026-12-28-curation-pass.md`
  - `context/architect-clarifications-2026-12-29-retirement-compatibility-reachability.md`
  - `context/architect-confirmation-2026-12-28-curation-landing.md`
  - `context/architect-confirmation-2026-12-28-design-studio-landing.md`
  - `context/architect-decisions-2026-12-28-required-review-and-merge-authority.md`
  - `context/architect-disposition-2026-12-28-constraint-aware-delivery.md`
  - `context/architect-disposition-2026-12-30-execution-service.md`
  - `context/architect-reapproval-2026-12-28-design-article-refinement.md`
  - `context/core-s1b-alpha-questions-2026-12-28.md`
  - `context/operator-requirements-2026-12-28-shared-context-and-authority.md`
  - `context/operator-rulings-2026-12-28-core-transition-actions.md`

  Changelog entries:
  - `changelog/2026-12-28-constraint-aware-delivery.md`
  - `changelog/2026-12-28-core-s1b-alpha-questions.md`
  - `changelog/2026-12-28-curation-approvals.md`
  - `changelog/2026-12-28-curation-pass.md`
  - `changelog/2026-12-28-design-article-refined.md`
  - `changelog/2026-12-28-events-13-evidence.md`
  - `changelog/2026-12-28-operation-left-luggage.md`
  - `changelog/2026-12-28-system-design-section.md`
  - `changelog/2026-12-29-engineering-handover-reconciled.md`
  - `changelog/2026-12-30-definition-driven-execution-demonstration.md`
  - `changelog/2026-12-30-execution-service-direction.md`
  - `changelog/2026-12-30-operation-groundhog-day.md`

  Other pages:
  - `operations/design-discussions.md`
  - `context/principles.md`

  New with this change:
  - `context/architect-direction-2026-12-31-information-outlives-applications.md`
  - `changelog/2026-12-31-alignment-pass-and-information-principle.md`
- **Re-approved after an edit, 16 pages.** Candidate marks on them are kept.
  - `README.md`
  - `adr/README.md`
  - `architecture/candidate-realisations.md`
  - `architecture/domain/charter-domain.md`
  - `architecture/domain/collaborative-execution.md`
  - `architecture/domain/contextual-governance.md`
  - `architecture/ecosystem-portfolio.md`
  - `architecture/logical-architecture.md`
  - `context/sense-making-meta-model.md`
  - `design/execution-domain-and-undertaking-custody.md`
  - `handbook/README.md`
  - `handbook/distinctions.md`
  - `operations/repository-governance.md`
  - `plans/README.md`
  - `context/README.md`
  - `changelog/README.md`

The other pages the pass changed stay drafts.
