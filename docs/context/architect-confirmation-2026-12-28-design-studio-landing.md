---
title: "Landing the System Design section: the Architect's confirmation of 28 December 2026"
description: "The Architect confirms the design studio's edits made after his approval, three fixes at landing, and its rows on approved hubs."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, approval, design, landing]
authors:
  - The Operator, as the Architect, first-hand
related:
  - context/architect-approval-2026-12-28-design-studio
  - context/founding-sources
  - adr/0001-architectural-authority-and-knowledge-lifecycle
---

# Landing the System Design section: the Architect's confirmation of 28 December 2026

> [!NOTE]
> **Source record.** The Operator, who also holds the Architect role, gave
> this answer first-hand on 28 December 2026, in the question dialog of the
> Custodian Lab lander (`session_01E5wJU8tSDcj5XFeug4UgvZ`), which wrote this
> record while landing Wayfinder
> [pull request 182](https://github.com/open-kitty/wayfinder/pull/182). The
> session received the answer by 09:15:15 UTC. The question is quoted as the
> session put it, with the answer exactly as chosen.
>
> **Standing.** It is the Architect's confirmation in the landing, as
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2 asks, of the [design studio approval](./architect-approval-2026-12-28-design-studio.md)
> and the edits listed below. It approves nothing else.

```text
Question (Wayfinder 182): Wayfinder #182 adds the System Design section. You approved two pages as active: the design hub, and the custody specimen with its Candidate marks. The review found everything matches your records. But you haven't confirmed these edits, made after your 08:46 approval:
- The hub gains a link to discussion #20 in its listing, and both pages list the approval record in related.
- Your re-approvals of the Research update note chose options, not literal text.
- Landing makes three specimen lines stale, which I'd fix: drop '(proposed, not yet landed)' about #183; replace a link to #183's branch, which breaks when the branch is deleted, with a relative link; and update 'the investigation is under way'.
- One listing row each on five hubs active on main: docs/README (two), operations, Context, changelog.
- The record wrongly lists the 'not a second authority' Candidate mark as added after your question; it predates it, so I'd correct the record.
I'd also rebase it after #183 (listing-row conflicts), get CI green (none has run at its head), normalise trailers, and record your confirmation in a short source record, as for #181. Confirm and merge with the required review bypassed?
Answer: Confirm, fold, merge
```

## What was confirmed

- **The edits after the approval of 08:46:47 UTC**, as the design studio
  record lists them and as the question adds: the discussion #20 link in the
  hub's listing, the approval record in both pages' `related`, and the
  Research update note as written.
- **Three fixes at landing,** in
  [the custody article](../design/execution-domain-and-undertaking-custody.md):
  the note no longer calls Operation Left Luggage unlanded, the link to the
  Architect's answers is relative, and the further-reading entry points to
  the research instead of saying it is under way.
- **Rows on approved hubs:** two on the [root index](../README.md), one each
  on [Operations](../operations/README.md), [Context](./README.md) and the
  [changelog](../changelog/README.md). Listing this record adds a second row
  on the Context hub, which the question does not name.
- **A correction to the design studio record:** its "custody is not a second
  authority" mark predates the question and was part of what was approved.

Both pages carry a `verified` stamp of 09:15:15 UTC.
