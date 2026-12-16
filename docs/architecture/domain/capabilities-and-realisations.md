---
title: Capability view
description: What the ecosystem must be able to do for work to be coordinated as intended, whose concern each capability is, what it must preserve and how existing realisations stand.
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Architecture
kind: Reference
tags: [domain-architecture, capabilities, realisation, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: The rows and their placement by concern are candidates. The last column is a reading of the capability assessment, not a judgement of its own.
  - profile: kitty-maintainer
    guidance_text: Nothing here allocates a capability to your component or asks for one to be built. Say where the reading of existing realisations is wrong.
  - profile: software-engineer
    guidance_text: A capability is something the ecosystem must be able to do. A conversation, a checklist or an existing tool may already do it.
  - profile: innocent-bystander
    guidance_text: Read "How to read the view" and the first few rows. The identifiers only let a conversation point at a row.
related:
  - architecture/domain
  - architecture/domain/collaboration-catalogue
  - architecture/domain/guarantees
  - architecture/domain/scenarios
  - architecture/domain/information-ownership
  - handbook/evolutionary-assessment
  - context/glossary
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: The approved decisions and the direction on custody, preservation and recovery that the added rows follow.
  - ref: context/architect-answers-2026-12-12-first-assembly
    note: The direction on silence and takeover and on silent overwrite that UCap-05, UCap-25 and UCap-28 mark as Decided.
sidebar:
  order: 15
---

# Capability view

What the ecosystem must be able to do for work to be coordinated and carried
out as intended. Each capability is given with what it enables, whose concern
it is, what it must preserve, and how existing realisations stand against it.

*View: domain decomposition.*

## How to read the view

A **capability** is something the ecosystem must be able to do, whatever
does it. It is not a domain responsibility, which is stated on the
[domain pages](./README.md#the-domains), and it is not a deployed service.
A capability may be realised by a human practice, by configuration, by an
existing tool or by software. One thing may realise several capabilities. A
conversation in which an operator tells an editor what is wanted realises
allocation. A page that people read realises resolving what applies.
[Domains are not components](./README.md#domains-are-not-components), and
neither are the rows below.

- **Label.** `UCap-nn` exists so that a conversation, and the capability
  assessment, can point at a row. It names nothing built.
- **Whose concern.** The domain concern the capability mainly belongs to.
  Every placement is **Candidate** unless the cell says otherwise.
- **Must preserve.** The guarantee, semantic invariant (`I-nn`) or design
  quality (`D-nn`) a realisation has to keep. All are stated once, on
  [qualities, invariants and guarantees](./guarantees.md).
- **Existing realisation.** One of five readings of the existing software
  ecosystem, explained under
  [relation to existing realisations](#relation-to-existing-realisations).
  A reader concerned with work outside software can skip this column.

Two design qualities govern the whole table. *Proportionate coordination*
(D-01): simple work exercises few capabilities, each lightly. Correcting six
misprints needs allocation, an attempt and a look at the result, and nothing
else. *Composability* (D-12): each capability is useful without the others,
and taking one does not bring the rest with it. Allocation without isolated
placement, durable history without a recipe, incorporation without
decomposition: each should make sense. A realisation in which one cannot be
had without another fails the quality even if every row is covered.
Composable does not mean one component each.

The capabilities are the same under every
[coordination arrangement](./undertakings-and-coordination.md#coordination-arrangements).
What differs is how much of each a piece of work needs, and who exercises
it: in a Governed Operation the operator often does by hand what a
coordinating actor does in a Mission. A state machine, an event stream,
version control and a particular store are candidate mechanisms for some
rows. None is assumed by any row.

## Capabilities

| Label | Capability | What it enables | Whose concern | Must preserve | Existing realisation |
|---|---|---|---|---|---|
| UCap-01 | Establish an Undertaking; amend it, or establish another | The pursuit of an Objective within an established scope exists and can be referred to, whatever coordinates it. | Established by an authorised actor, where strategic and operational coordination meet. Held by operational coordination. | Identity independent of the arrangement (**Decided**). | Adapt: identity exists, but through the arrangement. |
| UCap-02 | Choose and elaborate a coordination arrangement | The pursuit is organised as lightly or as fully as it needs, and can acquire more coordination later without restart or duplicated history. Later structure points at earlier work by relation: it *serves*, *concerns* or *includes* it. Taking existing work into a Mission is one attributable statement; stricter expectations apply from then on, never backwards. | Operational coordination | D-01; progressive formalisation (**Decided**). | Missing for elaboration; adapt for selection. |
| UCap-03 | Select, combine and resolve what applies | An actor can learn which expectations bear on this work, here, and how strongly. A conflict that cannot be resolved is surfaced, not hidden. | Charter for ways of working. Whoever adopted each other expectation, for its force. | [Applicable expectations](./guarantees.md#applicable-expectations); D-11. | Guarantee needs qualification. |
| UCap-04 | Establish who may decide | For a given decision, the answer is a holder, no one, or not established. A label supplied by the caller establishes nothing, and neither does technical permission. | Organisational domain | I-07 | Missing. Technical permission is adequately realised. |
| UCap-05 | Allocate, offer, take up, give back or withdraw a Work Package | Intended work comes to be someone's to see done, under the constraint its context sets: none, exclusive or a required set. No universal cardinality. Who has the work is not who performed it. | Operational coordination | Allocation and participation kept apart from authority. Whether a second taker can be refused is declared by the arrangement; work that cannot be repeated needs enforceable exclusivity (**Decided**). | Adapt |
| UCap-06 | Perform work in an Execution attempt | The work is carried out on a particular occasion. The attempt has its own identity and establishes the work it serves, who in fact performed, what applied, its start, its one ending and its contribution, or that there is none. Assessing, incorporating, reconciling and recovering are performed work too. One lightweight record may suffice. | Collaborative execution performs. Operational coordination knows of it. | D-05; D-09 | Adapt: parts of an attempt sit in several places. |
| UCap-07 | Preserve work identity across attempts | The same Work Package survives interruption, a further attempt, reassignment and a change of environment. Work and attempt are two identities. One value may serve for both where every reference says which it names. | Operational coordination | A further attempt is not a new package. | Adapt |
| UCap-08 | Say where work stands, in shared terms | Where a piece of work stands means the same under any arrangement. A recipe says, for each of its states or moves, which shared fact it establishes. *No disposition stated*, *not accepted* and *acceptance authority not established* are three different answers. | Operational coordination | D-07 | Adequate within Missions; missing across arrangements. |
| UCap-09 | Establish that a change in standing is legitimate | A change in where work stands is known to be valid: its conditions hold and whoever asked may ask. | Operational coordination. Who may ask: organisational domain. | I-07; exceptions are recorded, not silent. | Adequate as a mechanism; guarantee needs qualification. |
| UCap-10 | Tell a named addressee what happened | Whoever a decision, a loss of availability, a retirement, a replacement or a request for attention concerns learns of it and can coordinate what follows. General distribution is not part of the capability. | Meaning: the domain where the thing came to be true. Carrying it: a generic capability. | [Authority over recorded meanings](./decisions-and-operational-history.md#authority-over-recorded-meanings) | Missing as distribution. The need is not evidenced. |
| UCap-11 | Preserve durable history, including significant decisions | What happened, and what was decided by whom, can be inspected later, in proportion to what the work warrants. | Keeping: a generic capability, in the measure governance and the work require. Meaning: the originating domain. | [History integrity](./guarantees.md#history-integrity): expected evidence and integrity witnesses. | Adequate for what is recorded. Adapt for decisions. Guarantee needs qualification for gaps. |
| UCap-12 | Answer current-state queries | Someone can ask where things stand now and understand the answer. The answer names its source and age and includes what is open: operation intents, referrals and holds. Asking changes nothing. | Operational awareness | No unsupported claim of continuing validity or availability; I-06. | Adapt |
| UCap-13 | Refer a decision and receive it | A question beyond an actor's authority reaches someone entitled to answer, and the answer returns with its provenance. Pending is not approval. | Operational coordination refers. The organisational domain says to whom. The holder decides. | I-07; D-04 | Adapt. Routing to someone entitled is missing. |
| UCap-14 | Establish, change and discharge a dependency | Dependent work can say what it needs, from whom and until when, and can release the need. An *ordering* dependency is coordination information, and nothing is kept for it. An *availability* dependency is a need and a hold, established when the custodian has it where it looks before retiring. | Operational coordination | D-10 | Adequate for readiness within a Mission. |
| UCap-15 | Resolve placement destinations | A participant can find where incorporated work belongs, where work is performed and recorded, and where coordination information is kept. | Work context | [Placement roles](./placement-and-lifetimes.md#placement-roles) are logical (**Decided**); D-15, D-16. | Adapt. Entangled with topology. |
| UCap-16 | Assess a contribution and decide its disposition | A contribution is assessed, which is performed work (UCap-06), on the whole change of the attempt. What becomes of it is a decision that names the content it concerns and the basis of the decider's authority. | Whoever may accept, as the organisational domain establishes. Operational coordination holds the outcome. | I-02; I-03 | Adequate as a record. Guarantee needs qualification for who accepted. |
| UCap-17 | Assess fulfilment | It can be judged whether the Undertaking reached its Objective, apart from whether work ended. The judgement needs only somewhere to be stated. | Strategic coordination. The accountable party judges, unless the context names another. | I-01 | Missing |
| UCap-18 | Reflect, and codify reusable coordination knowledge where useful | Experience becomes a recipe (a Mission Type) that later undertakings may select and adapt. No mandatory loop. | Charter holds and offers recipes. Anyone may reflect. | A recipe is not a prerequisite (**Decided**). | Adequate for holding and offering. Adapt for authoring. |
| UCap-19 | Establish present applicability of historical evidence | Someone can ask whether named accepted content is in a named result. The answer is *present as accepted*, *changed since*, *absent* or *not established*, with its basis and moment. It is owed at the [five acts](./placement-and-lifetimes.md#presence) that rely on it. | Work context says what the result now holds. The judgement is whoever acts on it. | I-06; [historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability) (**Decided**). | Missing, on thin evidence. |
| UCap-20 | Keep Goals and Objectives stated above individual Undertakings | An Objective can be set, revised and referred to by more than one Undertaking, and outcomes can be related to it. | Strategic coordination | I-01 | Missing |
| UCap-21 | State intended work as a Work Package, before or without allocation | Intent, expected outcome, inputs, constraints and applicable expectations are stated once and outlive any attempt. | Operational coordination | [Work Package](./work-packages-and-execution.md#work-package) semantics shared across arrangements (**Decided**). | Adapt within Missions; missing for direct work. |
| UCap-22 | Hold contributions and results in custody, and keep established dependencies available | What work produced stays identifiable and available, independent of the environment that produced it, until the need is discharged, transferred, substituted or resolved. A hold is how the custodian protects an established dependency. | Work context. Operational coordination knows the dependency. | [Continued availability](./guarantees.md#continued-availability); I-05; D-06. | Guarantee needs qualification. |
| UCap-23 | Retire or delete safely, and report it | A resource is taken out of use or destroyed only when nothing established still needs it, and a dependant can find out. Every path that removes consults holds and open operation intents. A custodian that cannot consult them does not delete; it may retire reversibly and report. | Whoever holds custody carries it out. The organisational domain says who may authorise it. | I-04; I-05 | Guarantee needs qualification. Lifetimes entangled. |
| UCap-24 | Interrupt, refuse and resume an attempt intelligibly | An interrupted attempt leaves what was done and what remains. A refusal says why and what may follow. | Collaborative execution. Operational coordination decides what follows. | D-09; D-13 | Adapt |
| UCap-25 | Reconcile and recover after partial success or concurrent change | An interrupted or refused operation leaves accomplished effects told from outstanding obligations without the performer: an operation intent is kept before the first effect, or each effect names its work. Recovery records what the destinations witness, and does not duplicate, overwrite or reverse independent work. **Decided:** a supported operation includes any reconciliation it asked for, and reports what it replaced to whoever holds that work's disposition. | The party performing the operation. Work context says what each destination holds. Operational coordination holds what is outstanding. | [Protection against silent overwrite](./guarantees.md#protection-against-silent-overwrite); I-08. | Adequate on one path. Guarantee needs qualification elsewhere. |
| UCap-26 | Incorporate a contribution into its target | A contribution is brought to where it belongs without harming independent work, and that is recorded for each contribution. A separate acceptance is not required where the context does not call for one. | The decision: operational coordination. The operation: the party performing it. The effect on the Target, applied only if the place is as expected: work context. | I-03; I-08; D-08 | Entangled. Its protections are adequate on one path. |
| UCap-27 | Establish what an assurance claim means and what supports it | A statement that something was checked says what, by whom, what review was actually performed and with what limits. A different reviewer label does not establish independence. | Organisational domain | [Assurance claims](./organisational-domain.md#assurance-claims) | Guarantee needs qualification. |
| UCap-28 | Establish the standing of an attempt, and replace a performer or a coordinator explicitly | A returning performer can learn whether its attempt is current. A takeover is attributed and reasoned, and the later effects of the earlier attempt can be told apart. | Operational coordination. Who may replace: organisational domain. | I-07; I-08. **Decided:** silence establishes nothing. Ending someone else's attempt is an explicit, attributed decision by whoever allocated it, else the accountable party; a taken-over attempt's late effects are refused or arrive as conflict, never as progress. | Adapt: an explicit takeover exists; an attempt identity and a standing answer do not. |
| UCap-29 | Deliver what applies, and authored skills, in a harness's native form | A performer finds guidance where its harness looks for it, in the form the harness uses, with or without any coordination arrangement. The native form may be complete, a selection, a summary or a reference, in proportion; it names what it was derived from, tells what binds from what advises, never silently omits a consequential obligation and says what it left out. It may point to consultation or coordination, but does not make them compulsory where direct use is meaningful. Consulting what applies directly (UCap-03) stays possible beside it. | Collaborative execution is served. The neutral answer is the Charter domain's. Delivery itself is no domain's meaning: all of it is derived. Preparing native forms, making them available in an environment and composing a product are three responsibilities (D3). | D-12; [INV-06](../invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly); a consumer's copy never competes (G-K11). | Entangled. The mechanism is broad and maintained for many harnesses, by a static reading that did not show whether what it writes loads in each harness; what it delivers mostly points back into the coordinating command line, and projections omit without saying so (*evidence:* [Operation Native Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/README.md)). |

The parts of UCap-05, UCap-25 and UCap-28 marked **Decided** follow the
[Architect's answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md).
The rest of what those rows and UCap-02, 06 to 08, 10, 12, 14, 16, 17, 19,
22 to 24 and 26 say beyond the capability itself is **Candidate**, and is
exercised in the
[worked collaborations](./information-ownership.md#worked-collaborations).
UCap-29 was added on 16 December 2026 with the elaboration of
[harness adaptation](../logical-architecture.md#harness-adaptation). What
it says of pointers, proportion, omission and the three responsibilities
is **Decided** by the
[disposition of 16 December 2026](../../context/architect-disposition-2026-12-16-native-kitty.md), D2 to D4. The rest is
**Candidate**, and no worked collaboration has exercised it.

No worked collaboration exercised UCap-18, UCap-20, or the publication and
preservation decisions under UCap-16. They are neither confirmed nor
changed.

Three matters behind the table were ruled on in direction by the
[disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md)
(sections 2.2 to 2.4). The Candidate answers the rows above give, with
their alternatives and what each leaves for solution design, are on the
worklist:
[who accepts a result and who assesses fulfilment](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result),
[whose act incorporation is](../../plans/open-decisions.md#custody-the-operational-record-and-the-coordination-destination),
and
[who keeps an established dependency available](../../plans/open-decisions.md#who-keeps-an-established-dependency-available).

UCap-03 and UCap-18 are elaborated, without renumbering, in the capability
map on
[knowledge, establishment and guidance](./knowledge-establishment-and-guidance.md#capability-map),
which says of each capability whether it is knowledge, deterministic
evaluation, an actor's judgement or an authorised decision. **Candidate.**

## Capabilities by domain concern

The "whose concern" column places each capability. Three things it shows.

- **Operational coordination carries the most rows.** That is a count of
  concerns, not a case for one large component. An operator coordinating by
  hand carries all of them without any software.
- **Several rows have more than one party.** A row sits with the concern
  that mainly holds it. Acceptance is placed with the organisational domain
  because the question it raises is who may accept. Incorporation has three
  parts, each with its own party, so UCap-26 is placed with no single
  concern. Recovery sits with
  work context because that concern can say what each destination holds,
  though the party performing the operation acts.
- **Telling and keeping are generic.** What is told or kept means what the
  originating domain says it means. Carrying it or storing it gives no
  authority over that meaning.

Custody, continued availability, retirement and recovery sit with work
context as **Candidate**
([who is concerned with what](./placement-and-lifetimes.md#who-is-concerned-with-what)).
The same placements are used by the
[logical architecture](../logical-architecture.md#the-responsibilities).

## Relation to existing realisations

The existing ecosystem is assessed against this view in the
[capability assessment](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/capability-assessment.md)
of Operation Hidden Treasure. That page is evidence with stated limits. It
compares rows `UCap-01` to `UCap-19` with what the implementations do, and
gives each a class and a verdict. It is not restated here and it prevails
over the last column of the table, which only sorts its findings into five
readings for the next undertaking.

| Reading | Meaning | Rows |
|---|---|---|
| **Adequate** | Adequately realised for its purpose. A candidate to retain. | UCap-08 within Missions; UCap-09 as a mechanism; UCap-11 for recorded history; UCap-14 for readiness; UCap-16 as a record; UCap-18 for holding and offering; technical permission under UCap-04; rollback under UCap-25 on the command-line landing (a reading of evidence; that restoration is the Git arrangement's guarantee and not the domain's is **Decided**, [answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md#3-silent-overwrite-and-undo)). |
| **Adapt** | A mechanism exists and would have to be adapted, exposed or recomposed. | UCap-01, 05, 06, 07, 12, 13, 15, 21, 24, 28; UCap-02 for selection; UCap-11 for decisions; UCap-18 for authoring. |
| **Missing** | Nothing realises it. Removing or simplifying existing code does not produce it. | UCap-04, 17, 19, 20; UCap-02 for elaboration; UCap-08 and UCap-21 across arrangements; UCap-10 as distribution. |
| **Entangled** | Realised, but bound to an unrelated responsibility or to one physical arrangement. | UCap-26; UCap-15 with topology; UCap-23 where one resource carries several lifetimes; UCap-29 with the coordinating command line. |
| **Guarantee needs qualification** | A mechanism appears able to give the guarantee and is not qualified to, or gives it on one path only. | UCap-03, 22, 23, 27; UCap-09 for who may ask; UCap-11 for detecting gaps; UCap-16 for who accepted; UCap-25 beyond one path. |

Four cautions.

- **The reading for UCap-29 is of another kind.** It comes from a static, historical study of 16 December 2026, not from the capability assessment, and nothing was run.
- **The readings for UCap-20 to UCap-28 are weaker.** The assessment was
  made before these rows existed. It notes that retirement and recovery had
  no row and that the existing ecosystem "has a great deal here". Their
  readings are drawn from its probes of interruption, retirement, concurrent
  contributions and partial success, from its findings on reviewer
  independence, and from its rows for UCap-01, 14 and 16, whose scope has
  narrowed. The reading for UCap-28 is drawn from the
  [First Assembly record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md).
- **A reading is not a decision.** The alternatives for each existing
  mechanism remain retain, adapt, compose, extract, replace, introduce or
  retire, as the
  [evolutionary assessment](../../handbook/evolutionary-assessment.md)
  guidance sets out. There is no presumption of replacement and no quota of
  reuse.
- **Existing supported guarantees stay binding** until an authorised
  decision changes them. Which ones are supported is
  [on the worklist](../../plans/open-decisions.md#which-existing-guarantees-are-supported).

## Sources

- [Disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decisions 1, 3 and 4 and sections 3.1 to 3.4, the source
  of the **Decided** marks on this page, except those in UCap-05, UCap-25,
  UCap-28 and UCap-29.
- [Architectural disposition of Operation Native Kitty](../../context/architect-disposition-2026-12-16-native-kitty.md),
  16 December 2026: D2 to D4, for what UCap-29 marks as **Decided**.
- [Architect's answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md),
  for those three: silence, takeover and exclusivity, and reporting what a
  reconciliation replaced.
- [Baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
  and
  [established direction](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  of 11 December 2026, for the Undertaking and for the capabilities the
  design needs.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
  for D-01 and D-12 and the invariants cited by id.
- [Clarification of 7 December 2026](../../context/architect-direction-2026-12-07-cartography-clarification.md),
  for the principle that a capability does not imply a component.
- [Capability assessment](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/capability-assessment.md),
  evidence from the four repositories at the commits it records.
- Earlier text of this view:
  [capability and collaboration views](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/capability-and-collaboration-views.md),
  as it stood on 11 December 2026. The per-domain seed rows and the
  correlation with the existing Charter service that this page held until
  [revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/capabilities-and-realisations.md) are in
  [the cartography record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/capabilities-and-realisations.md#existing-charter-correlation).
