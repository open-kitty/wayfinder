---
okf_version: "0.2"
title: Wayfinder — Architectural Knowledge
description: Root index of Wayfinder, the architectural knowledge base of the Spec Kitty ecosystem, with its status and where to go next.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
kind: Hub
agent:
  priority: 1
---

# Wayfinder — Architectural Knowledge

Wayfinder is where the Spec Kitty ecosystem keeps its architecture: what the
system is meant to be, how we intend to get there, and what must stay true
along the way.

Wayfinder works by **Objective & Collaboration-Driven Development (OCDD)**,
its approved principal methodology: shared objectives, explicit collaboration
contracts and contextual governance, with capable actors left discretion over
how an objective is fulfilled ([methodology](./context/methodology.md)).
Wayfinder is both the guiding architectural reference and a living
demonstration of that way of working.

Spec Kitty is a system for coordinating and carrying out work. It lets humans
and artificial intelligence work together towards shared objectives under
explicit governance, in software development and in other domains
([vision](./context/vision.md)).

## The architecture in brief

The reference describes one current direction
([architecture overview](./architecture/README.md)).

- The problem space is **collaborative work coordination**
  ([domain architecture](./architecture/domain/README.md)). Strategic
  coordination decides what is worth pursuing. Operational coordination
  organises the pursuit. The organisational domain says who holds
  responsibility and authority, and the Charter domain says which ways of
  working apply.
- Work is pursued as an **Undertaking**: the pursuit of an Objective within
  an established scope. It keeps its identity whatever arrangement
  coordinates it. A **Mission** and a **Governed Operation** are two
  arrangements among others, and a **Mission Type** is a reusable recipe,
  not a prerequisite
  ([undertakings and coordination](./architecture/domain/undertakings-and-coordination.md)).
- Under every arrangement work means the same: a **Work Package** is
  intended work, an **Execution attempt** is an occurrence of performing
  it, and a **Contribution and its disposition** are what results and what
  is decided about it
  ([Work Packages, attempts and contributions](./architecture/domain/work-packages-and-execution.md)).
- Placement, custody and recovery are stated as logical roles and
  guarantees, with their conditions and limits
  ([placement, custody and recovery](./architecture/domain/placement-and-lifetimes.md),
  [guarantees](./architecture/domain/guarantees.md)).
- Authority over a meaning follows domain responsibility. The
  [logical architecture](./architecture/logical-architecture.md) names ten
  responsibilities, which are not repositories or components. State
  machines, event mediation and particular storage are
  [candidate realisations](./architecture/candidate-realisations.md).

These distinctions are meanings to keep apart, not a list of things to
build ([modelling restraint](./handbook/design-from-the-problem.md#modelling-restraint)).

## Status

Wayfinder is moving from architectural preparation to composing the ecosystem
([strategic direction](./plans/strategic-direction.md)).

- Eight decision records are accepted:
  [ADR-0001](./adr/0001-architectural-authority-and-knowledge-lifecycle.md)
  (how approval works),
  [ADR-0003](./adr/0003-wayfinder-scope-authority-and-views.md) (what
  Wayfinder covers),
  [ADR-0004](./adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md)
  (who adapts when a consumer and an intended contract differ),
  [ADR-0005](./adr/0005-problem-space-direction-and-authority-over-meanings.md)
  (the problem-space direction and authority over meanings),
  [ADR-0006](./adr/0006-component-contracts-and-semantic-authority.md)
  (a component owns its technical contract, a domain responsibility the
  meaning),
  [ADR-0007](./adr/0007-core-executes-work-and-consumes-established-governance.md)
  (Core executes work and consumes established governance),
  [ADR-0009](./adr/0009-discover-the-operational-capability-before-its-software-realisation.md)
  (discover the operational capability before its software realisation)
  and
  [ADR-0010](./adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md)
  (a qualified JVM journey on every supported operating system). ADR-0008
  and ADR-0011 are proposed. ADR-0002 is withdrawn. The
  [decision records](./adr/README.md) list the status of each.
- Any other page is a draft until the Architect approves it, as its
  metadata shows. Each page
  carries its status in its metadata, and the site shows it.
- The Architect's stated direction applies from the moment it is given. It
  guides work; it is not approval. Merging, a green check or engineering
  progress approves nothing
  ([ADR-0001](./adr/0001-architectural-authority-and-knowledge-lifecycle.md)
  §2).
- Research pages are evidence, not guidance.

Pages do not repeat this.

## How the parts fit together

The methodology is the guiding principle of the work, not a research note
beside it. Objectives are stated. Expectations and boundaries are explicit.
The applicable governance is known. The people and agents doing the work
choose how to do it, and consequential decisions go to the Architect. These
are not steps in an order.

| | What it is | Where |
|---|---|---|
| **Architectural intent** | What the ecosystem is meant to be and which guarantees must hold. | [Vision](./context/vision.md), [Architecture](./architecture/), [Decision records](./adr/) |
| **Domain collaboration** | How the problem domains work together, including how Undertakings are coordinated and how work is carried out. | [Domain architecture](./architecture/domain/README.md) |
| **Collaboration between initiatives** | Wayfinder, Untangled Kitty, Legacy and Switchyard, Hidden Treasure and Common Ground each keep their own objective, authority and lifetime. They are not stages of one lifecycle. | [Methodology](./context/methodology.md#collaboration-between-initiatives) |
| **Progressive learning** | Each undertaking leaves its commission, findings, review and corrections. Later work builds on them, revises the current pages, and keeps the earlier record as history. | [Where each kind of knowledge lives](#where-each-kind-of-knowledge-lives) |
| **Evidence-informed evolution** | What exists is assessed against the intended architecture before anything is retained, adapted, replaced or retired. Evidence informs and challenges the design; it does not become the design. | [Approach and evolutionary assessment](./handbook/evolutionary-assessment.md) |

Applying the methodology here is a living case study. It does not show that
the methodology is generally effective
([OCDD in practice](./context/methodology-in-practice.md)). The table answers
section 8B of the
[supplementary commission of 2026-12-11](./context/architect-direction-2026-12-11-ocdd.md);
the descriptions are this page's reading.

## Where each kind of knowledge lives

Knowledge is kept by its continuing purpose, not by the undertaking that
produced it. A reader does not need the history to understand the current
architecture.

| To read | What it holds | Where |
|---|---|---|
| **Current understanding** | The architecture as now understood. Pages are rewritten when understanding changes. | [Architecture](./architecture/README.md), [Vision](./context/vision.md), [Glossary](./context/glossary.md) |
| **Candidate designs** | Designs worked out in the open, each with its public discussion. Candidates only; they decide nothing. | [System Design](./design/README.md) |
| **Decisions and rationale** | What was decided, by whom and why. | [Decision records](./adr/README.md) |
| **Open decisions** | The consequential decisions not yet taken, in one worklist. | [Open decisions](./plans/open-decisions.md) |
| **Source records** | Commissions, directions and debriefs, kept as given. | [Source records](./context/founding-sources.md) |
| **Reusable guidance** | How to design, reason with evidence and keep distinctions. | [Design handbook](./handbook/README.md), [Methodology](./context/methodology.md) |
| **History and evidence** | Earlier descriptions, reviews, reconciliation records and observations of existing implementations, kept as written. They explain; they do not bind. | [Research evidence](https://github.com/open-kitty/wayfinder/tree/main/docs/research/), [Changelog](./changelog/) |

An earlier formulation does not keep authority because it was kept
([Historical Calcification](./handbook/failure-patterns.md#historical-calcification)).

## Start here, by reader

A starting point for each of the four
[readers Wayfinder writes for](./context/audience/README.md). It is not a
required order. Read on from wherever is useful.

| If you are | And want | Start at |
|---|---|---|
| New to Spec Kitty ([the Innocent Bystander](./context/audience/innocent-bystander.md)) | To know what it is, and whether to read on | [Vision](./context/vision.md), then the [Methodology](./context/methodology.md), the [Glossary](./context/glossary.md) and the [Architecture](./architecture/README.md) overview |
| Building or extending a component ([the Software Engineer](./context/audience/software-engineer.md)) | A component's responsibilities, and the guarantees it must keep | [Logical architecture](./architecture/logical-architecture.md), the [invariants](./architecture/invariants.md) and the [decision records](./adr/README.md) |
| Reasoning about the whole design ([the Architect, as a reader](./context/audience/architect.md)) | The whole picture, and what is decided, candidate or open | The [Architecture](./architecture/README.md) overview, the [open decisions](./plans/open-decisions.md) and the [source records](./context/founding-sources.md) |
| Maintaining a component or pack ([the Kitty Maintainer](./context/audience/kitty-maintainer.md)) | What is expected of the component, and what is changing | [Logical architecture](./architecture/logical-architecture.md), the [Plans](./plans/README.md) overview and the [Changelog](./changelog/README.md) |

## A compass as well as a map

Wayfinder says where we intend to go and how we intend to get there. It keeps
architectural knowledge and strategic direction in one place. Each component
keeps responsibility for its own engineering, and Wayfinder approves no
operational work. Charter provides the applicable ways of working, and the
human remains in charge. The site is meant to be useful on its own, to people
and to agents, with no integration with Charter.

| Concern | Purpose | Where |
|---|---|---|
| Intended architecture | Describe the destination and its governing constraints. | [Architecture](./architecture/), [Decision records](./adr/) |
| Strategic direction | Explain how we intend to approach that destination and why. | [Strategic direction](./plans/strategic-direction.md) |
| Roadmap | Communicate meaningful increments, dependencies, and learning opportunities. | [Roadmap](./plans/roadmap.md) |
| Component-local design | Establish how individual responsibilities are realised. | Each component's own repository |
| Operational coordination | Organise and execute actual work. | Each component's own tracker and tools |
| Research evidence | Inform and challenge our understanding without acquiring normative authority. | [Research evidence](https://github.com/open-kitty/wayfinder/tree/main/docs/research/) |

The first two columns are the Architect's words
([direction of 2026-12-01](./context/architect-direction-2026-12-01-coherence.md),
section 2). A design dependency is not a mandatory phase gate: "Wayfinder
should be a compass, not a railway track."

## Four different things

| | Where |
|---|---|
| **How we design** | The [design handbook](./handbook/) |
| **What we have designed** | [Architecture](./architecture/), with the vision, principles and glossary in [Context](./context/) and the open decisions in [Plans](./plans/) |
| **What we have decided** | The accepted [decision records](./adr/) |
| **What we have observed** | [Research evidence](https://github.com/open-kitty/wayfinder/tree/main/docs/research/): records and findings about existing implementations |

## Where to go next

| To find | Go to |
|---|---|
| What Spec Kitty is for | [Vision](./context/vision.md) |
| How Wayfinder works: the methodology | [Methodology (OCDD)](./context/methodology.md), [OCDD in practice](./context/methodology-in-practice.md) |
| Undertakings, coordination arrangements, Work Packages and attempts | [Undertakings and coordination](./architecture/domain/undertakings-and-coordination.md), [Work Packages, attempts and contributions](./architecture/domain/work-packages-and-execution.md) |
| Earlier descriptions and how the current understanding came about | [Research evidence](https://github.com/open-kitty/wayfinder/tree/main/docs/research/), starting with the [record of the reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md) |
| The logical responsibilities | [Logical architecture](./architecture/logical-architecture.md) |
| Who is the authority for each operational fact, and worked collaborations | [Information ownership](./architecture/domain/information-ownership.md) |
| What an arrangement declares it provides | [Arrangement statements](./architecture/arrangement-statements.md) |
| The three views and the reading order | [Architecture](./architecture/README.md) |
| What we work on first, and in which order | [Strategic direction](./plans/strategic-direction.md), [Roadmap](./plans/roadmap.md) |
| Candidate designs and where to discuss them | [System Design](./design/README.md) |
| The decisions still open | [Open decisions](./plans/open-decisions.md), the one worklist |
| Which statements are decided, candidate or open | [Standing of statements](./architecture/README.md#standing-of-statements) |
| The Architect's rulings of 29 November on the strategic design | [Rulings and remaining uncertainties](./plans/strategic-design-conflicts.md) (retired, kept as history) |
| What a term means | [Glossary](./context/glossary.md) |
| The Architect's directions and the founding records, as given | [Source records](./context/founding-sources.md) |
| How this repository is protected and validated | [Operations](./operations/) |
| What changed, and when | [Changelog](./changelog/) |

## How to read a page

**Scope.** "Wayfinder describes the intended architecture, its quality
attributes, invariants, guarantees, and design direction. It is not a
repository for comprehensive descriptions of existing implementations."
([the Architect's response of 2026-11-29](./context/architect-response-2026-11-29-strategic-design.md),
section 4). Three kinds of knowledge follow from that:

| Kind | Where |
|---|---|
| Ratified architectural intent | The accepted [decision records](./adr/README.md), listed under [Status](#status), and any page the Architect has approved as architectural intent (not source records or changelog entries, whose approval says they are faithful records) |
| Candidate architectural intent | Draft pages of [Context](./context/), [Architecture](./architecture/) and [Plans](./plans/), and any proposed [decision record](./adr/) |
| Historical observations and implementation evidence | Kept apart from guidance, under [Research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md#how-this-sits-with-adr-0003). The architecture recovery investigation stays in the Spec Kitty repository and is [linked from here](./architecture/observed-implementation.md). |

**View and authority.** Each page states its view (domain decomposition,
bounded contexts, logical architecture) and its authority (candidate or
ratified), as
[ADR-0003](./adr/0003-wayfinder-scope-authority-and-views.md) requires.

**Sources.** Source records, [Operations](./operations/) and the
[Changelog](./changelog/) hold no architectural knowledge. Where two sources
differ, the page says so. It does not reconcile them unless the Architect has
ruled. Where the Architect has ruled, the current page states the ruling
directly and links the earlier wording, instead of keeping both as equally
current.

## Sources

- The founding sources are four records, each pinned to a revision. They are
  listed with the Architect's later directions and the design proposals in
  [source records](./context/founding-sources.md).
- Convention: Doc Kitty
  [`docs/context/convention.md`](https://github.com/open-kitty/doc-kitty/blob/349610bd6e1da1c7b13dde281c1c0b6f3bd7d01a/docs/context/convention.md)
  at commit `349610b` (Doc Kitty v0.10.0).
- Historical evidence: the architecture-recovery investigation in
  [`open-kitty/spec-kitty`](https://github.com/open-kitty/spec-kitty/tree/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28)
  at commit `b77416b`. It is evidence, not design, and it stays there.

## Contributing

See [CONTRIBUTING.md](https://github.com/open-kitty/wayfinder/blob/main/CONTRIBUTING.md) for issues, proposals and approval.
