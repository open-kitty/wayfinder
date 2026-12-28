---
title: "Operation Front Door: orientation research and a candidate Receptionist"
description: "Research on how agents entering the ecosystem orient themselves, a candidate Receptionist skill design, and the SDD framework as predecessor. No architecture changed."
doc_status: active
updated: 2026-12-17T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, harness, orientation, front-door]
related:
  - context/architect-disposition-2026-12-16-native-kitty
  - handbook/delegating-to-specialists
---

# 2026-12-17 — Operation Front Door: orientation research and a candidate Receptionist

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page added is a draft, and no architecture page, ADR or
> decision was changed. The work was commissioned by the Cloud Kitty Root
> Dispatcher on behalf of [the Architect], who keeps architectural and
> editorial authority over Front Door with [the Architect's delegate].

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
  chronology, and puts nine decisions to [the Architect] and [the
  Architect's delegate]. It also records their second amendment, on
  recovering existing toolguides, and an inventory showing that no toolguide
  yet covers acquiring or installing an ecosystem instrument.

## Handbook

- **[Delegating to specialists](../handbook/delegating-to-specialists.md)**
  gains a further Candidate habit for dispatchers: commission the
  undertaking, not the operating manual. It points to the commissioning
  disposition [the Architect] and [the Architect's delegate] gave on
  17 December 2026, kept with the research.

## Architecture

Unchanged. The research reads the Receptionist against the Native Kitty
disposition (D1 to D4) and ADR-0007, and asks the Architect whether
orientation on entering work, and the distinction between entering and
resuming, belong in the reference.

## Landing

- Designations replaced as on earlier records: "Captain" reads
  "[the Architect]", "K4::Navigator" "[the Architect's delegate]", and
  "the Custodian Lab" "the lab of [the Architect's delegate]". File
  names, paths and tags keep `custodian-lab`.
- The evidence pages keep the relayed texts verbatim, with their
  designations.

## Review at landing

A review squad from the landing session (procedure
adversarial-squad-deployment; reviewer-renata, with architect-alphonso as
the opposed lens) read the change on 18 December 2026. It approves
nothing.

Folded in:

- Replaced the designations in Wayfinder's own prose, as above.
- Reworded the handbook's note on the new habit: the agreement of
  17 December is design direction, not an approval recorded under
  ADR-0001, so the habit remains Candidate.
- Marked the research overview's statement of authority over Front Door
  as relayed from the commission, and noted that whether approval can be
  delegated is open under ADR-0001 (D-12).
- Said that the handbook gains a further Candidate habit rather than a
  fourth: it is placed third of four.

Questions for the Architect:

- Is the disposition of 17 December agreeing the commissioning habit the
  Architect's own agreement (the relay names the Captain), and should it
  become an approval?
- Is the handbook the right home for a commissioning practice, or does it
  belong with the Charter and Open Packs procedures? The handbook hub says
  it adds no procedure.
- Should the replacement of 14 December reach into the verbatim evidence
  pages?
- The links to the external SDD repository in the Front Door handover
  evidence use `blob/main` rather than commit URLs. Should they be pinned?
