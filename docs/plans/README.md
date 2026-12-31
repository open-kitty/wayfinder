---
okf_version: "0.2"
title: Plans
description: Intended evolution of the Spec Kitty architecture and the architectural decisions it still needs.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Plan
kind: Hub
agent:
  priority: 0.8
---

# Plans

*Plan.*

Plans describe the future: what the ecosystem works on first, in what order,
and which architectural questions are still open.
[Architecture](../architecture/) describes the design; [ADRs](../adr/) record
decisions. The site's sidebar follows this page's four groups, in the same
order. A page that belongs to one group and is mentioned under another is in
the sidebar once.

## Direction and order of work

- [Strategic direction](./strategic-direction.md): the Architect's direction
  of 2026-12-01, with dated notes where later rulings replaced it. Charter
  integration is now a release gate for Core 4.0.0.
- [Roadmap](./roadmap.md): the order of work, reconciled on 2026-12-14 and
  kept current since with dated notes.
  What is established, where things stand, what an integration must do,
  what is undecided or obsolete, and the first increment of the Charter
  integration undertaking commissioned that day.
- [Dependencies for Charter stability and initial integration](./charter-integration-dependencies.md):
  what is known that bears on those objectives, what obstructs them, what is
  deferred, and where the Architect's involvement is needed.
- [Composition experiment](./composition-experiment.md): the plan for a
  manual experiment. A real undertaking, preferably not software, is done
  with guidance from Charter and coordinated by any suitable means.
- [Architectural elaboration](./architectural-elaboration.md): the seven-step
  model of design dependencies and priorities of 1 December 2026, and where
  the steps stand since the reconciliation.
- [Research programme and hypotheses](./research-programme.md): the bodies of
  research, the mechanisms and candidate causal models they investigate, the
  evidence discipline, and the intervention horizons U0 to U4. Evidence and
  hypotheses, not guidance. Added 2026-12-08.

## Open questions

There is one worklist. The other pages here are design-session or
historical material: they decide nothing. The worklist was consolidated
from the registers named below. The agenda conversations (C1 to C8) and the
open conflicts (C-08 to C-24) were checked against it for duplicates only,
not triaged entry by entry. An entry on one of those pages that is still
consequential and is not on the worklist should be raised there.

- [Open decisions](./open-decisions.md): the consequential architectural
  decisions not yet taken, grouped by whether they are needed before
  solution design, can wait for it or are left to it, with what was settled
  earlier. This is the list of record for what is undecided. It replaces
  the earlier registers (D-01 to D-16, the questions DA-01 onwards on the
  domain architecture, and the worklist of 11 December 2026). What became
  of each entry is in the
  [question triage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/question-triage.md).
  The domain questions and the worklist of 11 December are kept as written
  in the research record; the text of D-01 to D-16 is at
  [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498b/docs/plans/open-decisions.md).
- [Design session companion](./design-sessions.md), **sessions 1 to 7**: the
  questions to challenge an emerging model against, grouped by design
  session. Written for the design of 29 November 2026.
- [Discussion agenda](./discussion-agenda.md), **C1 to C8** (no hyphen):
  eight design conversations drawn from the questions the Operation Rosetta
  research raised.
- [Strategic design rulings and remaining uncertainties](./strategic-design-conflicts.md),
  **C-01 to C-25** (with a hyphen): the Architect's rulings on conflicts found
  in the strategic design proposal, and the nine conflicts that stay open.
- [Charter composition: questions and alternative approaches](./charter-composition/questions-and-approaches.md),
  **CQ-1 to CQ-26**: design-session material on preference-driven Charter
  composition, with three alternative approaches. It is part of the
  [charter composition](./charter-composition/README.md) material and decides
  nothing.

"C5" and "C-05" are different things. C5 is the agenda conversation about
governance over time. C-05 is a ruling about how design proposals are kept
apart from founding source records.

## Charter composition

- [Preference-driven Charter composition](./charter-composition/README.md):
  design-session material on the composition proposal, in ten pages with their own reading order. It decides nothing.

## Records of how these pages were made

- [Strategic design validation](./strategic-design-validation.md): a record
  of how the strategic design pages were checked against their sources. Read
  it only to verify a transcription.
- [Elaboration inputs](./elaboration-inputs.md): observations from the
  inception review about design not yet done. Read an entry when you work on
  the topic it concerns; the grouping follows an older five-step model.

The [inception dossier](../context/inception-dossier.md#10-two-independent-development-tracks)
gave an earlier provisional sequence for successor development. It is kept as
a historical record; the [roadmap](./roadmap.md) follows the Architect's later
direction and says how the two relate.
