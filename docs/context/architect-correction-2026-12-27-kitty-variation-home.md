---
title: "Where the Kitty Variation doctrine lives: the Architect's correction of 27 December 2026"
description: "The Architect withdraws ruling D5: Doc Kitty authors and enforces the Kitty Variation convention, Wayfinder holds no copy, and Open Packs takes its copy from a Doc Kitty release."
doc_status: active
updated: 2026-12-27T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [correction, source-record, operator, doc-kitty, open-packs, kitty-variation]
authors:
  - The Operator, as the Architect, first-hand
related:
  - context/founding-sources
  - adr/0003-wayfinder-scope-authority-and-views
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0006-component-contracts-and-semantic-authority
---

# Where the Kitty Variation doctrine lives: the Architect's correction of 27 December 2026

> [!NOTE]
> **Source record.** The Operator, who is also the Architect, gave these
> answers first-hand on 27 December 2026, in the question dialog of the
> Custodian Lab lander (`session_01E5wJU8tSDcj5XFeug4UgvZ`), while it was
> landing Wayfinder pull request 176 and Doc Kitty pull request 553. An
> agent working for the lander, in the same session, wrote this record from
> the questions and answers as that session holds them. They are quoted
> below in a literal block, in the order given; the last line gives the
> text of the option the Operator chose. The answers are unchanged,
> spelling included.
>
> The text inside the block hashes to SHA-256
> `8d81b9c63f68911e0cf3e4e650cde673c8c1b02fc61dac7381bb71aa6418eb46` (UTF-8, one trailing newline).
>
> **Standing.** The Architect's correction of an earlier ruling of the
> Architect's own on where an ecosystem convention lives. It guides the work from the
> moment it is given. It approves no page and accepts no decision record
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> This page is not edited to track later decisions.

## The questions and answers, first-hand

```text
Question: Wayfinder #176 places the Kitty Variation doctrine in Wayfinder as draft pages. The review found one discrepancy in your ruling's record. It quotes you as saying Doc Kitty references Wayfinder 'rather than reproducing independently maintained doctrine', but the comment on #132 says 'rather than keeping its own copy'. These differ: under ADR-0096, Doc Kitty still keeps a generated copy. Which is your ruling?
Answer: Why does wayfinder keep it, rather than doc kitty? I think I made a mistake when aplroving that shift. dispatch an alignment squad to advise

Question: You said 'Fold and merge 176' for Wayfinder #176, but you also question putting the Kitty Variation doctrine in Wayfinder at all. #176 is exactly that move, and an alignment squad is now advising on it. Should I hold #176's merge until the advice is back?
Answer: Hold until advice

Question: The alignment squad recommends this: Doc Kitty authors and enforces the Kitty Variation convention, and Wayfinder records only the decision about where it lives. The convention's source, its generator, its validator and its drift test all live in Doc Kitty, and it changes often (10 commits since October). Wayfinder's own accepted ADRs keep component contracts out of it (ADR-0003, ADR-0004, ADR-0006). Moving the doctrine to Wayfinder, as #176 and ADR-0096 do, makes a third copy that nothing checks, and every vocabulary change would wait on a Wayfinder approval. The drift the move was meant to fix is between Doc Kitty and Open Packs' copy. The squad's fix for that: Open Packs takes the files from a Doc Kitty release, not by hand. The case for Wayfinder: the convention binds every Open Kitty repository. A short Wayfinder decision answers that, plus a rule that changes binding other components go to you. What do you want?
Answer: Doc Kitty owns it
Option chosen: Close Wayfinder #176. Rework doc-kitty #553 so it says Doc Kitty holds the doctrine and Open Packs takes it from a release. Record your correction in Wayfinder and on #132 and #507. Optionally add a short Wayfinder decision recording where the convention lives.
```

## What it corrects

The earlier ruling, called D5, made Wayfinder "the authoritative home of
the ecosystem-level Kitty Variation doctrine", with Doc Kitty owning its
application, implementation and user guidance. It reached the work through
the Custodian Lab dispatcher, not first-hand, and its three records do not
agree on what Doc Kitty was to keep:

- On [Wayfinder issue 132](https://github.com/open-kitty/wayfinder/issues/132#issuecomment-8120868575),
  Doc Kitty "references Wayfinder rather than keeping its own copy".
- On [Doc Kitty issue 507](https://github.com/open-kitty/doc-kitty/issues/507#issuecomment-8120436104),
  the scope became to "retire the duplicate copy in
  `doctrine/kitty-variation/`".
- The source record proposed in Wayfinder pull request 176 quotes the
  dispatcher's commission as "referencing Wayfinder rather than reproducing
  independently maintained doctrine"
  ([evidence, unmerged](https://github.com/open-kitty/wayfinder/blob/f08bc61d8abff1045f837c17292c91138bd50b2f/docs/context/operator-ruling-2026-12-27-kitty-variation-home.md)).

Asked which wording governs, the Architect questioned the move itself and
asked for advice. D5 was never written into a merged Wayfinder page. This
correction supersedes it in all three wordings.

## What was decided

- **Doc Kitty authors and enforces the Kitty Variation convention.** That
  covers the vocabulary that is its source, the generator, the validator
  and the drift test.
- **Wayfinder holds no copy of the doctrine.** Pull request 176, which
  proposed one, is to be closed. Doc Kitty pull request 553, whose
  ADR-0096 made Wayfinder the place that decides the convention, is to be
  reworked to say that Doc Kitty holds it.
- **Open Packs' copy is to come from a Doc Kitty release artefact,** not by
  hand. This is the first of the options listed on Doc Kitty issue 507.
  How the release carries the files, and how Open Packs takes them, is
  still to be settled there.
- **The correction is recorded** here and on Wayfinder issue 132 and Doc
  Kitty issue 507.

## The advice it followed

An alignment squad advised before the Architect chose. In brief:

- The convention's source, generator, validator and drift test all live in
  Doc Kitty, and the convention changes often.
- Wayfinder's own accepted decisions keep component contracts out of it:
  [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md) §1–2;
  [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md),
  under which "Wayfinder does not hold or restate component contracts";
  and [ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)
  §1, "A component owns its technical contract".
- Pull request 176 together with ADR-0096 would have made a third copy
  that nothing checks, and every vocabulary change would have waited on a
  Wayfinder approval.
- The drift the move was meant to fix is between Doc Kitty and Open Packs'
  copy; taking that copy from a Doc Kitty release addresses it.

## What it does not decide

- **A Wayfinder decision on where the convention lives.** The option the
  Architect chose leaves it optional: a short decision recording that Doc
  Kitty holds the convention, and that changes binding other components go
  to the Architect. None is written or decided here.
- **The release mechanism** for Open Packs' copy, which stays with Doc
  Kitty issue 507.
- **The contents of the convention** itself, which are Doc Kitty's.
