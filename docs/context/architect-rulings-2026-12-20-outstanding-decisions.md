---
title: "Outstanding Wayfinder decisions: rulings of 20 December 2026"
description: "The Architect's rulings of 2026-12-20 on Wayfinder #108, #109, #96, #93 and #97 and on the index page's decision-record count, given first-hand to the landing session."
doc_status: active
updated: 2026-12-20T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, clockwork, distribution, external-systems, landing]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-ruling-2026-12-18-landing-confirmation
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
  - adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary
  - plans/open-decisions
---

# Outstanding Wayfinder decisions: rulings of 20 December 2026

> [!NOTE]
> **Source record.** The rulings below were typed on 20 December 2026 into
> the session landing Wayfinder pull requests (the Wayfinder Lander of
> Operation Cloud Kitty, session `session_019C2Tk6YHDpzMTCkJD11mu4`), by
> the owner of that session, the Architect's account (`@stijn-dejongh`,
> holder of the role per
> [CODEOWNERS](https://github.com/open-kitty/wayfinder/blob/main/.github/CODEOWNERS)).
> They were received first-hand, not relayed. They answer the session's
> summary of the decisions pending in open pull requests 108, 109, 96, 93
> and 97, and of a stale statement on the [index page](../README.md). The
> text is unchanged, except that each heading line of the message is a
> heading here.
>
> **Standing.** The landing session records confirmations given in it
> ([ruling of 18 December](./architect-ruling-2026-12-18-landing-confirmation.md)).
> This record accepts no decision record and changes no page of the
> reference by itself. Where a ruling accepts a proposal "in principle",
> the wording that applies it is checked against the existing direction
> before it is applied, as the ruling asks. What each ruling settles is
> stated where it is applied, which cites this page. This page is not
> edited to track later decisions.

## The rulings

Regarding the outstanding Wayfinder decisions:

### #108 — Clockwork

Accept Q2, Q3 and Q4 in principle, subject to the proposed wording
preserving the existing architectural direction.
For Q5, present the exact proposed glossary amendment and ambiguous
references before acceptance.
Sequence #109 before #108 where required by their source references.

### #96 — Distribution

Reconcile the proposal with the Operator's existing rulings:

* A documented and qualified governed journey using the released Charter
  service is a 4.0.0 prerequisite.
* Events write-service integration and distribution may follow in a
  subsequent release.
* A dedicated installer is not a 4.0.0 prerequisite. A documented,
  qualified manual journey is sufficient.
* Charter owns Pack registration and governance establishment. Recover the
  precise outstanding question in Charter #773.
* The responsibility for recording which released components have been
  qualified together belongs to product composition and distribution,
  currently allocated to the Spec Kitty repository. Use existing release
  records and qualification evidence. No separate compatibility
  infrastructure is commissioned.

### #109 — External systems

Accept architectural reference as the current standing of all four
systems.
Preserve their different prospective uses, particularly Muster's
behavioural research capabilities separately from its existing Spec Kitty
adapter, and Studio's potential as an independent presentation consumer.
No officially supported integration is established.

### #93 and #97

Prepare a concise decision briefing containing the actual alternatives,
their implications, relevant existing decisions, and the precise questions
requiring architectural judgement. Do not reopen already settled matters.

### README housekeeping

Correct the decision-record count and reading guidance against the actual
accepted ADRs. This is documentation reconciliation, not a new
architectural decision.

Continue the existing landing arrangements. Record formal acceptance
through the established decision procedure.

## Reading notes

The notes are the landing session's, not the Architect's.

- **"The Operator's existing rulings"** under #96 points to the
  [answers of 19 December](./architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md),
  which the five points restate and refine. Where they differ, the later
  wording here is the one recorded.
- **"The four systems"** under #109 are those of the
  [Clockwork research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/README.md):
  Kestra, Garrison, Muster and Studio.
- **The briefing** for #93 and #97 is prepared for the Architect, outside
  the knowledge base. It decides nothing.
