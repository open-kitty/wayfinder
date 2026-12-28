---
title: Strategic direction and roadmap
description: The Architect's strategic direction of 2026-12-01 recorded, with a roadmap, an account of dependencies for Charter stability and integration, and an experiment plan.
doc_status: active
updated: 2026-12-01T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [strategic-direction, roadmap, charter, integration]
related:
  - context/architect-direction-2026-12-01-ecosystem-composition
  - context/architect-direction-2026-12-01-core-adapts
  - context/architect-direction-2026-12-01-coherence
  - context/architect-direction-2026-12-01-reconciliation
  - context/architect-direction-2026-12-01-principle-views-authorisation
  - context/architect-direction-2026-12-01-final-wording
  - context/architect-interview-2026-12-01
  - context/architect-direction-2026-12-01-wayfinder-and-charter
  - plans/strategic-direction
  - plans/roadmap
  - plans/charter-integration-dependencies
  - plans/composition-experiment
---

# 2026-12-01 — Strategic direction and roadmap

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every new page is `draft`, except ADR-0004, which the Architect accepted. No accepted ADR and no historical record
> is changed. No semantic question is resolved.

Prepared from five directions the Architect gave on 2026-12-01, all committed
as source records: the
[strategic direction](../context/architect-direction-2026-12-01-ecosystem-composition.md),
the direction on
[Core, Charter and Events](../context/architect-direction-2026-12-01-core-adapts.md),
the direction on
[ADR-0004, Wayfinder's purpose and architectural coherence](../context/architect-direction-2026-12-01-coherence.md),
the direction on the
[architectural reconciliation](../context/architect-direction-2026-12-01-reconciliation.md)
and the direction on the
[general principle, the three views and authorisation integrity](../context/architect-direction-2026-12-01-principle-views-authorisation.md).

## Added

- **[Strategic direction](../plans/strategic-direction.md).** The five
  priorities in the Architect's words, what changes and what does not, the
  three kinds of statement kept apart (direction, unresolved semantics,
  implementation proposals), and the conditions for a first automated
  integration.
- **[Roadmap](../plans/roadmap.md).** The first roadmap in this repository:
  Charter usable on its own, a manual composition experiment, the smallest
  meaningful automated integration, with elaboration throughout. No dates and
  no gates. It says how it relates to the inception dossier's earlier
  provisional sequence, which is kept as written.
- **[Dependencies for Charter stability and initial integration](../plans/charter-integration-dependencies.md).**
  What is known, by kind of evidence; what obstructs and what is deferred;
  where the Architect's involvement is needed.
- **[Composition experiment](../plans/composition-experiment.md).** A plan for
  an exploratory manual experiment on a non-software undertaking, and what to
  record at each crossing. Core is not required to coordinate it.

- **The direction on Core, Charter and Events**, committed verbatim as a
  [source record](../context/architect-direction-2026-12-01-core-adapts.md)
  and quoted on the strategic direction page: Core is the adapting consumer of
  the intended Charter and Events contracts. It is direction, not an accepted
  decision record.

- **[ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md),
  first proposed, since accepted.** Part A records the Architect's confirmed direction: Core adapts
  to the intended Charter and Events contracts. Part B records the broader
  principle, which the Architect adopted the same day with a qualification:
  the intended, governed contract takes precedence over incidental
  implementation constraints throughout the ecosystem; adaptation is not blind
  compliance; publishing a contract confers no unlimited authority. The two
  are kept distinct. The record does not resolve the activation authority
  records.
- **Research evidence and ADR-0003.** An ADR-0005 was drafted to supersede one
  sentence of ADR-0003 decision 2 and was withdrawn before review: the
  Architect prefers clarification to supersession. The research index now
  says [how keeping evidence here sits with ADR-0003](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md#how-this-sits-with-adr-0003).
- **Wayfinder as compass and map.** The repository README, the knowledge base
  index and the strategic direction page state the six concerns and their
  purposes: intended architecture, strategic direction, roadmap,
  component-local design, operational coordination, research evidence.
- **Separation of responsibilities clarified.** The
  [logical architecture](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation)
  page shows who publishes the Charter and Events contracts and that Core
  adapts to them. The strategic
  direction and the roadmap state the planning approach that follows.
- **Research material.**
  [Architectural coherence under distributed execution](https://github.com/open-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md):
  the problem statement, the working hypothesis and its diagrams, with the
  research squad's four stream reports and synthesis, as research, not
  guidance. [The activation authority records](https://github.com/open-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md):
  the passages of the Charter and Core records, without a reconciliation.
- **Glossary discrepancies stated explicitly.** Mission, Mission type and
  Fulfilment keep their earlier wording and quote the design guidance of
  2026-12-01 beside it, with what is still unsettled; Objective is added.

## Reconciled from the advisers' collection

A curated collection prepared by the Architect's advisers was reconciled into
the existing pages on the Architect's
[direction](../context/architect-direction-2026-12-01-reconciliation.md). It
is not kept as a separate collection, and its internal review report is not
committed.

- **[Assurance](../architecture/assurance.md)**, a new draft page: the
  traceability chain, the kinds of verification, how deviations are handled,
  and the Airlock Problem (authorisation is meaningful only if the person
  understands what they authorise). A candidate scenario, AS-10, and notes on
  INV-12, QA-10 and QA-11 point to it.
- **Mission and coordination.** The
  [coordination semantics](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md),
  [logical architecture](../architecture/logical-architecture.md),
  [distinctions](../handbook/distinctions.md), glossary and domain language
  pages gained the Architect's later clarifications, each marked with its
  standing. Exploratory terms sit in their own glossary section.
- **Knowing and knowing how.** The strategic direction page states that
  Wayfinder gives architectural knowledge (the map, the compass and the
  rationale) and Charter gives applicable know-how, with the person in charge.
- **Corrected.** ADR-0004 separates the specific decision from the broader
  principle, as above.
- **The Architect's reply to the open points**, committed as a
  [source record](../context/architect-direction-2026-12-01-principle-views-authorisation.md)
  and applied: the broader principle adopted with a qualification; the three
  views and who is responsible for each, with no change to ADR-0003; and
  authorisation integrity as a candidate invariant separate from human
  authority.
- **The Architect's direction on final wording**, committed as a
  [source record](../context/architect-direction-2026-12-01-final-wording.md)
  and applied: the five categories of incompatibility retained and step 2 of
  ADR-0004 reworded; scratch-directory paths in the Operation Rosetta records
  replaced by references a reader can follow; quotations restored to their
  original wording.
  Dated status reports in the collection are presented as dated reports, not
  as current facts.
- **Research.** A fifth stream on narrow delegation and experiential
  knowledge was added to the
  [coherence research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md).

## Review and the Architect's answers

Three readers reviewed the pages: one as an architect, one as an editor, one
as a newcomer with 45 minutes. They found the sentences plain but the pages
slow to reach their subject. The Architect then answered seven questions
([record](../context/architect-interview-2026-12-01.md)).

- **Status is said once**, in the [docs index](../README.md#status), and
  carried in each page's metadata. Pages open with their subject. Repeated
  tables and summaries are kept in one place and linked.
- **[Charter](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/charter.md)**, a new overview page: what it is
  for, what it holds, who uses it, where the selected governance lives, live
  governance, and what is open.
- **Architecture pages speak of logical responsibilities**, not of Core. The
  glossary defines Core, Charter, Events, pack, Legacy and other names that
  were used without definition.
- **Direction recorded:** the Architect's direction applies when given; any
  client, agent or human, may use Charter, judged by scenario; the service is
  authoritative for the selected governance; governance is live. Two of these
  read differently from Charter's own decision record; the pages state the
  difference and do not reconcile it.
- **Open decisions** gained D-13 (authority over the Active Charter, the
  residue) and D-14 (which consumer integrates first).
- **Research is kept in the repository and not published on the site**, by
  the Architect's decision of 2026-12-01; site pages link to it on GitHub.

## The Architect's direction on Wayfinder and Charter

Applied from the
[direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md):

- **Charter authority.** The Charter service is authoritative; a local copy
  is not a competing authority; the operator decides how to respond to a
  discrepancy, not which copy is authoritative. Who maintains copies and who
  detects discrepancies is left to standalone use and the experiment.
- **Live governance and historical provenance** are complementary. The
  [Charter page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/charter.md#live-governance-and-historical-provenance)
  carries the Architect's diagram and the four things kept distinct.
- **ADR-0004 is accepted.** The Architect approved it in principle and then
  accepted its wording
  ([record](../context/architect-acceptance-2026-12-01-adr-0004.md)).
- **ADR-0003:** investigation records may reside within Wayfinder; no
  superseding record.
- **Glossary:** Pack, Offering and Activation now point to Charter's glossary
  instead of defining the terms here.
- **Two questions retained** as D-15 (human participants and Execution
  Providers) and D-16 (messaging within Events).
- **The experiment** has its undertaking: the Architect commissioned the
  article "When Local Success Produces Systemic Failure". The plan lists what
  to observe.
- **Attribution:** advisers' designations are restored in one source record;
  the remaining editorial substitutions are marked.

## Changed

- The plans index lists the new pages and no longer says that no roadmap is
  written.
- Notes were added to the logical architecture, domain language, open
  decisions, historical-evidence, design handbook and Operation Rosetta index
  pages, and to the repository README, to match the above. No accepted ADR
  was edited.
- The architectural elaboration page gained one sentence: practical experience
  informs elaboration, and the model is guidance alongside engineering work.

## Not done, on purpose

- No pack is authored. Whether Wayfinder-specific guidance becomes a pack that
  builds on the existing foundation and architecture packs is left open.
- The undertaking for the experiment is not chosen.
- No Charter, Open Packs, Core or Events work is planned or tracked here.
