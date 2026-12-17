---
title: "Operation Front Door: orientation research and a candidate Receptionist"
description: "Research on how agents entering the ecosystem orient themselves, a candidate Receptionist skill design, and the SDD framework as predecessor. No architecture changed."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Changelog
kind: Changelog
tags: [research, harness, orientation, front-door]
related:
  - context/architect-disposition-2026-12-16-native-kitty
---

# 2026-12-17 — Operation Front Door: orientation research and a candidate Receptionist

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page added is a draft, and no architecture page, ADR or
> decision was changed. The work was commissioned by the Cloud Kitty Root
> Dispatcher on behalf of the Captain, who keeps architectural and
> editorial authority over Front Door with K4::Navigator.

## Research added

- **[Operation Front Door](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/README.md)**,
  kept with the research evidence and not published on the site. It asks
  how agents entering the ecosystem can orient themselves without every
  component installed or a Charter established, and what a native
  "Receptionist" skill would be. Its finding: most of the material exists;
  what fails is reach. RC9 already ships an orientation skill that is
  installed nowhere observed, its orientation block prints nothing where
  cloud sessions start, and its pack skills cannot reach a session outside
  a governed project. It offers a candidate design (a pointer-first native
  skill behind an always-loaded entry line, honest about absence and
  unavailability, qualified by behaviour), records the original SDD
  agent-augmented development framework as a predecessor with its
  chronology, and puts eight decisions to the Captain, K4::Navigator and
  the Architect.

## Architecture

Unchanged. The research reads the Receptionist against the Native Kitty
disposition (D1 to D4) and ADR-0007, and asks the Architect whether
orientation on entering work, and the distinction between entering and
resuming, belong in the reference.
