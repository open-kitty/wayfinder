---
title: Strategic coordination
description: The domain concerned with Goals and Objectives, which stand above individual Undertakings, with choosing which Undertakings to establish, and with what results achieved.
doc_status: draft
updated: 2026-12-14T00:00:00Z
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
what an Objective and an Undertaking are, is **Decided**. That there is a
perspective above individual Undertakings which the reference had not
described is recognised by the Architect
([direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#12-higher-level-coordination));
that it is described on this page is this page's placement. The rest of the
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
| **Included** | Goals and Objectives; alternatives; priorities; how Undertakings, initiatives and programmes relate to each other, with their dependencies; choosing which to establish; oversight across them; assessing achievement and effects; reconsidering direction. |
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

## Above individual Undertakings

The [direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#12-higher-level-coordination)
asks the reference to "recognise the missing perspective above
individual undertakings", under the heading "Problem-space recognition".
"Provisionally referred to as initiative and portfolio coordination,
this concern includes":

- "Establishing and organising shared goals."
- "Relating programmes, initiatives and undertakings."
- "Understanding dependencies and competing priorities."
- "Commissioning undertakings."
- "Allocating responsibilities and effort."
- "Maintaining collective oversight."
- "Reconsidering direction as evidence emerges."

**What this page already held, and what it lacked.** Read against the
page as it stood, two of the seven were here: goals (the first) and
establishing Undertakings (the fourth, as "commissioning"). One was here
in part: priorities, without dependencies (the third). Four were thin or
absent. The page related each Undertaking to its Objective, and said
little about relating Undertakings, initiatives and programmes *to each
other* (the second). It did not speak of effort, only of which
Undertakings to establish (the fifth). It had nothing on oversight of
the whole (the sixth). And it treated a returning outcome as information
for one Objective, not as a reason to reconsider direction across many
(the seventh). Its examples were all of one group choosing among a few
Undertakings. That is the missing perspective: several pursuits going on
at once, held by different people, competing for the same attention.

**Candidate placement.** These pages describe the perspective here, as
strategic coordination seen across many Undertakings, and add no domain.
The reason is that the Decided line between strategic and operational
coordination already separates deciding what to pursue from carrying a
pursuit through, and the seven concerns fall on the first side of it,
with two exceptions noted below. The direction neither says that the
concern is strategic coordination nor that it is a further one; the
choice is
[referred](../../plans/open-decisions.md#objective-ownership-and-the-commissioning-of-undertakings).
"Initiative" and "programme" are used in their plain sense and are not
defined terms.

Two of the seven reach into neighbours. *Allocating responsibilities*
across pursuits rests on the
[organisational domain](./organisational-domain.md) for who may be
entrusted, and is not the allocation of Work Packages, which stays with
operational coordination. *Collective oversight* needs what
[operational awareness](./operational-awareness.md) shows, gathered
across Undertakings.

Three statements of the direction bound the concern.

- **An Objective comes first.** "An Objective precedes a Mission. Not
  every goal is already a commissioned undertaking." On these pages an
  Objective precedes the Undertaking that pursues it, and a Mission is
  one arrangement of an Undertaking; [considered is not
  established](#boundaries) says the second half.
- **No fixed shape.** "Do not assume a fixed goal-to-Mission mapping or
  mandatory hierarchical decomposition." One Objective may have several
  Undertakings or none yet, an Undertaking may serve more than one
  initiative, and nothing requires a tree.
- **Scale changes the need, not the concern.** "A single operator
  pursuing related objectives across several repositories benefits from
  an intelligible overview of initiatives, dependencies and
  undertakings. A ten-person team collaborating across a larger
  collection of concurrent efforts has a greater need for shared
  oversight, coordination, delegation and alignment." "The concern
  exists independently of its technical realisation."

The [second supplement](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-2-responsibility-boundaries-and-prevention-of-domain-leakage)
adds three lines to the same effect. "Distinguish the pursuit of an
objective from the establishment, prioritisation and coordination of
collective objectives", which is the Decided line between operational
and strategic coordination, drawn across many Undertakings. "A goal is
not automatically a commissioned Mission." And "Preserve recursive
composition and independently progressing undertakings": an initiative
may contain initiatives, an Undertaking may delegate part of its
fulfilment to a further pursuit
([decomposition](./work-packages-and-execution.md#decomposition-and-execution-arrangement)),
and oversight of the whole gives no one the standing to hold up a
pursuit that depends on nothing else.

**Realisation.** "Not every problem domain or coordination capability
described by OCDD needs a dedicated software component within the Spec
Kitty ecosystem. Possible realisations include people, working
agreements, shared documentation, existing tools and future specialised
capabilities." The direction recognises a problem space "without
committing to a particular system, organisational methodology or
technical implementation", and no portfolio system is commissioned. This
repository is itself a small realisation: its
[roadmap](../../plans/roadmap.md) and
[worklist](../../plans/open-decisions.md) relate several undertakings
and their dependencies in shared documents, kept by hand.

"The exact terminology, information ownership, commissioning semantics
and oversight mechanisms remain open."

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
- **Reconsider direction as evidence emerges** (direction of 14 December
  2026). What several Undertakings return, taken together, may change
  which Objectives are worth pursuing and in what order. Reconsidering is
  a decision by whoever holds authority over the Objectives; the evidence
  prompts it and does not make it.
- **Keep the whole intelligible** (same direction; **Candidate** wording).
  Which initiatives and Undertakings exist, how they depend on each
  other and where they compete, in a form that whoever must choose can
  read. How much of it is written down is proportionate to how many
  people must share it.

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

- [Direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md),
  section 12: the perspective above individual Undertakings, the scaling
  scenario and the relationship to OCDD.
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
  [questions](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/questions.md);
  the four concerns are set beside their source in the
  [Chain of Accountability correlation](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/chain-of-accountability.md).
  This page as it stood before is at [revision `173498b`](https://github.com/spec-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/strategic-coordination.md).
