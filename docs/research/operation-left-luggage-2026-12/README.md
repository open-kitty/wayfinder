---
okf_version: "0.2"
title: Operation Left Luggage, December 2026
description: "Where Core main at b003da20 resolves destinations, workspaces and an undertaking's material, where it moves, which defects trace to it, and how the custody candidate holds up."
doc_status: draft
updated: 2026-12-30T00:00:00Z
type: Context
kind: Hub
tags: [research, left-luggage, custody, placement, workspace, core]
related:
  - research
  - research/operation-left-luggage-2026-12/debrief
  - research/operation-left-luggage-2026-12/commission
  - research/operation-left-luggage-2026-12/evidence
  - architecture/domain/placement-and-lifetimes
  - plans/open-decisions
  - research/operation-switchyard
audience:
  - profile: architect
    guidance_text: Whether the candidate custody and workspace decomposition survives contact with Core's code, five refinements to it, the opposed dissent, and nine questions put to you in the worklist.
  - profile: kitty-maintainer
    guidance_text: A map of Core's path resolution and artefact I/O with locations, the defects that trace to it, what the reconstruction already retires, and ten simplification opportunities. It authorises no implementation.
---

# Operation Left Luggage, December 2026

*Research evidence and advice, 28 December 2026. Not architecture, not
guidance and not a decision. One research session, working as a governed Op
on the released Spec Kitty 4.0.0rc9, commissioned by the Operator as relayed
by the Custodian Lab dispatcher, with five delegates it started, one of them
opposed. They were not independent of it. Core was read, and its own build
run in throwaway repositories, at
[`b003da20`](https://github.com/open-kitty/spec-kitty/tree/b003da20c0d9b6eda133e7eff71d01554faa7fd8);
nothing in Core was changed.*

## The question

Which modules resolve the Target, Contribution and Coordination
destinations, execution workspaces and undertaking artefact locations; where
an undertaking's material is written, retrieved and published; whether that
follows one mechanism or several; which defects trace to it; and what that
means for the candidate decomposition of 28 December
([the commission, as relayed](./commission.md); tracking issue
[wayfinder#180](https://github.com/open-kitty/wayfinder/issues/180)).

## The answer, in brief

- There is **no single resolution mechanism**: six resolver families, and a
  placement seam that locates artefacts but performs no I/O.
- **Identity and the Target are inferred from where a command runs**, and the
  Target is defaulted rather than refused when its record is absent. The
  same handle gets different answers from the root, a linked checkout and a
  fresh clone; this was demonstrated on Core main's own build.
- The **reconstruction (Core issue 8538, S1b) retires the status half** of
  this machinery. Identity, Target, artefact placement and publication,
  owned checkouts and Op records are covered by no slice.
- The **candidate decomposition is weaker than the problem**. "Undertaking
  custody" is largely the Decided work-context concern under a new name; the
  "undertaking identity" it would hold has no realisation in Core, where
  `mission_id` identifies one Mission arrangement; and Core derives Work
  Package facts from the documents, the reverse of Wayfinder's authority
  table. Five refinements follow, with the opposed review's dissent that no
  new capability is needed yet.
- The **user benefit is reachable with narrow Core changes**: refuse instead
  of defaulting the Target on read, a recorded identity index, no untracked
  identity on a protected Target, and one list-and-read verb with `--json`.
  That verb is composition A without its HTTP adapter; B gains only as a
  hosted shared service, which is not commissioned.

> [!NOTE]
> **Superseded in part, 30 December 2026.** The last point's sequence, a
> verb in Core's CLI first, is no longer the preferred direction, and the
> dissent's condition of a second consumer is not required
> ([source record](../../context/architect-disposition-2026-12-30-execution-service.md)).
> The findings stand as evidence at their pin. The text is kept as written.

## Contents

| Page | What it is |
|---|---|
| [debrief.md](./debrief.md) | The session's reading: path-resolution and artefact I/O maps, the classification of mechanisms, defects, what is superseded, the challenge to the candidate decomposition, compositions A and B, boundaries, simplification opportunities, the reconciliation with the worklist and the questions for the Architect |
| [commission.md](./commission.md) | The commission, as relayed |
| [evidence/](./evidence/README.md) | The common brief, the five delegates' reports as returned, and the coordinator's verification |
