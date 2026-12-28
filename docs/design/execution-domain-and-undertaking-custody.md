---
title: "Candidate design: execution domain decomposition and undertaking custody"
description: "A candidate five-part split of work execution, including undertaking custody: an undertaking's identity and authored material, readable by consumers. Decides nothing."
doc_status: active
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T09:15:15Z
updated: 2026-12-28T00:00:00Z
type: Architecture
kind: Explanation
tags: [design-studio, candidate, custody, execution, work-context, undertaking]
related:
  - design
  - operations/design-discussions
  - architecture/logical-architecture
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/work-context
  - architecture/domain/undertakings-and-coordination
  - adr/0006-component-contracts-and-semantic-authority
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0009-discover-the-operational-capability-before-its-software-realisation
  - context/architect-approval-2026-12-28-design-studio
feedback:
  comments:
    number: 20 # its discussion in the Ideas category of the org hub
---

# Candidate design: execution domain decomposition and undertaking custody

*Architecture: design studio; logical decomposition. Candidate.*

> [!IMPORTANT]
> **Candidate design, not accepted architecture.** This article presents a
> direction that was endorsed on 28 December 2026 *for further design only*
> ([wayfinder#180](https://github.com/open-kitty/wayfinder/issues/180)). It
> allocates nothing to a component, commissions no implementation and
> decides nothing. The accepted architecture is in the
> [logical architecture](../architecture/logical-architecture.md) and
> [placement, custody and recovery](../architecture/domain/placement-and-lifetimes.md).

> [!NOTE]
> **Research update, 28 December 2026.** The research commissioned on
> wayfinder#180,
> [Operation Left Luggage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-left-luggage-2026-12/README.md)
> refines this candidate. Among its findings:
> undertaking custody is largely the holding part of the Decided
> [work context](../architecture/domain/work-context.md) concern;
> `mission_id` identifies one Mission arrangement, not the Undertaking; it
> proposes refinements R1 to R5, with an opposed dissent ("no new
> capability yet"), and a read-only command-line first slice before any
> HTTP adapter. Of its nine questions to the Architect, three are
> answered
> ([answers of 28 December 2026](../context/architect-answers-2026-12-28-left-luggage.md)):
> custody is part of the work-context concern, with no new domain (Q1);
> undertaking identity is the Undertaking's own, not `mission_id` (Q2);
> operational facts are authoritative over documents (Q3). The first
> slice's composition (Q5) stays open and is discussed on
> [discussion #20](https://github.com/orgs/open-kitty/discussions/20). The
> other five are open. This article is to be revised to the refined
> candidate in a later change; until then, read it together with that
> research.

**Discuss this design** in
[its discussion](https://github.com/orgs/open-kitty/discussions/20), in the
Ideas category of the Open Kitty community discussions. The discussion is
pinned to this article by number, so it stays the article's if the article
is renamed or moved ([design discussions](../operations/design-discussions.md)).

## The question

Where should an undertaking's authored working material, such as a
Mission's specification, plan, tasks and reviews, be discovered, accessed
and held? Through which interface do consumers read it? And how should the
responsibilities that today resolve the Target, Contribution and
Coordination destinations, execution workspaces and artefact locations be
divided?

## Why now

A real consumer needs it.
[spec-kitty-events#455](https://github.com/open-kitty/spec-kitty-events/issues/455)
describes a desktop app and a loopback dashboard that show a Mission's
specification, plan, tasks and reviews in a read-only viewer. The Events
13 cut removed the read service's artefact routes, deliberately: they
serve no record of the status log. A user interface that may read only
through published contracts now has no way to show those documents. The
consumer accepts any home for the capability.

*Evidence, not direction.* This shows a needed capability. It is not a
reason to give Events back its knowledge of Core's file system: the record
keeps operational facts, not the material the work produced
([logical architecture](../architecture/logical-architecture.md#the-responsibilities),
*Operational record*).

## The candidate decomposition

**Candidate.** A logical decomposition to validate. Each part is a
responsibility, not a service, a process or a repository.

```mermaid
flowchart LR
  consumer["Consumers<br/>(dashboard, desktop app, agents)"]
  subgraph execution["Execution domain (candidate)"]
    oc["Operational coordination<br/>interpret lifecycles, evaluate guards,<br/>decide progression"]
    ec["Execution capabilities"]
    ha["Harness adaptation"]
    wi["Workspace infrastructure<br/>execution locations,<br/>scoped file system and Git operations"]
    uc["Undertaking custody<br/>identity; discovery, access and<br/>custody of authored working material"]
  end
  consumer -- "CLI (machine-readable) or HTTP API" --> uc
  oc -. "reads what is held; decides nothing for custody" .-> uc
  ec --> wi
  ha --> ec
  uc --> wi
```

1. **Operational coordination**: interprets lifecycles, evaluates guards
   and decides progression.
2. **Execution capabilities**: what can be done to carry out work.
3. **Harness adaptation**: puts guidance and capabilities into the form a
   particular harness and performer take
   ([harness adaptation](../architecture/logical-architecture.md#harness-adaptation)).
4. **Workspace infrastructure**: execution locations, and scoped file
   system and Git operations in them.
5. **Undertaking custody**: an undertaking's identity, and the discovery,
   access and custody of its authored working material.

**Candidate.** **Custody is not a second authority.** Undertaking custody does not decide
progression and does not hold governance. It answers what is held for an
undertaking, and hands it out or refuses, with the reason.

## How it reads against the accepted architecture

**Candidate.** *A reading for discussion, not a mapping that is decided.* The
[ten candidate responsibilities](../architecture/logical-architecture.md#the-responsibilities)
are retained as candidates and "Neither the original seven nor the revised
ten constitute a required decomposition" (**Decided**, Clear Deck
disposition, section 2.6). This design is one way to test them.

| Candidate part | Nearest responsibilities among the ten | What the discussion should settle |
|---|---|---|
| Operational coordination | *Coordinating work* | Whether lifecycle interpretation and guard evaluation stay together here. |
| Execution capabilities | *Performing work* | Whether capabilities are a part of their own or what *Performing work* draws on. |
| Harness adaptation | *Delivering guidance to the performer* | Already a named concern; whether it also adapts capabilities. |
| Workspace infrastructure | *Providing places to work* | Whether scoped Git operations belong here or with custody of the Target. |
| Undertaking custody | *Custody of contributions and results*, and the identity half of *Answering for an Undertaking* | Whether authored working material is a contribution, a result or a third thing, and whether identity belongs with custody at all. |

**Decided** and bearing on it: custody remains seated within the
[work context](../architecture/domain/work-context.md) concern, and is
distinct from the recording and preservation of operational facts; their
precise allocation is a matter for solution design
([placement, custody and recovery](../architecture/domain/placement-and-lifetimes.md#custody-and-continued-availability)).

## Interaction

**Candidate.** A documented command line with machine-readable output, and
an HTTP API. Two compositions are open:

- **(A)** the command line and the HTTP API are both adapters over one
  in-process domain service;
- **(B)** the command line consumes the service through its HTTP client.

*Alternative to both:* a read-only library that consumers link directly.
It would avoid a process, and it would bind each consumer to a file
layout, which is what the Events cut removed.

## The first consumer slice

**Candidate, for later design.** List the eligible artefacts of an
undertaking by its identity, and read their content, refusing safely: an
unknown undertaking, an artefact that is not eligible and one that is not
held each get a refusal with its reason, never a guess.

## Hypotheses

Each is a claim the design depends on, with what would refute it.

| Hypothesis | Refuted if |
|---|---|
| Consumers can be served by undertaking identity alone, without knowing where material is kept. | A consumer needs a path, a branch or a workspace to find what it shows. |
| Custody can answer without asking coordination what the work's standing is. | Eligibility of an artefact turns out to depend on progression. |
| One custody serves Missions, Governed Operations and other arrangements. | An arrangement's material cannot be listed without arrangement-specific rules. |
| Workspace infrastructure can be shared by custody and execution without either owning the other. | Custody needs to create or retire workspaces to answer. |

## Open questions

- Is authored working material a contribution, a result, or neither, in
  the terms of [placement, custody and recovery](../architecture/domain/placement-and-lifetimes.md)?
- Where do Mission artefacts live relative to the event ledgers
  ([wayfinder#164](https://github.com/open-kitty/wayfinder/issues/164))?
- Does a shared Git and persistence library serve workspace infrastructure
  and custody both
  ([wayfinder#165](https://github.com/open-kitty/wayfinder/issues/165))?
- Composition (A) or (B), and does the choice matter before a second
  consumer exists?
- ADR-0009 recommends realising a capability first with an agent, guidance
  and existing tools. What would that first realisation of the slice be?

## What this is not

Not an implementation, an extraction, a new service or a prerequisite for
any release. The work commissioned on wayfinder#180 is design and research
only.

## Sources

- [wayfinder#180](https://github.com/open-kitty/wayfinder/issues/180): the
  question and the candidate direction of 28 December 2026.
- [spec-kitty-events#455](https://github.com/open-kitty/spec-kitty-events/issues/455):
  the consumer evidence.
- Research evidence, in the repository and not published on the site:
  [Operation Switchyard](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md),
  [Operation Afterimage](https://github.com/open-kitty/wayfinder/tree/main/docs/research/operation-afterimage-2026-12),
  [Operation Crossroads](https://github.com/open-kitty/wayfinder/tree/main/docs/research/operation-crossroads-2026-12).
  The investigation of current Core main commissioned on wayfinder#180,
  [Operation Left Luggage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-left-luggage-2026-12/README.md),
  is summarised in the research update above.
- [ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md),
  [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md),
  [ADR-0009](../adr/0009-discover-the-operational-capability-before-its-software-realisation.md).
