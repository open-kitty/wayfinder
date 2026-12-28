---
title: Architect's answers to the First Assembly referral
description: "The Architect's three answers of 2026-12-12 on custody and the operational record, on silence and takeover, and on silent overwrite and undo."
doc_status: active
updated: 2026-12-12T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, first-assembly, decision]
authors:
  - Curator
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-11-clear-deck
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - adr/0006-component-contracts-and-semantic-authority
---

# Architect's answers to the First Assembly referral

Operation First Assembly was commissioned in the
[disposition of Operation Clear Deck](./architect-disposition-2026-12-11-clear-deck.md),
sections 6 and 7. Its design lines raised eighteen matters for the Architect,
which were merged to nine. Three had to be settled before the design could be
written into the reference. They were put to the Architect on 11 December
2026, each with options and a recommendation, and answered on 12 December
2026. The curator wrote this page. The answers are the Architect's. The
questions and the option chosen are given as they were put and answered.
This page is a source record and is not edited to track later
decisions.

## 1. Custody and the operational record

**Question.** "First Assembly: your Clear Deck disposition seats custody in
work context and says custody is distinct from recording operational facts.
The design needs to say who holds the Coordination destination's records.
Which reading should the reference carry?"

**Options offered.**

- *Three-way split (Recommended).* "An entry's meaning stays with whoever
  authored it (e.g. coordination for a Work Package). The operational record
  keeps and preserves the facts. Work context still resolves and guards every
  place, including the Coordination one, but custody proper covers
  contributions and results in the Target and Contribution roles. Rewrites
  one row that restates your decision."
- *Custody covers all three places.* "Work context holds custody of
  everything in all three destination roles, coordination records included;
  the operational record only says what must be kept. Simpler ownership; the
  history-integrity duty then sits with the custodian."
- *Leave both as Candidate.* "Write the three-way split as the Candidate with
  the alternative beside it, and keep the question on the worklist for the
  first implementation to test."

**Answer.** "Leave both as Candidate".

## 2. Silence, takeover and exclusivity

**Question.** "First Assembly: when an actor goes silent mid-attempt or two
actors overlap on one piece of work, the design proposes five rules of
meaning: silence establishes nothing; whether a second taker can be refused
is declared by the arrangement; ending someone else's attempt is an explicit,
attributed decision by whoever allocated it, else the accountable party; a
taken-over attempt's late effects are refused or arrive as conflict, never as
progress; work that cannot be repeated needs enforceable exclusivity. How
should these stand?"

**Options offered** (descriptions of the options not chosen are not recorded).

- *Adopt as Decided direction (Recommended).* "The five rules become
  direction in the reference. They settle the worklist entry on refusal,
  lapse and concurrent attempts, and they match what the existing tool mostly
  does (explicit forced takeover; recovery as a named actor)."
- *Record as Candidate.*
- *Adopt all but the last.*

**Answer.** "Adopt as Decided direction (Recommended)".

## 3. Silent overwrite and undo

**Question.** "First Assembly: in the reproduced case where reviewed work was
overwritten by a reviewed conflict resolution, the design proposes that a
'supported operation' includes any reconciliation it asked for, so the duty
is to report what was replaced to whoever holds that work's disposition. It
also proposes that restoring everything after a failed landing is a guarantee
of the Git arrangement, not of the domain, and that withdrawing an
already-published effect is a decision, not an automatic undo. This
reclassifies today's tool behaviour in that case as a shortfall and qualifies
'full rollback'. Accept?"

**Options offered** (descriptions of the options not chosen are not recorded).

- *Accept all three (Recommended).* "Report-what-was-replaced becomes part of
  the silent-overwrite guarantee; restoration is stated as the Git
  arrangement's guarantee; undo of a published effect needs a decision. The
  existing rollback guarantee keeps its force within the Git arrangement and
  is not weakened there."
- *Accept the reporting duty only.*
- *Record all as Candidate.*

**Answer.** "Accept all three (Recommended)".

## Applied by the curator (not part of the answers)

- The three-way split of custody, the operational record and the authorship
  of coordination entries is written as a Candidate, with the alternative
  beside it; the question stays on the worklist.
- The five rules on silence, takeover and exclusivity are direction.
- A supported operation includes a reconciliation it asked for and reports
  what it replaced; restoration after a failed landing is a guarantee of the
  Git arrangement, where it keeps its force; withdrawing a published effect
  is a decision.
