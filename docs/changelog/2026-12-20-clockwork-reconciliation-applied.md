---
title: "Clockwork reconciliation applied: terminology, delegation, presentation and external systems"
description: "The accepted Clockwork amendments applied to the reference: the glossary's Operation and R-1 registers (Q5), then Q2 to Q4 where they fit the existing direction."
doc_status: active
updated: 2026-12-20T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [clockwork, terminology, glossary, plans]
related:
  - context/architect-answer-2026-12-20-clockwork-q5
  - context/architect-rulings-2026-12-20-outstanding-decisions
  - context/glossary
  - plans/roadmap
  - plans/open-decisions
---

# 2026-12-20 — Clockwork reconciliation applied

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing and decides no question.

The proposals are those of the
[Clockwork reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clockwork-reference-reconciliation-2026-12.md).
The Operator assigned their application on 20 December 2026, as the
Custodian Lab dispatcher relayed it.

## Q5, terminology

Accepted by the Architect as corrected
([answer on Clockwork Q5](../context/architect-answer-2026-12-20-clockwork-q5.md)).

- **[Glossary](../context/glossary.md)**: the entry "Operation" now says
  that it is a name given to a body of work, in this repository or
  elsewhere in the ecosystem, and is not the term *Undertaking*. It does
  not say whose Operation Saving Grace is. Its research link names
  `open-kitty/wayfinder`.
- **[Roadmap](../plans/roadmap.md)**: one bare R-1 names its register
  (14 December), and the note after the table of rulings points to the
  governance-transfer research's R-1 to R-8.
- **[Open decisions](../plans/open-decisions.md)**: four references to
  the governance-transfer research's R-1 name that register, two of them
  in the entry on pack-supplied executable code.

Bare R-1s whose surrounding text already names the register are left as
they are, as the proposal's table says.

## Q2 to Q4

Accepted in principle by the Architect, "subject to the proposed wording
preserving the existing architectural direction"
([rulings of 20 December 2026](../context/architect-rulings-2026-12-20-outstanding-decisions.md)).
Each proposal was checked against the existing direction before it was
applied. No conflict was found, so each is applied as proposed. Each stays
*Candidate*, and cites the rulings and the Operator's relayed answer.

- **Q2, delegated fulfilment**:
  [Work Packages, attempts and contributions](../architecture/domain/work-packages-and-execution.md),
  [operational coordination](../architecture/domain/operational-coordination.md)
  (two places), [INV-08](../architecture/invariants.md) and the
  [worklist](../plans/open-decisions.md#left-to-solution-design). Delegation
  does not by itself establish an Undertaking. Recursion by child Mission
  stays possible.
- **Q3, presentation contracts**:
  [logical architecture](../architecture/logical-architecture.md#an-interface-built-on-the-record-and-charter)
  and the
  [collaboration catalogue](../architecture/domain/collaboration-catalogue.md),
  section 7. The technical contract stays with its publishing component
  (ADR-0006), and no status authority is added.
- **Q4, external systems**: the
  [domain hub](../architecture/domain/README.md#domains-are-not-components),
  with the ruling that "No officially supported integration is
  established", and [QA-04](../architecture/quality-attributes.md).
