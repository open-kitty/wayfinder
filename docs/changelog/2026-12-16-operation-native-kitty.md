---
title: "Operation Native Kitty: harness adaptation and section navigation"
description: "Harness adaptation elaborated and reconciled with the Architect's disposition D1 to D4, two source records added, the plans reconciled with three research records, and section titles on the site prepared to open their overviews."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Changelog
kind: Changelog
tags: [harness, architecture, plans, navigation, site, research]
related:
  - architecture/logical-architecture
  - architecture/domain/collaboration-catalogue
  - architecture/domain/capabilities-and-realisations
  - plans/open-decisions
  - plans/roadmap
  - plans/strategic-direction
  - operations/repository-governance
  - context/architect-direction-2026-12-16-operation-native-kitty
  - context/architect-disposition-2026-12-16-native-kitty
---

# 2026-12-16 — Operation Native Kitty: harness adaptation and section navigation

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft. What is added to the
> architecture is Candidate, except what the Architect's
> [disposition](../context/architect-disposition-2026-12-16-native-kitty.md) decided, which is marked **Decided**. The work was
> done under the Architect's [commission](../context/architect-direction-2026-12-16-operation-native-kitty.md).

## Research added

- **[Operation Native Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/README.md)**,
  kept with the research evidence and not published on the site. It reads
  the hypothesis that Spec Kitty's native harness adaptation atrophied
  while its governance machinery grew. The growth is supported. Atrophy is
  not, as worded: delivery into harnesses became broader and better kept,
  and what is delivered became less usable without the coordinating
  command line. It is a static reading with stated limits. The Architect
  accepted the findings, with their counterexamples and limits, and
  superseded the hypothesis by "diminished independent utility despite
  increasing integration breadth" ([disposition](../context/architect-disposition-2026-12-16-native-kitty.md)).

## Source records added

- **[Operation Native Kitty commission](../context/architect-direction-2026-12-16-operation-native-kitty.md)**, recorded on the
  Architect's ruling of 16 December that it may stand as a source record.
  The research keeps the dispatcher's notes and points to it.
- **[Architectural disposition of Operation Native Kitty](../context/architect-disposition-2026-12-16-native-kitty.md)**: D1 to
  D4, the research disposition and the landing authority.

## Architecture: refined, not added to

No architecture page was added. The following is **Candidate**, except
where it states the disposition's D1 to D4, which are **Decided**: an
operational skill may be intellectual material, a delivery asset or both
(D1); a native artefact may be a pointer, and what must not be fused is
unnecessary compulsory mediation (D2); harness adaptation, environment
provisioning and product composition are three logical responsibilities
with no boundary mandated (D3); delivery is proportionate with
authoritative access (D4).

- **[Logical architecture](../architecture/logical-architecture.md#harness-adaptation)**
  gains a section, *Harness adaptation*, the founding name of the
  responsibility *Delivering guidance to the performer*. It keeps seven
  things apart, says delivery is useful without a Mission, draws direct
  consultation and native delivery as two complementary routes, and says
  what a native form must keep: meaning, provenance, normative
  distinctions and a statement of what was left out. The responsibility's
  row, the table of things not to fuse, the separability checks and the
  flow diagram are adjusted to match.
- **[Collaboration view](../architecture/domain/collaboration-catalogue.md#2-asking-what-applies)**:
  two exchanges, X-81 (what a harness can take) and X-82 (guidance in a
  harness's native form).
- **[Capability view](../architecture/domain/capabilities-and-realisations.md#capabilities)**:
  UCap-29, delivering what applies and authored skills in a native form.
- Smaller changes to match:
  [collaborative execution](../architecture/domain/collaborative-execution.md#collaboration),
  [K-7](../architecture/domain/guidance-collaborations.md#k-7-a-coordinator-and-a-performer-using-what-applies),
  the [domain hub](../architecture/domain/README.md#seven-concerns-correlated),
  the delivery row of the
  [candidate realisation](../architecture/candidate-realisations.md) and
  [glossary](../context/glossary.md) entries: *harness adaptation*,
  *native form*, *environment provisioning*, *operational skill* and
  *product composition*.

## Plans reconciled

- **[Roadmap](../plans/roadmap.md)**: how guidance reaches a harness today
  (section 2), two improvements worth doing on their own (section 4), and
  step 6 read against the direct-consumption research of 15 December.
- **[Strategic direction](../plans/strategic-direction.md#what-the-direction-says-about-charter)**:
  how guidance reaches whoever does the work, citing the commission and
  the disposition.
- **[Open decisions](../plans/open-decisions.md#harness-adaptation-and-native-delivery)**:
  four questions put to the Architect and decided the same day, recorded
  as **Decided** with their source.

## Site navigation

- **A section's overview is the section itself.** In
  [`site/src/navigation.mjs`](https://github.com/open-kitty/wayfinder/blob/main/site/src/navigation.mjs)
  each group's overview page is now its first item and carries the
  toolkit's group-index mark, at every depth. Operations is listed by
  hand, so that it behaves like the others.
- **The behaviour comes from the toolkit, not from a local workaround.**
  A generated sidebar could already make a section title the link to its
  overview. A hand-written one could not ask for it. That is proposed to
  Doc Kitty as
  [pull request 493](https://github.com/open-kitty/doc-kitty/pull/493), a
  draft. **Until a toolkit release with it is pinned here, the published
  site is unchanged**: the mark is inert and each overview stays listed
  as its section's first entry.
- **The navigation check** reads both renderings as the same group, and
  its self-test covers the new one.
- **No address changes, and no page moves.**
- Verified on a local build against the proposed toolkit, in a browser
  at desktop and phone width: 28 of 28 checks
  ([evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/evidence/navigation-verification.md)).

## Not changed

- No decision record, no approval marker and no page status.
- The three sentences of the Open Door direction that the dispatcher
  quoted are cited from its
  [source record](../context/architect-direction-2026-12-16-open-door-reconciliation.md),
  not as relayed.
- The toolkit pin is not moved. It follows in a separate change, to the
  next Doc Kitty release that contains doc-kitty pull request 493.
- Links and the site address still name the `spec-kitty` organisation,
  although the repositories now live under `open-kitty`. New links in
  this change use `open-kitty`. The rest is left for a separate decision.
