---
title: Operation First Assembly
description: "The first constructive solution design is written into the reference: two new pages, meanings changed where they live, two matters decided by the Architect, the rest Candidate."
doc_status: active
updated: 2026-12-12T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [first-assembly, solution-design, information-ownership, arrangement-statements]
related:
  - context/architect-disposition-2026-12-11-clear-deck
  - context/architect-answers-2026-12-12-first-assembly
  - architecture/domain/information-ownership
  - architecture/arrangement-statements
  - architecture/logical-architecture
  - plans/open-decisions
---

# 2026-12-12 — Operation First Assembly

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft, and what the design proposes is
> Candidate except the two matters the Architect decided.

The Architect's
[disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
sections 6 and 7, commissions Operation First Assembly: a coherent,
actionable solution architecture, established through representative
end-to-end collaborations. Four design lines and a synthesis produced one
design. Three of its referrals were put to the Architect and
[answered on 12 December 2026](../context/architect-answers-2026-12-12-first-assembly.md).
The design was then written into the reference. The debrief is in the
[undertaking record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md).

## What was added

- **One source record** under context, unchanged: the
  [Architect's answers to the First Assembly referral](../context/architect-answers-2026-12-12-first-assembly.md).
- **[Information ownership and worked collaborations](../architecture/domain/information-ownership.md)**:
  who is the authority for each operational fact; author, holder, keeper
  and witness told apart; three collaborations as sequence diagrams.
- **[Arrangement statements](../architecture/arrangement-statements.md)**:
  what an arrangement declares, the faults in scope, the existing Git
  arrangement as evidence, and existing guarantees by their purposes.
- **The undertaking record** under research: the debrief, the four design
  lines and the synthesis, kept as written.

## What was changed

- **Decided direction, from the answers.** Decided: the five rules on
  silence, takeover and exclusivity, and the three points on overwrite and
  undo (a supported operation includes its reconciliation and reports what
  it replaced; restoration after a failed landing is the Git arrangement's
  guarantee, where it keeps its force; withdrawing a published effect is a
  decision, not an automatic undo). Custody seated in work context is
  restated from the Clear Deck disposition, 2.3.
  [Work Packages, attempts and contributions](../architecture/domain/work-packages-and-execution.md),
  [placement, custody and recovery](../architecture/domain/placement-and-lifetimes.md)
  and [guarantees](../architecture/domain/guarantees.md) state these where
  they belong.
- **The [logical architecture](../architecture/logical-architecture.md)**
  states its ten candidate responsibilities as the design cut them, with
  what may be carried together and what must not be fused.
- **The [capability view](../architecture/domain/capabilities-and-realisations.md)**
  has sharpened rows and one more, UCap-28. The
  [collaboration catalogue](../architecture/domain/collaboration-catalogue.md)
  has eleven more exchanges under its ten interactions, and conditions and
  refusals on its contracts.
- **The four guarantees** are reworded, each with a breach test, and share
  one condition: half-done work is discoverable without depending only on
  its performer.
- **The [organisational domain](../architecture/domain/organisational-domain.md)
  and [contextual governance](../architecture/domain/contextual-governance.md)**
  carry the basis of an acceptance, the accountable party's defaults and
  the combination rules the design used, as Candidates.
- **[Candidate realisations](../architecture/candidate-realisations.md)**
  sets out three structural choices with their alternatives.
- **[Open decisions](../plans/open-decisions.md)** records the two decided
  matters, keeps custody and the operational record open with both
  readings, and carries the remaining referrals with their alternatives.
- **The [glossary](../context/glossary.md)** defines the terms the design
  introduces.
- Indexes, hubs and the site navigation list the new pages.

## What was not changed

- Nothing in any other repository. No implementation, remediation or
  release change, and no cutover is proposed. Existing mechanisms keep
  their operational authority.
- No decision record. No page is marked active.
- The design's reading of existing capabilities (retain, adapt, compose,
  introduce) stays in the undertaking record, as advice for the roadmap
  undertaking.

## Standing

Two matters are Decided by the Architect's answers (the five rules on
silence, takeover and exclusivity, and the three points on overwrite and
undo); everything else the
design proposes is Candidate, each consequential proposal with its
alternative. A statement marked Decided on a page rests on the writer's
reading of the source record it links. The design lines, the synthesis and
the pages were written by agent sessions started from one coordinating
session; they are not independent of one another. Nothing was executed.
What review was done is stated in the
[undertaking record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md#review).

## Landing

- History regrouped from eighteen commits, many of them work in progress,
  into six; the tree was byte-identical to the branch before the landing
  fixes.
- Reviewed at landing by three reviewer subagents of the landing session,
  each with a fresh brief and one lens: decision marks, coherence and
  buildability, and publish safety with the site build. They share a model
  and a session and are not independent of each other or of the writers'
  coordinating session.
- Corrections to decision marks: a Candidate condition had narrowed the
  Decided duty to report what an overwrite replaced, and now limits the
  arrangement instead; the custody question now says, as the Architect's
  answer does, that the three-way split is the working Candidate with the
  alternative beside it; Decided marks no longer reach onto referrals or
  restate the five rules in part; the answers record credits the curator
  for its own text.
- Coherence fixes, all Candidate: decision and disposition holders are
  named as actors outside the ten responsibilities; four exchanges are added
  (X-69 to X-72) so every message in the three collaborations has a
  contract, and mismatched ids are corrected; the second collaboration's
  ending runs cleanly; five worklist items dropped during writing are
  restored; eight terms are added to the glossary; where the reference
  departs from the synthesis on reconciled results is recorded.
- The site was built and checked locally; diagrams render as SVG. Not
  checked: how the diagrams look in a browser, and the research lines in
  depth.
- Diagram steps that have no exchange yet are named under the worked
  collaborations, and two addressees are aligned with the diagrams.
- The README now links to the published site.
