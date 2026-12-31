---
title: "Undertaking custody, identity and authority: the Architect's answers of 28 December 2026"
description: "The Architect's first-hand answers to four Left Luggage questions: custody is in work context, identity is the Undertaking's, facts are authoritative; the first slice undecided."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [answers, source-record, operator, custody, identity, left-luggage]
authors:
  - The Operator, as the Architect, first-hand
related:
  - context/founding-sources
  - plans/open-decisions
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/information-ownership
---

# Undertaking custody, identity and authority: the Architect's answers of 28 December 2026

> [!NOTE]
> **Source record.** The Operator, who is also the Architect, gave these
> answers first-hand on 28 December 2026, in the question dialog of the
> Operation Left Luggage research session
> (`session_01E5wJU9zMghSx8qJWx4HQvb`), after the session opened Wayfinder
> pull request 183. The same session wrote this record from the questions
> and answers as it holds them. They are quoted below in a literal block, in
> the order given. For an answer that chose an offered option, the line
> after it gives the text of that option as the session offered it; the
> last answer is the Architect's own text. The answers are unchanged.
>
> The text inside the block hashes to SHA-256
> `620730f437d183deabda4ba4650b490cc622cf4409e3dbc34456f38f22a2f8b6` (UTF-8, one trailing newline).
>
> **Standing.** The Architect's answers in direction to questions put by
> research. They guide the work from the moment they are given. They approve
> no page and accept no decision record
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)),
> and they commission nothing. This page is not edited to track later
> decisions.

## The questions and answers, first-hand

```text
Question: Architect, on #180 (Operation Left Luggage, draft PR #183): is 'undertaking custody' a new logical responsibility, or the holding part of the Decided work-context concern ('No domain is added')?
Answer: Part of work context (Recommended)
Option text: Undertaking custody is a grouping inside the Decided work-context seat, next to custody of results and places to work. No new domain.

Question: Architect, on #180: does 'undertaking identity' mean the Undertaking's own identity (independent of Mission or Governed Operation), or Core's mission_id? Core's mission_id identifies one Mission arrangement; Ops are keyed by invocation id.
Answer: Undertaking's own (Recommended)
Option text: The Undertaking's identity, established by whoever answers for it; mission_id stays today's addressing identifier; Governed Operations in scope; the creator mints, custody holds the index.

Question: Architect, on #180: Wayfinder treats plan and task documents as derived from coordination's facts; Core derives Work Package facts from the documents (wps.yaml, tasks/WP*.md). Which direction is intended?
Answer: Facts are authoritative (Recommended)
Option text: Wayfinder's direction: documents are content held by custody; WP identity and standing are coordination's and Events', reached via the reconstruction's recorded definitions and facts.

Question: Architect, on #180: for the first read-only consumer slice (spec-kitty-events#455), which composition and surface?
Answer: Undecided yet, pending investigation results, trade-off, and discussion on https://github.com/orgs/open-kitty/discussions/20 .
```

## What they settle, and what they do not

The questions are Q1, Q2, Q3 and Q5 of the
[questions left by Operation Left Luggage](../plans/open-decisions.md#questions-left-by-operation-left-luggage);
the research behind them is the
[debrief](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-left-luggage-2026-12/debrief.md),
research evidence.

- **Q1.** Undertaking custody is part of the work-context concern, in line
  with its Decided seat
  ([custody and continued availability](../architecture/domain/placement-and-lifetimes.md#custody-and-continued-availability)).
  No new domain or responsibility is named.
- **Q2.** "Undertaking identity" means the Undertaking's own identity,
  independent of its arrangement. `mission_id` stays today's addressing
  identifier; Governed Operations are in scope; the creator mints, and
  custody holds the index.
- **Q3.** Facts are authoritative. Documents are content held in custody;
  Work Package identity and standing are coordination's and Events', as
  Wayfinder's
  [authority table](../architecture/domain/information-ownership.md#who-is-the-authority-for-what)
  states. Core's present derivation of Work Package facts from documents is
  a deviation to be resolved through the reconstruction's recorded
  definitions and facts, not through custody.
- **Q5, not answered.** The composition and surface of the first read-only
  slice are "Undecided yet, pending investigation results, trade-off, and
  discussion" on
  [Open Kitty discussion 20](https://github.com/orgs/open-kitty/discussions/20).

Q4 and Q6 to Q9 were not put in this dialog and stay open. Nothing here
changes a reference page; reconciling the reference with these answers is
later work.
