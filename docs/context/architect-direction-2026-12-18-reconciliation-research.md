---
title: "Reconciliation research: direction and answers, as relayed, and confirmation"
description: "The Architect's direction of 2026-12-18 on the reconciliation-event research and Events #331, the two answers selected later that day, and their confirmation."
doc_status: active
updated: 2026-12-18T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [direction, source-record, reconciliation, events, core, force]
authors:
  - The Architect
related:
  - context/founding-sources
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
---

# Reconciliation research: direction and answers, as relayed, and confirmation

> [!NOTE]
> **Source record, relayed and confirmed.**
>
> **How it reached this page.** The texts below were given by the
> Architect on 18 December 2026 in the dispatching session of the
> lab of [the Architect's delegate]. That session relayed them to the
> session that prepared this page, which did not receive them first-hand.
> The times are the dispatching session's, approximate and in UTC. The
> texts are copied unchanged from that relay, including the spelling of
> the first.
>
> **The 11:05 answers were drafted options.** They were not typed. The
> dispatching session drafted the options in a structured question form
> and marked one in each question "(Recommended)"; the Architect selected
> those two: "Accept the interim risk (Recommended)" and "Source record
> plus ADRs (Recommended)". They are recorded below as selected options.
>
> **In what capacity.** The dispatching session read the 08:40 direction
> and the 11:05 answers as directions about work. The recording session
> asked. The Architect answered first-hand, in the recording session at
> about 15:03 UTC on 18 December 2026, that they were given as the
> Architect. Asked in the same exchange, the Architect confirmed the
> content as relayed. The words of both answers were not kept.
>
> **Confirmed at landing.** In the session landing pull request 85, on
> 19 December 2026, the Architect confirmed that the 11:05 selections
> stand as the Architect's own.
>
> **What this page is not.** It ratifies nothing, changes no status and
> is not edited to track later decisions. The research it governs is
> [evidence, not architecture](https://github.com/open-kitty/wayfinder/blob/main/docs/research/reconciliation-event-2026-12/README.md).
> "#331" is `open-kitty/spec-kitty-events` pull request 331. "#85" is
> this repository's pull request 85.

## About 08:25 UTC: the question

"Can we dispatch a research squad to investigate the option of a reconsiliation n event?"

## About 08:27 UTC

"Events 331 should wait for the findings."

## About 08:40 UTC: the direction

Proceed with landing #331, subject to its existing qualification and review.

Retain Core's current forcing behaviour for now. This is an interim implementation arrangement, not a ratification of the long-term semantics of force.

Let the reconciliation-event research proceed independently.

In addition to the commissioned questions, distinguish:

* Detection of divergent recorded progression.
* Resolution of the underlying operational disagreement.
* Recording of an authorised reconciliation.
* Deterministic reconstruction of the reconciled state.

The event ledger must not acquire responsibility for selecting the operationally correct outcome merely because it detects the conflict.

Investigate whether reconciliation has utility beyond work-package transitions, including concurrent or conflicting decisions in other undertaking contexts. Do not generalise the implementation prematurely.

Ensure that convergence does not come at the expense of silently discarding a consequential decision.

Record the findings in Wayfinder and return the design alternatives for consideration before commissioning implementation.

Do not block Saving Grace or the current release sequence on this research.

## About 11:05 UTC: two answers, selected

**Question:** "Is a concurrent approval a consequential decision here, and who carries that interim risk?"

**Selected option:** "Accept the interim risk (Recommended)", described as: "No real Core log contains the case, and Core's merge driver flags it where it runs. Record the risk as accepted for the interim in #85, and keep the design question open for when Core moves to Events 13. No new work."

**Question:** "Where should your words be recorded?"

**Selected option:** "Source record plus ADRs (Recommended)".

*Not part of the selection.* "Source record plus ADRs" was selected, but
pull request 85 records this page and changes no ADR.
