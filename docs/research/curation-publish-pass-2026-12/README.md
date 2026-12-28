---
title: "Curation pass of 28 December 2026"
description: Which of Wayfinder's 336 published draft pages are ready to leave draft, what was fixed, and the batches put to the Architect for approval.
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Context
kind: Hub
tags: [research, curation, publication, approval, d-12]
related:
  - research
  - research/curation-publish-pass-2026-12/inventory
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - plans/open-decisions
---

# Curation pass of 28 December 2026

> [!NOTE]
> **Working record, not architectural knowledge.** The record of a curation
> pass, commissioned by the Operator on 28 December 2026: "Wayfinder needs a
> curation + publish pass, many pages are ready to be taken out draft." The
> commission was relayed by the Custodian Lab dispatcher
> (`session_01E5wJU8baCXrqRPo7NdkXTY`). It was run as Spec Kitty Op
> `01MAXQYJ1DRCPHC24GGZR07HNA` (profile `curator-carla`). Nothing here
> approves a page: only the Architect does that, by the act of
> [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2. Every page this pass touched is still `draft`.

## Why now

With Doc Kitty 0.10.0 ([PR 178](https://github.com/open-kitty/wayfinder/pull/178)),
page comments appear only on pages that are not drafts. On 28 December
2026, 336 of the site's 349 pages were drafts. Only the eight accepted
decision records, the four personas and the ways of working were not.

## What leaving draft means here

- **`active` is the approval act.** On a context, architecture or plans
  page, `active` with a `verified` stamp naming the Architect *is* approval
  (ADR-0001 §2), and the docs charter requires the stamp. So "ready to
  publish" means "the Architect could approve this text as it stands".
- **Three of D-12's open points decide most of this pass**
  ([open decisions](../../plans/open-decisions.md#approval-in-wayfinder-beyond-adr-0001)).
  - **Point 3:** which pages that hold no architectural knowledge
    (changelog entries, source records, hubs, operations) may be `active`,
    and by what act. These are 270 of the 336 pages.
  - **Point 4:** whether a status of their own would serve better.
  - **Point 1, read broadly:** whether a page may be approved while it marks
    some of its own statements *Candidate*. Almost every architecture and
    plans page does.
- **A status other than `draft` gets comments.** Doc Kitty treats every
  status except `draft` as published (`isDraftStatus` in the toolkit at
  0.10.0), including a status the docs charter adds through `statuses.add`.

## Method

Four curators each took one part of the site, read the governance first,
and classified every page:

- **a:** ready as it stands;
- **b:** ready after a small fix;
- **c:** needs substantial work, or waits on an open decision;
- **d:** should be retired or merged.

The four parts were changelog (123 pages), source records (132),
architecture with the decision records and the home page (37), and plans,
handbook, operations and the context knowledge pages (44).

Two opposed reviewers then challenged the calls. One sampled 71 of the
"ready" calls on records and changelog entries, and overturned 15. The
other read every a and b on the knowledge pages, verified each defect
named, and challenged the c pile from the other side. Their verdicts are in
the [inventory](./inventory.md).

**Checks by script, on every page:**

- frontmatter;
- links and anchors;
- listing in the hubs, the source-record index and the sidebar;
- order;
- the cited pull requests;
- the 31 SHA-256 hashes the records state. All but one reproduce; the
  exception covers a patch that was never kept.

**Limits.**

- The long architecture and glossary pages were sampled, not read line by
  line.
- Most curator reasons for records and changelog entries are stock text.
  The reviewer showed that this hid real defects. Those defects turned out
  to be systematic, so they were swept across *all* records, not only the
  sampled ones (see [Fixes](#fixes-made-in-this-pass)). After the sweep,
  2 of the 42 sampled records still had a defect of their own kind; both are
  fixed. The unsampled records may hold a few more.

## Counts

| Part | a | b | c | d | Total |
|---|---|---|---|---|---|
| Changelog | 121 | 2 | 0 | 0 | 123 |
| Source records | 101 | 28 | 3 | 0 | 132 |
| Architecture, decision records, home page | 1 | 2 | 33 | 1 | 37 |
| Plans, handbook, operations, context knowledge | 5 | 8 | 26 | 5 | 44 |
| **All** | **228** | **40** | **62** | **6** | **336** |

Every b fix is made in this pass's pull request, except two that turned out
to be substantive (listed under [Held](#held)).

## Fixes made in this pass

All pages stay `draft`. The pass changed no quoted text of any record.

- **Repointing disclosed (7 records, 1 changelog entry).** On 16 December,
  references to the `spec-kitty` organisation *inside the quoted text* of
  seven records were changed to `open-kitty` (commit `73e3063`). Those
  records still said their text was unchanged. Each now says so in a dated
  note. The 16 December changelog entry, which said no quoted wording
  changed, gains a correction.
- **Citation corrected (9 records).** Their standing notes cited ADR-0001 §2
  for the rule that the Architect's direction "applies from the moment it is
  given". §2 defines approval; the rule is the glossary's definition of
  *Direction*. The citation now points there.
- **Supersession made findable (10 records).** Each record that a later
  record explicitly supersedes in part now has a dated pointer note, quoting
  the later record's own words, and a `related` link. One debrief is not
  named by the later record, so its note says only that.
- **One closed interview** (4 December) no longer reads as still in
  progress.
- **Hubs and navigation.**
  - Six records of 16 December were missing from the Context hub; they are
    added.
  - The changelog hub was out of newest-first order in three places and
    left out the 28 December entry; both are fixed.
  - The sidebar's changelog now follows the hub.
- **Factual corrections on knowledge pages (editorial only).**
  - Acceptance scenarios: eleven, not ten; AS-11 is Decided.
  - The domain hub: "Five pages", not four.
  - Who holds legality is decided (17 December), not open.
  - The Orchestrator withdrawal was approved on 26 December.
  - A pointer to the Events full cut on observed implementation.
  - Repository governance: diagrams are drawn at build; the pinned toolkit
    version; the date of the check.
  - Handbook wording that called "applicable governance" an "active
    Charter".
  - A missing ADR-0005 qualification.
  - Worklist pointers.
  - The home page and the architecture hub no longer say that *every* page
    is a draft.

**Considered and not done.** The changelog curator proposed inserting a
"Not architectural knowledge" note into 13 early entries. The reviewer
judged it uniformity for its own sake (Purpose before proxy): no rule
requires it, and it would change no reader's understanding. Not done.

## Held

These need the Architect, or substantial work, before they can be proposed.

- **The Proposed decision records** ADR-0008 and ADR-0011. Publishing one
  means accepting it. ADR-0008 also has no note on the Events full cut; the
  changelog of 26 December leaves that note to the Architect.
- **The ADR template** stays draft by design: new records copy its
  frontmatter.
- **Two proposals and the inception dossier**
  (`context/strategic-domain-proposal.md`,
  `context/charter-composition-proposal.md`,
  `context/inception-dossier.md`). As `active` pages they would read as
  ratified.
- **`context/founding-sources.md`.** Its Authority column classes Operator
  and delegate records as the Architect's direction. Correcting that is the
  Architect's call (D-12 point 2).
- **`plans/architectural-elaboration.md`.** One open question still points
  to a retired companion; re-homing it is the Architect's call.
- **`architecture/candidate-realisations.md`.** Its "requested through the
  event record" needs reconciling with the 24–26 December Events rulings,
  which would change the candidate design.
- **The remaining c pages** (architecture, plans, glossary, methodology,
  principles). Each mixes Decided and Candidate content. If the Architect
  rules that a page may be active with explicit Candidate marks (B4), these
  can follow page by page; otherwise each needs its candidates decided
  first. The reason for each is in the [inventory](./inventory.md).
- **Not changed, on review:** the curator's claim that three domain pages
  lack the 25 December persistence rulings. The ruling itself says custody
  is "not decided here".

## The batches

Each batch is put to the Architect separately. A batch is applied only on
his explicit approval, in his own words, recorded on the page with where he
gave it (`AGENTS.md`).

### B1: source records and changelog entries (252 pages)

129 source records (all but the three held) and all 123 changelog entries.
They are faithful and well formed, and after this pass's fixes each says
how it was kept. The question is the status, which is D-12 points 3 and 4:

- **A status of their own, for example `record` (recommended by the
  reviewer).** It is added to the docs charter through `statuses.add`, and
  needs no `verified` stamp. It gets comments and says what the page is: a
  faithful record that approves nothing. `active` plus `verified` on a
  source record would contradict the record's own "approves no page".
  `durable` means "a foundational document expected to stay current
  indefinitely", which misdescribes a dated record.
- **`active` with a `verified` stamp**, if the Architect rules that on these
  pages the stamp means "checked as a faithful record", not approval.
- **Keep them draft.**

### B2: hubs and operations (8 pages)

`README.md`, `adr/README.md`, `context/README.md`,
`context/audience/README.md`, `operations/README.md`,
`operations/repository-governance.md`, `handbook/README.md`,
`plans/README.md`. They hold no architectural knowledge. Each lists its
section correctly after this pass's fixes, and repository governance
matches the files it describes. `active` with `verified`, which also
answers D-12 point 3 for hubs and operations pages.

### B3: handbook guidance (4 pages)

`handbook/bounded-context-canvas-template.md`,
`handbook/design-from-the-problem.md`, `handbook/distinctions.md`,
`handbook/reasoning-and-evidence.md`. Design guidance, consistent with the
methodology and the ways of working after this pass's fixes. `active` with
`verified`: an approval of the guidance.

### B4: pages with explicit Candidate marks (a ruling, then 10 pages)

The ruling asked for: may a page be `active` while it marks some of its
statements *Candidate*? Approving such a page approves the statement "X is
Candidate", not X. Decided and unmarked text would be approved, the
Candidate marks would stay proposals, and every later edit would need
re-approval. The reviewer recommends ruling yes.

If yes, these would be the strongest first approvals:

- operational awareness, collaborative execution, strategic coordination,
  work context, undertakings and coordination, and contextual governance
  (under `architecture/domain/`);
- the sense-making meta model;
- discover before building;
- the vision, whose readings are unmarked and whose UK-43 is still
  unconfirmed;
- the architecture hub.

### B5: retirements (6 pages)

- **`adr/0002-founding-logical-architecture.md` to `superseded`,** with
  ADR-0005 in `related`. The Architect already withdrew it on 11 December;
  its `doc_status` only catches up.
- **Five plans pages from before the reconciliation of 11 December to
  `deprecated`:** `plans/design-sessions.md`, `plans/discussion-agenda.md`,
  `plans/elaboration-inputs.md`, `plans/strategic-design-conflicts.md` and
  `plans/strategic-design-validation.md`. Each already carries the note "A
  record from before the reconciliation of 11 December 2026". Their open
  items are mapped to the worklist in the
  [question triage](../clear-deck/question-triage.md), so nothing is lost.
  ADR-0001 §5 has no route from a never-approved page to `deprecated`; this
  touches D-12 point 3 too.

## Outcome

The Architect answered all six questions first-hand on 28 December 2026.
He approved batches B1, B2, B3 and B4 (273 pages) and the retirements of
B5. For B1 he chose `active` with an accuracy stamp over a status of the
records' own. His answers, and the rulings on D-12 that come with them,
are in the
[source record](../../context/architect-approvals-2026-12-28-curation-pass.md).
The architecture hub was held back from B4, as the question said; every
page not listed there stays a draft.
