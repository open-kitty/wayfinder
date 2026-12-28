---
title: "System context proposed; product lines retired; outstanding objectives carried forward"
description: "A proposed system-context view of Core, notes retiring the product-line names, and the roadmap's still-outstanding objectives, from the Core docs reconnaissance."
doc_status: active
updated: 2026-12-25T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [system-context, product-lines, roadmap, events, persistence]
related:
  - architecture/system-context
  - plans/roadmap
  - plans/open-decisions
---

# 2026-12-25 — System context proposed; product lines retired; outstanding objectives carried forward

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing.

The changes follow the Operator's rulings D1, D4 and D5 of 25 December
2026, as relayed to the Core documentation reconnaissance and recorded in
its debrief, cited as evidence at
`open-kitty/spec-kitty@f86ddb69:kitty-ops/research/01MAQBMWGQCHC7EC8QG73S1K32/debrief/core-docs-debrief.md`.

- Added a proposed [system-context view of Core](../architecture/system-context.md)
  (ruling D4): its users, Charter, Open Packs, Events and Doc Kitty. It
  describes Events persistence as service-owned and configurable, with
  Core reading and writing only through the services' clients, as the
  [later rulings of 25 December](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md)
  decide. It leaves custody and the harness as open questions and does not
  draw product composition while ADR-0011 is Proposed. The
  [Architecture hub](../architecture/README.md) lists it.
- Noted on [the worklist](../plans/open-decisions.md#raised-on-24-december-2026)
  that Build Kitty, Brain Kitty and Team Kitty, with its "Multiplayer
  Mode", are retired (ruling D1). The quotations of Charter's text are kept
  as evidence.
- Added the objectives still outstanding to the
  [roadmap](../plans/roadmap.md#9-objectives-still-outstanding-25-december-2026)
  (ruling D5), with what is not carried forward, and a dated note on its
  "Events integration" line. No objective is new.

A Spec Kitty Op (`curator-carla`, `01MAQRA8X2E3XV6WDCBR07TQTH`).
