---
title: "Event Horizon reconciliation: record consistency, community-built interfaces and the reshaped interim"
description: "Directions of 18 December recorded: legality apart from record consistency, interfaces reading Charter and the record, Events PR 331, and research on event patterns."
doc_status: active
updated: 2026-12-18T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [source-record, events, lifecycle, record-consistency, presentation, event-horizon]
related:
  - context/architect-direction-2026-12-18-event-horizon-reconciliation
  - context/architect-direction-2026-12-18-event-horizon-established-patterns
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
---

# 2026-12-18 — Event Horizon reconciliation: record consistency, community-built interfaces and the reshaped interim

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing.

## Source record added

- **[Operation Event Horizon: reconciliation direction, as relayed](../context/architect-direction-2026-12-18-event-horizon-reconciliation.md)**:
  the commission of 18 December 2026, relayed by a dispatching session,
  with how it was confirmed and what the recording session checked at
  source.

- **[Operation Event Horizon: supplementary architectural references](../context/architect-direction-2026-12-18-event-horizon-established-patterns.md)**:
  the operator's direction of the same day, typed into the recording
  session, asking for research on four established event patterns.

## Research added

- **[Established patterns for history, correction and reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/established-patterns.md)**,
  in the Event Horizon research record: Fowler's Event Sourcing, Domain
  Event, Audit Log and Retroactive Event, with their applicability and
  limits. It recovers the existing approaches in Wayfinder and the Events
  package first. It distinguishes derived snapshots, authoritative
  assertions and attributed reconciliation decisions, and incorrect events
  from conflicting decisions that were both legitimate. Candidate
  throughout.

## Reference pages extended

- **[Operational coordination](../architecture/domain/operational-coordination.md#transition-authority)**:
  the allocation restated with consumers and projections; legality and
  record consistency as two questions with two holders; an action
  started from an interface comes to coordination.
- **[Operational history](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record)**:
  a new section on legality and the consistency of the record, with the
  direction's example, established order apart from delivery order, the
  record-level questions left open, reading without Charter, and a
  pointer to the established-patterns research.
- **[Logical architecture](../architecture/logical-architecture.md#an-interface-built-on-the-record-and-charter)**:
  the operational record's row names consistency; a new section, with a
  diagram, on an interface built on the record and Charter.
- **[Collaboration view](../architecture/domain/collaboration-catalogue.md#7-making-work-intelligible-and-asking-for-attention)**:
  interaction 7's contract extended; X-04 qualified. No exchange is
  added: an action started from an interface is one of the existing
  commands to coordination.
- **[Observed implementation](../architecture/observed-implementation.md#transition-authority-incumbent-and-interim)**:
  the interim correction as reshaped, the findings of the lab of [the
  Architect's delegate] as reported evidence, and the divergence between
  three folds, marked as observation and not intended architecture.
- **[Information ownership](../architecture/domain/information-ownership.md#who-keeps-coordination-records)**:
  a pointer that the question of admissibility is narrowed.
- **[Open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing)**
  and the **[roadmap](../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution)**:
  the continuity line decided in principle; record-level semantics added
  as open; projection semantics narrowed.

## Unchanged

- [ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
  stays *Proposed*. A dated note under its Status points to the
  direction; its decision text is as drafted.
- No accepted ADR, ratified page or earlier source record changes,
  apart from one `related:` link added at landing to the rulings record
  of 17 December, pointing to the new record. Its note, which read
  Charter's ADR-0089 as *Proposed*, is left as written; the new record
  says it is now *Accepted*.

## Landing

- Designations replaced as on earlier records (the rule of 14 December
  2026), in this change's own records and prose: "[the navigator]" reads
  "[the Architect's delegate]", and "Custodian Lab" "the lab of [the
  Architect's delegate]", including in the relayed text of the new
  record, whose provenance note says so. Older records on `main` are
  unchanged.

- **Pull request 331 has since merged.** The landing session checked at
  source on 19 December 2026 that it merged on 18 December 2026 as
  `298158e4` on the Events `main`, and that the Events compatibility notes
  there record the interim forcing arrangement, recovery without force,
  the merge-driver limits and the Java folds' silent drop. Observed
  implementation and the source record say so, with pinned links. The
  replay reproduction in the pull request's review is cited as reported;
  the lab's four relayed findings stay as relayed. Charter ADR-0089 is
  cited with its file path at `1c208edb`, where it reads *Accepted*.

## Review at landing

A review squad from the landing session (procedure
adversarial-squad-deployment; reviewer-renata, researcher-robbie, and
architect-alphonso as the opposed lens) read the change on 19 December
2026. The Architect confirmed the reconciliation direction as theirs in
the landing session, and kept the two Op records. This approves nothing.

Folded in:

- ADR-0008's note no longer says the direction restates section 3: it
  says the direction goes further, and that it gives both Java folds
  the equivalent removal against section 8.
- "Independently" restored where the direction says "must not
  independently determine"; Charter's absence quoted in full, with
  "intrinsically".
- Unmarked readings marked *Candidate* or this page's reading, or cut
  back to the direction's words, on five pages.
- An action offered by an interface reaches coordination, or passes
  through it, matching X-10.
- The D3 and D4 glosses marked as the recording session's
  identification; the three-fold divergence marked as the pull
  request's report, not verified.
- The research no longer says pull request 331 removes the exemption;
  a Fowler quote's capital marked.
- The rulings record of 17 December links the new record.

Questions for the Architect:

- The direction allocates to "Events"; the change maps it to the
  *Operational record* row, which holds under one of two readings. Is
  that the intended identity?
- What does the ADR index's Date column mean for a *Proposed* record?
  ADR-0008's date was moved to 18 December.
- Is ADR-0008 revised to carry the direction before acceptance?
- Older Event Horizon records on `main` still read "[the navigator]".
  Are they brought into line?
