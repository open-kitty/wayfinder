---
title: Collaborative execution
description: The domain of performing work - what the performer of an Execution attempt owes, and why taking part in work confers no authority over it.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Architecture
kind: Explanation
tags: [domain-architecture, collaborative-execution, intended-architecture]
audience:
  - profile: architect
    guidance_text: The page states what a performer owes and leaves the semantics of attempts to the Work Packages page. Check that nothing is said twice.
  - profile: software-engineer
    guidance_text: Doing the work and reporting it is kept apart from deciding that the work may move on.
  - profile: kitty-maintainer
    guidance_text: Harnesses and providers serve this concern. They are mechanisms, and the page allocates nothing to them.
related:
  - architecture/domain
  - architecture/domain/operational-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/domain/organisational-domain
  - architecture/domain/collaboration-catalogue
  - context/glossary
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: Decision 3, Execution attempt; section 3.3.
sidebar:
  order: 6
---

# Collaborative execution

*View: domain decomposition.*

Collaborative execution is the concern of the work actually being done: who
performs it, together with whom, and what happened.

Standing: what an Execution attempt is, and that participation is not
authority, is **Decided**. The responsibilities below are **Candidate** in
their wording.

## Purpose and scope

Coordinated work is carried out by someone: a person, a team, an agent, a
machine. They take on a piece of work, do it within what they are able and
allowed to do, often with others, and say what came of it.

Each occurrence of doing the work is an
[Execution attempt](./work-packages-and-execution.md#execution-attempt). The
intended work, the Work Package, outlasts any one attempt. An attempt may be
interrupted, repeated or continued by someone else, and it is still the same
work. This page says what the performer of an attempt owes. The semantics of
attempts, endings and refusal are on
[Work Packages and execution](./work-packages-and-execution.md).

## Boundaries

| | |
|---|---|
| **Included** | Taking on work, whether allocated, offered or jointly held; performing an attempt, alone or together; saying what happened; the contributions and observations made along the way. |
| **Excluded** | Deciding what becomes of the Work Package ([operational coordination](./operational-coordination.md)). Deciding what applies ([Charter domain](./charter-domain.md)). Holding or delegating authority, and accepting a contribution where that needs authority ([organisational domain](./organisational-domain.md)). Keeping what was produced ([work context](./work-context.md)). |
| **Neighbours** | Operational coordination, the Charter domain, work context and operational awareness. |

**Participation is not authority.** Holding a piece of work, performing an
attempt at it and taking part in it are different things, and the one who
was allocated the work need not be the one who performs it. None of them
confers the right to decide that the work is accepted or that the
Undertaking moves on. A label that a caller supplies for an actor
establishes no decision authority, and a reviewer with a different label is
not thereby independent
([who answers, who decides, who acts](./organisational-domain.md#who-answers-who-decides-who-acts)).

The performer does decide how to carry out the work, within what was
delegated. Whether a person who performs work is to be treated as one more
provider of execution, or differently, is
[left to solution design](../../plans/open-decisions.md#left-to-solution-design).

## Responsibilities

What the performer of an Execution attempt owes:

- **Do the work asked for**, within capability and authority.
- **Say what happened, attributably.** The account says who performed the
  attempt, apart from who was allocated the work and apart from which role
  or profile was in use. Where an agent acts for a person, both are named.
  It says in which context the work was done, how it ended and what supports
  that. For a simple invocation one lightweight record is enough.
- **Leave an interrupted attempt intelligible.** When an attempt stops
  short, what was done and what was not must be clear enough for another
  attempt to continue without repeating or undoing it.
- **Refuse explicitly, with the reason.** Work that cannot or may not be
  done is refused. It is not silently weakened, partly done and reported as
  done, or dropped. A refusal means that no attempt began; what follows is
  for coordination to decide
  ([endings and what follows](./work-packages-and-execution.md#endings-and-what-follows)).
  Silence is not a refusal: it "establishes nothing" (**Decided**,
  [silence, takeover and exclusivity](./work-packages-and-execution.md#silence-takeover-and-exclusivity)).
- **Hand contributions into custody.** What the attempt produced is
  identified and passed on, so that it does not exist only in the
  environment that produced it
  ([custody and continued availability](./placement-and-lifetimes.md#custody-and-continued-availability)).

What is reported is evidence. It is not authority to advance anything, and a
failed check is a finding about the work, not a failure of the performer's
tools.

## Collaboration

Collaborative execution takes part in the interactions "requesting work and
reporting what happened" and "interrupting, refusing and recovering" of the
[collaboration view](./collaboration-catalogue.md#principal-interactions).

- **Operational coordination** asks for work and is told what happened. No
  one need wait, blocked, for the answer.
- **The Charter domain** supplies the expectations that apply, directly or
  in a form adapted to the performer's tools. What applies, how it is
  expressed and who performs are three separate questions. Knowing what
  applies is not the same as having complied. The two ways are
  complementary: a performer may consult what applies itself, may find it
  placed in its harness in the harness's own form, or both. Neither way
  needs the work to be coordinated by any arrangement, and what is placed
  in a harness says what it was derived from and what it left out
  (**Candidate**; [harness adaptation](../logical-architecture.md#harness-adaptation)).
  What is placed may be complete or a proportionate selection, summary or
  reference, and may point to consultation or coordination without making
  either compulsory where the performer can use it directly (**Decided**,
  [disposition of 16 December 2026](../../context/architect-disposition-2026-12-16-native-kitty.md), D2 and D4).
- **The organisational domain** bounds what the performer may decide alone.
  Working independently is not holding authority. A performer who needs a
  decision it may not make refers it.
- **Work context** supplies what the work needs and takes its contributions
  into custody.
- **Operational awareness** receives what was noticed while working.

## Example

**The packing line.** A trainer runs the session for the night shift, with a
machine operator demonstrating the lockout. The trainer reports who attended
and notes that two operators struggled with the new guard. The report is
evidence, and the trainer does not declare the programme complete. Asked to
sign off the operators as competent, which only the safety officer may do,
the trainer refuses and says why.

**An interrupted inspection.** An inspector is called away after two floors
of a five-floor fire inspection. A second inspector completes it from the
first one's notes. There is one Work Package and there are two attempts
(scenario 4 of the [scenarios](./scenarios.md)).

**Other work.** An author drafts a chapter, an agent checks the references
and an editor reads; each says what it did. An agent in a coding harness
makes a change and reports the test results. A developer with no Mission
open asks the same agent to review a change; the review skill and the
team's binding rules are already in the harness, in its own form, and the
agent can still ask what applies to this change.

## Sources

- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decision 3 (Execution attempt; a single lightweight
  record) and section 3.3 (labels, authority and independence).
- [Reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  of 11 December 2026: Work Packages and attempts; allocation and
  participation.
- [Proposal of 29 November 2026](../../context/strategic-domain-proposal.md)
  and [design handover](../../context/architect-direction-2026-12-07-operation-cartography.md)
  of 7 December 2026: the concern, "who performs the work, and what
  happened?".
- The [invariants](../invariants.md) on explicit refusal and on outcomes as
  evidence.
- This page as it stood before is at [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/collaborative-execution.md).
