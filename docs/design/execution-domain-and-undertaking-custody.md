---
title: "Candidate design: execution domain decomposition and undertaking custody"
description: "A candidate design for a persistent execution service: execution and undertaking custody kept distinct, read-only custody first, Core's CLI as a consumer. Decides nothing."
doc_status: active
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
updated: 2026-12-31T00:00:00Z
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
  - context/architect-approval-2026-12-30-execution-service
  - context/architect-answers-2026-12-28-left-luggage
  - context/architect-disposition-2026-12-30-execution-service
  - context/architect-clarifications-2026-12-29-retirement-compatibility-reachability
  - architecture/domain/information-ownership
feedback:
  comments:
    number: 20 # its discussion in the Ideas category of the org hub
---

# Candidate design: execution domain decomposition and undertaking custody

*Architecture: design studio; logical decomposition. Candidate.*

> [!IMPORTANT]
> **Candidate design, not accepted architecture.** The Architect has set a
> direction for this design
> ([30 December 2026](../context/architect-disposition-2026-12-30-execution-service.md)).
> The design itself is a candidate: it allocates nothing to a component,
> commissions no implementation and is no prerequisite of a release or of the
> current Core cutover. The accepted architecture is in the
> [logical architecture](../architecture/logical-architecture.md) and
> [placement, custody and recovery](../architecture/domain/placement-and-lifetimes.md).

> [!NOTE]
> **Revised on 30 December 2026.** The earlier version recommended a verb in
> Core's command line as the first step. That sequence is superseded; what
> it said is kept under
> [the superseded sequence](#the-superseded-sequence). The research behind it,
> [Operation Left Luggage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-left-luggage-2026-12/README.md),
> stays as evidence.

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

## What has which standing

| Standing | What | Where |
|---|---|---|
| **Intended architecture** | A persistent operational execution service. Execution and undertaking custody are distinguished responsibilities. Core's CLI is a consumer of the service. | [The direction](#the-direction) |
| **Preferred direction** | Extract responsibilities step by step, rather than repair the incumbent first. Favoured "where practical". | [Extraction as remediation](#extraction-as-remediation) |
| **Proposed first increment** | A read-only custody capability. Endorsed as sensible; not commissioned. | [The first increment](#the-first-increment) |
| **Remaining design choices** | Language, repository, topology, revision semantics, identity, and what follows from them. | [Open questions](#open-questions) |
| **Empirical evidence** | What was measured or read in today's software. | [Evidence](#evidence) |

## The direction

**Decided** in direction by the Architect, with the Navigator and the
Custodian, as relayed
([disposition of 30 December 2026](../context/architect-disposition-2026-12-30-execution-service.md),
section 2):

- "The intended direction remains a persistent operational execution service,
  with clearly distinguished execution and undertaking custody
  responsibilities."
- "Core's CLI is itself an intended consumer of the execution service."
- The need does not wait for another external consumer. "Our existing human,
  agent and harness interactions already establish a need for operational
  execution capabilities." Ocelle Studio "supplies additional consumer
  requirements rather than the sole justification".
- Custody need not be embedded in the incumbent CLI first.

**Candidate**, this page's reading: the direction says where the capability is
offered, not who holds which decision. The operational decision stays with
operational coordination, today Core
([transition authority](../architecture/domain/operational-coordination.md#transition-authority)).
Charter still supplies definitions and governance, and Events still records
facts and owns their persistence. The service takes over neither.

**Decided** by the Architect on 30 December 2026
([source record](../context/architect-approval-2026-12-30-execution-service.md)):
the service is Core's own executor made persistent, not a component beside
Core. Core keeps the execution of work and the operational decision on
transitions
([who owns what](../architecture/logical-architecture.md#who-owns-what-in-the-ecosystem);
[ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md)),
now offered as a service, and its CLI becomes a client of it. A later split
stays possible. Whether undertaking custody is offered by the same service is
not settled by this: it falls under deployment topology (ES-3).

### Extraction as remediation

**Decided** in direction (the same disposition, section 3): "untangling the
architecture through the incremental extraction of coherent capabilities" is
favoured, "where practical", over untangling all of it first. "Extract
responsibilities, establish explicit execution context and contracts, migrate
their consumers, and retire displaced implementation paths."

**Candidate**, this page's reading of that sentence, for each capability:

1. Name the responsibility, and the guarantees that go with it.
2. Give it an explicit execution context and a contract. Nothing is inferred
   from the directory a command ran in or from what the process did before.
3. Move its consumers to the contract, Core's CLI among them.
4. Retire the path it displaces, in the
   [order the Architect clarified](../context/architect-clarifications-2026-12-29-retirement-compatibility-reachability.md#1-retirement-order):
   what competes for authority goes before the transfer or together with it.

"Extract responsibilities, not merely code." Two ways to get it wrong are
named: reproducing "incumbent implementation assumptions inside a service",
and an "extensive preliminary renovation of machinery we intend to retire".
Integrity checks, freshness guarantees and concurrency semantics are kept.
Independent fixes in Core stay worthwhile whatever happens to the service
([Core issue 8725](https://github.com/open-kitty/spec-kitty/issues/8725)).

## The candidate decomposition

**Candidate.** A logical decomposition to validate. Each part is a
responsibility, not a service, a process or a repository. The execution
service would offer the operational execution capabilities inside the box.
Whether it also offers undertaking custody, and whether as one deployable or
several, is open (ES-3).

```mermaid
flowchart LR
  subgraph consumers["Consumers"]
    cli["Core's CLI"]
    ah["People, agents<br/>and harnesses"]
    os["Ocelle Studio and<br/>other interfaces"]
  end
  subgraph execution["Execution domain (candidate)"]
    subgraph ox["Operational execution"]
      oc["Operational coordination<br/>interpret lifecycles, evaluate guards,<br/>decide progression"]
      ec["Execution capabilities"]
      ha["Harness adaptation"]
    end
    subgraph wc["Work context (Decided seat)"]
      uc["Undertaking custody<br/>index from identity to authored material;<br/>what is held; Git effects"]
      wi["Workspace infrastructure<br/>execution locations;<br/>file system and Git primitives"]
    end
  end
  charter["Charter<br/>definitions and governance"]
  events["Events<br/>facts and their persistence"]
  ah --> cli
  cli -- "operate" --> oc
  ah -- "operate" --> oc
  cli -- "list and read" --> uc
  os -- "list and read" --> uc
  oc --> ec
  ha --> ec
  ec --> wi
  uc -- "uses primitives" --> wi
  charter -- "supplies definitions" --> oc
  oc -- "decided facts" --> events
```

*Arrows are collaborations, not calls or transports. Consumers read status
and history from Events, not through custody; that arrow is left out.*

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

**The opposed view, kept beside them.** The research's opposed review held
that no new logical capability is needed until there is a write path or a
second consumer: "responsibilities must earn their existence through the
work they perform". *This page's reading:* the direction of 30 December
removes any wait for a further external consumer before work on the execution
domain goes on. The dissent's other point stands, and the Architect's answer
to Q1 agrees with it: custody is a grouping within a concern that already
exists, not a new one.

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

## How consumers reach it

**Candidate.** One implementation of each responsibility, offered through a
published contract. Core's CLI, like any other consumer, uses the contract. It
keeps no second authoritative implementation behind it.

Wrapping today's CLI in HTTP is not this design. In the resident-process
experiment, `next` failed because Core registers its commands according to the
first invocation the process meets. The disposition concludes that such a
wrapper "would not constitute a meaningful architectural extraction".

A persistent service has costs that a command run on its own does not. A
design has to say:

- how it is started and found, and what works offline;
- what it may keep between requests, and what it checks again immediately
  before a change, since agents edit files and move branches directly;
- how concurrent operations are kept correct;
- how work goes on without compulsory mediation, and without a second
  authority.

### A contrary view, kept

The [local assessment](https://github.com/open-kitty/wayfinder/blob/main/docs/research/execution-service-assessment-2026-12/README.md) shares the first increment and differs in
two ways.

- **Execution.** It advises leaving execution in Core until its rules no
  longer depend on the command line, the current directory and the process,
  and moving the CLI behind a service "only for a reason other than speed": a
  shared host, or work that must outlive the command.
- **The CLI's own reads.** It has the CLI call the custody code directly, in
  process: "The CLI's own reads must keep working with no service running."

The direction makes neither a condition: the CLI is a consumer of the
contract. The second point remains a real question about offline work, held
under ES-3 and ES-8 on the worklist. The obstacle it measured is real all the same: it
is what step 2 of [extraction](#extraction-as-remediation), an explicit
execution context, has to remove, capability by capability.

### The superseded sequence

*Kept as history, not as advice.* Left Luggage compared four compositions:

| | Composition | What the research said | Now |
|---|---|---|---|
| A | The CLI and an HTTP API as adapters over one in-process domain service | Suits three of the four situations compared | Not required as a first stage |
| B | The CLI consumes the service through its HTTP client | Gains only as a hosted shared service | Nearest to the direction, which makes the CLI a consumer. The transport is not decided |
| C | Consumers read Git at a ref under a documented layout | Excluded: every consumer would re-implement Core's layout | Still excluded |
| D | A CLI verb with `--json` only | Recommended as the first step | Superseded as the recommended first step |

Its findings on B are not refuted. A caller that must start a service, with
its ports, tokens and lifecycle, is a real cost for local and offline work,
and is now a question the design has to answer.

## The first increment

**Candidate, for later design.** A read-only custody capability: list the
eligible artefacts of an undertaking by its identity, and read their content,
refusing safely. The disposition endorses it as "a sensible first increment".
As the research sketches it:

- `list` and `read` by undertaking identity, addressed by `mission_id`
  today, with refs issued by the listing and never host paths;
- eligible means *held* (the undertaking's material, not Events' records
  or workspace-local state), *safe* (no dot segments, no symlinks, no
  credential names) and *kinded* by the recorded definition, never by a
  list of file kinds;
- a read is optionally at a revision, which the test below needs; whether
  listing an artefact's revisions belongs to this increment is open (ES-4);
- every answer carries its revision and its source;
- an unknown undertaking, an artefact that is not eligible, one that is
  not held and a place that cannot be reached each get a refusal with its
  reason, never a guess and never an empty answer for an unreachable place.

Whether a non-eligible name may be answered as absent, as Events did, is
open (Q8).

It has a precondition: a recorded index from identity to material that does
not depend on the checked-out branch. Core did not have one when the research
read it ([hypotheses](#hypotheses)).

By the steps of [extraction](#extraction-as-remediation), Core's CLI then reads
through the same contract. Which of its reads move first, and which paths they
displace, is still to be determined. If the callers that find Missions by
walking folders do not move, the increment adds one more way of looking them up
to the six families the research counted.

A test proposed by the local assessment: Ocelle Studio shows a specification,
and an earlier revision of it, from a clone where the Mission's branch is not
checked out.

### What consumers have asked for

*Evidence of need, not a specification.*

**Ocelle Studio** is a desktop app and a web dashboard over spec-kitty
undertakings. It asked in
[spec-kitty-events#455](https://github.com/open-kitty/spec-kitty-events/issues/455)
and gave its requirements in
[discussion #20](https://github.com/orgs/open-kitty/discussions/20#discussioncomment-20836913)
on 28 December 2026. Its viewer showed a Mission's specification, plan, tasks
and reviews until the Events 13 cut removed the routes, deliberately: Events
keeps operational facts, not the material the work produced.

| It asks for | Bears on |
|---|---|
| "an HTTP contract we can pin", with its own launch contract. Any of the homes offered will do; a read-only capability, in Events or as a separate published service, comes first. Events is ruled out by its own scope, as above. | How the capability is offered; ES-3 |
| To name an undertaking and an artefact and have the service find the material. The interface reads no tracking files from disk. | Custody's index by identity |
| A list per undertaking: identifier, kind, media type, size, content hash and revision | The listing |
| One artefact's content, optionally at a revision, as bytes with a media type | Reading |
| An artefact's revisions, with time and the event or commit that produced each, so that reviewers see a document "as it was when a phase was reviewed" | Revision semantics; ES-4 |
| The same token, handshake and health checks as Mission Status, and a jar that works on macOS | Deployment; ES-1 and ES-3 |
| Read-only access. #455 adds caps on size, and distinct refusals for not found, not text, too large, refused path and secret name. #455 asks for decoded text and the later requirements for bytes; which the contract offers is open. | Refusals; reading |

A shared library "alone wouldn't help": it would still have to know the storage
layout. This bears on
[wayfinder#165](https://github.com/open-kitty/wayfinder/issues/165).

**Its offer:** "Happy to test a candidate contract against Studio". A draft
contract for the first increment can therefore be checked with a real consumer
before anything is fixed. No draft exists yet.

These are one consumer's requirements. They inform the contract and do not
settle it: a jar, for example, is that consumer's need, while the
implementation language stays open.

## Hypotheses

Each is a claim the design depends on, with what would refute it and what
the research found.

| Hypothesis | Refuted if | The research |
|---|---|---|
| Consumers can be served by undertaking identity alone, without knowing where material is kept. | A consumer needs a path, a branch or a workspace to find what it shows. | Holds only with a recorded identity index that does not depend on the checked-out branch; Core today finds Missions by walking the working tree. |
| Custody can answer without asking coordination what the work's standing is. | Eligibility of an artefact turns out to depend on progression. | Eligibility comes from the recorded definition; not tested against progression. |
| One custody serves Missions, Governed Operations and other arrangements. | An arrangement's material cannot be listed without arrangement-specific rules. | Governed Operations are in scope (Q2); their Op records are not in the first slice, and where they belong is open (Q9). |
| Core's CLI can be served through the same contract as any other consumer. *Added 30 December 2026.* | The CLI needs a path, a shortcut or a decision that the contract does not offer, so a second authoritative implementation stays. | Not tested. The resident-process experiment kept Core's command layer, and `next` failed in it. |
| Workspace infrastructure can be shared by custody and execution without either owning the other. | Custody needs to create or retire workspaces to answer. | Consistent with R4: primitives below, effects with custody. |

## Open questions

What the direction leaves to design (language, repository, topology, revision
semantics, identity, freshness and concurrency, the order of extraction, how
far work depends on the service) is on the worklist, under
[the execution service](../plans/open-decisions.md#the-execution-service-what-the-direction-leaves-to-design).

The research's remaining questions to the Architect:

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
- **Q5**, the composition of the first slice, is settled in part by the
  direction: it need not start in Core's CLI, and the CLI is a consumer. The rest
  continues on [discussion #20](https://github.com/orgs/open-kitty/discussions/20).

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
  and existing tools, and makes durable software a contextual decision. The
  direction names a persistent service. How the two are read together for the
  first increment is open.

## Evidence

*Observations about today's software, not intended architecture.*

| Observation | Source and limits |
|---|---|
| Repeated commands ran about five to six times faster in a resident process, with about 1 ms of local HTTP transport. `next` failed, because command registration depends on the process's first invocation. | The [local assessment](https://github.com/open-kitty/wayfinder/blob/main/docs/research/execution-service-assessment-2026-12/README.md), sections 4 and 5. One workstation, one small Mission, a throwaway process serving one request at a time. The disposition adds that it "does not establish production readiness or concurrent execution correctness". |
| Much of Core assumes one command per process: outside its command-line package, 24 files use the current directory, 24 exit the process and 30 modules import that package. | The same assessment, section 4, on Core pull request 8716. Text-search counts: they show scale, not exact work. |
| `setup-plan` took 1.24 s, of which 0.79 s was loading modules. Its two service requests took about 2 ms. It read the recorded definition 10 to 12 times. | [Core issue 8725](https://github.com/open-kitty/spec-kitty/issues/8725), on `main` at `e9ec52eeff`. One workstation and one small Mission; the split was taken with tracing on. |
| One git read cache and one definition read for the whole command made `setup-plan` about 4% faster. | The same issue, on the branch of Core pull request 8716. |
| Over 15 commands of one small Mission, loading modules took 57% of the time, git and other subprocesses 14%, and calls to the Events services under 1%. | The [cloud performance assessment](https://github.com/open-kitty/spec-kitty/blob/7cb4b88ef5a174ea289ab9963a6063892edc38fa/docs/reports/ci-follow-up-directions-2026-12-30.md), section 3, on Core `main` at `78cde250`. One run on one machine; differences under about 15% are noise. |
| `agent tasks status` took 1.4 s the first time in a process and 0.26 s after that. In a throwaway trial, loading less code cut a cold run from 1.60 s to 0.78 s. | The same assessment. The trial compared one command and ran no test suite. A thin client with a warm service is put at about 0.45 s, by arithmetic and not by measurement. |
| One `move-task` started about 420 git processes, about 308 of them `git worktree list`. | The same assessment. This happens within one command, so "a service would inherit it" (section 4). |
| Repeating one read of an Events service cost about 14 ms, about 11 ms of it finding and checking the service. | The same assessment, on Core pull request 8716 at `853e1dd1ae`, one run. It advises removing the repeated discovery and keeping each status read fresh. |
| Core has no single way to resolve destinations, and infers identity and the Target from where a command runs. | [Operation Left Luggage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-left-luggage-2026-12/README.md), Core at `b003da20`. |

The disposition keeps six things apart that a single timing mixes: cold
process start-up; unnecessary imports; repeated work within an operation;
repeated reconstruction of context; service communication; and production
behaviour against test fixtures. *This page's reading:* a persistent process
mainly saves start-up and import time on repeated commands. It does not by
itself remove repeated work within an operation, which is addressed at its
cause. So speed is a side benefit, not the case for the service. The cloud
assessment reaches the same view: its measurements "cannot confirm or refute"
the architectural reasons.

## What this is not

Not an implementation, not a commission to extract anything, and not a
prerequisite of any release or of the current Core cutover. The direction is
set; this design and its first increment are still to be worked out.

## Sources

- [Local assessment of the execution service](https://github.com/open-kitty/wayfinder/blob/main/docs/research/execution-service-assessment-2026-12/README.md):
  research evidence, kept whole.
- [Ocelle Studio's requirements](https://github.com/orgs/open-kitty/discussions/20#discussioncomment-20836913), 28 December 2026.
- [Cloud performance assessment](https://github.com/open-kitty/spec-kitty/blob/7cb4b88ef5a174ea289ab9963a6063892edc38fa/docs/reports/ci-follow-up-directions-2026-12-30.md),
  Core at `7cb4b88e`, on a branch not merged when read: evidence.
- [The disposition of 30 December 2026](../context/architect-disposition-2026-12-30-execution-service.md):
  the direction, extraction as remediation and the accepted findings.
- [Core issue 8725](https://github.com/open-kitty/spec-kitty/issues/8725):
  where the time goes in `setup-plan`, as evidence.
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
