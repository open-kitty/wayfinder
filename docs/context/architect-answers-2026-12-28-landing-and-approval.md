---
title: "Partial landing, approval on a changed base and two landing rulings: the Architect's answers of 28 December 2026"
description: "First-hand answers on S1b-α's questions: partial landing for that case only, approval stands on a changed base unless a dependency moved, two landing rulings confirmed."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [answers, source-record, operator, landing, approval, incorporation]
authors:
  - The Operator, also as the Architect, first-hand
audience:
  - profile: architect
    guidance_text: What was ruled on landing part of an undertaking and on approvals across a change of base, and what stays open.
  - profile: kitty-maintainer
    guidance_text: The exact words to cite when you change how a component binds approvals or records landings.
related:
  - context/founding-sources
  - context/core-s1b-alpha-questions-2026-12-28
  - context/architect-answers-2026-12-24-events-13
  - plans/open-decisions
---

# Partial landing, approval on a changed base and two landing rulings: the Architect's answers of 28 December 2026

> [!NOTE]
> **Source record.** The Operator, who is also the Architect, gave these
> answers first-hand on 28 December 2026, in the question dialog of the
> session that reconciled
> [Core S1b-α's questions](./core-s1b-alpha-questions-2026-12-28.md)
> (`session_01E5wJUAGZWHVGM12P7tbr1n`). The same session wrote this
> record. Questions and answers are quoted below in a literal block, with
> the labels of the options offered and, where an offered option was
> chosen, its text as offered. The first answer is the Architect's own
> text, spelling included.
>
> The text inside the block hashes to SHA-256
> `2de2bda4418f801e4e2f1595f9a16bc6fd8613176fe903cf55671bf91bb1a291` (UTF-8, one trailing newline).
>
> **Standing.** The first, second and fourth answers are the Architect's
> direction; the third is the Operator's, on a pull request in Core. They
> apply from the moment they are given. They approve no page, accept no
> decision record
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md))
> and commission nothing. Not edited to track later decisions.

## The questions and answers, first-hand

```text
Question: Architect: on 28 Dec you ruled that Core's S1b-α Mission is delivered as "Five reviewed PRs to main, Mission kept open". Is landing part of an undertaking before the whole is finished a ruling for that case only, or a general rule? No Wayfinder record answers this. Evidence: joining S1b-α's approved lanes needed conflict resolutions that no single work package's approval covers.
Options offered: "General, result assessed (Recommended)" / "General, approvals suffice" / "This case only" / "Whole only, by exception"
Answer (the Architect's own text): This case only for now, but it leads to question the "all undertakings land as a whole" idea that caused the monster session to being with

Question: Architect: when approved work is carried onto a changed base without being edited (a rebase, a squash), does its approval still stand? Core ties approval to the exact commit on the work package's branch. Wayfinder only has a Candidate: an acceptance names the content accepted. Evidence: an identical file tree isn't a safe test. In a trial, a rewritten commit with the approved tree on a newer base silently undid someone else's fix.
Options offered: "Part yes, result anew (Recommended)" / "Yes, unless a dependency moved" / "No, approve again" / "Leave open"
Answer: Yes, unless a dependency moved
Option text: The approval stands for the result too, unless something the work depends on changed. Least rework, but someone must judge dependence each time.

Question: Operator: how should Core's draft PR #8626 (S1b-α part 1, 8 approved work packages) land? It merged the reviewed lanes unrebased so that the 8 approved commits stay in history. But both active rulesets on Core's main require linear history, which blocks merge commits. A squash or rebase landing creates new commits, so the approved ones would not be in main's history. This session changes nothing in Core; the answer is relayed to Cloud Kitty.
Options offered: "Linear, keep lanes + mapping (Recommended)" / "One-off merge commit" / "Change the rule" / "Decide at landing"
Answer: Decide at landing
Option text: No ruling now. Cloud Kitty is told of the conflict and raises it when #8626 is ready.

Question: Architect: two rulings that govern landing exist only in Core's files, attributed to you. May Wayfinder record them as yours?

(C, 23 Dec) "Landing is admissible when the undertaking has fulfilled its applicable requirements, been accepted, and satisfied any authorisation conditions governing integration or publication. For undertakings without work packages, derive these conditions from the applicable recorded definition. [...] Preserve the relationship between the accepted content and the content actually integrated. Retain work-package approval bounds where applicable."

(C-008, 24 Dec, as Core paraphrases it) A successful consolidation is an attributable operational fact about the content incorporated, distinct from lifecycle progression; Core does not move a work package to done because of it, unless the authored lifecycle declares that transition.
Options offered: "Both, as worded" / "C only" / "C-008 only" / "Neither yet"
Answer: Both, as worded
Option text: Wayfinder records both as your rulings, with C marked as an excerpt (Core's copy has an omission) and C-008 as Core's paraphrase.
```

## What they settle, and what they do not

- **Partial landing.** The ruling "Five reviewed PRs to main, Mission kept
  open" holds for S1b-α only. The answer also puts in question the idea that
  all undertakings land as a whole. It does not replace that idea, so what
  should hold generally is open
  ([worklist](../plans/open-decisions.md#questions-from-core-s1b-α)).
- **Approval on a changed base.** An approval of work that is carried over
  unedited stands, for the result too, unless something the work depends on
  changed. The question covered unedited work only: edited or reconciled
  content is outside the answer. Who judges dependence, and by what, is
  open. How Core recognises unedited work is Core's design.
- **Core pull request 8626.** No ruling on how it lands. The conflict
  between its reasoning and the linear-history rule goes to Cloud Kitty,
  who raises it when the pull request is ready.
- **Ruling C and C-008.** Both are the Architect's, as worded in the
  question. C is an excerpt: Core's copy has an omission, and the original
  was not available. C-008 is Core's paraphrase, shortened further in the question.

## Where Core holds the two rulings

*Evidence, not this record's source.*

- Ruling C, "Crossroads Undertaking II, C", 23 December 2026: quoted in
  [`undertaking_landing.py`](https://github.com/open-kitty/spec-kitty/blob/25722c99838909dda730986ab1f4d897108442b1/src/specify_cli/consolidation/undertaking_landing.py)
  (`25722c99`), the module that lands Missions **without** work packages. It
  adds: "Nothing about a work-package Mission changes: it never takes this
  route."
- C-008, 24 December 2026: a constraint in the specification of Core Mission
  [`definition-driven-work-package-execution-01MAMCBB`](https://github.com/open-kitty/spec-kitty/blob/2f8577882a87574a184c5b1bb8094648cd0ba8e3/kitty-specs/definition-driven-work-package-execution-01MAMCBB/spec.md)
  (`2f857788`). Its last clause was not in the question: "when the first
  succeeds but the second can't proceed, the record shows both outcomes". It
  is a different constraint from the C-008 of the Mission S1b-α is
  delivering.
