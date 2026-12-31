---
title: Collaborations around ways of working
description: Seven collaborations around ways of working as semantic contracts with sequence diagrams, failure semantics and guarantees, and seven applicability scenarios.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, charter, collaboration, semantic-contracts, applicability, scenarios, intended-architecture]
audience:
  - profile: architect
    guidance_text: Candidate contracts proposed for your approval. They are the proposed content of the open matter "semantic collaboration contracts". Each diagram keeps judgement with an actor and evaluation with the deterministic part.
  - profile: kitty-maintainer
    guidance_text: Semantic contracts only. No endpoint, schema or transport is stated, and none is implied. A component owns its technical contract.
  - profile: software-engineer
    guidance_text: Read the failure and interruption notes under each collaboration, and the scenarios. "Cannot be determined" and "could not answer" are different from "nothing applies".
  - profile: innocent-bystander
    guidance_text: Each diagram is a conversation between people and roles. Start with K-3, asking what applies, and the scenarios at the end.
related:
  - architecture/domain
  - architecture/domain/knowledge-establishment-and-guidance
  - architecture/domain/charter-domain
  - architecture/domain/collaboration-catalogue
  - architecture/domain/contextual-governance
  - architecture/domain/information-ownership
  - architecture/domain/guarantees
  - architecture/candidate-realisations
  - context/architect-direction-2026-12-12-sense-making-and-charter-boundary
  - context/architect-rulings-2026-12-12-applicable-environment-semantics
  - plans/open-decisions
  - context/architect-direction-2026-12-14-cartographers-compass
  - context/architect-answers-2026-12-21-keystone-reconciliation
sidebar:
  order: 16
---

# Collaborations around ways of working

*View: domain decomposition, as collaboration.*

This page gives the collaborations that the responsibilities on
[knowledge, establishment and guidance](./knowledge-establishment-and-guidance.md)
take part in. It elaborates two interactions of the
[collaboration catalogue](./collaboration-catalogue.md),
[asking what applies](./collaboration-catalogue.md#2-asking-what-applies)
and
[changing what applies while work is under way](./collaboration-catalogue.md#3-changing-what-applies-while-work-is-under-way),
and the
[Charter composition exchanges](./charter-domain.md#charter-composition-exchanges).

Everything here is **Candidate** unless marked **Decided** with its
source. The contracts are semantic: what an exchange means, who answers
for it, what authority it carries and how it may fail. They state no
technical interface; a component owns its technical contract
([ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md)).
Whether these are the intended contracts is
[open with the Architect](../../plans/open-decisions.md#charter-matters-left-open-on-12-december-2026).

## Reading the diagrams

Participants are responsibilities and people. No arrow is a call, a
transport or a process boundary, and none need be an asynchronous event.
Three participants recur.

| In the diagrams | Is |
|---|---|
| **The offering** | What has been published to choose from (R2), holding what authors wrote (R1). |
| **Record of what is established** | The keeper of what is in force for an environment, with each item's force and the decision behind it (R5). |
| **Resolution** | The deterministic part (R6): it evaluates and combines, and judges nothing. |

The page's participants and the
[collaboration catalogue's](./collaboration-catalogue.md) are the same
things under different names. The exchange tables below use this page's
names.

| On this page | In the catalogue |
|---|---|
| Resolution | The Charter domain, in its deterministic part |
| The record of what is established | The Charter domain, as keeper of what is in force |
| The offering | The offering, with its authors (X-31, X-46) |
| Whoever may establish; whoever made the uptake decision | Whoever holds authority over the governance in force |
| The asker | Any participant (X-29) |
| Whoever selects | Whoever selects |
| Whoever composes | An actor: whoever selects, when composing a proposal |
| Whoever holds the draft | An actor: the selector, or whoever the composer hands the draft to |
| Whoever coordinates; the performer | Operational coordination; performers |
| Those affected; anyone holding a reference | The same |

**Decided:** resolution is deterministic, and actors interpret
circumstances, assess suitability and decide
([Charter domain](./charter-domain.md#a-deterministic-service-judgement-with-actors)).
In every diagram a note marks where an actor judges.

In the terms of the library example on
[knowledge, establishment and guidance](./knowledge-establishment-and-guidance.md#a-library-as-a-way-of-seeing-it)
(*direction, as relayed*): K-1 is browsing the shelves; K-2 is choosing
books and deciding to live by them; K-3 and K-7 are consulting the
relevant teachings as activities change; K-4 is asking whoever has the
authority when two teachings that bind cannot both be followed; K-5 is a
new edition arriving; K-6 is finding out which edition someone was
working from. In none of them does the librarian decide how the patron
lives.

## Exchanges

The collaborations use the catalogue's exchanges and eight further
identifiers, X-73 to X-80, numbered on from the catalogue. One of them,
X-75, is withdrawn as a separate exchange: it is the same exchange as X-37
(restated), so seven are defined here. Its id stays so that references to
it remain stable. All are Candidate.

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-73 | Statement of circumstances | The asker → Resolution | Part of the query X-29 | What the asker knows of the work and of the environmental forces that bear on it: the environment, the kind of activity, the performer's role, and a recipe and step *if one is being followed*. It is the asker's reading. What is unknown stays unknown. |
| X-74 | Statement of force and basis | Whoever may establish → The record of what is established | Part of the command X-30 (authorised decision) | For an item or a set: whether it binds or advises here, what may relax it, and the basis on which the decider holds authority, as they state it. |
| X-75 | Withdrawn | — | — | The same exchange as X-37 (restated), "Consequences of a selection", on the [Charter domain](./charter-domain.md#charter-composition-exchanges). Use X-37. |
| X-76 | Reference resolution | Anyone holding a reference → The keepers of content and of what is established | Query | "What did this reference name?" The answer is the content, or *no longer retrievable*, with the reason and what is still known. |
| X-77 | Change description | The record of what is established → Whoever asks; those affected | Fact (X-18, with content) | Between two references: what entered, what left, what changed in force, and whose decision it was. |
| X-78 | Uptake decision | Whoever may establish → The record of what is established | Command: authorised decision | For a published revision: taken up at once, at a stated boundary, or held. A held revision is held because someone decided. |
| X-79 | Hold cannot be kept | The record of what is established → Whoever made the uptake decision | Notification; a request for a decision | A held revision is no longer available. Nothing is taken up in its place until someone decides. |
| X-80 | Added relationship | Whoever composes → Whoever holds the draft | Fact, stated by its author | A relationship between two pieces of material that their authors did not state, added by whoever composes, with a reason. It is held with the draft, kept apart from the relationships authors stated, and confers no force. It reaches the record of what is established only within X-30 with X-74, when the draft is adopted. (*Architect-endorsed direction, relayed*, as to the use; the exchange is a Candidate.) |

*X-37 as used here* (**Candidate**). Where values are declared, the answer
may add what can be
[calculated within the boundary](./knowledge-establishment-and-guidance.md#values-creeds-and-what-may-be-calculated):
per value, what the selection enables, deters, leaves neutral or leaves
unknown. Unknowns are listed and never filled in. The answer is unordered:
a ranking is given only when the actor asks for one with their own formula
and weights, and is marked as theirs. It gives no verdict.

Three composition exchanges are restated on the
[Charter domain](./charter-domain.md#charter-composition-exchanges) page so
that they sit within the deterministic boundary: X-37, X-38 and X-42. The
restated forms are used below.

## K-1. Reading what is on offer, with nothing but the material

*Purpose.* A person or an agent decides whether a collection of ways of
working is worth adopting, and learns from it, before anything is
installed, registered or selected.

*Takes part.* A reader (R3). Authors and a publisher (R1, R2), through
what they wrote.

*What the material says for itself.* For each practice: what it asks; why,
and the benefit intended; the circumstances it pertains to; the forces
that favour it and those that work against it; what it costs; what could
be done instead; how it goes wrong; what it relates to. For each
collection: what it is for, whom it is for and what it presumes.

**Decided** (rulings on intellectual representation, D7): such
considerations are optional, are kept distinct from one another, and not
every artefact need have every one; they are made available "without
interpreting [their] intellectual meaning or determining suitability".

This is a description of what a reader must be able to learn. It is not
a list of fields: any of it may be carried in prose, and no concern needs
a dedicated place in a form. Cost and "how it goes wrong" are often one
thing. "The circumstances it pertains to" is two things: a small part is
applicability that a mechanism can evaluate, such as a language or an
activity; most is information about suitability, for the reader to weigh.

*Worked examples, as evidence.* Three draft revisions of existing
artefacts show what this looks like in practice. They are proposals in
another repository, not adopted content. A practice against
over-building states its forces, its consequences and its rationale, and
shows how a prompt for reflection had become a gate. A practice of
experiments that are allowed to fail separates applicability that a
mechanism can evaluate (the activity) from suitability (enabling and
resisting forces), and records that a safety-critical or regulated
setting "is not a prohibition" and changes the form of the experiment to
a simulation or a sandbox. A rule on handling credentials shows an author
who forecloses discretion, so that "did not say" and "says there is no
exception" read differently. Each marks what was recovered from a source,
what is the reviser's, and what is not known.

*Before and after.* Before: nothing. After: the reader can say which
practices pertain to their kind of work, what adopting each would ask, and
what each author says about where it serves.

*Judgement.* All of it is the reader's.

*Fails when.* The reader cannot tell what a practice is for, or where it
serves, without a tool that interprets it, or without reading the
relationships around it. That is a failure of authoring and offering. It
is not repaired by resolution.

*Guarantee asked.* The material is intelligible on its own. No exchange
with any service is needed to read it. Where an author did not say whether
a force matters, that is told apart from saying it does not.

*May vary.* File form, site, index, search.

## K-2. Establishing what a group will work by

*Purpose.* Ways of working are chosen for an environment, looked at, and
put in force by someone entitled to.

*Takes part.* Whoever selects (R4). Resolution (R6). Whoever may establish
(R5), located by the organisational domain. Those affected.

```mermaid
sequenceDiagram
    autonumber
    actor S as Whoever selects
    participant O as The offering
    participant R as Resolution
    actor A as Whoever may establish
    participant K as Record of what is established
    actor P as Those affected

    S->>O: query X-42: what is offered that pertains to these circumstances, and what do its authors say of it?
    O-->>S: the material, with stated relationships and authors' accounts
    Note over S: The selector reads the environment, weighs forces, values and trade-offs, composes a proposal, and may connect material from different authors (X-80, held with the draft)
    S->>R: query X-37: what would this selection bring into force?
    R-->>S: its consequences, or "cannot be composed" with the reason
    S->>A: command: request for a decision, with the proposal and its trade-offs
    alt the holder adopts it
        A->>K: command X-30 with X-74 (and any X-80 held with the draft): in force here, each item's force, my basis
        K-->>A: recorded, with its reference
        K-)P: fact X-18 with X-77: what is now in force and what changed
    else the holder declines or asks for changes
        A-->>S: decision: not adopted, with the reason
    else nobody can be identified who may decide
        Note over S,A: "Who may establish" is not established. Nothing is in force.
    end
```

*Composition.* *Architect-endorsed direction, relayed.* Whoever composes may add
relationships between material from different authors, which is how five
independently written collections become one body of knowledge for an
organisation. The added relationships are the composer's and are told
apart from the authors'. Connecting two things confers no authority, and
adopting a principle does not adopt every practice derived from it.

*What the selector intends* (**Decided**, [the Architect's revised rulings of 12 December 2026](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md), section
7, J2 and J3). "Prefer explicit adoption over implicit universal
inclusion. Distinguish omitted update fields from explicitly empty
selections." "Preserve unmentioned selections unless replacement is
explicitly intended. Establishment, modification and scoped replacement
are meaningful consumer intentions." So establishing for the first time,
changing part of what is established and replacing a stated part of it
are three intentions, and saying nothing about something is not the same
as selecting none of it. Starter selections may make a first
establishment convenient.

*An interview belongs to whoever conducts it* (**Decided**, J1). "The
interaction belongs to a consumer, not necessarily Core. Charter should
independently provide the deterministic knowledge, relationship,
value-assessment and establishment capabilities that support an
incremental interview."

*The interview is intelligent and adaptive* (**Decided**, [the Architect's clarification of 12 December 2026 on AI-assisted establishment, values and Creeds](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md),
sections [1](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#1-immediate-correction-of-interpretation) to [3](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#3-authored-interview-material--i-a) and [8](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#8-requested-reconciliation); see [Sources](#sources)). Questions chosen by a model
and AI-assisted selection of aligned material are "intended
capabilities, not departures required by the deterministic boundary".
An interviewing agent should be able to interpret earlier answers and
choose follow-up questions; discover relevant values, principles,
paradigms, directives and supporting material; retrieve relationships,
environmental considerations and attributed impact assessments; identify
ambiguities, competing preferences and inconsistent positions; present
scenarios and explore trade-offs; recommend material and candidate
compositions, and revise them; and assist with establishing and later
reassessing a Creed and a Charter. "The interview is not merely an
extraction mechanism for pre-existing preferences. It should help the
interviewee develop, challenge and articulate an informed position." "Do
not reduce this capability to a fixed questionnaire."

*Authored interview material.* **Decided**, same clarification, section
[3](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#3-authored-interview-material--i-a): "An authored question bank is a useful addition to the intellectual
offering." Questions, scenarios and exercises may be associated with
values, principles, paradigms and environmental forces, and serve
"human-led, AI-assisted or otherwise automated interviews". It is not
"an exhaustive script" and does not "prevent an interviewing agent from
formulating additional questions". "Explore reuse of the existing
intellectual artefact and relationship mechanisms before introducing a
dedicated interview subsystem."

**Candidate**, a reading of the above and not part of it: X-36 offers
material to draw on; it does not fix what is asked.

### With an interview

The [direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md#5-establishment-through-an-intelligent-interview)
describes establishment that starts from an operator's intellectual
orientation and not from a catalogue
([establishing through an interview](./knowledge-establishment-and-guidance.md#establishing-through-an-interview)).
The diagram is the collaboration above with the interview drawn in. Its
participants are the direction's; the table gives each one's name on
this page.

| In the direction | On this page |
|---|---|
| Operator | The person whose answers they are (X-43) |
| Intelligent interview assistant | Whoever selects (R4), as a facilitator: a consumer of Charter, human or agent |
| Intellectual knowledge provider | The offering (R1, R2) |
| Authorised adopter | Whoever may establish (R5) |
| Charter | Resolution and the record of what is established (R6, R5's record) |
| Consuming actors | The asker (R8) |

```mermaid
sequenceDiagram
    autonumber
    actor OP as Operator
    actor IA as Interview assistant
    participant KP as Intellectual knowledge provider
    actor AD as Authorised adopter
    participant CH as Charter
    actor CA as Consuming actors

    rect rgba(47, 111, 181, 0.12)
    Note over OP,KP: Proposing. Nothing here is in force.
    IA->>OP: asks about context, objectives, values, beliefs, restrictions and discretion
    OP-->>IA: answers, in the operator's own words
    Note over IA: The assistant interprets, and keeps apart what was said and what it inferred
    IA->>KP: what relates to these principles and values?
    KP-->>IA: principles, paradigms, directives and practices, as related
    IA->>CH: what would this selection bring into force?
    CH-->>IA: its consequences, deterministically
    IA->>OP: a proposal, with inferences, alternatives and trade-offs
    OP-->>IA: confirms, corrects or declines each part
    end
    rect rgba(193, 138, 50, 0.14)
    Note over AD,CH: Establishing. An authorised decision.
    IA->>AD: request for a decision, with the proposal
    AD->>CH: establishes: in force here, with each item's force
    CH-->>AD: recorded
    end
    CA->>CH: what applies to this work, in these circumstances?
    CH-->>CA: what binds and what informs, each with its source
    Note over CA: Applying, verifying and enforcing are the consuming actor's
```

*Proposing and establishing are different acts. Anyone may propose;
only someone entitled may establish, even when one person does both. The assistant may reason with a model;
Charter records and resolves and needs none. The operator and the
authorised adopter may be the same person, and the knowledge provider
may be Charter's own offering or another source. A conceptual
collaboration: no line is a call, and the interview mechanism is
undecided.*

**Decided** ([G-11 dispositions of 20 December 2026](../../context/architect-disposition-2026-12-20-g11.md),
Q1 and Q2, as relayed). "An interview is an instrument, not a domain
concept"; workshops, conversational agents and direct authoring may play
the assistant's part. Four responsibilities are kept apart: authoring
reusable material ("Open Packs and other authors"); facilitating
elicitation, discussion and interpretation ("any suitable human, agent or
application"); authorising adoption ("the contextually appropriate
governance authority"); and supporting establishment, deterministic
resolution and distribution ("Charter"), "independently of the
facilitating instrument". The table above names them on this page; the
facilitator's row is not reserved to Core or any other component.

The earlier design material for an interview, the Charter service's
"plain budget form" of 100 points over values among it (Charter
ADR-0014, as read on `open-kitty/spec-kitty-charter` at `0d08a18`;
evidence, not intended architecture), is one elicitation technique among
several and is not the shape of the interview. The direction of
14 December says: "Do not introduce a mandatory value-scoring system, a
fixed numerical allocation budget or an automated judgement mechanism."

*Ways of eliciting.* **Decided**, section [5](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#5-trade-offs-and-acquiescence): "Forced-choice exercises,
constant-sum allocation, comparative scenarios and explicit
deprioritisation are useful elicitation techniques. They should remain
available without becoming universally prescribed interview procedures."
Their purpose is "to reveal meaningful preferences and tensions, not to
manufacture a complete numerical profile".

*Whose statement it is.* **Decided**, section [6](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#6-provenance-and-establishment--cr-6). Five things are told
apart and attributed: "Statements made directly by the interviewee";
"Interpretations inferred from their answers"; "Recommendations
generated by an interview agent"; "Inherited organisational or project
material"; and "Statements confirmed or established by an appropriately
authorised actor". "An AI-generated interpretation must not silently
become an established belief attributed to the interviewee." "An agent
may prepare and, where authorised, establish material on behalf of
another actor. Its contribution and authority must remain intelligible."
"Preserve the distinction between recommendation, confirmation and
establishment."

**Candidate**, a reading of the above and not part of it: this sharpens
X-43 and G-K3; provenance says which of the five a statement is.

*Authority.* A proposal carries none. The establishment carries the
decider's. The record states the basis as the decider gave it and does not
verify it.

*Judgement.* The selector's, for what to propose. The holder's, for
whether to adopt it. Resolution returns consequences only: it does not
propose, rank or recommend.

*Before and after.* Before: an offering can be read. After: either
something is in force for the environment, with its decider and basis
recorded and those affected told, or nothing changed.

*Fails or is interrupted when.*

- *The selection cannot be composed* (a required item is missing, or a
  binding exclusion applies to it): the answer says so. Nothing is
  recorded. **Decided** ([the Architect's revised rulings of 12 December 2026](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#4-values-creeds-and-principles), section 4, V-B): "Refusal requires a
  legitimately established binding constraint applicable to the attempted
  composition, not merely an attributed statement." An author's statement
  that two things are incompatible, and an organisation's preference
  against combining them, are reported and refuse nothing.
- *The decider is not established*: nothing is in force. A pending request
  is not an approval.
- *The establishment is interrupted while being recorded*: afterwards
  either the earlier state is in force or the new one is, with its
  reference. There is no third state, and the decider can find out which.
- *Those affected were not told*: the establishment stands. Whoever next
  asks what applies learns of the change from the answer's reference.

*Guarantees asked.* Selecting puts nothing in force (**Decided** as to the
distinction of selection from activation, in the
[direction of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md#offering-selection-and-activation);
that selecting therefore puts nothing in force is this page's reading, a
**Candidate**). What is
in force is attributable to a decider and a stated basis. A change says
what changed.

*May vary.* Whether an interview helps the selector; whether the proposal
is a document or a conversation; how those affected are told.

## K-3. Asking what applies to a piece of work

*Purpose.* Anyone establishes which expectations pertain to a piece of
work, and how strongly, without following a recipe or invoking anything.
Mission participation is not a prerequisite (**Decided**,
[commission](../../context/architect-direction-2026-12-15-operation-open-door.md)
and [reconciliation direction](../../context/architect-direction-2026-12-16-open-door-reconciliation.md)
of Operation Open Door).

*Takes part.* An asker (R8): a coordinator when work is stated, a
performer when an attempt starts, or a person at any time. Resolution.

```mermaid
sequenceDiagram
    autonumber
    actor Q as The asker
    participant R as Resolution
    participant K as Record of what is established
    participant O as The offering

    Note over Q: The asker reads the circumstances and states what it knows of them
    Q->>R: query X-29 with X-73: what applies to this work, in these circumstances, now?
    R->>K: what is in force for this environment, with each item's force
    R->>O: the content at the revisions in force
    alt something pertains
        R-->>Q: X-16: these apply. Each item: source, force, why it pertains, its author's account. A reference.
    else nothing pertains
        R-->>Q: X-16: nothing applies. A reference.
    else binding items cannot both be met, or nothing is established here
        R-->>Q: X-16: not established, and why. X-19: what would settle it, and who may.
    else a source could not be read
        R-->>Q: could not answer, and why. Not "nothing applies".
    end
    Note over Q: The asker keeps the reference, weighs what advises against the circumstances, and decides how to proceed within what binds
```

*What the asker states (X-73).* The environment the work is in, and what
it knows of the forces that bear on the work: the kind of activity
(analysis, implementation, review, drafting, revision); the medium worked
in (a language, a kind of document); the performer's role, and the
reusable profile it acts as; characteristics of the Undertaking, such as
its expected life or a regulatory regime; and a recipe and a step, if one
is being followed. Each but the first is optional, and they combine: a
profile and a step may be stated together, and neither needs the other.
A fuller statement gets a narrower answer; an emptier one gets a wider
answer, and never a wrong one. A preference is not a circumstance and is
never stated as one. "Contextual declarations do not independently
establish, revoke or relax obligations", and a stated role informs the
answer without Charter assigning or verifying it (**Decided**,
reconciliation direction, points 1 and 3).

*The asker may also name material.* It then learns how that material
stands here: applicable, inapplicable or undetermined, available and
suggested, in force elsewhere, in force, available, or not available
([standings](./charter-domain.md#consulting-a-charter-with-or-without-an-undertaking)).
Naming material is consultation of it, not a request to apply it, and
adds nothing to what applies (**Decided**: "Preserve the distinction
between consultation of intellectual material and resolution of
applicable established governance").

*Established and operational information are combined* (**Decided**,
[ruling D2](../../context/architect-rulings-2026-12-12-applicable-environment-semantics.md#d2--environmental-information)). Whoever establishes states what holds for the environment as
a whole. Whoever asks states what holds for this work. The answer uses
both. Four things are told apart (**Decided**, ruling D2 and the
authorisation of the first increment, section 5):

| | What it is | What follows |
|---|---|---|
| **Refinement** | A statement that adds to what was established, or makes it more exact for this work | It is used. It may narrow the answer or widen it |
| **Contradiction** | A statement that cannot be true together with something established | It is surfaced, not silently resolved in either direction. It is not, by itself, anything more than a contradiction |
| **Unauthorised alteration** | A change to an established fact or constraint by someone with no authority to change it | It has no effect |
| **Deliberate circumvention** | Evading an applicable obligation on purpose | It is a matter of conduct, for people to judge on evidence |

"Charter must not infer intent from contradictory information"
(**Decided**, [the authorisation of the first increment](../../context/architect-authorisation-2026-12-12-enlightened-kitty-i1.md), section 5). The first three can be told from the information itself.
The fourth cannot: it is never concluded by the deterministic part, and a
contradiction is never reported as one.

There is no universal rule that what an asker states may only tighten
what applies: "Do not impose a universal rule that requester-supplied
information may only tighten applicability" (**Decided**, ruling D2).
"Providing accurate information about the current environment does not
inherently constitute an attempt to relax governance" (ruling D1). "The concrete mechanism for protecting established information remains
open. Protected and releasable facets are candidate mechanisms, not
approved architectural requirements."

*What each item of the answer carries.* Where it comes from: the material
and its revision. Its force here, and who made it so. Why it pertains: by
which stated circumstance, or because another item requires it or merely
points to it, and whether that relationship is an author's or was added
by whoever composed. Its author's account of where it serves, unjudged.
Where it binds, what it binds: an outcome, or a manner of reaching one
(*Architect-endorsed direction, relayed*).

*Applicability has two sources.* The author's conditions, and the scope
that whoever established the item gave it. Both are explicit, and either
can narrow the answer.

*Five states of an obligation are kept distinct* (**Decided**,
[ruling D1](../../context/architect-rulings-2026-12-12-applicable-environment-semantics.md#d1--conditional-obligations)). "Applicability conditions may define the scope of binding
obligations."

| State | Means | Who establishes it |
|---|---|---|
| **Applicable** | Its conditions are met by what is established and stated. It binds this work | Evaluation |
| **Inapplicable** | An explicit condition is unmet. It is outside its own scope here | Evaluation |
| **Undetermined** | A condition cannot be evaluated from what is known | Evaluation says so; an actor resolves it or refers it |
| **Authorised exception** | It is applicable, and someone with authority over it decided that it need not be met in this case | A decision ([K-4](#k-4-competing-expectations)) |
| **Unauthorised circumvention** | It is applicable and was evaded, with no such decision | People, on evidence. It is never inferred from the information supplied |

"Inapplicability is not an exemption." An inapplicable obligation was
never owed for this work; an exception relaxes one that is. The two are
recorded differently and by different parties.

*What the answer does with each item.* Each item is judged on its own
conditions only. The same three outcomes hold for an item that advises.

- An *applicable* item is in the answer. An item that declares no
  condition is applicable wherever it was adopted.
- An *inapplicable* item is not in the answer. That it was left out, by
  which condition and on which fact, can be learned, so that nothing
  disappears without a trace.
- An item *in force that no stated circumstance reaches*, such as one
  scoped to a recipe step the asker did not state, is not in the answer
  either. *Candidate:* the answer says how much is left out this way, keeping what is
  scoped to other work apart from what nothing reaches, and lists it
  when asked. It does not list it by default (**Decided**, reconciliation
  direction: "Do not automatically return exhaustive inventories of
  excluded material").
- A requirement of an item in the answer that is *not adopted* is named
  with what requires it. It does not apply; adopting it is for whoever
  may establish (**Decided**, same direction: "Identification of relevant
  unadopted requirements").
- An *undetermined* item is in the answer, marked, with the open condition
  and what its author wrote. **Decided**
  ([ruling D3](../../context/architect-rulings-2026-12-12-applicable-environment-semantics.md#d3--undetermined-applicability)):
  "Preserve uncertainty explicitly. Do not silently discard potentially
  applicable obligations when information is insufficient. Equally, do not
  automatically treat undetermined applicability as established
  applicability. Provide sufficient information for actors to resolve
  uncertainty or refer decisions where necessary."

"Binds" here means normative force. It does not mean that an item may
not be deselected, which is a different fact. *Architect-endorsed direction, relayed.*
Force is established by whoever adopts: "An author's strong conviction
does not itself establish governance authority over consumers." A
relationship between items carries no force by itself. How force is
represented is open.

An author's account of enabling and resisting forces is not matched
against the stated facts. It is given to the actor as written.
**Decided** for now (rulings on intellectual representation, D8):
deriving forces, implicit inference and automated judgement of
suitability are deferred, and explicit deterministic relationships "may
be investigated subsequently".

The conditions that are evaluated refer to facets that those who write
the knowledge declare, under a grammar that knows nothing of any domain
(**Decided**, D5). A facet shared between collections means one thing.

A binding item is never left out because its suitability is in doubt:
suitability does not remove an obligation, and the absence of suitability
does not create a prohibition. **Decided** ([direction of 12 December 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md), part 1):
"Suitability does not imply obligation. Unfavourable circumstances do not
automatically imply prohibition." That suitability does not remove an
obligation is this page's reading of it (**Candidate**).

*Adoption and operational applicability are separate* (**Decided**,
[ruling D4](../../context/architect-rulings-2026-12-12-applicable-environment-semantics.md#d4--adoption-and-operational-applicability)). "An adopted artefact may remain part of an established
Charter without pertaining to every activity. Changing activities need
not change the activation." Scenario S-3 below and the
[worked example](./knowledge-establishment-and-guidance.md#example) show
it.

The rulings settle meaning. **Decided**
([applicable-environment semantics](../../context/architect-rulings-2026-12-12-applicable-environment-semantics.md),
closing instruction): "Do not interpret these rulings as approval of a
particular schema, facet grammar, migration mechanism or API change." How
the existing service's behaviour changes, where it admits without a mark an
item whose condition it cannot evaluate, is a matter for the design of the
capability.

*Three answers and one failure.* *These apply*, *nothing applies* and
*not established* are answers. *Could not answer* is a failure and is
never reported as any of them. *Since 21 December 2026* (**Decided**,
[rulings](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 4), a partial resolution is a
meaningful answer that reports what is unresolved
([incomplete resolution](../logical-architecture.md#incomplete-resolution));
G-K4 below is read with it.

*Fails or is interrupted when.*

- *Could not answer.* What the asker then does is not resolution's to say.
  For work on which binding expectations may bear, the cautious reading is
  to treat it as *not established* and refer it. For light work an asker
  may proceed on the last answer it holds, naming its revision. Which
  reading holds is governance for the environment. *Since 21 December 2026*
  (**Decided**, [Keystone D7](../../context/architect-handover-2026-12-21-keystone-consolidated.md#d7--provider-discovery-and-unavailable-governance)):
  an unavailable provider is reported and never treated as absent, an
  operation that requires the unavailable input is refused, and unrelated
  and recovery operations stay usable. "A recorded executable definition may
  permit progression without a fresh Charter call if no applicable obligation
  requires one." Whether an answer already held can
  meet the need is not ruled
  ([authority and local copies](./charter-domain.md#authority-and-local-copies)).
- *The asker is interrupted after asking.* Nothing is owed. Asking changed
  nothing.
- *An attempt is taken over.* The successor asks again: a new attempt and a
  new answer. The earlier attempt keeps the reference it had.
- *The answer is a copy.* It names the revision it was copied from and
  claims no currency.

*Guarantee asked.* The
[applicable expectations](./guarantees.md#applicable-expectations)
guarantee, with two clauses added: an item that is in the answer only
because another points to it says so and is never presented as selected;
and a requirement that is not met is said, not passed over.

*May vary.* Depth; whether text travels with the answer; caching; how the
reference is computed; whether the asker is a person reading a page.

## K-4. Competing expectations

*Purpose.* Where two expectations that bind cannot both be met, the
conflict reaches someone who may judge it. It is not settled by the
performer, by a tool or by reading order (**Candidate**). **Decided**
([disposition of 11 December 2026](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
section 3.2): "Surface unresolved conflicts for appropriate judgement."

```mermaid
sequenceDiagram
    autonumber
    actor P as Performer
    participant R as Resolution
    actor C as Whoever coordinates
    participant G as Establishing who may decide
    actor H as Whoever made an item binding
    participant K as Record of what is established

    P->>R: query X-29 with X-73: what applies?
    R-->>P: not established: items A and B bind and cannot both be met
    P->>C: fact: I cannot establish what applies to this work, and here is why
    C->>G: query: who may relax A, and who may relax B?
    alt a holder is established
        G-->>C: a holder, with scope
        C->>H: command: request for a decision, with both items and what waits
        alt the holder decides
            H->>K: command X-30 with X-74: an exception for this case, or a change
            K-)C: fact X-18 with X-77
            C->>P: what may continue
            P->>R: query X-29, again
        else no answer
            Note over C,H: Silence establishes nothing. The work stays as it was.
        end
    else no one is established
        G-->>C: not established
        Note over C: The accountable party for the Undertaking holds the open question
    end
```

*Meaning.* An exception is a decision by someone with authority over the
expectation, for a stated case, with a reason. **Decided** (rulings on
intellectual representation, D10): what an author declares as allowances
and what a governing authority may grant are distinct. An author who
declared none, or said nothing, has not thereby barred an authority from
authorising an exception. "Unspecified", "explicitly none" and
"specified" are three different things an author may have said. It is recorded with what is
established, because it changes what applies to that case. A preference
never produces this collaboration: a binding item holds over a preference
whoever holds the preference.

*What is deterministic.* Finding that two established binding items
cannot both be met, where that is stated or follows from stated
exclusions. Nothing else.

*What may continue meanwhile* is coordination's decision. Work that
neither item touches is not held.

*Fails or is interrupted when.* The referral is not answered: authority
stays where it was. The coordinator goes away: the open question is an
outstanding obligation and passes with the role
([information ownership](./information-ownership.md#who-is-the-authority-for-what)).

*Guarantee asked.* No performer is left bound by two expectations it
cannot both meet without the conflict having been stated to someone who
may judge it.

*Limit.* It rests on the one scenario behind the
[rules of combination](./contextual-governance.md#rules-of-combination).

## K-5. What applies changes while work is under way

*Purpose.* Work continues under what applies now, and what applied earlier
can still be told apart from it.

```mermaid
sequenceDiagram
    autonumber
    actor Au as Author and publisher
    participant O as The offering
    participant K as Record of what is established
    actor A as Whoever may establish
    actor C as Whoever coordinates
    actor P as Performer

    Au->>O: fact X-31: a new revision is offered, with what changed
    O->>K: fact X-31: the revision, with what changed
    K-)A: notification X-40: a revision exists of something you established
    alt uptake was decided in advance as "at once" (the default)
        K-)C: fact X-18 with X-77: in force now, what changed, under whose standing decision
    else the holder decides for this revision
        A->>K: command X-78: at once, at a stated boundary, or held
        K-)C: fact X-18 with X-77, when it takes effect
    else a hold cannot be kept
        K-)A: notification X-79: the held revision is no longer available
        Note over K,A: Nothing is taken up in its place until someone decides
    end
    Note over C: The coordinator judges what this means for work in flight
    C->>P: what continues, what is reassessed
    Note over P: At the next attempt the performer asks again (K-3)
```

*Order.* The record of what is established learns of a revision (X-31)
before it says anything: it sends the notice X-40 and the fact X-18, and
the offering sends neither.

*Meaning.* **Decided**
([interview of 1 December 2026](../../context/architect-interview-2026-12-01.md), question 5:
"Intended: governance is live"; [direction of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md), work package D:
"Do not assume universal revision pinning or universal immediate
adoption."). Read here as: taking a
revision up at once is a standing decision that an authority holder may
make in advance, and it is the default. Holding is also a decision.
Neither happens by nobody deciding.

*Judgement.* Whether a new revision still suits is the holder's to judge;
the notice says that a revision exists and what changed, and says nothing
about suitability. What a change means for work in flight is the
coordinator's.

*A change has a scope.* Work the change does not touch is not reassessed.
Evidence gathered earlier remains evidence of what it showed.

*Four things about a revision* (**Decided**, [the Architect's revised rulings of 12 December 2026](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md), N3).
"Distinguish availability of offering revisions, authorised adoption of
revisions, operational use of established governance and preservation of
historical evidence. Deployment-level availability control and
consumer-level revision adoption are complementary responsibilities."
X-31 concerns the first, X-78 the second, K-3 the third and K-6 the
fourth.
*Direction, as relayed* (the delegate's fuller afternoon response; see
[Sources](#sources)): "Publication of a third edition does not by itself
mean an organisation adopted it in place of its second edition.
Explicitly established live-update policies may legitimately choose that
behaviour; the architecture must not silently equate publication with
adoption in every case."

*Since 21 December 2026* (**Decided**, [consolidated handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md),
Keystone ruling Q4, confirmed first-hand). "Publication or availability
of a new version does not itself constitute adoption. For most end users
automatic adoption is appropriate; approval on every update is
unwarranted. The consumer controls its preference": follow the latest, a
permitted range, or an explicit pin. "An authorised automatic policy is
still a selection policy, not implicit authority conferred by the
upstream author." So a standing preference to follow the latest is an
authorised selection policy, and no approval rite and no version manager
follow (**Decided**, Q4). *This page's reading (Candidate):* such a
preference is the uptake decision X-78 records, and taking a revision up
under it is not a silent switch in the sense of G-K8, provided the
notice X-40 says that it happened and what changed. Q4 leaves that
open: "Exact placement, refresh timing, and how the update is
communicated remain design questions". Ruling Q8 adds a second
addressee: the author of material that overrides or enhances the revised
material, which names the version it was authored against, is told of
the upstream revision; the revision "may or may not invalidate the
downstream relationship"
([composing packs](./knowledge-establishment-and-guidance.md#composing-packs)).
Who sends that notice, and how, is Charter's to decide; Wayfinder
records only the guarantee that it is given (**Decided**,
[the Architect's answer 8 of 21 December 2026](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#8-notice-of-an-upstream-revision-is-charters-to-decide)).

*Recipes.* Work in flight ordinarily keeps the executable definition
recorded when it was established; only an authorised decision moves it
(**Decided**,
[rulings of 21 December 2026](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md#2-in-flight-executable-definitions),
section 2). That a recipe is such a definition is Wayfinder's reading. Who
may authorise the move is open
([whether work in flight keeps its definition](../../plans/open-decisions.md#whether-work-in-flight-keeps-its-definition)).

*Fails or is interrupted when.* Nobody was told: the next answer carries a
new reference, and a consumer that compares references notices. The change
arrives mid-attempt: the attempt keeps the reference it started with.

*Guarantee asked.* Nothing is silently switched and nothing is silently
held. A hold that cannot be kept is reported to the holder (X-79). A
broken hold leaves the environment on its prior revision, or with nothing
in force, until X-78 is decided again.

## K-6. Reading an old decision

*Purpose.* Someone looking at earlier work, a decision or a piece of
assurance evidence can tell what applied when it was done.

```mermaid
sequenceDiagram
    autonumber
    actor Rd as A later reader
    participant W as Record of the work
    participant K as Record of what is established
    participant O as The offering, at earlier revisions

    Rd->>W: query: what was done, and under what?
    W-->>Rd: the attempt, its outcome, the circumstances as stated then, and the reference it kept
    Rd->>K: query X-76: what did this reference name?
    alt still retrievable
        K->>O: the content at those revisions
        K-->>Rd: what was in force then, each item with its force then
    else partly retrievable
        K-->>Rd: what is still known, and what is no longer retrievable, with the reason
    else not retrievable
        K-->>Rd: no longer retrievable. The reference still shows that something was named.
    end
    Note over Rd: Whether the old evidence assures anything now is a separate judgement
```

*Meaning.* Four things stay distinct (**Decided**, [direction of 1 December 2026](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md#3-live-governance-and-historical-reproducibility),
section 3): what applies now, what applied then, the evidence of what was
done, and the recipe the work followed. The direction's fourth is "The
definition of the Mission being undertaken"; reading it as the recipe is
this page's (**Candidate**).

*Proportion.* What applied "stays knowable in proportion". A correction of
six misprints needs a reference and no more. A regulated release may need
the content kept. How long and by whom is governance for the environment.
**No mechanism is chosen** (**Decided**, same direction: "Do not
prematurely select mechanisms for historical reconstruction."). The collaboration asks one thing of any mechanism: an honest
answer to X-76, including "no longer retrievable".

*Fails when.* A reference is presented as reproducibility while what it
names is gone. The breach is the silence, not the loss.

## K-7. A coordinator and a performer using what applies

*Purpose.* Those who coordinate and perform work, under any arrangement,
use applicable governance without reproducing it.

```mermaid
sequenceDiagram
    autonumber
    actor C as Whoever coordinates
    participant R as Resolution
    participant D as Delivering guidance to the performer
    actor P as Performer
    participant W as Record of the work

    C->>R: query X-29 with X-73, when the work is stated
    R-->>C: the answer and its reference
    C->>W: the Work Package, with the reference
    C->>P: command: request to perform
    P->>R: query X-29 with X-73, when the attempt starts
    R-->>D: the answer
    D-->>P: the answer in this performer's form, complete, or saying what was left out
    P->>W: the attempt, with its reference
    Note over P: The performer weighs what advises against the circumstances, and decides how to proceed within what binds
    P->>C: report, with any deviation stated honestly
    C->>W: what follows, and any acceptance names the reference it was judged under
```

*What a coordinator or performer supplies.* Its reading of the
circumstances (X-73). Its own record of the reference. Its judgement.

*What it relies on.* The answer, with source and force. The change facts.
Recipes, with the force governance gave them.

*What it does not do.* It does not resolve; a copy it holds names its
revision. It does not turn applicability into compliance. It does not ask
that the answer be shaped around its own lifecycle, state names, storage
or start-up. It does not treat "could not ask" as "nothing applies". It
need not own or publish what it consumes. **Decided** ([direction of 12 December 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md), part 3): "Do not assume that the tool consuming an intellectual artefact must own or publish that artefact."

*With no coordinator.* The lower half of the diagram stands alone: a
performer asks and is answered with nobody coordinating, and what
pertains may also be waiting in its harness in the harness's own form
(X-82), placed there earlier. That form names the answer it was derived
from, so the performer can tell a stale copy and ask again
(**Candidate**; [harness adaptation](../logical-architecture.md#harness-adaptation)).
It may hold the whole answer, a selection, a summary or only a reference
to it; it does not silently omit a consequential obligation, and a
reference that cannot be followed is reported as such, not as "nothing
applies" (**Decided**, [disposition of 16 December 2026](../../context/architect-disposition-2026-12-16-native-kitty.md), D4).

*What resolution does not do.* It does not know the coordinator's
arrangement. It does not read the environment, judge suitability, progress
work, block it or record it. It does not need the coordinator to exist.

*Guarantee asked.* For each kind of governance information a consumer
keeps, it can be told which representation is authoritative
([INV-03](../invariants.md)), and it is never the consumer's copy.

## Guarantees, gathered

**Candidate**, each from a collaboration above, G-K1 to G-K15. Ids are stable and not in sequence.

*Since 21 December 2026.* G-K15 is read with the pack-composition
rulings (**Decided**, [consolidated handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md), Keystone rulings Q3 and Q8;
[answer 1](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#1-a-bare-same-id-redefinition-is-not-an-override)):
an author's protection (open, extendable, locked) binds inside the
dependency closure an adopter took up, so adopting the closure is what
establishes it. A structurally invalid composition is refused; a bare
same-id redefinition that is not an explicit override "is refused or
surfaced, not silently winning" (answer 1); and where an author's
changed intent is unclear, that is surfaced, not invented away
([composing packs](./knowledge-establishment-and-guidance.md#composing-packs)).
G-K14 is read with Keystone D5: several relationships may hold between
the same two pieces of material, and none of them confers authority.

| | Guarantee | From | Provided by |
|---|---|---|---|
| G-K1 | The material is intelligible on its own, and tells "not said" apart from "does not matter". | K-1 | Authors and publishers |
| G-K2 | Selecting puts nothing in force. (**Decided** as to the distinction of selection from activation: [direction of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md#offering-selection-and-activation); the consequence stated here is a **Candidate**) | K-2 | The keeper of what is established |
| G-K3 | What is in force has one authority, an attributable decider and a stated basis. A change to it can be reviewed and attributed, and a proposal, what is established and the historical record are told apart (**Decided** as to that: the revised afternoon rulings, N1; the realisation is not fixed). | K-2 | The keeper; the decider for the basis |
| G-K15 | A composition is refused only by a binding constraint that was legitimately established and applies to it. (**Decided**: [the revised rulings](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#4-values-creeds-and-principles), V-B) | K-2 | Resolution |
| G-K4 | An answer says, for each item, its source, its force here and why it pertains, and gives its author's account unjudged. It is one of three answers, never a disguised failure. | K-3 | Resolution |
| G-K5 | Suitability never removes a binding item and never adds force. An obligation is applicable, inapplicable or undetermined by its own conditions; what is undetermined is neither dropped nor treated as applicable; inapplicability is not an exemption. (**Decided** as to: suitability does not imply obligation ([direction of 12 December 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md)); the five states ([D1](../../context/architect-rulings-2026-12-12-applicable-environment-semantics.md#d1--conditional-obligations)); undetermined is neither dropped nor assumed ([D3](../../context/architect-rulings-2026-12-12-applicable-environment-semantics.md#d3--undetermined-applicability)). The rest is **Candidate**.) | K-3 | Resolution |
| G-K14 | A relationship confers no authority. Adopting a principle does not adopt every derived practice, and adopting a practice does not prescribe every associated procedure. An author's relationships and a composer's are told apart. (*Architect-endorsed direction, relayed*) | K-2, K-3 | Resolution; whoever composes |
| G-K13 | An asker's accurate statement about the environment is used, whichever way it moves the answer. A contradiction of what was established is surfaced, and an unauthorised alteration has no effect. Intent is never inferred from contradictory information. (**Decided** as to the distinctions; the mechanism is open) | K-3 | Resolution; whoever establishes |
| G-K6 | A pointer from another item is never presented as a selection, and an unmet requirement is never silent. | K-3 | Resolution |
| G-K7 | A binding conflict reaches someone who may judge it. (**Decided** as to surfacing: "Surface unresolved conflicts for appropriate judgement.", [disposition of 11 December 2026](../../context/architect-disposition-2026-12-11-hidden-treasure.md), section 3.2; the rest is **Candidate**) | K-4 | Resolution surfaces; coordination refers |
| G-K8 | Nothing is silently switched and nothing is silently held. | K-5 | The keeper of what is established |
| G-K9 | A change says what changed and whose decision it was. | K-2, K-5 | The keeper of what is established |
| G-K10 | A reference either resolves or says honestly that it no longer does. | K-6 | The keepers of content and of what is established |
| G-K11 | A consumer's copy never competes. (**Decided**: "It does not constitute a competing source of authority.", [direction of 1 December 2026](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md), section 2) | K-7 | Each consumer |
| G-K12 | Charter, as a deterministic service, does not interpret environmental forces, determine suitability or exercise judgement. (**Decided**: [direction of 12 December 2026, part 2](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md#part-2--final-operator-clarification--research-transfer-and-architectural-boundary): "Charter shall remain a purely deterministic service. It shall not contain an AI or reasoning component responsible for interpreting environmental forces, determining practical suitability or exercising judgement.") **Candidate:** nothing carried by a machine here ranks approaches by merit. | All | Whoever realises resolution |

## Applicability and resolution scenarios

Seven short cases. Each says what an actor states, what is evaluated
deterministically, what an actor judges, and what binds. They are
illustrations at the level of meaning; how an applicable environment is
represented is being designed separately. None has been run.

| | Case | The actor states | Evaluated | The actor judges | What binds |
|---|---|---|---|---|---|
| S-1 | **A practice against over-building**, in a two-week trial and in a system meant to last ten years | The expected life of the result | The practice pertains to both: it concerns building | How much finish this work deserves. The practice says what it is for and which forces weigh against it; a long life is one | Only what was established as binding. The practice advises in both |
| S-2 | **Experiments that are allowed to fail**, where a regulator constrains the work | That the work is regulated, and how | The practice pertains. A regulatory obligation is also in force and binds | Whether an experiment can be made safe enough here. An unfavourable circumstance is not a prohibition | The regulatory obligation. If the two cannot both be met in a case, that is K-4 |
| S-3 | **Language-specific guidance**, while old COBOL is read and new Java is written | The activity and the language in hand | COBOL guidance pertains to the reading, Java guidance to the writing, by explicit condition | Nothing about applicability. Which of the pertinent advice to follow | As established. What is in force did not change between the two activities; the circumstances did. Adoption and operational applicability are separate (**Decided**) |
| S-4 | **Editorial guidance**, while a chapter is drafted and then revised | Drafting, or revising | Guidance for each activity pertains to it | Whether a house preference, such as short chapters, serves this chapter | The house rules that were made binding, such as the libel policy |
| S-5 | **An obligation that holds despite a preference** | The preference, as part of what is asked for | The obligation is applicable and binds; the preference is recorded as a preference and is not a fact about the environment | How to meet the obligation well | The obligation. A request cannot waive a binding constraint by asking for something else ([contextual governance](./contextual-governance.md#contexts-that-govern-work)). Only whoever made it binding relaxes it |
| S-6 | **A practice whose applicability cannot be told** from what was stated | What it knows, which is not enough | Undetermined: a declared condition refers to something not stated | Whether it pertains, and whether it suits, with the author's account in hand | If it was established as binding it is carried as undetermined: not dropped, and not treated as applicable. The actor resolves it or refers it (**Decided**) |

| S-7 | **One philosophy, different practices**: writing tests first for the Java listing, and not for the chapter's prose, under one adoption | The activity | The practice of writing a test first pertains to implementing new behaviour and not to drafting prose. A principle shared by both, such as stating expectations early, pertains to both | How the principle is honoured in prose: by editorial criteria, not by a test | What was established as binding, and whether it binds an outcome ("show the behaviour is correct") or a manner ("write the failing test first") |

S-7 follows the design transfer's reference case
(*Architect-endorsed direction, relayed*).

The mixed-domain case named in the direction of 12 December 2026, a book
on moving a bank's systems from COBOL to Java, combines S-3, S-4 and S-5.
It is walked through on
[knowledge, establishment and guidance](./knowledge-establishment-and-guidance.md#example).

## Open

- Whether these are the intended contracts, and how the existing technical
  contract stands against them
  ([worklist](../../plans/open-decisions.md#charter-matters-left-open-on-12-december-2026)).
- Whether the question may require a recipe as its address. This page
  assumes not: a recipe and a step are one stated circumstance among
  others.
- How normative character is represented. The direction is endorsed:
  force is established by whoever adopts, and X-74 is where they state
  it. The representation, and outcome against procedural obligations in
  particular, are open.
- Who may add relationships (X-80), with what scope, how they are kept, and what
  they do to resolution. For relationships between packs, that last point is
  decided
  ([composing packs](./knowledge-establishment-and-guidance.md#composing-packs)).
- The grammar of conditions, the identity of a facet, and how
  considerations are carried: candidate mechanisms. The direction is
  decided; none of these is.
- How established information is protected from unauthorised alteration.
  The distinctions are decided; the mechanism is not.
- How expectations from outside an offering enter the answer
  ([how expectations combine](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine)).
- Values and creeds in K-2. A declaration is the existing Candidate
  exchange X-45, by whoever holds the values, with its scope and
  provenance; what may be calculated from declarations rides on X-37. The
  semantics are on
  [knowledge, establishment and guidance](./knowledge-establishment-and-guidance.md#values-creeds-and-what-may-be-calculated),
  as interim results of another strand.

## Sources

- [Direction of 14 December 2026](../../context/architect-direction-2026-12-14-cartographers-compass.md),
  section 5 and diagram C of section 14: the establishment interview and
  its participants.
- [Direction of 12 December 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md):
  the deterministic boundary and the distinctions each contract keeps.
- [Collaboration catalogue](./collaboration-catalogue.md),
  [Charter domain](./charter-domain.md),
  [contextual governance](./contextual-governance.md) and
  [guarantees](./guarantees.md): the contracts and Decided statements
  elaborated here.
- [The commission of 12 December 2026 for extending the reference](../../context/architect-direction-2026-12-12-operation-enlightened-kitty.md)
  (Operation Enlightened Kitty):
  [strand E5](../../context/architect-direction-2026-12-12-operation-enlightened-kitty.md#7-e5--wayfinder-architectural-evolution)
  for the artefacts, and
  [strand E1's](../../context/architect-direction-2026-12-12-operation-enlightened-kitty.md#3-e1--applicable-environments-and-intellectual-representation)
  scenario list, from which S-1 to S-6 are taken. S-7 comes from the design transfer.
- The worked examples under K-1: `open-kitty/open-packs`,
  branch `claude/e3-intellectual-recovery` at `470b825`,
  `docs/research/e3/drafts/` (`avoid-gold-plating.md`,
  `safe-to-fail-experiment.md`, `directive-050-credential-handling.md`).
  Drafts by strand E3 of the same commission; the second was read here,
  the others are cited as that strand described them. Evidence, not
  adopted content.
- [The Architect's authorisation of 12 December 2026 to construct the
  first applicable-environment increment](../../context/architect-authorisation-2026-12-12-enlightened-kitty-i1.md), sections 2, 4 and 5.
- The fuller afternoon response of 12 December 2026 by the Architect's
  delegate, "Architectural response — Afternoon decision sheet and E7
  journey analysis", for the statements marked *direction, as relayed*
  with it. Its own status: "Consolidated proposed rulings for the
  Architect to relay". The Architect's rulings are the record above;
  this fuller text is the delegate's and is not a ruling. Recorded
  verbatim by the dispatching session on its working branch (wayfinder
  `claude/confident-sagan-5q30br` at `fc97a0b`,
  `dispatch/2026-12-12-[designation]-architectural-response-afternoon-full.md`) and
  read there; the rulings themselves were recorded on the same branch
  at `1cec262`.
- [The Architect's clarification of 12 December 2026, "Architectural
  clarification — AI-assisted establishment, values and Creeds"](../../context/architect-clarification-2026-12-12-ai-assisted-establishment.md), for the
  statements marked with it. Headed "From: Architect, with" the
  Architect's delegate, addressed to the dispatching session and two
  design strands, and given by the Architect directly in the conversation
  of the session that prepared this page. Its own limit: it "establishes
  the responsibility boundary and intended capabilities. It does not
  prematurely ratify unexamined technical representations or calculation
  policies." The linked page is its source record.
- [The Architect's revised rulings of 12 December 2026 on the afternoon
  decision sheet and the journey analysis](../../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md),
  for the statements marked with them. They supersede the
  [earlier afternoon decision sheet](../../context/architect-rulings-2026-12-12-afternoon-decision-sheet.md)
  where the two differ, "notably A1, N1–N3"; the earlier record is cited
  here only as history.
- [The Architect's rulings of 12 December 2026 on the afternoon decision
  sheet](../../context/architect-rulings-2026-12-12-afternoon-decision-sheet.md), for the statements marked with them: section A
  (A1, A2), section B (B1, B3), section C (V-B, V-D), section E (E-D4,
  N1, N2) and the general direction. Prepared by the Architect's delegate
  as proposed rulings and given by the Architect.
- [The design transfer of 12 December 2026 by the Architect's delegate](../../context/design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md),
  "Charter: knowledge, composition and delegated judgement", for
  everything marked *Architect-endorsed direction, relayed* or
  *direction, as relayed*. Its own status: "Architect-endorsed conceptual
  direction and design investigation input. Not an implementation
  specification". Its
  [provenance section](../../context/design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md#11-provenance-and-status)
  names what the Architect endorsed: the distinction of philosophy,
  practice and procedure, the guidance on avoiding and adapting, the
  normative distinctions, open composition, Principle as a concept and
  the definition of Paradigm. The wording, diagrams and examples are the
  delegate's.
- Two debriefs of 12 December 2026 by the Architect's delegate, conveying
  the Architect's clarification of that day, for everything marked
  *direction, as relayed*:
  ["Capability before integration"](../../context/design-debrief-2026-12-12-capability-before-integration.md) and
  ["Recover the purpose"](../../context/operational-debrief-2026-12-12-recover-the-purpose.md). They are the delegate's
  wording; the Architect's own words are not in them.
- [The Architect's rulings of 12 December 2026 on intellectual
  representation](../../context/architect-rulings-2026-12-12-intellectual-representation.md), D5 to D10, for the statements marked with them.
- [The Architect's rulings of 12 December 2026 on applicable-environment
  semantics](../../context/architect-rulings-2026-12-12-applicable-environment-semantics.md), D1 to D4, for every statement marked with a ruling
  above.
- What an asker states, and the judging of each item on its own
  conditions: the design of applicable environments by strand E1 of the
  same commission (`open-kitty/spec-kitty-charter`, branch
  `claude/e1-applicable-environments` at `4072725`, not read here). It
  takes an item's force as an input and leaves its source open.
- The design preparation these contracts come from, kept as research:
  [Wayfarer](https://github.com/open-kitty/wayfinder/blob/e16f726/docs/research/wayfarer-charter-open-packs/README.md) (evidence on a working branch, at `e16f726`),
  page 5 with the corrections of section F.2.4. That branch is not merged.
  The earlier identifiers W-1 to W-7 there are X-73 to X-79 here, except
  that W-3, the candidate preview, is X-37 (X-75 is withdrawn in its
  favour). X-80 has no earlier identifier: it comes from the design
  transfer.
