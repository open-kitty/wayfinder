---
title: "Events persistence and checkout independence: later rulings recorded"
description: "The Operator's later persistence rulings, confirmed in the Navigator conversation, reconcile the write-port and placement entries and clarify continuity versus portability."
doc_status: active
updated: 2026-12-25T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [events, persistence, continuity, portability]
related:
  - context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence
  - plans/open-decisions
  - architecture/acceptance-scenarios
---

# 2026-12-25 — Events persistence and checkout independence: later rulings recorded

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing.

- Added the [source record](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md),
  with the Operator's own answers and the continuity/portability distinction
  they endorsed. It came as a patch relayed by the Root Dispatcher, and it
  complements the [record of persistence and continuity](../context/architect-rulings-2026-12-25-events-persistence-and-continuity.md).
  The Operator confirmed both the synthesis and that relation first-hand in
  the landing session.
- Reconciled [the worklist](../plans/open-decisions.md#who-owns-step-position)
  with the later ruling. Events persistence supersedes Core-specific ledger
  placement and Git status publication. A configured root bounds the
  service's storage, not the consumer's checkout, and an owned checkout is
  not intrinsically an invalid writer. The remaining records and listing
  questions, and the shared-service design, are not decided. A misplaced
  quotation left by the earlier landing is put back in place.
- Clarified [AS-04 and AS-06](../architecture/acceptance-scenarios.md#scenario-notes)
  without adding a release gate.
- Earlier source records remain unchanged, apart from a pointer note on the
  record of persistence and continuity. Implementation progress is reported,
  not claimed.

A Spec Kitty Op (`curator-carla`, `01MAQGA228S43BVAXC4X2XAQR6`).
