---
title: "Wayfinder follows the shared label taxonomy"
description: "The label manifest, the issue forms and the governance page now follow the taxonomy the ecosystem's repositories share. Definitions only; no live label changed."
doc_status: active
updated: 2026-12-22T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [labels, issue-forms, repository-governance, tracker]
related:
  - operations/repository-governance
  - context/operator-answers-2026-12-22-wayfinder-labels
---

# 2026-12-22 — Wayfinder follows the shared label taxonomy

> [!NOTE]
> **Not architectural knowledge.** A record of what changed in the
> repository's upkeep. It decides no architectural question and approves
> nothing.

The Operator ruled on 22 December 2026 that the label taxonomy shared by the
ecosystem's repositories covers all five, Wayfinder included, and answered the
same day how it applies here. The ruling and the answers are kept, as relayed,
in a new source record,
[Wayfinder's labels: the Operator's answers of 22 December 2026](../context/operator-answers-2026-12-22-wayfinder-labels.md).
The taxonomy itself is defined in Core's tracker guide
(evidence: open-kitty/spec-kitty,
[`docs/development/how-to/manage-issue-tracker.md`](https://github.com/open-kitty/spec-kitty/blob/fc3e5231/docs/development/how-to/manage-issue-tracker.md#label-taxonomy),
at `fc3e5231`) and is referenced, not restated.

## What changed

- **[The label manifest](https://github.com/open-kitty/wayfinder/blob/main/.github/labels.yml)**
  adds the shared `status:`, `priority:`, `triage:` and `home:` families and
  `follow-up`, with Core's names, colours and descriptions. Of the six shared
  `triage:` labels it defines the four that apply to Wayfinder
  (`needs-decision`, `maybe-duplicate`, `needs-revision`, `stale`) and leaves
  out `repro-needed` and `needs-investigation`. It retires the
  `type:` family, the plain `blocked` and `deferred`, and `needs:decision`.
  `area:`, `impact:` and four `needs:` labels stay as Wayfinder's own. No
  `domain:*` label is adopted, and `duplicate` stays retired.
- **The six issue forms** set the native issue type in place of a `type:`
  label: proposal and guarantee become Feature; decision, question,
  maintenance and deviation become Task; the decision form also sets
  `triage:needs-decision`. Each form's title prefix keeps the kind.
- **[Repository governance](../operations/repository-governance.md#labels)**
  and `CONTRIBUTING.md` say what Wayfinder takes from the shared taxonomy,
  what is its own, and how an issue is deferred (`status:deferred` with a
  "Reopen when:" line).
- **A source record** of the Operator's answers, as relayed, under
  [context](../context/operator-answers-2026-12-22-wayfinder-labels.md).

## What did not change: the live repository

The manifest is applied by hand; no workflow runs it. This change altered
definitions and documents only. On 22 December 2026 the live repository still
had its 25 earlier labels, and its 21 issues (17 open) carried them, with no
native issue type on any.

## The work left for someone with the rights, in order

1. **Create the new labels:** `scripts/apply-labels.sh --apply`. It creates
   what is missing and deletes nothing.
2. **Set the native type on every issue.** Feature: 130, 131. Task: 10, 11,
   12, 14, 15, 24, 40, 82, 83, 92, 98, 132, 133, 134, 135, and the closed 13,
   16, 17, 18. (Issue 98 carries no `type:` label; its title marks it a
   question.)
3. **Keep the kind in the title** of the issues that have no prefix yet:
   `[Decision]` on 11, 12, 14, 15, 40 (and the closed 13, 16);
   `[Maintenance]` on 10, 24 (and the closed 17, 18); `[Proposal]` on 130,
   131.
4. **Mark pending decisions with the shared label:** add
   `triage:needs-decision` to the open issues that carry `needs:decision` or
   `type:decision` and still wait on a decision: 11, 12, 14, 15, 40, 82, 135.
   Whether each still waits is for whoever relabels to check; a triage label
   is removed once resolved, so the closed 13 and 16 get none.
5. **Remove the retired labels** from every issue: `type:*` from the twenty
   that carry one, and `needs:decision` from 11, 12, 13, 14, 15, 16, 82, 135.
6. **Delete the retired labels:** `scripts/apply-labels.sh --apply --prune`.
   It deletes a retired label only when nothing carries it, so it is safe to
   run before step 5 is complete; it will then report what it kept.

No issue carries `deferred` or `blocked`, and no pull request carries any
label.
