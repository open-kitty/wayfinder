---
title: "Confirmation of Option A on review rejection"
description: "The Architect's confirmation of 2026-12-13: Option A stands; lifecycle legality, actor authorisation and event admissibility are distinguished."
doc_status: active
updated: 2026-12-13T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [confirmation, source-record, lifecycle, review, rejection, events]
authors:
  - The Architect
related:
  - context/founding-sources
  - plans/open-decisions
  - architecture/domain/work-packages-and-execution
---

# Confirmation of Option A on review rejection

> [!NOTE]
> **Source record.** The Architect typed this message on 13 December 2026
> directly into the conversation of the agent session landing Wayfinder
> pull requests, in answer to that session's report on pull request #46.
> In that report the session said it could find the earlier ratification
> of Option A (Core issue 8177) in no repository. The text is unchanged.
> The page ratifies nothing beyond what the message says, changes no
> status, and is not edited to track later decisions.
>
> **What it holds.** Option A is confirmed as the approved direction:
> ordinary, legitimate review rejection does not require exceptional
> force. Actor authorisation, reason and review-reference requirements
> are preserved. Removing force alone does not establish admissibility
> against the current state. Lifecycle legality, actor authorisation and
> event admissibility are distinguished. The exact rejection-edge
> semantics and exceptional continuity behaviour are left to explicit
> reconciliation. The deferral of Events integration stands, and nothing
> is authorised for publication.

Confirming my earlier ratification of Option A.

Ordinary, legitimate review rejection should not require exceptional force. Preserve applicable actor authorisation, reason and review-reference requirements, and assess compatibility across consumers.

The subsequent Wayfinder #46 reconciliation identifies an additional concern: removing the force requirement alone does not establish current-state admissibility, because certain unforced rejection events can also bypass continuity checks.

Distinguish:

- Domain lifecycle legality.
- Actor authorisation.
- Event admissibility against the current authoritative state.

Option A remains the approved direction. The exact rejection-edge semantics, including "for_review → planned", and exceptional continuity behaviour require explicit reconciliation.

This confirmation does not change the current deferral of Events integration or authorise publication. Preserve the draft correction and compatibility assessment under the existing commission.
