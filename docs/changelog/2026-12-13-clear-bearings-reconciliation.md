---
title: Reconciliation with the Evolutionary Bridge research
description: "The reference reconciled with the findings of the lab of the Architect's delegate: rejection and stale transitions, placement, the Events contract, prompt rendering."
doc_status: active
updated: 2026-12-13T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [clear-bearings, reconciliation, lifecycle, placement, research]
related:
  - architecture/domain/work-packages-and-execution
  - architecture/domain/placement-and-lifetimes
  - architecture/logical-architecture
  - architecture/candidate-realisations
  - plans/open-decisions
---

# 2026-12-13 — Reconciliation with the Evolutionary Bridge research

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft, and every refinement is a
> Candidate.

## What was added

- **A reconciliation record** in the research section, beside the
  synthesis and debrief of the lab of the Architect's delegate:
  [reconciliation with the reference](https://github.com/open-kitty/wayfinder/blob/main/docs/research/evolutionary-bridge-2026-12/reconciliation.md).
  It holds what was observed, reported and relayed, five traces for
  rejection and stale transitions, the lab's corrected hypotheses, a
  referral to the Architect and a handover note for the Architect's delegate.
- **This change also carries the lab's research itself** (the synthesis
  and the debrief), which had not landed. They are another session's
  records and are unchanged, apart from one line added to their index.

## What changed in the reference

- [Work Packages and execution](../architecture/domain/work-packages-and-execution.md#endings-and-what-follows):
  non-acceptance is an ordinary outcome and not an exception; legality,
  authorisation and admissibility against recorded state are three
  concerns; "exceptional authority does not make stale information
  current". All Candidate.
- [Placement, custody and recovery](../architecture/domain/placement-and-lifetimes.md#co-located-and-separated-arrangements):
  a destination that cannot be determined is refused, not defaulted; the
  existence of a named place establishes nothing about where work
  stands. Both Candidate.
- [Logical architecture](../architecture/logical-architecture.md):
  the Events contract that is missing is the semantic one; a technical
  contract exists and is evidence.
- [Candidate realisations](../architecture/candidate-realisations.md):
  corrected. The Charter service serves a step's prompt and does not
  render it.
- [Open decisions](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing):
  one open allocation added.

## What was not changed

- No guarantee, exchange or diagram. None stated a lane, an exception
  flag or a count of modules.
- No claim of a compulsory shared working copy or of a single
  coordination arrangement was found in the reference, so none was
  corrected.
- The glossary. The Candidate principles are in the record and on the
  two domain pages only.
- The lab's corrected hypotheses did not appear in the reference; they
  are recorded as results and nothing was withdrawn from it.

## Limits

Written by one agent session from source read at pinned revisions and
from research. Nothing was executed. The handover by the Architect's delegate was
supplied by the operator to another session and not read by this one:
the ratification on Core issue 8177, the direction on asset precedence
and the lab's list of disproved hypotheses are cited from it as quoted
to this session, and the record says so at each. Not reviewed by anyone else.

## Landing

- Rebased on `main`. The merge of the laboratory branch is replaced by
  one commit that adds its three records, followed by the reconciliation.
- The informal designations in the laboratory's records and on the
  reconciliation are replaced by "[the Architect]" or "[a designation]",
  as on other published pages; nothing else in those records changed.
- At landing, a reviewer read the edge tables at their pinned commits.
  Core `2305803` (`status/wp_state.py`) has three ordinary edges back to
  `planned`, with no `for_review → planned`; Events `86df424`
  (`status.py`) has a family of four, each requiring `force`, and calls
  itself a read-side mirror of Core. The claims hold. Folded:
  - The ratification of Option A on Core issue 8177 is not in any
    repository. On the open-decisions entry and in the reconciliation it
    is now marked *relayed as ratified*, and "settles one rule" reads "if
    confirmed".
  - The Charter contract cited for prompt rendering now names its
    repository.
