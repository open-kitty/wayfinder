---
title: Confirmation of Option A
description: "The Architect confirms Option A on review rejection and distinguishes lifecycle legality, actor authorisation and event admissibility."
doc_status: active
updated: 2026-12-13T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [lifecycle, review, rejection, source-record]
related:
  - context/architect-confirmation-2026-12-13-option-a
  - plans/open-decisions
  - architecture/domain/work-packages-and-execution
---

# 2026-12-13 — Confirmation of Option A

## Added

- [The Architect's confirmation of 13 December 2026](../context/architect-confirmation-2026-12-13-option-a.md),
  as a source record. It confirms the earlier ratification of Option A on
  Core issue 8177, which pull request #46 could cite only as relayed.

## Changed

- The [open-decisions entry](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing)
  on who holds the legality of a change of standing is now **Decided in
  part**, quoting the confirmation. Still open: who holds the legality,
  the exact rejection-edge semantics, including `for_review → planned`,
  and exceptional continuity behaviour.
- In [work packages and execution](../architecture/domain/work-packages-and-execution.md#endings-and-what-follows),
  the distinction between lifecycle legality, actor authorisation and
  event admissibility, and the rule that ordinary review rejection needs
  no exceptional force, are marked **Decided** with quotes. The rest of
  those paragraphs stays **Candidate**.

## Not changed

- The reconciliation record of pull request #46 is research and keeps its
  "relayed as ratified" wording; this entry and the source record say
  what followed.
- The deferral of Events integration stands, and nothing is authorised
  for publication, as the confirmation says.
