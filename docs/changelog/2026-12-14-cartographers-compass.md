---
title: "Operation Cartographer's Compass"
description: "The conceptual agreements of 2026-12-14 recorded and reconciled: Principle, Creed and Charter, Charter's boundary, authority, decision moments, coordination."
doc_status: active
updated: 2026-12-14T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [principle, creed, charter, authority, coordination, source-record, diagrams]
related:
  - context/architect-direction-2026-12-14-cartographers-compass
  - architecture/domain/knowledge-establishment-and-guidance
  - architecture/domain/charter-domain
  - architecture/domain/organisational-domain
  - architecture/domain/strategic-coordination
  - architecture/domain/decisions-and-operational-history
  - architecture/domain
  - plans/open-decisions
  - context/glossary
---

# 2026-12-14 — Operation Cartographer's Compass

## Added

- Two source records. [The commission of 14 December 2026](../context/architect-direction-2026-12-14-cartographers-compass.md)
  with its three supplements, and the
  [closeout decisions of the same day](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md),
  approved by the Architect.
- Referrals on the
  [worklist](../plans/open-decisions.md#referred-on-14-december-2026),
  in order of consequence, with the review of responsibility leakage
  into Charter classified as the second supplement asks.
- Nine diagrams, beside the text they illustrate:
  [from intellectual material to practice](../architecture/domain/charter-domain.md#from-intellectual-material-to-practice);
  [intellectual concept relationships](../architecture/domain/knowledge-establishment-and-guidance.md#kinds-of-knowledge);
  [Creed and Charter](../architecture/domain/knowledge-establishment-and-guidance.md#creed-and-charter);
  [the establishment interview](../architecture/domain/guidance-collaborations.md#with-an-interview);
  [discovery and judgement](../architecture/domain/knowledge-establishment-and-guidance.md#from-finding-to-being-bound);
  [competence and delegated discretion](../architecture/domain/knowledge-establishment-and-guidance.md#prescription-and-discretion);
  [contextual governance resolution](../architecture/domain/charter-domain.md#what-charter-answers-for-and-what-it-does-not);
  [a decision moment during a Mission](../architecture/domain/decisions-and-operational-history.md#a-decision-moment-during-a-mission);
  and [seven concerns, correlated](../architecture/domain/README.md#seven-concerns-correlated).

## Changed

- **What a Charter is** (**Decided**). "A Charter is an established way
  of working pertaining to a particular organisational or operational
  context, made available as governance and guidance to actors
  undertaking work within that context." It supersedes the definition
  of 8 December. Available, selected, established, in force and
  applicable are five conceptual distinctions, not lifecycle states.
  Provision is not establishment; resolution is not verification of its
  inputs; governance is never silently truncated
  ([Charter domain](../architecture/domain/charter-domain.md)).
- **Superseded direction.** R-3 of the rulings of 14 December, the
  offering-read-first increment, is superseded: the first increment is
  establishing project governance in Charter, consulting it and
  delivering the guidance to operational consumers. R-2 is qualified:
  commissioning preparation is not adopting Charter as a product
  dependency. The decisions, what each supersedes and the undertakings
  affected are in one table on the
  [worklist](../plans/open-decisions.md#what-the-rulings-of-14-december-leave-open).
- **Principle** is a first-class intellectual concept, and the
  proposition is distinguished from adherence to it. **Axiom** is not a
  separate Charter concept; foundational assumptions are expressed
  through intellectual material. **Creed and Charter** are told apart.
- **Charter's responsibility boundary** is stated from both sides:
  [what Charter answers for, and what it does not](../architecture/domain/charter-domain.md#what-charter-answers-for-and-what-it-does-not).
  The domain is no longer summarised as "proportionate enforcement".
- **Higher-level coordination** is recognised as an additional concern
  on the
  [domain hub](../architecture/domain/README.md#higher-level-coordination-an-additional-concern),
  not within strategic coordination.
- **Events** names a responsibility, recording what occurred, apart
  from the component that realises it.
- **The domain hub** states what each of seven concerns answers for and
  does not, and indexes ten distinctions across the domains.
- **Organisational domain.** A
  [prospective capability](../architecture/domain/organisational-domain.md#a-prospective-capability)
  is recognised; the domain still requires no dedicated service.
- **Decisions.** A decision moment during a Mission is set beside the
  Chain of Accountability, the Airlock Problem and the existing Events
  decision-point contract as read.
- Scoring: compulsory scoring and centralised judgement are rejected as
  prerequisites; optional consumer-side decision support is legitimate.

## Not changed

- No page is marked active and no ADR is added or accepted.
- Nothing is commissioned: no organisational service, no portfolio
  system, no further integration stage. Events integration stays
  deferred.
- The Architect's Sense-making meta model, the structural view of the
  domains and the ten logical responsibilities are as they were.
- The roadmap is not touched here; it is reconciled with the same
  decisions separately. The
  [strategic direction](../plans/strategic-direction.md#conditions-for-the-first-automated-integration)
  and the
  [integration dependencies](../plans/charter-integration-dependencies.md#6-reconciled-with-the-roadmap-of-14-december)
  are brought to them.

## Landing

- Rebased on `main` after Operation Parallax (#52).
- The Architect confirmed the commission with its supplements, and the
  closeout decisions, in a
  [comment on pull request 53](https://github.com/open-kitty/wayfinder/pull/53#issuecomment-7712297248).
  Both source records cite it, so the passages marked Decided on them now
  rest on the Architect's own confirmation, not only on a relayed approval.
- After landing: statements that the pages still hedged as relayed or
  as carrying no mark of standing are marked Decided, as the
  confirmation allows. Scenarios stay illustrative and candidates stay
  candidates.
- The glossary entry *Adoption* had no source. It is now Candidate and
  quotes the design transfer of 12 December for its middle clause.
- Review at landing: quotes in Decided passages checked against
  `docs/context`; designations, the positioning, session references,
  stamps, pronouns and description lengths checked; frontmatter and link
  checks pass on all of `docs/`.
