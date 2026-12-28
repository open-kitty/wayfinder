---
title: "ADR-0008: Operational coordination decides transitions; Events records them"
description: "Proposed - lifecycle definitions are executable; operational coordination interprets them and decides transitions; Events records without adjudicating."
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: ADR
kind: ADR
tags: [lifecycle, transition-authority, events, core, charter, open-packs, mission-type, authority]
related:
  - ref: context/architect-disposition-2026-12-17-event-horizon-intended-architecture
    note: The agreed design adopting options B and C, with seven further dispositions. A relayed transcription of a PDF the operator holds; confirmed by the operator in the recording session.
  - ref: context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles
    note: D-1b agreed, declared terminal outcomes, contextual decomposition, what is deferred. Relayed; confirmed by the operator in the recording session.
  - ref: context/architect-disposition-2026-12-17-event-horizon
    note: The research disposition, D-1 to D-8. Relayed; confirmed by the operator in the recording session.
  - ref: context/architect-direction-2026-12-18-event-horizon-reconciliation
    note: A later direction, noted under Status; record consistency apart from legality, community-built interfaces, the reshaped interim correction.
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - adr/0006-component-contracts-and-semantic-authority
  - adr/0007-core-executes-work-and-consumes-established-governance
  - architecture/domain/operational-coordination
  - architecture/domain/decisions-and-operational-history
  - architecture/observed-implementation
  - plans/roadmap
  - plans/open-decisions
---

# ADR-0008: Operational coordination decides transitions; Events records them

## Status

Proposed.

Drafted on 17 December 2026 by the agent session preparing
[open-kitty/wayfinder#71](https://github.com/open-kitty/wayfinder/pull/71),
on the Architect's instruction given to that session in these words:
"draft an ADR for the B+C direction and D-1b". That instruction asks for
a draft. It is not an acceptance, and this record carries no approval
marker. Acceptance is the Architect's act under
[ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2.

**What the draft adds, and what it does not.** Every sentence in
quotation marks is from one of three source records of 17 December 2026,
named where it is quoted. The direction in them was confirmed to the
drafting session by the operator. This record gathers that direction
into one decision and says how the accepted records read with it. It
decides nothing the sources do not. The arrangement into sections, the
consequences, the risks and the alternatives are the drafting session's
and are open to correction.

**How the sources reached the drafting session.** All three were relayed
by a dispatching session and then confirmed by the operator in the
drafting session. The agreed design is a transcription of a two-page PDF
that the operator holds and the drafting session has not seen; where the
two differ, the PDF prevails. The text of D-1b is quoted from a comment
on an Open Packs issue that the drafting session cannot read. Each
source record states this of itself.

The record keeps four kinds of statement apart, as
[ADR-0007](./0007-core-executes-work-and-consumes-established-governance.md)
does:

| Kind | Where in this record | Standing if the record is accepted |
|---|---|---|
| Architectural direction | Decision, sections 1 to 6 | Accepted with the record |
| Exclusions and the interim arrangement | Decision, sections 7 and 8 | Direction about what not to build and how to proceed meanwhile; the interim arrangement ends when the direction is realised |
| How the accepted records read | Decision, section 9 | The drafting session's reading, as that section says. No standing of its own |
| Experimental findings | Evidence | What was observed, at stated revisions, with stated limits. Evidence, never intended architecture |
| Deferred and undecided | Not decided here | Not decided by this record |

> [!NOTE]
> **Note, 18 December 2026; wording corrected at landing, 19 December
> 2026.** A later direction, the
> [reconciliation direction of 18 December 2026](../context/architect-direction-2026-12-18-event-horizon-reconciliation.md)
> (as relayed and confirmed), bears on this record. The text below is
> left as drafted; this note decides nothing and accepts nothing.
>
> - It goes further than section 3. Section 3 lets Events protect
>   "continuity where justified by ledger semantics"; the direction makes
>   it Events' responsibility to "establish consistency of recorded
>   state". It keeps that Events "must not independently determine
>   whether an operational transition is permitted". It draws the line
>   between record-level continuity and legality. This answers in
>   principle the item "Where record-level continuity ends and lifecycle
>   legality begins" under *Not decided here*, and bears on the risk
>   "Continuity grows back into legality". What the record does about
>   missing predecessors, duplicates, competing writes and recovery stays
>   open
>   ([operational history](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record)).
> - It adds that a community-built interface "may independently consume
>   Charter and the event ledger", and that where it offers actions it
>   "invokes an appropriate operational coordination capability"
>   ([logical architecture](../architecture/logical-architecture.md#an-interface-built-on-the-record-and-charter)).
> - It reshapes the interim correction of section 8 (Events pull request
>   331) around removing the rollback exemption, and says that "both Java
>   folds are to receive the equivalent removal", where section 8 says
>   "Do not extend its duplicated semantics into Java". The
>   [observed implementation](../architecture/observed-implementation.md#transition-authority-incumbent-and-interim)
>   page reconciles the two as its own reading.
>
> Whether the record is revised to carry this before acceptance is the
> Architect's to say.

> [!NOTE]
> **Note, 19 December 2026.** A second direction of 18 December 2026
> bears on this record: the
> [reconciliation research direction](../context/architect-direction-2026-12-18-reconciliation-research.md)
> (as relayed, and confirmed by the Architect). The text below is left as
> drafted; this note decides nothing and accepts nothing, and the record
> stays Proposed.
>
> - It keeps Core's forcing of rejections as "an interim implementation
>   arrangement, not a ratification of the long-term semantics of force".
>   That bears on the override representation, which this record leaves
>   to design (*Not decided here*).
> - It keeps resolution out of the record: "The event ledger must not
>   acquire responsibility for selecting the operationally correct
>   outcome merely because it detects the conflict." That agrees with
>   section 3.
> - Its selected answer accepts an interim risk (a forced rejection can
>   set aside a concurrent approval without trace) and keeps the design
>   question "open for when Core moves to Events 13". The questions are
>   on the
>   [worklist](../plans/open-decisions.md#reconciling-diverging-records-of-progression).
> - Its second selected answer was "Source record plus ADRs". Pull
>   request 85 recorded the source record and changed no ADR; this note
>   points to the source record from this record. The Architect's selection
>   of "Source record plus ADRs" is thus carried out in part; the revision
>   of this record to carry the direction is pending.

> **Note, 21 December 2026.** Keystone disposition D8, confirmed as the
> Architect's direction ([source record](../context/architect-handover-2026-12-21-keystone-consolidated.md)), confirms this draft's
> substance: definitions supplied to the executor carry lifecycle
> semantics, guards, actions and completion conditions; the executor
> decides transitions; Events validates the continuity of the record,
> not the legality of transitions. Two points are read with D8. Section
> 7's preference for a dedicated operational module is qualified by "If a
> separate transition management capability is later useful, consider it
> on its own merits". Section 8's sequence is placed after Saving Grace,
> "not a production commission" and "not a new 4.0.0 gate". The executor
> judges only the definition's declared completion conditions
> ([answers](../context/architect-answers-2026-12-21-keystone-reconciliation.md), answer 4). See
> [definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution).
> Whether this record is extended for D8, or D8 is recorded apart, is
> open; it turns on the standing of stale and Proposed records, KD11 in
> the [Keystone research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md#16-questions-requiring-architectural-judgement-d5-to-d9),
> its question 17. This
> note was added on the Architect's instruction ([answers](../context/architect-answers-2026-12-21-keystone-reconciliation.md),
> answer 2); the record stays Proposed.

> **Note, 24 December 2026.** Read with section 8, the Architect's answers
> on Events 13, confirmed first-hand ([source record](../context/architect-answers-2026-12-24-events-13.md)).
> The Events write service is "recorder only": it records facts with
> representation and record-continuity checks, and "legality stays in
> Core". The incumbent machinery is not
> extended; as the implementer reports it, it keeps applying only to
> writes that carry no definition reference, so its reach narrows and the
> freeze of section 8 stands. The service contracts carry open state
> names, and Events records operational facts
> (admission, contribution boundary, landing, progression outcome) without
> adjudicating them. The Events releases that realise this
> (spec-kitty-events 13.0.0 and its service release) are reported by the
> implementer and not verified from here. This note was added on the
> Architect's instruction, given in the same confirmation; it decides
> nothing further and the record stays Proposed.

> [!NOTE]
> **Note, 28 December 2026.** Events 13.0.0 realises section 3's "ordering"
> and "record-level continuity" without naming any lifecycle. The record order
> is the `event_id` the write service mints. Continuity compares a
> transition's source with the state the history established
> ([decisions and operational history](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record),
> evidence of 27 December 2026). The text below is left as drafted. This note
> was added on the Architect's instruction, given first-hand in the landing
> session on 28 December 2026. It decides nothing and accepts nothing, and the
> record stays Proposed.

## Context

The Architect's rulings of 29 November 2026 put "Mission definition:
configurable lifecycles and contracts" first in the order of
elaboration. [ADR-0005](./0005-problem-space-direction-and-authority-over-meanings.md)
says that "ownership of an event envelope or delivery mechanism does not
establish ownership of the domain meaning conveyed by an event", and
that consumers may keep derived representations "provided these do not
become competing semantic authorities".
[ADR-0006](./0006-component-contracts-and-semantic-authority.md) says a
component "may not independently redefine shared domain semantics merely
because it implements, stores or communicates information concerning
those semantics". [ADR-0007](./0007-core-executes-work-and-consumes-established-governance.md)
gives Core "the operational interpretation, execution and coordination
of work" and left one question open: whether the Work Package lifecycle
is Core's code or authored material that Core executes (D-1b).

None of these records says who decides whether a particular change of a
Work Package's standing is permitted. The worklist held that question
open: two components each held the rule, "and each names the other as
its source".

[Operation Event Horizon](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/README.md)
tested the matter on released software. It found one
software-development lifecycle written down six times across four
repositories; a custom Work Package transition refused first by the
coordinating software, from a machine that takes no definition; a state
vocabulary that the coordinating software takes from the event package;
and a pack format in which a Mission Type cannot name a lifecycle. It
also found that Mission-level step sequences are already configurable.

The research put eight decisions forward. They were disposed of on
17 December 2026, and an agreed design adopting two of the research's
alternatives followed the same day, with rulings on D-1b after it.

## Decision

### 1. A lifecycle is authored with the Mission Type, and it is executable

> Mission Types specify or reference executable lifecycle definitions.
> Operational coordination interprets them, including transitions,
> guards, actions and applicable verification. Charter supplies the
> applicable definition in governed operation. Ungoverned operation
> supplies a definition explicitly, through the same executor boundary.

([Rulings on executable lifecycles](../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md),
D-1b.) This records the decision of the question ADR-0007 left open.
The authored definition is what runs. It is not a description of a
machine that lives elsewhere.

"Lifecycle definitions may constitute independently reusable
intellectual material. Mission-level progression and Work Package
progression need not share an identical state machine"
([research disposition](../context/architect-disposition-2026-12-17-event-horizon.md),
D-1). "Reusable lifecycle definitions are preferred"
([agreed design](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md),
further disposition 1). "Operational coordination must obtain a
sufficiently complete executable definition" (further disposition 2).

### 2. Operational coordination interprets and executes transitions

> Interpret and execute transitions: Operational coordination, currently
> Core/CLI, applies the executable definition and relevant conditions,
> evaluates the actor's authority and establishes the operational
> outcome.

(Agreed design, "Responsibility allocation".) A disallowed transition
"is refused by operational coordination".

### 3. Events records, and does not adjudicate

> Events retains responsibility for record integrity, attribution,
> ordering and record-level continuity. It relinquishes responsibility
> for operational lifecycle legality, transition guards and
> adjudication.

(Agreed design, further disposition 3.) "A component responsible for
recording what happened need not decide whether it should have
happened." Events "may protect the guarantees of its own record
contract: record form, identity, attribution, provenance, ordering,
correlation and continuity where justified by ledger semantics. It must
not duplicate lifecycle guards or adjudicate business legality."
"Acceptance of an event record is not an authorisation to change
operational state." A progression fact carries "attributable outcomes
and relevant context, including a reference to the executable
definition".

### 4. The state vocabulary belongs to the definition

> State vocabulary belongs to the authored lifecycle definition. Charter
> provides applicable definitions; operational coordination interprets
> them; Events records the resulting facts. Neither Charter, Core nor
> Events owns a mandatory universal lane vocabulary.

(Agreed design, further disposition 4.) "State names are open
identifiers rather than a mandatory global lane enum." "Shared
operational concepts such as completion, acceptance and cancellation may
remain meaningful across different lifecycle definitions. This does not
require identical state names, transitions, verification requirements or
progression sequences. The incumbent software development lifecycle is
one possible configuration, not a universal domain invariant" (research
disposition, D-4). Terminal outcomes are "defined per lifecycle by its
definition", in preference to "a universal liveness rule" (rulings,
ruling 3). "Work Package decomposition is contextual. Do not fix it
universally" (ruling 4).

### 5. History is interpreted, not adjudicated afresh

> Interpret history: Consuming projections interpret recorded facts and,
> where needed, historical definition references. They do not adjudicate
> transitions afresh.

(Agreed design, "Responsibility allocation".) "Preserve the executable
definition used at establishment independently of later applicable
governance. Do not silently rewrite history." This applies the first
principle of ADR-0007 section 5 to the record of progression.

### 6. An override is an authorised decision

> An override represents an authorised decision. Its representation
> should preserve appropriate attribution, authority, scope, rationale
> and evidence. A Boolean force flag is not, in itself, evidence of
> authority.

(Research disposition, D-5.) "The organisational decision rights remain
with authorised actors, not with the software that interprets and
executes the transition" (agreed design).

### 7. What is not to be built

> No required global lane taxonomy, generated duplicate state machines,
> runtime Charter lookup by Events for legality, or permanent
> compatibility validator.

(Agreed design, "Architectural consequences".) "Events does not consult
Charter to accept a progression fact, and Charter does not depend on
Events." "Introducing a dependency from Events to Charter, replicating
Charter's lifecycle definitions within Events, or generating additional
synchronised transition validators would defeat the purpose of the
responsibility separation" (cover note). Generating synchronised copies
of the existing machinery is "Rejected as the intended architectural
direction … Our objective is to eliminate competing semantic
authorities, not make their coexistence easier to maintain"; generated
representations are not precluded "where they serve a genuinely
authoritative definition" (research disposition, D-6).

The collaboration is "a semantic flow, not a prescribed synchronous
transport or deployment topology". "If state-transition management is
later extracted from Core, prefer a dedicated operational module. This
is not a decision to create another service."

### 8. The interim arrangement

The incumbent implementation of transition legality in Events "is a
remnant of the former SaaS architecture and is intended for retirement"
(cover note). Until the direction is realised:

- "Continue the current release and overhaul work pragmatically. The
  bounded Events correction (#331) may proceed as necessary, without
  establishing permanent lifecycle authority; its duplication ends when
  the operational responsibility is correctly realised."
- "Do not extend its duplicated semantics into Java" (further
  disposition 6).
- "Freeze proposed work that would extend Events' operational lifecycle
  semantics. Classify the outstanding issues according to their
  underlying needs and intended responsibility allocation. Do not
  discard legitimate problems merely because their proposed solutions
  belong in the wrong component" (further disposition 5).
- "The interim Events transition corrections are not evidence that
  Events owns transition legality in the intended architecture. Do not
  commission additional compatibility machinery merely to reconcile
  responsibilities whose duplication we have explicitly decided to
  retire" (cover note).

Realisation is a separate future undertaking, "for definition-driven
state-transition execution and retirement of the incumbent hard-coded
machinery, sequenced with Saving Grace. Its qualification must
demonstrate materially different lifecycles, not merely reproduce the
existing nine-lane software-development state machine" (further
disposition 7). It is on the
[roadmap](../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution).
This record commissions nothing.

### 9. How the accepted records read with this direction

No accepted record's decision text changes; pointer notes are added to
ADR-0004 and ADR-0007. The table is the drafting session's reading.

| Record | Provision | Read with this record |
|---|---|---|
| [ADR-0004](./0004-core-adapts-to-the-intended-charter-and-events-contracts.md) | Part A: Core adapts to the intended Charter and Events contracts | For transition legality there is no lifecycle rule in an intended Events contract for Core to adapt to. The Charter obligation and Part B stand. A pointer note of 17 December 2026 on that record says so |
| [ADR-0005](./0005-problem-space-direction-and-authority-over-meanings.md) | Decision 2: authority over meanings follows domain responsibility; "Reconcile duplicated definitions concerning work progression" | Applied: the meaning of work progression is operational coordination's, and a lifecycle is its author's. The duplicated definitions are to be retired, not synchronised |
| [ADR-0006](./0006-component-contracts-and-semantic-authority.md) | Decision 1: a component owns its technical contract, a domain responsibility owns the meaning | Applied to Events for lifecycle legality. Events keeps its envelope, ordering and continuity guarantees |
| [ADR-0006](./0006-component-contracts-and-semantic-authority.md) | Decision 2: event mediation is a candidate realisation | Unchanged. This record allocates who decides and who records. It does not make an event record mandatory for coordinated work |
| [ADR-0007](./0007-core-executes-work-and-consumes-established-governance.md) | Sections 1 and 2: Core interprets, executes and coordinates; governed and ungoverned operation share an executor | Extended to the Work Package lifecycle: it is among the definitions the executor obtains and interprets |
| [ADR-0007](./0007-core-executes-work-and-consumes-established-governance.md) | "Not decided here": D-1b | Decided by the rulings of 17 December 2026; recorded in section 1 of this record. A pointer note of 17 December 2026 on that record says so |

## Evidence

Evidence, at stated revisions and with stated limits. None of it is
intended architecture.

- **The first refusal is the coordinating software's.** On released
  `spec-kitty-cli` 4.0.0rc9, a transition legitimate under a novel
  Mission Type was refused before anything was emitted; with a new state
  name also under `--force`
  ([experiments](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/experiments.md)).
- **One lifecycle, six statements, four repositories**, kept agreed by a
  pinned revision, a 266-case parity corpus and a test; the coordinating
  software and the event package each name the other as authority
  ([findings](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/findings.md)).
- **The record's reducer fails closed on a custom state.** One
  hand-written row made a whole Mission unreadable. The row was written
  by hand and is marked as such.
- **Counterexamples, kept as engineering capital**: Mission-level step
  sequences are configurable today; the consumed definition is frozen and
  hashed; the event package's identity, ordering and continuity checks
  are separable from its lane rules.
- **Limits.** Charter was not built, run or used to register the pack.
  No Java was exercised. The interim correction of Events issue 331 was
  not assessed. One CLI release, one novel Mission Type, two agent runs.
  Source readers were started by the research session and are not
  independent of it.

## Consequences

The drafting session's reading.

### Positive

- One holder is named for the legality of a change of standing. The
  worklist's question is closed.
- A new Mission Type with its own Work Package lifecycle becomes
  configuration for the record's keeper and for readers, as the boundary
  test of the lifecycle interpreter asks.
- The record's integrity guarantees are stated without reference to any
  lifecycle, so they hold for every lifecycle.
- The copies of one transition table have a stated end, and no new copy
  is to be added.

### Negative

- Readers of the record can no longer assume that it has filtered out
  transitions the incumbent lifecycle forbids. What reaches the record is
  what coordination admitted.
- Consumers that compile against a closed list of states must change
  before that list can be opened.
- Until the future undertaking runs, the intended and the incumbent
  arrangements differ, and the difference has to be held in mind by
  everyone who touches the transition machinery.

### Risks

- **The interim becomes permanent.** The correction of the incumbent
  machinery is sound engineering and could be read as ratification. The
  sources say it is not; the freeze is the control.
- **Continuity grows back into legality.** "Continuity where justified
  by ledger semantics" is a test, not a list. A rule that review rollback
  outranks a forward move is lifecycle semantics, even when it is written
  as an ordering rule.
- **A definition arrives incomplete.** Coordination can only decide from
  what it obtains. A Mission Type supplied without its lifecycle leaves
  it nothing to interpret but its own code, which is the present state.
- **The sources are second hand.** Two of the three rest on text the
  drafting session could not check against its original.

## Not decided here

- **Deferred to the future undertaking** (rulings, ruling 5): "concrete
  progression facts, override representations, and continuity and
  projection contracts".
- "The precise event representation, projection semantics, concurrency
  and delivery arrangement remain design work" (agreed design).
- The contract representation by which a Mission Type specifies or
  references a lifecycle: "Establish the appropriate contract
  representation with Charter and Open Packs." It is Charter's and Open
  Packs' to settle in their own records.
- Where record-level continuity ends and lifecycle legality begins in
  the existing reducers.
- Whether a refused request is recorded, which stays with the
  [referral](../plans/open-decisions.md#decision-point-semantics-and-event-admissibility)
  on decision-point semantics and event admissibility.
- When the incumbent machinery is retired, and how existing records and
  their readers are carried over.
- Whether state-transition management is ever extracted from Core.
- Any release, implementation, service or integration.

They are listed on the
[worklist](../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing).

## Alternatives considered

The alternatives are those of the
[research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/consequences.md#5-evolutionary-alternatives).
The reasons given are from the sources where quoted, and otherwise the
drafting session's.

### Option A: Hold the present arrangement

One lifecycle, mirrored; a new lifecycle is a coordinated release across
repositories. Not chosen as the direction: configurable lifecycles stay
unattainable. It describes the interim only.

### Options B and C: Open state names in the record, and a fact that carries its context

Chosen. "Adopt options B+C. Remove Mission-specific transition
adjudication from Events."

### Option D: The record also evaluates the declared lifecycle

Not chosen. "Having Events adjudicate lifecycle legality would make it
require the Undertaking's executable definition, its applicable
revision, transition graph, guards and potentially its operational
context and authority. Fetching these from Charter, caching them, or
generating copies does not eliminate the duplicate responsibility. It
recreates the incumbent entanglement as a service-oriented monolith."

### Deriving the existing copies from one declared lifecycle

The research suggested it as an early step with no change of behaviour.
Rejected as the direction (research disposition, D-6): it "would
automate its maintenance without addressing the underlying
responsibility problem".

### A new service or shared validation library

Not chosen. "Do not prescribe a new service, shared library or universal
execution framework without establishing its necessity."

## References

- [Operation Event Horizon: intended architecture, as relayed](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md),
  17 December 2026.
- [Operation Event Horizon: rulings on executable lifecycles, as relayed](../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md),
  17 December 2026.
- [Research disposition of Operation Event Horizon](../context/architect-disposition-2026-12-17-event-horizon.md),
  17 December 2026.
- [Architect's rulings on the inception review](../context/architect-rulings-2026-11-29.md),
  29 November 2026, section 4.
- [Operation Event Horizon](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/README.md),
  the research record, with its limits.
- [Operational coordination: transition authority](../architecture/domain/operational-coordination.md#transition-authority),
  where the allocation is stated in the reference.
- [Observed implementation: incumbent and interim](../architecture/observed-implementation.md#transition-authority-incumbent-and-interim).
