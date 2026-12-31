---
title: "Candidate realisation: lifecycle interpretation and event-mediated execution"
description: One candidate way to realise coordination, a lifecycle interpreter with event-mediated execution, where it fits, and three structural choices for any realisation.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Architecture
kind: Explanation
tags: [candidate, realisation, lifecycle, events, intended-architecture]
related:
  - architecture/logical-architecture
  - architecture/invariants
  - architecture/domain/undertakings-and-coordination
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - architecture/domain/knowledge-establishment-and-guidance
  - architecture/domain/guidance-collaborations
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/architect-direction-2026-12-14-cartographers-compass
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
  - context/architect-answers-2026-12-21-keystone-reconciliation
  - context/architect-disposition-2026-12-30-execution-service
sidebar:
  order: 8
---

# Candidate realisation: lifecycle interpretation and event-mediated execution

*View: logical architecture (candidate realisation).*

This page describes one coherent way to realise the coordination of work.
The whole page is **Candidate**. The design fits coordination that follows a
reusable recipe and warrants a durable, replayable history. It is not
required for work to be undertaken, and nothing here is an obligation on
direct or lightly coordinated work. State machines and event-mediated
execution are candidate mechanisms, not foundations (**Decided**,
[ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md),
decision 1). The earlier commitment to event-mediated execution is not an
unconditional architectural requirement; event mediation remains a
candidate realisation (**Decided**,
[disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
section 3; [ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)).
"Candidate" does not mean "rejected": the design remains a good fit where
its conditions hold.

The page uses the design's own vocabulary: Mission, lifecycle, transition,
guard; the [glossary](../context/glossary.md) gives them. It describes no
existing software and defines no API, schema or message format.

## The design in brief

A **lifecycle interpreter** coordinates a Mission. It reads a Mission
definition, which a Mission Type supplies, and holds no knowledge of the
application domain. When a transition needs work, the interpreter does not
call a performer. It records an **execution request**, waits logically for a
correlated outcome, and judges that outcome against the definition's guards.
The **event record** is the authority for where the Mission stands; every
other view is derived from it. A Work Package may delegate its fulfilment to
a **child Mission**, coordinated in the same way.

```mermaid
sequenceDiagram
    autonumber
    actor A as Actor (human or agent)
    participant LI as Lifecycle interpreter
    participant CH as Charter
    participant EV as Event record
    participant PF as Performer

    A->>LI: Request progression
    LI->>CH: Which definition, guards, actions and evidence apply?
    CH-->>LI: Applicable definition
    LI->>EV: Record execution request
    EV-->>PF: Request (when an authorised performer takes it)
    PF->>EV: Correlated outcome, with origin and attribution
    EV-->>LI: Outcome as evidence
    LI->>LI: Evaluate evidence against guards
    alt Guards satisfied
        LI->>EV: Record progression
    else Refused
        LI-->>A: Refuse progression
    end
```

The diagram is logical. It names who decides and who records, not calls,
transports or process boundaries. The adaptation of the request to the
performer's native form is left out for brevity.

> Note, 21 December 2026: two points of this design are read with the
> [consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md)
> (**Decided**, confirmed first-hand). Keystone D8: the executor "maintains
> operational state" and owns the operational decision, and Events
> "validates record continuity, not transition legality"; *Wayfinder's reading:*
> "the event record is the authority for where the Mission stands" is read as the
> record of the progression facts the executor decided, not as an
> authority over lifecycle legality. Keystone D7: "A recorded executable
> definition may permit progression without a fresh Charter call if no
> applicable obligation requires one"; so steps 2 and 3 of the diagram
> are not a call on every progression. The current direction is on
> [definition-driven execution](./domain/operational-coordination.md#definition-driven-execution)
> and the D7 table on
> [contracts and the direction of adaptation](./logical-architecture.md#contracts-and-the-direction-of-adaptation).

## The lifecycle interpreter

The interpreter runs configuration-defined state machines. The lifecycle of
a Mission and the lifecycle of a Work Package are both configuration. The
interpreter does not know software-development phases, the names of states,
or a hierarchy of projects, epics and tasks. A nine-state software
Work Package lifecycle is a reference configuration, not interpreter
vocabulary. Stable execution semantics do not imply stable lifecycle
definitions.

- **Mission definition.** The configuration a recipe supplies: lifecycle,
  transition requirements, guards and assets.
- **Semantic floor.** The few meanings the interpreter fixes without knowing
  a state name: an initial state, terminality, a fulfilled or unfulfilled
  outcome, and pending transition execution kept apart from lifecycle
  state. This is the floor of the interpreter. The floor for work under any
  arrangement is the
  [shared work semantics](./domain/work-packages-and-execution.md#three-things-kept-apart).
  **Decided** ([rulings on executable lifecycles](../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md),
  ruling 3, as relayed and confirmed): "favour declared terminal
  outcomes, defined per lifecycle by its definition, over a universal
  liveness rule." So terminality is a meaning the floor fixes and a fact
  each definition declares; the interpreter does not infer endings by a
  rule of its own.
- **Boundary test.** A new Mission Type is introduced by configuration, and
  the interpreter is not modified.

*Example.* A writing Work Package asks to move on to review. Assets supplied
with the recipe run a spellcheck, formatting and a delivery validation. If
all pass, the Work Package moves to review. If one fails, progression is
refused and the reviewer is not troubled: the author finishes the job first.
Nothing already done is undone by the refusal. This is a lifecycle
definition with guards, not a writing-specific path through the interpreter.

Friction met while fitting a kind of work to the interpreter may point to an
invalid abstraction, not to a missing workaround.

**Decided**
([disposition of Operation Event Horizon](../context/architect-disposition-2026-12-17-event-horizon.md),
17 December 2026, D-1 and D-4):

- "A Mission Type specifies or references its applicable Work Package
  lifecycle definitions. Lifecycle definitions may constitute
  independently reusable intellectual material. Mission-level progression
  and Work Package progression need not share an identical state
  machine."
- "No universal lifecycle state vocabulary is mandated. Shared
  operational concepts such as completion, acceptance and cancellation
  may remain meaningful across different lifecycle definitions. This does
  not require identical state names, transitions, verification
  requirements or progression sequences. The incumbent software
  development lifecycle is one possible configuration, not a universal
  domain invariant."
- Keeping several copies of one transition table in step by generating
  them is "Rejected as the intended architectural direction … Our
  objective is to eliminate competing semantic authorities, not make
  their coexistence easier to maintain." Generated executable
  representations are not precluded "where they serve a genuinely
  authoritative definition", and no "new service, shared library or
  universal execution framework" is prescribed "without establishing its
  necessity" (D-6).

**Decided** ([agreed design of 17 December 2026](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md),
as relayed and confirmed): the interpreting and executing of transitions
is operational coordination's, "currently realised within Core/CLI". "If
state-transition management is later extracted from Core, prefer a
dedicated operational module. This is not a decision to create another
service." The full allocation, and what is ruled out, is on
[operational coordination](./domain/operational-coordination.md#transition-authority).
*Since 30 December 2026* a persistent operational execution service is the
intended direction, with Core's CLI as one of its consumers
([design article](../design/execution-domain-and-undertaking-custody.md);
[source record](../context/architect-disposition-2026-12-30-execution-service.md)).

That the interpreter is the mechanism stays a candidate realisation.
*Since 21 December 2026*, for Core's executor only, a non-preconfigured,
definition-driven state machine is the direction (**Decided**, [consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
Keystone D8, read with
[answer 4](../context/architect-answers-2026-12-21-keystone-reconciliation.md#4-d8-the-executor-judges-the-definitions-conditions)):
the executor judges only the definition's declared completion conditions,
and fulfilment of the Objective stays with the accountable party.
Elsewhere coordination stays mechanism-neutral (ADR-0005, decision 1),
and this page's event mediation stays a candidate. What
the research [observed](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-event-horizon/README.md)
of today's implementations against the boundary test is evidence, not
part of this design.

## Event-mediated execution

- The interpreter requests execution through the event record and waits
  *logically* for a correlated outcome. No thread is blocked, and the
  interpreter depends on no particular performer.
- Performers do the work and report outcomes. They do not advance lifecycle
  state. An outcome is evidence
  ([INV-09](./invariants.md#inv-09-outcomes-are-evidence-not-authority)).
- A refusal is explicit, and it does not imply that earlier effects are
  undone
  ([INV-06](./invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly)).
  A failed verification is not an infrastructure failure.
- **Event-mediated is not infrastructure.** It prescribes no new broker,
  queue, daemon or scheduler. Participants may work remotely,
  asynchronously or on demand.
- Recipes supply transition actions and verifications as assets. An
  execution may be a prompt instruction, a simple command or an elaborate
  executable in any language. Prompt templates stay thin: placeholder
  substitution and section aggregation, then adaptation to the performer.
  They are not a second coordination engine.
- No new scripting language or plugin ecosystem is introduced without
  demonstrated need.
- Closed, software-specific enumerations of state or topology are not
  frozen into contracts.
- Shared event semantics are reused for directly invoked and
  Mission-coordinated work wherever their meanings coincide (candidate
  direction of the commission of 11 December 2026).

## Event-derived progression

Within this design the event record is the authoritative account of how a
Mission progressed. It is authoritative as an account. That does not
make its keeper the judge of what may happen next: "Acceptance of an
event record is not an authorisation to change operational state"
(**Decided**,
[transition authority](./domain/operational-coordination.md#transition-authority)). Readouts, projections and status documents are derived
and do not become competing stores of state. That is this design's answer
to a general requirement: for each kind of operational information, one
representation is authoritative ([INV-03](./invariants.md)).

The design would have to provide what it relies on. None of it is assumed:

- the order and correlation of the facts recorded;
- how complete the record is expected to be, and a witness against which a
  missing or altered entry can be detected
  ([history integrity](./domain/guarantees.md#history-integrity));
- that a readout claims nothing about present validity or availability
  that the record does not support.

No history is claimed to detect its own truncation universally. Recovery by
replaying the record
holds only as far as those conditions hold.

## Recursion by child Mission

A Mission breaks intent into Work Packages. A Work Package may delegate its
fulfilment to a child Mission, to any depth, with no special entity for a
campaign, an epic or any other organisational level. The child's outcome is
evidence for the parent Work Package. It does not by itself fulfil it. The
mechanics are the same at every level; the representation need not be. The
general form, in which a Work Package delegates to a further pursuit however
that is coordinated, is on
[Work Packages and execution](./domain/work-packages-and-execution.md#decomposition-and-execution-arrangement).

## Its boundary

A boundary was drawn around this design under the name Mission Coordination.
It bounds lifecycle-governed coordination. It does not bound all operational
coordination, because a defined lifecycle is optional.

| Aspect | Content |
|---|---|
| Purpose | Enable participants to progress towards a shared objective according to a defined lifecycle, without prescribing the nature of their work. |
| Concepts it owns | Mission instance, lifecycle state, transition, pending transition, progression, child Mission. |
| Decision it alone makes | Whether and how a Mission may progress, according to its governing definition and the available evidence. |
| Messages in | Lifecycle definitions; transition requests; execution outcomes; authorised interventions. |
| Messages out | Execution requests; progression decisions; state change events; Mission outcomes. |
| Guarantees it would offer | Progression independent of the application domain. The governing lifecycle is respected. Mission state is recoverable. Transition decisions are consistent. No competing authority over progression. |
| Exclusions | It defines no domain-specific lifecycle, executes no domain task, prescribes no storage mechanism, owns no presentation and interprets no performer-specific instruction. |

Where a recipe declares named states, their meanings belong to whoever
defines the recipe. Where a running Mission currently stands belongs
semantically to coordination. Neither settles where anything is stored.

## Where it fits and where it does not

The four cases illustrate; they are not a classification of
[coordination arrangements](./domain/undertakings-and-coordination.md#coordination-arrangements).

| Arrangement | Fit |
|---|---|
| Mission-based coordination that follows a recipe, with several Work Packages, guards, and a need for durable history and recovery | Good. This is what the design was made for. |
| The same, with coordination records kept apart from the result | Workable, but the design's guarantees must be restated for separated places: no single act covers both, and partial success must be intelligible. |
| A Governed Operation: direct governed invocation of one piece of work | Poor. A lifecycle definition, a request record and a correlated outcome are more than the work needs. One lightweight record may hold all that is required. |
| Human-led or jointly held work, where people agree progress among themselves | Poor. Progress is not a sequence of guarded transitions, and no recipe need exist. |

Work may start in an arrangement where the design does not fit and later
warrant it. Moving to it must not restart the Undertaking or duplicate its
history
([progressive formalisation](./domain/undertakings-and-coordination.md#progressive-formalisation)).

## Git as the reference arrangement

The existing reference arrangement keeps results and coordination records in
Git. It gives versioning, good multi-user support and reuse without building
a distributed state-management system, and a single commit can cover records
that are kept together. Git is a tactical choice, not a requirement of the
domain
([INV-05](./invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement)).
Independence from a particular infrastructure is the direction; it is not a
commitment to build other providers now. Confirmed by the Architect on
29 November 2026, and kept here as a statement about this arrangement: a
configurable storage location never means untracked local files. In a
Git-backed deployment, coordination records are still committed and
pushed. *Since 25 December 2026* (**Decided**,
[persistence and checkout independence](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md#2-confirmed-reading-and-immediate-boundary)),
for the operational facts Events records: "Events owns persistence and its
filesystem structure", the deployment's configuration selects the
arrangement, and Core makes no status-specific Git commits. Where records are placed, and what
each placement can and cannot guarantee, is on
[placement, custody and recovery](./domain/placement-and-lifetimes.md#co-located-and-separated-arrangements).

## Three structural choices

**Candidate.** Three choices shape any realisation of the
[responsibilities](./logical-architecture.md#the-responsibilities), this
design or another. Each alternative is given with what it gives and costs.
None is preferred beyond the reasons given, none is decided, and none is a
cutover: existing mechanisms keep their operational authority
([ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)).
Statements about existing software are evidence from
[Operation First Assembly](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md).

**Where coordination records live.** The default is a separate product
decision
([worklist](../plans/open-decisions.md#the-default-placement-of-coordination-records)).
Only the first alternative has been observed.

| Alternative | Gives | Costs | Asks of the arrangement |
|---|---|---|---|
| Co-located on the lines that carry the product | One act for a contribution and its record. The product's history witnesses the record for free. | Bookkeeping in what an assessor reads. Writing a status fact is writing the Target. The record forks with every working copy, so exclusivity needs one line singled out. | Nothing new. An operation that moves several places still needs its own intent. |
| A line or namespace of its own in the same store | Review clarity. One line for all writers. The store's history still witnesses. | Nothing across the two is one act, so partial success is ordinary. Unpublished references do not travel between copies. | An operation intent or self-identifying contributions; "destination missing" told apart from "empty". |
| A separate store or service | Independent lifetimes; several Undertakings; products not kept in version control. | The integrity witness must be replaced. Reachability becomes a [fault](./arrangement-statements.md#faults-in-scope). Retiring the store is a retirement under [continued availability](./domain/guarantees.md#continued-availability). | All of the second, plus a declared witness and "unreachable is not empty". |

**One attempt record, or several.** The rule either way: an attempt
recorded under one arrangement can be referred to from another without
being copied or replayed
([Execution attempt](./domain/work-packages-and-execution.md#execution-attempt)).

| Alternative | Gives | Costs |
|---|---|---|
| One attempt identity carried on the facts that already exist | The smallest change and no new store. One derivation of who performed. | Two representations remain and every reader applies the join. Direct and Mission attempts still look different. |
| One record shape for every attempt, that of a direct operation | One reader and one listing of what is unfinished. Progressive formalisation by construction. | A Mission's taking-on and state annotations are re-expressed around it: a convergence with migration questions for existing records. |
| Attempt-like records that cannot be joined | No work. | Work and attempt cannot be told apart, and recovery cannot tell one attempt's effects from another's. Not credible. |

The first leaves the second reachable: the identity it introduces is what
the second would need.

**How a half-done operation is found without its performer.** The
[common condition](./domain/guarantees.md#the-common-condition) asks for
one of the first two; the arrangement says which.

| Alternative | Gives | Costs |
|---|---|---|
| Operation intent before the first effect, in the Coordination role | A successor finds everything in one place. Undo is possible, since the intent says what was expected and what will be left. | The Coordination role must be reachable before any effect. An intent can outlive its truth and needs discharge. |
| Self-identifying effects: each names its work and attempt | Works when the Coordination role cannot be reached. An orphan misleads nobody. | The successor asks every destination. Nothing says what was about to happen. Every contribution needs the convention. |
| Both, by class of operation | An attempt handing in its own contribution writes nothing extra. An operation on several places is recoverable. An effect that cannot be undone has two witnesses. | Two rules, and a judgement about which class an operation is in. |

## Charter realisations against the guidance responsibilities

Existing software and one publisher's content read against the responsibilities
R1 to R8 and the guarantees G-K1 to G-K15 on
[knowledge, establishment and guidance](./domain/knowledge-establishment-and-guidance.md)
and [collaborations around ways of working](./domain/guidance-collaborations.md).
**Candidate** throughout: a responsibility is not a component, and nothing here
transfers operational authority (ADR-0006). The evidence, at pinned revisions,
the realisations one by one and the consumer journeys are kept as research:
[Realisations of the Charter responsibilities](https://github.com/open-kitty/wayfinder/blob/main/docs/research/charter-realisations/README.md).
Marks: *read* is read in the repository at the pinned revision; *relayed* is
reported by another session and not read at source; *dated* is older research,
not re-checked. The readings (retain, adapt, compose, introduce) are advice on
the [evolutionary assessment](../handbook/evolutionary-assessment.md)
vocabulary.

### The intended product composition

**Decided** ([closeout decisions of 14 December 2026](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#6-q6--product-composition),
section 6, confirming the
[dispatch of the same day](../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-3-charters-conceptual-centre),
section 3, whose words are quoted). "Equivalent offerings, not identical implementations.
Preserve valuable intellectual content, intended capabilities and
deliberate user choices. Do not treat historical pack layouts,
distribution arrangements, activation mechanisms, resolution algorithms
or accidental defaults as successor requirements."

| Part | In the dispatch's words |
|---|---|
| Core CLI | "operational coordination and execution, consuming governance" |
| Charter | "registration, intellectual provision, governance establishment and contextual resolution" |
| Open Packs | "independently published and distributed intellectual offerings" |
| Spec Kitty aggregator | "product composition, service provisioning and initiation of offering registration" |

"Only the foundational pack is registered by default. Registering the
foundational pack and establishing an initial Charter are distinct
acts. The aggregator does not acquire ownership of the constituent
domains." This is a composition of products and not a domain map: the
domains are on the [domain hub](./domain/README.md#seven-concerns-correlated).
The aggregator's first technical realisation is delegated to
engineering: "Reuse existing machinery where useful. A new repository,
package or distribution architecture is not inherently required."

**Since 19 December 2026** (**Decided**,
[disposition](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md), section 2, and the
[answers of the same day](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md); proposed for a durable record in
[ADR-0011](../adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md)).
The table above is read with these, which the source record of
14 December cannot be edited to show:

- **The aggregator is the spec-kitty repository's second role**:
  "Composing and distributing the integrated Spec Kitty product
  offering" (C7), "a product-level responsibility, not an intrinsic
  responsibility of the Core execution engine". The Core CLI row is the
  repository's first role. Neither row gives the composed product what
  is being removed from Core.
- **Charter's own installation acquires and registers the foundation
  pack.** "Charter shall be independently installable and useful without
  Core." "The standard Charter installation journey should acquire and
  register the foundation pack by default." "Charter must remain capable
  of operating with alternative offerings or an initially empty
  catalogue" (B5). So "only the foundational pack is registered by
  default" is the default of Charter's standard journey. "Registration is
  distinct from governance establishment and activation" (B5). The
  [installer-placement ruling of 18 December](../context/architect-ruling-2026-12-18-installer-placement.md) said the same, and is
  recorded with these qualifications.
- **Product composition may start registration, and is not the only
  way.** "Product composition may initiate offering registration through
  Charter's supported capabilities. It is not the exclusive means of
  doing so" (B5). The aggregator's "initiation of offering registration"
  (14 December) is thus refined, not withdrawn. "Composition should use
  the supported interfaces and provisioning capabilities of the
  participating systems rather than reproduce their internal
  responsibilities"; there is no second provisioning path (Q5).
- **First-start provisioning may be configured.** "The standard
  distribution may configure foundation-pack registration on first
  startup, provided this does not become an intrinsic requirement of the
  Charter service. Do not silently overwrite an established catalogue,
  impose compulsory offerings or introduce uncontrolled upgrades of
  registered content." "The precise implementation remains a
  solution-design decision" (B6).
- **What composition consists of is open**: "installation scripts,
  distribution manifests, documentation and agent-assisted guidance" at
  first, and "A dedicated application or installer may emerge when
  justified by consumer needs". "No compulsory central runtime
  orchestrator is implied." A declarative record of component releases
  qualified together "is desirable for composed product offerings", and
  "not a mandatory artefact for every Core CLI release, nor a new
  prerequisite for 4.0.0" (C8).
- **Service artefacts.** "Do not acquire, pin or bundle service
  artefacts without an established consumer need" (A3); "Do not
  categorically prohibit distribution of JARs, native executables or
  other service artefacts" (E). How Core 4.0.0 meets its release
  boundary on distribution is Core issue 8363's question, and is not
  answered here.

The four responsibilities and the five distinctions the disposition asks
for are on the
[logical architecture](./logical-architecture.md#composition-provisioning-operation-and-consumption).

### What carries the responsibilities today

| Responsibility | Carried today by | Reading |
|---|---|---|
| **R1 Authoring and maintaining** | Pack authors in Open Packs, and any organisation for its own packs. 19 packs, all for software work (*read*); a practice's purpose, applicability and remedies sit partly in relationship reasons and prose nothing evaluates (*relayed*) | **Adapt**, in content: a practice should be understood from itself |
| **R2 Representing and offering** | The pack form (schemas owned by Charter), Open Packs as one publisher, registration in the Charter service. No released version of either pairing (*read*) | **Retain** the division. **Adapt**: a named, paired release. *Since 21 December 2026* (**Decided**, Keystone D3 and rulings Q2 and C, [composing packs](./domain/knowledge-establishment-and-guidance.md#composing-packs)): whole-pack registration is the default write and granular edits stay for authoring and hotfixes; registering a conforming offering needs no reclassification, and built-in, organisational and personal designations decide nothing |
| **R3 Discovering and assessing** | Pack files and generated pack pages; the service's offering reads (*read*) | **Retain**; R1 limits it |
| **R4 Selecting and composing** | Presets in packs; a consumer's interview; a dry run of a write (Charter ADR-0081, *read*). No selection apart from its activation (*dated*, *relayed*) | **Compose**: a dry run with the tension read gives the consequences of a selection (X-75) |
| **R5 Adopting** | Activation management in the Charter service, as intended authority (Charter ADR-0084, *read*); Core's activation ledger, as operational authority today (*relayed*). No decider or basis on an activation, no history of one (*read*, *relayed*): G-K3 is not yet served; G-K11 is, by ADR-0084 | **Retain** as intended authority. **Introduce**: a stated decider and basis; the record's own history. No operational authority moves |
| **R6 Resolving** | Deterministic resolution in the Charter service; Core's own resolution, operationally. The code reads only its arguments; the register and pack store enter through two ports (*relayed*). Keyed by Mission Type and action (*read*). A proposed revision answers the same walk for any combination of Mission Type, action, profile and environment, none required, and keeps the keyed read as an entry point to it (evidence: spec-kitty-charter `docs/adr/0088-a-charter-is-consulted-without-a-mission.md` at `b04bc71`, *Proposed*) | **Retain** the mechanism, deterministic resolution, but not its level-based precedence or floor: *since 21 December 2026* those are incumbent, not intended (**Decided**, Keystone ruling Q1 and rulings A and B, [composing packs](./domain/knowledge-establishment-and-guidance.md#composing-packs); Charter implements them). **Adapt** what the question may state, so that no Mission Type is needed ([Operation Open Door](../context/architect-direction-2026-12-15-operation-open-door.md), **Decided**), and what the answer says of each item. **Introduce**: a way to resolve without the register |
| **R7 Keeping history intelligible** | A revision and a fingerprint on each answer; digests and source references per pack (*read*). The fingerprint does not name its inputs, and a superseded revision is not retrievable (*relayed*; Charter ADR-0085 names the gap) | **Retain** the witnesses. **Introduce**, minimally: an honest answer to "what did this reference name?"; no mechanism chosen. *Since 21 December 2026* (**Decided**, [ruling C](../context/architect-rulings-2026-12-21-keystone-gaps.md)): a locally modified pack does not pass as an unchanged release ("modified since registered", derived on read, with restoring the release allowed, is Charter's realisation); proving that a pack is the upstream release (#773's digest) waits. Keystone ruling Q8 adds the authored-against version of dependent material, kept apart from the permitted range and the selected revision |
| **R8 Using what applies** | Generated clients, Core, a person reading. A Java client generated from the published contract (*read*); Core does not consume the service (*relayed*) | Per consumer, in the research page |
| *Delivering guidance to the performer* | Profile selection and model recommendation in the Charter service (*read*). The service serves a step's prompt and the fragments that fill its slots and does not render them: "The charter serves it and does not render" (spec-kitty-charter `contracts/charter/schemas/EffectiveStepPrompt.yaml` at `914d0e6`, *read*). Rendering is a consumer's. Corrected on 13 December 2026: this row had placed prompt rendering in the service. In Core, a provider model writes native commands and skills for 17 harnesses, instruction or rules files for 13 of them, native agent definitions for five and plugin bundles for four; six of fourteen consumer commands are shims to the command line, and projected agent profiles carry a name, a description, roles, purpose and focus only (*relayed*: a research agent's static reading of `open-kitty/spec-kitty` at `341cb19158` on 16 December 2026, partly re-read by the session that reported it: [Operation Native Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/README.md)) | **Retain** the separation from the neutral answer, and the mechanism that knows each harness. Shims and pointers are legitimate (D2). **Adapt** where mediation is compulsory without need: what is delivered should be usable without the coordinating command line where a contributor can consume the capability directly, in proportion, and say what it left out (D4) ([harness adaptation](./logical-architecture.md#harness-adaptation)). Preparing, provisioning and composing may share an implementation (D3); product composition is not thereby Core's, and is not a responsibility of the Core execution engine ([disposition of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md)). The bounds are **Decided** ([disposition of 16 December 2026](../context/architect-disposition-2026-12-16-native-kitty.md)); the assessment is a reading, not a decision |

*Since 21 December 2026* three rows describe an earlier state (*read* on 29
December). **R5 and R6:** Core's `main` holds no activation ledger and no
governance resolution of its own
([Core pull request 8393](https://github.com/open-kitty/spec-kitty/pull/8393)).
**R8:** Core consumes Charter through its generated client. A project that
names no Charter activation runs ungoverned; one that names an activation gets
nothing local in place of Charter's answer. Core's latest published release candidate,
4.0.0rc9, predates that change. **R6** also calls Charter's ADR-0088
*Proposed*; it was accepted on 16 December 2026.

### What is a consumer's own

**Candidate.** Mechanisms that belong to a consumer, the need behind each, and
how the intended design meets the need without placing the mechanism in the
provider.

| A consumer's mechanism | The need behind it | Met by |
|---|---|---|
| A local file as the authority for what is in force | Offline work; recovery | A copy that names its revision (G-K11) |
| A service lifecycle owned by the consumer's launcher | An answer where the work is | Any arrangement the deployer chooses (**Decided**) |
| The consumer's state and step names as fixed vocabulary | A recipe the consumer can follow | The recipe states them, as content |
| Fixed guard names | A recipe can require a check | The recipe names a check; whoever follows it binds it |
| "Everything applies" where nothing was selected | A useful start with no decisions | A named, deliberately small starting selection; the default is an [open policy point](../plans/open-decisions.md#how-expectations-from-several-contexts-combine) |
| The consumer's file layout | Interchange | Alignment of content, not of file shape |

### Evolutionary alternatives

*Direction, as relayed* (the Architect's delegate's debriefs of 12 December
2026). Two tracks do not wait for each other: a working tool for existing users,
and an intended architecture that evolves Charter and Open Packs on their own.
Charter "is currently unwired and pre-stabilisation"; "Backwards compatibility
with earlier RCs is not a present architectural requirement". Integration is a
transfer: "Do not permanently run duplicate governance authorities." That
governance entanglement impedes the tool's evolution is "a working hypothesis,
not established causation". *Since 21 December 2026*, "capability before
integration" is **superseded** by the one evolving product line and by Charter
integration gating Core 4.0.0 (**Decided**, [the Architect's answer 7](../context/architect-answers-2026-12-21-keystone-reconciliation.md#7-the-40-line-keeps-its-own-track-and-capability-before-integration-are-superseded)); this
paragraph is kept as the direction of its day.

**Decided** ([the Architect's revised rulings of 12 December 2026](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#6-integration-preparation), section 6, E7-D4, labelled E-D4 on the earlier sheet): "Retire the proxy/shadow
approach as the intended target architecture. This does not prohibit
justified temporary transition mechanisms."
*Since 21 December 2026*, Keystone ruling Q5 and D7 (**Decided**, [consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md)):
"Prefer not to allow workarounds and failover mechanics"; a narrow
temporary adaptation "may be justified by demonstrated necessity and
utility", preserves the provider's authority, identifies the actual defect
and is retired when a corrected release is adopted, and "does not
authorise a second implementation of applicability, standing, combination
or validation". No shadow resolver or fallback governance engine.
*Since 21 December 2026* (**Decided**, [the Architect's answer 6](../context/architect-answers-2026-12-21-keystone-reconciliation.md#6-keystone-ruling-q5-bounds-e7-d4)):
Q5 bounds E7-D4. "Any temporary transition mechanism around Charter is
held to Q5's conditions"; E7-D4's text above is kept as the ruling of its
day
([correct the provider](./logical-architecture.md#correct-the-provider-do-not-rebuild-it)).
The revised rulings also
refine N1: "Preserve reviewable and attributable governance changes,
including the Git-based PR-review journey. Distinguish proposals,
established governance and historical evidence. A committed export is a
promising realisation, not a universal domain requirement." They add:
"Core integration remains a later coherent undertaking."

Six alternatives for how the collaborations could come into use, none ratified.
One consumer usefully asking what applies needs no decision about meaning; a
full transfer of operational responsibility needs most of the open decisions and
the Architect's authorisation. The release planning assumption is unchanged. *Since 19 December 2026*,
"Successful Charter integration is a release gate for Core 4.0.0" (answer A2
of the [provisioning answers](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md)).

| | Alternative | Gives | Costs |
|---|---|---|---|
| AA-1 | **Content first.** People and agents read the material and a rendered selection | Use with no service | No narrowing, force or change notice |
| AA-2 | **New work first.** Used by work with no governance mechanism to displace | One authority per piece of work | Says little about existing coordinated work |
| AA-3 | **Read beside.** A consumer asks and records the reference while following its own engine | The reference appears early | Two answers for one piece of work; no natural end |
| AA-4 | **By kind of content.** Some kinds from the capability, others from the consumer's ledger | Early dependence at low stakes | "What applies" assembled from two sources |
| AA-5 | **One transfer.** Authority moves once, at a release boundary | No coexistence | Late feedback; everything true at once |
| AA-6 | **By responsibility.** Resolution first, against a document the consumer supplies; the record later | One authority per fact throughout | Needs a single place on the consumer's side where resolution is asked, and a read on the provider's side that stores nothing (today a stored document becomes the record, by ADR-0084) |

Interpretation, not ratified. A proxy or shadow beside the consumer's own engine
is AA-3 in standing form: retired as a target by decision, not prohibited as a
bounded transition (since 21 December 2026, only within the conditions
Keystone ruling Q5 sets for any temporary transition mechanism around
Charter: **Decided**, answer 6, above). AA-1 and AA-2 are what "independently useful and qualified"
asks for first; AA-5, executed in increments, is the shape the direction gives
to integration; AA-4 and AA-6 are ways of cutting increments. AA-6 was first
proposed on a relayed reading of Core that has since been corrected, and is
dearer than it first appeared. The choice for existing work is the open "initial
integration responsibility and transitional activation arrangement"; the six are
set out with their trade-offs and thresholds in the
[research page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/charter-realisations/README.md).

## Open design questions

These are questions about this mechanism. They are left to solution design
and are not on the
[worklist](../plans/open-decisions.md#left-to-solution-design) one by one.

- **The floor.** Dependency satisfaction, cancellation, child fulfilment and
  the prevention of cycles.
- **Request and outcome.** Correlation, duplicate delivery, concurrent
  requests, durable requests, retries, side effects, cancellation, recovery,
  and what makes a report count as evidence.
- **Transitions.** How far a transition is atomic, given that no placement
  gives universal atomicity; where guard evaluation starts and stops.
- **Definitions.** How running work is deliberately moved to another
  definition: the mechanism and the compatibility mapping. That it otherwise
  keeps the definition recorded when it was established is **Decided**
  ([work in flight](../plans/open-decisions.md#whether-work-in-flight-keeps-its-definition)).
- **Delegation.** Identity, authority, failure propagation and acceptance
  between a parent Work Package and a child Mission.
- **Readout.** What a neutral readout of state contains, and whether it
  covers recursive relationships.
- **Vocabulary.** Whether "Mission instance" differs from "Mission"; whether
  a "Mission outcome" is a report, a verdict or a deliverable; one name for
  pending transition execution; in which sense the boundary "owns"
  progression while the record holds it; how its candidate guarantees relate
  to the [invariants](./invariants.md).

## Sources

- [Disposition of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md),
  section 2, and the [answers of the same day](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), B5, B6, C7, C8, A3
  and E: the spec-kitty repository's two roles, Charter's own
  provisioning and registration of the foundation pack, and the
  realisation of composition left open.
- [Dispatch of 14 December 2026, "Charter's conceptual centre"](../context/architect-direction-2026-12-14-cartographers-compass.md#supplement-3-charters-conceptual-centre),
  section 3: the intended product composition and "equivalent offerings,
  not identical implementations".
- [Disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md),
  Decision 1, and
  [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md):
  the standing of these mechanisms.
- [Operation First Assembly](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md):
  the three structural choices and their evidence.
- [Inception brief](../context/inception-brief.md) and
  [inception dossier](../context/inception-dossier.md), sections 04 to 06:
  the design's origin.
- [Strategic domain proposal](../context/strategic-domain-proposal.md),
  section 5: the Mission Coordination canvas.
- [The Architect's response of 29 November 2026](../context/architect-response-2026-11-29-strategic-design.md):
  the ruling on declared states and current state.
- The design as first described, with the Architect's confirmations of
  29 November to 1 December 2026, kept as written:
  [coordination semantics](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md),
  [the Mission Coordination canvas](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md)
  and the
  [logical architecture](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/logical-architecture.md)
  of that date.
