---
title: Operational awareness
description: The domain of making what happens intelligible - where things stand, where attention is needed, and no claim of continuing validity that cannot be supported.
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:58:03Z
type: Architecture
kind: Explanation
tags: [domain-architecture, operational-awareness, intended-architecture]
audience:
  - profile: architect
    guidance_text: The point to test is whether an answer about where things stand ever claims more than its basis supports.
  - profile: software-engineer
    guidance_text: Readouts are derived views. This concern never becomes a second source of truth and decides nothing.
related:
  - architecture/domain
  - architecture/domain/operational-coordination
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/collaboration-catalogue
  - architecture/assurance
  - context/glossary
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: Section 3.4, historical evidence and current applicability.
sidebar:
  order: 8
---

# Operational awareness

*View: domain decomposition.*

Operational awareness is the concern of making what is happening
intelligible to those who need to know, and of showing where attention is
needed.

Standing: that a current-state answer must not make unsupported claims about
continuing validity or availability, and that traceability is proportionate,
is **Decided**. The responsibilities below are **Candidate** in their
wording.

## Purpose and scope

Work that nobody can see cannot be steered, trusted or helped. People in
charge need to know where things stand without reading every record.
Participants need to know what concerns them. Someone has to notice when
something is stuck, and after an interruption someone has to be able to tell
what was done and what is still owed.

## Boundaries

| | |
|---|---|
| **Included** | Making progress, evidence, impediments and observations intelligible; telling people what concerns them; drawing attention to where it is needed; answering "where do things stand?". |
| **Excluded** | The durable history and what it is authoritative for ([operational history](./decisions-and-operational-history.md#five-things-about-history)). Deciding what happens next ([operational coordination](./operational-coordination.md)). Intervening, which is a decision by someone entitled to make it ([organisational domain](./organisational-domain.md)). Assessing achievement against a Goal ([strategic coordination](./strategic-coordination.md)). |
| **Neighbours** | Operational coordination, collaborative execution and work context, which say what happened and what is held; strategic coordination and people in charge, who need to know. |

Four things are kept apart: **observing** that something is so,
**signalling** it to someone, holding the **authority to intervene**, and
**carrying out** an intervention. This concern does the first two. It shows
where intervention may be needed and does not intervene. It makes evidence
intelligible and does not weigh it. A request for attention need not be a
request for a decision, and a notification confers no decision authority.

## Responsibilities

- **Make the standing of work intelligible** to those who need it, in their
  terms. Asking changes nothing.
- **Bring what matters to the people it matters to**, without burying it.
- **Make a choice intelligible before consent is asked.** The failure this
  guards against is the Airlock Problem: a person is asked to approve
  without being given an intelligible choice, and the recorded approval then
  proves no informed judgement ([assurance](../assurance.md)).
- **Claim no more than is supported.** An answer about the present says what
  it rests on and as of when. A record that work was completed or accepted
  does not establish that its contribution is still present or applicable in
  the current result, and an answer must not suggest that it does. The same
  holds for availability: "it was kept" is not "it is still there"
  ([historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability)).
- **Stay intelligible after interruption and partial success.** Show what
  happened, what remains outstanding and what needs attention (design
  quality D-13, in the
  [design qualities](./guarantees.md#design-qualities-d-01-to-d-27)).
  Accomplished effects are shown apart from outstanding obligations.
- **Never become a competing source of truth.** A view is derived. It holds
  no authoritative state of its own
  ([invariants](../invariants.md)).
- **Work from what ordinary execution leaves behind**, in proportion to the
  work. The need to know what is happening requires no universal set of
  artefacts.

Decisions it concerns: none.

How a reader tells that an answer is current and complete enough to act on,
and which prevails when a view and the history disagree, is
[open](../../plans/open-decisions.md#what-operational-history-is-authoritative-for).

## Collaboration

Operational awareness takes part in the interaction "making work
intelligible and asking for attention" of the
[collaboration view](./collaboration-catalogue.md#principal-interactions).

- **Operational coordination** says where the work stands, what impedes it
  and what is outstanding. Awareness reads this and writes nothing back.
- **Collaborative execution** supplies what happened and what was noticed.
- **Work context** says what is held, what has been retired and whether a
  needed thing is still available.
- **The organisational domain** says who is responsible and who may act, and
  so whom a development concerns.
- **Strategic coordination** receives views of progress. Judging whether the
  Goal is advanced is strategic.

## Example

**The packing line.** A board on the shop floor shows which shifts have been
retrained. The safety officer gets a note that the night-shift session is
blocked by an unsigned procedure. The board decides nothing, and the note
asks for nothing but attention. Six months later the board still shows the
late shift as trained, although four of its operators are new. A board that
said "trained on 3 March" would claim only what it knows; one that says
"trained" claims that the training still holds.

**Other work.** An editor sees at a glance which chapters are drafted, in
review and accepted. In software the same concern is met by a dashboard, a
status line in a chat or a weekly summary.

## Sources

- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: section 3.4 (historical evidence and current
  applicability) and Decision 4 (partial success is intelligible).
- [Reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  of 11 December 2026: operational history and proportionate traceability.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md):
  D-13, operational intelligibility.
- [Proposal of 29 November 2026](../../context/strategic-domain-proposal.md)
  and [design handover](../../context/architect-direction-2026-12-07-operation-cartography.md)
  of 7 December 2026: the concern, "what is happening, and where is
  intervention needed?".
- Historical record: the Architect's answers of 7 December on attention
  requests and on observation, signalling and intervention are in the
  [questions](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md).
  This page as it stood before is at [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/operational-awareness.md).
