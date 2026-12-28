---
title: Architectural inception
description: Wayfinder's founding knowledge base, contribution conventions and repository governance; ADR-0001 accepted, the rest proposed.
doc_status: active
updated: 2026-11-29T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [inception]
related:
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0002-founding-logical-architecture
  - plans/open-decisions
---

# 2026-11-29 — Architectural inception

**Wayfinder has a knowledge base.** The first Doc Kitty tree describes the
founding logical architecture of Spec Kitty, its candidate quality attributes,
invariants and acceptance scenarios, and the decisions it needs next. Everything
in it is a proposal, except ADR-0001: pages are `draft`, and ADR-0002 is
*Proposed*.

## What changed

- **Founding baseline.** The
  [inception dossier](../context/inception-dossier.md) is transcribed as a source
  record. [Vision](../context/vision.md), [principles](../context/principles.md)
  and a [glossary](../context/glossary.md) set out purpose and terms.
- **Logical architecture.** Seven responsibilities and their
  [relationships](../architecture/logical-architecture.md), and the
  [coordination semantics](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md) of a generic,
  configuration-driven Mission Engine.
- **Candidate registers.** [Quality attributes](../architecture/quality-attributes.md)
  QA-01 to QA-13, [invariants](../architecture/invariants.md) INV-01 to INV-13 and
  [acceptance scenarios](../architecture/acceptance-scenarios.md) AS-01 to AS-09.
- **Evidence kept apart.** What the architecture-recovery investigation observed
  is on [observed implementation](../architecture/observed-implementation.md),
  including the provenance of its 41 unratified guarantees, which are not
  imported.
- **Decisions.** [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md),
  on the approval act and the Architect role, was **accepted** by the Architect on
  2026-11-29. [ADR-0002](../adr/0002-founding-logical-architecture.md) proposes ratifying the
  founding baseline. [Open decisions](../plans/open-decisions.md) lists D-01 to
  D-12 and the operator's answers to the inception questions.
- **Repository governance.** Issue forms, label manifest and apply script,
  CODEOWNERS for the Architect role, a docs validation workflow, and the
  `main_protected` ruleset recorded in
  [repository governance](../operations/repository-governance.md).
- **Licence.** Still MIT; the copyright holder is now Spec Kitty, Inc.
