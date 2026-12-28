---
title: "Native distribution: the operator's direction recorded, and ADR-0010 accepted"
description: "A source record of the operator's native-distribution direction of 18 December 2026, and ADR-0010, accepted by the Architect at landing."
doc_status: active
updated: 2026-12-19T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [decisions, distribution, native-build, jvm, charter, events, core]
related:
  - context/architect-direction-2026-12-18-native-distribution
  - adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional
---

# 2026-12-19 — Native distribution: the operator's direction recorded, and ADR-0010 accepted

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing itself. ADR-0010 is accepted by the Architect, as its Status
> records; every other page touched is a draft.

## Source record added

- **[Native distribution of the Java services: direction of 18 December 2026](../context/architect-direction-2026-12-18-native-distribution.md)**:
  the operator's words, with approximate times. A native macOS executable
  is not a release requirement for Charter or Events once the JVM journey
  is qualified; for Charter, native is retired on all platforms, with no
  jlink, AOT cache or bundled runtime in its place; NFR-001 is to be
  revisited; and the ecosystem-level statement belongs in Wayfinder first.
  Indexed in the [founding sources](../context/founding-sources.md) and the
  [context hub](../context/README.md).

## Decision record accepted

- **[ADR-0010: A qualified JVM journey on every supported OS; native distribution optional](../adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md)**,
  Accepted. Each Java service offers a qualified JVM journey on every
  supported OS; native compilation is optional and the owning component
  decides it; no alternative packaging machinery. Drafted as Proposed; the
  Architect accepted it on 19 December 2026 in the session landing pull
  request 86, in these words: "accept it. this reply counts as
  ratification". The record puts five open questions to the Architect.

## Repository

- The Op evidence record under `.kittify/evidence/` that this change
  first carried was removed at landing, on the Operator's instruction of
  19 December 2026. The ignore rule lands with pull request 80.

## Review at landing

A review squad from the landing session read the change on 19 December
2026 (procedure `adversarial-squad-deployment`, with `architect-alphonso`
as the opposed lens). The operator confirmed in that session that
section 9 of the source record was typed by them directly into the
recording session at about 11:05, not relayed. The lander folded in:

- a dated correction note in the source record, saying so;
- ADR-0010's Status, which now says the operator answered directly;
- the two ADR-0090 quotations in ADR-0010, re-attributed to the operator
  on Charter's ADR-0090 (source record, section 8), since ADR-0090 itself
  was not read;
- a statement about Core in ADR-0010's Context, reworded to agree with
  the observation at `09c76ee`;
- ADR-0010's References, which now list the Core ADR it cites
  (2026-10-22-1, revision not pinned);
- "Rejected" made "Not proposed" for an alternative the operator's answer
  set aside;
- gendered pronouns in the source record replaced;
- the founding-sources row, which now says where each text was given;
- links to the native-distribution research, pointed at its page on
  `main`;
- the research hub's False Dawn row, which no longer names the lab
  "Custodian Lab".

Question for the Architect:

- The source record names the speaker "[the Architect]" in the relays
  while labelling them the operator. Which capacity applied to these
  directions?
