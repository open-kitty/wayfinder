---
title: "Design studio: the Architect's approval and the Operator's answers of 28 December 2026"
description: "The Architect approves the System Design hub and its first design article as active with Candidate marks; the Operator routes design discussions to Ideas and opens #20."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, approval, design-studio, discussion]
authors:
  - The Operator, as the Architect, first-hand
related:
  - context/founding-sources
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - design
  - design/execution-domain-and-undertaking-custody
---

# Design studio: the Architect's approval and the Operator's answers of 28 December 2026

> [!NOTE]
> **Source record.** The Operator, who also holds the Architect role, gave
> these answers first-hand on 28 December 2026 in the question dialog of the
> Operation Open Forum session (`session_01E5wJU8fEy9KzyWSXBjGDKa`, Spec Kitty
> Op `01MAXTYWVNF0RASW7X2S974B0N`), which wrote this record. The questions
> are quoted below as the session put them, with each answer exactly as
> given. The session received them shortly before 08:46:47 UTC and recorded
> them at that time; the `verified` stamps carry it.
>
> The text inside the block hashes to SHA-256
> `3690cb8b570519a56d52aa185cf1dba6e1ff3e18d7c87505d550210cb597c153` (UTF-8, one trailing newline).
>
> **Standing.** The third answer is the Architect's approval of the two
> pages listed below, by the act of
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2, under his ruling of the same day that a page may be `active` with
> explicit Candidate marks (D-12 point 1, curation pass, wayfinder#181). The
> markers were entered on his explicit instruction (`AGENTS.md`). The first
> two answers are the Operator's choices about the discussion hub. This
> record approves nothing further.

```text
Question (Operator): Operator: your ids included no System Design category. Should design discussions get their own category? To create it: github.com/open-kitty/open-kitty.github.io → Discussions → the pencil beside Categories → New category. Name 'System Design'. Description 'Candidate architectural designs from Wayfinder's design studio: one discussion per design article. Discussion here decides nothing.' Format: Announcement. Then copy its data-category-id from giscus.app.
Answer: Use Ideas instead

Question (Operator): Operator: open the specimen's discussion in that category now? Title: 'Candidate design: execution domain decomposition and undertaking custody'. First line of the body: https://open-kitty.github.io/wayfinder/design/execution-domain-and-undertaking-custody/ (live once wayfinder#182 lands). Then: 'A candidate design, not accepted architecture. Discussion here decides nothing; decisions are recorded in Wayfinder's ADRs.' I'll then pin its number in wayfinder#182.
Answer: Opened it, included context/background/concerns: https://github.com/orgs/open-kitty/discussions/20

Question (Architect): Architect: your Candidate-marks ruling (wayfinder#181, D-12 point 1) lets a design article be `active` with every design claim marked Candidate, so its discussion is embedded under it. The catch: each revision of an evolving design would then need your re-approval. Which route for the design studio?
Option chosen: Approve the two pages now — "Approve docs/design/README.md and the specimen as `active` under the B4 ruling, so the specimen embeds its thread. Recorded from this answer, with a verified stamp that names it."
Answer: Approve the two pages now
```

## What was decided

- **Approved as `active`, Candidate marks kept:**
  - `design/README.md`, the System Design hub;
  - `design/execution-domain-and-undertaking-custody.md`, the first design
    article.

  The approval covers their Decided and unmarked text and the statement
  that the design is a candidate, not the design. Every later edit to
  either page needs re-approval.
- **Design discussions go to the existing Ideas category.** No System
  Design category is created.
- **The first design article's discussion is
  [#20](https://github.com/orgs/open-kitty/discussions/20)**, pinned in the
  article by number.

## Changes made after the questions were put

The approval was asked of the two pages as they stood in pull request 182.
Following the first two answers, the session then:

- pinned discussion 20 in the article's frontmatter and linked it in place
  of the sentence that said it would be pinned, as the second question
  announced;
- named the Ideas category instead of System Design in the hub's table and
  the article's link sentence;
- marked the article's reading against the ten responsibilities explicitly
  **Candidate**. (Its "custody is not a second authority" paragraph was
  already marked Candidate in the text the Architect approved; corrected at
  landing.)

These changes are for the Architect to confirm when the pull request is
landed.

## Re-approval of one edit, later the same day

After the research commissioned on wayfinder#180 was proposed (pull
request 183), the session put a further question to the Architect in the
same dialog, received shortly before 2026-12-28T08:57:47Z, which the article's `verified`
stamp now carries. The text inside the block hashes to SHA-256
`da330120440de5fd1a1b655d5f3c5f632fd9e7a76cd25f3842139049810f79c7` (UTF-8, one trailing newline).

```text
Question (Architect): Architect: the wf#180 research (draft wayfinder#183, Operation Left Luggage) changes the candidate in the design article you just approved in #182. Its findings: 'undertaking custody' is largely the holding part of the Decided work-context concern; mission_id identifies one Mission arrangement, not the Undertaking; refinements R1–R5; an opposed dissent ('no new capability yet'); a first slice as a read-only CLI --json verb before any HTTP. It also puts nine questions to you (§11). Any edit to the approved article needs your re-approval. What now?
Option chosen: Pointer now, fold later — "Add one 'Research update' note to the approved article in #182, pointing to #183 and its open questions, and re-approve that edit now. Fold in the refinements in a follow-up."
Answer: Pointer now, fold later
```

**What was decided.** The article gains one *Research update* note pointing
to the research and its open questions, re-approved with this answer. The
refinements are to be folded into the article in a follow-up change, which
will need approval of its own.

## Re-approval of a correction to that note

The Architect had answered four of the research's questions before the
note was written, so its "nine questions are open" was already wrong. The
session put a further question in the same dialog, received shortly before
2026-12-28T09:02:57Z, which the article's `verified` stamp now carries. The text inside the
block hashes to SHA-256 `bc25d31966e4a15bd653ecf43467e121193319b51fc611ce9cae5cd1fb5adf81` (UTF-8, one trailing newline).

```text
Question (Architect): Architect: the Research update note I just added to the approved design article (wayfinder#182) says the research's nine questions are open. But you have since answered Q1 (custody is part of work context), Q2 (the Undertaking's own identity, not mission_id), Q3 (facts over documents) and Q5 (composition open, to be discussed on #20). Should I correct the note now?
Option chosen: Correct the note now (Recommended) — "The note says Q1, Q2 and Q3 are answered and links your answers, says Q5 continues on discussion #20, and says the other five stay open. You re-approve that one edit."
Answer: Correct the note now (Recommended)
```

**What was decided.** The note names Q1 to Q3 as answered, with a link to
the answers, says Q5 continues on discussion 20, and says the other five
are open.
