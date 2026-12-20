---
okf_version: "0.2"
title: "Operation Clockwork, implementation archaeology: debrief"
description: "A short reading of the Clockwork implementation archaeology for the Operator and the navigator: what was asked, found, reproduced, held and asked of the Architect."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, debrief, core, orchestrator]
related:
  - research/operation-clockwork-2026-12
  - research/operation-clockwork-2026-12/implementation-archaeology
  - research/operation-clockwork-2026-12/execution-traces
---

# Operation Clockwork, implementation archaeology: debrief

*For the Operator and [the navigator], 20 December 2026. A reading of
[the assessment](./implementation-archaeology.md) and
[its evidence page](./execution-traces.md), which hold the sources, the
labels and the limits. Written after both had landed, from the pages as
they stand. Research evidence with candidate readings. Nothing here is
decided, and nothing is proposed for building.*

## The question

The [original commission](./original-commission.md) asks whether the existing Core and
Orchestrator implementations "provide a suitable foundation for
definition-driven undertaking execution and higher-level operational
coordination". That commission was recovered on 20 December 2026, after
the first record was written, and is kept as the dispatcher relayed it.

It was read from source at pinned commits:

| What | State | Commit |
|---|---|---|
| Core, released | `v4.0.0rc9` | `5876f31f` |
| Core, current | `main` | `0a610f50` |
| Core, Saving Grace | the implementation lane, in flight and about a third done | `059b20c3` |
| The Orchestrator | default branch, version 0.1.3 | `55df93b1` |

## The short answer

**Definition-driven execution: in part, and less on the Saving Grace
lane than in the released RC9. Higher-level coordination: no, and it is
not shown that software is what is missing.** Both are the research
session's interpretation of what was observed.

## What was found

1. **The work-package lifecycle is fixed in code, and has been
   throughout.** One state machine, identical at all three states, with
   a second copy of its edge table in the Events package. No definition
   supplies its states, its moves or its guards. Open Packs ships a
   lifecycle file that nothing reads.
2. **Around that fixed lifecycle, RC9 had several partial
   definition-driven layers.** An authored graph of steps with
   dependencies. Step contracts as data. A workflow a Mission could
   select and a project could override. One lifecycle gate bound to its
   move by pack data. A run template frozen and hashed per Mission.
3. **The Saving Grace lane removes most of those layers**, together
   with the governance engine they lived in or leaned on, and calls its
   replacements interim. At the pin it runs steps as a strict sequence
   and binds the gate by a constant. In return, a definition recorded
   in the Mission becomes the only source, with a content digest.
4. **So the Architect's suspicion of hard-coding is borne out for
   lifecycle semantics, and in part for Mission Type behaviour at every
   state.** The direction of travel is mixed: towards the
   definition for where a definition comes from, away from it on the
   lane for what a step does and how steps depend on one another.
5. **Core is a software-development tool with a general sequencer in
   it.** A Mission Type with other steps is ordered and prompted. It
   gets work packages, worktrees and gates only by naming a step
   `implement`.
6. **The responsibilities sit where the direction puts them.** Core
   decides transitions and Events records. What differs is the source
   of the decision: the direction has coordination decide from a
   supplied definition, and Core decides from its own code.
7. **The Orchestrator does what it says.** It drives the work-package
   loop of one software-development Mission, in 4,125 lines, through
   Core's programmatic interface. It is not a foundation for
   coordination at other scales and does not claim to be.
8. **Higher-level coordination has no software foundation today.**
   The assessment's own reading, marked there as interpretation: the
   existing software carries a feature implementation well, and it
   carries the smallest scenario simply, where someone asks an agent to
   "correct stale statements on one page", as a governed Op. From a
   research undertaking onwards, what carries the work is an actor with
   guidance. Whether that should change was not tested.

## What was reproduced, and what became of it

After the page was written, two observations were tried once with the
released RC9 in a scratch project.

- **A dependency check can be walked around with no override on
  record.** A work package whose dependency is unmet is refused the
  move to `in_progress`. Moved to `blocked` and then to `in_progress`,
  it is accepted with no force recorded, and both validators pass. It
  stops at the next gate: the move to `for_review` is refused. Filed at
  the Operator's instruction as
  [open-kitty/spec-kitty#8382](https://github.com/open-kitty/spec-kitty/issues/8382), as the
  dispatcher relays it. The research session did not file or read the
  issue.
- **The doctor advises a move the state machine refuses.** It says to
  release a stale claim by moving it back to `planned`. RC9 answers
  that `planned` is not reachable from `claimed`. Held as drift.

## The Orchestrator's standing

The Operator, as relayed: "It is not a 4.x commitment yet." What the
research finds about it is therefore held as findings against the
Orchestrator, and none is a defect in a supported 4.0.0 journey.

- **Its declared policy is not true of what it does.** It declares no
  dangerous flags to Core and launches seven of its eleven tools with
  the flags Core bans. Core checks only what is declared. Read in code
  and in the Orchestrator's own tests; not run.
- **A review passes on an agent's exit code**, under one actor for
  implementer and reviewer.
- **Core's released documentation disagrees with that standing.** It
  calls the external orchestrator "the supported automation model" and
  ships a quickstart marked active. Held as a discrepancy.

## Asked of the Architect

None needs an answer before Core 4.0.0.

- **Q1. Which definition-driven capabilities do we require?** The page
  lists six things a definition could decide, with what RC9 did and
  what the lane does, as evidence and not as a list to restore: what a
  step does; the order of steps beyond a sequence; which workflow a
  Mission follows; which check runs on which lifecycle move; which
  definition a run in flight uses; the lifecycle's states and moves.
  The last was never built at any state.
- **Q2. The Orchestrator repository.** Keep it as a driver for one
  Mission, keep it as a reference, or retire it?
- **Q3. One record for the small end and the large end.** Should an Op
  and a Mission's work be recorded by the same means? Today they are
  two stores.

The page also gives evidence for five decisions that are already open,
among them the roadmap's future undertaking for definition-driven
transition execution and Keystone's D8.

## For Operation Keystone

The exchange is one-way until Keystone's side answers. Six topics are
set beside Keystone's assessment, mostly in agreement. Two points of
disagreement:

1. **What a step's name implies.** Keystone has step ids imply work
   packages, lanes and the commit gate. In the code, lanes are not
   implied by step ids.
2. **The name "R-1"** carries two senses. In the Wayfinder roadmap's
   rulings of 14 December, R-1 ratifies Core #8039's re-scoped release
   gate. In Saving Grace's register, R-1 is "no lifecycle transfer in
   4.0". The Architect's later [answer on Q5](../../context/architect-answer-2026-12-20-clockwork-q5.md) accepts the
   proposal known as P5.2, whose rule is "name the register", and the
   reference has since been [amended to follow it](../../changelog/2026-12-20-clockwork-reconciliation-applied.md). The
   assessment predates both and cites neither.

## Held, by the Operator's disposition

Architectural discrepancies and candidate limitations are held until
they can be assessed together against Keystone and the intended domain
allocation. The page chooses between none of its alternatives, and
between neither of its two readings of the evidence:

- **The harsher reading.** Core is a software-development tool, and
  should not be looked to as the seed of a general mechanism.
- **The kinder reading.** RC9 already had most of the parts of a
  definition-driven executor, and lacked a declared set of states and
  moves.

## Review

- **An opposed reviewer** (a delegate of the research session) made 23
  findings on the first draft: three blocking, one bordering on
  blocking, eleven more substantive, six as dissent and two minor. All
  three blocking findings were right when re-read at the pins, and the
  assessment was rewritten.
- **A verifier** (also a delegate) found 47 of 48 quotations exact. Of
  about 150 citations sampled on the evidence page, seven missed and
  one was partial, about 95 per cent. The four misses of substance are
  corrected. In the assessment's words, "The uncorrected remainder of
  that page has the same expected error rate."
- **The landing review** (a delegate of the landing session, with no
  part in the work) checked 18 citations at the pinned commits and
  found them sound. Its two findings are applied.
- **Dissent that stands:** the reviewer holds that the commission's
  premises were used as yardsticks without being tested, that
  "reusable" was read from coupling and not from any attempt at reuse,
  and that the Keystone section framed Charter's concepts by Core's
  incumbent implementation. The section was changed; the assessment
  says the reviewer "may still find" that it leans that way.

## Limits

- **Read, not run**, apart from the one reproduction. No tests were
  run, and the Orchestrator was not installed.
- **Saving Grace was moving.** Every statement about the lane is about
  one tip.
- **Relayed.** The authorisation, the dispositions and the Operator's
  answers reached the research session through the dispatcher.
- **Outside an Op.** The reproduction and the message that reported it
  were made between two Ops. The assessment discloses this. This
  debrief was first written as a file for the Operator, outside an Op,
  and was added here under one at the Operator's request.
- **Read once, at landing.** A delegate of the landing session, with
  no part in the work, traced this debrief's claims to the assessment
  and the evidence page. Its four findings on fidelity to those pages
  and three on wording are applied. The debrief adds no finding: where
  it and the assessment differ, the assessment holds.
- **Not read:** Core pull requests #8333, #8334 and #8373, and the
  published Orchestrator package 0.1.2.
