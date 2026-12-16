---
title: Strategic domain decomposition proposal
description: The Architect and [an adviser]'s proposal of 2026-11-29 for Wayfinder's strategic domain decomposition, draft and not ratified, kept as a source record.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [source-record, strategic-design]
related:
  - context/founding-sources
  - context/strategic-domain-design-brief
  - ref: plans/strategic-design-conflicts
    note: Ruling C-05 keeps this record, a design proposal, separately identifiable from the founding source records.
---

# Strategic domain decomposition proposal

> [!NOTE]
> **Source record.** The design discussion companion "Wayfinder: Strategic
> domain decomposition", supplied by the Architect on 29 November 2026 and
> co-authored by the Architect and [an adviser]. It is marked "Draft — not ratified".
> The text is unchanged, except that headings are moved down one level so that
> they fit under this page's title; the Mermaid and text fences are as supplied.
> The transcribed text is not edited to track later decisions. Under the
> Architect's ruling C-05 of 2026-11-29
> ([response](./architect-response-2026-11-29-strategic-design.md), section 3)
> this record is an architectural design proposal, kept separately identifiable
> from the founding source records; it is not a founding source, and "A
> proposal does not acquire authority merely through inclusion in the
> repository." It is listed among the [source records](./founding-sources.md#architectural-design-proposals)
> as a design proposal. The PDF that accompanied the proposal is not committed.
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

## Wayfinder: Strategic domain decomposition

**Design discussion companion | 29 November 2026 | Draft — not ratified**

### 1. Purpose and perspectives

Establish the domains of knowledge and behaviour underlying Spec Kitty before elaborating component contracts. The seven logical responsibilities are not automatically seven bounded contexts. A domain is not necessarily a component, repository or deployable service.

Distinguish three traceable perspectives without imposing a one-to-one relationship:

- **Domain decomposition (problem space):** concerns existing independently of implementation.
- **Bounded contexts (semantic boundaries):** where particular concepts, rules and models apply.
- **Logical architecture (solution space):** responsibilities fulfilling those concerns.

Reference: [DDD Crew Bounded Context Canvas](https://github.com/ddd-crew/bounded-context-canvas). Adapt its purpose, strategic classification, domain roles, communication, terminology, business rules, assumptions, verification metrics and open questions. Core Domain Charts and Domain Message Flow Modelling are complementary techniques.

### 2. Candidate domain map

The overarching domain is **collaborative work coordination**.

| Classification | Candidate domain | Concern |
|---|---|---|
| Core | Work coordination | Progression, dependencies, delegation |
| Core | Work definition | Objectives, lifecycles, activities |
| Core | Governance | Authority, constraints, permissions |
| Core | Collaborative execution | Assignment, collaboration, outcomes |
| Supporting | Work context | Resources, artefacts, knowledge |
| Supporting | Operational awareness | Progress, evidence, intervention |
| Generic capability | Information persistence | Durable information |
| Generic capability | Message transport | Communication infrastructure |
| Generic capability | Version management | Revision management |
| Generic capability | Execution infrastructure | Execution facilities |

Git, CLI, harnesses, event buses and services are solution mechanisms; software development is an application domain. None is intrinsic to collaborative work coordination.

### 3. Candidate domain responsibilities

| Domain | Fundamental question | Primary concepts |
|---|---|---|
| Work coordination | How does work progress coherently? | Mission, state, transition, dependency |
| Work definition | What work is to be undertaken? | Objective, lifecycle, task, activity, deliverable |
| Governance | Under what conditions may work proceed? | Authority, policy, guard, delegation |
| Collaborative execution | Who performs the work, and what happened? | Participant, assignment, execution request, outcome |
| Work context | What information and resources are needed? | Artefact, resource, context, reference |
| Operational awareness | What is happening, and where is intervention needed? | Progress, evidence, impediment, observation |

These are candidate subdomains, not established bounded contexts. Governance and work definition are distinct concerns but may legitimately share a coherent model in Charter. Classifications and boundaries require architectural review.

### 4. Domain-to-responsibility mapping

```mermaid
flowchart LR
    subgraph Problem["Problem space"]
        WC["Work coordination"]
        WD["Work definition"]
        GV["Governance"]
        CE["Collaborative execution"]
        CT["Work context"]
        OA["Operational awareness"]
    end
    subgraph Solution["Logical responsibilities"]
        ME["Mission Engine"]
        CH["Charter"]
        EV["Events"]
        HA["Harness Adaptation"]
        EX["Execution Providers"]
        WS["Workspace Infrastructure"]
        PR["Presentation"]
    end
    WC --> ME
    WD --> CH
    GV --> CH
    GV --> ME
    CE --> ME
    CE --> HA
    CE --> EX
    CE --> EV
    CT --> WS
    CT --> CH
    OA --> EV
    OA --> PR
```

Arrows indicate contributions to addressing a domain, not runtime dependencies or data ownership. Harness Adaptation must not acquire progression authority merely because it generates instructions. Events must not decide permitted transitions merely because it maintains the ledger.

### 5. Wayfinder bounded context canvas

Adapt the DDD Crew canvas with explicit decision authority, exclusions and candidate guarantees. Use consistent Markdown sections; visual canvases should derive from the same source rather than introduce parallel authority.

#### Example: Mission Coordination (draft)

**Purpose:** Enable participants to progress towards a shared objective according to a defined lifecycle, without prescribing the nature of their work.

**Strategic classification:** Core.

**Domain role:** Coordination and progression.

**Owned concepts:** Mission instance, lifecycle state, transition, pending transition, progression, child mission.

**Decision authority:** Determines whether and how a mission may progress according to its governing definition and available evidence.

| Inbound | Outbound |
|---|---|
| Lifecycle definitions | Execution requests |
| Transition requests | Progression decisions |
| Execution outcomes | State change events |
| Authorised interventions | Mission outcomes |

**Explicit exclusions:** Does not define domain-specific lifecycles, execute domain tasks, prescribe storage mechanisms, own presentation, or interpret harness-specific instructions.

**Candidate guarantees:** Domain-independent progression; governing lifecycle respected; recoverable mission state; consistent transition decisions; no competing progression authority.

**Open design questions:** Transition atomicity, pending execution semantics, guard evaluation boundaries, definition versioning, recursive delegation, and recovery.

**Boundary verification:** Introduce an entirely new mission type without modifying the Mission Engine.

### 6. Proposed documentation structure

Adapt to existing Doc Kitty conventions and actual repository structure; do not create competing glossary or architecture sources.

```text
docs/architecture/
  README.md                       Architectural overview
  architectural-principles.md     Cross-cutting direction
  domain-decomposition.md         Problem-space decomposition
  domain-language.md              Concepts and relationships
  context-map.md                  Boundaries and collaboration
  contexts/
    README.md
    _canvas-template.md
    mission-coordination.md
  coordination-semantics.md       Behavioural model
  logical-architecture.md         Logical responsibilities
  responsibility-allocation.md    Domain-to-solution traceability
  quality-attributes.md           Quality expectations
  invariants.md                   Architectural guarantees
  acceptance-scenarios.md         Observable assurance
```

### 7. Revised architectural elaboration model

```mermaid
flowchart TD
    DOM["Domain decomposition<br/>Concerns and ubiquitous language"]
    DEF["Mission definition<br/>Configurable lifecycles and contracts"]
    SEM["Coordination semantics<br/>Transitions, guards, actions and evidence"]
    EXE["Execution and outcomes<br/>Delegation, events and recovery"]
    CTX["Context boundaries<br/>Models, authority and collaboration"]
    LOG["Responsibility allocation<br/>Logical architecture and contracts"]
    ASS["Architectural assurance<br/>Invariants and observable acceptance"]
    DOM --> DEF
    DOM --> CTX
    DEF --> SEM
    SEM --> EXE
    SEM --> CTX
    EXE --> CTX
    CTX --> LOG
    LOG --> ASS
    ASS -. Refine .-> DOM
    ASS -. Refine .-> SEM
```

Principles, quality attributes and established invariants guide all activities. This is a design dependency and prioritisation model, not a mandatory phase-gated process. Assurance informs earlier design; it is not postponed until the end.

### 8. Next steps and authority

The Architect and [an adviser] will work through domain boundaries, terminology and canvas content together. Squads may prepare templates, documentation structure, visual presentation and traceability support, and offer constructive challenge. They must not silently decide the domain model or derive normative design from historical investigation evidence.

Begin the design discussion with: **What exactly is a Mission, independently of the system that coordinates it?**

All decompositions, classifications, canvas content and allocations in this companion are proposals. They do not supersede accepted decisions or authorise implementation. The current repository tree and site rendering have not been re-inspected for this proposal. The Mermaid source requires validation in the actual documentation build.

*Incompleteness is permissible. False claims of completeness are not.*

*A compass, not a railway track.*
