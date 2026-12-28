---
title: Supporting material for Operation Independent Lives
description: Diagrams and excerpts the Architect supplied on 2026-12-07 with the research commission, on the research vertical, a domain correlation and evidence applicability.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, research-commission, independent-lives, exploratory]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-response-2026-12-07-cartography-and-independent-lives
  - architecture/domain
---

# Supporting material for Operation Independent Lives

> [!NOTE]
> **Source record.** Five screenshots sent by the Architect on 7 December
> 2026, while the research was running, with the words "Additional supporting
> docs / diagrams included." They show parts of a design conversation between
> the Architect and an adviser that preceded the
> [commission](./architect-response-2026-12-07-cartography-and-independent-lives.md).
> The text below is transcribed from the screenshots, unchanged, in the order
> the fragments appear to follow. Three screenshots are kept as images, with
> capture metadata removed. Two, the progression and a causal-loop diagram,
> carried an adviser's designation; the Architect has stated
> ([pull request #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)) that such
> designations are not pertinent to Wayfinder, so they are redrawn here as
> editable diagrams with a neutral phrase in square brackets, and those
> images are not kept.
>
> The material is exploratory. Its own captions say so: "Not a proposed
> Mission lifecycle", "an initial correlation, not an allocation of semantic
> ownership", "Not an empirically validated causal model". It is a statement
> of intent and of hypotheses to test. It decides nothing, and this page is
> not edited to track later decisions.

## 2. Intended research and design progression

I want to retain a deliberate review boundary between investigation and formalisation.

```mermaid
flowchart TD
    CB["Cartography baseline"]
    OE["Operational evidence"]
    DS["Domain semantics"]
    CG["Collaboration guarantees"]
    XS["Cross-domain scenarios"]
    SD["Systems dynamics"]
    ER["Existing realisations"]
    RS["Research synthesis<br/>Independent adversarial review"]
    RV["Architect and [adviser] review"]
    AE["Architectural elaboration<br/>Domain descriptions · Sequence diagrams<br/>System interactions · Collaboration contracts"]
    CB --> OE & DS & CG & XS & SD & ER
    OE & DS & CG & XS & SD & ER --> RS
    RS --> RV --> AE
```

Redrawn from the first screenshot, whose review box carried an adviser's
designation. The image is not kept.

## 3. Execution coordination as a research vertical

I suspect the most productive approach is to follow an undertaking through its entire execution and consolidation cycle.

![The research vertical: committed undertaking; allocation and acceptance; execution context; collaborative execution; consolidation; outcome and fulfilment. The middle three are marked as the initial area of interest](./assets/independent-lives/execution-coordination-vertical.png)

| Step in the picture | Its subtitle |
|---|---|
| Committed undertaking | Intent, scope, acceptance conditions |
| Allocation and acceptance | Responsibility and execution authority |
| Execution context | Isolation, resources, baseline |
| Collaborative execution | Changes, evidence, dependencies |
| Consolidation | Reconciliation, integration, conflicts |
| Outcome and fulfilment | Verification, acceptance, accountability |

Exploratory research slice. Not a proposed Mission lifecycle. Purple identifies the initial area of interest.

The important distinction is between the problem and its current realisation.

A Git worktree is a solution mechanism. Execution isolation is a capability. The conditions under which independently produced contributions can be reconciled are collaboration semantics.

We must not accidentally design a distributed worktree manager and call it a domain architecture.

## An initial correlation with the domains

![Five domain concerns with their subjects: operational coordination; collaborative execution; work context; operational awareness; organisation and Charter](./assets/independent-lives/domain-correlation.png)

| Concern | Subjects |
|---|---|
| Operational coordination | Undertakings, allocation, dependencies, progression |
| Collaborative execution | Production, cooperation, integration of contributions |
| Work context | Resources, environments, availability, preservation |
| Operational awareness | Observations, evidence, current applicability |
| Organisation and Charter | Decision authority, applicable obligations, permitted practices |

This is an initial correlation, not an allocation of semantic ownership.

For instance, I would not yet conclude that contribution management belongs exclusively to collaborative execution, or that work context owns every retention decision.

What we need to discover is how these concerns cooperate without becoming mutually dependent on incidental implementation details.

There is also a particularly promising opportunity to distinguish **control flow from dependency structure**.

The order in which operations occur does not necessarily describe the relationships between the things those operations manipulate.

Acceptance before consolidation is a valid workflow. It tells us remarkably little about when an execution environment can safely be retired.

## Evidence and its applicability

![Historical evidence (what was observed) and current context (what is now true) feed an applicability assessment (does the evidence still apply?), with outcomes applicable, uncertain and inapplicable, leading to a decision under applicable authority](./assets/independent-lives/evidence-applicability.png)

This connects directly to our earlier work on signals and guards.

An observation can remain historically accurate while losing its relevance to a current decision. A guard may require renewed verification without invalidating the historical record.

Furthermore, the applicability assessment may itself be mechanical, discretionary, or subject to an authorised exception.

That gives us several independent mechanisms for influencing behaviour without inventing increasingly elaborate lifecycle states.

## The candidate reinforcing loop

Redrawn from the fifth screenshot. Every arrow in the original is marked
"+", and the loop is labelled "R1" and "The repair treadmill".

```mermaid
flowchart LR
    RE["Responsibility entanglement"] -->|"+"| IA["Inconsistent assumptions"]
    IA -->|"+"| OF["Operational failures"]
    OF -->|"+"| CM["Corrective mechanisms"]
    CM -->|"+"| IC["Implementation complexity"]
    IC -->|"+"| CC["Cross-operation coupling"]
    CC -->|"+"| RE
```

Candidate reinforcing causal loop, derived from [an adviser]'s hypothesis. Not an empirically validated causal model.

The research tests this loop in
[WP5](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/wp5-causal-investigation.md).
