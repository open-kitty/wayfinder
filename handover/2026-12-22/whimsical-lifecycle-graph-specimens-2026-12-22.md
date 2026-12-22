# Operation Pepperoni & Operation Unreasonable Diplomacy

**Date:** 22 December 2026  
**Standing:** Whimsical, non-production architectural specimens for the Charter lifecycle provision commission (#434) and subsequent consumer assessment.

## Purpose and boundaries

We take engineering seriously. We need not take ourselves seriously.

These fictional scenarios deliberately avoid software-development terminology. Their sole engineering purpose is to explore the expressivity of the authored lifecycle graph and, where useful, to demonstrate that a generic executor can interpret unfamiliar definitions.

- **Do not include either scenario in shipped code, configuration, packs, templates, default assets, or product behaviour.** They are disposable research/illustration material, not production Mission Types. If an executable probe is useful, keep it isolated and non-shipping.
- The YAML and graph notation below are conceptual, **not approved Charter schema syntax**, proposed API names, or a request for additional artefact kinds.
- Do not infer universal states, outcomes, review stages, work packages, requirements grammar, or mandatory process from these examples.
- The examples introduce no additional release gate, implementation obligation, or enlargement of Charter #434. In particular, action execution remains deferred.
- Real governed journey qualification still requires the actual released Charter composition; these thought experiments do not substitute for it.

## Specimen A — Operation Pepperoni

**Purpose:** Bake a delicious pizza pizza pie with pepperoni, green peppers, mushrooms, olives and chives, without establishing an enterprise pizza governance framework.

**Illustrative Mission Type:** `pizza-pizza-pie`.

```mermaid
flowchart TD
    H[Hungry — entry] -->|Ingredients available| D[Prepare dough]
    D -->|Dough ready| A[Assemble pizza]
    A -->|Toppings present| B[Bake]
    B --> Q[Taste / assess]
    Q -->|Underdone| B
    Q -->|Delicious| F[Feast gloriously — terminal]
    Q -->|Beyond salvage| T[Order takeaway — terminal]
```

```yaml
id: pizza-pizza-pie
title: Operation Pepperoni
initial: hungry

states:
  - id: hungry
  - id: prepare-dough
  - id: assemble-pizza
  - id: bake
  - id: assess
  - id: feast-gloriously
    terminal: true
    outcome: culinary-triumph
  - id: order-takeaway
    terminal: true
    outcome: culinary-catastrophe

transitions:
  - from: hungry
    to: prepare-dough
    guards: [ingredients-available]
  - from: prepare-dough
    to: assemble-pizza
    guards: [dough-ready]
  - from: assemble-pizza
    to: bake
    guards: [toppings-present]
  - from: bake
    to: assess
  - from: assess
    to: bake
    guards: [pizza-underdone]
  - from: assess
    to: feast-gloriously
    guards: [pizza-delicious]
  - from: assess
    to: order-takeaway
    guards: [pizza-beyond-salvage]
```

For discussion only, existing artefact kinds could express the following material:

| Kind | Illustrative content |
|---|---|
| Mission Type | Pizza Pizza Pie |
| Lifecycle | Operation Pepperoni |
| Procedure | Prepare and bake a pizza |
| Directive | Respect the operator's topping preferences |
| Guard | Required toppings are present |
| Template | Recipe and ingredient list |
| Toolguide | Operating the pizza oven |
| Agent profile | Chef Giuseppe |
| Asset | Ingredient availability checker |

Some conditions may be deterministically checked against supplied data; others require an authorised actor's judgement. An existing artefact is not necessarily a satisfactory one. Guard evaluation does not itself advance work. Read the actual Charter guard model before assuming how a judgement or asset would be represented.

The successful and unsuccessful terminal outcomes intentionally differ. Terminality alone is not fulfilment or acceptance. The rework edge is authored, not an engine-specific review rollback. There are no mandatory work packages, specify/plan/review names, or special pizza branches in the executor.

We do not need a `PizzaDeliciousnessEvaluationService`.

## Specimen B — Operation Unreasonable Diplomacy

**Purpose:** A fictional Imperial High Command comedy in which the Empire's own administrative complexity saves the day. No weapon operation or real-world harm is modelled.

```mermaid
flowchart TD
    G[Grumpy — entry] --> R[Request answers]
    R -->|Answers satisfactory| S[Diplomatic resolution — terminal]
    R -->|Royalty uncooperative| U[Architectural disagreement]
    U --> C[Consider disproportionate response]
    C --> A[Administrative review]
    A -->|Clarification needed| R
    A -->|47 committees object| P[Give up and order pizza — terminal]
```

```yaml
id: unreasonable-diplomacy
title: Operation Unreasonable Diplomacy
initial: grumpy

states:
  - id: grumpy
  - id: request-answers
  - id: architectural-disagreement
  - id: consider-disproportionate-response
  - id: administrative-review
  - id: diplomatic-resolution
    terminal: true
    outcome: diplomatic-success
  - id: give-up-and-order-pizza
    terminal: true
    outcome: civilisation-preserved-through-bureaucratic-incompetence

transitions:
  - from: grumpy
    to: request-answers
  - from: request-answers
    to: diplomatic-resolution
    guards: [answers-satisfactory]
  - from: request-answers
    to: architectural-disagreement
    guards: [answers-unsatisfactory]
  - from: architectural-disagreement
    to: consider-disproportionate-response
  - from: consider-disproportionate-response
    to: administrative-review
  - from: administrative-review
    to: request-answers
    guards: [clarification-needed]
  - from: administrative-review
    to: give-up-and-order-pizza
    guards: [bureaucratic-exhaustion]
```

Grace Mk II remains on standby. The Empire orders pizza. The civilisation survives.

This second graph illustrates unfamiliar states, qualitative decisions, a loop and alternative terminal outcomes, using precisely the same conceptual language as the first.

## Questions the specimens illuminate

- Can Charter represent and resolve these unfamiliar lifecycle shapes without knowing their subject matter?
- Can the receiving executor use the supplied graph without branching on a Mission Type identifier or state name?
- Can guards be selected explicitly, with a refusal leaving the current state intact?
- Can different terminal states and optional authored outcome identifiers be represented without an imposed vocabulary?
- Can the lifecycle permit rework without hard-coded software-development rejection semantics?
- Can the system represent applicable constraints without usurping actor judgement?

These are illustrative questions, not a prescribed test suite. Reuse existing Crossroads probes and established design; do not add redundant tests simply to preserve the shape of the examples.

The point is to recover genuinely generic execution. **If a pizza needs a software-development plan to be accepted, the machine has misunderstood its job.**

And remember: curiosity, playfulness and enjoyment belong in our engineering culture. Serious engineering need not be solemn engineering.
