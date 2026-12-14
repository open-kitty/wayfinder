---
okf_version: "0.2"
title: Domain architecture
description: The problem space of collaborative work coordination - the current architecture on one screen, the domains, how work is coordinated, and the standing of statements.
doc_status: draft
updated: 2026-12-14T00:00:00Z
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
        CH["<b>Charter domain</b><br/>Ways of working<br/>Recipes · Expectations"]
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
  worth pursuing, for one Undertaking and across many. [Operational coordination](./operational-coordination.md)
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
| Higher-level coordination | "What collective objectives are pursued, and how are related efforts organised?" | [Strategic coordination](./strategic-coordination.md#above-individual-undertakings), seen across many Undertakings | Answering for an Undertaking, in part; nothing yet for what stands above several | A concern of the problem space. Recognised, not commissioned |
| Undertaking / Mission | "How is a particular objective pursued?" | [Operational coordination](./operational-coordination.md). The Undertaking is the pursuit; a Mission is one arrangement of it | Answering for an Undertaking; Coordinating work | A concern of the problem space |
| Organisational authority | "Who is entrusted to decide, act or authorise exceptions?" | [Organisational domain](./organisational-domain.md) | Establishing who may decide | A concern of the problem space; a [prospective capability](./organisational-domain.md#a-prospective-capability), not commissioned |
| Charter | "What intellectual material informs or binds the work?" | [Charter domain](./charter-domain.md) | Establishing what applies | A concern of the problem space, and an existing component |
| Events | "What actually occurred?" | No domain of its own. [Operational history](./decisions-and-operational-history.md) is semantics that cross the domains; each domain is the authority for its own facts | Operational record | A responsibility, and an existing component that is one candidate for it |
| Event bus | "How is relevant information exchanged?" | No domain. The [generic capability](#generic-capabilities) of carrying messages | None: no meaning lives there | A mechanism. "Not the owner of organisational objectives or domain semantics" |
| Collaborating actors | "How are judgement and execution exercised?" | [Collaborative execution](./collaborative-execution.md), and the actors who take part in every other concern | Performing work | People and agents, not a component |

Four things from the structural view and the logical architecture are
not among the seven and are retained, as the direction asks: work
context and the custody of contributions and results; operational
awareness and presentation; providing places to work, which is the
workspace and the execution environment; and delivering guidance to the
performer, which is the harness.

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

```mermaid
flowchart TD
    HL["<b>Higher-level coordination</b><br/>Collective objectives<br/>How related efforts are organised"]
    UM["<b>Undertaking / Mission</b><br/>How one objective is pursued"]
    ACT["<b>Collaborating actors</b><br/>Judgement and execution"]
    ORG["<b>Organisational authority</b><br/>Who is entrusted to decide,<br/>act or authorise exceptions"]
    CH["<b>Charter</b><br/>What informs or binds the work"]
    EV["<b>Events</b><br/>What actually occurred"]
    BUS(["<b>Event bus</b>: how relevant information is exchanged. A mechanism; it owns no meaning"])

    ORG -.->|"Authority"| HL
    HL -->|"Commissions"| UM
    UM -->|"Outcomes and evidence"| HL
    ORG -.->|"Authority and delegation"| UM
    CH -.->|"Applicable governance"| UM
    ORG -.->|"Authoritative context"| CH
    UM -->|"Work"| ACT
    ACT -->|"Results, and an account"| UM
    ORG -.->|"Delegated discretion"| ACT
    CH -.->|"What binds, what informs"| ACT
    UM -.->|"What was decided and done"| EV
    ACT -.->|"What was decided and done"| EV
    EV --- BUS

    classDef organisational fill:#7953b0,color:#fff,stroke:#9971d0
    classDef charter fill:#c18a32,color:#fff,stroke:#986c26
    classDef strategic fill:#2f6fb5,color:#fff,stroke:#24588f
    classDef operational fill:#16877d,color:#fff,stroke:#12665f
    class ORG organisational
    class CH charter
    class HL strategic
    class UM operational
```

*The seven concerns of the direction of 14 December 2026, in the colours
of the structural view. Solid lines are the course of work, with the
return from undertaken work into higher-level coordination. Dashed lines
are information that work relies on or leaves behind; what Events keeps
is available to every concern, higher-level coordination included, and
those lines are not drawn. A line shows conceptual collaboration. In the direction's words, these distinctions
"do not establish deployment topology, mandatory services or a
synchronous interaction chain". Work context, operational awareness,
places to work and the harness are left out for legibility and are in
the structural view and the logical architecture.*

The correlation rests on two placements that are not decided: that
higher-level coordination is strategic coordination seen across many
Undertakings, and that "Events" in the direction's table names the
record of what occurred and not the existing component as such. Both are
on the
[worklist](../../plans/open-decisions.md#conceptual-domains-and-their-possible-realisations).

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
| Knowledge | A Principle is a first-class intellectual concept, adoptable by itself. A Creed expresses intellectual orientation; a Charter establishes contextual operational governance. A relationship between pieces of knowledge carries no normative force. | [Kinds of knowledge](./knowledge-establishment-and-guidance.md#kinds-of-knowledge); [Creed and Charter](./knowledge-establishment-and-guidance.md#creed-and-charter) |
| Governance | Expectations come from several contexts, and Charter is one source among them. What applies is established by selection, combination, precedence and conflict resolution. An unresolved conflict is surfaced for judgement. Charter represents, establishes, resolves and retrieves governance; applying, verifying and enforcing it are the consumer's. | [Establishing what applies](./contextual-governance.md#establishing-what-applies); [Charter domain](./charter-domain.md); [what Charter answers for](./charter-domain.md#what-charter-answers-for-and-what-it-does-not) |
| History | Traceability is proportionate to the work. A record that work was completed or accepted does not establish that its contribution is still present or applicable in the current result. | [Proportionate traceability](./decisions-and-operational-history.md#proportionate-traceability); [historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability) |
| Meanings | Authority over a meaning or a contract follows domain responsibility, not ownership of a repository, an envelope or an implementation. A semantic collaboration contract is not a technical interface contract. | [Authority over meanings and contracts](../logical-architecture.md#authority-over-meanings-and-contracts); [what a contract states](./collaboration-catalogue.md#what-a-contract-states) |
| Placement | Target, Contribution and Coordination destinations are logical roles, independent of physical placement, topology and storage. Co-located and separated arrangements are both supported, and neither gives universal atomicity. Partial success is intelligible and recoverable within the supported operational context, with no silent duplicate, overwrite or reversal of independent work during recovery. | [Placement roles](./placement-and-lifetimes.md#placement-roles); [partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery) |
| Custody | Custody and continued availability, preservation of established dependencies, safe retirement and deletion, and recovery have an explicit place. **Decided** ([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md), section 2.3): that place is the work context concern; no domain is added. | [Custody and continued availability](./placement-and-lifetimes.md#custody-and-continued-availability); [work context](./work-context.md) |
| Takeover | **Decided**: [the five rules on silence, takeover and exclusivity](./work-packages-and-execution.md#silence-takeover-and-exclusivity). | [Silence, takeover and exclusivity](./work-packages-and-execution.md#silence-takeover-and-exclusivity) |
| Information | **Candidate:** each operational fact has one authority, and its author, holder, keeper and witness are told apart. | [Who is the authority for what](./information-ownership.md#who-is-the-authority-for-what) |
| Arrangement statement | **Candidate:** an arrangement says what it provides: its places, what it can detect, the faults in scope and what it does not protect. | [What an arrangement declares](../arrangement-statements.md#what-an-arrangement-declares) |
| Guarantees | Four guarantees are stated with their enabling conditions and limits: history integrity, continued availability of established dependencies, applicable expectations, and protection against silent overwrite. Existing supported guarantees are not silently weakened. | [The four guarantees](./guarantees.md#the-four-guarantees) |
| Mechanisms | State machines and event-mediated execution are candidate mechanisms. Version control and particular storage are candidate realisations. Domain responsibilities and semantic collaboration contracts come first. | [Candidate realisations](../candidate-realisations.md) |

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
| [Strategic coordination](./strategic-coordination.md) | Goals and Objectives, which stand above individual Undertakings; choosing which Undertakings to establish; relating results to what was sought. Seen across many Undertakings: how initiatives relate, depend and compete, and collective oversight. |
| [Operational coordination](./operational-coordination.md) | Carrying an Undertaking through under any arrangement: Work Packages, allocation, dependencies, what follows each ending, referral. |
| [Organisational and accountability domain](./organisational-domain.md) | Who answers, who decides and who acts; delegation and referral; who may grant an exception; what an assurance claim means. |
| [Charter domain](./charter-domain.md) | Ways of working: what is offered, selected and in force; principles, values and creeds; the adherence expected, which Charter states and does not enforce. |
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

Four pages cut across all of them:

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

Every page in the reference is a draft. Three marks say what a statement
rests on, and they are used sparingly.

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
  [Untangled Kitty reconciliation](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md),
  the
  [questions of 7 December with the Architect's answers](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/questions.md),
  and the
  [reconciliation with the earlier decomposition](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/reconciliation.md).
  This page as it stood before the reconciliation is at [revision `173498b`](https://github.com/spec-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/README.md).
