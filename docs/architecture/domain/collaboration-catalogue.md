---
title: Collaboration view and catalogue
description: Who collaborates with whom in coordinated work, the kinds of exchange, what a semantic contract states, and ten principal interactions with their contracts and exchanges.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Architecture
kind: Reference
tags: [domain-architecture, collaboration, contracts, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Each interaction opens with its contract. Rows are candidates; challenge first those whose kind or producer is hedged.
  - profile: software-engineer
    guidance_text: These are meanings, not messages. No row is an event name, a schema or an interface, and none requires an asynchronous event.
  - profile: kitty-maintainer
    guidance_text: Look up what your concern is thought to ask, tell and answer, and say where the catalogue is wrong.
related:
  - architecture/domain
  - architecture/domain/capabilities-and-realisations
  - architecture/domain/scenarios
  - architecture/domain/guarantees
  - architecture/domain/information-ownership
  - architecture/arrangement-statements
  - architecture/domain/organisational-domain
  - context/glossary
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: Decision 2 separates semantic collaboration contracts from technical interface and transport contracts.
  - ref: context/architect-answers-2026-12-12-first-assembly
    note: The direction on silence, takeover and exclusivity and on reporting what a reconciliation replaced, marked Decided in interactions 4, 5 and 10.
  - ref: context/architect-direction-2026-12-18-event-horizon-reconciliation
    note: Record consistency apart from legality, and interfaces that read the record and Charter directly; interaction 7 and X-04.
sidebar:
  order: 10
---

# Collaboration view and catalogue

Who asks or tells whom, and what it means. The view gives the participants,
the kinds of exchange and what a semantic contract states. The catalogue
then gives ten principal interactions, each with its contract and its
exchanges.

*View: domain decomposition.*

## Participants

A participant is a part played in an exchange. One person may play several:
in a Governed Operation the operator is often requester, coordinator and
the one who accepts the result.

| Participant | Who that is | Not to be read as |
|---|---|---|
| Requester | Whoever asks for the work and establishes the Undertaking. | Always the authority holder. A requester may ask for work whose decisions are reserved to someone else. |
| Strategic coordination | Whoever keeps Goals and Objectives and decides what to pursue. | A portfolio system. No dedicated system need take part. |
| Operational coordination | Whoever keeps the Undertaking coherent: the operator, or a coordinating actor with delegated authority. | A coordinating service. |
| Organisational domain; authority holder | Two parts kept apart. The organisational domain says who may decide. The authority holder decides. | One participant. Saying who decides is not deciding. |
| Charter domain | The source of ways of working, and of the kind of authority a decision requires. One source of governance among several. | Who holds the authority, or whether work complied. |
| Performer | A participant, human or agent, performing a Work Package in an Execution attempt. | A session, a profile or a tool. |
| Work context | Whoever holds what work needs and what it produces. | A store. A shelf, a shared folder or a custodian may play the part. |
| Custodian; keeper of the history; whoever realises a guard | Parts named in some rows for whoever holds a contribution in custody (work context), whoever keeps a record of what happened, and whoever enforces a guard. | New domains or components. One participant may play several of these parts. |
| Operational awareness | Whoever makes what happened intelligible to people. | An authority over where work stands. |
| Outside | The organisation itself, offering authors, external checks, the world the results act on. | Part of any domain. |

A participant is not a
[logical responsibility](../logical-architecture.md#the-responsibilities).
Where it matters which responsibility answers, a contract names it. Who
keeps the records in the Coordination destination has two **Candidate**
readings
([who keeps coordination records](./information-ownership.md#who-keeps-coordination-records)).

## Kinds of exchange

Every exchange is one of four kinds.

| Kind | What it is | What it is not |
|---|---|---|
| **Command** | One of three things, and the row says which: a *request to perform work*, a *request for a decision*, or an *authorised decision*. | A request is not yet work done, and it decides nothing. A decision is not a recommendation. |
| **Query** | A request for information, and the answer given. Asking changes nothing. | The answer is not an instruction, a decision or a finding that work complies. |
| **Fact** | A statement that something has occurred. | It carries no instruction and no authority. |
| **Notification** | Something told to someone who may need to know. | It confers no decision authority, and it obliges no response. |

Four points apply to every row.

- **Not every collaboration needs an asynchronous event.** An exchange may
  be a question asked and answered, a document read, a conversation or a
  message. Event-mediated interaction is a candidate mechanism (**Decided**),
  not a property of collaboration.
- **Authority travels with decisions, not with messages.** Only an
  authorised decision carries authority, and it carries that of the person
  who made it. Relaying a decision does not make it the relayer's. Several
  decisions below originate with people who hold authority and with no
  domain at all.
- **A request for attention is not a request for a decision.** The first
  asks someone to look. The second asks someone entitled to decide. They are
  different exchanges and are not merged.
- **An observation is not an obligation.** A fact says what was seen. An
  obligation rests on binding governance and authority. An obligation to
  consider information does not imply an obligation to follow its
  recommendation. Facts, observations, evidence and signals are not
  interchangeable for modelling convenience; the four forms of influence are
  on [contextual governance](./contextual-governance.md#kinds-of-influence).

## What a contract states

Authority over a meaning or a contract follows domain responsibility, not
repository boundaries or ownership of an implementation (**Decided**). The
six things kept apart are set out under
[authority over meanings and contracts](../logical-architecture.md#authority-over-meanings-and-contracts).
This page states semantic collaboration contracts: for one interaction, its
**purpose**, who is **responsible**, what the exchange **means**, the
**authority** it carries, and the **expected outcome**, including how it
may fail. Seven interactions also state what holds **before and after**, and
what a technical contract **may vary** without changing the meaning. The
page states no technical interface or transport contract: a
component owns its technical contract, and a domain responsibility owns
the semantic meaning that the contract expresses (**Decided**,
[disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 3).

Three consequences.

- **A row names a semantic producer:** the concern in which the thing comes
  to be true. It says nothing about which component stores or sends it.
  Owning an envelope or a delivery mechanism does not establish ownership of
  the meaning conveyed
  ([authority over recorded meanings](./decisions-and-operational-history.md#authority-over-recorded-meanings)).
- **Delivery, duplication, ordering and durability are not promised here.**
  They belong to a technical contract and are
  [left to solution design](../../plans/open-decisions.md#left-to-solution-design).
  Telling someone what happened does not establish that it is kept, and
  keeping it does not establish that the present state can be rebuilt from
  it.
- **Nothing here binds an implementation to an interface.** Which
  repository, package or service answers for each contract is a
  solution-design decision.

## Principal interactions

Each interaction opens with its semantic contract and then lists its
exchanges. `X-nn` is a row label for pointing at an exchange; rows are
grouped by interaction, not ordered by number. It is not an
event name, a command name or a schema. A row is **Candidate** unless it is
marked **Decided**. "From → to" names semantic producer and interested
parties. The marks in interactions 4, 5 and 10 on silence, takeover,
exclusivity and reconciliation follow the
[Architect's answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md).
Most of the exchanges are shown in sequence in the
[worked collaborations](./information-ownership.md#worked-collaborations).

### 1. Establishing an Undertaking

- **Purpose.** Turns work that was only considered into a pursuit that
  exists and can be referred to.
- **Responsible.** Whoever is authorised establishes it. Operational
  coordination then carries it, under whatever
  [arrangement](./undertakings-and-coordination.md#coordination-arrangements)
  suits.
- **Meaning.** An Objective is now pursued within an established scope. It
  does not mean that work has started, that anyone is allocated, or which
  arrangement will be used. Establishing and commencing need not coincide.
- **Authority.** The decision of whoever may establish. An Objective set by
  someone without the authority is a suggestion.
- **Outcome and failure.** An identifiable Undertaking, independent of its
  arrangement (**Decided**). Work considered and not taken up is not an
  Undertaking ended. When what is sought changes, authorised actors decide
  whether to amend the Undertaking or establish another. Who answers for an
  Undertaking by default has a Candidate answer
  [on the worklist](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result).

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-01 | Objective established or revised | Strategic coordination → operational coordination; operational awareness | Command: authorised decision | What is sought has been set or changed. Undertakings pursuing it may no longer serve it. |
| X-02 | Undertaking established | Requester or another authorised actor → operational coordination | Command: authorised decision | A pursuit of an Objective now exists. It does not say how it will be coordinated (**Decided**). |
| X-03 | Priority change | Strategic coordination → operational coordination; operational awareness | Command: authorised decision | The relative importance of undertakings changed. What it obliges for work under way is not stated. |

### 2. Asking what applies

- **Purpose.** Lets anyone find out which expectations bear on a piece of
  work, in its context, without needing a particular tool; and lets whoever
  chooses ways of working see what bears on the choice.
- **Responsible.** Charter answers for ways of working. Whoever adopted any
  other expectation answers for its force
  ([establishing what applies](./contextual-governance.md#establishing-what-applies)).
  The asker keeps responsibility for what they then do.
- **Meaning.** The answer states applicability and force: what applies here,
  how strongly, and what kind of authority a decision requires. It is not a
  finding of compliance and not a decision. Advice never obliges.
- **Authority.** The answer carries the authority of the governance in
  force and no more. Advice on selection carries none: neither a score nor
  an interview answer puts anything in force.
- **Outcome and failure.** The asker knows what applies, or is told that it
  could not be resolved and why. "Not established" is a legitimate answer.
  A conflict that cannot be resolved is surfaced for judgement
  (**Decided**). How several contexts combine has a Candidate answer
  [on the worklist](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine).
- **Before and after.** **Candidate.** The contexts are identifiable.
  Afterwards the answer is *these apply*, *nothing applies* or *not
  established*, with a reference that names the revision of the governing
  content. It is complete for this performer, or says what was left out.
  "Could not ask" is never "nothing applies".
- **May vary.** Depth, form, caching, and how the reference is computed.

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-29 | Contextual guidance request | Any participant → Charter domain | Query | "What applies to this work, here, now?" |
| X-16 | Applicable guidance | Charter domain → whoever asked | Query: the answer | What applies, with its source and its force. |
| X-19 | Resolution diagnostics | Charter domain → whoever asked; offering authors | Notification | Why guidance resolved as it did, or could not be resolved. |
| X-73 | Statement of circumstances | The asker → Charter domain | Part of the query X-29 | **Candidate.** What the asker knows of the work and of the environmental forces that bear on it. The asker's reading; what is unknown stays unknown. |
| X-75 | Withdrawn | — | — | **Candidate, withdrawn.** The same exchange as X-37 (restated), on the [Charter domain](./charter-domain.md#charter-composition-exchanges). The id stays so that references remain stable. |
| X-76 | Reference resolution | Anyone holding a reference → the keepers of content and of what is in force | Query | **Candidate.** "What did this reference name?" The content, or *no longer retrievable* with the reason. |
| X-81 | Statement of what a harness can take | A performer, or whoever provisions its harness → whoever delivers guidance | Part of a request for delivery | **Candidate.** Which native forms this harness has (commands, skills, instruction or rule files, named agents, tool configuration) and where it looks for them. The stater's reading; it establishes nothing about what applies. |
| X-82 | Guidance in a harness's native form | Whoever delivers guidance → the performer, by way of its harness | Derived representation | **Candidate**, within **Decided** bounds ([disposition](../../context/architect-disposition-2026-12-16-native-kitty.md), D2 and D4). The answer X-16, or a piece of authored material, in this harness's form: complete, a contextual selection, a summary or a reference to the authoritative source, chosen for the performer, its circumstances and its harness. It names what it was derived from and at which revision, keeps what binds apart from what advises, never silently omits a consequential obligation, and says what it could not express or left out. It may point to consultation or to coordination. It confers no force, asks for no work and is never the authority for what applies. |

**Delivery is a second way to the same answer, not a second answer**
(**Candidate**; [harness adaptation](../logical-architecture.md#harness-adaptation)).
A performer may ask with X-29 and read X-16 itself, may read X-82 where
its harness keeps it, or both. X-82 needs no coordination arrangement:
no exchange of interactions 4 to 9 precedes it. Where the harness's form
cannot carry something, the delivering side says so (INV-06); it does not
drop it. Where X-82 is a reference and the reference cannot be followed,
that failure is made intelligible to the performer, and is not read as
"nothing applies" (D4). Placing, updating, repairing and removing native
artefacts is environment provisioning, a responsibility distinct from
preparing them (**Decided**, D3). It carries no meaning of its own and has
no row.

The exchanges by which a Charter is composed and selected (X-36 to X-39,
X-42 and X-43) are listed on the
[Charter domain](./charter-domain.md#collaboration).

### 3. Changing what applies while work is under way

- **Purpose.** Keeps work under the expectations that apply now, while
  letting what applied earlier still be known.
- **Responsible.** Whoever holds authority over the governance in force
  decides. Charter makes the change known. Coordination and performers take
  it up.
- **Meaning.** Selecting puts nothing in force; activating does
  ([offering, selection and activation](./charter-domain.md#offering-selection-and-activation)).
  A governance change is a fact about a decision already made. A revised
  definition is a different thing: changing applicable governance is not the
  same as changing the course of work already in progress.
- **Authority.** Selection, activation and declaration are authorised
  decisions. Revisions and notices carry none.
- **Outcome and failure.** Governance is live (*since 21 December 2026*,
  read with Keystone ruling Q4: the consumer's update preference decides
  adoption; [Charter domain](./charter-domain.md#evolution-and-applicability)). Neither universal pinning of
  a revision nor universal immediate adoption is assumed. What work under
  way does when expectations change is on
  [contextual governance](./contextual-governance.md#when-expectations-change-during-work);
  running work ordinarily keeps the definition it recorded
  ([work in flight](./operational-coordination.md#work-in-flight-keeps-its-recorded-definition));
  whether advisory recipes and binding governance follow one update rule is
  [open](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter).

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-30 | Change to governance in force | Whoever holds authority over it → Charter domain | Command: authorised decision | Governance is activated or changed. |
| X-31 | Offering revision | Offering authors → Charter domain | Fact | What could be selected has changed. |
| X-17 | Definition revision | Charter domain → operational coordination; users of the offering | Fact | A reusable definition, such as a Mission Type, has changed. |
| X-18 | Governance change | Charter domain → operational coordination; performers; operational awareness | Fact | The governance in force has changed. |
| X-74 | Statement of force and basis | Whoever holds authority → Charter domain | Part of the command X-30 | **Candidate.** For what is put in force: whether it binds or advises here, what may relax it, and the basis of the decider's authority as they state it. |
| X-77 | Change description | Charter domain → whoever asks; those affected | Fact (X-18, with content) | **Candidate.** Between two references: what entered, what left, what changed in force, and whose decision it was. |
| X-78 | Uptake decision | Whoever holds authority → Charter domain | Command: authorised decision | **Candidate.** A published revision is taken up at once, at a stated boundary, or held. |
| X-79 | Hold cannot be kept | Charter domain → whoever made the uptake decision | Notification; a request for a decision | **Candidate.** A held revision is no longer available. Nothing is taken up in its place until someone decides. |
| X-80 | Added relationship | Whoever composes → whoever holds the draft | Fact, stated by its author | **Candidate.** A relationship between two pieces of material that their authors did not state, added by whoever composes, with a reason. Kept apart from the authors' relationships; confers no force. It reaches what is in force only within X-30 with X-74, when the draft is adopted. |

The exchanges that select, annotate and reassess a Charter (X-40, X-44 to
X-46) are listed on the [Charter domain](./charter-domain.md#collaboration).

Both interactions are worked through as seven collaborations, with
sequence diagrams, failure and interruption semantics and seven
applicability scenarios, on
[collaborations around ways of working](./guidance-collaborations.md).
X-73 to X-80 are defined there (X-75 is withdrawn: it is X-37, restated). Charter is a purely deterministic service
and actors judge suitability (**Decided**,
[Charter domain](./charter-domain.md#a-deterministic-service-judgement-with-actors));
the contracts above are read within that boundary.

### 4. Requesting work and reporting what happened

- **Purpose.** Gets work done by participants, and returns an account of it
  that coordination can weigh.
- **Responsible.** Operational coordination states the
  [Work Package](./work-packages-and-execution.md#work-package) and
  allocates or offers it. The performer does the work within its capability
  and authority, decides how, and says attributably what happened.
- **Meaning.** Allocation is not execution. An outcome is evidence: it does
  not by itself change where the work stands. A
  [Contribution](./work-packages-and-execution.md#contribution-and-disposition)
  is what was produced; producing it does not establish its acceptance.
- **Authority.** An allocation rests on an authorised decision. Reports
  carry none. Autonomy is not authority.
- **Before and after.** **Candidate.** Stated work has an identity, and
  later work names it (X-62). Work taken on, under a known constraint, says
  who has it and how. An attempt has an identity, a start and one ending,
  with who established it; its contribution names its work and attempt, or
  is stated absent. A Governed Operation does all three in one act.
- **Outcome and failure.** Coordination decides what follows. A check that
  fails is a result, not a breakdown of the means of working. Nothing has to
  be held idle while work is pending. A deviation reported honestly meets a
  [proportionate response](./charter-domain.md#proportionate-enforcement).
  A guard that requires a consequence need not prescribe how it is met.
  Work is declined with a reason, or taking it on is refused because the
  constraint would break; either leaves the Work Package as it was. Silence
  establishes nothing (**Decided**). **Candidate:** it withdraws nothing
  either. A refusal to attempt means that no attempt began (X-60).
  Unsuccessful and interrupted are reports, not errors. **Candidate:** a
  reference that did not resolve is recorded as
  unresolved, not refused. "The earlier record cannot be found" is reported
  apart from "there was none". An attempt has one ending; a later report
  from its performer is kept as evidence and changes no standing.
- **May vary.** Whether work is stated in files, rows or a kept
  conversation, and which way a relation is stored. One call or several,
  and how finely progress is reported. Whether a person or a guard checks
  the constraint. Whether a second taker can be refused is declared by the
  [arrangement](../arrangement-statements.md#what-an-arrangement-declares)
  (**Decided**).

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-08 | Allocation | Operational coordination → performer | Command: request to perform work, resting on an authorised decision | This intended work is now yours to see done. It may also be offered and taken up. No universal cardinality. |
| X-51 | Allocation taken on or declined | Performer → operational coordination | Fact | The performer takes the work on, says explicitly that it does not or cannot, or later gives it back. |
| X-09 | Execution request | Operational coordination → performer | Command: request to perform work | A request for delegated work within a Work Package. |
| X-20 | Execution outcome | Performer → operational coordination; operational awareness | Fact | How an attempt ended: finished as reported, unsuccessful or interrupted, with origin and attribution, and who established the ending. |
| X-21 | Contribution | Performer → work context; operational coordination | Fact, with a reference to what was produced | An identifiable result, handed into custody. |
| X-22 | Observation or finding | Performer → operational coordination; operational awareness | Fact | Something noticed or established while working. A finding does not authorise a change of Objective. |
| X-41 | Deviation account | Performer → operational awareness; whoever enforces; Charter domain where reassessment needs it | Fact, with the performer's reason | The performer departed from expected or preferred conduct, and says how and why. |
| X-47 | External verification evidence | An external actor or check → operational awareness; whoever enforces | Fact | Evidence that a practice was or was not met outside the deliverable ([external controls](./charter-domain.md#external-controls)). |
| X-48 | Enforcement response | Whoever realises a guard or reviews → the performer; operational awareness | Varies: advice is a notification, a request for justification a query, a referral X-10 | The response to a deviation, from no intervention to blocking. |
| X-62 | Work related to earlier work | Operational coordination → whoever keeps the history | Fact | A further attempt *serves* earlier work, an assessment *concerns* an attempt's contribution, an Undertaking or Mission *includes* work. The earlier record is named, not rewritten. |
| X-69 | Work Package stated or changed | Operational coordination; the requester, in direct work → whoever keeps the history | Fact; a changed intent is an authorised decision | This intended work has this identity, intent, expected outcome, inputs and constraint. A change of intent is a decision, not an edit, and the earlier statement is named, not rewritten. X-62 relates later work to earlier work; this states the work. |

### 5. Referring a decision

- **Purpose.** Brings a decision to someone entitled to make it, when the
  party doing or coordinating the work may not decide.
- **Responsible.** Whoever reaches the limit of its authority refers. The
  organisational domain makes the holder known and does not decide. The
  holder decides
  ([decision authority](./organisational-domain.md#decision-authority)).
- **Meaning.** A referral decides nothing, and a pending referral is not
  approval. Asking who may decide is a request for information; referring is
  a request for authorisation. A decision holds within its scope and for the
  case referred.
- **Authority.** That of the holder, established by the organisational
  domain. Not established by transport, by technical permission or by an
  actor label supplied by the caller (**Decided**). Assistance is not a
  transfer of authority.
- **Before and after.** **Candidate.** The holder is established, or "not
  established" is surfaced to the accountable party of the Undertaking.
  Afterwards a pending referral says what waits on it. Later a decision,
  with its provenance and scope, releases what waited.
- **Outcome and failure.** The decision returns with its provenance, and
  work is adapted within its scope. A request for a decision carries enough
  to choose: the intended guarantee, the authority required, the
  alternatives and their consequences
  ([assurance](../assurance.md)). Silence establishes nothing
  (**Decided**). **Candidate:** no answer leaves authority where it was,
  and coordinating work decides what may continue while a referral waits.
- **May vary.** The channel, and whether anything blocks mechanically. A
  conversation is a valid realisation.

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-52 | Who may decide | Any participant → organisational domain, and back | Query | "Who holds the authority this decision needs, and does my delegation cover it?" The answer is a holder with scope, no one, or not established. |
| X-12 | Responsibility allocation | Organisational domain → coordination; performers | Command: authorised decision | Who is responsible or accountable for a concern. |
| X-13 | Authority change | Organisational domain → every participant that relies on it | Fact | Who may decide something has changed. A rule that names a kind of authority still names it. |
| X-14 | Delegation decision | An authority holder → the delegate; coordination | Command: authorised decision | Stated decision rights are entrusted within stated limits. |
| X-32 | Change in organisational responsibility | The organisation itself → organisational domain | Fact | The real allocation of responsibility changed. |
| X-10 | Referral for a decision | Any participant, usually through operational coordination → authority holder | Command: request for a decision | A decision is needed that the sender may not make, with what is needed to make it. |
| X-15 | Decision given | Authority holder → whoever referred; operational coordination | Command: authorised decision | This is decided, by this person, within this scope. |
| X-34 | Authorised intervention | Authority holder → operational coordination | Command: authorised decision | Someone entitled changes the course of an Undertaking. It may come unasked. |
| X-49 | Exception decision | Authority holder → the performer; operational coordination; Charter domain for provenance | Command: authorised decision | An authorised, bounded departure from an expectation ([exceptions and failure](./contextual-governance.md#exceptions-and-failure)). |
| X-50 | Investigation required by a guard | Whoever realises a guard → whoever may establish an Undertaking | Command: request for a decision | A condition, such as sustained degradation, calls for an investigation. It establishes nothing by itself. |

### 6. Accepting results and assessing fulfilment

- **Purpose.** Settles what becomes of each contribution, and tells those
  who established the Undertaking what it produced.
- **Responsible.** Whoever may accept decides the disposition. Assessing is
  performed work, and one actor may do both. Strategic coordination relates
  outcomes to the Objective. **Candidate:** the accountable party judges
  fulfilment unless the context names another. Incorporation has
  [three parts](./placement-and-lifetimes.md#incorporation-in-three-parts).
  What stays with solution design is
  [on the worklist](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result).
- **Meaning.** Acceptance, incorporation and fulfilment are three
  statements, and none implies the next. The end of an arrangement is not
  the end of the Undertaking, and neither is its fulfilment. An Undertaking
  can end unfulfilled. An investigation can fulfil its Objective by showing
  that the contemplated course is unsuitable.
- **Authority.** Acceptance and fulfilment may rest on mechanical
  evaluation, on authorised judgement, or on both; the row says which. A
  returned outcome commits no one to further work.
- **Before and after.** **Candidate.** The contribution is identifiable in
  a stated state. The assessor is offered the whole change of the attempt,
  with what lies outside the Work Package marked. Afterwards a disposition
  (accepted, not accepted or not selected) names the content it concerns,
  who decided, and the basis of their authority: a named holder, or a
  mechanical rule and who adopted it. Incorporation needs whatever
  acceptance the context requires, naming the identity to be incorporated,
  and established authority over the Target. It is then recorded for each
  contribution, on the witness of the Target: *incorporated at this Target
  identity*, or *accepted, not present*, with the reason. When an
  arrangement ends, its outcome (X-06) names what was produced, what is
  outstanding and who now holds it.
- **Outcome and failure.** A contribution not accepted leads to a further
  attempt, a changed Work Package or abandonment; which is a decision, not a
  rule ([endings and what follows](./work-packages-and-execution.md#endings-and-what-follows)).
  A record of acceptance does not establish that the contribution is still
  present in the current result
  ([historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability)).
  What an acceptance names, and the three resting answers, are Candidate
  ([the basis of an acceptance](./organisational-domain.md#the-basis-of-an-acceptance)).
  No judgement of fulfilment yet is not fulfilment.
- **May vary.** Assessment and disposition in one act or two. How identity
  is evidenced. The strategy of incorporation, and whether it runs per Work
  Package or per arrangement. When fulfilment is judged, and whether
  mechanical conditions feed the judgement.

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-53 | Contribution accepted or not accepted | Whoever may accept → operational coordination; the performer | Command: authorised decision, or a fact where it follows from stated conditions | The contribution is judged acceptable, or not, with the reason. Not incorporation. |
| X-54 | Contribution incorporated | Whoever incorporates → operational coordination; work context | Fact | The contribution has been brought to its target. Not permission to retire what produced it. It also covers a recovery actor recording incorporation on the witness of the Target, as a recovery actor and not as the first performer. |
| X-70 | Assessment recorded | The assessor → whoever keeps the history; operational coordination | Fact | A contribution was assessed: by whom, how independently of the performer, with what basis and findings. Evidence for a disposition, not a disposition (X-53). |
| X-71 | Incorporation decided | Operational coordination, or whoever the context names → the incorporating party | Command: authorised decision | This accepted contribution is to be incorporated into this Target, by this party. It rests on the disposition and is not itself incorporation (X-54). |
| X-06 | Outcome of an arrangement | Operational coordination → strategic coordination; the accountable party; a Work Package it served | Fact | A coordination arrangement, such as a Mission, ended, with what it produced. Evidence for whoever it served. |
| X-07 | Fulfilment assessment | The accountable party, unless the context names another (**Candidate**) → requester; strategic coordination; whoever keeps the history | Fact or authorised decision, as for X-53 | A judgement of whether the Undertaking reached its Objective. It may come later than the ending. |
| X-35 | Realised effect; changed constraint | The world outside → strategic coordination | Fact | What the results actually changed, or a change in what limits the options. No producer is identified. |

### 7. Making work intelligible and asking for attention

- **Purpose.** Lets people see what is happening and where they are needed,
  in their own terms.
- **Responsible.** Operational awareness. It decides nothing and weighs
  nothing. Whoever keeps the record answers for its integrity and
  consistency, and does not independently determine the legality of
  what it records (**Decided**,
  [direction of 18 December 2026](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md),
  as relayed and confirmed). A community-built interface "may
  independently consume Charter and the event ledger" (**Decided**, same
  direction); *Candidate:* it then plays the part of awareness
  ([an interface built on the record and Charter](../logical-architecture.md#an-interface-built-on-the-record-and-charter)).
- **Meaning.** Everything going out is derived from what happened and is
  never a competing authority for it. An answer about the present must not
  claim continuing validity or availability it cannot support
  (**Decided**). A presentation contract offered to independent status
  consumers is such a derived view (*Candidate*,
  [logical architecture](../logical-architecture.md#an-interface-built-on-the-record-and-charter)).
  A decision found in the history is not thereby still
  applicable.
- **Authority.** None. Who needs to know, and who can act, follows from what
  the organisational domain establishes.
- **Outcome and failure.** The recipient chooses what to do. A reader
  should be able to tell that an answer is stale or partial. What the
  history may be relied on for is
  [on the worklist](../../plans/open-decisions.md#what-operational-history-is-authoritative-for).
  **Decided** (same direction): "The absence or unavailability of
  Charter may limit contextual interpretation. It does not intrinsically
  invalidate otherwise readable event records." The definition work was
  carried out under is kept apart from governance that applies now
  ([an interface built on the record and Charter](../logical-architecture.md#an-interface-built-on-the-record-and-charter)).
  *Candidate:* an action offered to a reader reaches coordination, or
  passes through it, as one of the existing commands, such as a
  referral for a decision (X-10), an authorised intervention (X-34) or a
  decision to accept (X-53), however it is carried; reading decides
  nothing, and the interface establishes no legality by sending it.

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-04 | Change in where work stands | Operational coordination → operational awareness; strategic coordination | Fact | A Work Package, or the coordination of an Undertaking, moved or was refused a move, and the move was established as legitimate. Who establishes it is **Decided**: operational coordination, against the definition it interprets; whoever records the fact answers only for the record ([disposition of 17 December 2026](../../context/architect-disposition-2026-12-17-event-horizon.md), D-2 and D-3). **Decided** ([agreed design](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md)): the fact carries "attributable outcomes and relevant context, including a reference to the executable definition", and its state names are "open identifiers rather than a mandatory global lane enum". Its exact representation "remain[s] design work". **Decided** ([direction of 18 December 2026](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md), as relayed and confirmed): a history in which "A → B" is followed by "C → D" "is inconsistent unless an intervening transition establishes C", and detecting that is the record's, not whether a move was permitted; when and how it is checked is subject to the record-level semantics still open ([legality and the consistency of the record](./decisions-and-operational-history.md#legality-and-the-consistency-of-the-record)). |
| X-05 | Impediment | Operational coordination → operational awareness; whoever can remove it | Fact, told as a notification | Something prevents progress. |
| X-26 | Readout | Operational awareness → people and programs; strategic coordination | Query: the answer, or a notification when unasked | "Where does this stand now?", answered in the asker's terms. A derived view. |
| X-55 | Account of what happened | Whoever keeps the history → any participant | Query | "What happened to this work, and what was decided, by whom?" |
| X-27 | Relevant notification | Operational awareness → whoever it concerns | Notification | Something happened that this participant may need to know. |
| X-28 | Attention request | Operational awareness → someone able to act | Notification | Something appears to need attention. Not a request for a decision. |

### 8. Providing what the work needs

- **Purpose.** Lets those doing and coordinating work obtain the
  information and resources it needs, and learn what the work has produced
  or changed.
- **Responsible.** Work context provides what is asked for, or says that it
  cannot. **Candidate:** custody of contributions and results answers what
  is held for a piece of work, and whether named content is present.
- **Meaning.** Information is not instruction. Availability and change are
  facts. A destination that is missing or cannot be reached is reported
  differently from one that is empty.
- **Authority.** None. When a need cannot be met, operational coordination
  decides what follows.
- **Before and after.** **Candidate.** Anyone may ask. What is held for a
  piece of work is answered per destination (X-63). Whether named accepted
  content is in a named result has four answers, each with a basis and a
  moment (X-64); when the question is owed is under
  [presence](./placement-and-lifetimes.md#presence).
- **Outcome and failure.** The work has what it needs, or its coordinator
  knows that it does not. The participant decides what use to make of what
  it is given. Failure to find is not absence, and "changed since" is not a
  loss.
- **May vary.** How custody finds the answer: a scan, an index, a digest,
  ancestry, or two things read side by side.

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-11 | Resource requirement | Operational coordination or a performer → work context | Query, or a request to perform work where something must be provided | The work needs this information or resource. |
| X-24 | Contextual information | Work context → whoever asked; any participant | Query: the answer | The information the work needs. |
| X-23 | Resource availability | Work context → operational coordination; performers | Fact | A needed thing is, is not, or is no longer available. |
| X-25 | Artefact change | Work context → operational coordination; operational awareness | Fact | Something was created or changed. |
| X-63 | What is held for this work | Any participant → whoever holds custody, and back | Query | "What does each destination hold for this work?" The effects present, the open operation intents and what cannot be attributed. |
| X-64 | Presence | Any participant → whoever holds custody, and back | Query | "Is this accepted content in that result?" *Present as accepted*, *changed since*, *absent* or *not established*, with basis and moment. |

### 9. Keeping, depending on and retiring contributions

- **Purpose.** Keeps what work produced available to those who have
  established a need for it, and lets what is no longer needed be retired
  safely.
- **Responsible.** An established
  [dependency](./work-packages-and-execution.md#dependencies) names its
  dependent and its provider or responsible party (**Decided**).
  **Candidate:** a dependency on availability is a *need* and a *hold*
  ([dependencies](./work-packages-and-execution.md#dependencies); its
  alternative is
  [on the worklist](../../plans/open-decisions.md#who-keeps-an-established-dependency-available)).
  Whoever holds custody carries out retirement.
- **Meaning.** An established dependency is preserved until it is
  discharged, transferred, substituted or otherwise resolved (**Decided**).
  A need that was never established is not protected. Incorporation is not
  permission to retire, and retirement does not extinguish a dependency.
- **Authority.** Retirement and deletion need an authorised decision, and
  the authority is not the same as the authority to accept
  ([retirement and deletion](./placement-and-lifetimes.md#retirement-and-deletion)).
  Stating a need gives no authority over the thing needed.
- **Before and after.** **Candidate.** The
  [four elements](./work-packages-and-execution.md#dependencies) are
  stated, and the dependency is established from the moment the custodian
  answers *held*. Later it is changed, substituted (the dependent judges
  whether the substitute will do), transferred (the hold moves with
  custody) or discharged. A retirement is authorised, and holds and open
  operation intents are consulted at the act. Afterwards it is reported,
  with where the content went and how to get it back, and the report is
  kept outside what was retired.
- **Outcome and failure.** A retirement that would extinguish an
  established dependency is refused, with its reason (X-60), or the
  dependency is first transferred, substituted, discharged or otherwise
  resolved
  ([continued availability](./guarantees.md#continued-availability),
  which also says what a custodian does when it cannot consult holds).
  Otherwise it is carried out and reported, so that a dependant can find
  out. A loss of availability is told to those who depend on it (X-23),
  saying whether it is temporary or permanent. **Candidate:** *cannot hold*
  is a refusal, and nothing is then protected.
- **May vary.** How a hold is realised, whether dependants can be
  enumerated, and what the proof before destruction consists of.

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-56 | Dependency established, changed or discharged | The dependent, or operational coordination → whoever holds custody, and back | Fact, and the custodian's answer | This work needs that contribution, decision or condition, until this is so; or no longer needs it. The custodian answers *held*, or that it cannot hold. |
| X-57 | Retirement or deletion asked | Whoever may authorise it → whoever holds custody | Command: authorised decision | Take this resource out of use, or destroy it. |
| X-58 | Retirement or deletion reported | Whoever holds custody → operational coordination; dependants; operational awareness | Fact | The resource is out of use, or gone. What it held is, or is not, preserved elsewhere. |

### 10. Interrupting, refusing and recovering

- **Purpose.** Keeps work and operations intelligible when they do not run
  to their end.
- **Responsible.** The performer leaves an interrupted attempt intelligible,
  or refuses explicitly. The party performing an operation tells
  accomplished effects from outstanding obligations, and refuses instead of
  claiming success. Operational coordination decides what becomes of the
  Work Package (resume, reassign, change, abandon) and holds what is
  outstanding. **Candidate:** custody of each destination applies an effect
  only if the place is as the operation expected, and bears witness. An
  outstanding obligation is held by whoever coordinates the Undertaking
  now and, when no one does, by its accountable party; the end of an
  arrangement discharges nothing.
- **Meaning.** An interruption ends an
  [attempt](./work-packages-and-execution.md#execution-attempt), not the
  Work Package. A refusal means that no attempt began or that the operation
  did not proceed, and it does not imply that earlier effects are undone.
  Partial success is neither success nor failure. Five **Decided** rules
  govern silence, takeover and exclusivity; they are stated under
  [silence, takeover and exclusivity](./work-packages-and-execution.md#silence-takeover-and-exclusivity).
- **Authority.** Reports carry none. A conflict that needs judgement is
  referred to whoever may decide (X-10).
- **Before and after.** Three cases.
  - *An operation on destinations:* handing in, incorporating, reconciling,
    recovering or retiring. **Candidate:** one that moves another place, or
    touches others' work, keeps an operation intent (X-67) before its
    first effect, and each effect is applied only if the place holds what
    was expected
    ([two classes of operation](./placement-and-lifetimes.md#two-classes-of-operation)).
  - *A takeover* (X-66). It is an explicit, attributed decision by
    whoever allocated the work, else the accountable party (**Decided**).
    **Candidate:** it states its reason, the earlier attempt is recorded
    as interrupted, and what becomes of the work is coordination's
    decision. A returning performer who asks its attempt's standing (X-65)
    learns that the attempt is current, that it was ended, how and by
    whom, or that this is not established.
  - *A reconciliation.* A supported operation includes any reconciliation
    it asked for, and reports what it replaced to whoever holds the
    disposition of the replaced work (X-68; **Decided**). **Candidate:**
    that holder decides whether to restore, treat as superseded or reopen,
    and until then the Work Package is not recorded complete.
- **Outcome and failure.** What happened, what remains and what may follow
  can be told. Recovery does not silently duplicate, overwrite or reverse
  independent work (**Decided**;
  [partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery)).
  An interrupted performer may be unable to report; the open attempt, the
  operation intent or the effects themselves are then the report. The
  **Decided** direction on late effects and exclusivity is under
  [silence, takeover and exclusivity](./work-packages-and-execution.md#silence-takeover-and-exclusivity),
  and on restoration and withdrawing a published effect under
  [protection against silent overwrite](./guarantees.md#protection-against-silent-overwrite).
  **Candidate:** an effect is refused as *not as expected*, with what was
  found, or as *destination missing*, which is not *empty*. Recovery by
  another records only what the destinations witness, as a named recovery
  actor, and reports neither completion nor acceptance for the performer.
  Undo restores only the operation's own writes, and only where the place
  is still as the operation left it. A replacement report whose addressee
  is not established stays with whoever coordinates. Where content cannot
  be attributed to an accepted contribution the report cannot be made, and
  the arrangement says so.
- **May vary.** How a conditional effect is checked: compare-and-swap, a
  version check, a declared window or a person checking a sheet. The form
  of an operation intent. A takeover as a command, a line in a schedule or
  a token. How overlap with accepted content is computed. A late report
  may be refused as a "close" and accepted as a "report".

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-59 | Attempt started; attempt interrupted | The performer, or whoever notices, or the requester, in the opening record → operational coordination | Fact | An occasion of performing this Work Package began, or stopped before it finished. Light work may report neither. |
| X-60 | Refusal | A performer, a custodian or the party performing an operation → whoever asked | Fact | It was not done, why, and what may follow. |
| X-61 | Partial success | The party performing an operation → operational coordination; operational awareness | Fact | These effects are accomplished and these obligations are outstanding, for each destination. |
| X-65 | Attempt standing | A performer → operational coordination, and back | Query | "Is my attempt current?" It is current; or it was ended, how and by whom; or this is not established. |
| X-66 | Takeover | Whoever allocated the work, failing that the accountable party → operational coordination; the performers, where reachable | Command: authorised decision | This attempt is ended, by this party. Never inferred from silence (**Decided**). *Candidate:* it is recorded as interrupted, with a reason; what becomes of the work is coordination's decision. |
| X-67 | Operation begun | The party performing an operation → whoever keeps the history | Fact | An operation intent: which operation, for which work, by whom, on what basis, and for each place what is expected and what will be left. An outstanding obligation until discharged. |
| X-68 | Replacement report | Whoever reconciled → whoever holds the disposition of the replaced work, through operational coordination | Fact, told as a notification | What a reconciliation replaced, reported to whoever holds that work's disposition (**Decided**). *Candidate:* it says what, where, by what, in which operation and on whose decision. |
| X-72 | Operation intent discharged | The performer of the operation; a named recovery actor, on the witness of the destinations; or whoever decides → whoever keeps the history | Fact, or authorised decision | An operation intent is discharged for each effect: by whom, on what witness. It is not completion and not acceptance. An effect absent or ambiguous leaves the intent open (X-61). |

### Notes on the rows

- **Merged.** X-33 (escalation request) is X-10: they were one exchange
  seen from two sides.
- **Renamed, same row.** X-02 was "commissioning decision", X-04
  "progression fact", X-06 "Mission outcome", X-08 "assignment" and X-15
  "escalation decision".
- **Added.** X-51 to X-72 cover exchanges that earlier had no row.
  X-81 and X-82, of 16 December 2026, give delivery into a harness's
  native form the rows it lacked.
- **Not a row.** A change in something the work relies on, other than a
  loss of availability, has no identified producer and no row.

## Sources

- [Disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decisions 1 to 4 and sections 3.1 to 3.4, the source of
  the **Decided** marks on this page, with the
  [baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
  for the Undertaking. The decisions are recorded in
  [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md).
- [Architect's answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md),
  for the **Decided** marks on silence, takeover and exclusivity and on
  reporting what a reconciliation replaced, in interactions 4, 5 and 10.
- [Commission and design handover of 7 December 2026](../../context/architect-direction-2026-12-07-operation-cartography.md),
  whose section 8 first listed the exchanges, and the
  [clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md)
  of the same day, which separates semantic contracts from their technical
  representations.
- [Commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md),
  for the Charter exchanges X-36 to X-50.
- [Commission of 16 December 2026](../../context/architect-direction-2026-12-16-operation-native-kitty.md) and the
  [disposition of the same day](../../context/architect-disposition-2026-12-16-native-kitty.md), D2 to D4, for X-81 and X-82.
- [Reconciliation direction of 18 December 2026](../../context/architect-direction-2026-12-18-event-horizon-reconciliation.md),
  parts 1 and 2, for interaction 7 and X-04.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
  for the invariants and journeys the contracts draw on.
- How this page was reconciled, the pages folded into it and
  [its earlier text](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/collaboration-catalogue.md):
  [Operation Clear Deck](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md).
