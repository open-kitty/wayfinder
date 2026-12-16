---
title: Coordination semantics
description: How the Mission Engine interprets Charter-defined lifecycles, mediates execution through Events, and composes Missions recursively.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, mission-engine, events, charter]
related:
  - research
  - architecture/logical-architecture
  - architecture/invariants
  - plans/open-decisions
  - handbook/distinctions
  - context/architect-direction-2026-12-01-reconciliation
  - context/architect-interview-2026-12-01
  - research/founding-solution-architecture/charter
---

# Coordination semantics

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [architecture
> overview](../../architecture/README.md); what replaced this page: the
> [candidate realisation](../../architecture/candidate-realisations.md), which
> keeps this design as a candidate. Only this note, the frontmatter and link
> targets have changed, and the pages it links to have been rewritten since.

This page describes how the Mission Engine is intended to coordinate work:
it interprets lifecycles that Charter defines, requests execution through
Events, and composes Missions recursively. It describes no existing software
and defines no API, schema or message format; those belong to the component
that owns each contract.

*View: logical architecture.*

Three labels mark the statements on this page:

| Label | Means |
|---|---|
| **Confirmed** | The Architect said so. It is direction, and it applies now ([answer 7](../../context/architect-interview-2026-12-01.md)); an accepted decision record is the durable form that follows. |
| **Proposed** | An adviser's suggestion. A candidate. |
| **Open** | Nobody has answered it yet. Open points link to [open decisions](../../plans/open-decisions.md). |

The page builds on the inception brief's
[coordination semantics](../../context/inception-brief.md#coordination-semantics)
and sections 04 to 06 of the
[dossier](../../context/inception-dossier.md#04-generic-coordination-and-recursive-composition).
The confirmations and proposals of 29 November to 1 December 2026 are recorded
in the collection prepared by the Architect's advisers and handed over on
2026-12-01
([reconciliation direction](../../context/architect-direction-2026-12-01-reconciliation.md)),
called "the advisers' collection" below.

## A generic interpreter

The Mission Engine interprets configuration-defined state machines. Mission
lifecycles and work-package lifecycles are both configuration. The engine does
not intrinsically know:

- software-development phases;
- the names of lifecycle states;
- a predetermined hierarchy of projects, epics and tasks.

Charter determines the applicable Mission definition: lifecycle, transition
requirements, guards and assets. The nine-state software work-package lifecycle
is a reference configuration, not engine vocabulary.

The Architect has confirmed all of this (2026-11-29), speaking of the product
as a whole: it is a generic governed mission engine, not a
software-development engine. Creating a board
game, writing, cooking and software development share the same coordination
principles, and none of them is to be force-fitted into one workflow. Mission
phases and work-package lifecycles are both configurable state machines defined
in Charter's Mission types. Stable execution semantics do not imply stable
lifecycle definitions. Introducing a new Mission type is not to require changing
the engine; the advisers' collection records that last sentence as a
*proposed* Product Promise, and Product Promises are owned outside Wayfinder.

Earlier descriptions (evidence, pinned to spec-kitty at `b77416b`), in the
repository of the existing implementation, of
[Ops and Missions](https://github.com/open-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/context/ops-vs-missions.md),
[governed profile invocation](https://github.com/open-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/architecture/governed-profile-invocation.md)
and the four [Mission types](https://github.com/open-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/context/mission-types.md)
inform lineage and compatibility analysis only; the collection says they "do not
define the 5.0 Mission domain".

The engine still needs stable interpretation and fulfilment semantics. The
dossier (section 04) names a **candidate** semantic floor: an initial state,
terminality, a fulfilled versus unfulfilled outcome, and pending transition
execution kept distinct from lifecycle state. Dependency satisfaction,
cancellation and child fulfilment are open
([D-06](../../plans/open-decisions.md#left-to-solution-design)).

Further distinctions the semantics keep:

- A failed verification is not an infrastructure failure.
- Side effects do not imply automatic rollback.
- Pending work does not require a blocked thread.
- Mission, work package, execution attempt and session are distinct identities.
  Principal and agent attribution are preserved.

These four are the dossier's. The advisers' collection records the first
three as agreed with the Architect (2026-11-29): execution failure and verification failure are
distinct; refusal does not imply rollback of prior side effects; the logical
design needs no blocked waiting thread and no direct dependency on an executor.

*A design heuristic from the Architect, as the collection records it* (one
typing error corrected). "Sometimes the friction isn't an obstacle to
overcome, but a sign you need to stop outright." Friction met while
fitting one kind of work to the engine may point to an invalid abstraction, not
to a missing workaround. This is a different matter from
[deliberate friction](../../context/principles.md#deliberate-friction), which is
about where people exercise judgement.

## Event-mediated execution

Assets may express prompts, commands or other supported execution definitions.
Prompt templates stay thin: placeholder substitution and section aggregation,
not a second coordination engine (dossier, section 05).

The Architect has confirmed (2026-11-29):

- Charter supplies transition actions and verifications through its asset kind.
- An execution may be a prompt instruction, a simple command or an elaborate
  executable in any language.
- Prompt template files are associated with Mission phases and work-package
  steps. A thin placeholder replacer, a section aggregator or both prepare them;
  harness-specific adaptation follows.
- No new scripting language or plugin ecosystem is introduced without
  demonstrated need.
- The state machine requests execution through Events and waits *logically* for
  a correlated outcome before it acknowledges that a transition is valid.
  Executors perform the work and report outcomes. They do not advance lifecycle
  state themselves.

A transition that needs work runs as follows:

```mermaid
sequenceDiagram
    autonumber
    actor A as Actor (human or agent)
    participant ME as Mission Engine
    participant CH as Charter
    participant EV as Events
    participant EP as Execution Provider

    A->>ME: Request progression
    ME->>CH: Which definition, guards, actions and evidence apply?
    CH-->>ME: Applicable definition
    ME->>EV: Record execution request
    EV-->>EP: Request (when an authorised provider takes it)
    EP->>EV: Correlated outcome, with origin and attribution
    EV-->>ME: Outcome as evidence
    ME->>ME: Evaluate evidence against guards
    alt Guards satisfied
        ME->>EV: Record progression
    else Refused
        ME-->>A: Refuse progression
    end
```

The diagram is logical: it names who decides and who records, not calls,
transports or process boundaries. Harness Adaptation, which puts the request into
the provider's native form, is left out for brevity.

The collection draws the same relationships as a picture of who exchanges what:

```mermaid
flowchart TD
    C["Charter<br/>How shit ought to be done"] --> F["Generic FSM interpreter<br/>Doing shit effectively"]
    F -->|"Execution requested"| E["Events<br/>What shit actually happened"]
    E -->|"Correlated result"| F
    E <--> X["Command executor"]
    E <--> A["Agent harness"]
    E <--> H["Human participant"]
```

An arrow means that one side supplies something to the other: definitions, a
request or a result. The picture shows conceptual relationships, not runtime
dependencies, deployment topology or a mandatory sequence. The labels are the
collection's; FSM stands for finite state machine. The picture joins a human
participant to Events beside the executors. No source says whether a human
participant who performs work counts as an Execution Provider; that is open.
The [logical architecture](../../architecture/candidate-realisations.md#the-design-in-brief)
lists how this picture differs from the other two.

Constraints on this interaction:

- **Event-mediated is not infrastructure.** It prescribes no new broker, queue,
  daemon or scheduler. Participants may work remotely, asynchronously or on
  demand.
- **Outcomes are evidence.** An executor's success does not by itself advance
  state; the engine decides against the definition
  ([INV-09](../../architecture/invariants.md#inv-09-outcomes-are-evidence-not-authority)).
- **Refusal is explicit.** Semantics a provider or harness cannot support, or
  that governance does not authorise, are refused, not silently weakened
  ([INV-06](../../architecture/invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly)).

Correlation, duplicate delivery, concurrency, durable requests, recovery,
cancellation, evidence validity, authorisation and definition versioning are
open contract questions
([D-08](../../plans/open-decisions.md#left-to-solution-design)).
Closed, software-specific state or topology enumerations are not to be frozen
into contracts in the meantime.

Proposed by an adviser (candidate): pending transition execution kept distinct
from domain lifecycle state, as in the dossier's candidate floor; generic
outcome semantics; durable correlation and recovery; and explicit answers on
concurrent requests, duplicate handling, dispatch durability, retries, side
effects, authority and cancellation. Retries and side effects are not in the dossier's list above; the
rest overlap it. All of them stay open. Event schemas are neither defined nor
verified here.

*Example.* A writing work package asks to move on to review. Charter-supplied
assets run a spellcheck, formatting and a delivery validation. If all pass, the
work package moves to review. If one fails, progression is refused and the
reviewer is not bothered: the author finishes the job first. Nothing already
done is undone by the refusal. The dossier gives this case and the Architect
has confirmed it. It is a lifecycle definition with guards, not a
writing-specific engine path.

## Recursive composition

A Mission decomposes intent into work packages and tasks. A work package may delegate its
fulfilment to a child Mission (dossier, section 04).

The Architect has confirmed (2026-11-29):

- Missions are recursive in intent. A campaign (a large job, which some call a
  meta-Mission or an epic) may contain work packages that are each a complete
  Mission execution.
- At base a work package is a collection of tasks to carry out. Its granularity
  is not predefined. A work package may delegate fulfilment to another Mission.
- There is no fixed hierarchy of campaign, Mission and work-package sizes, and
  no separate campaign engine.
- The recursive mechanics are identical at every level. The engine imposes no
  organisational taxonomy, no nesting depth and no mandatory campaign or epic
  layer.
- Mappings to a hierarchy may differ or be restricted. Composition policy is
  distinct from presentation: a genuine organisational restriction is enforced
  through governance, not merely by hiding controls.

```mermaid
flowchart TD
    M["Campaign or Mission"] --> W1["Work package<br/>collection of tasks"]
    M --> W2["Work package<br/>delegated Mission"]
    W1 --> T1["Task"]
    W1 --> T2["Task"]
    W2 -- "delegates fulfilment" --> N["Child Mission"]
    N --> W3["Work package"]
    N --> W4["Work package"]
    W4 --> R["Tasks or further delegation"]
    N -. "outcome as evidence (how is open)" .-> W2
```

A solid arrow means "contains" or, where labelled, "delegates to". The dotted
arrow is the dossier's statement about evidence, discussed next. The diagram
shows conceptual relationships, not runtime dependencies, deployment topology
or a mandatory sequence.

The dossier says the child's outcome becomes evidence for the parent; how it
does so, and how cycles are prevented, is open
([D-06](../../plans/open-decisions.md#left-to-solution-design)).
The Architect keeps two things distinct
([direction](../../context/architect-direction-2026-12-01-final-wording.md)):
a child Mission's outcome, and fulfilment of the parent's objective or work
package. "The former may provide evidence for the latter without automatically
establishing it." How the evidence is weighed is the open part; an adviser
calls child Mission acceptance as evidence for the parent work package "a
candidate contract".

Proposed by an adviser (candidate): "recursive in intent, not necessarily
identical in representation". Reuse the generic state machine machinery, and
keep the semantic difference between coordinating an objective and a bounded
delegation. Do not invent a universal recursive abstraction merely because the
execution mechanics are shared. Identity, authority, dependency cycles, failure
propagation, cancellation and acceptance semantics remain open. The Architect's
later confirmation says the *mechanics* are identical across levels. It does
not say the representation is.

*Two examples from the Architect.* An organisation calls "Product Increment 5:
Build a fucking rocket sofa" a department deliverable, breaks it into fifty epics and
maps them to an external issue tracker. An independent author calls "write book
chapter 5" a campaign. Both use the same engine. An external tracker's taxonomy
is a mapping, not the domain model. The collection's summary:

> **The hierarchy is policy. The terminology is presentation. The mechanics are
> universal.**
>
> **The visual representation need never limit the depth of capabilities of the
> system.**

Campaigns, epics, increments and chapters are expressed by this one mechanism.
The engine introduces no special entity per organisational level. Restrictions
on hierarchy may be policy; terminology and visible depth are presentation
concerns. That policy is held by Charter: the founding sources name no holder,
and the Architect permitted naming Charter on 2026-11-29
([answer Q-13](../../plans/open-decisions.md#settled-earlier)).

On 2026-12-01 the Architect clarified where that stops. A hierarchy of Charter
packs expresses tiered governance, practices and constraints. It need not mirror
the organisation's hierarchy. The organisation's own structure (who does what,
and why) is outside Charter and its packs; decision records and
responsibility allocations may couple the two loosely. No required
organisational graph, fixed depth, precedence algorithm or runtime integration
is to be inferred. "Held by Charter" above therefore means composition policy
as governance, not a model of the organisation.

## Authoritative record

The authoritative record of Mission progression belongs to the event model.
Readouts, projections and documents such as Markdown status files are derived
views and must not become competing authoritative state stores (dossier,
section 06; confirmed by the Architect on 2026-11-29). The Architect's
direction of 11 December 2026 keeps event distribution, durable history,
current state, reconstruction and the assessment of historical evidence
apart; a bus or a ledger does not by itself establish completeness or
authoritative reconstruction. Whether "authoritative" means that the record
prevails, is sufficient, or detects its own gaps is open
([UK-10](../untangled-kitty/untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). Presentation
consumes readouts and chooses its own terminology, hierarchy, detail and
interaction surfaces, without needing a domain model of its own. What a neutral
readout contains, and whether it covers recursive relationships, is open
([D-10](../../plans/open-decisions.md#left-to-solution-design)).

## Workspace

Git is the reference workspace provider (dossier, section 06). The Architect
has confirmed (2026-11-29) that Git was a tactical solution: it gives much of
the needed function, good multi-user support and reuse, without building a
distributed state-management system, and it was already in use. Git is not a
requirement of the Mission domain. Independence from a particular
infrastructure is the intended direction. It is not a commitment to build other
providers now.

*Where records are kept.* Keeping decisions and working documents beside the
code was an intentional convention, which the collection records as "keep
your decisions and dev docs next to your code". The Architect reports that
people dislike what it does to pull request diffs. The intended behaviour,
confirmed: the storage location is configurable, and in a Git-backed deployment the records are still committed
and pushed. A configurable location never means untracked local files;
traceability and durable shared records are kept. The dossier called committed
and pushed artefacts "a desired property"; the confirmation is firmer.

The exact storage topology, synchronisation and references across revisions
are open. Colocated files, separate refs and separate repositories are
candidates, not approved layouts
([D-09](../../plans/open-decisions.md#the-default-placement-of-coordination-records)).
Integration and landing must preserve work and Mission integrity.
