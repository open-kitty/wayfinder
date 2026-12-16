---
title: Complementary perspectives
description: Six complementary analytical perspectives on the domain pages - what each asks, starts from and may reveal, how they inform one another, and how the list grew from four.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, domain-architecture, perspectives, systems-thinking, evolutionary-assessment]
audience:
  - profile: architect
    guidance_text: The list of six is yours, of 8 December. Whether realisation assessment is a peer perspective or a use of the others' synthesis is the reconciliation to confirm.
  - profile: software-engineer
    guidance_text: None of these is a required step or a design method to follow. Each is a way of looking for what the others miss.
  - profile: kitty-maintainer
    guidance_text: Realisation assessment looks at what existing components already do, against the intended contracts. It presumes neither keeping nor replacing them.
related:
  - research
  - architecture/domain
  - architecture/domain/capabilities-and-realisations
  - research/cartography/interaction-semantics
  - research/cartography/behavioural-influence
  - architecture/domain/collaboration-catalogue
  - handbook/evolutionary-assessment
  - plans/research-programme
  - ref: context/architect-direction-2026-12-07-cartography-clarification
    note: The clarification that names the first four perspectives.
  - ref: context/architect-direction-2026-12-08-charter-cartography
    note: The commission that names six.
---

# Complementary perspectives

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [architecture
> overview](../../architecture/README.md); what replaced this page: the
> overview's [three views](../../architecture/README.md#three-views); the six
> perspectives themselves are kept only here. Only this note, the frontmatter
> and link targets have changed, and the pages it links to have been rewritten
> since.

Six ways of looking at the same ground, what each starts from in the domain
pages, and how each informs the others.

*View: domain decomposition.*

> [!NOTE]
> **Standing.** The six perspectives are the Architect's **direction** of 8
> December 2026: they are "complementary analytical instruments, not
> mandatory sequential process stages"
> ([commission](../../context/architect-direction-2026-12-08-charter-cartography.md#3-work-package-a--architectural-approach),
> section 3). The clarification of 7 December named four
> ([below](#how-the-list-changed)). The questions, starting points, what each
> may reveal and how they inform one another are readings, **proposed here**.
> No perspective is a stage a design must pass through, and none adds a step
> to anyone's work.

## The six

| Perspective | The question it asks | What it starts from | What it may reveal |
|---|---|---|---|
| Domain cartography | What concerns is the problem made of, and where do their boundaries fall? | The domain pages and the [structural view](../../architecture/domain/README.md#the-structural-view). | Concerns run together, or one concern split across pages; a boundary drawn where a component happens to be. |
| Capability mapping | What must the ecosystem be able to do? | The seed capabilities on [capabilities and realisations](../../architecture/domain/capabilities-and-realisations.md), drawn from each domain page's Responsibilities. | Missing capabilities; abilities assumed to need software. |
| Event and interaction modelling | What happens, in what order, and who reacts? | The exchanges on the [collaboration catalogue](../../architecture/domain/collaboration-catalogue.md), the interactions on [interaction semantics](./interaction-semantics.md), and the [scenarios](../../architecture/domain/scenarios.md). | Exchanges with no producer or no consumer; decisions with no one entitled to make them; responsibilities in the wrong place. |
| Behavioural influence | Does this inform, point, indicate or enforce? | [Guides, signposts, signals and guards](./behavioural-influence.md), and the Kind column of the catalogue. | Advice treated as a rule with nothing enforcing it, or an enforced rule presented as advice; a signal nobody acts on; a guard that prescribes the manner as well as the consequence. |
| Systems interaction and causal relationship analysis | What feeds back on what, and what does the whole do that no part intends? | The [two feedback paths](#systems-thinking-the-source-and-two-starting-points) below, and the candidate [causal models](../../plans/research-programme.md#causal-models) of the research programme. | Systemic feedback effects and unintended coupling; a correction that regenerates what it corrects. |
| Existing capability realisation assessment | What already provides this, and is it adequate for the contract others rely on? | Existing components, external tools, infrastructure, organisational arrangements and practices, read against the intended collaboration contracts. | Reusable mechanisms, interface or exposure deficiencies, misplaced responsibilities, external provision and genuine gaps. |

The 7 December clarification says the perspectives "should help reveal
missing capabilities, inappropriate responsibility allocations, unintended
coupling and systemic feedback effects". The last column spreads those four
across the six; the spread is a reading. The categories in the last row are
the Architect's of 7 December (transfer archive, `sources/wayfinder.md`
§ Evolutionary realisation assessment — Architect direction, 7 December 2026).
How the alternatives that follow from that assessment are weighed is on
[architectural approach and evolutionary assessment](../../handbook/evolutionary-assessment.md#seven-alternatives).

## How they inform one another

Each perspective can be taken up on its own, at any time, and each can send
work back to any other. What one finds is a question for the others, not an
input to the next stage.

| Perspective | What it gives the others (proposed here) |
|---|---|
| Domain cartography | The concerns and boundaries the others are read against; a home for a capability, an exchange or a guard. |
| Capability mapping | A list of abilities to look for in exchanges and in existing realisations; a capability no domain owns sends cartography back. |
| Event and interaction modelling | Producers, consumers and decisions to check against capabilities; exchanges whose kind behavioural influence can classify. |
| Behavioural influence | Which exchanges bind and which advise; candidate links for causal analysis, such as the hypothesis that restrictive instructions reduce scope for judgement. |
| Systems interaction and causal analysis | Feedback that no single exchange shows; mechanisms that generate liabilities, which realisation assessment must weigh before keeping or replacing anything. |
| Existing realisation assessment | Capabilities that exist but are missing from the map; existing contracts and their limits; evidence about what actually happens, for the causal models. |

```mermaid
flowchart LR
  DC[Domain cartography] <--> CM[Capability mapping]
  DC <--> EM[Event and interaction modelling]
  CM <--> EM
  EM <--> BI[Behavioural influence]
  BI <--> CR[Systems and causal analysis]
  EM <--> CR
  CM <--> RA[Realisation assessment]
  CR <--> RA
  DC <--> RA
```

*Each line means "can inform, in either direction". Not a sequence, not a
dependency, and not established causality. Proposed here.*

## How the list changed

| Date | Perspectives named | Standing and source |
|---|---|---|
| 29 Nov | "Core Domain Charts and Domain Message Flow Modelling" as "complementary techniques". | Proposal ([domain decomposition](../founding-solution-architecture/domain-decomposition.md#three-architectural-views-proposal-1)). |
| 7 Dec | Four: an ecosystem capability map; EventStorming-style event and interaction flows; guides, signposts, signals and guards; systems thinking and causal relationship diagrams. "Complementary analytical lenses, not mandatory procedural stages." | Architect direction ([clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md#complementary-architectural-perspectives)). |
| 7 Dec | The archive's record of the same direction correlates "the intuitively developed domain structure" with the others, and draws them converging on a synthesis. Realisation comes after the synthesis, not beside the lenses. | Architect direction as recorded, with an adviser's diagram (transfer archive, `sources/wayfinder.md` § Complementary architectural perspectives). |
| 8 Dec | Six: domain cartography and existing capability realisation assessment join the four. "Complementary analytical instruments, not mandatory sequential process stages." | Architect direction ([commission](../../context/architect-direction-2026-12-08-charter-cartography.md#3-work-package-a--architectural-approach), section 3). |

The 7 December diagram in the archive, redrawn:

```mermaid
flowchart TD
  D[Domain structure] --> S[Architectural synthesis]
  C[Capability map] --> S
  E[Event and interaction flows] --> S
  B[Behavioural influence] --> S
  R[System dynamics] --> S
  S --> I[Coherent responsibilities and contracts]
  I --> T[Alternative technical or human realisations]
```

*As recorded in the transfer archive, 7 December 2026. It shows convergence
on a synthesis, not a required order.*

The two disagree on one point. In the archive's diagram, realisation is what
the synthesis leads to: once responsibilities and contracts are coherent,
alternative realisations are considered. In the commission, assessing
existing realisations is a perspective in its own right.

**Proposed reconciliation, for the Architect's review.** Both hold, for
different questions. Choosing *among* realisations is downstream of knowing
the contract, as the diagram shows. Examining what existing realisations
*already do* need not wait: it can reveal a capability the map lacks, or a
contract that already exists in practice. Operation Independent Lives did
this before any synthesis was drawn, and found the Architect's expectation of
existing alignment supported within Core "by reading and not by running"
([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md#1-executive-synthesis),
section 1). So realisation assessment is a peer perspective, and the
diagram's last step is one use made of all six.

## How the pages are prepared for correlation

Nothing below is new content. It says which features of the existing pages a
later correlation can rely on.

- **Things to point at.** Exchanges carry identifiers (`X-nn`), questions carry
  identifiers (`DA-nn`), and each domain page has the same sections in the
  same order. A map, a flow or a diagram can point at a row or a section.
- **Semantics before mechanism.** Every exchange has a semantic producer,
  consumers, a meaning and a kind, and no transport, schema or name to be
  built. An event flow can therefore be drawn without implying an event bus,
  and a capability can be mapped without implying a component.
- **Kinds that line up.** The catalogue's kinds and the four forms of
  behavioural influence are related, and the relation is not yet exact:

  | Catalogue kind | Closest form of influence | Standing |
  |---|---|---|
  | A fact about something that has occurred | Signal | Reading; whether they are one notion is open ([DA-18](./questions.md#da-18-where-signposts-and-signals-belong)) |
  | A notification | A signal made known to someone; sometimes a signpost | Reading |
  | Applicable guidance (X-16) | Guide, and where it points onward, signpost | Reading |
  | An authorised decision | None of the four. A guard may *require* one, or enforce its consequence. | Reading |
  | A request to perform work, a request for a decision | None of the four | Reading |

- **Standing is marked.** Confirmed, candidate, proposed here and open are
  marked where a statement could be mistaken for settled, so a later lens can
  tell what it may lean on.

## Systems thinking: the source and two starting points

| | |
|---|---|
| Title | "Thinking in Systems" |
| Author | Stijn Dejongh, who holds the Architect role in Wayfinder |
| Published | 31 July 2024, on *Pragmatic Penguin Patterns* |
| Address | <https://patterns.sddevelopment.be/concepts/systems_thinking/> |
| Read | 7 December 2026. The page's diagrams are images and were not examined. |

The source describes systems thinking as "a sense-making technique that
emphasizes understanding situations as interconnected systems". In summary,
it names three components: identifying building blocks and their
interactions; taking a holistic view; and making mental models or visual maps
of a system. It contrasts analytical thinking, which breaks a problem into
parts, with systemic thinking, which looks at the interconnections of the
whole, and it speaks of finding leverage points for intervention. It places
the technique beside the Stacey Matrix and the Cynefin framework, and says it
matters more as complexity rises.

The source text describes no notation for causal diagrams, and none has been
chosen. As of 8 December 2026, candidate causal models exist: they are kept
on the [research programme](../../plans/research-programme.md#causal-models),
as hypotheses, not findings, and are not copied here.

Two feedback paths are natural starting points within the domain pages. The
first is drawn in the structural view; the second is not, and is assembled
here from other pages. Both are readings, **proposed here**.

- **Outcomes back to direction.** Strategic coordination commissions;
  operational coordination returns outcomes and evidence; effects inform the
  assessment of the Goal ([correlation](./chain-of-accountability.md#the-exploratory-correlation)).
  The loop can be slow: in the [packing-line scenario](../../architecture/domain/scenarios.md#10-the-packing-line-walked-through-every-domain)
  the effect is known a year after the work ends.
- **Experience back to guidance.** Work is done under applicable guidance;
  friction and gaps found in the work are meant to inform the guidance. The
  ways of working say that gaps found "should inform Charter's development"
  ([ways of working](../../operations/ways-of-working.md#charter)), and the
  direction of adaptation lets a consumer raise "a genuine defect or unmet
  need" ([logical architecture](../../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation)).

A third candidate is the subject of Wayfinder's own coherence research:
locally successful work producing a systemic failure. It is evidence, not
guidance, and is kept under
[research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md).

## Where they are exercised

DA-19 asked which perspective to take up first. The Architect answered on 7
December 2026: "Exercise the complementary architectural perspectives against
a focused execution-coordination research vertical. Do not begin with an
exhaustive ecosystem-wide capability map"
([DA-19](./questions.md#da-19-which-perspective-first)). Operation
Independent Lives, commissioned in the same response, investigated that
vertical.

On 8 December the programme checkpoint put the next emphasis on Charter, then
consolidation and operational coordination, then the broader organisation,
with minimum organisational semantics explored together with Charter
(transfer archive, `sources/wayfinder.md` § Programme checkpoint). That the
perspectives are now to be exercised against Charter is an inference from
that order, **proposed here**.

This page itself still produces no capability map, event flow or causal
diagram. Those belong to the pages that exercise the perspectives.

## Open questions

- Whether existing capability realisation assessment is a peer perspective,
  as the commission lists it, or the use made of the others' synthesis, as
  the archive's diagram draws it ([proposed reconciliation](#how-the-list-changed)).
- Whether the Charter vertical replaces the execution-coordination vertical
  of the DA-19 response, or follows it.
- Which notation causal diagrams should use, given that the source names
  none.

## Traceability

- [Commission](../../context/architect-direction-2026-12-08-charter-cartography.md) of 8 December 2026, section 3.
- [Clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md) of 7 December 2026, section "Complementary architectural perspectives".
- [Response](../../context/architect-response-2026-12-07-cartography-and-independent-lives.md) of 7 December 2026, DA-19.
- Transfer archive, `sources/wayfinder.md` §§ Complementary architectural perspectives; Evolutionary realisation assessment — Architect direction, 7 December 2026; Programme checkpoint.
- The systems-thinking source cited above.
- The proposal of 2026-11-29 names "Core Domain Charts and Domain Message Flow Modelling" as "complementary techniques" ([domain decomposition](../founding-solution-architecture/domain-decomposition.md#three-architectural-views-proposal-1)).
