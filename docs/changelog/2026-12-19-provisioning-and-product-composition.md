---
title: "Provisioning and product composition: dispositions recorded, reference reconciled, ADR-0011 proposed"
description: "The disposition of 19 December 2026 recorded, and living pages reconciled: four responsibilities, five distinctions, foundation-pack provisioning, questions."
doc_status: active
updated: 2026-12-19T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [source-record, provisioning, product-composition, distribution, reconciliation]
related:
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition
  - architecture/logical-architecture
  - architecture/candidate-realisations
  - plans/open-decisions
  - context/glossary
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
  - context/architect-ruling-2026-12-18-installer-placement
  - adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary
---

# 2026-12-19 — Provisioning and product composition: the disposition recorded and the reference reconciled

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing, accepts no decision record and marks no page active.

## Source record added

- **[Architectural disposition: provisioning and product composition](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md)**,
  19 December 2026, relayed by the Custodian Lab dispatcher; the text byte
  for byte as relayed, with its SHA-256 on the page. A Charter installer
  ruling of 18 December, relayed in the same brief, is quoted apart.
  Entered in the Context hub, the source records and the sidebar.

## The reference reconciled (section 3 of the disposition)

- **[Logical architecture](../architecture/logical-architecture.md#composition-provisioning-operation-and-consumption)**:
  a new section with the four responsibilities (product composition,
  provisioning, service operation, capability consumption) and the five
  distinctions the disposition asks for; the two wordings of product
  composition (16 and 19 December) recorded side by side, not reconciled.
- **[Candidate realisations](../architecture/candidate-realisations.md#the-intended-product-composition)**:
  a "Since 19 December" note to the product composition of 14 December:
  the aggregator is the spec-kitty repository's product-level role;
  Charter's own installation provisions the foundation pack by default;
  the composed product uses that arrangement. The "Delivering guidance"
  row no longer reads as placing composition in Core.
- **[Open decisions](../plans/open-decisions.md#provisioning-the-foundation-pack-and-product-composition)**:
  the placement of the default foundation-pack registration moved to
  decided; what remains is put to the Architect. A note on
  [who starts the Charter service](../plans/open-decisions.md#who-starts-the-charter-service);
  the Q6 row read with the disposition.
- **[Roadmap](../plans/roadmap.md)**, roles in the whole;
  **[Charter domain](../architecture/domain/charter-domain.md#from-intellectual-material-to-practice)**,
  who registers; **[Charter integration dependencies](../plans/charter-integration-dependencies.md)**,
  whose default; **[evolutionary assessment](../handbook/evolutionary-assessment.md)**,
  the aggregator's place: one sentence each.
- **[Glossary](../context/glossary.md)**: new entries for registration,
  provisioning, service operation, capability consumption, the Core CLI,
  the spec-kitty repository and the Spec Kitty product distribution;
  product composition takes the disposition's wording, the earlier one
  kept; the Core entry says what it is not; four words with more than one
  sense (aggregator, offering, provisioning, Spec Kitty).

## The Architect's answers folded in

- **[The Architect's answers](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md)**,
  the second disposition of 19 December 2026, relayed by the Custodian
  Lab dispatcher; byte for byte, its SHA-256 on the page.
- **[Installer placement: the ruling of 18 December 2026](../context/architect-ruling-2026-12-18-installer-placement.md)**,
  recovered as its own source record with its later qualifications (D10);
  the first disposition's page now points to it.
- **[ADR-0011](../adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md)**,
  Proposed: the durable record D9 asks for. It qualifies ADR-0007 and
  supersedes nothing.
- The pages above now state what the answers decide: Charter's standard
  journey acquires and registers the foundation pack (B5); composition may
  initiate registration, not exclusively (B5); configured first-start
  provisioning (B6); D3 refined, environment provisioning a form of
  provisioning (C7); 4.0.0 the Core CLI release, gated by Charter
  integration and not by Events (A1 to A3), also on the
  [roadmap](../plans/roadmap.md) and the release decision in
  [open decisions](../plans/open-decisions.md).

No accepted ADR and no dated source record was edited.
