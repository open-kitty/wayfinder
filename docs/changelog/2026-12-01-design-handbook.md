---
title: Design handbook and discussion agenda
description: A design handbook on how the intended architecture is developed, a discussion agenda drawn from research questions, and the Operation Rosetta research evidence.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [design-handbook, discussion-agenda, operation-rosetta]
related:
  - handbook
  - handbook/distinctions
  - plans/discussion-agenda
  - context/architect-brief-2026-12-01-design-handbook
---

# 2026-12-01 — Design handbook and discussion agenda

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every new page is `draft`. No accepted ADR is changed. No question
> is resolved and no semantics are decided.

Prepared from the Architect's
[brief of 2026-12-01](../context/architect-brief-2026-12-01-design-handbook.md),
which is committed verbatim as a source record.

## Added

- **Design handbook.** A new section, [Design handbook](../handbook/README.md), with
  four pages: [design from the problem](../handbook/design-from-the-problem.md),
  [reasoning and evidence](../handbook/reasoning-and-evidence.md),
  [distinctions to preserve](../handbook/distinctions.md) and
  [design sessions](../handbook/design-sessions.md). It explains how the
  Architect and an adviser develop the intended architecture. It adds no gate.
- **Eight distinctions and a conceptual diagram**, reproduced unchanged from
  the brief, as design guidance. Their detailed semantics remain subject to
  design.
- **Discussion agenda.** [Eight design conversations](../plans/discussion-agenda.md)
  carrying nineteen open questions, drawn from the 50 questions the research
  exercise Operation Rosetta raised. An aid for conversation, not a
  questionnaire.
- **Research evidence.** A new section, [Research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md),
  kept apart from guidance. It holds the Operation Rosetta records: the
  synthesis, the nine reports, the assignment, the verification report, the
  inspected revisions, the researchers' common brief, the verification
  findings as applied, a classification of the 50 questions and the probe
  files. The Architect directed on 2026-12-01 that this evidence live in this
  repository under `docs/research`
  ([direction](../context/architect-direction-2026-12-01-research-placement.md)).
  On the Architect's decision of 2026-12-01 the section is kept in the
  repository and not published on the documentation site; site pages link to
  it on GitHub. Each record carries a warning that it is
  historical evidence and not guidance. The records are kept as written.

## Changed

- The knowledge base index, the handbook index and the repository README
  distinguish how we design, what we have designed, what we have decided and
  what we have observed.
- The [design session companion](../plans/design-sessions.md) gained two
  sentences and the [architectural elaboration](../plans/architectural-elaboration.md)
  page one, pointing to the handbook. Their content is otherwise unchanged.
- The validation gates and the site build skip the probe files under
  `docs/research/operation-rosetta/probes`, and the contributing guide runs
  the local checks through `npm run validate`.

## Not done, on purpose

- The elaboration model, the principles and the question catalogue are
  referenced from the handbook, not copied or moved. Consolidating them into
  the handbook is proposed to the Architect, not carried out.
- The existing pointer page to the architecture recovery investigation stays
  in the Architecture section; moving it to Research evidence is proposed,
  not done.
