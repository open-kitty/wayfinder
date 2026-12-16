---
title: Operational coordination
description: The domain that carries an Undertaking through under any arrangement - Work Packages, allocation, dependencies, what follows each ending, referral and outstanding obligations.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, operational-coordination, intended-architecture]
audience:
  - profile: architect
    guidance_text: The responsibilities are stated for any arrangement. Test them against one direct request and against a large coordinated effort.
  - profile: software-engineer
    guidance_text: This is the problem that lifecycle machinery addresses for some work. The machinery is a candidate mechanism and is described elsewhere.
  - profile: kitty-maintainer
    guidance_text: Read the exclusions. Coordinating work is kept apart from defining it, authorising it and doing it.
related:
  - architecture/domain
  - architecture/domain/strategic-coordination
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/collaboration-catalogue
  - architecture/candidate-realisations
  - context/glossary
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: Decisions 1 and 3, and section 3.1.
sidebar:
  order: 3
---

# Operational coordination

*View: domain decomposition.*

Operational coordination is the concern of carrying an Undertaking through:
keeping the work coherent and moving towards what was sought, however that
work is arranged.

Standing: that this concern is distinct from strategic coordination, that an
Undertaking is independent of its coordination arrangement, and the shared
work semantics it relies on are **Decided**. The responsibilities below are
**Candidate** in their wording and placement.

## Purpose and scope

Once an Undertaking exists, someone has to keep it coherent: know what it is
for and where it stands, what work is intended, who has taken which part,
what depends on what, and what to do when a piece of work ends in a way
nobody planned. That concern is the same for a book, a safety programme and
a software release. It exists whether or not any software supports it.

It is also the same for one direct request and for many Work Packages under
a recipe. Mission-based coordination and a Governed Operation are two
[coordination arrangements](./undertakings-and-coordination.md#coordination-arrangements)
among others. The arrangement varies; the concern does not. Whoever
coordinates may be a person, an agent, a mechanism or several of these, and
an agent coordinates within the authority delegated to it.

## Boundaries

| | |
|---|---|
| **Included** | Holding the Undertaking; stating Work Packages; allocating or offering them; dependencies; deciding what follows each ending; referring decisions; outstanding obligations; relating evidence to fulfilment. |
| **Excluded** | Deciding what to pursue ([strategic coordination](./strategic-coordination.md)). Saying which ways of working apply, and offering recipes ([Charter domain](./charter-domain.md)). Saying who holds authority ([organisational domain](./organisational-domain.md)). Performing the work ([collaborative execution](./collaborative-execution.md)). Holding what the work needs and produces ([work context](./work-context.md)). Showing where things stand ([operational awareness](./operational-awareness.md)). Any knowledge of the subject matter of the work. |
| **Neighbours** | All six other domains. |

Coordinating is not deciding everything. This concern decides how the work
is organised and what happens next to a Work Package. It does not decide
what the rules are, who holds authority, whether a contribution is accepted
where that needs an authority it lacks, or what is worth pursuing.

## Responsibilities

They hold under any arrangement. A simple invocation may meet all of them in
one lightweight record, or in the head of the person who asked.

- **Hold the Undertaking.** Know its Objective and scope and where it
  stands. If the Objective changes, the Undertaking may stay the same
  Undertaking; authorised actors decide whether to amend it or establish
  another (Decided).
- **State the intended work as Work Packages.** A
  [Work Package](./work-packages-and-execution.md#work-package) may exist
  before anyone is allocated and survives interruption, reassignment and
  further attempts. A Work Package may be fulfilled through a further
  Undertaking; how far the same semantics recur at each level is open, on
  the [worklist](../../plans/open-decisions.md#left-to-solution-design).
- **Allocate or offer the work.** Work may be allocated, offered and taken
  up, or held jointly. No cardinality is universal. Allocation confers no
  decision authority
  ([who answers, who decides, who acts](./organisational-domain.md#who-answers-who-decides-who-acts)).
- **Keep dependencies.** Establish, change and discharge each
  [dependency](./work-packages-and-execution.md#dependencies): who needs
  what, and until when. A dependency that was never established cannot be
  protected by anyone.
- **Decide what follows each ending.** An interrupted attempt, a refusal or
  a contribution that was not accepted leaves a decision: resume, reassign,
  change the Work Package or abandon it
  ([endings and what follows](./work-packages-and-execution.md#endings-and-what-follows)).
  What a performer reports is evidence. It is never authority to move on.
- **Refer decisions.** Notice when a decision is needed that coordination
  may not make, and refer it to whoever may
  ([decision authority](./organisational-domain.md#decision-authority)). A
  pending referral is not an approval.
- **Keep outstanding obligations visible.** After partial success, hold what
  was accomplished apart from what is still owed, so that recovery neither
  repeats nor undoes independent work
  ([partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery)).
- **Keep ending and fulfilment apart.** That an arrangement reached its last
  step does not establish that the Undertaking fulfilled its Objective, and
  the outcome of a further Undertaking does not by itself fulfil the Work
  Package it served.

**Mechanisms.** A state machine that interprets a lifecycle, and execution
mediated by events, are candidate mechanisms for these responsibilities.
They suit some work and are required for none. They are described once, as
[candidate realisations](../candidate-realisations.md), and that design
serves part of this concern, not the whole of it.

## Collaboration

Operational coordination takes part in most of the
[principal interactions](./collaboration-catalogue.md#principal-interactions).
Not every exchange is an asynchronous event; a question and its answer are
as legitimate.

- **Strategic coordination** hands over an established Undertaking and gets
  outcomes and evidence back. Coordination establishes no follow-on
  Undertaking.
- **The Charter domain** says what applies; coordination applies it to one
  Undertaking. What happens when expectations change during the work is on
  [contextual governance](./contextual-governance.md#when-expectations-change-during-work).
- **The organisational domain** says who may decide. Coordination meets the
  moment when a decision is needed; it owns neither the rule nor the
  authority.
- **Collaborative execution** is asked for work and says what happened.
  Performers do not decide that the work moves on.
- **Work context** is asked for what the work needs and says whether an
  established dependency is still available.
- **Operational awareness** makes the standing of the work intelligible and
  may ask for attention. It decides nothing.

## Example

**The packing line.** The retraining Undertaking is established.
Coordination states one Work Package per shift, notes that the night shift
cannot be trained until the new procedure is signed off, and asks a trainer
to take the sessions. The trainer is called away half-way through the late
shift; coordination asks a second trainer to finish from the first one's
notes. The Work Package is the same and nothing is repeated. When every
session has been held, the work is complete. Whether injuries fell is asked
later, in strategic coordination.

**Coordination added.** A department books a hall for a lecture with one
request. A week later there are four pieces of work and an ordering between
two of them. Coordination has been added. The Undertaking and the booking
already made are unchanged (scenario 2 of the [scenarios](./scenarios.md)).

**A referral.** A release reaches a point that the applicable governance
says needs architectural approval. Coordination cannot give it. It refers
the decision to whoever holds that authority and does not proceed on
silence.

## Sources

- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decision 1 (arrangements; candidate mechanisms),
  Decision 3 (shared work semantics) and section 3.1.
- [Baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
  and [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  of 11 December 2026: the Undertaking and its independence from the
  arrangement.
- [Design handover](../../context/architect-direction-2026-12-07-operation-cartography.md)
  of 7 December 2026, sections 3.2, 3.3 and 3.5: the concern and its
  distinction from strategic coordination; ending and fulfilment.
- Historical record: the Architect's answers of 7 December on establishment,
  fulfilment and the coordination canvas are in the
  [questions](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md);
  the earlier engine-centred account is in the
  [founding solution architecture](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md).
  This page as it stood before is at [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/operational-coordination.md).
