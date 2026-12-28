---
title: "Unavailable provider: a transitional arrangement for 4.0.0"
description: "The Architect's disposition on Core #8334 recorded, and noted beside Keystone D7's availability table and on the worklist as a transitional discrepancy."
doc_status: active
updated: 2026-12-21T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [keystone, core, unavailable-governance, transitional]
related:
  - context/architect-disposition-2026-12-21-unavailable-provider-transitional
  - plans/open-decisions
---

# 2026-12-21 — Unavailable provider: a transitional arrangement for 4.0.0

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft.

## Added

- **[The Architect's disposition of 21 December 2026 on Core #8334](../context/architect-disposition-2026-12-21-unavailable-provider-transitional.md)**,
  a source record, relayed by the lab of [the Architect's delegate] and confirmed first-hand,
  with rows in the [context index](../context/README.md) and
  [founding sources](../context/founding-sources.md).

## Changed

- **[Contracts and the direction of adaptation](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation)**:
  a note beside Keystone D7's table. For Core 4.0.0, #8334's continuation
  under `report` is retained as an explicitly transitional arrangement,
  a discrepancy against D7's refusal row; it establishes no governance
  adherence. The table stays the intended direction.
- **[The worklist](../plans/open-decisions.md#adr-0007s-undecided-list-and-the-governance-transfer-questions)**,
  D-3a: the same, linking Wayfinder #83.

Core's own record (the Saving Grace specification, FR-017) is cited by
reference and was not verified from here.

## Review at landing

Checked by the lander. The logical architecture note now quotes the
disposition exactly ("Do not claim that continuing under `report`
establishes governance adherence …"), and "Custodian Lab" in Wayfinder's
prose reads "the lab of [the Architect's delegate]". In the landing
session the Operator confirmed the disposition as his, as Architect.
