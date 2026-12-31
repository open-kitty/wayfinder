<img src=".github/assets/readme-banner.png" alt="The Wayfinder banner: a brass compass rose with cat ears and a paw at its centre, the Open Kitty shield and the title Wayfinder, a compass for architectural evolution, and a diagram of stacked layers over a purple planet." width="100%">

# Spec Kitty — Wayfinder

**A compass for architectural evolution.**

Read it as a site: **[open-kitty.github.io/wayfinder](https://open-kitty.github.io/wayfinder/)**, published from `main`.

Wayfinder is where the Spec Kitty ecosystem keeps its architecture: what the system is meant to be, how we intend to get there, and what must stay true along the way. It guides design decisions. It does not dictate implementation.

> Coordinate through contracts. Collaborate through events. Specialise through configuration.

Wayfinder is also a living demonstration of **Objective & Collaboration-Driven Development (OCDD)**, its principal methodology. We establish shared objectives, explicit collaboration contracts and contextual governance, then enable capable actors to pursue those objectives through proportionate coordination. Wayfinder captures the intended architecture and the collaborative learning through which it evolves. See [the methodology](docs/context/methodology.md).

## Vision

Spec Kitty is a domain-agnostic system for effective work coordination and execution. It lets humans and artificial intelligence work together towards shared objectives under explicit governance.

Its architecture should accommodate different domains, organisational structures, execution environments, and ways of working without requiring fundamental changes to its coordination mechanics.

Wayfinder supports the independent evolution of the ecosystem's components while preserving the integrity and coherence of the system as a whole.

## Purpose and responsibilities

Wayfinder maintains ecosystem-level architectural knowledge, including:

- **Architectural vision:** the system's purpose, guiding principles, and design direction.
- **Intended architecture:** the desired structure and its planned evolution, shown in three views: domain decomposition, bounded contexts and logical architecture.
- **Quality attributes:** the properties that determine architectural fitness.
- **Architectural invariants and acceptance criteria:** the guarantees that must survive implementation changes.
- **Responsibility allocation:** the architectural expectations assigned to individual components.

The pages follow the documentation conventions of [Doc Kitty](https://github.com/open-kitty/doc-kitty).

## A compass as well as a map

Wayfinder says where we intend to go and how we intend to get there. It keeps
architectural knowledge and strategic direction in one place. Each component
keeps responsibility for its own engineering. Wayfinder communicates
direction; it does not prescribe how contributors work, and it approves no
operational work.

The [knowledge base index](docs/README.md#a-compass-as-well-as-a-map) shows
which concern lives where.

## Methodology: Objective & Collaboration-Driven Development

OCDD is Wayfinder's approved principal methodology (Architect's direction, 11 December 2026). It is objective-driven, contract-first, contextually governed, actor-centric, proportionately coordinated, evidence-informed and evolutionary. Its current working definition:

> Objective & Collaboration-Driven Development is an approach to purposeful development in which heterogeneous actors collaborate towards shared objectives, guided by contextual governance, explicit collaboration contracts and delegated decision authority, whilst retaining discretion over the manner of fulfilment.

Specifications, tests, behavioural examples and recipes are useful instruments under OCDD. None of them is a universally mandatory way of organising work: each is used where it serves the objective. OCDD prescribes no workflow, no checklist and no compliance artefacts, and Wayfinder does not prescribe how contributors work.

Wayfinder therefore has two purposes:

- **A guiding architectural reference.** It describes the intended architecture, how the domains collaborate, and the guarantees that must hold.
- **A living demonstration of OCDD.** The architecture is developed by people and agents working towards shared objectives under explicit governance. The commissions, reviews, corrections and decisions referred to the Architect are kept in the repository, so the way of working can be read beside its results. The record is partial: discussion that happens elsewhere is not in it. It is a case study, not evidence that the methodology works in general.

OCDD is applied to the way Wayfinder itself evolves, including the way it revises its own earlier descriptions.

*Be deliberate about intent. Be explicit about expectations. Be flexible about execution.*

Read [the methodology](docs/context/methodology.md) and [OCDD in practice](docs/context/methodology-in-practice.md).

## Architectural principles

### Intent precedes implementation

Architectural decisions are derived from purpose, requirements, quality attributes, and deliberate trade-offs. Existing implementation choices provide context and evidence, but do not automatically establish requirements.

### Preserve guarantees, not mechanisms

Implementation mechanisms may be replaced, consolidated, or retired provided the relevant guarantees remain adequately assured.

Architectural acceptance criteria establish what must hold. They should not unnecessarily prescribe how it is achieved.

### Independent evolution

Components should remain independently buildable, operable, and evolvable within their defined responsibilities and contracts.

Wayfinder is a design-time coordination capability. It is not a runtime dependency of the systems it describes.

### Explicit authority

Architectural authority is established through explicit approval, not through the existence, repetition, or distribution of documentation.

Component-owned contracts and internal designs remain authoritative within their respective repositories.

### Human in Charge

Humans retain authority over objectives, architectural direction, governance, and delegated responsibilities. Automation and collaborative intelligence support informed decision-making without displacing that authority.

### Operator experience matters

A capable system must also be usable, understandable, and practical to adopt.

The complexity exposed to an operator should reflect the complexity of their work, not the incidental complexity of its implementation.

## Architectural elaboration

Design starts from the problem: what coordination means comes first. Who is responsible for what, and how it is built, follow from that understanding.

The [elaboration model](docs/plans/architectural-elaboration.md) shows which parts of the design depend on which. It shows dependencies and priorities. It is not a sequence of mandatory phases, and a later discovery may send the design back to an earlier step.

Wayfinder favours progressive elaboration over premature completeness. Draft architectural knowledge is expected to evolve as understanding develops.

Incompleteness is permissible. False claims of completeness are not.

## Architectural knowledge and evolution

Wayfinder distinguishes between:

| | Meaning |
|---|---|
| Architectural scope | What Wayfinder describes: the intended architecture, its quality attributes, invariants, guarantees and design direction. |
| Architectural authority | Whether a description binds: candidate intent (proposed) or ratified intent (approved). |
| Architectural view | How the intended architecture is represented: domain decomposition, bounded contexts, logical architecture and others. |

The accepted [ADR-0003](docs/adr/0003-wayfinder-scope-authority-and-views.md) sets this model; [How to read a page](docs/README.md#how-to-read-a-page) explains it.

Evidence about existing implementations is kept apart from guidance, under [docs/research/](https://github.com/open-kitty/wayfinder/tree/main/docs/research/). It can explain a decision. It does not become architecture by being kept here. Where two sources differ, the pages say so.

## Architectural assurance

Wayfinder connects architectural intent to expectations that can be checked: from the vision, through quality attributes and invariants, to acceptance criteria and the evidence that they hold. [Architectural assurance](docs/architecture/assurance.md) describes the chain.

Each component stays responsible for its own implementation, contracts and verification.

## Scope

Wayfinder does not aim to become:

- A centralised implementation repository.
- A runtime coordination or orchestration service.
- A replacement for component-owned documentation.
- A duplicate issue tracker or operational state store.
- An exhaustive catalogue of historical implementation constraints.

It exists to provide direction, not to centralise control.

## Repository status

Wayfinder is moving from architectural preparation to composing the ecosystem from independently useful components. Core consumes the governance that Charter establishes, and Events records what happened. See [Status](docs/README.md#status) for what is accepted and what is still a draft.

## Navigating Wayfinder

| To find | Go to |
|---|---|
| The knowledge base and how to read it | [docs/README.md](docs/README.md) |
| Where we are heading and how: strategic direction and roadmap | [docs/plans/strategic-direction.md](docs/plans/strategic-direction.md), [docs/plans/roadmap.md](docs/plans/roadmap.md) |
| How we design: the design handbook, including the failure patterns to watch for | [docs/handbook/](docs/handbook/) |
| Vision, principles and terminology | [docs/context/](docs/context/) |
| The methodology: Objective & Collaboration-Driven Development | [docs/context/methodology.md](docs/context/methodology.md) |
| Undertakings, coordination arrangements and Work Packages | [docs/architecture/domain/undertakings-and-coordination.md](docs/architecture/domain/undertakings-and-coordination.md) |
| What we have designed: the domains, and the logical responsibilities | [docs/architecture/domain/](docs/architecture/domain/README.md), [docs/architecture/logical-architecture.md](docs/architecture/logical-architecture.md) |
| What we have designed: quality attributes, invariants and acceptance scenarios | [docs/architecture/](docs/architecture/) |
| Where each kind of knowledge lives: current pages, decisions, the worklist, source records and history | [docs/README.md](docs/README.md#where-each-kind-of-knowledge-lives) |
| What we have observed: research evidence, kept apart from guidance | [docs/research/](https://github.com/open-kitty/wayfinder/tree/main/docs/research/) |
| Decisions still open: the one worklist | [docs/plans/open-decisions.md](docs/plans/open-decisions.md) |
| Decision records, with the status of each | [docs/adr/](docs/adr/) |
| How approval works (accepted) | [docs/adr/0001-architectural-authority-and-knowledge-lifecycle.md](docs/adr/0001-architectural-authority-and-knowledge-lifecycle.md) |
| How to raise an issue or propose a change | [CONTRIBUTING.md](CONTRIBUTING.md) |

---

*A compass, not a railway track.*
