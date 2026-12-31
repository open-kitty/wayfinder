---
title: "Required review and merge authority: the Architect's decisions of 28 December 2026"
description: "On Wayfinder #11 and #12: one required approving review and the admin bypass stay, the bypass accepted as routine; no maintainers are appointed yet to instruct merges."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, decision, ruleset, merge-authority, governance]
authors:
  - The Operator, as the Architect, first-hand
related:
  - operations/repository-governance
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - context/founding-sources
  - plans/open-decisions
---

# Required review and merge authority: the Architect's decisions of 28 December 2026

> [!NOTE]
> **Source record.** The Operator, who also holds the Architect role, gave
> these answers first-hand on 28 December 2026, in the question dialog of the
> Custodian Lab dispatcher (`session_01E5wJU8baCXrqRPo7NdkXTY`). The dispatcher
> relayed them verbatim, with the options it had offered and the context it had
> given, to the session that wrote this record
> (`session_01E5wJUD5ZJL1SWZLTCUqqw9`). The answers are quoted exactly; the
> questions are the dispatcher's summary of what it asked, not its exact
> wording.
>
> The re-approval below was given first-hand in the question dialog of the
> session that wrote this record, and is quoted exactly.
>
> **Standing.** The Architect's decisions on
> [Wayfinder #11](https://github.com/open-kitty/wayfinder/issues/11) and
> [Wayfinder #12](https://github.com/open-kitty/wayfinder/issues/12). They
> change no ruleset setting and accept no decision record
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> The re-approval approves two pages as changed to record them, and nothing
> else.
> Not edited to track later decisions.

```text
Question (Wayfinder #11): required approving reviews on main.
Options offered: set required approvals to 0 / keep 1 and the bypass (accept the bypass as routine, record why) / keep 1 and name a second approver
Answer: Keep 1 and the bypass

Question (Wayfinder #12): who besides the Architect may instruct merges.
Answer: None for now
```

**Context given with the questions.** Every merge to `main` uses an
administrative bypass, because the Architect cannot approve his own pull
requests (on 28 December: #178, #181, #183, #184, #187 and #188). The real
review is the lander's opposed review with the Architect's direct
confirmation, which is the approval act under ADR-0001. His disposition of
7 December 2026 on #11, the first sentence also on #12: "The technical enforcement should reflect the
intended governance arrangement, not determine it. Repeated administrative
bypasses should prompt examination of the intended authorisation model; they
do not by themselves justify removing approval requirements"
([#11](https://github.com/open-kitty/wayfinder/issues/11#issuecomment-7492047818);
[#12](https://github.com/open-kitty/wayfinder/issues/12#issuecomment-7492048358)).

## What was decided

- **The required approving review stays at 1, and the bypass is routine.**
  The ruleset is unchanged. A merge through the pull-request-only bypass is the
  accepted way to land, not a lapse, because the GitHub review is not the
  approval act: the Architect's direct confirmation is (ADR-0001).
- **No maintainers are appointed yet to instruct merges.** Only the Architect
  may instruct a merge. The question is revisited when the community circle
  forms.

Where these decisions are applied:
[repository governance](../operations/repository-governance.md#branch-ruleset)
and its [authority to instruct merges](../operations/repository-governance.md#authority-to-instruct-merges).

## The re-approval of the changed pages

[Repository governance](../operations/repository-governance.md) and the
[Context hub](./README.md) were `active` and stamped, so recording the
decisions needed the Architect's approval of the changed text. The session
quoted the changed lines and asked:

```text
Question (Re-approve): Architect: recording your #11/#12 decisions changes docs/operations/repository-governance.md, which is active and stamped (07:56:50). Changed lines: (1) a new paragraph under Branch ruleset, "The required review and the bypass", quoted in full; (2) the maintainers row, "None are recorded yet" -> "None are appointed yet"; (3) "Not yet recorded. The Architect will allocate these responsibilities when appropriate." -> "None appointed yet. The Architect decided on 28 December 2026 that no maintainers are appointed for now, and that the question is revisited when the community circle forms (decision, on #12)." The active Context hub (docs/context/README.md) also gains one listing row for the new source record. Do you approve the page as changed, and the hub row?
Options offered: "Approve both" / "Change wording" / "Leave pages draft"
Answer: Approve both
```

The question above is abridged where it quoted the new paragraph, whose text
is on the page as approved. The option chosen read: "Approve the governance
page as changed and the Context hub's new row; both get a new verified stamp
citing this answer." Both pages carry a `verified` stamp of 2026-12-28T16:02:05Z, the time this
record was written after the answer.

## Re-approval at landing

The lander asked, first-hand in its question dialog
(`session_01E5wJU8tSDcj5XFeug4UgvZ`) on 28 December 2026, whether to drop the
two notes on the [repository governance](../operations/repository-governance.md)
page that still called it "a draft that the Architect has not verified",
although it has been active since the curation pass. The Architect answered:
"Fix it, I re-approve". Both notes were reworded, and the page carries a
`verified` stamp of 2026-12-28T16:17:46Z.
