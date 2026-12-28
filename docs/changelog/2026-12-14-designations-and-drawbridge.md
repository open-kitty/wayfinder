---
title: Adviser designations replaced; a positioning reference removed
description: "On the Architect's instruction, three informal designations are replaced by role phrases, and the reference to an unrecorded product positioning is removed."
doc_status: active
updated: 2026-12-14T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [editorial, designations, source-record]
related:
  - context/architect-rulings-2026-12-14-roadmap-and-integration
  - plans/roadmap
---

# 2026-12-14 — Adviser designations replaced; a positioning reference removed

On the Architect's instruction of 14 December 2026, given to the session
landing Wayfinder pull requests.

## Changed

- **Designations.** The informal designations "Captain", "Navigator" and
  "Custodian" are removed from every page. "Captain" becomes "the
  Architect", as it already was elsewhere. "Navigator" and "Custodian",
  which name advisers, become "[the Architect's delegate]", by the
  Architect's choice of a single role phrase for advisers. Where a record
  kept a designation in square brackets, the bracket now holds that
  phrase. Two places where this would read oddly are reworded: the note
  on names in the [direction on the Charter undertaking](../context/architect-direction-2026-12-05-charter-undertaking.md),
  and a handover between two advisers in the Evolutionary Bridge
  reconciliation.
- **A product positioning.** The rulings of 14 December asked that a
  product positioning be treated as established direction. It has no
  record in this repository. The sentence is left out of the
  [source record](../context/architect-rulings-2026-12-14-roadmap-and-integration.md),
  which says so, and the notes about it are removed from the
  [roadmap](../plans/roadmap.md) and the roadmap's changelog entry.

## Not changed

- "Custodian" as a domain role (the custodian of a place, of what a
  destination holds) is a different word and stays, on the collaboration
  catalogue and in the First Assembly research.
- In the rulings of 14 December, R-2 now reads "[The Architect's
  delegate] owns operational realisation and qualification. [The
  Architect's delegate] owns architectural reconciliation …": the two
  advisers it distinguished now carry the same phrase. That follows the
  Architect's choice; the ruling's split of ownership between two
  advisers is unchanged.

## Landing

- Rebased on `main` after Operation Pawl and Claw (#48) landed, and the same
  replacement applied to its pages: "Custodian lab" in prose now reads as
  the lab of [the Architect's delegate]. Tags and branch paths keep
  `custodian-lab`, as elsewhere. Its method line now says what review there
  was. These were meant as #48's landing folds and missed its merge.
- Review at landing: searched every page for the three designations and the
  positioning; ran the frontmatter and link checks on the whole `docs/` tree.
