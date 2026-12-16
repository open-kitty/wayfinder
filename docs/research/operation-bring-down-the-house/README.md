---
okf_version: "0.2"
title: Operation Bring Down the House, December 2026
description: "Which of Core's internal governance machinery can go, what Core keeps, and how it would consume Charter without depending on it, 16 December 2026. A removal experiment and a proposed arrangement. Evidence and advice."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Context
kind: Hub
tags: [research, core, charter, open-packs, integration, removal, harness, bring-down-the-house]
related:
  - research
  - research/operation-bring-down-the-house/findings
  - research/operation-bring-down-the-house/commission
  - research/unencumbered-kitty
  - research/operation-bike-shed-2026-12
  - research/operation-native-kitty-2026-12
  - plans/roadmap
  - plans/charter-integration-dependencies
---

# Operation Bring Down the House, December 2026

*Research evidence, 16 December 2026. Evidence and advice, not architecture
and not a decision. One laboratory session; two sub-readers it started are
not independent of it. Nothing was pushed to Core, Charter or Open Packs.*

**Question.** Core's internal governance and guidance machinery is to be
removed and replaced by proportionate consumption of Charter, with Core
remaining useful without Charter. What does Core keep, what goes, what
breaks on the way, and in what order should it be done?

**Short answer.**

- With the machinery deleted in a local copy (94,208 lines of `src/`, 17.9%
  of Core's Python) and **no Charter service**, a Mission still runs from
  `init` to a consolidated change, on two topologies: 16 of 19 journey
  steps, against 19 on unmodified Core. The three failures are the removed
  surfaces themselves.
- What has to stay is process definition and Core's own distribution
  assets: 26 modules (about 7,500 lines) and 153 files, stored today inside
  the governance package. Moved out, they stand alone.
- Core's remaining responsibility is one question to a governance provider,
  with three states: none configured, answered, and named but unanswering.
  First Contact's adapter (Core PR #8257) is the right material for it,
  with four departures.
- Most of the demolition does not wait for the decision to adopt Charter.

## Pages

| Page | Holds |
|---|---|
| [Findings](./findings.md) | The seven deliverables: target arrangement and journeys, inventory, experiments with counterexamples, guarantees and verification, transition, sequence, decisions |
| [The commission as given](./commission.md) | The commission, verbatim, with the dispatcher's working rules |
| [`probes/`](./probes/lifecycle-results.md) | The journey results, the instrument, the answer table, the journey script, the closure and import scans, and the two patches |

## How it relates to earlier operations

| Operation | Taken as given | Added or revised here |
|---|---|---|
| [Unencumbered Kitty](../unencumbered-kitty/README.md) | Wholesale deletion breaks import and the main journey; test fallout at rc9; Charter answers action context, prompts, mission types as data | The journey passes **without** Charter once the process-definition slice is moved. Its "67% to 86% dragged back" holds for keeping modules in place, not for moving them |
| [Bike Shed](../operation-bike-shed-2026-12/README.md) | The service is consumable directly; "do not build the compatibility seam first"; the step prompt is a Core command page | The latter is evidence for keeping mission definitions in Core |
| [Native Kitty](../operation-native-kitty-2026-12/README.md) | Delivery mechanism is broad and maintained; D1 to D4 | Byte-level check: 183 installed files are unaffected by the removal; the projected agent profiles are the one native delivery lost |
| Open Door (Charter ADR-0088) | Charter is consulted without a Mission | The consultation context, not the action context, is the read Core should use |
| First Contact (Core PR #8257) | Adapter, journey, rendering; live counts of 56 to 88 artefacts per action | Reuse, with four departures (findings, section 1.3) |
| [Parallax](../operation-parallax-2026-12/README.md) and the closeout of 14 December | No facade for a nominal seam; one provider per project; adoption is a later decision | A tracked pointer file gives "one provider per project" a concrete form |

## Limits

No Charter service was run. Core's test suite was not run on the cut tree.
One work package, a fresh project, two harnesses, Linux. No existing
governed project was migrated. The findings page states each limit where it
bears.
