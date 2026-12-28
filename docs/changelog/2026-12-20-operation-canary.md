---
title: "Operation Canary: producing an assurance signal is not using it"
description: "Operation Canary's transferable findings on Charter's mutation testing recorded as research, and the Operator's disposition of 20 December recorded as a relayed source record."
doc_status: active
updated: 2026-12-20T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, charter, assurance, mutation-testing, source-record]
related:
  - context/architect-direction-2026-12-20-canary-mutation-signal
---

# 2026-12-20 — Operation Canary

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page added is a draft.

## Research added

- **[Operation Canary: producing an assurance signal is not using it](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-canary-2026-12.md)**,
  kept with the research evidence and not published on the site. It
  carries over the transferable findings of Canary's report on Charter's
  mutation testing, cited at a pinned revision: a signal produced weekly
  and not read; findings only where survivors were read in context with
  an owner and a reviewer; floors whose margins hide single gaps; the
  premise of Forward Bearings R5 contradicted for storage; scope artefacts
  that will turn runs red. It decides nothing. It was written by a curator
  session from the report, not as an independent reading.

## Source record added

- **[Operation Canary: the Operator's disposition, as relayed](../context/architect-direction-2026-12-20-canary-mutation-signal.md)**:
  the Operator's disposition of 20 December 2026 on Charter's practice,
  relayed verbatim by the Cloud Kitty Root Dispatcher: seven points, what
  to reconcile in Charter, and what to keep off the 4.0.0 critical path.
  It is the Operator's direction on how Charter's work is done, not a
  decision about Wayfinder's architecture.

Nothing in Charter or its workflows was changed.

## Review at landing

A review squad from the landing session read the change on 20 December
2026 (procedure `adversarial-squad-deployment`; `reviewer-renata`,
`researcher-robbie`, and `architect-alphonso` as the opposed lens). The
Operator confirmed in that session that the Canary disposition's items 1
and 3 supersede item 6 of the Forward Bearings dispositions of the same
day on cadence and on storage; the source record's note says so. The
lander folded in:

- bounded the R5 heading to storage's write and repair paths;
- gave the storage coverage as 386 of about 4,136 mutants;
- stated the unread green reports as no record of their being read;
- stated R5's premise as made without opening the PIT reports;
- credited the confirmation of the addendum's direction to Canary's
  re-check, not to independent agreement;
- restored "first-floor" runs and "new untested adapters" from the report;
- added Operation Keystone, and its later section 13 on Canary's
  referral, to the sources, with a note that links pinned to unmerged
  branches may stop resolving;
- renamed "What the Operator decided" to "The Operator's disposition for
  Charter";
- linked the central finding to
  [guarantees outlive mechanisms](../architecture/assurance.md#guarantees-outlive-mechanisms)
  as consistent with it, not new.

The research page's open questions stay open. This section approves
nothing.
