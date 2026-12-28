---
title: Architectural inception brief
description: The operator's brief of 2026-11-29 for Wayfinder's architectural inception, with the repository conventions that accompanied it, kept as a source record.
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [founding-baseline, source-record]
related:
  - context/founding-sources
  - context/inception-dossier
  - adr/0002-founding-logical-architecture
---

# Architectural inception brief

> [!NOTE]
> **Source record.** The brief the operator gave for Wayfinder's inception on
> 29 November 2026, in two parts: the mission and the repository conventions.
> The text is the operator's, unchanged, except that headings are moved down so that
> they fit under this page's title (two levels in Part 1, one in Part 2). This page is not edited to
> track later decisions. It is one of the
> [founding source records](./founding-sources.md): a source of intent, not
> ratified architectural knowledge.

> [!NOTE]
> **Repointed on 16 December 2026** (this note added on 28 December 2026).
> When the repositories moved to the `open-kitty` organisation, references to
> the `spec-kitty` organisation inside the quoted text were changed to
> `open-kitty`, in commit `73e3063`
> ([changelog](../changelog/2026-12-16-open-kitty-org-move.md)). Where the text
> now reads `open-kitty` in a repository reference or address, it read
> `spec-kitty` before. That commit changed nothing else in the quoted text.

## Part 1: the mission

### Mission: Wayfinder architectural inception

**Repository:** https://github.com/open-kitty/wayfinder

**Objective:** Establish the initial, navigable architectural knowledge base of the Spec Kitty ecosystem using Doc Kitty conventions.

This is a documentation and architectural-knowledge task. It does not authorise architectural decisions, implementation changes, service integrations, or changes to component-owned contracts.

#### Source authority

Use the repository's existing README as the public statement of purpose and the architectural direction below as the founding design baseline.

Follow the Doc Kitty documentation convention, particularly:

https://github.com/open-kitty/doc-kitty/blob/main/docs/context/convention.md

Use the completed architecture-recovery investigation as **reference evidence**, not as the source of the intended design.

Do not assemble the target architecture from historical code, tests, ADRs, tracker issues, or remediation proposals.

Do not automatically mark newly authored design records as approved. Explicit architectural approval belongs to the human in charge.

#### Founding architectural direction

##### Vision

Spec Kitty is a domain-agnostic system for effective work coordination and execution.

Software development is a supported application, not the defining domain. Other domains, such as research, writing, organisational work, and personal projects, must be expressible without changing the fundamental coordination model.

**Coordinate through contracts. Collaborate through events. Specialise through configuration.**

##### Logical responsibilities

Document these seven logical boundaries. Do not prematurely equate them with packages, deployable services, or repositories.

| Responsibility | Purpose |
|---|---|
| Mission Engine | Coordinate work, interpret configured lifecycles, evaluate progression and fulfilment. |
| Charter | Define applicable governance, doctrine, mission types, lifecycle definitions, guards, and executable assets. |
| Events | Provide authoritative event history, communication contracts, projections, and state readouts. |
| Workspace Infrastructure | Supply configurable persistence, isolation, versioning, and integration mechanics. Git is the reference provider, not an intrinsic domain requirement. |
| Harness Adaptation | Translate applicable instructions and capabilities into supported, harness-native forms. |
| Execution Providers | Perform delegated work and report outcomes according to their capabilities and authorisation. |
| Presentation | Expose context, intent, progress, decisions, and interaction without creating a competing domain model. |

##### Coordination semantics

The Mission Engine is a generic interpreter of configuration-defined state machines.

It must not intrinsically know software-development phases, the names of lifecycle states, or a predetermined hierarchy of projects, epics, and tasks.

Charter determines the applicable mission definition, transition requirements, guards, and assets.

Assets may represent prompts, commands, or other supported execution definitions. Separate the expressive capability of a contract from provider support, deployment permissions, and governance authority.

Execution can be mediated through Events: requests and correlated outcomes are recorded or communicated; outcomes become evidence for evaluating progression. Event-mediated does not automatically mean a new broker, daemon, queue, or scheduler.

A work package may delegate fulfilment to a child Mission. Recursive composition must not require special engine entities for every organisational level. Presentation can choose terminology and hierarchy without changing underlying coordination semantics.

The authoritative record of Mission progression belongs in the event model; reconstructed views must not become competing authoritative state stores.

##### Architectural authority

Wayfinder maintains ecosystem-level architectural intent, quality attributes, invariants, acceptance criteria, and responsibility allocations.

Component repositories retain authority over their own contracts and internal design.

Wayfinder must not become a runtime dependency, code-level dependency, or mandatory build dependency.

Architectural expectations may be distributed to components with identifiers and revision provenance. Distribution alone does not grant approval.

Distinguish approved current architecture, intended architecture, observed implementation, and unapproved proposals.

##### Quality attributes for initial consideration

Record candidates covering modularity, orthogonality, independent evolvability, interoperability, integrity, recoverability, observability, composability, adaptability, testability, usability, adoptability, and enjoyability.

Preserve deliberate friction where judgement, safety, or governance requires a stop. Do not optimise indiscriminately for fewer interactions.

Treat quality attributes as candidates requiring architectural review, not as automatically ratified requirements.

##### Candidate acceptance scenarios

Capture these as proposed acceptance scenarios rather than already satisfied Product Promises:

1. Add a non-software Mission type by configuration without modifying the engine.
2. Change a mission lifecycle without altering engine semantics.
3. Delegate work-package fulfilment recursively to a child Mission.
4. Recover pending progression from authoritative events after interruption.
5. Introduce a different presentation surface without a new authoritative state model.
6. Change the workspace storage arrangement without changing coordination semantics.
7. Run a straightforward Mission on the reference Git provider without requiring an operator to manipulate Git directly.
8. Refuse unsupported or unauthorised execution semantics explicitly instead of silently degrading them.

#### Documentation structure

Follow Doc Kitty's actual convention rather than inventing a second taxonomy.

Start with a small, curated documentation tree:

- `docs/README.md` as the Doc Kitty root index.
- `docs/context/` for vision, purpose, principles, and terminology.
- `docs/architecture/` for logical boundaries and the explicitly evidenced current architectural baseline.
- `docs/plans/` for intended evolution and unresolved architectural decisions.
- `docs/adr/` for architectural decisions, initially proposed rather than implicitly accepted.

Locate quality attributes, invariants, and acceptance criteria within that convention, using clear cross-references rather than duplicate normative copies.

Apply Doc Kitty metadata correctly: title, description, document status, updated date, type, and kind as applicable. Use `draft` for documents awaiting architectural approval.

Do not create empty sections, placeholder ADRs, speculative APIs, or a full deployment stack simply to complete a directory template.

Retain the public README, licence, and existing banner. Improve navigation where necessary.

#### Architectural assurance

Distinguish intended guarantees from historical tests and mechanisms.

The existing investigation inferred 41 guarantees from tests; none was ratified. They are input evidence, not an automatically approved catalogue.

Do not import them wholesale. Record their provenance and expose genuine gaps for later architectural consideration.

#### Deliverables

Return a focused pull request containing:

1. The Doc Kitty-compatible founding documentation tree.
2. A clear logical architecture and Mermaid diagrams.
3. A proposed quality attribute and architectural invariant register.
4. Candidate acceptance scenarios.
5. An explicit approval and authority proposal, clearly marked as unapproved.
6. A concise list of genuine architectural decisions needed next.

Validate links, frontmatter, Markdown, and diagrams using available Doc Kitty tooling.

Do not introduce a mandatory hosted documentation service or external runtime dependency just to publish the initial Markdown.

Do not change the release tooling, Charter, Events, Core/CLI, or their contracts.

Do not create a separate architecture approval mechanism outside the intended Wayfinder knowledge lifecycle.

#### Delivery policy

Work on a feature branch and open a PR against `main`.

Do not self-approve architectural proposals or merge them without the human in charge's decision.

Use the existing README and the founding direction above as the source of architectural intent.

Use historical reports to challenge assumptions and identify obstacles, **not to dictate the design**.

**Success means a coherent architectural starting point that can be reviewed and evolved, not an exhaustive reconstruction of the existing ecosystem.**

A compass, not another fucking railway track.

## Part 2: repository conventions

### Repository contribution and issue conventions

Establish a lightweight issue taxonomy appropriate for an architectural knowledge repository.

Create GitHub issue forms under `.github/ISSUE_TEMPLATE/` for:

- Architectural proposal
- Architectural decision
- Quality attribute and guarantee
- Architectural deviation
- Architectural question
- Knowledge maintenance

Use orthogonal label families:

- `type:` — proposal, decision, guarantee, deviation, question, maintenance.
- `area:` — mission-engine, charter, events, workspace, harness, execution, presentation, ecosystem, wayfinder.
- `needs:` — clarification, evidence, dialectic, decision, reconciliation.
- `impact:` — local, cross-boundary, systemic.
- Standalone labels: blocked, deferred.

Apply consistent colours within each family. Automatically assign the corresponding type label through each issue form.

Keep issue forms concise. Require sufficient context to understand the issue, but do not require contributors to provide a solution, exhaustive analysis, or artificial evidence.

Retain the ability to submit blank issues for unanticipated concerns.

Document the distinction between:

- An issue requesting architectural consideration.
- A proposed architectural knowledge artefact.
- An explicitly approved architectural knowledge artefact.
- Implementation work delegated to a component repository.

An issue label, closed issue, or merged pull request does not independently confer architectural authority.

Architectural deviations are not automatically defects. Their disposition may involve implementation changes, architectural revision, or explicit acceptance.

Inspect existing repository labels before introducing the taxonomy. Avoid duplicates and do not delete labels in active use without approval.

Include the issue forms and contribution guidance in the inception PR. Return a proposed label manifest and a simple, idempotent means of applying it. Do not create speculative backlog issues or modify organisation-wide settings.

Do not introduce a new workflow engine, mandatory issue-state machine, or custom automation framework for managing architectural discussions.

## What accompanied the brief and is not a founding source

The session that ran the inception also received process guidance from the
coordinator of the earlier investigation: how to follow the Doc Kitty
convention, how to cite the investigation as evidence, and the names "the
legacy release (4.0.0)" and "the successor (5.0)", which record operator rulings
of 2026-11-29 held in the Spec Kitty core repository
([rulings R1 to R5](https://github.com/open-kitty/spec-kitty/blob/main/docs/reports/architecture-recovery-assessment/2026-11-28/direction/rulings-2026-11-29e.md)).
That guidance was stated to be subordinate to the brief. It carries no
architectural intent and is not reproduced here.
