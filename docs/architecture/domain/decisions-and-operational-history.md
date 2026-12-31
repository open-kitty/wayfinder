---
title: Operational history, evidence and decisions
description: Proportionate traceability, decisions and referrals, five things about history, historical evidence against current applicability, and authority over recorded meanings.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, traceability, decisions, operational-history, evidence, intended-architecture]
audience:
  - profile: architect
    guidance_text: Your direction on traceability, history and evidence, with the F7 case as the worked example. Candidate statements are marked; open matters link to the worklist.
  - profile: kitty-maintainer
    guidance_text: Nothing here describes what an existing product does. The F7 case is cited as evidence from one probe at one commit.
  - profile: software-engineer
    guidance_text: The information categories are not fields and the five things about history are not services. No event sourcing, ledger service or event catalogue is implied.
  - profile: innocent-bystander
    guidance_text: Start with the researcher whose hypothesis fails, then the proofread chapter. They carry the two main ideas.
related:
  - context/architect-ruling-2026-12-26-events-full-cut
  - context/architect-disposition-2026-12-25-events-402-undertaking-progression
  - architecture/domain
  - architecture/domain/work-packages-and-execution
  - architecture/domain/organisational-domain
  - architecture/domain/operational-awareness
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/guarantees
  - architecture/domain/collaboration-catalogue
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/architect-direction-2026-12-11-untangled-kitty-reconciliation
  - context/untangled-kitty-acceptance-material-2026-12-11
  - context/architect-direction-2026-12-14-cartographers-compass
  - context/architect-direction-2026-12-18-event-horizon-reconciliation
  - context/architect-direction-2026-12-18-event-horizon-established-patterns
---

# Operational history, evidence and decisions

*View: domain decomposition.*

What must be knowable about work afterwards is stated as information, not
as documents. A decision is made by someone entitled to make it, and a
finding or a referral is not a decision. A record of what happened is
evidence about the past. Whether it still describes the present is a
separate question, answered by looking at the present.

Statements are marked **Decided** or **Candidate** as the
[hub](./README.md#standing-of-statements) defines. Nothing on this page is
an entity, a record format, a service or an event.

## Proportionate traceability

**Decided.** Enough is preserved to know the intent of the work, who was
responsible, the consequential decisions, the work done, its results and
what remains outstanding. No universal set of artefacts follows. An
information need is not a prescribed document
([direction of 11 December 2026](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)).

The benefit sought is intelligible accountability, not the production of
records. Useful information is captured through ordinary execution where
that is practicable. Administrative work is not created to show that an
administrative requirement was met.

Two kinds of information are kept apart. **Prospective** information is
what a performer needs before starting. **Retrospective** information is
what someone needs afterwards to understand what happened. The categories
below are information categories. They are not fields, and a category that
is empty is not a gap. The two columns are illustrations of a range, not
minimums.

| Knowable afterwards | Six misprints corrected in a catalogue | A regulated release |
|---|---|---|
| Who requested the work | Evident from the request | The requester and the authority for the release |
| Who actually performed it | The person or agent asked | Each actor that performed, assessed or authorised a part |
| Applicable context and guidance | What the request said to respect | The governance in force, with the assessments it required |
| What occurred | Six corrections, in these places | The sequence of work, assessments and authorisations |
| Where results were produced | The corrected catalogue | The released artefacts and where each result is kept |
| Significant decisions and who made them | Usually none | Each authorisation, deviation and acceptance of risk |
| Outcomes, interruptions, exceptions, limits | Done; or one page could not be changed, and why | Outcome, repeated steps, exceptions, what was not covered |

Three things follow.

- In the light case the request, the change and the report already answer
  every category. Nothing is written for the sake of having been written.
- The difference between the columns comes from the stakes and from the
  governance that applies, not from the
  [coordination arrangement](./undertakings-and-coordination.md#coordination-arrangements).
  Directly invoked work under strict governance may need more than
  elaborately coordinated work under light governance.
- Proportion is not permission to drop a record that applicable governance
  makes an obligation. It concerns what is asked of all work by default.

Limits, each **Candidate**:

- **Light records fail silently.** A missing record is found only when
  someone needs it. Work whose by-products are transient, such as a
  conversation nobody kept, has no safety net. The categories are checked
  against the arrangement in use, not assumed.
- **Something durable must identify the work.** Saying afterwards who
  performed which
  [Work Package](./work-packages-and-execution.md#work-package) in which
  [Execution attempt](./work-packages-and-execution.md#execution-attempt)
  needs a way of referring to each that still means the same later. For a
  simple invocation one lightweight record is enough.
- **Which decisions are significant is a judgement.** A usable test: a
  decision is significant when it changes what is pursued, changes who is
  responsible, departs from applicable guidance or would be costly to
  reverse. Who judges proportion in a given context is left to the actors
  and the governance that applies; no rule is stated here.

## Decisions and referrals

A researcher, working on one Work Package of a writing Undertaking, finds
that the evidence does not support the hypothesis the piece was to argue.
What follows involves seven different things.

| Thing | In the example | What it authorises |
|---|---|---|
| A finding | The hypothesis is unsupported | Nothing beyond itself. A finding does not authorise a change of objective |
| An assessment of its implications | Two chapters no longer hold | Nothing. It informs whoever decides |
| Authority to adapt the work | Commission more research, reorder, drop a section | Changes to how the work proceeds, within what was delegated |
| Authority to alter the Objective | Decide the piece will argue something else, or stop | Amending the Undertaking, establishing another, or ending it |
| A referral | The question is put to someone entitled to answer | Nothing. A referral is not approval |
| The decision | The author decides: examine why the hypothesis fails | What it says, within its scope. Relaying it does not make it the relayer's |
| Adaptation that follows | Work is reallocated; dependent packages are revisited | Carrying out the decision, bounded by its scope |

```mermaid
flowchart TD
    F["Finding"] --> Q{"May this actor decide?"}
    Q -- "yes: within its delegation" --> A["The actor decides"]
    Q -- "no" --> R["Refer to someone who may"]
    Q -- "not established" --> R
    R --> W["Pending: not approval"]
    W --> D["The authority holder decides"]
    A --> P["Keep the decision and its provenance,<br/>in proportion"]
    D --> P
    P --> U["Adapt the work within the decision's scope"]
```

*A finding is not authorisation. The diagram shows meanings, not steps,
states or components. The question is asked of each decision: one finding
can lead down two branches.*

Who may decide what, how authority is delegated and where a matter is
referred are stated on the
[organisational domain](./organisational-domain.md#decision-authority)
page. Asked who may decide, the answer is a holder, no one, or not
established, and the three stay distinguishable. This page adds what
bears on coordination:

- **Asking to be told is not asking to be permitted.** A question about
  who may decide, or what a rule means, waits on no decision, and its
  answer authorises nothing.
- **Pending is not approved.** Work the question does not touch may
  continue. Who judges what is untouched, and what follows when no answer
  comes, is an
  [open matter](../../plans/open-decisions.md#refusal-lapse-and-concurrent-attempts).
- **A decision is tied to its context.** A material change in that context
  calls for a fresh look at whether the decision still applies.
- **Selecting is not assessing, and deciding is not producing.** A
  contribution may be judged acceptable and not chosen. Whoever made a
  proposal does not thereby decide between proposals.
- **A disagreement is not a failure.** Two findings that contradict each
  other are two results. No decision is owed merely because they differ.
- **Ending is a decision with a reason**, and the reason stays
  intelligible.

**Decided.** An Undertaking's Objective and scope may change through
legitimate operations. Authorised actors determine whether to amend the
Undertaking or establish another
([Objective and Undertaking](./undertakings-and-coordination.md#objective-and-undertaking)).
Authority to adapt the work does not include it. The line is not always
sharp: dropping the chapter that carried the argument may alter the
Objective in effect, so an actor that suspects it is doing so refers.

What is kept about a significant decision, in proportion: the decision;
who actually made it, as distinct from who relayed it; its scope; the
evidence it rested on; and what changed in consequence. Scope and evidence
are what let someone judge later whether it still applies. For a light
piece of work this may be one sentence in the report.

The journeys that probe this section are UJ-05, UJ-06, UJ-10 and UJ-11
([index](./scenarios.md#the-journeys-uj-01-to-uj-17)); scenario 5 on the
scenario page walks through a referral.

### A decision moment during a Mission

The [direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#11-decision-moments-and-events-collaboration)
gives an "illustrative collaboration scenario" that puts the section
above into the course of a Mission, with governance consulted and the
decision kept. It is illustrative and a **Candidate** collaboration; it
is not implemented end to end, and "Events integration remains a
separate evolutionary undertaking". A *decision moment* is the point at
which an actor recognises "a consequential tension, ambiguity, possible
deviation or beneficial alternative" and says so before acting on it.

```mermaid
sequenceDiagram
    autonumber
    actor A as Actor
    participant C as Charter
    participant O as Organisational authority
    actor H as Authority holder
    participant R as Operational record

    A-)R: the Mission commenced
    A->>C: what applies to this work, in these circumstances?
    C-->>A: what binds and what informs
    Note over A: The actor recognises a consequential tension, ambiguity, possible deviation or better alternative
    A-)R: a decision moment is raised, with rationale and context
    A->>O: does my delegated authority cover this decision?
    O-->>A: covered, not covered, or not established
    alt within the actor's delegated authority
        Note over A: The actor decides, within scope
        A-)R: the decision, who made it and on what basis
    else not within it, or not established
        A->>H: referral: the question, the rationale, the alternatives and their trade-offs
        Note over A: Pending is not approval. The affected action waits. Work it does not touch may continue
        H-->>A: the decision
        A-)R: the decision, who made it, and that it was relayed
    end
    Note over A: The actor applies the decision and continues within its scope
```

*The scenario of the direction of 14 December 2026, section 11. Open
arrowheads are things recorded; they are accounts of what happened and
confer nothing. Authority comes from the delegation, which the record
does not create, and from the holder's decision, which the record only
keeps. "Organisational authority" and "Operational record" are
responsibilities: the first may be a person asked or a written
delegation, and the second is the Events capability only as one
candidate. No arrow is a call, and the order of steps 4 and 5 is not
fixed.*

The distinctions the direction asks to be preserved, with where each is
already held:

| "Preserve the following distinctions" | Held under |
|---|---|
| "Recording a decision is not granting authority." | [Nothing but authority confers authority](./organisational-domain.md#decision-authority) |
| "Recording a rationale is not approval." | The table above: a referral, and a finding, authorise nothing |
| "Accountability and decision authority may be related without being identical." | [Accountability for an Undertaking](./organisational-domain.md#accountability-for-an-undertaking): four things that may rest with different actors |
| "A binding obligation requires an appropriately authorised exception." | [Exceptions](./contextual-governance.md#exceptions-and-failure); the five states of an obligation |
| "Ordinary delegated execution need not produce a formal decision moment for every tactical choice." | [Proportionate traceability](#proportionate-traceability) |

**What keeping a record makes Events, and what it does not.** The
[second supplement](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-2-responsibility-boundaries-and-prevention-of-domain-leakage)
puts the boundary in four sentences. "Events preserves evidence of what
occurred, including consequential decisions and their provenance."
"Recording an assertion, decision or authorisation is distinct from
possessing the authority to establish it." "Do not allocate operational
decision authority to Events merely because it records decisions." And
Events is distinct "from the event bus or transport mechanisms through
which information is exchanged".

Four questions about one recorded decision are kept apart, as the
supplement asks; the first three were already distinguished by the
Architect's
[confirmation of 13 December 2026](../../context/architect-confirmation-2026-12-13-option-a.md),
which speaks of lifecycle legality where the supplement says domain
legality.

| | The question | Whose answer |
|---|---|---|
| **Event admissibility** | Does this event legitimately apply to the state the record now holds? | The record's keeper, against the current authoritative state |
| **Domain legality** | Is the change it reports one the domain's rules allow? | The domain the fact belongs to |
| **Actor authorisation** | Was the actor entitled to do or decide it? | Whoever holds, and whoever locates, the authority |
| **Historical evidence** | What does the entry show happened? | Any reader; it is evidence, whatever the other three answers are |

The first three questions are worded after the confirmation of
13 December ("Event admissibility against the current authoritative
state") and the working definitions kept by the Architect's delegate
(Operation Parallax architectural source export, 14 Dec 2026, `terminology.md`, "Evolutionary Bridge distinctions —
13 December"; supplementary, and not held in this repository). An event
may be refused as inadmissible, illegal or unauthorised; that something
was attempted is still a thing that occurred, and whether the record
keeps it is part of the
[referral](../../plans/open-decisions.md#decision-point-semantics-and-event-admissibility).

**Decided**
([disposition of Operation Event Horizon](../../context/architect-disposition-2026-12-17-event-horizon.md),
17 December 2026, D-2 and D-3). The first two questions have different
holders. "Events is responsible for the integrity of its records and
associated contracts, including: form and identity; attribution and
provenance; ordering and correlation; appropriate continuity guarantees.
Events does not independently determine the legality of Mission-specific
lifecycle transitions. Distinguish the admissibility of a record from the
legitimacy of the operation it describes." And: "Operational
coordination interprets the executable definition, determines legitimate
progression and establishes fulfilment. Events records the resulting
occurrences."

A reader that knows the domain may still interpret the record:
"Domain-aware projections may interpret historical records using the
applicable recorded definition or authoritative operational results.
They must not introduce a competing source of transition authority."
The definition a record was made under stays apart from what applies
later: "Preserve the distinction between historical execution
definitions and subsequently applicable governance."

The [agreed design of the same day](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md)
states both sides (**Decided**, as relayed and confirmed). The record's
keeper "retains responsibility for record integrity, attribution,
ordering and record-level continuity. It relinquishes responsibility for
operational lifecycle legality, transition guards and adjudication."
It "may protect the guarantees of its own record contract: record form,
identity, attribution, provenance, ordering, correlation and continuity
where justified by ledger semantics. It must not duplicate lifecycle
guards or adjudicate business legality." A progression fact carries
"a reference to the executable definition", and its state names are
"open identifiers". "Do not silently rewrite history." The whole
allocation is on
[operational coordination](./operational-coordination.md#transition-authority).

Where record-level continuity ends and lifecycle legality begins was
left open here on 17 December. The
[reconciliation direction of 18 December 2026](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md)
draws the line in principle (**Decided**, as relayed and confirmed); it
is set out under
[legality and the consistency of the record](#legality-and-the-consistency-of-the-record).
Still open: whether a refused request is kept. Two questions listed here
earlier have moved on. The Python reducers that did both are retired with
Events 13
([ruling of 26 December 2026](../../context/architect-ruling-2026-12-26-events-full-cut.md)),
and a progression fact is decided in direction: it records "the source,
destination and triggering event of an actual transition", with its exact
shape left to design
([disposition of 25 December 2026](../../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md), B2).

**Beside the Chain of Accountability.** That model asks, of each step
from a goal to a lasting effect, who is accountable for it, who
influences it and who is impacted by it. A decision moment is where
those three become practical for one decision: the actor that raises it
*influences*; the holder that decides is *accountable for* the decision,
which is not always whoever is accountable for the Undertaking; and
those the record must stay intelligible to include whoever is
*impacted*. The model stays a conceptual reference and is not adopted
vocabulary ([organisational domain](./organisational-domain.md#who-answers-who-decides-who-acts)).

**Beside the Airlock Problem.** Step 8 of the diagram, the referral, is
where it bites. A referral
that reaches the holder without an intelligible choice produces a
recorded decision that proves no informed judgement
([assurance](../assurance.md#the-airlock-problem)). So what the actor
raises at step 4 of the diagram is what makes the holder's answer worth having: the
rationale, the alternatives and what each would cost. And the last
distinction in the table guards the other side: a decision moment for
every tactical choice trains the holder to assent without reading.

**Beside the existing decision-point contract.** *Evidence, not intended
architecture:* `open-kitty/spec-kitty-events` at
`86df42496c945afbc9cf9c55063edcb431db72ed` (package version 11.5.1),
`src/spec_kitty_events/decisionpoint.py`, `decision_moment.py` and
`docs/events/review-audit-decisions.md`, read by a research agent of
the session that prepared this section.

| The scenario needs | What the contract has | What it does not have |
|---|---|---|
| A decision raised with rationale and context | `DecisionPointOpened`. In its ADR form it requires `rationale`, at least one of `alternatives_considered` and of `evidence_refs`, an actor and the Mission's identifiers. | In its planning-interview form, which is the only one with producer rows in the registry, it carries a question and options and no rationale. |
| Whether the actor may decide | `authority_role` (`mission_owner`, `advisory`, `informed`), `mission_owner_authority_flag` and `mission_owner_authority_path`, all asserted by the producer. | Any check against a source of authority. The path is a free string that nothing reads. No field for a delegation or its scope. |
| Deciding, or referring and waiting | States `open`, `widened`, `discussing`, `resolved`, `overridden`. "Widened" invites participants to a discussion. | A referral to a named authority holder, a pending-on-authority state, or an escalation. A denied-authority event exists as a schema only. |
| The decision kept with its provenance | `DecisionPointResolved`, then `DecisionPointOverridden`; replay fixtures and a reducer. | Who relayed as distinct from who decided. |
| Its relation to governance | Nothing. | Any reference to a directive, an obligation, an allowance or an authorised exception. |
| Its relation to the Mission's commencement | `MissionStarted` exists as a separate event; a decision point carries Mission identifiers as plain strings. | Any check that the Mission exists or has started. |

One thing the contract does beyond shape: its reducer reports, as an
anomaly and without rejecting the event, an ADR-form resolution whose
asserted fields are not a human `mission_owner` with the authority flag
set, and an `llm` actor that claims that role. That is a check of the
record's consistency with itself. It establishes no authority, and so it
agrees with the first distinction in the table above. It also fixes one
role, the Mission owner, as the only holder, where the scenario has
authority delegated within limits and located by the organisation. How
the two meet is
[referred](../../plans/open-decisions.md#decision-point-semantics-and-event-admissibility).

## Five things about history

**Decided.** Five things are kept apart, and none is inferred from
another. A bus or a ledger does not establish completeness or
authoritative reconstruction.

| Thing | The question it answers | What it does not establish |
|---|---|---|
| **Told** (distribution) | Who has been told what happened? | That anything is kept; that everyone interested heard, once and in order |
| **Kept** (durable history) | What was kept, and can it be inspected later? | That it is complete; that a gap would be noticed |
| **Current state** | Where does the work stand now? | That the answer was derived from the history, agrees with it or is current |
| **Reconstruction** | Can where things stood be worked out again from what was kept? | That it can be done at all |
| **Present applicability** | Does what was found or decided then still hold now? | Anything about the record. It is a judgement, made by someone |

```mermaid
flowchart LR
    H["What happened"] --> D["Told"]
    H --> K["Kept"]
    H --> S["Current state"]
    K -.->|"only if complete, ordered,<br/>correlated and interpreted"| R["Reconstruction"]
    K --> A["Present applicability"]
    C["Current circumstances"] --> A
```

*The five are meanings, not components. No edge runs from told to kept,
or from kept to current state, because neither may be assumed.*

Four consequences.

- **A mechanism is not a guarantee.** That something distributes or keeps
  records says nothing about whether what it keeps is complete, ordered or
  enough to rebuild state. Each property has to be established. State
  machines and event-mediated exchange are candidate mechanisms for doing
  so, not assumptions of the domain.
- **Reconstruction has conditions.** It needs facts that are sufficient,
  complete, ordered and correlated, and a defined way of reading them. A
  history can be durable and incomplete, or complete with no agreed
  interpretation.
- **Recording and legitimacy are different.** Establishing that a change
  in the standing of work is legitimate belongs to
  [operational coordination](./operational-coordination.md). A recorded
  fact is not thereby legitimate. Light work may legitimately leave little
  record where nothing required one.
- **Authoritative is not sufficient or complete.** A bus or a ledger does
  not establish completeness or authoritative reconstruction.
  **Candidate:** authoritative means that the record prevails about the
  facts it holds, and nothing more. The practicable guarantee is
  [history integrity](./guarantees.md#history-integrity); what a history
  is authoritative for in a given arrangement is an
  [open matter](../../plans/open-decisions.md#what-operational-history-is-authoritative-for).

History and current state come apart most plainly on
[partial success](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery):
a contribution is kept and the record of it is not. Making the current
state intelligible is the concern of
[operational awareness](./operational-awareness.md).

## Legality and the consistency of the record

**Decided**
([reconciliation direction of 18 December 2026](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md),
as relayed and confirmed). In the direction's words, Events, the
record's keeper here, is to "Record attributed facts, preserve record
integrity and establish consistency of recorded state". It does not
independently decide whether a move was permitted: "Events must not
independently determine whether an operational transition is
permitted."

The direction's example, for the ordered history of one Work Package:

| Recorded, in order | Consistent? | Whose question |
|---|---|---|
| A → B, then C → D | No, "unless an intervening transition establishes C" | The record's: "Detecting that inconsistency is a record-integrity responsibility" |
| A → B, then B → D (illustrative, not in the direction) | Not inconsistent on this ground; duplicates or competing writes could still make it so | The record's |
| Was A → B, or C → D, permitted? | Not a question about the history | [Operational coordination](./operational-coordination.md#transition-authority)'s: "Determining whether A → B or C → D is legally permitted is an operational coordination responsibility" |

*Candidate*, this page's reading: the consistency check needs no
lifecycle, since it compares the state a move starts from with the state
the history established before it, whatever the states are called. It is
close to the *event admissibility* of the table under
[a decision moment during a Mission](#a-decision-moment-during-a-mission),
with one difference: admissibility is asked "against the current
authoritative state", at arrival, while consistency is a property of the
history in its established order, so a predecessor that arrives late
separates the two. *Domain legality* stays with coordination. Nothing in it needs Charter, and the direction does
not want "a dependency between Events and Charter merely to validate
transitions".

**Established order and delivery order.** "Distinguish established
event order from delivery order." The order in which facts were
established is a property of the history. The order in which a copy of
them reached someone is a property of how they were carried, and
[distribution establishes no ordering of facts](../logical-architecture.md#authority-over-meanings-and-contracts).
*Candidate:* consistency is judged against the established order, so a
history is not inconsistent merely because its facts arrived out of
order.

**What the record must still be able to say.** "Missing predecessors,
duplicate events, competing writes and historical recovery require
appropriate record-level semantics." Which semantics is **open**
([worklist](../../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing)).
*Candidate*, as questions each answer must face:

- *A missing predecessor.* A move whose starting state no recorded move
  established. Is it held, kept and flagged, or refused, and is a later
  arrival of the predecessor told from a gap?
- *A duplicate.* The same fact twice. How is it known to be the same
  fact, and not a second, identical move?
- *Competing writes.* Two moves from the same established state. Which
  is established, on what record-level ground, and what becomes of the
  other?
- *Historical recovery.* Repairs and migration seeds written to bring an
  old history into line. What standing does such an entry have, and who
  made it?

*Research, not direction:* four established patterns (Event Sourcing,
Domain Event, Audit Log and Retroactive Event) are read against these
questions, with the approaches that already exist, in the
[Event Horizon research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/established-patterns.md),
on the operator's
[direction of 18 December 2026](../../context/architect-direction-2026-12-18-event-horizon-established-patterns.md).
The research keeps an incorrect entry, which a later entry corrects, apart from two
conflicting decisions that were both legitimate when made, which a later
decision resolves; both originals stay.

*Candidate*, the line these answers keep: a rule that settles one of
them by what a state *means*, such as that a review rejection outranks a
forward move or that only an override may leave a terminal state, is
lifecycle semantics and is not the record's. ADR-0008 names the same
risk ("continuity grows back into legality").

*Evidence, 24 December 2026:* for rows that carry a definition reference,
Events 13 takes record-integrity choices that it states are "interim,
pending that open item, and are not a ruling on it"
(`open-kitty/spec-kitty-events` `COMPATIBILITY.md` at `a0e23a2`, the merge
of #378 on `main`, lines 319 to 343, "Interim record semantics", read
first-hand): a discontinuous row is reported and not applied; a work
package without 12.x history starts its referenced rows from `null`; a
disagreeing duplicate keeps its canonical-minimum row; and no row is
exempt, `force` and `migration:` rows included. They are evidence of one
realisation; the questions above stay open. The write service is "recorder
only" ([the Architect's answers on Events 13](../../context/architect-answers-2026-12-24-events-13.md)).

*Evidence, 27 December 2026* (`open-kitty/spec-kitty-events` at `f141778e`:
Events ADR-0012 and
[`docs/architecture/ordering-and-reduction.md`](https://github.com/open-kitty/spec-kitty-events/blob/f141778e/docs/architecture/ordering-and-reduction.md),
read first-hand; evidence of one realisation, not intent). Events 13.0.0
settles the record-level semantics of the four cases above, and states them
in its contract. It no longer chooses a canonical-minimum row, as the
24 December evidence above reports.
- **Established order.** The record order is the order in which the write
  service received the rows: a ULID `event_id` it mints above every id the
  ledger holds.
  - `at` is when the writer says the fact occurred. It orders nothing and is
    compared with no clock.
  - `sent_at` is the client's claim of when it sent the write, and no
    projection uses it.
  - No line position is served.
- **A missing predecessor.** A transition whose source is not the state the
  history established is refused by the write service. A ledger line that
  holds one is reported as discontinuous and not applied.
- **A duplicate.** Lines that share an `event_id` and are byte-equal in
  their RFC 8785 form are one fact, folded once.
- **Competing writes.** Lines that share an `event_id` and differ are none
  of them applied, and none is chosen by its position. They are reported,
  and the projection they touch is marked. Of two moves from the same state
  with different ids, the write service refuses the second as discontinuous
  (Events ADR-0012, F3, with the per-ledger lock of Events ADR-0010).
- **Historical recovery.** Events builds none: no migration, no upcaster,
  and Core does not seed.

The projections Events serves are folded from those rows and judge nothing,
as "Projections, not judgement" has it. They cover a work package's state,
last transition, recorded review result, claims and subtasks, and a
Mission's counts and position. Whether these choices answer the open item is
the Architect's to say. The rulings behind them are relayed from the Events
session and recorded in its Mission specification.

*Since 25 December 2026* (**Decided**,
[disposition of Events 402](../../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md), section E, and the
[rulings and answers of the same day](../../context/architect-rulings-2026-12-25-events-ledger-and-write-route.md), confirmed first-hand). The
direction holds at every scope, the undertaking's own progression included:
"The distinction between recording progression and deciding progression
applies equally at every scope." Events is "a simple ledger: ledger checks
only; no state logic or calculated state". It keeps "structural
validation, identity, attribution, ordering, correlation, idempotency,
concurrency, durable append, retrieval and record-level continuity checks"
(E1). The continuity check is state-valued: asked, the Architect chose to
keep a subject's last destination and compare it with the row's source,
as the table above does. A previous-event identifier or expected-tail
precondition is legitimate where a real consumer requires it, scoped to
the progression or resource, with no mandatory global chain (E2). Events
serves history and "the latest unambiguous recorded position", and reports
inconsistencies "without adjudicating conflicting operational outcomes"
(E4); the latest recorded destination "is a factual projection, not a
lifecycle judgement" (B1). Which record-level semantics apply to the four
cases above stays open.

*Since 26 December 2026* ([ruling on the full cut](../../context/architect-ruling-2026-12-26-events-full-cut.md), confirmed
first-hand). Events records, persists and retrieves operational facts,
"including useful factual projections": the recorded current state, claims,
recorded reviews, annotations and progression history. It does not determine
methodology, whether a review is required, or whether evidence satisfies
requirements (confirmed later that day through Events' ADR-0011). Asked how this reads
with "no state logic or calculated state", the Architect answered
"Projections, not judgement". The option chosen reads: Events may fold its own
records into factual projections, and never decides legality or what should
happen. The evidence cited above predates the ruling; the published
contracts are now authoritative.

**Readable without Charter.** Charter's absence limits interpretation,
not the record, and the definition work was carried out under is kept
apart from the governance that applies now; both are stated, in the
direction's words, under
[an interface built on the record and Charter](../logical-architecture.md#an-interface-built-on-the-record-and-charter).

## Historical evidence and current applicability

**Decided.** A record that work was completed or accepted at an earlier
point does not establish that its contribution remains present or
applicable in the current result. Accurate historical evidence is
preserved, and a representation of the current state makes no unsupported
claim about continuing validity or availability
([disposition, 3.4](../../context/architect-disposition-2026-12-11-hidden-treasure.md)).
The same holds of findings, decisions and assurance: historical evidence
does not establish present applicability (I-06).

### Recorded as done, no longer present

A case observed in one existing product, cited as evidence and not as
intended architecture (finding F7; see [Sources](#sources)).

Two Work Packages ran in parallel, each with a declared scope of files.
The attempt on the second also changed a file in the first one's scope.
Each was reviewed within its own scope and accepted. Incorporation of the
second was refused because the two overlapped. The stated remedy was
followed, and the overlap was resolved in favour of the second one's
version. At the end:

- the result held the second Work Package's version of the file;
- the first Work Package's reviewed change was not in the result;
- both Work Packages were recorded as done, and validation passed.

Every entry in the record is true as history. The first Work Package was
performed, reviewed and accepted. The record does not establish that the
reviewed contribution is in the current result, and here it was not.

The landing may itself have been legitimate: the resolution that replaced
the change was reviewed too. What was missing is that nothing connected it
back to the standing of the first Work Package. No one was told that an
accepted contribution had been superseded.

A non-software case has the same shape. A chapter is proofread and marked
done. A later merge of the manuscript restores an older draft of that
chapter. The proofreading record is true. The book in hand does not
contain the corrections.

### What an actor does differently

- **The history is kept as it is.** "Accepted on that date, by that
  reviewer, in that form" stays true and is not rewritten to match the
  present.
- **A current-state answer says what it rests on.** "Recorded as accepted"
  and "present in the current result" are different answers. Where only
  the first is known, only the first is claimed.
- **Presence is established from the result.** The contribution itself is
  the witness. Whether it is still there is found by looking at the
  result, not by reading the record again.
- **A divergence is surfaced, not settled silently.** Restoring the
  contribution, accepting that later work supersedes it, or reopening the
  Work Package is a decision for whoever may
  [decide its disposition](./work-packages-and-execution.md#contribution-and-disposition).
  The record of acceptance is not that decision.
- **Reassessment is proportionate.** A changed expectation or a changed
  result does not automatically invalidate unrelated work. What is
  reassessed is what the change touches.

Who notices that a recorded decision or assurance has lapsed is
[not settled](../../plans/open-decisions.md#left-to-solution-design). **Candidate:** whoever relies on it for a present claim
checks it against present circumstances, and the party that changes a
result reports what it replaced
([protection against silent overwrite](./guarantees.md#protection-against-silent-overwrite)).
What an [assurance claim](./organisational-domain.md#assurance-claims)
establishes, and for how long, is stated with the claim.

## Authority over recorded meanings

**Decided.** Authority over a meaning or a contract follows domain
responsibility, not repository boundaries or ownership of an
implementation. Owning an event envelope or a delivery mechanism does not
establish ownership of the meaning an event conveys
([disposition, Decision 2](../../context/architect-disposition-2026-12-11-hidden-treasure.md)).

The six things kept apart, from architectural meaning to implementation,
are set out once under
[authority over meanings and contracts](../logical-architecture.md#authority-over-meanings-and-contracts).
For the fact "this contribution was accepted": what acceptance means is one
thing, who may say it another, the message format a third, and a board
built from the record is a derived representation of it.

**Candidate.** The meaning of a recorded fact belongs to the domain in
which it came to be true: acceptance to whoever holds the authority to
accept, the standing of a Work Package to operational coordination, what
governance applied to the context that set it. Keeping the record is a
[generic capability](./README.md#generic-capabilities), used in the
measure governance and the work require. Whoever keeps or carries a record
does not thereby define what it means.

A consumer may keep a derived representation where that is useful,
provided it does not become a competing authority on the meaning. Which
repository, package or service is responsible for each contract is a
solution-design decision where it is not already established. Core is not
required to conform to an intended Events contract that has not been
sufficiently described; the Charter obligation stands
([ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md),
[ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md);
[the contracts Core adapts to](../../plans/open-decisions.md#the-contracts-core-adapts-to)).

For exchanges between domains, the same distinctions are applied on the
[collaboration view](./collaboration-catalogue.md#what-a-contract-states).

## Sources

- [Direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md),
  section 11 and diagram G of section 14: the decision-moment scenario
  and the distinctions to preserve.
- [Reconciliation direction of 18 December 2026](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md),
  part 1 and part 2: legality and the consistency of the record, and
  reading without Charter.

- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decision 2 and section 3.4, recorded in
  [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md).
- [Reconciliation direction](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  and
  [baseline direction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
  of 11 December 2026: proportionate traceability, operational history
  and evidence, and the decision on Undertaking.
- [First commission](../../context/architect-direction-2026-12-11-untangled-kitty.md)
  and [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
  of 11 December 2026: the information categories, the researcher example
  and the conditions for reconstruction.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md):
  D-07, D-13, D-19; I-06, I-07; journeys UJ-05, UJ-06, UJ-10, UJ-11,
  UJ-12 and UJ-17.
- [Purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md),
  8 December 2026: the same concern stated for engineering practice.
- Evidence for the F7 case:
  [Hidden Treasure, operational evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/operational-evidence.md),
  finding F7 and probe P-5, reproduced by execution against
  `open-kitty/spec-kitty` at commit
  `b7b31eceeb1a84342a4707726191bd95f5b69356`. One implementation, one
  commit, mechanical reviews; the probe did not test a stray change that
  causes no conflict.
- How this page was reconciled, and the earlier text
  ([revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/decisions-and-operational-history.md)):
  [Operation Clear Deck](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md).
