---
title: "Operation Clockwork: implementation archaeology of Core and the Orchestrator"
description: "The second part of Operation Clockwork added as research: Core at three pinned states and the Orchestrator read from source, with an assessment and execution traces."
doc_status: active
updated: 2026-12-20T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, clockwork, core, orchestrator, lifecycle, saving-grace]
related:
  - architecture/domain/operational-coordination
  - adr/0007-core-executes-work-and-consumes-established-governance
---

# 2026-12-20 — Operation Clockwork: implementation archaeology of Core and the Orchestrator

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing and decides no question. Every page added is a draft, and no
> page of the reference is changed. The work was authorised by the
> Operator on 20 December 2026, as the Custodian Lab dispatcher relays
> it, under the original commission of Operation Clockwork.

## Research added

- **[Implementation archaeology](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/implementation-archaeology.md)**,
  the second part of Operation Clockwork: whether the existing Core and
  Orchestrator implementations are a suitable foundation for
  definition-driven execution and higher-level coordination. It holds:
  - an assessment of Core at three pinned states (released RC9, `main`
    and the Saving Grace lane, which was in flight) and of the
    Orchestrator;
  - a comparison with the intended responsibility allocation;
  - a candidate model for coordination at any scale, restated from the
    reference, with five scenarios;
  - alternatives for existing machinery, and two readings of the same
    evidence, neither chosen;
  - findings and two points of disagreement for Operation Keystone;
  - three new questions for the Architect, and evidence for decisions
    that are already open;
  - what an opposed review and a verification changed, the reviewer's
    dissent in its own words, and the limits.
- **[Core and the Orchestrator as they are](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/execution-traces.md)**:
  the evidence, with a source reference per statement. The three
  states, four execution traces hop by hop, the lifecycle
  representations, what survives Saving Grace, the Orchestrator and its
  contract with Core, and earlier claims re-checked.

Nothing from the examined repositories was installed, imported or run.
No recommendation is presented as accepted, and nothing is proposed for
building.

After the Operator's dispositions of 20 December, as the dispatcher
relays them, the assessment was revised before it was proposed: its
first question for the Architect asks which definition-driven
capabilities are required, with the released RC9 as evidence and not as
a list to restore; its observations for Core's maintainers are sorted
by how far each is demonstrated; and two of them were tried with the
released RC9 in a scratch project, which the evidence page records.
One is filed, at the Operator's instruction, as
[open-kitty/spec-kitty#8382](https://github.com/open-kitty/spec-kitty/issues/8382).

The pages state the Orchestrator's standing as the Operator gave it on
20 December, as relayed: "It is not a 4.x commitment yet." What they
find about the Orchestrator is held as findings against it, and is not
a defect in a supported 4.0.0 journey.

## Research added to

- **[Operation Clockwork](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/README.md)**:
  its table of pages lists the two new pages, and its head warning and
  section 11 point to them. The research index row says the same.
