---
title: "Roadmap reconciled: from reconnaissance to realisation"
description: "The roadmap and the dependencies page reconciled with three days of merged work and the rulings of 14 December on six recommendations, recorded as a source record."
doc_status: draft
updated: 2026-12-14T00:00:00Z
type: Changelog
kind: Changelog
tags: [roadmap, charter, integration, plans]
related:
  - plans/roadmap
  - plans/charter-integration-dependencies
  - plans/open-decisions
  - plans/strategic-direction
---

# 2026-12-14 — Roadmap reconciled: from reconnaissance to realisation

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft.

## What changed

- **The [roadmap](../plans/roadmap.md) was rewritten.** It now keeps seven
  things apart: established direction, where things stand, the obligations
  of an integration, improvements worth doing on their own, undecided
  semantic questions, obsolete plans, and the next increment with the
  progression after it. The earlier order of work is summarised in a
  section of its own; the earlier text is in the page's history.
- **The [dependencies page](../plans/charter-integration-dependencies.md)
  gained a section 6**, reconciled with the roadmap: what each step
  depends on, which items are improvements and not prerequisites, which of
  its own earlier rows are overtaken, and what the evidence does not
  establish. Earlier rows are kept as written; three new labels are added.
- **A source record was added:** the Architect's
  [rulings of 14 December](../context/architect-rulings-2026-12-14-roadmap-and-integration.md)
  on six recommendations, entered in the Context hub, the source records
  and the navigation.
- **The [worklist](../plans/open-decisions.md#what-the-rulings-of-14-december-leave-open)
  gained one entry** for what those rulings leave open.
- One sentence each in the
  [strategic direction](../plans/strategic-direction.md) and the plans
  index points to the roadmap.

## Standing

- **The six recommendations were ruled on the same day** and are carried
  as the Architect's rulings, with the qualifier used for each: accepted,
  accepted in direction, or accepted in principle. They are numbered R-1
  to R-6 because D1 to D10 already name rulings of 12 December.
- **One earlier ruling is superseded:** "Do not commission Core
  integration yet" (12 December). The integration undertaking is
  commissioned under Charter epic 768. The earlier record is unchanged.
  With it: the Legacy release undertaking remains independent, Events
  integration remains deferred, and no publication authority is implied.
- Detail that the rulings accept without restating (the progression's
  later steps, the roles in the whole, what each increment records) is
  marked as the dispatch's.
- Statements about Core and Charter are from the direction check of
  14 December, which landed with pull request 49 before this change, and
  from two triage debriefs that were relayed and are not in this
  repository.

## What was not changed

- No earlier source record, no research record, decision record or
  architecture page.
- The composition experiment's plan. The roadmap says the experiment is
  not displaced and is not a gate.

## Limits

Written by one agent session. The dispatch and the triage debriefs were
received as summaries. The rulings are recorded as the dispatching
session relayed them and reports having checked them against its
transcript; this session did not read the conversation.
A product positioning named "Drawbridge", which the rulings ask to be
cited as established direction, has no record in this repository and is
not stated. The restructuring of the Charter tracker is as relayed. Nothing was run. Which earlier statements are
obsolete is this session's reading except where a decision is cited. Not
reviewed by anyone else.

## Landing

- Already on `main`; the four commits are one.
- The Architect confirmed, when the landing session asked, that the
  [record of the rulings](../context/architect-rulings-2026-12-14-roadmap-and-integration.md)
  stands as the Architect's ruling
  ([recorded on the pull request](https://github.com/spec-kitty/wayfinder/pull/50#issuecomment-7698052438)).
- At landing, a reviewer compared the Decided and Accepted passages on the
  plans pages with the record. The limits are carried, and no text from
  before the rulings remains. Folded:
  - A quote of R-6 on the dependencies page, and the wording around it on
    the open-decisions page, now match the record.
  - An informal designation on the roadmap is replaced by "the
    Architect's", and "the Custodian" on the dependencies page is
    bracketed as in the record.
  - The marks are consistent: **Decided** for the rulings of 14 December
    only where the record rules without a qualifier (R-2's supersession);
    R-3 is **Accepted** in the strategic direction, as on the roadmap.
