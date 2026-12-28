---
title: Strategic coordination
description: The domain concerned with Goals and Objectives, which stand above individual Undertakings, with choosing which Undertakings to establish, and with what results achieved.
doc_status: active
updated: 2026-12-14T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:58:03Z
type: Architecture
kind: Explanation
tags: [domain-architecture, strategic-coordination, intended-architecture]
audience:
  - profile: architect
    guidance_text: The seam with operational coordination, where an Undertaking is established, and who assesses fulfilment are the points to test.
  - profile: innocent-bystander
    guidance_text: This is the part that decides what is worth doing. The examples show it without any software.
  - profile: kitty-maintainer
    guidance_text: Nothing here asks for a planning or portfolio system. Existing trackers and documents already serve this concern.
related:
  - architecture/domain
  - architecture/domain/operational-coordination
  - architecture/domain/organisational-domain
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/collaboration-catalogue
  - context/glossary
  - context/architect-direction-2026-12-07-operation-cartography
  - ref: context/architect-direction-2026-12-11-untangled-kitty-baseline
    note: Section 1, what an Undertaking is.
  - context/architect-direction-2026-12-14-cartographers-compass
sidebar:
  order: 2
---

# Strategic coordination

*View: domain decomposition.*

Strategic coordination is the concern of deciding what is worth pursuing,
and of asking afterwards whether pursuing it changed anything.

Standing: that this concern is distinct from operational coordination, and
what an Objective and an Undertaking are, is **Decided**. The rest of the
page is **Candidate**. The marks are explained on the
[hub](./README.md#standing-of-statements).

## Purpose and scope

People who work together have to settle what they are trying to achieve
before, and while, they organise the work. They set a direction, turn it
into something that can be reached, weigh possible Undertakings against each
other and establish some of them. Later they ask whether the results
advanced what they sought.

A **Goal** is a direction: a safer workplace. An **Objective** is an
intended outcome that can be reached and assessed: no lost-time injuries on
the packing line for twelve months. An Objective must permit a meaningful
assessment of achievement. That need not be a number; a condition that can
be checked is enough.

The concern exists wherever work is coordinated, whether it is kept in a
tracker, a planning document or a conversation. Those are realisations of
it. It needs no portfolio system, and a small piece of work can be
established by someone simply deciding to do it.

## Boundaries

| | |
|---|---|
| **Included** | Goals and Objectives; alternatives; priorities; how Undertakings relate to each other; choosing which to establish; assessing achievement and effects. |
| **Excluded** | Carrying an Undertaking through ([operational coordination](./operational-coordination.md)). Who is entitled to set an Objective or to establish an Undertaking ([organisational domain](./organisational-domain.md)). How work is to be conducted ([Charter domain](./charter-domain.md)). |
| **Neighbours** | Operational coordination, the organisational domain, the Charter domain and operational awareness. |

Two lines are drawn here.

**Considered is not established.** Work that is only being considered is
not an Undertaking. Declining or deferring it is not cancelling or
suspending anything. Commitment to explore a course of action is not
commitment to that course.

**Establishing is one act among several.** Establishing an Undertaking,
allocating its work and taking that work on are distinct acts, and they need
not coincide in time or in who performs them (Candidate). An Undertaking may
exist before any work starts and before anyone is allocated. It is
established by an actor authorised to do so; this concern prepares the
choice and may or may not be where it is made. Who answers for an
Undertaking once it exists is
[open](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result).

## Beside higher-level coordination

**Decided** ([closeout decisions of 14 December 2026](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#10-q10--cartographers-interpretations)):
higher-level coordination is "an additional problem-space concern", and
it is not to be "definitively subordinate[d]" to strategic coordination
"before further cartography establishes that relationship". It is
described on the
[domain hub](./README.md#higher-level-coordination-an-additional-concern)
and not here. An earlier revision of this page placed it within this
concern as a Candidate; that placement is withdrawn.

What the two share is on this page already: Goals and Objectives stand
above individual Undertakings, and "considered is not established".
What the page does not hold, and does not now claim, is how initiatives
and programmes relate to each other, dependencies between Undertakings,
effort, and oversight of the whole.

## Responsibilities

- **Keep Goals and Objectives stated above individual Undertakings.** An
  Objective is not the property of one Undertaking. Several Undertakings may
  pursue it, at once or in turn, and it may outlast all of them. Stating it
  apart from them is what lets each be related to what it is for
  ([Objective and Undertaking](./undertakings-and-coordination.md#objective-and-undertaking)).
- **Make alternatives and priorities visible** enough to choose between.
- **Make establishment explicit**, so that "considered" and "established"
  are never confused. For a direct request the Objective may be no more than
  what the request asks for, and nothing requires it to be recorded
  separately. Whether a request is an Undertaking at all is left to the
  actors; there is no rule.
- **Relate outcomes to the Objective and effects to the Goal.** A returning
  outcome is information. It establishes no further Undertaking by itself.
- **Reconsider direction as evidence emerges.** What an Undertaking
  returns may change which Objectives are worth pursuing. Reconsidering
  is a decision by whoever holds authority over the Objectives; the
  evidence prompts it and does not make it.

Four concerns are kept apart when results are assessed: **completing work,
delivering results, realising value and sustaining value**. "Every session
held" is completion. "No lost-time injuries for twelve months" is value
realised and sustained. Which of the four an Objective reaches for depends
on how it is stated, and that choice sets the scope of the Undertaking.
Rollout and follow-up, which realise and sustain value, may be the subject
of Undertakings of their own. They need no domain of their own.

Three assessments are likewise distinct and may be made at different times:
that a coordination arrangement has ended, that an Undertaking fulfilled its
Objective, and that the Objective itself has been achieved. Each may rest on
mechanical evaluation, on authorised judgement or on both. Who assesses
fulfilment is
[open](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result).

Decisions this concern prepares: what to seek; which Undertakings to
establish, decline or defer; which matter more. When an Objective changes
during the work, authorised actors decide whether to amend the Undertaking
or establish another (Decided). Humans hold authority over Objectives; that
is Human in Charge, stated among the [invariants](../invariants.md).

## Collaboration

Strategic coordination takes part in the interactions "establishing an
Undertaking" and "accepting results and assessing fulfilment" of the
[collaboration view](./collaboration-catalogue.md#principal-interactions).

- **Operational coordination** receives an established Undertaking and
  returns outcomes and evidence. It learns of a revised Objective or a
  changed priority.
- **The organisational domain** says who may set an Objective and who may
  establish an Undertaking. An Objective set by someone without that
  authority is a suggestion.
- **The Charter domain** may supply guidance on how to plan, research or
  prioritise. It does not hold Goals, Objectives or the set of Undertakings.
- **Operational awareness** shows whether established work is moving.
  Effects observed outside any Undertaking also arrive as information; no
  producer is fixed for them.

## Example

**The packing line.** A plant manager states a Goal: a safer workplace. The
safety committee turns it into an Objective: no lost-time injuries on the
packing line for twelve months. They consider three Undertakings:
retraining, new guards on two machines, and a redesign of the line. They
establish the first two and defer the third. A year later they compare the
injury record with the Objective. The retraining was complete months
before; whether its value was realised is the later question.

**A book.** "Write a book about architectural decision-making" is a Goal.
"A complete manuscript accepted by the publisher" is an Objective. Whether
it is pursued as one Undertaking, or as a research Undertaking followed by a
writing one, is decided here. How each is then coordinated is not.

**Research before commitment.** A research Undertaking is established to
find out whether a product line is viable. It finds that it is not. The
research fulfilled its own Objective, and no further Undertaking follows
from it. Research and planning are ordinary Undertakings with no special
semantics.

## Sources

- [Closeout decisions of 14 December 2026](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md),
  section 10: higher-level coordination is an additional concern.
- [Design handover](../../context/architect-direction-2026-12-07-operation-cartography.md)
  of 7 December 2026, sections 3.1 to 3.4 and 4: the concern, its
  distinction from operational coordination, and the four value concerns.
- [Baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
  and [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  of 11 December 2026: Objective and Undertaking.
- [Operation Clear Deck commission](../../context/architect-direction-2026-12-11-clear-deck.md),
  section 6: Objectives above individual Missions.
- Historical record: the Architect's answers of 7 December on Objectives,
  measurability, establishment, fulfilment and value realisation are in the
  [questions](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md);
  the four concerns are set beside their source in the
  [Chain of Accountability correlation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/chain-of-accountability.md).
  This page as it stood before is at [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/strategic-coordination.md).
