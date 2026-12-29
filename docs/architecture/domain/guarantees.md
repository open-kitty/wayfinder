---
title: Qualities, invariants and guarantees
description: Design qualities D-01 to D-27, semantic invariants I-01 to I-08, and the four practicable guarantees with their common condition, responsible parties and breach tests.
doc_status: active
updated: 2026-12-29T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-29T14:52:30Z
type: Architecture
kind: Explanation
tags: [domain-architecture, guarantees, invariants, desiderata, intended-architecture]
audience:
  - profile: architect
    guidance_text: The four guarantees are your direction made practicable, with your answer of 12 December 2026 on overwrite and undo. Conditions, parties and breach tests are Candidate.
  - profile: kitty-maintainer
    guidance_text: Nothing here withdraws or weakens a guarantee a product already supports. Which those are is a worklist matter.
  - profile: software-engineer
    guidance_text: The qualities and invariants are design aids. None is a feature to build, a field to add or a check to pass.
  - profile: innocent-bystander
    guidance_text: An invariant says one fact does not prove another. A guarantee is a promise someone has to keep, so it says who and under what conditions.
related:
  - architecture/domain
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/invariants
  - architecture/quality-attributes
  - architecture/arrangement-statements
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/untangled-kitty-acceptance-material-2026-12-11
  - context/architect-answers-2026-12-12-first-assembly
---

# Qualities, invariants and guarantees

*View: domain decomposition.*

This page is the one home of three lists: the design qualities by which
alternative designs are compared, the semantic invariants that forbid
certain inferences, and the four guarantees the architecture intends
someone to provide. How the guarantees bind the logical architecture is
on [guarantees and invariants](../invariants.md).

## Kinds of statement

Four kinds of statement are kept apart, so that none becomes another by
repetition.

- A **semantic invariant** forbids an inference: one fact does not
  establish another. It is kept by not inferring. Nobody has to act for
  it to hold.
- A **guarantee** is something intended to hold that someone has to
  provide. It has conditions, a responsible party, an applicability and
  limits. A guarantee never claims knowledge that the party providing it
  cannot have.
- An **existing supported guarantee** is something a product already
  promises. It stays in force until an explicit authorised decision
  changes it.
- A **hypothesis** proposes an explanation, to be tested against
  evidence. It does not become a guarantee because the design adopts a
  distinction it suggested. That independent lifetimes explain a family
  of past incidents is a research hypothesis; that an established
  dependency stays satisfied is a guarantee the design intends.

A **design quality** is none of these. It states a benefit to weigh.

## Design qualities D-01 to D-27

The guiding qualities of the intended design, used to compare alternative
realisations. They are reasoning and validation aids. They are not an
inventory of features, and no row is a check to pass. The wording is that
of the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
which holds the full text. Particular weight is placed on D-01 and D-12:
capabilities that today come as one indivisible package are to be useful
separately and combinable.

| Id | Quality | Intended benefit |
|---|---|---|
| D-01 | Proportionate coordination | Simple undertakings remain simple. |
| D-02 | Independent lifetimes | Activities, contributions, resources and assurance can evolve independently. |
| D-03 | Operational autonomy | Participants retain discretion within legitimate constraints. |
| D-04 | Asynchronous collaboration | Participants need not be simultaneously available. |
| D-05 | Execution independence | Coordination does not prescribe execution environments or mechanisms. |
| D-06 | Contribution independence | Useful results remain intelligible independently of their production environment. |
| D-07 | Semantic integrity | Operational facts, assessments, decisions and outcomes remain distinguishable. |
| D-08 | Non-interference | Participants do not inadvertently destroy or invalidate independently produced work. |
| D-09 | Practicable recoverability | Interrupted or unsuccessful activities leave intelligible recovery options. |
| D-10 | Dependency continuity | Required capabilities, information and contributions remain available or are appropriately substituted. |
| D-11 | Contextual governance | Expectations and decision authority remain applicable to the undertaking. |
| D-12 | Composability | Coordination, isolation, incorporation and assurance capabilities can be combined when needed. |
| D-13 | Operational intelligibility | Participants can understand what happened, what remains outstanding and what requires attention. |
| D-14 | Evolutionary adaptability | Existing operational mechanisms can be substituted without unnecessarily disrupting collaboration. |
| D-15 | Placement independence | Logical associations survive alternative physical arrangements. |
| D-16 | Storage independence | Domain semantics remain independent of storage mechanisms, whilst guarantees available through particular arrangements remain explicit. |
| D-17 | Topological flexibility | Appropriate individual, shared or parallel execution arrangements. |
| D-18 | Mechanical transparency | Participants need not manually orchestrate incidental persistence and retrieval. |
| D-19 | Review signal preservation | Coordination records do not unnecessarily obscure substantive results. |
| D-20 | Bounded accommodation | Coherent supported variation without unlimited operator-specific exceptions. |
| D-21 | Incremental coherence | Meaningful assessable increments. |
| D-22 | Decomposition independence | Decomposition does not unnecessarily prescribe execution arrangements. |
| D-23 | Selective concurrency | Sequencing and parallelisation reflect expected benefits, dependencies and interference. |
| D-24 | Proportionate orchestration | Bounded activity without unnecessary Mission-level administration. |
| D-25 | Recipe independence | Short formulation only. |
| D-26 | Independent coordination dimensions | Planning, orchestration, durability. Short formulation only. |
| D-27 | Context separation independent of physical topology | Short formulation only. |

Notes on reading them:

- D-25 to D-27 were recorded as short formulations. They can be cited;
  they cannot yet be applied as criteria.
- In D-24, "Mission-level administration" means the administration of a
  fuller coordination arrangement. Orchestration sophistication and
  administrative overhead are different things. D-26's list is shorter
  than the
  [characteristics that vary independently](./undertakings-and-coordination.md#characteristics-that-vary-independently),
  which is the current statement.
- The second half of D-16 is the general form of every guarantee below:
  what an arrangement offers is relative to that arrangement, and is
  said.
- D-12 is not the composability of the
  [quality attributes](../quality-attributes.md). The quality attributes
  QA-01 to QA-13 are a separate list for the logical architecture; the
  two are not merged.
- The identifiers D-nn on this page are unrelated to decision records
  numbered in the same form elsewhere.

## Semantic invariants I-01 to I-08

Distinctions to preserve, in the wording of the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md).
They do not imply a separate entity, event store, state machine or
approval ceremony for each. Several of these facts may legitimately
become established through one action.

| Id | Invariant | Semantics on |
|---|---|---|
| I-01 | Termination does not establish fulfilment. | [Objective and Undertaking](./undertakings-and-coordination.md#objective-and-undertaking) |
| I-02 | Production does not establish acceptance. | [Contribution and disposition](./work-packages-and-execution.md#contribution-and-disposition) |
| I-03 | Acceptance does not establish incorporation. | [Contribution and disposition](./work-packages-and-execution.md#contribution-and-disposition) |
| I-04 | Incorporation does not establish permission to retire resources. | [Retirement and deletion](./placement-and-lifetimes.md#retirement-and-deletion) |
| I-05 | Resource retirement does not extinguish outstanding dependencies. | [Custody and continued availability](./placement-and-lifetimes.md#custody-and-continued-availability) |
| I-06 | Historical evidence does not establish present applicability. | [Historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability) |
| I-07 | Technical capability does not confer legitimate authority. | [Who answers, who decides, who acts](./organisational-domain.md#who-answers-who-decides-who-acts) |
| I-08 | An operation must not silently reverse independently produced changes. | [Partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery) |

Seven of the eight say that one thing does not establish, extinguish or
confer another. I-08 is different in form: it forbids an act, so some
operation, and someone answerable for it, has to refrain. It is given its
practicable form [below](#protection-against-silent-overwrite).

An invariant is not a complete contract. It says what may not be
inferred; it does not say who must do what. Where a promise is intended,
it is stated as a guarantee. The eight are not entries in the register
INV-01 to INV-13 of the [logical architecture](../invariants.md), which
has its own numbering.

## The four guarantees

**Decided** as direction: the intent of each guarantee is preserved, and
its enabling conditions, responsible party, applicability and limits are
established
([disposition, 3.2](../../context/architect-disposition-2026-12-11-hidden-treasure.md)).
They are architectural directions, not final contract specifications.
They are to be specified for representative arrangements
([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 4).

The wording of conditions and limits below is **Candidate**. So is each
responsible party, named as a responsibility and not as a component, and
each breach test, which says what would show the guarantee broken. Each
guarantee is written the same way because the same things were asked of
these four. It is not a form to be filled in for every promise in the
architecture. A guarantee is quoted with the arrangement and the path it
holds on; what an arrangement provides toward each is written in its
[arrangement statement](../arrangement-statements.md#what-an-arrangement-declares).

### The common condition

**Half-done work is discoverable without depending only on its
performer.** **Decided:** partial success and outstanding obligations
remain intelligible and discoverable without depending exclusively on the
actor that performed the work (the same section 4). **Candidate:** where
effects cannot be kept in one act, an open attempt or an operation intent
is kept where a successor looks before the first effect, or each effect
names the work and attempt it belongs to; the arrangement says which
([two classes of operation](./placement-and-lifetimes.md#two-classes-of-operation)).
Whoever next takes up the work or relies on its record looks, at the
moments [presence](./placement-and-lifetimes.md#presence) is owed.
Recovery by another records only what the destinations witness, as a
named recovery actor, and reports neither completion nor acceptance on
the performer's behalf. *Breach test:* an operation is half done across
destinations and nothing but the departed performer could have shown it;
or a recovery recorded a completion, or an acceptance, that nobody
stated. The condition serves all four guarantees below.

### History integrity

*Desired property.* Where an arrangement keeps a record of work, an
expected entry that is missing, altered or contradicted can be detected
against a witness independent of the record: by the keeper wherever it
already holds that witness, and by whoever relies on the record for a
claim about the present, at the moment of relying. Two recorded facts
that conflict are a conflict to surface, not an order to compute.
Whether the record also prevails about the facts it holds is a Candidate
reading of "authoritative", and open.

*What it needs.* Two things outside the record itself. **Expected
evidence**: governance and the arrangement establish what is expected to
be recorded for this work. Light work may expect one opened-and-closed
record, or nothing. **An integrity witness**: something independent of
the record against which it can be compared, such as the contribution it
describes, a second copy, a count or chained digest, or the version
history of the place where the record is kept. The arrangement names the
expected evidence, the witnesses and who checks each.

*Who provides it.* Whoever sets the applicable expectations says what
must be kept. Whoever performs or coordinates the work sees that the
expected evidence reaches the record. Whoever keeps the record preserves
what it accepted and checks it against the witnesses it holds: the
operational record under one Candidate reading, or the custodian under
the other
([who keeps coordination records](./information-ownership.md#who-keeps-coordination-records)).
Whoever relies on the record checks it with the witness that claim
needs, usually the result itself: that is the minimum, and the only check
owed when nothing else was arranged. *Alternative:* the reader's check
only, which leaves a truncated record accepted by its own keeper. What a
history is authoritative for is on the
[worklist](../../plans/open-decisions.md#what-operational-history-is-authoritative-for).

*Applicability and limits.* No claim is made that a history can
universally detect its own truncation. Completeness is claimed only up to
the expected evidence. The absence of a record establishes nothing.
Nothing is promised if the record and every witness are lost together.
Work for which nothing was expected to be recorded is outside the
guarantee, not a failure of it.

*Breach test.* A record that is not an extension of what its keeper last
accepted is accepted and relied on as whole; or a reader is given an
empty history when the place could not be reached; or a second record is
started elsewhere and taken as authoritative.

Related: I-06; D-07 and D-13; journey UJ-17;
[five things about history](./decisions-and-operational-history.md#five-things-about-history).

### Continued availability

*Desired property.* A dependency that has been established, on a
contribution, a result, a decision or a capability, stays satisfied until
it is discharged, transferred, substituted or otherwise legitimately
resolved. A retirement or deletion that would extinguish it does not go
ahead as it stands: it is refused with its reason, or the dependency is
first resolved. Notice afterwards is owed as well, and never by itself
fulfils the guarantee.

*What it needs.* The dependency must have been established. **Decided**
([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.4): an established dependency has an identifiable dependent
party or undertaking, an identifiable provider or responsible party, an
intelligible description of what must remain available, and conditions
under which it is satisfied, transferred, substituted or discharged. No
universal dependency registry, mandatory declaration ceremony or
indefinite retention is required; what is kept is proportionate to the
guarantee given. **Candidate:** it is established when the custodian
holds it where it looks when it acts, and the check holds at the act or
the arrangement states the window.

*Who provides it.* The provider or responsible party named when the
dependency was established. Responsibility for pursuing an Undertaking
does not by itself make its accountable party responsible for everything
the Undertaking depends on (**Decided**, the same section).
**Candidate:** the provider is the custodian that answered *held*, at the
moment it would retire or delete; the dependent states and withdraws the
[need](./work-packages-and-execution.md#dependencies); whoever cancels or
abandons work consults the needs already known
([worklist](../../plans/open-decisions.md#who-keeps-an-established-dependency-available)).

*Applicability and limits.* A need never established is not protected:
the party retiring a resource cannot honour a need it has no means of
seeing. It does not mean keeping everything for ever, or preserving the
environment in which a contribution was produced. A copy, a transfer or
an equivalent may meet the need; whether a substitute is adequate is
judged by whoever relies on it, or by whoever may decide for them. A
custodian that cannot consult where holds are stated treats the answer
as not established: it does not delete, and may retire reversibly and
report. *Alternative:* proceed and report, which permits a loss the
dependent could not prevent. A destination that plays the Coordination
role is itself depended on by every pending operation that reads it.

*Breach test.* After a supported retirement, deletion or cancellation,
something a hold names is unreachable and no resolution was recorded; or
something was deleted while holds could not be consulted. Late detection
with nothing lost is a shortfall in when the check is made, not a breach
by loss.

Related: I-04 and I-05; D-02, D-06 and D-10; journeys UJ-07 and UJ-09;
[custody and continued availability](./placement-and-lifetimes.md#custody-and-continued-availability).

### Applicable expectations

*Desired property.* A participant can establish which expectations apply
to a piece of work in its context, and how strongly: as guidance or as
obligation. The answer is one of *these apply*, *nothing applies* or
*not established*. Each item carries its source and its force. The
answer carries its moment, a reference naming the revision of the
governing content, and what applied to past work stays knowable in
proportion, because that reference is kept with the attempt and with any
acceptance.

*What it needs.* The contexts that bear on the work are identifiable,
and there are stated semantics for selecting expectations from those
contexts, for combining them, and for precedence between them; they are
developed within the Charter problem space and are an
[open decision](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine).

*Who provides it.* Whoever offers and maintains ways of working answers
for their content; whoever adopted an expectation in a context answers
for its force there; the responsibility that establishes what applies
gives the answer; delivering guidance to the performer answers for its
completeness to that performer on that attempt, or says what was left
out; the participant that asked is responsible for acting on it.

*Applicability and limits.* The guarantee holds as far as the selection,
combination and precedence semantics have been stated; they are not yet
stated in full. Where two binding expectations collide and no stated
precedence resolves it, the answer is "not established", which is a
legitimate answer. The conflict is surfaced to someone entitled to judge.
It is not resolved silently by the actor it binds. An answer from a copy
names the copy's revision and does not claim currency. Establishing what
applies is never a finding that it was complied with.

*Since 21 December 2026.* For the material composed from packs within
an adopted closure, precedence and the required-presence floor are now
stated (**Decided**,
[consolidated handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md),
Keystone ruling Q1;
[rulings A and B](../../context/architect-rulings-2026-12-21-keystone-gaps.md);
read on [composing packs](./knowledge-establishment-and-guidance.md#composing-packs)).
Two holders of which neither builds on the other are a contest, "settled
only by an overrides entry from a common dependent", with "No depth or
order tie-breaks" (ruling A). Where two `overrides` entries would each
settle the same contest, the settlers are themselves a contest: the one
that builds on the other wins, and if they are unordered "the composition
is refused and surfaced until a common dependent settles it" (**Decided**,
[the Architect's answer 5 of 21 December 2026](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#5-two-settling-overrides-ruling-a-applied-recursively)).
How a contest that no override settles is otherwise handled is Charter's
realisation; by this guarantee, no silent winner is
chosen, and what applies on that point is "not established". Combination and precedence across contexts are
still the open decision linked above. "How strongly" is read with
Keystone D6: force comes from adoption and applicability, not from an
author's label
([five normative concerns](./knowledge-establishment-and-guidance.md#five-normative-concerns)).

*Breach test.* An actor was bound by an expectation it could not have
found; or two askers about the same work at the same reference received
different answers; or an obligation was delivered indistinguishable from
guidance and then enforced; or an unreachable source was reported as
"nothing applies"; or an actor proceeded on an expectation it chose for
itself among conflicting ones.

Related: I-07; D-03 and D-11; journey UJ-12;
[establishing what applies](./contextual-governance.md#establishing-what-applies).

### Protection against silent overwrite

*Desired property.* Within supported operations, an operation does not
silently duplicate, overwrite or reverse work that was produced
independently of it: on incorporation, on retry or during recovery.

**Decided**
([answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md#3-silent-overwrite-and-undo)).
A supported operation includes any reconciliation it asked for, and
reports what it replaced to whoever holds that work's disposition.
Restoring everything after a failed landing is a guarantee of the Git
arrangement, where it keeps its force and is not weakened; it is not a
guarantee of the domain. Withdrawing an already-published effect is a
decision, not an automatic undo.

*What it needs.* A destination that can detect prior effect or concurrent
change, and an operation whose writes are conditional on what it saw, or
an arrangement that states the window. Where the replaced content cannot
be attributed to a contribution, the arrangement says so; the duty to
report stands.

*Who provides it.* Whoever performs the operation. Custody applies the
condition and bears witness. On detection the operation refuses,
reconciles or offers a recovery, and its outcome tells accomplished
effects from outstanding obligations, per destination. It leaves no
record of acceptance or incorporation standing for content it knows it
replaced. The holder of the replaced work's disposition decides what follows
([partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery)).

*Applicability and limits.* The protection is stated per arrangement.
Where a destination cannot detect prior effect or concurrent change, it
is not available there, and the arrangement says so. Changes made
directly on storage that no operation asked for or carried are outside
it. An overwrite that someone entitled to decide has chosen, and that is
reported, is not silent; the guarantee concerns the silence, not the
replacement. Effects of an attempt ended by takeover are refused where
the destination can tell, and otherwise arrive as evidence and a
conflict ([takeover](./work-packages-and-execution.md#silence-takeover-and-exclusivity)).
Restoration is promised only by an arrangement that says so.

*Breach test.* After a supported operation, including a resolution it
asked for, content named by an acceptance is absent from the Target, its
Work Package reads complete, and no report reached the holder of that
package's disposition; or independent work is lost, duplicated or reversed without a report; or a
retry produced a second, different record of one act; or an effect of an attempt ended by takeover advanced the
standing of the work.

Related: I-08; D-08, D-09 and D-16; journeys UJ-04, UJ-08 and UJ-17.

## Existing supported guarantees

This section concerns existing software products.

**Decided.** Existing supported guarantees are not silently weakened.
The upgrade, integrity and recovery guarantees that a product supports
today stay binding until an explicit authorised decision changes them. A
material change to an obligation, to the conditions under which it is
supported or to an accepted risk needs explicit architectural
consideration.

How compatibility obligations arise, and what holds regardless, is on the
principles page
([historical availability is not a maintenance obligation](../../context/principles.md#historical-availability-is-not-a-maintenance-obligation)).

The four guarantees above restate intent in a form that can be kept. They
withdraw nothing. Where a product already promises more than the
practicable wording, that promise stands as a guarantee of the
arrangement that makes it: restoring everything after a failed landing is
a guarantee of the Git arrangement, where it keeps its force and is not
weakened (**Decided**, above). On which paths the existing tool provides
it is evidence
([arrangement statements](../arrangement-statements.md#existing-guarantees-and-their-purposes)).
Where a product falls short of something it already
promises, that is a defect for its maintainers to assess, not a reason to
restate the promise downward.

**Decided** ([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 4). Existing implementation behaviour is not ratified
indiscriminately: the objective is "to preserve meaningful guarantees, not
to sanctify the current implementation". Five things are distinguished:
intended and applicable guarantees; observed implementation behaviour;
existing assurance evidence and its limitations; incidental implementation
constraints; and candidate guarantees and unresolved architectural
expectations.

The existing guarantees, reduced to six purposes with their form in the
Git arrangement, are a Candidate reading on
[arrangement statements](../arrangement-statements.md#existing-guarantees-and-their-purposes).
Which of them bind, and in which form, is on the
[worklist](../../plans/open-decisions.md#which-existing-guarantees-are-supported).

## Sources

- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: section 3.2, recorded in
  [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md).
- [Operation Clear Deck commission](../../context/architect-direction-2026-12-11-clear-deck.md),
  section 7: the five things distinguished for a guarantee; its
  [disposition](../../context/architect-disposition-2026-12-11-clear-deck.md),
  sections 2.4 and 4.
- [Architect's answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md),
  answer 3. The design behind the common condition, the Candidate wording
  and the breach tests:
  [Operation First Assembly](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md).
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
  11 December 2026: D-01 to D-27 and I-01 to I-08 in full, with the
  journeys and their criteria. Its standing: agreed design direction and
  candidate criteria.
- [Reconciliation direction](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  and
  [first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md)
  of 11 December 2026: the kinds of statement; existing supported
  guarantees.
- Evidence and feasibility arguments, and how this page was reconciled:
  [Operation Clear Deck](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md)
  and the
  [Hidden Treasure capability assessment](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/capability-assessment.md).
