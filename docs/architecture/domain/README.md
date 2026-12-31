---
okf_version: "0.2"
title: Domain architecture
description: The problem space of collaborative work coordination - the current architecture on one screen, the domains, how work is coordinated, and the standing of statements.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Architecture
kind: Hub
tags: [domain-architecture, domain-decomposition, intended-architecture]
audience:
  - profile: architect
    guidance_text: The one-screen statement is the test. Each line should say what you decided or mark itself Candidate, and lead to one home.
  - profile: kitty-maintainer
    guidance_text: Find the concern your component serves and read its boundaries. Nothing here allocates work to a component.
  - profile: software-engineer
    guidance_text: Read these pages for meaning, not for interfaces. No event name, schema or service boundary is defined here.
  - profile: innocent-bystander
    guidance_text: The structural view and the scenarios show what the parts are and how they work together, with examples outside software.
related:
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/domain/guarantees
  - architecture/domain/information-ownership
  - architecture/arrangement-statements
  - architecture/domain/scenarios
  - architecture/logical-architecture
  - plans/open-decisions
  - context/glossary
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: The four approved decisions and the supplementary direction stated on these pages.
  - ref: adr/0005-problem-space-direction-and-authority-over-meanings
    note: The decision record of those four decisions.
  - context/architect-direction-2026-12-14-cartographers-compass
sidebar:
  order: 3
---

# Domain architecture

*View: domain decomposition.*

These pages describe the problem space of Spec Kitty, **collaborative work
coordination**: what people and agents who work together need settled, who
is concerned with each part, and what passes between the parts. They hold
for software and for other kinds of work alike. They define no event name,
schema, lifecycle state, service or implementation.

## The structural view

```mermaid
flowchart TD
    subgraph CWC["Collaborative work coordination"]
        ORG["<b>Organisational domain</b><br/>Who answers · Who decides<br/>Delegation and referral"]
        CH["<b>Charter domain</b><br/>Established ways of working<br/>Recipes · Expectations"]
        S["<b>Strategic coordination</b><br/>Goals · Objectives · Priorities<br/>Which Undertakings to establish"]
        O["<b>Operational coordination</b><br/>Undertakings · Work Packages<br/>Allocation · Dependencies<br/>What follows each ending"]
        E["<b>Collaborative execution</b><br/>Execution attempts<br/>An attributable account"]
        W["<b>Work context</b><br/>What work needs<br/>Custody of contributions and results"]
        A["<b>Operational awareness</b><br/>Where things stand<br/>Where attention is needed"]

        ORG -->|"Responsibility and authority"| S
        CH -->|"Applicable expectations"| S
        ORG -->|"Responsibility and authority"| O
        CH -->|"Applicable expectations"| O
        S -->|"Undertakings established"| O
        O -->|"Outcomes and evidence"| S
        O -->|"Work Packages"| E
        E -->|"What happened"| O
        E -->|"Contributions"| W
        W -->|"What is available"| O
        O -->|"What to show"| A
        W -->|"What is held"| A
    end

    classDef organisational fill:#7953b0,color:#fff,stroke:#9971d0
    classDef charter fill:#c18a32,color:#fff,stroke:#986c26
    classDef strategic fill:#2f6fb5,color:#fff,stroke:#24588f
    classDef operational fill:#16877d,color:#fff,stroke:#12665f
    class ORG organisational
    class CH charter
    class S strategic
    class O operational
```

*The domains and their principal relationships. A line shows conceptual
collaboration, not runtime dependency, transport or call direction. The
lines are not exhaustive: authority and expectations also reach whoever
performs the work.*

How to read it:

- **Two domains sit beside coordination.** The
  [organisational domain](./organisational-domain.md) says who answers and
  who may decide. The [Charter domain](./charter-domain.md) says which ways
  of working apply. Neither coordinates work and neither contains the other.
- **Coordination is two concerns.**
  [Strategic coordination](./strategic-coordination.md) decides what is
  worth pursuing. [Operational coordination](./operational-coordination.md)
  carries an Undertaking through.
- **Three concerns serve the work itself.**
  [Collaborative execution](./collaborative-execution.md) performs it,
  [work context](./work-context.md) holds what it needs and produces, and
  [operational awareness](./operational-awareness.md) makes it intelligible.

## Seven concerns, correlated

The [direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#13-reconcile-the-domain-correlation)
asks that the domain correlation recognise seven complementary concerns,
each with a principal question, and that they be correlated with the
structural view above "rather than replacing established domains". The
first two columns are the direction's. The others are this page's
correlation (**Candidate**).

| Concern | Principal question | In the structural view | Among the [logical responsibilities](../logical-architecture.md#the-responsibilities) | Kind of thing |
|---|---|---|---|---|
| Higher-level coordination | "What collective objectives are pursued, and how are related efforts organised?" | Not in it. [An additional concern](#higher-level-coordination-an-additional-concern) (**Decided**); how it relates to strategic coordination awaits further cartography | Nothing yet for what stands above several Undertakings | A concern of the problem space. Recognised, not commissioned |
| Undertaking / Mission | "How is a particular objective pursued?" | [Operational coordination](./operational-coordination.md). The Undertaking is the pursuit; a Mission is one arrangement of it | Answering for an Undertaking; Coordinating work | A concern of the problem space |
| Organisational authority | "Who is entrusted to decide, act or authorise exceptions?" | [Organisational domain](./organisational-domain.md) | Establishing who may decide | A concern of the problem space; a [prospective capability](./organisational-domain.md#a-prospective-capability), not commissioned |
| Charter | "What intellectual material informs or binds the work?" | [Charter domain](./charter-domain.md) | Establishing what applies | A concern of the problem space, and an existing component |
| Events | "What actually occurred?" | No domain of its own. [Operational history](./decisions-and-operational-history.md) is semantics that cross the domains; each domain is the authority for its own facts | Operational record | A responsibility: recording operational occurrences and evidence. **Decided:** it is distinguished "from the technical component realising it" |
| Event bus | "How is relevant information exchanged?" | No domain. The [generic capability](#generic-capabilities) of carrying messages | None: no meaning lives there | A mechanism. "Not the owner of organisational objectives or domain semantics" |
| Collaborating actors | "How are judgement and execution exercised?" | [Collaborative execution](./collaborative-execution.md), and the actors who take part in every other concern | Performing work | People and agents, not a component |

Four things from the structural view and the logical architecture are
not among the seven and are retained, as the direction asks: work
context and the custody of contributions and results; operational
awareness and presentation; providing places to work, which is the
workspace and the execution environment; and delivering guidance to the
performer, which is the adaptation to the performer's harness
([harness adaptation](../logical-architecture.md#harness-adaptation)).
Harness adaptation is told apart from environment provisioning and
product composition, with no boundary between them mandated
([disposition of 16 December 2026](../../context/architect-disposition-2026-12-16-native-kitty.md), D3).

Three readings follow from the correlation.

- **The seven are of different kinds.** Four are concerns of the problem
  space, one is a record, one is a mechanism and one is the people and
  agents themselves. Setting them in one table does not make them seven
  components or seven domains.
- **Events and the event bus are kept apart from each other and from
  meaning.** What occurred is a matter of record, and each fact has its
  authority in the domain it belongs to
  ([information ownership](./information-ownership.md#who-is-the-authority-for-what)).
  How information travels is a mechanism. Authority over a meaning
  follows domain responsibility, not ownership of an envelope
  ([authority over meanings](../logical-architecture.md#authority-over-meanings-and-contracts)).
- **Actors are in every row.** Judgement is exercised in coordinating,
  in establishing governance and in deciding who may decide, as well as
  in performing work. Collaborative execution is the domain of
  performing; it is not where all judgement lives.

### Complementary knowledge, distinct authority

The Architect's picture of how the concerns meet has the actor at the
centre: Charter says what ought to be done, the organisation says who
may decide, and the actor, informed by both, judges and applies, in
pursuit of a Mission and leaving a record in Events
([the diagram as relayed](../../context/architect-direction-2026-12-14-cartographers-compass.md#the-diagram-given-with-the-supplements-as-relayed)).
The diagram below is that picture, with higher-level coordination and
the event bus added from the direction's table.

```mermaid
flowchart TD
    CH["<b>Charter</b><br/>What ought to be done?"]
    ORG["<b>Organisational authority</b><br/>Who may decide?"]
    ACT["<b>Actor / consumer</b><br/>Judgement and application"]
    UM["<b>Undertaking / Mission</b><br/>What are we pursuing?"]
    EV["<b>Events</b><br/>What actually happened?"]
    HL["<b>Higher-level coordination</b><br/>Which collective objectives,<br/>and how related efforts are organised"]
    BUS(["<b>Event bus</b><br/>How information is exchanged.<br/>A mechanism: it owns no meaning"])

    CH -->|"Applicable governance:<br/>what binds, what informs"| ACT
    ORG -->|"Authority, delegation,<br/>authorised exceptions"| ACT
    ACT -->|"Work, decisions within discretion,<br/>referrals"| UM
    ACT -->|"An account of what<br/>was decided and done"| EV
    HL -->|"Commissions"| UM
    UM -->|"Outcomes and evidence"| HL
    ORG -.->|"Who may set objectives<br/>and commission"| HL
    EV -.->|"Evidence of what occurred"| HL
    EV -.-|"One of the things exchanged"| BUS

    classDef organisational fill:#7953b0,color:#fff,stroke:#9971d0
    classDef charter fill:#c18a32,color:#fff,stroke:#986c26
    classDef strategic fill:#2f6fb5,color:#fff,stroke:#24588f
    classDef operational fill:#16877d,color:#fff,stroke:#12665f
    class ORG organisational
    class CH charter
    class HL strategic
    class UM operational
```

*The seven concerns of the direction of 14 December 2026, arranged as
the Architect's "Complementary knowledge, distinct authority" and in the
colours of the structural view. Charter and the organisation each inform
the actor directly, and neither passes through the other: there is no
line between them, because an actor "may independently consult multiple
capabilities". Solid lines are what the actor draws on and does, and the
course of work with its return into higher-level coordination. Dashed
lines are information that coordination relies on. The event bus is
drawn below Events only because records of what happened are among the
things it carries; it is not Events' transport, and any concern may
exchange information through it. A line shows semantic
collaboration. In the direction's words, these distinctions "do not
establish deployment topology, mandatory services or a synchronous
interaction chain", and nothing here is a central coordinator. Work
context, operational awareness, places to work and the harness are left
out for legibility and are in the structural view and the logical
architecture.*

### What each concern answers for, and what it does not

The [second supplement](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-2-responsibility-boundaries-and-prevention-of-domain-leakage)
asks that the domain descriptions identify "both positive
responsibilities and negative responsibility boundaries". The table
gathers them; each cell links the page that holds the account. The
wording of the right-hand column follows the supplement where it speaks
and the domain pages elsewhere.

| Concern | Answers for | Does not thereby answer for |
|---|---|---|
| [Charter](./charter-domain.md#what-charter-answers-for-and-what-it-does-not) | "The representation, establishment and deterministic contextual resolution of intellectual governance". Its own access controls, integrity, establishment authority, revision history and resolution guarantees. | Accountabilities and assignments; delegation of decision authority; trust or competence assessment; decision routing or approval workflows; executing, verifying or enforcing practices; Mission progression; the historical record. Not "a universal governance and organisational context aggregator". |
| [Organisational authority](./organisational-domain.md#a-prospective-capability) | Accountabilities, responsibilities, operational frames, delegated decision authority, authorised exceptions, and who the relevant holders are. | Ways of working; what is pursued; allocating pieces of work; technical permissions. It makes no decision: people who hold authority do. No trust scoring, competence classification or hierarchy model is implied. |
| Events, as [the record of what occurred](./decisions-and-operational-history.md#a-decision-moment-during-a-mission) | "Evidence of what occurred, including consequential decisions and their provenance." | Decision authority: "Do not allocate operational decision authority to Events merely because it records decisions." The meaning of each fact, which belongs to its domain. Transport. |
| Event bus | Exchanging information. | Organisational objectives, domain semantics, or the record. |
| [Undertaking / Mission](./operational-coordination.md) | The pursuit of one Objective: its work, allocation, dependencies and endings. | Establishing, prioritising or coordinating collective objectives. Who may decide. What ought to be done. |
| [Higher-level coordination](#higher-level-coordination-an-additional-concern) | Collective objectives; how initiatives and Undertakings relate, depend and compete; commissioning; collective oversight. | Carrying any one pursuit through. Holding up an independently progressing Undertaking. A portfolio-management service is not prescribed. |
| [Collaborating actors](./collaborative-execution.md) | Judgement and application: interpreting circumstances, assessing suitability, applying and enforcing what binds, deciding within what was delegated, and an honest account. | Authority they were not given: competence, capability and a declaration of circumstances confer none. |

The table states intended responsibilities. The responsibility of
recording is not the component that realises it, so a repository named
Events may hold more than a record without the responsibility changing.
Where existing software differs, the difference is evidence. One case is
past: before Events 13 a write service in the Events repository held the
rule for which changes of standing are legal. Since then "legality stays in
Core" (**Decided**,
[answers of 24 December 2026](../../context/architect-answers-2026-12-24-events-13.md);
[who holds the legality](../../plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing)).

Four rules of the supplement govern every row.

- **Exchange is not transfer.** "Information may be exchanged or
  referenced across boundaries without transferring ownership." A
  concern that uses another's information consumes it; the
  [authority for each fact](./information-ownership.md#who-is-the-authority-for-what)
  stays where it was.
- **No aggregator.** "Consumers may independently consult multiple
  capabilities. Charter must not become a universal governance and
  organisational context aggregator."
- **A concern is not a component.** "A recognised problem domain does not
  automatically warrant a dedicated technical component. Where a
  specialised capability is absent, its responsibilities may be fulfilled
  through people, working agreements, documentation, existing tools or
  external systems."
- **Absence is not an invitation.** "Do not allocate an unrelated
  responsibility to an existing service merely because the intended
  independent capability is not yet implemented."

### Ten distinctions across the domains

The supplement lists ten pairs to be told apart explicitly. All ten were
already drawn somewhere in the reference; this table is the index to
them and adds no definition.

| "Explicitly distinguish" | Where it is drawn |
|---|---|
| "Information ownership from information consumption." | [Information ownership](./information-ownership.md#who-is-the-authority-for-what); [authority and local copies](./charter-domain.md#authority-and-local-copies) |
| "Intellectual relationships from normative establishment." | [Relationships are not governance](./knowledge-establishment-and-guidance.md#relationships-are-not-governance) |
| "Contextual applicability from actor-assessed suitability." | [Seven things kept apart](./knowledge-establishment-and-guidance.md#seven-things-kept-apart); [from finding to being bound](./knowledge-establishment-and-guidance.md#from-finding-to-being-bound) |
| "Responsibility from decision authority." | [Who answers, who decides, who acts](./organisational-domain.md#who-answers-who-decides-who-acts) |
| "Competence from delegated discretion." | [Prescription and discretion](./knowledge-establishment-and-guidance.md#prescription-and-discretion) |
| "Governance prescription from operational enforcement." | [What Charter answers for](./charter-domain.md#what-charter-answers-for-and-what-it-does-not); [kinds of influence](./contextual-governance.md#kinds-of-influence) |
| "Decision authority from decision recording." | [A decision moment during a Mission](./decisions-and-operational-history.md#a-decision-moment-during-a-mission) |
| "Current governance from historical evidence." | [Live governance and historical provenance](./charter-domain.md#live-governance-and-historical-provenance); [historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability) |
| "Objective establishment from objective pursuit." | [Higher-level coordination](#higher-level-coordination-an-additional-concern); [strategic coordination](./strategic-coordination.md); [Objective and Undertaking](./undertakings-and-coordination.md#objective-and-undertaking) |
| "Logical responsibilities from technical realisations." | [Domains are not components](#domains-are-not-components); [candidate realisations](../candidate-realisations.md) |

### Higher-level coordination, an additional concern

**Decided** ([closeout decisions of 14 December 2026](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#10-q10--cartographers-interpretations)):
"recognise it as an additional problem-space concern. Do not
definitively subordinate it to strategic coordination before further
cartography establishes that relationship." It is recognised and not
commissioned, and it adds no box to the structural view until that
cartography is done.

The [direction of the same day](../../context/architect-direction-2026-12-14-cartographers-compass.md#12-higher-level-coordination)
calls it, provisionally, initiative and portfolio coordination. It
includes "establishing and organising shared goals", "relating
programmes, initiatives and undertakings", "understanding dependencies
and competing priorities", "commissioning undertakings", "allocating
responsibilities and effort", "maintaining collective oversight" and
"reconsidering direction as evidence emerges". Four things bound it.

- **An Objective comes first.** "An Objective precedes a Mission. Not
  every goal is already a commissioned undertaking."
- **No fixed shape.** "Do not assume a fixed goal-to-Mission mapping or
  mandatory hierarchical decomposition." Recursive composition and
  independently progressing undertakings are preserved.
- **Scale changes the need, not the concern.** A single operator across
  several repositories benefits from an overview; a team of ten has "a
  greater need for shared oversight, coordination, delegation and
  alignment".
- **No system is implied.** "Possible realisations include people,
  working agreements, shared documentation, existing tools and future
  specialised capabilities." No portfolio-management service is
  prescribed.

Its terminology, information ownership, commissioning semantics and
oversight mechanisms are
[open](../../plans/open-decisions.md#objective-ownership-and-the-commissioning-of-undertakings).

## The architecture in one screen

Each line is **Decided** unless it says Candidate. The link leads to the one
page that holds the full account.

| | The architecture | Home |
|---|---|---|
| Undertaking | An Undertaking is the pursuit of an Objective within an established scope. It is identifiable and referenceable, and it is independent of how it is coordinated. | [Objective and Undertaking](./undertakings-and-coordination.md#objective-and-undertaking) |
| Arrangements | Mission-based coordination (a Mission) and direct governed invocation (a Governed Operation) are legitimate coordination arrangements, and not the only ones. **Candidate:** the reference attaches no obligation to either name. | [Coordination arrangements](./undertakings-and-coordination.md#coordination-arrangements) |
| What varies | Planning depth, orchestration sophistication, concurrency, isolation, administrative formality, durability and traceability vary independently. Coordination can be added to work under way without unnecessarily restarting it or duplicating its history. | [Characteristics](./undertakings-and-coordination.md#characteristics-that-vary-independently); [progressive formalisation](./undertakings-and-coordination.md#progressive-formalisation) |
| Recipes | A Mission Type is a reusable coordination recipe. It is never a prerequisite for doing work. | [Mission Types](./undertakings-and-coordination.md#mission-types) |
| Work | Three things are kept apart under every arrangement: the Work Package (intended work), the Execution attempt (an occurrence of performing it), and the Contribution with its disposition (what was produced and what is decided about it). There is no universal allocation cardinality, mandatory review stage or compulsory artefact. | [Three things kept apart](./work-packages-and-execution.md#three-things-kept-apart) |
| Authority | Responsibility, accountability, allocation, participation, decision authority and technical permission are different things. A caller-supplied actor label does not establish decision authority. A different reviewer label does not establish independence. | [Who answers, who decides, who acts](./organisational-domain.md#who-answers-who-decides-who-acts); [assurance claims](./organisational-domain.md#assurance-claims) |
| Knowledge | A Principle is a first-class intellectual concept, adoptable by itself. A Creed expresses intellectual orientation; a Charter establishes contextual operational governance. "An intellectual relationship does not inherently establish normative force." | [Kinds of knowledge](./knowledge-establishment-and-guidance.md#kinds-of-knowledge); [Creed and Charter](./knowledge-establishment-and-guidance.md#creed-and-charter) |
| Charter | "A Charter is an established way of working pertaining to a particular organisational or operational context, made available as governance and guidance to actors undertaking work within that context." Packs offer intellectual material, Charters establish ways of working, and actors put them into practice. | [From intellectual material to practice](./charter-domain.md#from-intellectual-material-to-practice) |
| Governance | Expectations come from several contexts, and Charter is one source among them. What applies is established by selection, combination, precedence and conflict resolution. An unresolved conflict is surfaced for judgement. Charter is a means of representing, establishing, deterministically resolving and retrieving governance; applying, verifying and enforcing it are the consumer's, for now. | [Establishing what applies](./contextual-governance.md#establishing-what-applies); [Charter domain](./charter-domain.md); [what Charter answers for](./charter-domain.md#what-charter-answers-for-and-what-it-does-not) |
| History | Traceability is proportionate to the work. A record that work was completed or accepted does not establish that its contribution is still present or applicable in the current result. | [Proportionate traceability](./decisions-and-operational-history.md#proportionate-traceability); [historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability) |
| Meanings | Authority over a meaning or a contract follows domain responsibility, not ownership of a repository, an envelope or an implementation. A semantic collaboration contract is not a technical interface contract. | [Authority over meanings and contracts](../logical-architecture.md#authority-over-meanings-and-contracts); [what a contract states](./collaboration-catalogue.md#what-a-contract-states) |
| Placement | Target, Contribution and Coordination destinations are logical roles, independent of physical placement, topology and storage. Co-located and separated arrangements are both supported, and neither gives universal atomicity. Partial success is intelligible and recoverable within the supported operational context, with no silent duplicate, overwrite or reversal of independent work during recovery. | [Placement roles](./placement-and-lifetimes.md#placement-roles); [partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery) |
| Custody | Custody and continued availability, preservation of established dependencies, safe retirement and deletion, and recovery have an explicit place. **Decided** ([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md), section 2.3): that place is the work context concern; no domain is added. | [Custody and continued availability](./placement-and-lifetimes.md#custody-and-continued-availability); [work context](./work-context.md) |
| Takeover | **Decided**: [the five rules on silence, takeover and exclusivity](./work-packages-and-execution.md#silence-takeover-and-exclusivity). | [Silence, takeover and exclusivity](./work-packages-and-execution.md#silence-takeover-and-exclusivity) |
| Information | **Candidate:** each operational fact has one authority, and its author, holder, keeper and witness are told apart. | [Who is the authority for what](./information-ownership.md#who-is-the-authority-for-what) |
| Arrangement statement | **Candidate:** an arrangement says what it provides: its places, what it can detect, the faults in scope and what it does not protect. | [What an arrangement declares](../arrangement-statements.md#what-an-arrangement-declares) |
| Guarantees | Four guarantees are stated with their enabling conditions and limits: history integrity, continued availability of established dependencies, applicable expectations, and protection against silent overwrite. Existing supported guarantees are not silently weakened. | [The four guarantees](./guarantees.md#the-four-guarantees) |
| Mechanisms | State machines and event-mediated execution are candidate mechanisms. Version control and particular storage are candidate realisations. Domain responsibilities and semantic collaboration contracts come first. For Core's executor, a non-preconfigured state machine driven by the supplied definition is the direction (Keystone D8, 21 December 2026); elsewhere the mechanism stays open. | [Candidate realisations](../candidate-realisations.md); [definition-driven execution](./operational-coordination.md#definition-driven-execution) |

These lines are distinctions of meaning. They are not a list of entities,
services, events, state machines or records to build, and one operation may
establish several of them at once
([modelling restraint](../../handbook/design-from-the-problem.md#modelling-restraint)).

## The domains

Every domain page has the same sections: purpose and scope, boundaries,
responsibilities, collaboration and an example. Terms are defined in the
[glossary](../../context/glossary.md) and nowhere else.

| Page | Its concern |
|---|---|
| [Strategic coordination](./strategic-coordination.md) | Goals and Objectives, which stand above individual Undertakings; choosing which Undertakings to establish; relating results to what was sought. |
| [Operational coordination](./operational-coordination.md) | Carrying an Undertaking through under any arrangement: Work Packages, allocation, dependencies, what follows each ending, referral. |
| [Organisational and accountability domain](./organisational-domain.md) | Who answers, who decides and who acts; delegation and referral; who may grant an exception; what an assurance claim means. |
| [Charter domain](./charter-domain.md) | Established ways of working: the intellectual material on offer, the way of working established for a context, and what of it informs or binds a piece of work; the adherence expected, which Charter states and does not enforce. |
| [Knowledge, establishment and guidance](./knowledge-establishment-and-guidance.md) | The problem around ways of working, more closely: six concerns, what is deterministic and what is judgement, eight responsibilities, a capability map and information ownership. Elaborates the Charter domain with its neighbours; it is not a further domain. |
| [Collaborative execution](./collaborative-execution.md) | Performing work: what the performer of an Execution attempt owes. |
| [Work context](./work-context.md) | What work needs and what it produces; custody of contributions and results. |
| [Operational awareness](./operational-awareness.md) | Making what happens intelligible, without claiming more than is known. |

Custody, preservation, retirement and recovery have no domain of their own.
Work context holds contributions and results and says whether they are still
available. Operational coordination knows who depends on what. The
organisational domain says who may authorise a retirement. Collaborative
execution hands a contribution into custody, and operational awareness shows
what is held and what is outstanding. The semantics are on
[placement, custody and recovery](./placement-and-lifetimes.md#who-is-concerned-with-what).
That custody sits in work context is Decided (section 2.3 of the same
disposition); the finer allocation is on the
[worklist](../../plans/open-decisions.md#custody-the-operational-record-and-the-coordination-destination).

## How work is coordinated and carried out

These pages hold the semantics that cross the domains.

| Page | What it holds |
|---|---|
| [Undertakings and coordination](./undertakings-and-coordination.md) | Objective and Undertaking, coordination arrangements, the characteristics that vary, Mission Types, progressive formalisation. |
| [Work Packages and execution](./work-packages-and-execution.md) | Work Package, Execution attempt, Contribution and disposition; endings and what follows; dependencies; decomposition. |
| [Contextual governance](./contextual-governance.md) | The contexts that govern work, the kinds of influence, establishing what applies, change during work, exceptions. |
| [Operational history, evidence and decisions](./decisions-and-operational-history.md) | Proportionate traceability, decisions and referrals, what history is and is not evidence of. |
| [Placement, custody and recovery](./placement-and-lifetimes.md) | Placement roles, co-located and separated arrangements, custody, retirement and deletion, partial success. |
| [Qualities, invariants and guarantees](./guarantees.md) | Design qualities D-01 to D-27, semantic invariants I-01 to I-08, and the four guarantees. |

Five pages cut across all of them:

| Page | What it holds |
|---|---|
| [Information ownership and worked collaborations](./information-ownership.md) | Who is the authority for each operational fact, and three collaborations walked step by step. |
| [Capability view](./capabilities-and-realisations.md) | What the architecture must be able to do, whose concern each capability is, and how existing realisations stand. |
| [Collaborations around ways of working](./guidance-collaborations.md) | Seven collaborations as semantic contracts with sequence diagrams, and seven applicability and resolution scenarios. |
| [Collaboration view and catalogue](./collaboration-catalogue.md) | The exchanges between domains, grouped into principal interactions, each with its semantic contract. |
| [Representative scenarios](./scenarios.md) | Ten scenarios, most of them outside software, and the index of journeys UJ-01 to UJ-17. |

A newcomer reads this page, the first five pages on how work is coordinated
and the scenarios. The full reading order is on the
[architecture hub](../README.md#reading-order): this hub and its pages,
then information ownership, then the
[logical architecture](../logical-architecture.md).

## Generic capabilities

Coordinated work has four needs in common with most other activity: keeping
information, carrying messages, managing revisions, and somewhere for
execution to happen. On a packing line these are a filing cabinet, the
internal post, dated revisions of a procedure and a training room. In
software they are a repository, a queue or a shared file, version control
and a build machine.

No meaning lives here. What a piece of information means, who may change it
and what a message obliges belong to the domains above. Keeping a durable
record is one of these capabilities, used in the measure that governance and
the work require. Git, message brokers and runtimes are ways of meeting the
needs, not parts of the domain, and the needs are not elaborated further.

## Domains are not components

- **Naming a domain builds nothing.** A domain is a concern. It is not a
  bounded context, a logical responsibility, a service or a data model, and
  no one-to-one correspondence with any of these is assumed. Existing tools,
  external services, human practices, configuration and custom software are
  equally legitimate realisations.
- **Absence of software is not absence of capability.** A concern that
  people already meet with a notice board or a meeting is met.
- **An external system can stand in more than one relationship to the
  ecosystem.** Three are distinguished: *architectural reference*, read
  for what it shows about a problem; *independent contractual
  interoperability*, working with the ecosystem through a contract,
  whichever side publishes it; and *officially supported integration*.
  They are not exclusive of one another. Being used as a realisation is
  a separate matter again.
  *Candidate*, accepted in principle by the Architect on 20 December 2026 ([rulings](../../context/architect-rulings-2026-12-20-outstanding-decisions.md#108--clockwork); [answer 4](../../context/architect-answers-2026-12-20-clockwork.md#the-operators-message-on-the-research), relayed). The rulings on #109 record that "No officially supported integration is established" ([rulings of 20 December 2026](../../context/architect-rulings-2026-12-20-outstanding-decisions.md#109--external-systems).
- **Collaboration before internals.** What passes between the concerns, and
  what it means, is designed before the inside of any solution. A mechanism
  is justified by the capability it provides, the guarantees it supports and
  the inadequacy of simpler alternatives.

The pages say "domain" for each concern, as their sources do. Each is a
subdivision of the one domain, collaborative work coordination. Only the
organisational domain is classified: it is a supporting domain. Deciding
which responsibilities and components serve a concern is solution design and
starts from the [capability view](./capabilities-and-realisations.md).

## Standing of statements

A page's metadata says whether it is approved or a draft. An approved page can
still hold candidates: three marks say what a statement rests on, and they are
used sparingly.

| Mark | Means |
|---|---|
| **Decided** | An Architect decision or approved direction. The page links its source record once, in its Sources section or beside the statement. |
| **Candidate** | Proposed and not decided. This includes placements made on these pages and realisations described in the solution space. |
| Open | Not explained in place. The page says in one sentence that the matter is open and links its entry on the [worklist](../../plans/open-decisions.md). |

The domain structure itself is Candidate: the Architect supplied it as a
starting point. Within it, that strategic and operational coordination are
distinct, and that the organisational domain is orthogonal to Charter and to
coordination, are Decided.

## Sources

- [Closeout decisions of 14 December 2026](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md):
  the definition of a Charter; higher-level coordination as an additional
  concern; Events' recording responsibility apart from its component.
- The [second supplement](../../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-2-responsibility-boundaries-and-prevention-of-domain-leakage)
  to the same direction and the diagram relayed with it: positive and
  negative responsibility boundaries, the ten distinctions, and the
  arrangement of the correlation diagram.
- [Direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md):
  the seven concerns correlated (section 13); Principle, Creed and
  Charter, and Charter's responsibility boundary (sections 3, 4 and 9),
  in the one-screen statement.
- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decisions 1 to 4 and sections 3.1 to 3.4. Recorded in
  [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md).
- [Baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
  and [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md),
  11 December 2026: what an Undertaking is, the established direction, and
  modelling restraint.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md):
  the desiderata, invariants and journeys.
- [Operation Clear Deck commission](../../context/architect-direction-2026-12-11-clear-deck.md),
  which asked for this reconciliation; its
  [disposition](../../context/architect-disposition-2026-12-11-clear-deck.md),
  and the
  [answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md).
- [Design handover](../../context/architect-direction-2026-12-07-operation-cartography.md)
  and [clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md)
  of 7 December 2026: the domain structure, and that domains are not
  components.
  [Debrief of 9 December 2026](../../context/architect-direction-2026-12-09-organisational-domain.md):
  the classification of the organisational domain.
- [Proposal of 29 November 2026](../../context/strategic-domain-proposal.md):
  the earlier ten subdomains and the generic capabilities.
- Historical record, kept as written: the
  [Untangled Kitty reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md),
  the
  [questions of 7 December with the Architect's answers](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md),
  and the
  [reconciliation with the earlier decomposition](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/reconciliation.md).
  This page as it stood before the reconciliation is at [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/README.md).
