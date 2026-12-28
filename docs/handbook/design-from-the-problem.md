---
title: Design from the problem
description: Establish what the work means before choosing how a system coordinates it - domain before responsibilities, semantics before mechanisms, iteration without stage gates.
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T08:49:30Z
type: Guide
kind: Explanation
tags: [design-method, domain-design, elaboration]
sidebar:
  order: 1
related:
  - handbook
  - handbook/reasoning-and-evidence
  - handbook/distinctions
  - ref: plans/architectural-elaboration
    note: The seven-step model and its diagram live there.
  - ref: architecture/domain
    note: The domain decomposition.
  - ref: context/architect-brief-2026-12-01-design-handbook
    note: Section 3.1 is the source of this page.
  - ref: context/architect-direction-2026-12-11-untangled-kitty-baseline
    note: Section 2 is the source of the section on modelling restraint.
---

# Design from the problem

The intended architecture is designed from the problem it serves. It is not
derived from the software that exists today. This guidance on method comes
from the Architect's
[brief of 2026-12-01](../context/architect-brief-2026-12-01-design-handbook.md),
section 3.1.

## Six habits

1. **Meaning first.** Establish what the work means independently of the
   system that coordinates it. The first design session asks exactly this:
   "What exactly is a Mission, independently of the system that coordinates
   it?"
2. **Concepts before responsibilities.** Identify the domain concepts and how
   they relate before allocating anything to software.
3. **Three views, kept apart.** Domain decomposition describes the problem.
   Bounded contexts describe where a model and its language hold. Logical
   architecture describes which solution element is responsible for what. One
   does not follow mechanically from another.
4. **Semantics and guarantees before mechanisms.** Say what must be true, and
   what a participant may rely on, before choosing how it is achieved.
5. **Existing implementations are evaluated, not obeyed.** An existing
   implementation is judged for its suitability against the intended design.
   The design is not derived from what the implementation happens to allow.
   For Core (the existing spec-kitty implementation, which today carries
   several responsibilities at once) this has a concrete form: Core adapts to
   the intended Charter and Events contracts
   ([ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md),
   Accepted 2026-12-01), for Events only once that contract is sufficiently
   described ([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)).
6. **Iterate.** Elaboration moves back and forth. A later step may send the
   design back to an earlier one.

## Modelling restraint

**Direction, 11 December 2026.** The Architect's
[baseline instruction](../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#2-pragmatic-modelling-restraint),
section 2, for "subsequent architectural elaboration". Tell four things
apart:

| Ask | Example, from a publisher |
|---|---|
| What **information** does the system need to represent? | Which manuscript this is, and who may approve it for print. |
| What **operations** does it need to support? | Send for legal read. Approve for print. |
| What **guarantees** must those operations preserve? | Nothing goes to print without the approval of someone entitled to give it. |
| What **decisions** are appropriately delegated to actors? | Whether a late change is small enough not to need a second legal read. |

The examples are this page's. Three consequences are the Architect's:

- "Not every useful conceptual distinction requires a corresponding software
  abstraction." A distinction can be kept in language, in a contract or in
  someone's judgement.
- "Semantic independence does not necessarily require mechanical separation.
  Several independently meaningful facts may legitimately be established
  through one operation." The editor who approves a short correction may, in
  one act, establish that it is complete, accepted and incorporated. The
  three facts stay distinct in meaning. What must not happen is that one is
  inferred from another that does not imply it.
- "Retain explanatory knowledge where useful, but avoid introducing
  entities, lifecycle mechanisms or governance machinery solely to achieve
  conceptual completeness."

This is habit 4 applied to the model itself. The
[distinctions to preserve](./distinctions.md) are meanings to keep apart,
not a list of things to build. It is guidance for judgement, not a test a
design must pass.

## The three views

| View | Answers | Example of a statement in it | Where |
|---|---|---|---|
| Domain decomposition | What is the problem made of? | "Coordinating work is a different concern from defining how work may be done." | [Domain architecture](../architecture/domain/README.md) |
| Bounded contexts | Where does one model and its language hold? | "Inside this boundary, 'proof' means a typeset copy for checking." | None is established yet: [semantic boundaries](../architecture/logical-architecture.md#semantic-boundaries) |
| Logical architecture | Which solution element is responsible for what? | "This responsibility interprets lifecycles; that one records what happened." | [Logical architecture](../architecture/logical-architecture.md) |

The examples only show the kind of statement each view makes.

These three are a subset of the seven distinctions on [architectural approach and evolutionary assessment](./evolutionary-assessment.md#from-problem-to-deployment).

## The elaboration model

The seven-step [architectural elaboration](../plans/architectural-elaboration.md)
model and its diagram show which parts of the design depend on which. The
diagram is drawn on that page and is not copied here.

That page says how to read its arrows. In the Architect's words, "These are design priorities and dependencies, not mandatory sequential
gates" (ruling C-03,
[response](../context/architect-response-2026-11-29-strategic-design.md),
section 3).

## What this looks like in practice

Take a publisher deciding how a book gets from manuscript to print.

- *From the problem:* What is the undertaking? Who needs to agree before the
  book goes to print, and what must they have seen? What does "finished" mean
  to the author, the editor and the lawyer?
- *From the implementation:* Which states does our current tool offer, and
  which of them can we rename?

The first set of questions produces a model that a tool can then be judged
against. The second produces a description of the tool.
