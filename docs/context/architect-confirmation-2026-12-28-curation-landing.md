---
title: "Landing the curation pass: the Architect's confirmation of 28 December 2026"
description: "The Architect confirms the curation approvals for landing, rules D-12's points general, and re-approves two pages reworded at landing."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, approval, d-12, curation, landing]
authors:
  - The Operator, as the Architect, first-hand
related:
  - context/architect-approvals-2026-12-28-curation-pass
  - context/founding-sources
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - plans/open-decisions
---

# Landing the curation pass: the Architect's confirmation of 28 December 2026

> [!NOTE]
> **Source record.** The Operator, who also holds the Architect role, gave
> these answers first-hand on 28 December 2026, in the question dialog of the
> Custodian Lab lander (`session_01E5wJU8tSDcj5XFeug4UgvZ`), which wrote this
> record while landing Wayfinder pull requests
> [179](https://github.com/open-kitty/wayfinder/pull/179) and
> [181](https://github.com/open-kitty/wayfinder/pull/181). The session received
> the answers by 08:49:30 UTC. The questions are quoted as the session put
> them, with each answer exactly as chosen.
>
> **Standing.** It is the Architect's confirmation in the landing of the
> markers that [the curation approvals](./architect-approvals-2026-12-28-curation-pass.md)
> record, as [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2 asks, and his approval of two pages as reworded at landing. It approves
> nothing else.

```text
Question (Wayfinder 181): Wayfinder #181 records your curation-pass approvals: 273 pages become active, 5 plans pages are deprecated, ADR-0002 is superseded. The review checked every page against your recorded answers and found 0 mismatches. ADR-0001 asks for your confirmation in the PR or to the lander, and you gave it in the curation session. Do you confirm #181 here? Merging it also bypasses Wayfinder's required review. Two hubs you approved (Context, changelog) also gain one listing row each, which is the only change to an approved page's body.
Answer: Confirm, merge 181

Question (D-12 scope): The open-decisions entry for D-12 and the approval record state your rulings more broadly than you gave them. They say 'a never-approved page may be retired directly' in general, and mark point 3 'Decided' outright. Your answers covered these pages only, and not observed-implementation pages. They also read point 4 ('no') as a general rule, but you answered it for 252 pages. I'd scope each statement as your questions did, and mark point 3 'decided in part'. Agree?
Answer: They are general

Question (README line): #179's wording is what you approved, but the review found one line that changes meaning. docs/README.md says 'Ratified architectural intent … and any page the Architect has approved'. After #181, that counts the 252 records and changelog entries as ratified intent, although you approved them only as faithful records. A separate list-indentation slip in design-from-the-problem.md is cosmetic. Changing either page now needs your re-approval of the new wording. What do you want?
Answer: Fix, I re-approve
```

The option chosen for the third question read: "Reword to 'and any page the
Architect has approved as architectural intent (not records or changelog
entries)' and fix the indentation; your approval of the reworded pages is
recorded here."

## What was decided

- **The curation approvals are confirmed for landing.** Pull request 181 lands
  with the markers its approval record lists, and with one listing row added to
  each of the Context and changelog hubs.
- **D-12's rulings are general.** Points 3 and 4, and the direct retirement of a
  never-approved page, hold as general rules, as the
  [open decisions](../plans/open-decisions.md#approval-in-wayfinder-beyond-adr-0001)
  state them, not only for the pages of the curation pass.
- **Two pages are approved as reworded.** In [`docs/README.md`](../README.md),
  ratified intent covers the pages approved as architectural intent, not source
  records or changelog entries. In
  [Design from the problem](../handbook/design-from-the-problem.md), step 5's
  continuation lines regain their list indentation. Both carry a `verified`
  stamp of 08:49:30 UTC.
- **This record lists itself** in the Context hub and the source records, a
  third listing row on an approved hub, which the confirmation's terms do not
  name.
