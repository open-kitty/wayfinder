---
title: "Operation Clear Bearings: the open decisions reconciled"
description: "Questions raised since 16 December registered, deferred questions given their conditions, decided entries moved out of the open sections, broken pointers fixed."
doc_status: active
updated: 2026-12-19T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [decisions, open-decisions, clear-bearings, reconciliation]
related:
  - plans/open-decisions
  - context/architect-commission-2026-12-19-clear-bearings
---

# 2026-12-19 — Operation Clear Bearings: the open decisions reconciled

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing and decides no question. Every page touched is a draft.

## Source record added

- **[Operation Clear Bearings: commission, as relayed](../context/architect-commission-2026-12-19-clear-bearings.md)**:
  the Operator's commission to restore the coherence and navigability of
  the reference. It commissions work and decides nothing.

## Plans

**[Open decisions](../plans/open-decisions.md):**

- **Added**, under *Raised by the records of 16 to 19 December 2026*:
  five entries (provisioning the foundation pack, and product
  composition; establishment by interview and synthesis; governance that
  is incomplete or cannot be read; whether work in flight keeps its
  definition; what a qualified JVM journey promises) and a short list
  saying where each of ADR-0007's undecided items and the
  governance-transfer questions R-1 to R-8 stands. D-3a is among the
  open ones.
- **Added**, under *Deferred until a stated condition*: the
  reconciliation questions, deferred until Core adopts Events 13.
- **Added**, as a fifth point under *Approval in Wayfinder beyond
  ADR-0001*: whether a confirmation given to the landing session meets
  ADR-0001 §2. The ruling ADR-0010 cites for it has no source record
  here; the Architect is asked for it.
- **Moved** to the decided section: the legality of a change of standing
  (its earlier text kept at a pinned revision), the senses of "skill",
  the commissioning practice, and a new entry on who starts the Charter
  service, with one question left for the Architect.
- **Retired** to their table rows: Front Door referrals 3 and 4, which
  lapsed on 19 December 2026; their text is kept at a pinned revision.
- **Narrowed**: ownership on the line between Core and Charter (by
  ADR-0007), who describes the Events contract, D-L (largely overtaken,
  for the Architect to confirm), Values and Creeds in *Left to solution
  design*. The COBOL scenario is marked as described. The question of
  work in flight keeping its recipe revision is merged into the new entry.
- **Noted** under *What the design does not yet answer*: coordination
  needs behind the relay burden, and who declares which releases of the
  pack format, Charter and Core work together.

**[Roadmap](../plans/roadmap.md)**, section 5: each row points to its
worklist entry. **Pointers to the earlier register's D-14** on the
roadmap, the strategic direction, the integration dependencies and the
worklist now reach the entry that holds the first non-software consumer.

## Corrected

- A link to a roadmap section that was renumbered on 14 December now
  points to its current section (the evolutionary assessment). Three
  others (two research pages and the integration dependencies) are left
  as they were: the only revision that holds their anchors is on research
  branches, not on `main`.
- **[ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)**,
  still Proposed: a note points to the reconciliation research direction
  of 18 December 2026. No decision text changed.
- **[Charter domain](../architecture/domain/charter-domain.md)** and the
  **[evolutionary assessment](../handbook/evolutionary-assessment.md)**:
  short notes say what has since been directed or answered.

## Review at landing

A review squad from the landing session (procedure
adversarial-squad-deployment; reviewer-renata, with architect-alphonso as
the opposed lens on authority) read the change on 19 December 2026. The
Operator confirmed in the landing session that the source record of the
commission reproduces it accurately. This section approves nothing.

Folded in:

- D-7, D-8, D-9, D-11, R-2, R-4 and R-7 are no longer listed as decided
  to be the components': they are proposed as the components', for the
  Architect to confirm, since ADR-0007 leaves them undecided and no record
  assigns them. D-5 stays Operation Saving Grace's, by ADR-0007.
- The product-composition words are cited to the dispatch of 14 December,
  which Q6 confirms; the re-authoring case is cited as confirmed at the
  landing of pull request 74.
- The note on ADR-0008 says the Architect's selection of "Source record
  plus ADRs" is carried out in part and the revision is pending.
- The question on the ruling that ADR-0010 cites names its two candidate
  sources. The Architect has since confirmed in the landing session that
  the ruling is theirs; its record follows separately.
- On the Architect's choice, links pinned to a roadmap revision that
  exists only on research branches were reverted.

