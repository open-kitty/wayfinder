---
title: "Operation Loose Ends: the inherited tracker integration"
description: "Research on Core's inherited tracker integration: purpose, guarantees, retirement consequences, interoperability questions and the preserved package."
doc_status: active
updated: 2026-12-17T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, tracker, interoperability, retirement]
related:
  - architecture/domain/strategic-coordination
  - adr/0007-core-executes-work-and-consumes-established-governance
---

# 2026-12-17 — Operation Loose Ends: the inherited tracker integration

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page added is a draft and is research evidence and
> advice.

## Research added

- **[Operation Loose Ends](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-loose-ends-2026-12/README.md)**,
  kept with the research evidence and not published on the site. It
  reads Core's `spec-kitty tracker` command group and the
  `spec-kitty-tracker` 0.5.2 package, whose upstream is gone. Findings:
  the integration is the residue of a hosted product; one path (the Beads
  gateway) was hardened by an earlier agent programme for its own work
  graph; few guarantees are realised; the mission-origin seam has no
  producer or consumer. It records the reusable semantics, four
  interoperability scenarios, questions for a design session, the
  consequences of retirement for users' data and a bounded retirement
  proposal (Option B), which is advice awaiting the Captain's decision.
  The package's digests, licence and provenance are recorded.

## Architecture: unchanged

No architecture page, decision record or plan was changed. The
correlation with the intended model is inference, on the research hub.
