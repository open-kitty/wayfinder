---
title: Design sessions
description: How the Architect and an adviser work in design sessions - six steps, the role of the question catalogue and the discussion agenda, and non-software examples.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Guide
kind: Explanation
tags: [design-method, design-sessions]
sidebar:
  order: 4
related:
  - handbook
  - handbook/distinctions
  - ref: plans/design-sessions
    note: The question catalogue (discussion companion).
  - ref: plans/discussion-agenda
    note: Design conversations drawn from the research questions.
  - ref: adr/0001-architectural-authority-and-knowledge-lifecycle
    note: How ratification is given.
  - ref: context/architect-brief-2026-12-01-design-handbook
    note: Section 3.4 is the source of this page.
---

# Design sessions

How the Architect and an adviser work in design sessions: six steps, questions
that support the conversation, and examples from outside software. This is a
way of working, not a procedure to comply with. It comes from the Architect's
[brief of 2026-12-01](../context/architect-brief-2026-12-01-design-handbook.md),
section 3.4.

## The working approach

1. **Establish a coherent conceptual model through discussion.**
2. **Explore concrete examples from different domains.**
3. **Challenge the model using counterexamples and available evidence.**
4. **Identify semantic boundaries, guarantees and unresolved choices.**
5. **Formalise the resulting design and rationale.**
6. **Obtain explicit ratification where appropriate.**

The brief sets no rule on their order.

## Who does what

- **The Architect and an adviser** lead the design. The next design work originates
  from their sessions.
- **Squads** assist afterwards with formalisation, constructive challenge,
  traceability, visualisation and validation
  ([closeout](../context/architect-response-2026-11-29-closeout.md), section 7).
  They do not elaborate the architecture independently.
- **Ratification** is the Architect's, by the approval act of
  [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).

## Questions support the sessions; they do not run them

Three collections of questions exist. The first two were retired on
28 December 2026 and are kept as history; the
[worklist](../plans/open-decisions.md) is where open questions live. None sets the structure of a session,
and none is a questionnaire, a backlog or a list of approvals to give.

| Collection | What it is | Use |
|---|---|---|
| [Design session companion](../plans/design-sessions.md) | 45 questions drawn from the founding sources and the strategic domain proposal | Material to challenge an emerging model against |
| [Discussion agenda](../plans/discussion-agenda.md) | A small number of design conversations, drawn from the questions the Operation Rosetta research raised | A way into each subject: the problem, an example, what exists, what is open |
| [Operation Rosetta catalogue](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/00-synthesis.md) | The 50 questions the research raised, kept whole as evidence (section 7 of the synthesis) | Drawn on selectively; the discussion agenda is the way in |

"A single coherent conceptual decision may resolve several questions across
multiple sessions"
([response](../context/architect-response-2026-11-29-strategic-design.md),
section 5). Expect questions to dissolve, not only to be answered.

## Examples from outside software

Use non-software examples where they help expose assumptions inherited from
software development. A model of a Mission that only fits a software increment
has probably absorbed something from the tools that build software.

The examples kept in view so far are listed with
[the first session](../plans/design-sessions.md#the-first-session).

A worked research reference also exists: the **Meridian Press** experiment, in
which a fictional publishing house was written as a Charter Pack and exercised
with the existing tooling. It is useful as a source of concrete cases, such as
an editorial and a legal glossary that both define "release", or a libel
clearance that must not be skipped. Its limits are stated under
[Operation Rosetta](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/README.md#the-meridian-press-experiment):
it does not demonstrate the Java Charter service, and it is not a complete
Mission execution.

## An earlier statement of the approach

The [design session companion](../plans/design-sessions.md#how-the-design-is-worked)
quotes six steps as the Architect gave them on 2026-11-29. The six steps above
are the Architect's statement of 2026-12-01. They differ in every step:

| Step | 2026-11-29 | 2026-12-01 |
|---|---|---|
| 1 | Develop a coherent conceptual model through architectural discussion. | Establish a coherent conceptual model through discussion. |
| 2 | Explore its implications using concrete examples from different application domains. | Explore concrete examples from different domains. |
| 3 | Challenge the emerging model against the question catalogue. | Challenge the model using counterexamples and available evidence. |
| 4 | Identify contradictions, omissions, and consequential trade-offs. | Identify semantic boundaries, guarantees and unresolved choices. |
| 5 | Record decisions and their rationale. | Formalise the resulting design and rationale. |
| 6 | Formalise the resulting architectural knowledge. | Obtain explicit ratification where appropriate. |

Both are kept, each on its own page, with their dates. Which one the
documentation keeps, or how they are combined, is the Architect's choice.
