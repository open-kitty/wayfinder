---
title: Logical architecture
description: The logical responsibilities of the Spec Kitty ecosystem, the separations between them, authority over meanings and contracts, and the direction of adaptation.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Architecture
kind: Explanation
tags: [boundaries, responsibilities, contracts, intended-architecture]
related:
  - context/architect-ruling-2026-12-26-events-full-cut
  - architecture/domain
  - architecture/invariants
  - architecture/candidate-realisations
  - architecture/domain/information-ownership
  - architecture/arrangement-statements
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/architect-answers-2026-12-12-first-assembly
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
  - context/architect-answers-2026-12-21-keystone-reconciliation
sidebar:
  order: 3
---

# Logical architecture

*View: logical architecture.*

This page names the responsibilities that together provide the
[capabilities](./domain/capabilities-and-realisations.md#capabilities) the
problem space asks for. It says what each is for and what it does not own,
which separations hold between them, where authority over a meaning or a
contract lies, and who adapts when a contract and its consumer disagree.

The responsibilities are **logical**. They are not packages, repositories,
processes, services or deployment units. One thing may realise several of
them, one of them may be split across deliverables, and a human practice may
realise one with no software at all. Packaging and deployment are
[left to solution design](../plans/open-decisions.md#left-to-solution-design).

## The responsibilities

**Candidate.** The ten candidate responsibilities, as three
[worked collaborations](./domain/information-ownership.md#worked-collaborations)
left them. It allocates nothing to a component. *Alternative:* the earlier
cut, with awareness kept with the record and custody reconciling and
recovering. Whose concern each capability is,
is in the
[capability view](./domain/capabilities-and-realisations.md#capabilities);
the authority for each operational fact is on
[information ownership](./domain/information-ownership.md#who-is-the-authority-for-what).

| Responsibility | Purpose | What it decides | Authoritative for | Does not own |
|---|---|---|---|---|
| **Answering for an Undertaking** | Establishes the pursuit, its Objective and scope; answers for it; judges fulfilment. Holds what is outstanding when no one coordinates. | To establish, amend or end. Fulfilment. Who coordinates, including replacing a coordinator. | Objective, scope, accountable party, the fulfilment judgement. | How work is coordinated or performed. Objectives above Undertakings stay with strategic coordination; no collaboration exercised them. |
| **Coordinating work** | Carries the Undertaking through under any arrangement. | What work there is; who is asked; what may continue; takeover; what follows each ending; to incorporate; when the arrangement ends. | Work Package statement, identity and standing; arrangement state; needs; referrals; who holds each outstanding obligation. | The content of governance. Performing. What a destination holds. Who has authority. The keeping of the record. |
| **Establishing what applies** | Gives one combined, referable answer for this work, here, now. Offers recipes with the force governance gave them. | Nothing about the work. How items combine, within the Charter problem space. | The answer and its reference; the standing of each item against the others. Force belongs to whoever adopted the item. | Who holds authority. Enforcement. Compliance. The native form a performer takes. |
| **Establishing who may decide** | For a decision, says: a holder with scope, no one, or not established. | Nothing. | The answer, and how the holder's authority was established. It may be a person's answer or a document. | The decision. Technical permission and labels establish none of it. |
| **Performing work** | Carries out attempts, and operations on destinations: handing in, incorporating, reconciling, recovering. Reports attributably. | How to do the work; whether a finding is worth reporting; whether a decision is its own to make. | Its own report, as evidence; taking on, declining or giving back work (X-51); the operation intent it declared; what it reconciled. | The standing of work. Dispositions. What follows. |
| **Delivering guidance to the performer** | Prepares the answer on what applies, and authored material a performer may use, in the form this performer takes, in proportion to this attempt and the harness, never silently omitting a consequential obligation and naming what it could not express or left out ([harness adaptation](#harness-adaptation)). | Nothing. | Nothing; all it produces is derived, and says what it was derived from. | Deciding what applies. The performer-neutral answer exists without it. Starting, coordinating or recording work. Making what it prepares available in an environment, which is environment provisioning ([D3](#three-responsibilities-around-native-delivery)). |
| **Providing places to work** | Provides a place to perform, isolated where that is wanted and not otherwise. | Nothing about the work. | That an environment exists, and for whom. | Anything that must outlive the environment. |
| **Custody of contributions and results** | Holds what work produced, in the Target and Contribution roles. Applies conditional effects. Answers what is held and whether named content is present. Keeps holds. Carries out retirement. | To refuse an effect, a hold or a retirement, with the reason. | What each destination holds now; contribution identity; holds; that a retirement happened and where the content went. | Acceptance, incorporation and retirement decisions. Reconciliation. The meaning of coordination entries. |
| **Operational record** | (Three-way reading; under the other, custody keeps these facts and this row states only what must be kept.) Keeps operational facts in the Coordination role: accepts an attributable entry, preserves it, checks it against the witnesses it holds, answers what was recorded and what is open. | Whether an entry is admissible, and whether the recorded history is consistent: "A → B" followed by "C → D" "is inconsistent unless an intervening transition establishes C" (**Decided**, [direction of 18 December 2026](../context/architect-direction-2026-12-18-event-horizon-reconciliation.md), as relayed and confirmed). Nothing about work. | That a fact was recorded, by whom and when; the integrity and consistency of the record. | The meaning of a fact, which stays with its author. Progression: **Decided** ([disposition of 17 December 2026](../context/architect-disposition-2026-12-17-event-horizon.md), D-2), the record's keeper "does not independently determine the legality of Mission-specific lifecycle transitions"; whether a move was permitted is coordination's ([legality and the consistency of the record](./domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record)). Dispatch. |
| **Awareness and presentation** | Tells a named addressee what they need to know. Shows standing in the reader's terms, with source and age. Puts choices to people in a form they can judge. | Nothing. | Nothing; all of it is derived and says so. | Any state. General distribution of events: no collaboration needed it. |

Notes on the table:

- **Custody sits with work context. Decided**
  ([disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
  section 2.3;
  [who is concerned with what](./domain/placement-and-lifetimes.md#who-is-concerned-with-what)).
  Custody of contributions and results is distinct from the recording and
  preservation of operational facts: two logical responsibilities, which
  need not be separate domains, bounded contexts, deployed services or
  stores. One thing may realise both. *Evidence, not direction:* in the
  existing Git arrangement one repository carries both
  ([arrangement statements](./arrangement-statements.md#the-existing-git-arrangement)).
- **Who keeps the Coordination destination's records** has two readings.
  Both are **Candidate**; the Architect left the question open for the first
  implementation to test. The table shows the three-way split as the working
  Candidate, with the alternative beside it. For the operational facts that
  Events records, persistence is Events' since 25 December 2026
  ([who keeps coordination records](./domain/information-ownership.md#who-keeps-coordination-records)).
- **Decision and disposition holders are not among the ten.** The holder of
  a decision or of a disposition is an actor, such as a person, a role or a
  document. It is entitled through *Establishing who may decide*, and the
  record holds its statements as that holder's statements
  ([information ownership](./domain/information-ownership.md#who-is-the-authority-for-what)).
  **Candidate.**
- **Incorporation has no row; it has three parts** (**Candidate**):
  coordination decides, an incorporating party performs, custody applies
  the effect conditionally
  ([incorporation in three parts](./domain/placement-and-lifetimes.md#incorporation-in-three-parts)).
- **The responsibilities are candidates. Decided**
  ([disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
  section 2.6): the ten are retained as candidates, and "Neither the
  original seven nor the revised ten constitute a required decomposition."
  They are to be validated through constructive design. "Responsibilities
  must earn their existence through the work they perform." A component
  architecture is not derived by giving each responsibility its own
  software component.
- **Recipes and binding governance** behaved as one responsibility with a
  rule per kind (**Candidate**). Whether they are one or two is
  [open](../plans/open-decisions.md#recipes-and-binding-governance-in-charter).
- **Who may decide** may be realised wholly by an organisation, outside any
  software ([organisational domain](./domain/organisational-domain.md#realisation)).
- **Ten responsibilities are not ten bounded contexts**, and not ten
  components. See [semantic boundaries](#semantic-boundaries).

### Carried together, and not fused

**Candidate.** One realisation may carry several rows. The first table
gives combinations the collaborations showed to be reasonable. The second
gives distinctions a realisation keeps even when one thing carries both
sides.

| May reasonably be carried together | Shown by |
|---|---|
| Answering for an Undertaking, coordinating and accepting, by one actor | A direct operation. No mandatory separation of duties is introduced where it serves no applicable purpose (**Decided**, Clear Deck disposition, section 2.2). |
| Custody and the operational record in one store | A co-located arrangement. The [arrangement statement](./arrangement-statements.md#what-an-arrangement-declares) then says the record's witness is not independent of its place. |
| Coordinating work and the operational record | A status store that validates moves: the check is a mechanism the coordinating actor uses. |
| Establishing what applies and delivering guidance | Direct invocation, where the answer travels with the request. |
| Providing places to work and custody | A working place that also holds the contribution. |

| Must not be fused | Why | A design this excludes |
|---|---|---|
| A performer's report with a disposition | A report is evidence ([INV-09](./invariants.md#inv-09-outcomes-are-evidence-not-authority)). | Closing an attempt record marks the work accepted. |
| Being able to write a destination with authority over it | Authority is established, not inferred from permission, and differs per destination ([I-07](./domain/guarantees.md#semantic-invariants-i-01-to-i-08)). | Permission to write a coordination fact used as permission to change the Target. |
| A derived view with the fact it shows | One authority per fact ([INV-03](./invariants.md)). | Two stores each declared authoritative for one fact, with no witness for divergence. |
| An environment's lifetime with a contribution's | They [end separately](./domain/placement-and-lifetimes.md#things-that-end-separately). | Removing a working place removes the only copy, or the only handle on a hold. |
| A recipe's state names with shared standing | The meaning of standing is shared; a lifecycle is a recipe's ([work progression](#authority-over-meanings-and-contracts)). | A lane list as the definition of where work stands. |
| A grouping, such as a lane, with work identity, a hold or an environment | Grouping is [optional](./domain/work-packages-and-execution.md#decomposition-and-execution-arrangement), an arrangement and not an identity. | A hold or a dependency addressed to a lane. |
| The performer-neutral answer on what applies with its native form | The reference is kept by the neutral answer ([separations](#separations-the-boundaries-protect)). | Guidance that exists only as one harness's prompt. |
| The operation that incorporates with bookkeeping, teardown and retention | Each has its own authority and its own failure. | One command that cannot incorporate without retiring. |
| Delivering into a performer's native form with compulsory mediation | Delivery informs a performer. A native artefact may be a pointer to another capability, including consultation or coordination; what must not be fused is unnecessary compulsory mediation ([harness adaptation](#pointers-and-mediation)). **Decided** ([disposition of 16 December 2026](../context/architect-disposition-2026-12-16-native-kitty.md), D2). | A native artefact that makes every interaction go through Mission coordination or Core, where the contributor could consume the capability directly. |

### Five separability checks

**Candidate.** Composability is a design quality with no test of its own
([D-12](./domain/guarantees.md#design-qualities-d-01-to-d-27)). Five things
a realisation can be asked to do alone: record an attempt without a
Mission; incorporate a contribution without decomposition or Mission
bookkeeping; retire a place without an incorporation; write a coordination
fact without writing the Target; ask what applies without invoking work.
Where one of these cannot be had alone, the realisation falls short of
D-12 on that point. They are reasoning aids, not a gate.

A sixth is proposed with [harness adaptation](#harness-adaptation)
(**Candidate**): receive applicable guidance, or an authored skill, in a
harness's native form without a Mission and without a particular command
line compulsorily in between. A pointer to either is not a failure of
this check; compulsory mediation where direct use is meaningful is
([disposition](../context/architect-disposition-2026-12-16-native-kitty.md), D2).

### Flows of meaning

```mermaid
flowchart LR
    ANS["Answering for<br/>an Undertaking"]
    APP["Establishing what applies"]
    AUT["Establishing who may decide"]
    COO["Coordinating work<br/>Work Packages, taking-on,<br/>needs, referrals, takeover"]
    DEL["Delivering guidance<br/>to the performer"]
    PLA["Providing places to work"]
    PER["Performing work<br/>attempts and operations<br/>on destinations"]
    CUS["Custody of contributions<br/>and results<br/>Target and Contribution roles<br/>(three-way reading)"]
    REC["Operational record<br/>Coordination role<br/>(three-way reading)"]
    AWA["Awareness and<br/>presentation"]
    DEC["Decision and disposition holders<br/>actors outside the ten"]

    ANS -- "objective, scope, who coordinates" --> COO
    COO -- "outcome and what is outstanding" --> ANS
    APP -- "the answer and its reference" --> COO
    APP -- "the answer" --> DEL
    APP -. "the answer, consulted directly" .-> PER
    AUT -- "a holder, no one, or not established" --> COO
    AUT -. "entitles" .-> DEC
    DEC -. "decisions, dispositions: the holder's statements" .-> REC
    DEL -- "native form, in proportion; says what it left out" --> PER
    PLA -- "a place to perform" --> PER
    COO -- "intended work; the decision to incorporate" --> PER
    PER -- "reports, as evidence" --> COO
    PER -- "contributions; conditional effects" --> CUS
    CUS -- "applied or refused; what is held; presence" --> PER
    CUS -- "holds; refusals to retire" --> COO
    COO -. "facts worth keeping" .-> REC
    PER -. "attempts, intents, outcomes" .-> REC
    CUS -. "retirement reports" .-> REC
    REC -- "what was recorded; what is open" --> COO
    REC -- "what was recorded" --> AWA
    AWA -- "notice to a named addressee; choices put to people" --> COO
```

The diagram shows flows of meaning between responsibilities, under the
three-way split. A dotted edge is proportionate: it is used where the work
warrants a record. The dotted edge from *Establishing what applies* to
*Performing work* is of another kind: a performer may consult the answer
directly, as well as or in place of receiving it in a native form
([two ways for guidance to reach a performer](#two-ways-for-guidance-to-reach-a-performer)). No transport, call direction, process boundary or
component is shown, and no exchange is required to be an asynchronous
event. The exchanges, with their semantic contracts, are in the
[collaboration view](./domain/collaboration-catalogue.md#principal-interactions);
three are drawn in full as
[worked collaborations](./domain/information-ownership.md#worked-collaborations).

### An interface built on the record and Charter

**Decided**
([direction of 18 December 2026](../context/architect-direction-2026-12-18-event-horizon-reconciliation.md),
part 2, as relayed and confirmed): "A community-built UI may
independently consume Charter and the event ledger." *Candidate*, this
page's reading of it against the table: such an interface is a realisation of *Awareness and
presentation*, assembled by whoever builds it: it reads the *Operational
record* and asks *Establishing what applies*, each directly, and puts
the two together for its own readers. An interface is one kind of
consumer of the record. Its builder composes it from existing
capabilities, as in product composition among the
[three responsibilities around native delivery](#three-responsibilities-around-native-delivery);
it is not a new responsibility. "Consumers may independently consult multiple capabilities" was already **Decided** ([domain hub](./domain/README.md#what-each-concern-answers-for-and-what-it-does-not)).

*Candidate.* Independent status consumers are intended (accepted in principle by the Architect on 20 December 2026 ([rulings](../context/architect-rulings-2026-12-20-outstanding-decisions.md#108--clockwork); [answer 3](../context/architect-answers-2026-12-20-clockwork.md#the-operators-message-on-the-research), relayed)).
Offering status to them in a published shape, a presentation contract,
is a realisation of *Awareness and presentation*. The technical contract
is owned by the component that publishes it
([ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md#1-a-component-owns-its-technical-contract-a-domain-responsibility-owns-the-meaning)).
What a consumer may rely on is that the contract is derived from the
*Operational record* and from the authored lifecycle definition, and is
not a second authority on status. Its state names, transitions and
lifecycle rules are those of the authored definition: it carries none of
its own as constraints on every lifecycle, closed lists of lanes or
phases included. Which component publishes such a contract, and when, is
left to solution design.

```mermaid
flowchart LR
    APP["Establishing what applies<br/>(Charter)"]
    REC["Operational record"]
    COO["Coordinating work<br/>decides legality"]
    UI["A community-built interface<br/>Awareness and presentation,<br/>composed by its builder"]
    PPL["Its users"]

    REC -- "recorded facts, in established order,<br/>each naming its definition" --> UI
    APP -- "definitions, descriptions of states,<br/>the active Charter, what applies" --> UI
    UI -- "progress, history and context,<br/>in the reader's terms" --> PPL
    PPL -. "an operational action, if offered" .-> UI
    UI -. "a request to act" .-> COO
    APP -- "the definition and what applies" --> COO
    COO -. "the resulting fact" .-> REC

    classDef charter fill:#c18a32,color:#fff,stroke:#986c26
    classDef operational fill:#16877d,color:#fff,stroke:#12665f
    class APP charter
    class COO operational
```

*An interface reads the record and Charter directly (**Candidate**: and
writes neither). Where it offers an action, the request goes to
coordination, which consults what applies, decides, and has the outcome
recorded. Nothing stands compulsorily between the interface and what it reads. No backend,
gateway, transport, call direction or component is shown; the dashed
edges are used only where the interface offers actions.*

What the interface can give its users, in the direction's words, and
where each comes from:

| "This allows it to provide" | Read from |
|---|---|
| "Undertaking and work-package progress" | The record |
| "Recorded state and historical progression" | The record; reconstructed by the interface ([five things about history](./domain/decisions-and-operational-history.md#five-things-about-history)) |
| "Meaningful lifecycle and state descriptions" | Charter, for the definition the fact names |
| "Applicable guidance and governance" | Charter ([asking what applies](./domain/collaboration-catalogue.md#2-asking-what-applies)) |
| "Visibility into the active Charter" | Charter |
| "Historical context associated with recorded execution" | Both: the fact names its definition, and Charter says what that reference named ([X-76](./domain/collaboration-catalogue.md#2-asking-what-applies)) |

Four things hold for it, each in the direction's words; what this page
adds to them is marked *Candidate*:

- **Two definitions, kept apart.** "Distinguish the definition under
  which an undertaking was executed from governance currently applicable
  to its ongoing execution." *Candidate:* the first is named by the
  recorded fact; the second is what Charter answers now; an interface
  makes clear which of the two it is showing.
- **It decides no transition.** "Where the UI allows users to initiate
  operational actions, it invokes an appropriate operational
  coordination capability. The UI does not independently establish
  transition legality." *Candidate:* reading the record confers no
  authority over progression
  ([performing is not deciding](#separations-the-boundaries-protect)).
- **Charter's absence limits meaning, not the record.** "The absence or
  unavailability of Charter may limit contextual interpretation. It does
  not intrinsically invalidate otherwise readable event records."
  *Candidate:* without it, an interface can still show what was
  recorded, by whom and when, and says what it cannot interpret rather
  than leaving a reader to guess.
- **Nothing is prescribed between them.** "Do not prescribe a dedicated
  UI backend, API gateway, orchestration service or compulsory mediation
  through Core." *Candidate:* an interface's builder may still choose one
  for their own reasons; it is then theirs, and derived
  ([INV-04](./invariants.md#inv-04-presentation-holds-no-authoritative-state)).

The exchanges are those of interaction 7, with the queries of
interaction 2, in the
[collaboration view](./domain/collaboration-catalogue.md#7-making-work-intelligible-and-asking-for-attention).
*Evidence, not direction:* the Events repository's read service is
described there as one "whose intended consumers are user- and
community-built UIs"
([observed implementation](./observed-implementation.md#transition-authority-incumbent-and-interim)).

### Administering Charter through an interface

Proposed with
[Operation Front Door II](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-ii-2026-12/README.md)
(research evidence, 24 December 2026). Where a point below is marked
**Decided**, it comes from the Operator's [disposition of 24 December 2026](../context/architect-disposition-2026-12-24-front-door-ii.md), given acting as Architect
with [the Architect's delegate], as relayed, and confirmed first-hand at landing. The rest is *Candidate*. The interface above reads. An interface may also be
how a person administers Charter: registering packs, composing an
activation, inspecting what is in force and why. It is still a realisation
of *Awareness and presentation*. What it adds is that it *submits*
intentions, and *Establishing what applies* decides them, as
[INV-04](./invariants.md#inv-04-presentation-holds-no-authoritative-state)
already says of any presentation surface: it "submits intent to whoever is
entitled to decide".

- **Charter decides; the interface asks.** **Decided**, as relayed (Q-6):
  "Present the information Charter actually provides. Do not reproduce
  composition or resolution logic in the frontend." Also Q-5: discovery
  consumes "Open Packs' published registration index. Charter remains
  authoritative for registered packs." *Candidate:* registration, composition,
  conflicts, what is in force and who may change it are Charter's answers.
  An interface renders them, including Charter's refusals in Charter's
  words. It keeps no registry, merges no packs, judges no conflict and
  holds no authority of its own. Where Charter does not yet answer
  something, a merged offering among them, the interface says so rather
  than computing it.
- **Two kinds of event, kept apart.** In the Operator's words, as relayed on
  24 December 2026 and not ratified here: "frontend events express user
  intentions and changes in view state, whereas the Events ledger records
  operational facts". An interface's own events are never recorded as
  operational facts. Where it offers an operational action, the request goes
  to coordination, as above.
- **Administration is not authoring.** Pack source is authored and versioned
  where it lives, in a pack's own repository with its own checks. An
  interface administers what Charter holds.
- **Charter's refusal of browsers is Charter's.** *Evidence, not direction:*
  Charter's service refuses every request from a browser, by its own
  accepted decision. **Decided provisionally**, as relayed (Q-1): "Accept a
  thin, stateless same-origin host provisionally. It is a transport adapter,
  not another governance backend." Under INV-04 it holds no authoritative
  state and decides nothing.
- **Local and single-operator first.** **Decided**, as relayed (Q-2):
  "Initial delivery targets local, single-operator use. Multi-user
  authorisation semantics belong to Charter and are deferred."
- **No draft store.** **Decided**, as relayed (Q-4): "Ordinary unsaved
  frontend state suffices. No dedicated draft persistence mechanism."
- **No competing operational adapter.** **Decided**, as relayed (Q-7, Q-8):
  "Charter owns its operational documentation. Open Packs distributes
  discoverable skills and toolguides referencing it." An MCP adapter is
  deferred "until actual usage demonstrates a requirement. No competing
  operational adapter." The dispositions of all eleven questions are in the
  [worklist](../plans/open-decisions.md#questions-left-by-operation-front-door-ii).

```mermaid
flowchart LR
    PPL["A person administering<br/>governance"]
    UI["An administration interface<br/>Awareness and presentation;<br/>composed by its builder"]
    H["Its builder's host<br/>no authoritative state"]
    APP["Establishing what applies<br/>(Charter)"]
    REC["Operational record"]

    PPL -- "an intention: register, select, exclude" --> UI
    UI -- "the intention, as a request" --> H
    H -- "the request, with the authority it was given" --> APP
    APP -- "the answer, or a refusal with its reasons" --> H
    H --> UI
    UI -- "what is registered, in force and why,<br/>in Charter's terms" --> PPL
    UI -. "never: an interface event as a fact" .-x REC

    classDef charter fill:#c18a32,color:#fff,stroke:#986c26
    class APP charter
```

*An administration interface relays intentions to Charter and presents
Charter's answers. The host is a transport adapter, accepted provisionally
because Charter refuses browsers. It decides nothing. No transport, protocol or
component is prescribed. The crossed edge marks a separation: an interface's
own events are not operational facts.*

**Composition into a studio.** *The Operator's direction, as relayed on
24 December 2026, not ratified:* a future Kitty Studio is "an optional
composition host" for independently useful instruments, Charter
administration and Mission Status among them. Each has its own reactive
adapter over the Charter API or the Events API, and they share one component
library. *Candidate:* such a host is product composition among the
[three responsibilities around native delivery](#three-responsibilities-around-native-delivery),
not a new responsibility. No instrument requires it.

**Decided**, as relayed (Q-3, Q-10):
- `open-kitty/pack-composer` is retained, with its implementation
  reconstructed selectively, "preserving useful presentation components and
  retiring the competing backend".
- The frontend is "Angular initially, Atomic Design, feature-local signals
  and RxJS where useful".
- Shared packaging and federation are deferred "until justified by actual
  consumers".

The same [disposition of 24 December 2026](../context/architect-disposition-2026-12-24-front-door-ii.md) adds that "The research's implementation options are not
mandatory requirements: intent tables, universal Result wrappers and
contract-pin enforcement". The research's
[frontend architecture](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-ii-2026-12/frontend-architecture.md)
is therefore a proposal only.

**A preserved dependency: status that names its definition.** **Decided**,
as relayed (Q-9 and the Events finding):
- *Rejected:* "a temporary lane-bound Mission Status adapter". The contract
  is to be addressed "during Events evolution".
- *What was found:* Events' Mission Status contract "embeds Core's lane
  vocabulary and lacks a lifecycle-definition reference".
- *Intended direction:* "lifecycle-agnostic operational facts and status
  projections, with definition identity and authored semantics obtained
  from Charter".
- *The frontend must not* "reconstruct the FSM, adjudicate transition
  legality or assume all undertakings are software development".
- *Next:* "Departure's execution journeys inform later Events design", with
  no new release prerequisite.

This is the presentation contract of
[an interface built on the record and Charter](#an-interface-built-on-the-record-and-charter),
whose definition reference is not yet published.

## Separations the boundaries protect

- **What applies, how it is expressed, who performs.** One responsibility
  establishes what guidance applies, in a form that favours no performer.
  Another puts it into a performer's native form. The performer carries it
  out. **Candidate:** the split was confirmed by the Architect on 29
  November 2026 in its earlier form and is not contradicted by ADR-0005.
  Delivery consists of capability negotiation, translation,
  materialisation and validation. The performer-neutral answer, with its
  reference, exists without it. In the collaborations delivery was a duty
  and was not shown to need a boundary; where establishing stops and
  delivering starts is not drawn, and the Architect's answer is to let an
  experiment show. The delivering side is elaborated under
  [harness adaptation](#harness-adaptation).
- **Four questions about execution.** What a contract can express, what a
  performer supports, what a deployment permits and what governance
  authorises are four questions with four answers
  ([INV-07](./invariants.md#inv-07-four-separate-questions-about-execution)).
- **Record and view.** For each kind of operational information an
  arrangement keeps, it can be told which representation is authoritative.
  Views, readouts and copies are derived and do not compete with it
  ([INV-03](./invariants.md)). Distributing events, keeping a durable
  history, answering for current state, reconstructing and assessing
  historical evidence are
  [five different things](./domain/decisions-and-operational-history.md#five-things-about-history).
- **Performing is not deciding.** A reported outcome is evidence for whoever
  is entitled to judge
  ([INV-09](./invariants.md#inv-09-outcomes-are-evidence-not-authority)).
  Generating a performer's instructions confers no authority over
  progression. Keeping a record confers no authority to decide what may
  happen next. An operation on destinations is performed work: custody
  applies its effects conditionally and bears witness, and coordination
  decides what follows.
- **Artefact, place and environment.** What an artefact means, which
  [placement role](./domain/placement-and-lifetimes.md#placement-roles) a
  place plays, and how an environment isolates the work are separate
  concerns. Planning artefacts are not operational state.
- **Hierarchy, terminology and work semantics.** "The hierarchy is policy.
  The terminology is presentation. The mechanics are universal." A
  department's increment and an author's chapter use the same work
  semantics. A real organisational restriction is enforced through
  governance, not by hiding controls. A visible representation never limits
  what the system can do.

### Executable assets: trust and authority

**Decided** (the Architect's rulings of 21 December 2026,
[section 3](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), confirmed first-hand). Reusable executable assets are
legitimate pack material. "Registration, adoption, trust, authorisation
and actual execution are conceptually distinct: one does not
intrinsically confer the next." This extends the
[four questions about execution](#separations-the-boundaries-protect):
governance requiring a check is not authority to run the asset that
implements it.

| Who | What it does | What it does not confer |
|---|---|---|
| Open Packs or another author | Provides material, executable assets among it | Any authority to run it |
| Charter | Establishes applicable governance, exposes requirements, provides authored definitions | "authority to execute an asset" |
| Operational coordination | Determines which action or check is needed, given the definitions and governance that apply | Execution authority |
| The consuming context | Establishes execution authority; its instruments invoke capabilities "within their granted permissions and isolation" | A report that a check passed when it did not run |

- **Authorisation and trust.** "Explicit and standing authorisation are
  legitimate." Trust may be scoped to an author or source, a pack, a
  revision or an asset as appropriate; "these are possible arrangements,
  not four mandatory policy engines".
- **Isolation.** Established environment permission, security and
  isolation mechanisms are reused where adequate. No universal runner,
  runtime or language, bespoke sandbox, or compulsory dependency on Core
  or Charter is prescribed. This is isolation of executed code; it is a
  different thing from the isolation of places of work, which stays
  available and never mandatory
  ([placement](./domain/placement-and-lifetimes.md)).
- **A required guard that cannot run.** The outcomes unavailable,
  unauthorised, failed and passed are told apart; the established
  consequences apply, or the matter is referred to an authorised actor.
  "No false assertion that the check passed." Discretionary guidance may
  have different consequences. Where the consequences of a required but
  unrunnable guard are declared is
  [open](../plans/open-decisions.md#whether-and-how-pack-supplied-executable-code-is-trusted).
- **No organisational prerequisite.** The organisational domain may
  later support delegated authority and organisational trust policies;
  it is not a prerequisite for the above.

**Open Packs' publishing direction** (same section, the Operator's
addition): Open Packs aims to include checksums of shipped scripts in
their asset descriptions, and a per-pack SBOM in each pack release, both
associated with the released pack identity and revision. "Checksums
verify correspondence to expected bytes, not safety or authorisation. An
SBOM describes included components/dependencies, not a safety
certification." It is a direction for Open Packs' own publishing, "not
compulsory registration/adoption criteria for third-party packs", and
introduces no "built-in/organisation/personal pack semantics or a
central trust service". *Wayfinder's reading:* it does not prove a
registered pack against its upstream release, which stays open (KD10 on
the
[worklist](../plans/open-decisions.md#provisioning-the-foundation-pack-and-product-composition)).
Algorithms, descriptor fields, formats, scope and automation are Open
Packs' realisation choices, made after inspecting its existing release
metadata.

## Who owns what in the ecosystem

*View: logical architecture, at the level of the ecosystem's components.*

The responsibilities above say what the ecosystem does for work and
allocate nothing to a component. This section says what each component of
the ecosystem is for. Each line is **Decided**
([Keystone handover of 21 December 2026](../context/architect-handover-2026-12-21-keystone-consolidated.md), section 1, confirmed as
the Architect's direction); the wording is this page's, and the quotations
are the handover's. The ecosystem is "independently useful capabilities":
none needs another's internal design, and none is a second authority for
another's meaning. In this section, D and Q numbers are the handover's
dispositions and rulings ("Keystone D7", "Keystone ruling Q5").

| Component | What it is for | What it does not own |
|---|---|---|
| **Open Packs and other authors** | Author reusable intellectual material, including [executable definitions](../context/glossary.md#charter-and-its-content). | Acceptance and applicability: Charter's; establishment: the authorised adopter's, recorded in Charter. Whether a project adopts the material. |
| **Charter** | "establishes and supplies applicable governance and executable definitions"; establishment rests on an authorised adopter's decision, to which Charter gives standing ([establish](../context/glossary.md#words-with-more-than-one-sense), sense (a)); owns and publishes its authoritative technical contract for each release (D1); owns activation identity and the semantics of established governance (D7). | "every consumer's work context, orchestration, or organisational authority" (section 1). Operational failure handling and execution. |
| **Core** | "executes work on supplied definitions"; owns operational failure handling (D7) and the operational decision on transitions (D8). Its future executor "should not have a preconfigured software-development methodology" ([definition-driven execution](./domain/operational-coordination.md#definition-driven-execution)). | The semantics of governance, of applicability or of an undertaking definition; authority to grant a governance exemption (D7). |
| **Events** | "records facts with continuity and consistency, not lifecycle legality". | Whether a transition was permitted: the executor's (D8). |
| **Presentation** | "composes authoritative information without becoming a second authority": it may combine Charter's meaning with Events' facts and show the active Charter. | Any status of its own. |
| **Product composition** | "makes supported component combinations available and demonstrates interoperability"; the spec-kitty repository may fulfil it "as a product role, distinct from Core's domain responsibility" ([below](#composition-provisioning-operation-and-consumption)). | The responsibilities of the components it composes. Connection conventions it offers bind no independent consumer (D7). |

Three things follow, each **Decided** by the same handover:

- **Contracts** (D1). Wayfinder describes the intended domain semantics and
  collaboration contracts; Charter publishes the technical contract; a
  consumer adopts the supported published contract. Where they diverge,
  Charter is corrected ([contracts and the direction of adaptation](#contracts-and-the-direction-of-adaptation)).
- **Unavailable governance** (D7, ruling Q5). A consumer reports an unavailable
  provider, refuses what needs it, and rebuilds none of it
  ([same section](#contracts-and-the-direction-of-adaptation)).
- **Execution** (D8). Charter supplies definitions, Core interprets and
  executes them, Events records the facts; the arrows are collaborations,
  "not mandatory live calls for every operation". What survives of Core's
  present machinery is chosen by concrete findings
  ([definition-driven execution](./domain/operational-coordination.md#definition-driven-execution)).
  *Since 30 December 2026* (**Decided**,
  [approval](../context/architect-approval-2026-12-30-execution-service.md)): Core's executor is to be offered as a
  persistent execution service, and Core's CLI becomes a client of it. It is
  Core made persistent, not a component beside Core
  ([design article](../design/execution-domain-and-undertaking-custody.md),
  a candidate).

**Incumbent, not intended.** Core today carries several responsibilities
at once, among them a hard-coded software-development work-package
lifecycle, as the
[Clockwork archaeology](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/implementation-archaeology.md)
reports at pinned revisions. *Since 25 December 2026* Core's `main` decides
moves from a supplied lifecycle where a Mission records one, and keeps the
built-in one otherwise
([observed implementation](./observed-implementation.md#definition-supply-and-consumption-after-saving-grace)).
Charter today keys several behaviours to pack
levels ([composing packs](./domain/knowledge-establishment-and-guidance.md#composing-packs)).
Both are evidence of the as-is, not the design.

**Beyond the operational components.** What Open Kitty maintains,
incubates, keeps as history or holds restricted is on
[ecosystem portfolio and stewardship](./ecosystem-portfolio.md). It applies
the same rule to the whole portfolio: ecosystem membership "does not
automatically imply a runtime dependency". It adds there Doc Kitty, Open Kitty
Design and their composition boundary.

## Composition, provisioning, operation and consumption

**Decided** ([disposition of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md),
section 2). Four logical responsibilities are distinguished:

| Responsibility | In the disposition's words |
|---|---|
| **Product composition** | "selecting and combining capabilities into useful product offerings" |
| **Provisioning** | "acquiring, installing and configuring those capabilities" |
| **Service operation** | "providing the capabilities owned by an individual system" |
| **Capability consumption** | "discovering and using available capabilities" |

"These distinctions do not imply separate deployable applications." Nor
do they add rows to the [table of responsibilities](#the-responsibilities)
above, which describes what the ecosystem does for work; these four
describe how its capabilities reach the people and systems that use them
(this page's reading, *Candidate*).

Five pairs the reference keeps apart, as the disposition asks (section 3).
Each line states what is **Decided** and where; the wording is this
page's.

- **The spec-kitty repository is not the Core execution capability.** The
  repository has "two distinct roles": "developing and distributing the
  Core undertaking-execution capability", and "aggregating the
  independently useful Open Kitty capabilities and distributing a composed
  product offering to end users". "The second role is a product-level
  responsibility, not an intrinsic responsibility of the Core execution
  engine." That the repository owns product composition "must not be
  interpreted as restoring the responsibilities currently being removed
  from Core" (disposition, section 3; those removals:
  [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md)).
- **The Core CLI is not the integrated Spec Kitty product distribution.**
  The Core CLI coordinates, executes and consumes governance
  ([closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#6-q6--product-composition),
  Q6). The composed distribution "should provide a convenient consumer
  journey for acquiring, configuring and using cooperating ecosystem
  capabilities". "A convenient product distribution is not an
  architectural ownership boundary" (ADR-0007, section 5).
- **An independently distributed component is not a composed offering.**
  "Individual components must remain independently installable,
  deployable and consumable." "Composition should use the supported
  interfaces and provisioning capabilities of the participating systems
  rather than reproduce their internal responsibilities." Charter "shall
  be independently installable and useful without Core".
- **Provisioning is not runtime operation.** Acquiring, installing and
  configuring a capability is one thing; a system providing the
  capabilities it owns is another. "No compulsory central runtime
  orchestrator is implied." Who starts a service is a separate question,
  on the worklist under
  [who starts the Charter service](../plans/open-decisions.md#who-starts-the-charter-service).
- **Registering an offering is not establishing or activating
  governance.** "Registering an offering does not establish or activate
  its governance." Charter "remains responsible for accepting,
  validating, registering and establishing governance"; Open Packs "for
  authoring and distributing reusable intellectual material". This was
  already **Decided** for registration and establishment
  ([provision is not establishment](./domain/charter-domain.md#from-intellectual-material-to-practice));
  the disposition adds activation.

**Deployable is not reachable** (the Architect's
[clarification of 29 December 2026](../context/architect-clarifications-2026-12-29-retirement-compatibility-reachability.md#3-reachability)).
That a service can be deployed independently "does not show that every
environment can reach it, or that what it stores outlives that environment".
The two services differ: consulting Charter needs a way to reach it, while
Events' records may also have to outlive the environment they were made in
([Events persistence](./system-context.md#events-persistence)). "No hosting
platform, public exposure or topology is chosen"; the questions are on the
[worklist](../plans/open-decisions.md#reaching-charter-and-keeping-events-records-from-a-short-lived-environment).

**How product composition is realised is open.** "It may initially
consist of installation scripts, distribution manifests, documentation
and agent-assisted guidance. A dedicated application or installer may
emerge when justified by consumer needs." Which product parts there are,
and who provisions the foundation pack, are on
[candidate realisations](./candidate-realisations.md#the-intended-product-composition).

**Native Kitty's D3 is refined, not superseded** (**Decided**,
[answers of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), C7). The disposition of 16 December
words product composition as "convenient acquisition, configuration and
use of capabilities together"
([below](#three-responsibilities-around-native-delivery)); that of
19 December as "selecting and combining capabilities into useful product
offerings", with "acquiring, installing and configuring" under
provisioning. Both stand; the later one is the finer distinction.
"Environment provisioning is a form of provisioning whose scope may
extend beyond the ecosystem itself." And: "Do not conflate
repository-level product responsibilities with runtime domain
responsibilities." The durable record proposed for these decisions is
[ADR-0011](../adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md).

## Harness adaptation

*View: logical architecture.*

"Harness adaptation" is the founding name of the responsibility the table
calls *Delivering guidance to the performer* ([sources](#sources)). A
harness is an environment in which agents or tools execute, such as a
coding assistant. This section says what the responsibility covers, what
it is kept apart from, and what must survive when guidance is put into a
harness's own form.

Standing: a sentence marked *Commissioned* is quoted from the
[commission of 16 December 2026](../context/architect-direction-2026-12-16-operation-native-kitty.md). A statement marked **Decided** is
the Architect's
[disposition of the same day](../context/architect-disposition-2026-12-16-native-kitty.md), D1 to D4, cited by its number.
Everything else in this section is **Candidate**, proposed by the session
that prepared it.

### Seven things kept apart

*Commissioned:* the seven are the commission's list. The other columns
are this page's.

| | What it is | Where it belongs | What it is not |
|---|---|---|---|
| **Authored intellectual material** | What is known and written about ways of working: principles, directives, procedures, profiles and the rest. | Its authors. Offering it is [intellectual provision](./domain/charter-domain.md) in the Charter domain. | In force because it exists or is installed. |
| **Authored operational skills** | Material written for a performer to use directly while doing a kind of task: how to carry it out, with what care. It has an author, a revision and a provenance like any other material. | Its authors. **Decided** (D1): a skill may contain intellectual material, be a native delivery asset, or both. The two concerns are told apart by meaning; separate artefacts, storage or ownership are not required to express the distinction. | Of one kind only because of where it is stored. A skill may carry practice, may be instructions for operating one product, or may point to another capability (D2). |
| **Governance establishment and contextual resolution** | Someone entitled puts a way of working in force for a context; anyone may then ask what applies to this work, here, now. | *Establishing what applies*; the [Charter domain](./domain/charter-domain.md). | Shaped by any harness. The answer favours no performer. |
| **Harness-specific translation and materialisation** | Putting the answer, or a piece of authored material, into the form one harness takes: its command, skill, instruction, rule, agent or tool-configuration format. | *Delivering guidance to the performer*. | A source. What it produces is a derived representation and never competes with what it was derived from ([G-K11](./domain/guidance-collaborations.md#guarantees-gathered)). |
| **Native capability provisioning and installation** | Placing those forms where the harness looks for them, and keeping them: installing, updating, repairing, removing, and knowing which of the files there are one's own. | Environment provisioning, a logical responsibility distinct from harness adaptation (**Decided**, D3; [below](#three-responsibilities-around-native-delivery)). Who carries it is left to solution design. | Establishment. Installing a skill or an instruction file adopts nothing, as registering a pack adopts nothing ([provision is not establishment](./domain/charter-domain.md)). |
| **Agent interaction and execution** | The performer, in its harness, reading what it was given, judging and doing the work. | *Performing work*; [collaborative execution](./domain/collaborative-execution.md). | Decided by what was delivered. Knowing what applies is not having complied. |
| **Operational coordination and progression** | Deciding what work there is, who is asked and what follows. | *Coordinating work*; [operational coordination](./domain/operational-coordination.md). | A condition of delivery. Delivery needs no arrangement to exist. |

The four duties named earlier for delivery (capability negotiation,
translation, materialisation and validation) sit in row four, with
validation reaching into row five. Capability negotiation is learning what
this harness can take. Validation is checking that what was placed is
what was meant, and still is.

### Three responsibilities around native delivery

**Decided** (D3): three logical responsibilities are distinguished.

| Responsibility | What it does |
|---|---|
| **Harness adaptation** | Prepares suitable native representations and operational assets. |
| **Environment provisioning** | Makes those assets available within the environment where work takes place. |
| **Product composition** | Provides convenient acquisition, configuration and use of capabilities together. |

"These responsibilities may share an implementation. No separate service,
repository or deployment boundary is mandated."

The rest of this subsection is this page's reading (**Candidate**).
Harness adaptation is the row *Delivering guidance to the performer*.
Making assets available covers placing, updating, repairing and removing
them. The table of responsibilities above keeps its ten rows, although
two of the three have no row of their own there: the three are read as a
distinction of meaning, not as a new decomposition. Environment
provisioning sits beside *Providing places
to work*, which provides the environment it places assets into; product
composition is the role the
[closeout decisions of 14 December 2026](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md)
give the aggregating product, which "provides convenient product
composition and provisioning" and "does not own the constituent domains".
That product is the spec-kitty repository's product-level role, not the
Core execution capability, and it composes the participating systems'
own provisioning
([composition, provisioning, operation and consumption](#composition-provisioning-operation-and-consumption)).

### Useful without a Mission

*Commissioned:* "Harness adaptation should provide independent utility
without requiring a Mission, Core's historical governance machinery or
compulsory CLI mediation."

Read against the rest of the architecture (**Candidate**):

- **No arrangement is needed.** A person with a harness and some authored
  material can have that material in the harness's form. If governance is
  established for their context, they can have what applies in that form
  too. Neither needs an Undertaking, a Mission or a Governed Operation to
  exist. For asking what applies this is already **Decided**, by Operation
  Open Door
  ([consulting a Charter with or without an Undertaking](./domain/charter-domain.md#consulting-a-charter-with-or-without-an-undertaking));
  for delivery in a native form it is the composability asked of every
  capability
  ([D-12](./domain/guarantees.md#design-qualities-d-01-to-d-27)).
- **Delivery asks for no work.** What is delivered informs a performer.
  It does not start an attempt, enter an arrangement or write a record.
  Material that describes the steps of a recipe, such as a Mission Type,
  is useful only where that recipe is followed, and should say so. That is
  a property of that material, not of delivery.
- **No one tool stands compulsorily in between.** See
  [pointers and mediation](#pointers-and-mediation).

### Pointers and mediation

**Decided** (D2): "A native artefact may provide access to another
capability, including Charter consultation or operational coordination.
The objection is to unnecessary compulsory mediation, not indirection
itself."

- A short artefact that says where and how to consult what applies, or
  how to start a coordinated piece of work, is legitimate. A step of a
  Mission Type that leads into that recipe is legitimate.
- What falls short is making every interaction traverse Mission
  coordination or Core when the contributor can meaningfully consume the
  capability directly: for example, an instruction file that tells an
  agent never to answer without one particular tool, delivered as a
  default to everyone.
- A tool may still be the convenient way to prepare, place and maintain
  artefacts.

*Evidence, not direction:* in the existing implementation the mechanism
of delivery is broad and maintained, and most of what it delivers points
back into the coordinating command line
([Operation Native Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/README.md)).

### Two ways for guidance to reach a performer

*Commissioned:* "Direct consultation of Charter and harness-native
delivery are complementary possibilities."

```mermaid
flowchart LR
    AUTH["Authors<br/>intellectual material,<br/>operational skills"]
    EST["Establishing what applies<br/>the performer-neutral answer,<br/>with its reference"]
    DEL["Harness adaptation<br/>prepare: translate, materialise"]
    ENV["Environment provisioning<br/>place and maintain"]
    NAT["Native artefacts in the harness<br/>derived: each names its source,<br/>its force here and what was left out"]
    PER["Performer in a harness<br/>judges and does the work"]
    COO["Coordinating work<br/>optional: any arrangement or none"]

    AUTH -- "offered material" --> EST
    AUTH -. "material used as written,<br/>where nothing is established" .-> DEL
    EST -- "the answer" --> DEL
    DEL -- "in this harness's form" --> ENV
    ENV -- "made available" --> NAT
    NAT -- "read in place" --> PER
    EST -- "consulted directly" --> PER
    PER -. "its circumstances" .-> EST
    PER -. "what its harness can take" .-> DEL
    COO -. "a request to perform, when there is one" .-> PER

    classDef charter fill:#c18a32,color:#fff,stroke:#986c26
    classDef operational fill:#16877d,color:#fff,stroke:#12665f
    class EST charter
    class COO operational
```

*Two routes from what applies to the performer. On the upper route the
answer is translated into the harness's form, then made available in the
harness, and the performer reads it there. Preparing and making available
are two responsibilities (D3) and may share an implementation. On the lower route the performer asks and reads the answer
itself. They are not alternatives to choose between once: a performer may
have standing instructions placed natively and still consult for the
work in hand. Coordination is drawn dashed and apart because neither
route passes through it. The edge from authors straight to delivery is
material used as its author wrote it, with nothing established; it then
carries its author's account and no force. No component, transport or
call direction is shown.*

- **Direct consultation** gives the current answer, complete, with the
  force and source of each item. It needs a performer able to ask and a
  place to ask.
- **Native delivery** puts guidance where the harness already looks, in
  the form it already uses, and works where the performer cannot ask. It
  is a copy made at a moment, in a form that may not express everything.
- **Each covers the other's weakness.** A native artefact can say how to
  consult. An answer consulted directly can be the check on a native
  artefact that has gone stale.

### What a native form must keep

*Commissioned:* "Preserve authoritative meaning, provenance and
applicable normative distinctions when projecting governance into native
harness representations. Do not silently discard unsupported
information."

**Decided** (D4): "proportionate delivery with authoritative access".
Native guidance may contain complete material, a contextual selection, a
summary or a reference to an authoritative source. The choice reflects
contributor capability, operational circumstances and harness
affordances. Meaning, provenance and normative force are preserved.
"Consequential obligations must not be silently omitted. Make
incompleteness and retrieval failures intelligible." Progressive
disclosure is legitimate; compulsory duplication of the entire applicable
Charter is not required.

What that asks of a projection, whichever of the four it is
(**Candidate**):

| Kept | Meaning | Fails when |
|---|---|---|
| **Meaning** | The projected text says what its source says. Shortening is allowed; changing the sense is not. | A practice is reduced to its title, or to a pointer, and presented as the practice. |
| **Provenance** | The artefact names what it was derived from: the material and its revision, and for governance in force, the reference of the answer. | A reader cannot tell which revision an installed file reflects, or that it is a copy. |
| **Normative distinctions** | What binds here is told apart from what advises, and from what is only on offer. An item whose applicability is undetermined is not shown as applicable or dropped ([G-K5](./domain/guidance-collaborations.md#guarantees-gathered)). | Everything arrives in one imperative voice, or advice is written as "always" and "never". |
| **What was left out** | Where the harness's form cannot carry something, the artefact, or the act of delivering it, says what and why ([INV-06](./invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly)). | A profile is projected as a name and a description, and nothing says the rest exists. |

Three honest outcomes exist where a form cannot express something: carry
it as plain prose, point to where the whole can be consulted, or decline
to deliver and say so. Dropping it silently is not one of them. Where a
reference cannot be followed, the performer is told so, and is not left
to read the absence as "nothing applies".

A projection is a derived representation. It confers no force and is
never the authority for what applies
([INV-03](./invariants.md)). A statement a performer or a harness makes
about its role or circumstances may inform what is resolved for it. It
does not establish, revoke or relax an obligation
([G-K13](./domain/guidance-collaborations.md#guarantees-gathered);
[Open Door reconciliation direction](../context/architect-direction-2026-12-16-open-door-reconciliation.md),
item 1 of its additional architectural direction).

### What is not prescribed

*Commissioned:* "Do not prematurely prescribe a new service, universal
intermediate representation or component allocation."

This section therefore names no component for delivery, no format between
the neutral answer and the native forms, and no service. D3 mandates no
separate service, repository or deployment boundary, and the disposition
authorises "no additional implementation commission or service
decomposition". Which existing or new thing carries each of the seven
rows is
[left to solution design](../plans/open-decisions.md#left-to-solution-design).
The four questions put to the Architect are
[decided](../plans/open-decisions.md#harness-adaptation-and-native-delivery).
The exchanges are X-81 and X-82 in the
[collaboration view](./domain/collaboration-catalogue.md#2-asking-what-applies).

## Authority over meanings and contracts

**Decided**
([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md),
decision 2). Authority over a meaning or a contract follows domain
responsibility. It does not follow repository boundaries or ownership of an
implementation. Six things are told apart:

| Kind | What it is | Where it is stated or held (**Candidate**) |
|---|---|---|
| Architectural meaning and intended guarantees | What a concept means and what is intended to hold of it. | Wayfinder, on the page of the responsible domain and on [guarantees](./domain/guarantees.md). |
| Semantic collaboration contract | What collaborating responsibilities may rely on from one another: purpose, meaning, authority, expected outcome. | Wayfinder, in the [collaboration view](./domain/collaboration-catalogue.md#what-a-contract-states). |
| Technical interface and transport contract | How an exchange is carried: envelope, schema, protocol, delivery. | The component that publishes it. Wayfinder holds none. |
| Authoritative operational information | The representation taken as authoritative for a given operational fact. | Kept by the arrangement in use. Which representation it is belongs to realisation. |
| Derived representation or projection | A view a consumer keeps for its own use. | With the consumer. It never becomes a competing authority. |
| Implementation | What realises a capability. | The components. Observations of them are [evidence](./observed-implementation.md). |

Owning an event envelope or a delivery mechanism does not establish
ownership of the meaning an event conveys. Publishing a schema does not make
the publisher the authority for the concept the schema carries.

**Decided** ([disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
section 3; reconciled with the accepted records in
[ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)). "A component owns its
technical contract. A domain responsibility owns the semantic meaning that
the contract expresses." A component may determine its internal design,
technical interfaces, transport mechanisms and implementation-specific
guarantees, within the applicable architectural constraints. It may not
independently redefine shared domain semantics merely because it
implements, stores or communicates information concerning them. Equally,
Wayfinder does not prescribe a component's internal implementation where
the relevant guarantees and collaboration contracts are satisfied. This is
how "each component keeps authority over its own contracts and design"
(ADR-0001 §7, ADR-0004 A5) and ADR-0005 are read together.

**Candidate.** For four meanings that several components carry, the table
says where the architectural meaning is authoritative. The disposition asks
that the appropriate authority for each meaning be identified; these are
the proposed answers. The concrete repository, package or service
responsible for each contract is
[left to solution design](../plans/open-decisions.md#left-to-solution-design)
where it is not already established.

| Meaning | Authority lies with | Stated once on | Other copies are |
|---|---|---|---|
| **Work progression**: what it means for intended work to be allocated, attempted, interrupted, completed, accepted or incorporated, and how an attempt differs from the work | Operational coordination, through the shared work semantics | [Work Packages and execution](./domain/work-packages-and-execution.md#three-things-kept-apart) | Derived representations. A named lifecycle, such as a nine-state software lifecycle, is a recipe's definition: its meaning belongs to whoever defines the recipe. A lane or state list held by an event package or a pack file is a copy. **Decided** ([disposition of 17 December 2026](../context/architect-disposition-2026-12-17-event-horizon.md), D-3): "Domain-aware projections may interpret historical records using the applicable recorded definition or authoritative operational results. They must not introduce a competing source of transition authority." |
| **Event ordering**, two things under one name: (a) the order and correlation of operational facts; (b) the ordering and delivery of messages | (a) The domain in which the facts came to be true, and only as far as a guarantee needs it. (b) Whatever distributes the messages, as a technical contract. | (a) [Operational history](./domain/decisions-and-operational-history.md#authority-over-recorded-meanings). (b) Not in Wayfinder. | Distribution establishes no ordering of facts, and none is assumed. |
| **Mission Type**: a reusable coordination recipe, not a prerequisite for work | The meaning is **Decided**. So is the supply of an executable definition to a governed project, through Charter ([ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md), section 2). Holding and offering recipes generally is the Charter domain's, as Candidate. | [Undertakings and coordination](./domain/undertakings-and-coordination.md#mission-types) | The Charter domain page says how recipes are offered. A "Mission definition" handed to an interpreter is configuration that a recipe supplies ([candidate realisation](./candidate-realisations.md)). |
| **Governance artefacts**: charter, pack, directive, selection and activation, adherence, local copies | Content and resolution: the Charter domain. Who holds authority: the organisational domain. What is enforced on work: the consumer that enforces. | [Charter domain](./domain/charter-domain.md) and [contextual governance](./domain/contextual-governance.md#establishing-what-applies) | A local copy of governance is a derived representation, not a competing authority. Planning records link the domain page for meanings. |

Where a domain home is still open, authority over the meaning is open with
it, and the page concerned says so.

## Contracts and the direction of adaptation

A boundary has two sides: the responsibility that publishes an intended,
governed contract, and the responsibilities that consume it. When the two
disagree, something has to change. By default the change is made on the
consuming side. In the Architect's words: "The intended, governed contract
takes precedence over incidental implementation constraints."

**Decided**
([ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md),
Part B). The principle applies throughout the ecosystem. Two limits come
with it:

- **Adaptation is not blind compliance.** A consumer may show that a
  contract has a real defect or does not meet a need. Then the contract is
  examined. Publishing it gives the publisher no unlimited authority.
- **An incompatibility need not be anyone's violation.** It may be a
  consumer that does not conform, a deficient contract, a wrong allocation
  of responsibility, a difficulty of integration or migration, or a
  legitimate change in what the product needs.

### Who holds which contract

**Decided** (Keystone D1, [handover of 21 December 2026](../context/architect-handover-2026-12-21-keystone-consolidated.md); ADR-0004
and ADR-0006 carry dated pointers to it):

- Wayfinder describes the intended domain semantics and collaboration
  contracts.
- Charter "owns and publishes its authoritative technical contract for
  each release". "A release contract is authoritative for interaction with
  that release, not an immutable architectural commitment."
- Core and other consumers "adopt supported contracts via appropriate
  instruments, including generated clients". "Where the published contract
  fails to represent intended semantics, correct Charter, not Core's
  duplicated representations."
- There is "No parallel canonical schema or universal contract-management
  repository". "A qualified released Charter RC may satisfy the present
  Core release journey."

The question this page once left open, the standing of the Charter service
as the contract Core adapts to, is answered by D1. Intended authority is
still distinguished from operational authority: a decision about the
intended authority of the Charter service does not itself transfer
operational authority from an existing Core ledger, and nothing here
authorises that transition (**Decided**,
[disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
section 3).

**Events.** The intended Events contract is not yet described in
Wayfinder. What is missing is the *semantic* contract: which domain
responsibility owns each meaning the events carry. A *technical* contract
exists in the Events repository and is evidence; it does not supply the
meanings
([reconciliation of the Evolutionary Bridge research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/evolutionary-bridge-2026-12/reconciliation.md#f-across-domains)).
Core is not required to conform to an intended Events contract that has
not been sufficiently described
([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)).
Events records continuity, not legality (D8).
*Since 24 December 2026* (**Decided**,
[the Architect's answers on Events 13](../context/architect-answers-2026-12-24-events-13.md),
confirmed first-hand): the Events service is the Java backend with an
OpenAPI and a generated client, as Charter's is. Its write service is
"recorder only": representation and record-continuity checks, and
"legality stays in Core". Its service contracts carry open state names. The semantic contract this paragraph asks for is
still not described.
*Since 26 December 2026* (**Decided**,
[ruling on the full cut](../context/architect-ruling-2026-12-26-events-full-cut.md),
confirmed first-hand): the Java services are Events' sole implementation,
the published OpenAPI contracts are authoritative, and the Python Events
domain package is retired. Generated clients are the default and custom
clients are permitted. Contracts follow demonstrated consumer needs, with
language-neutral wire semantics (confirmed through Events' ADR-0011). Compatibility is not an objective: "We are
prepared to accept breaking changes. We are not prepared to accept broken
software."

**Direction, not topology.** The decision fixes who adapts. It does not
fix whether Core's present responsibilities stay together, are decomposed
or are realised by other components.

### Correct the provider; do not rebuild it

**Decided** (Keystone ruling Q5 and D7, [handover](../context/architect-handover-2026-12-21-keystone-consolidated.md)). "Prefer not to allow
workarounds and failover mechanics": their proliferation rebuilds the
provider inside the consumer. A narrow, temporary adaptation "may be
justified by demonstrated necessity and utility". It must preserve the
provider's authority, identify the actual defect, and be retired when a
corrected release is adopted. An example: reading provider-owned
information through another valid endpoint of the same provider while one
route is defective. Such an adaptation "does not authorise a second implementation of
applicability, standing, combination or validation".

The consumer still owns safe local application (path containment, for
example), integration and transformation of what it receives, adherence
to established governance, its execution and its presentation.
Provider-owned semantics stay with the provider.

How a consumer behaves towards an established governance provider
(D7):

| Condition | Handling |
|---|---|
| No provider established | Ordinary ungoverned operation. |
| Established provider responds | Consume applicable governance. |
| Established provider unavailable | Report explicitly; never treat it as absence. |
| Operation requires unavailable input | Refuse that operation under current integration semantics. |
| Unrelated operation or recovery | Remain usable. |
| Established provider responds with a partial resolution | Consume what was resolved; judge whether it suffices for the operation; never report adherence that could not be established ([incomplete resolution](#incomplete-resolution)). *Added 21 December 2026 from the [rulings](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 4, not D7* |

**Transitional, for Core 4.0.0** (**Decided**,
[the Architect's disposition of 21 December 2026](../context/architect-disposition-2026-12-21-unavailable-provider-transitional.md)).
Core #8334's qualified behaviour is retained for 4.0.0 "as an explicitly
transitional arrangement". It differs from the table: when an established
provider is unavailable, Core continues under `report`, where the table
says to refuse an operation that requires the unavailable input.
The disposition adds: "Do not claim that continuing under `report`
establishes governance adherence when required governance information could
not be obtained", and no fallback governance mechanism or additional release
prerequisite follows from it. The table
above stays the intended direction. Core's own record of the arrangement
(the Saving Grace specification, FR-017) is cited by reference and was not
verified from here.

- Connection, discovery and credentials are the consumer's configuration.
  "A pointer locates a provider/activation; it does not intrinsically
  authorise a governance exemption." Core "owns operational failure
  handling, not authority to grant exemptions".
- "A recorded executable definition may permit progression without a
  fresh Charter call if no applicable obligation requires one." How it is
  known whether an applicable obligation requires one, for example
  whether a definition must declare which steps consume current guidance,
  is open
  ([Keystone research question 15](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md#16-questions-requiring-architectural-judgement-d5-to-d9)).
- Richer authorised continuation policy is deferred until a concrete need
  establishes it. There is no universal pointer schema, blanket gate,
  shadow resolver, fallback governance engine or retry framework.

**Decided** ([the Architect's answer 6 of 21 December 2026](../context/architect-answers-2026-12-21-keystone-reconciliation.md#6-keystone-ruling-q5-bounds-e7-d4)):
Q5 bounds the earlier ruling that retiring the proxy or shadow approach
"does not prohibit justified temporary transition mechanisms" (E7-D4;
[candidate realisations](./candidate-realisations.md#evolutionary-alternatives)).
"Any temporary transition mechanism around Charter is held to Q5's
conditions." E7-D4's text is kept as the ruling of its day.

### Incomplete resolution

**Decided** (the Architect's rulings of 21 December 2026,
[section 4](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), confirmed first-hand). "When meaningful partial
resolution is possible, return available material and explicitly report
partial success, unresolved material and reasons insofar as known."
Five conditions are kept apart:

- no applicable governance: a complete result, possibly empty;
- established provider unavailable;
- incomplete resolution;
- complete resolution;
- outright failure to produce a meaningful result.

**Two senses of "provider".** In D7's table above, the provider is the
governance provider the consumer established, such as the Charter
service; when it cannot be reached, no resolution result exists, and the
table applies. Inside a resolution, something the result depends on may
be unavailable, such as a pack the activation depends on; that is
incomplete resolution, reported in a meaningful result. *This
distinction is Wayfinder's reading of how section 4 and D7 fit
together.*

- **Whose judgement.** "Charter owns truthful resolution. Consumers
  determine sufficiency in the intended operation under established
  obligations and legitimate authority." *Wayfinder's reading:* D7's
  rule for an operation that "requires unavailable input" bears on the
  consumer's judgement here, and its "missing policy and explicit
  refusal are equivalent" holds for the consequence, while the report
  still keeps them apart. The ruling itself leaves sufficiency to the consumer.
- **No false applicability.** Material whose applicability depends on
  unresolved precedence or overrides is not presented as definitively
  applicable. "Do not report adherence where required information could
  not be obtained."
- **Nothing substitutes.** "No substitute governance, fallback resolver,
  or additional release prerequisite." In the ruling's words it
  "qualifies KD13 and the incomplete-governance decision", the worklist
  entry on
  [governance that is incomplete](../plans/open-decisions.md#governance-that-is-incomplete-or-cannot-be-read).
  It does not reverse the transitional `report` behaviour of Core 4.0.0
  above: "continuation under report is not evidence of adherence".

How such a result is represented over HTTP is stated with the
[shared interface conventions](#shared-interface-conventions).

### Shared interface conventions

**Decided** (the Architect's rulings of 21 December 2026,
[section 5](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), and section 4 for resolution results;
confirmed first-hand). The ecosystem prefers shared HTTP conventions
(*Wayfinder's reading* of their purpose: so that a consumer of one
component's interface finds the same semantics in the next). These are preferences for designing a component's contract,
"applied proportionately". They are not an API standard, a conformance
regime or a release condition. Each component owns and publishes its
own contract ([who holds which contract](#who-holds-which-contract)).

- **Standard semantics.** Use the standard semantics of HTTP methods,
  status codes, headers and content negotiation
  ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)). Transport
  success is distinguished from the domain outcome.
- **Resources and discovery.** Prefer resource-oriented REST interfaces
  with stable resource identities. Help a consumer discover related
  resources and the interactions available "through documented links or
  equivalent hypermedia where useful"; a consumer is not required "to
  infer unrelated URIs from server implementation details". Use standard
  link relations when suitable. Publish accurate collaboration
  contracts; no new central registry follows.
- **Problem descriptions.** Prefer consistent, machine-readable problem
  descriptions inspired by
  [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html): typically a
  type, title, status and detail, an instance when useful, and
  extensions for context. A conformant standalone HTTP error response
  uses `application/problem+json`. Structured diagnostics embedded in a
  successful partial result "are domain information, not contradictory
  top-level HTTP errors".
- **Endpoints are not services.** API read and presentation endpoints
  are separated from the business services and data access beneath
  them. Several endpoints may delegate to one domain or business
  service; endpoint topology "need not mirror storage or imply
  duplicated implementations".
- **Other transports.** Possible MCP interfaces and native clients keep
  their own usefulness. Adapting an interface keeps its domain
  semantics: a partial result stays partial and an unavailable provider
  stays unavailable (*Wayfinder's reading:* whatever the transport's own
  status vocabulary).
- **Proportion.** Recover existing vocabulary and tooling first. "No
  mandatory common library, central error/discovery service, compulsory
  hypermedia framework, uniform URI grammar, or retrospective redesign of
  working APIs."

**A resolution result over HTTP.** A meaningful result, complete,
partial or empty, is HTTP 200 and carries an explicit, mandatory,
machine-readable completeness outcome, with structured reasons for what
is unresolved. A request that failed, or that could produce no
meaningful result, gets the appropriate 4xx or 5xx status.

| Example outcome | HTTP status | Domain result |
|---|---|---|
| Fully resolved | 200 | Complete |
| Meaningful partial result | 200 | Partial, with diagnostics |
| No applicable guidance | 200 | Complete, empty result |
| Requested activation not found | 404 | Not found |
| Temporary service failure preventing meaningful result | 503 | Unavailable |
| Unexpected internal failure | 500 | Failed |

The table is the ruling's. 206 Partial Content is for range requests
(RFC 9110, section 15.3.7), and 207 Multi-Status, from WebDAV
([RFC 4918](https://www.rfc-editor.org/rfc/rfc4918.html), section 13),
reports the outcomes of several resources; neither is the preferred
design. The names in the ruling's example (`resolutionStatus`,
`unresolved`, `PACK_UNAVAILABLE`) are illustrative: Charter recovers its
existing contract vocabulary first.

*Wayfinder's reading:* Keystone D4 and ruling Q7, below, are Charter's
instance of these conventions. How capabilities are reached through MCP
is a separate undertaking, Open Reach, whose research
[landed on 26 December 2026](../changelog/2026-12-26-operation-open-reach-landed.md).

### Addressing and representations

**Decided** (Keystone D4 and ruling Q7, [handover](../context/architect-handover-2026-12-21-keystone-consolidated.md)). These are guarantees of
Charter's published contract; the endpoints, paths and conventions that
realise them are Charter's.

- Each independently retrievable resource has one unambiguous canonical
  address within its scope and a defined representation. Finer-grained
  material is reached through the resource that contains it. Authored and
  effective representations may have distinct addresses when that is
  meaningful.
- Typed content resources are kept. Generic navigation, catalogue and
  metadata are legitimate. "A universal artefact-body DTO is not
  necessary; consumers requiring semantic access to a new kind adopt its
  typed contract." A raw representation "may be justified for an actual
  transfer/export journey".
- The published contract describes the operations and representations.
  Hypermedia, generated clients, direct HTTP and possibly MCP are delivery
  choices; none is a competing contract or creates competing governance
  semantics.
- API resources and business services are distinct: several resources may
  share one retrieval. This mandates no layering inside Charter.

## Semantic boundaries

*View: bounded contexts.*

No bounded context is established yet, and none is implied by this page. A
bounded context is a semantic boundary: the place where particular concepts,
rules and models have one meaning. A domain, a bounded context, a logical
responsibility, a repository and a deployable service are five different
things, and none is assumed to equal another. Semantic ownership, logical
responsibility and allocation to a component are likewise distinct.

Drawing bounded contexts is solution design. It follows from the domain
responsibilities and the semantic collaboration contracts; it does not
precede them. One boundary was drawn earlier, around lifecycle-governed
coordination. It is kept as the boundary of a
[candidate realisation](./candidate-realisations.md#its-boundary), not as a
boundary of all operational coordination.

## Sources

- [The Architect's rulings of 21 December 2026 on definition continuity, execution trust and API semantics](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md):
  executable assets, incomplete resolution and the shared interface
  conventions.
- [Disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md):
  Decisions 1 to 4 and the supplementary direction on custody.
- [Disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md)
  and
  [the Architect's answers of 12 December 2026](../context/architect-answers-2026-12-12-first-assembly.md):
  the standing of the responsibilities and the two readings of custody.
- The design the present set comes from:
  [Operation First Assembly](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md).
- [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md):
  the durable record of those decisions.
- [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md):
  who adapts, and the principle.
- [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md): the three
  views.
- Composition, provisioning, operation and consumption: the
  [disposition of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md),
  sections 2 and 3; the [answers of the same day](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), C7; and the proposed
  [ADR-0011](../adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md).
- Harness adaptation: the
  [commission of 16 December 2026](../context/architect-direction-2026-12-16-operation-native-kitty.md), the Architect's
  [disposition of the same day](../context/architect-disposition-2026-12-16-native-kitty.md), D1 to D4, and the evidence of
  [Operation Native Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/README.md).
- [The Architect's response of 29 November 2026](../context/architect-response-2026-11-29-strategic-design.md):
  the rulings that keep subdomain, bounded context, responsibility and
  component apart.
- [Founding sources](../context/founding-sources.md): the seven
  responsibilities from which this table was restated. Earlier names, in
  row order: establishing intent; Mission Engine; Charter; none; Execution
  Providers; Harness Adaptation; Workspace Infrastructure (the next two
  rows); Events, for the record and its telling duty; Presentation.
  Several of them also name existing software, which is a different
  thing.
- How this page was reconciled, and the page as it stood before:
  [Operation Clear Deck](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md)
  and the
  [founding solution architecture](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/README.md).
