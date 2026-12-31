---
title: "Constraint-aware delivery: the operational trial endorsed on 28 December 2026, as relayed"
description: "A trial, not a decision record: three kinds of adaptability, Drum-Buffer-Rope as a dispatcher's judgement lens, and no standing landing authority granted."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, disposition, delivery, coordination, assurance, trial]
authors:
  - The Architect, with the Navigator, as relayed
audience:
  - profile: architect
    guidance_text: What was endorsed as a trial, in the words relayed, and what it expressly does not grant.
  - profile: kitty-maintainer
    guidance_text: What a dispatcher may try when work queues up, and which decisions stay direct.
related:
  - context/founding-sources
  - context/architect-guidance-2026-12-26-delivery-and-preservation
  - context/architect-answers-2026-12-28-landing-and-approval
  - handbook/delegating-to-specialists
  - plans/open-decisions
---

# Constraint-aware delivery: the operational trial endorsed on 28 December 2026, as relayed

> [!NOTE]
> **Source record.** The Custodian Lab dispatcher relayed this text on
> 28 December 2026, in a commission given on the authority of the Architect,
> with the Navigator. The Custodian contributed the commission's candidate on
> assurance depreciation, which is not part of this text. The session that
> wrote this record received the text by relay; the Architect then
> [confirmed the trial first-hand](#the-confirmation-first-hand) there.
>
> The block below is the commission's section "Endorsed dispositions", as
> relayed. One passage, instructions to the recording session about the
> [decisions on Wayfinder #11 and #12](./architect-decisions-2026-12-28-required-review-and-merge-authority.md),
> is left out and marked `[...]`. The block hashes to SHA-256
> `153231068f51652150b12bff3c9924c8c1055be046f27b0c30b2b2d52c3fab0c`
> (UTF-8, one trailing newline).
>
> **Standing.** An operational trial. It is not a decision record, approves
> no page, commissions no implementation, sets no release prerequisite and
> grants no landing authority
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> Not edited to track later decisions.

## The dispositions, as relayed

```text
ENDORSED DISPOSITIONS (an operational trial, not an ADR)
- Performer adaptability (legitimate adjustment within an undertaking), instrument adaptability (the executor permits it) and organisational adaptability (priorities, admission, delegation and capacity across undertakings) are separate. Charter provides methodology and authority, Core executes, Events records, and dispatchers exercise organisational judgement. Keep SA-1 to SA-3 (#187). Don't invent a universal consolidation rule.
- Trial Drum-Buffer-Rope as a dispatcher judgement lens: regulate admission, not performer speed. The Lab's "two waiting sessions" and Cloud Kitty's "one or two ready contributions" are discretionary heuristics, not thresholds or a permanent drum. A commissioned objective needn't start immediately. Guidance for the trial:
  - prefer small, coherent, independently incorporable changes;
  - respect genuine technical dependencies and atomicity (file overlap is only one dependency signal);
  - sequence contested surfaces; preserve independent parallelism;
  - verify current state before instructing;
  - prepare and group decisions;
  - replace unnecessary notification relays with milestone digests and actionable questions;
  - respect direct authorisation;
  - permit deliberate idle capacity, including the lander's;
  - observe actual blockers in existing status updates and debriefs;
  - re-identify the constraint as it moves;
  - keep useful assurance intact.
  No scheduler, WIP gate, metrics apparatus or new supervisory service.
- Distinguish delegation by consequences and actual scope, not file categories. Low-risk standing landing authority is a candidate for the Operator to define and revoke explicitly; it is NOT granted by this commission, since test or CI changes may remove the sole protection of a critical guarantee. Keep direct decision authority for consequential contracts, security, releases, overrides and applicable environment consent. Avoid asking permission to mark a PR ready where it's already granted. Establish the purpose of verification at the point of work; don't turn that into a permanent check-purpose inventory or meta-gate.
- Relate the repeated ceremonial review bypasses to Wayfinder #11. [...] Relate message delays, conflicting decisions and duplicate requests to #163 (shared canvas) and #162 (governance and authority). Distinguish discoverable decisions from authority grants and platform-required consent; no permission-system implementation.
- Use ordinary preventive engineering, lightweight retrospective observation and friction-triggered remediation. Compare both dispatchers' evidence, and revisit the judgement in ordinary delivery before generalising. Second Nature should distinguish elicited from spontaneous organisational judgement as well as performer conduct. Departure II stays the existing released-ecosystem consumer exercise. No new qualification matrix or research undertaking.
```

## The confirmation, first-hand

The session put a summary to the Architect in its question dialog on
28 December 2026. The answer confirms the trial. In the same dialog, the
Architect approved the listing rows added to two approved pages, the
[Context hub](./README.md) and the [changelog](../changelog/README.md). Both
carry a `verified` stamp of 2026-12-28T16:27:14Z, the time this record was written,
after the answer. No other page is approved by it.

At landing, the Custodian Lab lander (`session_01E5wJU8tSDcj5XFeug4UgvZ`)
asked the Architect first-hand whether he approved the rows as written,
since the question had shown summaries rather than their exact text. He
answered: "Approve rows, fold, merge". The rows are unchanged.

```text
Question: Architect: the Custodian Lab relayed an operational trial as endorsed by you. In short: dispatchers judge when to start work by what currently limits the flow (Drum-Buffer-Rope as a judgement lens), prefer small independent changes, take turns on contested files, group decisions for you, and may leave capacity idle. No scheduler, work limit, metrics or gate, and it grants no landing authority. PR #190 records it as relayed, plus one Candidate habit in the handbook. Is this trial yours, as relayed?
Options offered: "Yes, as relayed" / "Yes, but not in the handbook" / "Not as worded"
Answer: Yes, as relayed
Option text: The source record notes your first-hand confirmation. The handbook habit stays Candidate and marked as a trial; nothing else changes standing.

Question: Architect: PR #190 adds rows to two pages you approved. Context hub, two rows: "Shared operational context and authority: the Operator's consumer requirements" (requirements added to #162 and #163, design only, deferred until after Departure II; no design approved) and "Constraint-aware delivery: the operational trial endorsed, as relayed" (a trial, not a decision record; standing landing authority named as a candidate and not granted). Changelog hub, one row: "2026-12-28 — Assurance costs and constraint-aware delivery reconciled". Nothing else on either page changes. Do you approve both pages as changed?
Options offered: "Approve both" / "Change wording" / "Decide at landing"
Answer: Approve both
Option text: Both hubs stay active, with a new verified stamp citing this answer. The new pages they list stay drafts.
```

## How to read it

- **The trial is of judgement, not of a mechanism.** Drum-Buffer-Rope is an
  established way to run a flow of work: find the step that limits the whole
  (the *drum*), keep a little ready work in front of it (the *buffer*), and
  start new work at the pace that step can take (the *rope*).
- **Nothing here changes who may land.** In Wayfinder, only the Architect may
  instruct a merge ([repository governance](../operations/repository-governance.md#authority-to-instruct-merges)).
  The possible standing authority is an
  [open question](../plans/open-decisions.md#standing-authority-to-land-low-risk-changes).
- **The evidence is separate.** Both dispatchers' accounts, and what a check
  at source found, are in the
  [research note](https://github.com/open-kitty/wayfinder/blob/main/docs/research/constraint-aware-delivery-2026-12/README.md).
  Several of their figures did not hold as stated.

Where it is used: a Candidate habit in
[delegating to specialists](../handbook/delegating-to-specialists.md).
