---
title: "Keystone: the reference reconciled with D1 to D9 and Q1 to Q8"
description: "The consolidated Keystone handover and the Architect's answers recorded; the reference pages, glossary, roadmap, worklist and decision records reconciled with them."
doc_status: active
updated: 2026-12-21T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [keystone, clockwork, charter, core, packs, execution, contracts, reconciliation]
related:
  - context/architect-handover-2026-12-21-keystone-consolidated
  - context/architect-answers-2026-12-21-keystone-reconciliation
  - architecture
---

# 2026-12-21 — Keystone: the reference reconciled

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft; no decision record changed
> status.

Under Spec Kitty Op `01MABKV5KSV0HN5CQ20FEBENE7` (architect-alphonso),
after a squad of five lenses (architectural, twice; terminology; Charter
evidence; opposed). The aim, in the handover's words: that "the documents
expressing our current architecture agree, are navigable, and support real
engineering decisions".

## Added

- **Two source records**, with rows in the [context index](../context/README.md)
  and [founding sources](../context/founding-sources.md):
  - [the consolidated Keystone × Clockwork handover of 21 December](../context/architect-handover-2026-12-21-keystone-consolidated.md),
    D1 to D9 and Q1 to Q8, confirmed first-hand as the Architect's
    direction; its text reproduces the upload's SHA-256;
  - [the Architect's eight answers of 21 December](../context/architect-answers-2026-12-21-keystone-reconciliation.md):
    explicit overrides only; pointer notes on four more decision records;
    Charter #826 a target, not a release condition; the executor judges
    only a definition's completion conditions; and, on the review's
    residual questions, two settling overrides decided by ruling A
    applied recursively, Keystone ruling Q5 bounding E7-D4, the 4.0
    line's own track and "capability before integration" superseded,
    and notice of an upstream revision Charter's to decide.
- **Three consolidated homes**, in existing pages:
  - [who owns what in the ecosystem](../architecture/logical-architecture.md#who-owns-what-in-the-ecosystem),
    and, rewritten, [contracts and the direction of adaptation](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation)
    (D1, ruling Q5, the D7 table, D4 and ruling Q7);
  - [composing packs](../architecture/domain/knowledge-establishment-and-guidance.md#composing-packs)
    (D3, D5, Keystone rulings Q1 to Q4 and Q8, rulings A to C, answers
    1, 5 and 8);
  - [definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution)
    (D8, answer 4), with the Clockwork pins as incumbent evidence on
    [observed implementation](../architecture/observed-implementation.md).
- **A paragraph** on the [decision records](../adr/README.md) index:
  accepted records are reached by dated pointer notes, and the current
  direction is stated on the architecture overview.
- **The Keystone research, section 27**: where its questions now stand.

## Changed

- **Decision records**, by dated pointer notes only; no decision text
  changed: ADR-0004 and ADR-0006 (D1, on ruling Q6); ADR-0005 (D8),
  ADR-0007 (D7, D8, D1, D9) and the Proposed ADR-0008 and ADR-0011, on the
  Architect's answer 2.
- **The architecture overview's direction in brief**, the Charter domain
  (packs are not tiers; activation and consultation; ruling Q4; D1), contextual
  governance, guarantees, guidance collaborations, undertakings and
  coordination, work packages and execution, candidate realisations
  (Keystone ruling Q5 bounds E7-D4's "justified temporary transition
  mechanisms", **Decided** by [answer 6](../context/architect-answers-2026-12-21-keystone-reconciliation.md#6-keystone-ruling-q5-bounds-e7-d4)),
  invariants and the domain hub's Mechanisms row. Guarantees and guidance
  collaborations also carry answers 5 and 8.
- **The [glossary](../context/glossary.md)**: executable definition,
  override and enhancement, authored integrity, required presence, the
  three version facts, governance provider, incumbent and interim,
  dependency specificity, temporary adaptation, communicative purpose,
  and how "[the Architect's delegate]" renders "K4"; a table of
  identifiers that repeat across registers.
- **The [roadmap](../plans/roadmap.md)**: section 1 read with D1,
  ruling Q5 (bounding E7-D4, answer 6) and D9, with "capability before
  integration" and the Legacy release's separate track marked
  superseded, their text kept (answer 7);
  section 8 widened to undertaking execution, after Saving Grace and
  not a 4.0.0 gate, with its R-1 register named.
- **The [worklist](../plans/open-decisions.md)**: Keystone rulings Q5 to
  Q8 no longer open; ADR-0007's D-3a and the governance-transfer
  research's R-1 answered in substance; Keystone D5, D6 and D9 noted
  where they bear; D8's qualification of the "dedicated operational
  module" preference dated on the legality entry; two settling
  overrides (answer 5) and the notice of an upstream revision (Charter's,
  answer 8) no longer open; the 4.0 line's own track decided as
  superseded (answer 7), its entry kept in place with a row under
  "Settled earlier"; and KD10 to KD13, Keystone's earlier register,
  checked against the rulings.
- **The [strategic direction](../plans/strategic-direction.md)**: "The
  4.0 line keeps its own track" marked superseded by ADR-0007, section 4,
  and the answers of 19 December, A2, with a dated note; text kept
  (answer 7).

## Still open

Proving the upstream release (Charter #773); deactivating an extendable
artefact (Charter's); whether dependency order also decides preset
precedence; research Q10 in part, Q11, Q14, Q15 and Q17 with KD11;
and, of Keystone's earlier register, which the handover calls D10–D13:
KD10 (release archives and version identity, partly informed), KD11
(stale and Proposed records), KD12 across contexts (settled in substance
for packs) and KD13 (an incomplete or unreadable offering, partly
informed). Who notifies an upstream revision, and how, is not open in
Wayfinder: it is Charter's to decide (answer 8).

## Review at landing

Two reviews at landing: an opposed review of authority and fidelity
(architect-alphonso) and a consistency review (curator-carla). Both found
the ADR and approval boundaries held: no decision text or status changed,
nothing marked accepted or active (LAND-WITH-REMEDIATION). Text-only
fixes:
- the roadmap's R-1 heading of 14 December was marked superseded "for
  Core" on the strength of answer 7, which names two other sentences. The
  Architect ruled it superseded in the landing session; the ruling is
  recorded as section 9 of the [answers record](../context/architect-answers-2026-12-21-keystone-reconciliation.md#9-the-r-1-heading-of-14-december-is-superseded),
  and the "for Core" narrowing of "capability before integration" is
  dropped, as answer 7 is unqualified;
- readings presented as decisions are labelled as Wayfinder's: D7 on
  D-3a (whose key-ownership half D7 defers), the event record's
  authority under D8, and how D3 changes contextual governance;
- the roadmap's Sequencing row marks its earlier "with Operation Saving
  Grace" as qualified by D8;
- ADR-0007's pointer note keeps to section 1, as answer 2 authorises;
- the ADR index states the rule once: an Accepted record's decision text
  and status are never edited, and dated pointer notes under Status are
  added only on the Architect's authorisation (confirmed by the Architect
  in the landing session); the overview "summarises" the direction;
- dated pointers where text was left stale: Keystone ruling Q4 on
  "governance is live" (strategic direction, Charter integration
  dependencies, collaboration catalogue), answer 7 on "capability before
  integration" (candidate realisations) and the 4.0 line's own track
  (methodology), answer 6 on E-D4 (open decisions), and A2 on the
  release-planning assumption;
- the context index row covers all nine answers.

In the landing session the Operator confirmed the consolidated handover
and the answers record as his, as Architect.
