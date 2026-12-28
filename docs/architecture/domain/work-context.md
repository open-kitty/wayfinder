---
title: Work context
description: The domain of what work needs and what it produces - finding it, holding contributions and results in custody, and saying whether a needed thing is still available.
doc_status: active
updated: 2026-12-12T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:58:03Z
type: Architecture
kind: Explanation
tags: [domain-architecture, work-context, custody, intended-architecture]
audience:
  - profile: architect
    guidance_text: Custody is seated here by the Architect's decision, with no domain added. The page says what that asks of the concern; its precise allocation is solution design.
  - profile: software-engineer
    guidance_text: A repository or a worktree is one realisation of this concern. The concern is what is held and whether it is still there, not where files live.
related:
  - architecture/domain
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/collaborative-execution
  - architecture/domain/operational-coordination
  - architecture/domain/guarantees
  - architecture/domain/collaboration-catalogue
  - plans/open-decisions
  - context/glossary
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: Decision 4 and sections 3.1 and 3.2.
sidebar:
  order: 7
---

# Work context

*View: domain decomposition.*

Work context is the concern of what work needs in order to be done and of
what it produces: finding it, holding it, and saying whether it is still
there.

Standing: that custody, continued availability, preservation of
dependencies, retirement and deletion, and recovery need an explicit place
in the architecture is **Decided**. That custody is seated in this concern
is also **Decided**: "Custody remains seated within the work context"
([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.3). Custody of contributions and results is distinct from the
recording and preservation of operational facts. They are distinct logical
responsibilities, and need not be separate domains, bounded contexts,
deployed services or storage mechanisms. Who holds the Coordination destination's
records is [on the worklist](../../plans/open-decisions.md#custody-the-operational-record-and-the-coordination-destination).
The responsibilities below are **Candidate** in their wording.
The semantics are on
[placement, custody and recovery](./placement-and-lifetimes.md); this page
states who is concerned and links.

## Purpose and scope

Nobody works from nothing. A piece of work needs to know what came before
it, needs materials and tools, and leaves things behind that later work and
later judgement rely on. What it leaves behind must not live only in the
room, the session or the machine where it was made.

This concern therefore outlives any one coordination arrangement, and often
the Undertaking itself: a result is still held, and still depended on, long
after the work that produced it has ended. The name "work context"
undersells that, and it is kept because no other has been decided.

## Boundaries

| | |
|---|---|
| **Included** | What a piece of work needs to know and to use; the contributions and results it produces; where each is held and in whose custody; whether it is still available; references between these things. |
| **Excluded** | Guidance on how to work ([Charter domain](./charter-domain.md)). Where an Undertaking stands ([operational coordination](./operational-coordination.md)). Whether a contribution is accepted, and who may authorise its retirement ([organisational domain](./organisational-domain.md)). The mechanics of storing and versioning ([generic capabilities](./README.md#generic-capabilities)). |
| **Neighbours** | Collaborative execution, operational coordination, the organisational domain and operational awareness. |

Three lines are drawn here.

- **Knowledge and know-how.** What the work needs to know (what exists, what
  was decided) is context. How to do the work is Charter's.
- **Meaning, place and environment.** What a thing means, where it is held
  and how a working environment isolates it are separate concerns. The
  [placement roles](./placement-and-lifetimes.md#placement-roles) are
  logical and independent of physical placement, topology and storage
  (Decided).
- **Holding is not deciding.** Keeping a contribution is not accepting it,
  incorporating it or publishing it, and none of these follows from another.

## Responsibilities

Candidate in their wording; that custody sits here is Decided.

- **Make what the work needs findable and usable** by those doing it.
- **Hold contributions and results in custody.** Know what exists, where it
  is, in whose custody, and whether it is still available. Its identity and
  provenance do not depend on the environment that produced it
  ([custody and continued availability](./placement-and-lifetimes.md#custody-and-continued-availability)).
- **Keep what is depended on available, or say that it cannot be.** An
  established dependency is preserved until it is discharged, transferred,
  substituted or otherwise resolved. A producer finishing does not end
  someone else's need. This is not indefinite retention, and a need that was
  never established is not protected
  ([continued availability](./guarantees.md#continued-availability)). Who
  owes this when custody and coordination are in different hands is
  [open](../../plans/open-decisions.md#who-keeps-an-established-dependency-available).
- **Retire and delete safely, and report it.** Whoever holds custody carries
  out a retirement, after it is authorised and after checking for
  outstanding dependencies. A retirement is reported, so that a dependent
  can find out
  ([retirement and deletion](./placement-and-lifetimes.md#retirement-and-deletion)).
- **Say what each destination now holds.** After an interrupted or partly
  successful operation, the first step of recovery is knowing what is
  actually there
  ([partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery)).
- **Resolve the placement roles** for a piece of work: where incorporated
  work belongs, where the work is performed or recorded, and where
  coordination information is kept. They may be one place or several.

This concern makes no decision about the work. It answers questions and
carries out what others have authorised. It refuses an operation it cannot
perform safely instead of reporting success.

## Collaboration

Work context takes part in the interactions "providing what the work needs",
"keeping, depending on and retiring contributions" and "interrupting,
refusing and recovering" of the
[collaboration view](./collaboration-catalogue.md#principal-interactions).

| Neighbour | What passes between them |
|---|---|
| Collaborative execution | Draws on context, and hands each contribution into custody. |
| Operational coordination | Establishes, changes and discharges dependencies, and so says who needs what and until when. It asks whether a needed thing is available. It holds the obligations left outstanding after partial success. |
| Organisational domain | Says who may authorise a retirement or a deletion. That authority is not the authority to accept. Where recovery needs judgement, the conflict goes to whoever may decide. |
| Charter and other governance | Say what preservation is expected. They do not hold the things preserved. |
| Operational awareness | Shows what is held, what has been retired and what is outstanding. |

## Example

**The packing line.** The machine manuals, last year's incident reports and
the floor plan are context for the retraining. The attendance sheets and the
revised lockout procedure are what the work leaves behind, and the safety
office holds them. The night shift is still being trained from the old
procedure, and coordination has said so. When the records clerk is asked to
withdraw the old procedure, the clerk finds that dependency and declines
until the night shift has been trained or has been given the new text. The
withdrawal, when it happens, is posted on the notice board.

**Other work.** For chapter 5 of a book, the research notes and the earlier
chapters are context, and the accepted draft is held by the editor. In
software, the repository, the issue history and the architecture pages are
context; a branch deleted while a later change still builds on it is the
same case as the old procedure (scenario 8 of the
[scenarios](./scenarios.md)).

## Sources

- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decision 4 (placement roles), section 3.1 (custody,
  preservation and recovery) and section 3.2 (continued availability).
- The Architect's answer of 11 December 2026 to Operation Clear Deck's
  referral: custody is seated in the existing work-context concern, as a
  candidate; "No domain is added."
  ([answers](../../context/architect-answers-2026-12-11-clear-deck.md)).
- [Architectural disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
  11 December 2026, section 2.3: custody remains seated within the work
  context, and is distinct from the recording and preservation of
  operational facts.
- [Reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  of 11 December 2026: independent lifetimes and placement.
- [Proposal of 29 November 2026](../../context/strategic-domain-proposal.md):
  the concern, "what information and resources are needed?".
- This page as it stood before:
  [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/work-context.md).
