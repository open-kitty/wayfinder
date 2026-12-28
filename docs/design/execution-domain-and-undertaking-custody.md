---
title: "Candidate design: execution domain decomposition and undertaking custody"
description: "A candidate split of work execution, refined by the #180 research: custody of authored material sits within work context, keyed to the Undertaking. Decides nothing."
doc_status: active
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T09:27:36Z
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
  - context/architect-reapproval-2026-12-28-design-article-refinement
  - context/architect-answers-2026-12-28-left-luggage
  - architecture/domain/information-ownership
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
> **Revised to the research, 28 December 2026.** This article now presents
> the candidate as refined by
> [Operation Left Luggage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-left-luggage-2026-12/README.md),
> the research commissioned on wayfinder#180, with the Architect's
> [answers of 28 December 2026](../context/architect-answers-2026-12-28-left-luggage.md)
> to four of its questions. The research is evidence, not direction; what
> the answers settle is marked as such. Everything else here stays a
> candidate.

**Discuss this design** in
[its discussion](https://github.com/orgs/open-kitty/discussions/20), in the
Ideas category of the Open Kitty community discussions. The discussion is
pinned to this article by number, so it stays the article's if the article
is renamed or moved ([design discussions](../operations/design-discussions.md)).
The composition of the first slice is discussed there.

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
    subgraph wc["Work context (Decided seat)"]
      wi["Workspace infrastructure<br/>execution locations;<br/>file system and Git primitives"]
      uc["Undertaking custody<br/>index from identity to authored material;<br/>what is held; Git effects"]
    end
  end
  consumer -- "read-only list and read" --> uc
  oc -. "facts are authoritative; custody holds documents" .-> uc
  ec --> wi
  ha --> ec
  uc -- "uses primitives" --> wi
```

1. **Operational coordination**: interprets lifecycles, evaluates guards
   and decides progression.
2. **Execution capabilities**: what can be done to carry out work.
3. **Harness adaptation**: puts guidance and capabilities into the form a
   particular harness and performer take
   ([harness adaptation](../architecture/logical-architecture.md#harness-adaptation)).
4. **Workspace infrastructure**: execution locations, and the file system
   and Git primitives used in them.
5. **Undertaking custody**: within the work-context concern, the index from
   an Undertaking's identity to its authored working material, and what is
   held of it: discovering it, giving access to it, and keeping it.

**Candidate.** **Custody is not a second authority.** Undertaking custody
does not decide progression and does not hold governance. It answers what
is held for an undertaking, and hands it out or refuses, with the reason.

## As refined by the research

The research proposes five refinements. The Architect's answers confirm the
first three; the last two remain the research's proposals.

| | Refinement | Standing |
|---|---|---|
| R1 | Undertaking custody is a grouping inside the Decided work-context seat, next to custody of contributions and results and to providing places to work. It is not a new domain. | **Confirmed** by the Architect's answer to Q1: "Part of work context". No new domain or responsibility is named. |
| R2 | Keep three identity questions apart: who establishes and answers for an Undertaking's identity (answering for an Undertaking); which identifier the ecosystem addresses by today (`mission_id`, the identifier of one Mission arrangement); and who holds the index from that identifier to the material (work context). | **Confirmed** by the answer to Q2: the Undertaking's own identity, independent of its arrangement. `mission_id` stays today's addressing identifier, Governed Operations are in scope, the creator mints and custody holds the index. |
| R3 | The direction of authority between documents and facts is a question, not a design default. Core today derives Work Package facts from the task documents; Wayfinder treats the documents as derived. | **Confirmed** by the answer to Q3: facts are authoritative. Documents are content held in custody; Work Package identity and standing are coordination's and Events'. Core's present derivation is a deviation, to be resolved through the reconstruction's recorded definitions and facts, not through custody. |
| R4 | Custody's Git effects are not workspace infrastructure's. A commit on a declared ref is at once the revision, the durability and the handing-in: custody's effect. Workspace infrastructure supplies the primitives; custody decides what is kept and where it is published. | **Candidate**, the research's proposal. |
| R5 | Read and list first; publication is the hard part and stays open. A read-only first slice leaves Core's commit router as the custodian of writes, acceptable for a slice that only reads and not as an end state. Concurrent authorship of one document (#163) is the strongest reason to stay read-only. | **Candidate**, the research's proposal. Whether custody later ingests what performers write, or performers write through custody, is open (Q6). |

**The opposed view, kept beside them.** The research's opposed review holds
that no new logical capability is needed until there is a write path or a
second consumer: "responsibilities must earn their existence through the
work they perform". The research agrees that the first slice does not need
one. R1 and its confirmation are consistent with that view: custody is read
as a grouping within a concern that already exists, not as a new
responsibility.

## How it reads against the accepted architecture

**Candidate.** *A reading for discussion, not a mapping that is decided.* The
[ten candidate responsibilities](../architecture/logical-architecture.md#the-responsibilities)
are retained as candidates and "Neither the original seven nor the revised
ten constitute a required decomposition" (**Decided**, Clear Deck
disposition, section 2.6). This design is one way to test them.

| Candidate part | Nearest responsibilities among the ten | What remains to settle |
|---|---|---|
| Operational coordination | *Coordinating work* | Whether lifecycle interpretation and guard evaluation stay together here. |
| Execution capabilities | *Performing work* | Whether capabilities are a part of their own or what *Performing work* draws on. |
| Harness adaptation | *Delivering guidance to the performer* | Already a named concern; whether it also adapts capabilities. |
| Workspace infrastructure | *Providing places to work* | Its primitives only; Git effects stay with custody if R4 holds. |
| Undertaking custody | *Custody of contributions and results*, within work context (R1). Identity stays with *Answering for an Undertaking*; custody holds only the index (R2). | Whether authored working material is a contribution, a result or a third thing. |

**Decided** and bearing on it: custody remains seated within the
[work context](../architecture/domain/work-context.md) concern, and is
distinct from the recording and preservation of operational facts; their
precise allocation is a matter for solution design
([placement, custody and recovery](../architecture/domain/placement-and-lifetimes.md#custody-and-continued-availability)).

## Interaction

**Candidate.** A documented command line with machine-readable output, and
an HTTP API. The compositions compared:

- **(A)** the command line and the HTTP API are both adapters over one
  in-process domain service;
- **(B)** the command line consumes the service through its HTTP client;
- **(D)** a command-line verb with `--json` only: (A) without its HTTP
  adapter.

The research finds (A) suits three of the four situations it compared, and
(B) gains only as a hosted shared service, which is not commissioned. It
proposes (D) as the first step, with the HTTP adapter when spec-kitty-events#455
integrates. It excludes a fourth, (C), consumers reading Git at a ref under a
documented layout: every consumer would re-implement Core's layout, the
knowledge Events was made to give up.

**Open.** The composition and surface of the first slice are, in the
Architect's words, "Undecided yet, pending investigation results,
trade-off, and discussion" on
[discussion #20](https://github.com/orgs/open-kitty/discussions/20) (Q5).

## The first consumer slice

**Candidate, for later design.** List the eligible artefacts of an
undertaking by its identity, and read their content, read-only, refusing
safely. As the research sketches it:

- `list` and `read` by undertaking identity, addressed by `mission_id`
  today, with refs issued by the listing and never host paths;
- eligible means *held* (the undertaking's material, not Events' records
  or workspace-local state), *safe* (no dot segments, no symlinks, no
  credential names) and *kinded* by the recorded definition, never by a
  list of file kinds;
- every answer carries its revision and its source;
- an unknown undertaking, an artefact that is not eligible, one that is
  not held and a place that cannot be reached each get a refusal with its
  reason, never a guess and never an empty answer for an unreachable place.

Whether a non-eligible name may be answered as absent, as Events did, is
open (Q8).

## Hypotheses

Each is a claim the design depends on, with what would refute it and what
the research found.

| Hypothesis | Refuted if | The research |
|---|---|---|
| Consumers can be served by undertaking identity alone, without knowing where material is kept. | A consumer needs a path, a branch or a workspace to find what it shows. | Holds only with a recorded identity index that does not depend on the checked-out branch; Core today finds Missions by walking the working tree. |
| Custody can answer without asking coordination what the work's standing is. | Eligibility of an artefact turns out to depend on progression. | Eligibility comes from the recorded definition; not tested against progression. |
| One custody serves Missions, Governed Operations and other arrangements. | An arrangement's material cannot be listed without arrangement-specific rules. | Governed Operations are in scope (Q2); their Op records are not in the first slice, and where they belong is open (Q9). |
| Workspace infrastructure can be shared by custody and execution without either owning the other. | Custody needs to create or retire workspaces to answer. | Consistent with R4: primitives below, effects with custody. |

## Open questions

The research's remaining questions to the Architect, not answered:

- **Q4.** Does "file-based" mean committed objects at declared refs, with
  identity independent of the checked-out branch, or working-tree files?
- **Q6.** Does custody ingest what performers write in a working place, or
  do performers write through custody?
- **Q7.** For a decision citing an uncommitted artefact, is a content hash
  enough to keep it distinguishable, or must the revision be retained?
- **Q8.** May a non-eligible or credential-named artefact be answered as
  absent?
- **Q9.** Are review narratives, matrices and tracer files custody
  documents or Events facts, and where do Op records belong?
- **Q5**, the composition of the first slice, continues on
  [discussion #20](https://github.com/orgs/open-kitty/discussions/20).

They are on the worklist, under the
[questions left by Operation Left Luggage](../plans/open-decisions.md#questions-left-by-operation-left-luggage).
Also open:

- Is authored working material a contribution, a result, or neither, in
  the terms of [placement, custody and recovery](../architecture/domain/placement-and-lifetimes.md)?
- Where Mission artefacts live relative to the event ledgers
  ([wayfinder#164](https://github.com/open-kitty/wayfinder/issues/164)).
  The research argues against moving them first: the defects are in how
  material is found, not where it is stored.
- Whether a Git and persistence library shared across repositories is
  warranted
  ([wayfinder#165](https://github.com/open-kitty/wayfinder/issues/165)).
  The research finds the need inside Core only.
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
- [The Architect's answers of 28 December 2026](../context/architect-answers-2026-12-28-left-luggage.md)
  to Q1, Q2, Q3 and Q5.
- Research evidence, in the repository and not published on the site:
  [Operation Left Luggage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-left-luggage-2026-12/README.md)
  ([debrief](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-left-luggage-2026-12/debrief.md),
  sections 7 to 11),
  [Operation Switchyard](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md),
  [Operation Afterimage](https://github.com/open-kitty/wayfinder/tree/main/docs/research/operation-afterimage-2026-12),
  [Operation Crossroads](https://github.com/open-kitty/wayfinder/tree/main/docs/research/operation-crossroads-2026-12).
- [ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md),
  [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md),
  [ADR-0009](../adr/0009-discover-the-operational-capability-before-its-software-realisation.md).
