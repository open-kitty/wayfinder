---
title: Domain architecture elaboration (Operation Cartography)
description: A candidate domain-level view with a page per domain, a collaboration catalogue, the Chain of Accountability correlation, glossary updates and questions.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [domain-architecture, operation-cartography, glossary]
related:
  - architecture/domain
  - context/architect-direction-2026-12-07-operation-cartography
  - context/glossary
---

# 2026-12-07 — Domain architecture elaboration (Operation Cartography)

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every new or changed page is `draft`. No accepted ADR, quality
> attribute, invariant or acceptance scenario is changed or added, and no
> question is resolved on the Architect's behalf.

## Added

- **Source record:** the Architect's
  [commission and design handover](../context/architect-direction-2026-12-07-operation-cartography.md),
  prepared with an adviser, and the candidate structural diagram the
  Architect sent in the same session (capture metadata removed).
- **[Domain architecture](../architecture/domain/README.md)**, a new folder
  under Architecture:
  - the candidate structural view, recreated as editable Mermaid;
  - a [reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/reconciliation.md) with the ten
    candidate subdomains of 2026-11-29: retained, refined, relocated and
    unresolved;
  - one breakdown page each for strategic coordination, operational
    coordination, the organisational domain, the Charter domain,
    collaborative execution, work context, operational awareness and the
    generic capabilities, in a common section order;
  - a [collaboration catalogue](../architecture/domain/collaboration-catalogue.md)
    of candidate exchanges `X-01` to `X-35`, each with producer, consumers,
    meaning, kind and certainty;
  - the [Chain of Accountability correlation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/chain-of-accountability.md),
    with its source attributed and summarised;
  - two [cross-domain scenarios](../architecture/domain/scenarios.md): the
    Charter extraction undertaking and a workplace-safety example;
  - [questions for the Architect](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md),
    `DA-01` onwards.
- **Source record:** the Architect's
  [architectural clarification](../context/architect-direction-2026-12-07-cartography-clarification.md)
  of the same day, given after the first draft was reported.
- Following the clarification, four further pages in the same folder:
  - [interaction semantics](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/interaction-semantics.md):
    eight principal interactions, each with purpose, inputs and outputs,
    provenance, authority, guarantees, failure semantics and retained
    autonomy;
  - [capabilities and realisations](../architecture/domain/capabilities-and-realisations.md):
    seed capabilities per domain with candidate realisations and an
    illustrative assessment, proposing no new software;
  - [guides, signposts, signals and guards](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/behavioural-influence.md);
  - [complementary perspectives](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/perspectives.md):
    how the pages are prepared for a capability map, event flows, behavioural
    influence and systems thinking.

- **Source records:** the Architect's
  [response on Cartography and commission of Operation Independent Lives](../context/architect-response-2026-12-07-cartography-and-independent-lives.md),
  with responses to `DA-01` to `DA-21` that are not a blanket ratification,
  and the
  [supporting material](../context/architect-notes-2026-12-07-independent-lives-supporting-material.md)
  that came with it.
- **Research evidence:**
  [Operation Independent Lives](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/README.md),
  on the lifetimes of undertakings, execution environments, contributions,
  evidence and dependencies, and what incidents in the existing execution
  layer show. A synthesis, seven work-package reports, an evidence register,
  an independent adversarial review and the corrections made after it. It is
  evidence, awaiting the Architect's review. No domain page is revised from
  it.

## Changed

- [Questions for the Architect](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md): each
  question now carries the Architect's response of 2026-12-07, in the
  response's words.
- Site navigation: the domain architecture pages, the four new source
  records and this changelog entry are listed in the grouped sidebar that
  landed on 7 December, using the lines kept for them in
  [`site/src/navigation.mjs`](https://github.com/open-kitty/wayfinder/blob/main/site/src/navigation.mjs).
  The domain architecture of 7 December is placed before the decomposition
  of 29 November. That is reading order only; neither is ratified or
  superseded. The Architecture hub and the domain architecture hub follow
  the same order.
- Advisers' designations in the Cartography source record and the new pages
  are replaced by neutral phrases, marked in place, at the Architect's
  request.

- [Glossary](../context/glossary.md): Goal, Objective, Mission and Fulfilment
  give the wording confirmed on 2026-12-07 and keep the earlier wording; new
  entries Mission Proposal and Commissioning (candidate vocabulary); a new
  section for the domains of the problem space and the Chain of
  Accountability; new entries Guide, Signpost, Signal and Guard under behavioural influence;
  the earlier wording of Guard is kept as an entry for the transition case.
- [Domain architecture hub](../architecture/domain/README.md): a section
  "Domains are not components", from the clarification. The
  [collaboration catalogue](../architecture/domain/collaboration-catalogue.md)
  relates its kinds to the four forms of influence. The
  [Chain of Accountability correlation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/chain-of-accountability.md)
  records that its quotations were checked and names the source's licence.
- [Domain language](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-language.md): a note pointing to
  the later view, and two rows for words with several senses, "coordination"
  and "goal".
- [Strategic domain decomposition](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/domain-decomposition.md): a
  note pointing to the later view. The ten subdomains are unchanged.
- [Architecture](../architecture/README.md) and [Plans](../plans/README.md)
  indexes, [source records](../context/founding-sources.md) and the
  [context index](../context/README.md): list the new pages.

## Landing

- **Advisers' designations removed.** On the Architect's instruction
  ([pull request #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
  advisers' designations are removed from every page, source
  records included. In source records the change is marked in place with
  neutral phrases in square brackets. The glossary entry for the adviser becomes
  **Adviser**. Screenshots already kept stay as they are.
- **Marks corrected.** Glossary rows for operational coordination,
  fulfilment and the organisational domain no longer claim more confirmation
  than the sources give. Guard, Objective and Commissioning quote the
  Architect's responses (not ratified). Two Charter domain responsibilities
  are marked *Proposed here*.
- **Pages flagged as predating the responses.** The domain overview and the
  capabilities page say they are not yet revised to follow the responses to
  DA-01 to DA-21.
- An adversarial review in three lenses (governance and sources, architectural
  guardrails, site and publish safety) found no guardrail breach. The site
  builds, and its link and navigation checks pass.
