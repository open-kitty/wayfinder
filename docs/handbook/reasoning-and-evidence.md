---
title: Reasoning and evidence
description: Seven kinds of statement used in architectural reasoning, why a gap between them is not automatically a defect, and how examples and counterexamples test a design.
doc_status: active
updated: 2026-12-08T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Guide
kind: Explanation
tags: [design-method, evidence, reasoning]
sidebar:
  order: 2
related:
  - handbook
  - handbook/design-from-the-problem
  - ref: adr/0003-wayfinder-scope-authority-and-views
    note: Scope, authority and view; evidence is referenced, not maintained, by Wayfinder.
  - ref: adr/0001-architectural-authority-and-knowledge-lifecycle
    note: The approval act that ratifies.
  - architecture/acceptance-scenarios
  - ref: context/architect-brief-2026-12-01-design-handbook
    note: Section 3.2 is the source of this page.
---

# Reasoning and evidence

A statement about the architecture can be many different things. Say which
one it is. This guidance on method comes from the Architect's
[brief of 2026-12-01](../context/architect-brief-2026-12-01-design-handbook.md),
section 3.2.

## Seven kinds of statement

| Kind | What it tells you | What it does not tell you |
|---|---|---|
| **Intended conceptual semantics** | What a concept is meant to mean | That anything implements it |
| **Ratified architectural decision** | What has been explicitly decided: by the Architect for Wayfinder, or by a component within its own authority ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §7). A component's accepted decision is not ratified Wayfinder intent. | That it is built, or built that way |
| **Published contract** | What a component promises its consumers | That the promise matches the intent, or that a consumer uses it |
| **Observed implementation behaviour** | What a component did when someone ran it. A reading of its source is an inference about behaviour. | What it is meant to do |
| **Consumer behaviour** | What a user of a contract actually does with it | What the contract allows |
| **Historical evidence** | What was found, decided or built earlier | What holds now |
| **Inference, candidate design, unresolved question** | What someone concluded, proposed or still asks | Anything settled |

Research uses finer categories within these kinds: reported experience,
inspected artefacts, reproduced behaviour, inferred purpose mismatches,
demonstrated consequences, corroboration and counterexamples. The
[research programme](../plans/research-programme.md#evidence-discipline)
sets them out, with how each investigation labels them.

## A difference is not automatically a defect

When two of these disagree, the disagreement is a finding. It is not yet a
verdict.

- A contract that carries less than the intended model may be unfinished work,
  a deliberate limit, or a sign that the model asks too much.
- An implementation that behaves differently from the intended model does not
  by that fact show the model is wrong. It may still reveal a constraint or an
  assumption worth weighing.
- A consumer that ignores part of a contract may say something about the
  consumer, about the contract, or both.

Which of them moves, if any, is a design question. It is not settled by
whichever side was written first or is most complete.
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §8
gives the dispositions for a deviation from an approved expectation, and a
component's contract stays that component's to change (§7).

## What existing implementations are good for

An existing implementation can reveal useful capabilities, real constraints,
ways things fail and assumptions nobody wrote down. It does not determine the
intended model. Wayfinder references such evidence where it helps explain a
choice and does not maintain descriptions of implementations
([ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md), decision 2).
What has been observed so far is listed under
[research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md).

## Testing a line of reasoning

- **Use a concrete example.** "A lawyer must clear a memoir before it is
  printed" tests an idea about obligations better than the idea stated in the
  abstract.
- **Look for the counterexample.** If the model says a finished undertaking
  has met its objective, find the undertaking that finished and did not.
- **Write the acceptance scenario.** State what an observer would see if the
  design held. The candidate
  [acceptance scenarios](../architecture/acceptance-scenarios.md) are written
  this way.
- **Change the domain.** An idea that only works for software development has
  probably inherited an assumption from it. Try a book, a clinical study, a
  conference, a kitchen renovation.

## Guarantees without mechanisms

Prefer a guarantee that does not mention how it is achieved.

| Tied to a mechanism | Independent of it |
|---|---|
| "The status file is updated before the branch is merged." | "Nobody is told the work is complete before the required review has been recorded." |
| "The lawyer's approval is a row in the approvals table." | "A book does not go to print without a recorded legal clearance by someone entitled to give it." |

The second column can be checked against any implementation, and survives a
change of implementation. These rows are illustrations of form; they are not
guarantees of the intended architecture.
