---
okf_version: "0.2"
title: Operation Bring Down the House, December 2026
description: "Which of Core's governance machinery can go, what Core keeps, and how it consumes Charter without depending on it, 16 December 2026. Evidence and advice."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Context
kind: Hub
tags: [research, core, charter, open-packs, integration, removal, harness, bring-down-the-house]
related:
  - research
  - research/operation-bring-down-the-house/findings
  - research/operation-bring-down-the-house/commission
  - research/operation-bring-down-the-house/extension
  - adr/0007-core-executes-work-and-consumes-established-governance
  - research/unencumbered-kitty
  - research/operation-bike-shed-2026-12
  - research/operation-native-kitty-2026-12
  - plans/roadmap
  - plans/charter-integration-dependencies
---

# Operation Bring Down the House, December 2026

*Research evidence, 16 December 2026, closed the same day: the operator's
[closeout](../../context/architect-closeout-2026-12-16-bring-down-the-house.md)
records that [the Architect] and [the Architect's delegate] accept it as
"a valuable foundation for Operation Saving Grace". Evidence and advice,
not architecture and not a decision. One laboratory session; two sub-readers it started are
not independent of it. Nothing was pushed to Core, Charter or Open Packs.*

**Question.** Core's internal governance and guidance machinery is to be
removed and replaced by proportionate consumption of Charter, with Core
remaining useful without Charter. What does Core keep, what goes, what
breaks on the way, and in what order should it be done?

**Short answer, after the extension.**

- **Ungoverned:** with the machinery deleted (94,208 lines of `src/`) and
  no Charter service, a Mission runs from `init` to a consolidated change
  on two topologies: 16 of 19 journey steps, against 19 on unmodified
  Core. The three failures are the removed surfaces themselves.
- **Governed:** with First Contact's adapter (Core PR #8257) and about 100
  lines of integration, the same journey runs with Charter's answer in the
  prompts (159 applicable items for `implement`). No provider, provider
  answering and provider unavailable are three distinguishable outcomes.
  *On a source build of Charter.*
- **The latest Charter release cannot read current packs.** No release
  exists that Core could pin.
- **What the first pass kept as "Core's process definition" is mostly not
  Core's.** After the Architect's correction, about 15% of it reads as
  executor input, and about 62% as offering, acquisition, composition and
  establishment bound to a format Open Packs no longer authors.
- **The 50 missing agent-profile projections** are an unresolved delivery
  and establishment responsibility, not lost material.
- **Recommendation:** proceed on the evolving line as the direction for
  4.0.0; do not commit the release to it until three conditions hold
  ([extension, section 10](./extension.md#10-recommendation)).

## Pages

| Page | Holds |
|---|---|
| [Findings](./findings.md) | The removal experiment as first written: journeys, inventory, measurements, guarantees, transition, and the first sequence and decisions. Its D-1, first responsibility and sequence are replaced by the extension |
| [Extension](./extension.md) | The agreed direction (section 7) and the [correction history](./extension.md#10a-correction-history). The Charter-enabled experiment, agent profiles, the reassessment after the correction to D-1, the revised arrangement and sequence, transition and release implications, and the recommendation |
| [The commission as given](./commission.md) | The commission, verbatim, with the dispatcher's working rules |
| Source records | [The experimental extension](../../context/architect-direction-2026-12-16-bring-down-the-house-extension.md) and [the correction to D-1](../../context/architect-correction-2026-12-16-bring-down-the-house-d1.md) and [the research closeout](../../context/architect-closeout-2026-12-16-bring-down-the-house.md), verbatim |
| [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md) | The reconciliation of decision records with the direction of 16 December. Proposed with this research; revised for Operation Saving Grace and accepted by the Architect later the same day, as its Status records |
| [`probes/`](./probes/lifecycle-results.txt) | Journey results ([ungoverned](./probes/lifecycle-results.txt), [governed](./probes/lifecycle-results-governed.txt)), the instrument, the answer tables, the experimental provider module, the journey script, the scans and the patches |

## How it relates to earlier operations

| Operation | Taken as given | Added or revised here |
|---|---|---|
| [Unencumbered Kitty](../unencumbered-kitty/README.md) | Wholesale deletion breaks import and the main journey; test fallout at rc9; Charter answers action context, prompts, mission types as data | The journey passes **without** Charter once the process-definition slice is moved. Its "67% to 86% dragged back" holds for keeping modules in place, not for moving them |
| [Bike Shed](../operation-bike-shed-2026-12/README.md) | The service is consumable directly; "do not build the compatibility seam first"; the step prompt is a Core command page | Read by the first pass as evidence for keeping mission definitions in Core; the correction to D-1 rejects that reading (extension, section 5) |
| [Native Kitty](../operation-native-kitty-2026-12/README.md) | Delivery mechanism is broad and maintained; D1 to D4 | Byte-level check: 183 installed files are unaffected by the removal; the projected agent profiles are the one native delivery lost |
| Open Door (Charter ADR-0088) | Charter is consulted without a Mission | The consultation context, not the action context, is the read Core should use |
| First Contact (Core PR #8257) | Adapter, journey, rendering; live counts of 56 to 88 artefacts per action | Reuse, with four departures (findings, section 1.3) |
| [Parallax](../operation-parallax-2026-12/README.md) and the closeout of 14 December | No facade for a nominal seam; one provider per project; adoption is a later decision | A tracked pointer file gives "one provider per project" a concrete form |

## Limits

The governed results rest on a build of Charter `main`, not a release. No
harness or agent consumed what was delivered. Core still read its mission
definitions from its pinned pack in every run. Four test directories were
run, not the suite. One project, one work package, Linux. Each page states
its limits where they bear.
