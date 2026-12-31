---
title: Glossary
description: One current definition for each term Wayfinder uses, with the page where the concept is described and the words that carry more than one sense.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Context
kind: Glossary
tags: [glossary, terminology]
related:
  - architecture/domain
  - architecture/domain/undertakings-and-coordination
  - context/architect-direction-2026-12-16-open-door-reconciliation
  - context/delegate-response-2026-12-16-saving-grace-sg6
  - architecture/domain/work-packages-and-execution
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/charter-domain
  - architecture/logical-architecture
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/architect-disposition-2026-12-11-clear-deck
  - context/architect-answers-2026-12-12-first-assembly
  - context/architect-direction-2026-12-12-sense-making-and-charter-boundary
  - context/sense-making-meta-model
  - architecture/domain/knowledge-establishment-and-guidance
  - context/architect-direction-2026-12-11-untangled-kitty-baseline
  - context/untangled-kitty-acceptance-material-2026-12-11
  - context/methodology
  - handbook/evolutionary-assessment
  - plans/open-decisions
  - plans/research-programme
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - context/architect-direction-2026-12-14-cartographers-compass
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
  - context/architect-handover-2026-12-21-keystone-consolidated
  - context/architect-rulings-2026-12-21-keystone-gaps
  - context/architect-answers-2026-12-21-keystone-reconciliation
---

# Glossary

One current definition for each term these pages use. An entry gives the
meaning in a sentence or two and links the page where the concept is
described. That page, not this one, explains it.

How to read an entry:

- **Decided** marks a meaning the Architect has decided or approved as
  direction. The sources are the
  [disposition of 11 December 2026](./architect-disposition-2026-12-11-hidden-treasure.md)
  and the
  [Undertaking decision](./architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking)
  of the same day, the
  [disposition of Operation Clear Deck](./architect-disposition-2026-12-11-clear-deck.md)
  and the
  [answers of 12 December 2026](./architect-answers-2026-12-12-first-assembly.md).
- *Candidate* marks a meaning that is proposed and not decided. This
  includes the vocabulary of candidate realisations.
- An entry with neither mark is a working term used in its plain sense.
- Where a matter is open, the entry links the
  [worklist](../plans/open-decisions.md) and does not explain it.
- "Earlier:" gives a name or wording a reader may still meet in older
  records. It has no current authority.

Nothing here is ratified by being listed. Research vocabulary is not part
of any domain's language because it appears on this page. The design
qualities (D-01 to D-27), semantic invariants (I-01 to I-08) and journeys
(UJ-01 to UJ-17) are cited by identifier; they are listed on
[qualities, invariants and guarantees](../architecture/domain/guarantees.md)
and [representative scenarios](../architecture/domain/scenarios.md).
Other identifiers repeat across registers (D5, Q5, R-1, K4 and more):
always name the register, as the rows under
[identifiers that look alike](#identifiers-that-look-alike) say.

## Coordination

Described on
[undertakings and coordination](../architecture/domain/undertakings-and-coordination.md)
and
[Work Packages and execution](../architecture/domain/work-packages-and-execution.md).

| Term | Meaning |
|---|---|
| **Goal** | A statement of desired direction, such as "a safer workplace". It is not an Objective: a direction is followed, an Objective can be reached. See [strategic coordination](../architecture/domain/strategic-coordination.md). |
| **Objective** | An intended outcome. It stands above the Undertakings that pursue it: one Objective may motivate several, and it can remain when one of them ends. See [Objective and Undertaking](../architecture/domain/undertakings-and-coordination.md#objective-and-undertaking). |
| **Undertaking** | "An Undertaking represents the pursuit of an objective within an established scope." It is identifiable and referenceable. Its objective, scope and operational arrangements may evolve through legitimate operations, and authorised actors determine whether to amend an existing Undertaking or establish another. It is independent of its coordination arrangement. **Decided.** One establishes an Undertaking. Earlier: "Mission", when that word named every committed pursuit; "commissioning a Mission". See [Objective and Undertaking](../architecture/domain/undertakings-and-coordination.md#objective-and-undertaking); what falls to whoever answers for one has a [Candidate answer](../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result). |
| **Project** | A context in which related Objectives and Undertakings are situated. Lower-case "project" elsewhere names a scope, for example the scope at which the Charter service records an Active Charter. |
| **coordination arrangement** | The way one Undertaking is organised and carried through: who coordinates, how work is divided and how far it is planned and recorded. Two arrangements are named, a Mission and a Governed Operation. They are examples, not a partition, and other arrangements are legitimate. **Decided.** Not "mode". See [coordination arrangements](../architecture/domain/undertakings-and-coordination.md#coordination-arrangements). |
| **Mission** | The arrangement of Mission-based coordination: coordinated pursuit of an Objective, typically across several Work Packages, whether led by a person, by an agent or by a recipe. It need not follow a recipe or involve several actors. *Candidate* description; the reference attaches no obligation to the name, and governance implications remain open. Earlier: every committed pursuit, which is now the Undertaking. |
| **Governed Operation** | The arrangement of direct governed invocation: work is invoked directly, under the governance that applies to it, without further coordination being set up. The work invoked is a Work Package and its performance an Execution attempt, as in any arrangement. The name is kept by the Architect's answer of 11 December 2026; the description is a *Candidate*, and the reference attaches no obligation to the name. The existing tool's "Op" is that tool's term for a directly invoked, recorded act. It is an implementation term and not this definition. |
| **Mission Type** | A reusable coordination recipe: knowledge about how work of some kind may be organised. It may inform any arrangement and is never a prerequisite for undertaking work, nor for asking what applies to it: a Mission Type and its step are contextual inputs to that question ([consulting a Charter](../architecture/domain/charter-domain.md#consulting-a-charter-with-or-without-an-undertaking)). Whether a recipe is available, recommended or required is for applicable governance. "Recipe" is the plain synonym and Charter's word. **Decided.** Earlier: a configuration of lifecycle definitions, guards and assets; that content is now what a Mission Type's [executable definition](#charter-and-its-content) carries, which Keystone D8 calls an "undertaking definition" (**Decided**, [answers of 21 December 2026](./architect-answers-2026-12-21-keystone-reconciliation.md#4-d8-the-executor-judges-the-definitions-conditions)). See [Mission Types](../architecture/domain/undertakings-and-coordination.md#mission-types); how binding parts of a recipe are told from advisory ones is [open](../plans/open-decisions.md#recipes-and-binding-governance-in-charter). |
| **progressive formalisation** | Adding coordination structure to work already under way, without unnecessarily restarting the Undertaking or duplicating its history. **Decided.** See [progressive formalisation](../architecture/domain/undertakings-and-coordination.md#progressive-formalisation). |
| **Work Package** | A coherent unit of intended work: its intent, expected outcome, relevant inputs, constraints and applicable expectations. It may exist before it is allocated or begun, and it survives interruption, reassignment and further attempts. Its size is not predefined. **Decided.** Earlier: "a unit of work inside a Mission". See [Work Package](../architecture/domain/work-packages-and-execution.md#work-package). |
| **Execution attempt** | One occurrence of performing a Work Package: who took part, in what operational and governance context, how it progressed, how it ended and what evidence it left. Several attempts may serve one Work Package. **Decided.** See [Execution attempt](../architecture/domain/work-packages-and-execution.md#execution-attempt). |
| **Contribution** | What performing work produces, as an identifiable thing: an artefact, a finding, a decision. It stays intelligible apart from the environment that produced it. **Decided.** "Result" is an ordinary word for the same; "outcome" is how an attempt ended. See [Contribution and disposition](../architecture/domain/work-packages-and-execution.md#contribution-and-disposition). |
| **disposition** | What is decided about a Contribution: its assessment, acceptance, incorporation, publication and preservation. Each is a separate decision and none is a mandatory stage. **Decided.** |
| **acceptance** | The decision to take a Contribution as the result of the work, by someone entitled to accept. Assessment, judging whether it meets what was asked, may precede it and is not the same thing. It does not establish incorporation. *Candidate:* an acceptance names the content it accepts and the basis of the acceptor's authority; see [the basis of an acceptance](../architecture/domain/organisational-domain.md#the-basis-of-an-acceptance). |
| **incorporation** | Making a Contribution part of the result it belongs to, at its Target destination. A separate acceptance step is not required where the context does not call for one. *Candidate:* the decision is coordination's, the operation is performed work and the effect on the Target is applied by its custodian; see [incorporation in three parts](../architecture/domain/placement-and-lifetimes.md#incorporation-in-three-parts). It does not establish that a resource may be retired. Earlier: "integration", "consolidation". |
| **endings** | What ended is always said. An attempt ends interrupted, unsuccessful or finished as reported. A Contribution is accepted, not accepted or not selected. A Work Package is complete or abandoned. An Undertaking is fulfilled or ends unfulfilled. None is inferred from another. See [endings and what follows](../architecture/domain/work-packages-and-execution.md#endings-and-what-follows). |
| **fulfilment** | Whether an Undertaking achieved its Objective under the applicable acceptance conditions. The end of a pursuit does not establish it (I-01). It stays with the accountable party: an executor judges only the completion conditions an executable definition declares, which Keystone D8 calls "fulfilment conditions" (**Decided**, [answers of 21 December 2026](./architect-answers-2026-12-21-keystone-reconciliation.md#4-d8-the-executor-judges-the-definitions-conditions)). See [definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution). |
| **interruption** | An attempt, or an operation, stops before it finishes. It leaves the intended work standing and must leave what happened intelligible. Of work: [endings and what follows](../architecture/domain/work-packages-and-execution.md#endings-and-what-follows). Of an operation: [partial success, reconciliation and recovery](../architecture/domain/placement-and-lifetimes.md#partial-success-reconciliation-and-recovery). |
| **refusal** | An actor or an operation declines to act and says why. When work is refused, no attempt began. A refusal is an explicit answer, not a failure to respond. Silence is not a refusal: it establishes nothing (**Decided**). What remains open is on the [worklist](../plans/open-decisions.md#refusal-lapse-and-concurrent-attempts). |
| **takeover** | Ending someone else's attempt. It is an explicit, attributed decision by whoever allocated the work, else the accountable party; the ended attempt's late effects are refused or arrive as conflict, never as progress (**Decided**). *Candidate:* what becomes of the work is decided by whoever coordinates; replacing a coordinator is the same act one level up. See [silence, takeover and exclusivity](../architecture/domain/work-packages-and-execution.md#silence-takeover-and-exclusivity). |
| **attempt standing** | Whether an attempt is still current, as a returning performer asks it: *current*, *ended* (how and by whom) or *not established*. *Candidate.* See [silence, takeover and exclusivity](../architecture/domain/work-packages-and-execution.md#silence-takeover-and-exclusivity). |
| **dependency** | A need one piece of work has of another. Two kinds matter: ordering (this waits for that) and availability (this needs that to exist and stay available). See [dependencies](../architecture/domain/work-packages-and-execution.md#dependencies). |
| **need**, **hold** | The two sides of an availability dependency, two facts with two authors. The need is the dependent's: what its work requires, from whom, on what conditions. The hold is the custodian's undertaking to keep a named thing available, given when it answers *held*; from then the dependency is established. *Candidate.* See [dependencies](../architecture/domain/work-packages-and-execution.md#dependencies). |
| **Task** | How a performer divides its own Work Package. It changes nothing for anyone else and is not used as a term of the reference. |
| **Lane** | An optional grouping of sequential work in an execution arrangement. It is not a unit of work identity, of contribution ownership or of retirement authority. In evidence about the existing tool the word also names a status of a work package and a branch or environment. |
| **Campaign** | A name some give to a large Undertaking whose Work Packages each delegate their fulfilment to a further pursuit. The name is presentation, not a required layer. |
| **delegated pursuit** | The pursuit to which a Work Package delegates its fulfilment, however coordinated. Its ending is evidence for the parent, not the parent's fulfilment. Earlier: "child Mission". |
| **progression** | How intended work, or its coordination, moves on. Work progression and the progression of an actor's session are different things. A record of progression is not by that fact complete or authoritative. |

## Placement, custody and recovery

Described on
[placement, custody and recovery](../architecture/domain/placement-and-lifetimes.md).

| Term | Meaning |
|---|---|
| **placement roles** | The three logical destinations below. They are roles, independent of physical placement, execution topology and storage, and need not be separate repositories, branches, workspaces or stores. **Decided.** See [placement roles](../architecture/domain/placement-and-lifetimes.md#placement-roles); the default placement is a product decision and is [open](../plans/open-decisions.md#the-default-placement-of-coordination-records). |
| **Target destination** | Where incorporated work belongs. Work with nothing to incorporate, such as research or a selection, may have none. **Decided.** |
| **Contribution destination** | Where allocated work is performed or recorded. **Decided.** |
| **Coordination destination** | Where coordination information is maintained. **Decided.** |
| **co-located arrangement**, **separated arrangement** | The roles share one place, or have places of their own. Co-location may allow certain changes to be kept atomically; separation may give clearer review and independent lifetimes. Neither gives universal atomicity. **Decided.** See [co-located and separated arrangements](../architecture/domain/placement-and-lifetimes.md#co-located-and-separated-arrangements). |
| **custody** | Holding a Contribution or result so that it can be found, identified and relied on: what exists, where, in whose keeping and whether it is still available. Seated in the work-context concern (**Decided**, [disposition of Operation Clear Deck](./architect-disposition-2026-12-11-clear-deck.md), section 2.3), and distinct from the recording and preservation of operational facts. Whether custody covers the records of the Coordination destination is left between two *Candidate* readings, [for the first implementation to test](../plans/open-decisions.md#custody-the-operational-record-and-the-coordination-destination). See [custody and continued availability](../architecture/domain/placement-and-lifetimes.md#custody-and-continued-availability). |
| **continued availability** | An established dependency is kept available until it is discharged, transferred, substituted or otherwise legitimately resolved. It is not indefinite retention of every original resource. **Decided** as direction. See [the guarantee](../architecture/domain/guarantees.md#continued-availability). |
| **undertaking custody** | Keeping and answering for the authored material of an Undertaking, such as its specification and plan. A grouping inside the work-context seat, beside custody of results and places to work; no domain of its own. It uses the Undertaking's own identity, not `mission_id`, and the facts of coordination and Events stay authoritative over the documents. **Decided** ([answers of 28 December 2026](./architect-answers-2026-12-28-left-luggage.md)); the first sentence is this glossary's wording (*Candidate*). |
| **established dependency** | A dependency that has an identifiable dependent, an identifiable provider or responsible party, an intelligible description of what must remain available, and conditions under which it is satisfied, transferred, substituted or discharged (**Decided**, [disposition of Operation Clear Deck](./architect-disposition-2026-12-11-clear-deck.md), section 2.4). Only an established dependency can be preserved; a need nobody stated is unprotected. No universal registry or declaration ceremony is implied. *Candidate:* the provider is the custodian that gave the hold; see **need**, **hold** under [coordination](#coordination). |
| **discharged**, **transferred**, **substituted**, **resolved** | The legitimate ends of an established dependency: the need is over; another party now keeps it; something equivalent takes the place of the original; or the parties settle it otherwise. |
| **retirement** | Taking a resource out of use. Incorporation does not by itself permit it (I-04), and it does not extinguish an outstanding need. See [retirement and deletion](../architecture/domain/placement-and-lifetimes.md#retirement-and-deletion). |
| **deletion** | Destroying a resource. It is a separate act from retirement, with its own authority. |
| **partial success** | Some effects of an operation were accomplished and others are outstanding. It must be intelligible and recoverable within the supported operational context: the two are told apart, and success is not claimed for the whole. **Decided.** See [partial success, reconciliation and recovery](../architecture/domain/placement-and-lifetimes.md#partial-success-reconciliation-and-recovery). |
| **reconciliation** | Establishing, after partial success or concurrent change, what each destination now holds and what is still owed, and settling the difference. Where judgement is needed, the conflict is surfaced to whoever may decide. |
| **recovery** | Carrying on from an interrupted or partly successful state to a legitimate one. It must not silently duplicate, overwrite or reverse independent work. **Decided.** |
| **silent overwrite** | Replacing an independent Contribution without detection, refusal or notice. See [the guarantee](../architecture/domain/guarantees.md#protection-against-silent-overwrite). |
| **replacement report** | What a supported operation owes when it, or a reconciliation it asked for, replaced content: a report of what it replaced to whoever holds that work's disposition (**Decided**). *Candidate:* it says what, where, by what and in which operation, and it is available only where the content can be attributed to an accepted contribution. See [the guarantee](../architecture/domain/guarantees.md#protection-against-silent-overwrite). |
| **operation intent** | What an operation that moves another place, or touches others' work, keeps before its first effect: which operation, for which work, by whom, and per place what it expects to find and will leave. An outstanding obligation until discharged. *Candidate.* See [two classes of operation](../architecture/domain/placement-and-lifetimes.md#two-classes-of-operation). |
| **presence** | Whether named accepted content is in a named result now, asked of custody: *present as accepted*, *changed since*, *absent* or *not established*, each with its basis and moment. *Candidate.* See [presence](../architecture/domain/placement-and-lifetimes.md#presence). |
| **author** | Whose statement a fact is, and so who has authority over what it means. *Candidate.* See [author, holder, keeper, witness](../architecture/domain/information-ownership.md#author-holder-keeper-witness). |
| **holder** | For an obligation, who is to see it resolved. A role, not a person or a sitting: when a coordinator is replaced, the successor holds what is open. *Candidate.* See [author, holder, keeper, witness](../architecture/domain/information-ownership.md#author-holder-keeper-witness). |
| **keeper** | Who preserves a fact and answers for what was recorded. Who keeps the Coordination destination's records has two readings, both *Candidate*. The keeper does not acquire the meaning. See [who keeps coordination records](../architecture/domain/information-ownership.md#who-keeps-coordination-records). |
| **witness** | What a fact can be checked against. It is independent of the record, or the arrangement says it is not. *Candidate.* See [author, holder, keeper, witness](../architecture/domain/information-ownership.md#author-holder-keeper-witness). |
| **disposition holder** | The party entitled to decide whether a Contribution is accepted, not accepted or not selected, as "who may decide" establishes. An actor, not one of the ten responsibilities. *Candidate.* See [who is the authority for what](../architecture/domain/information-ownership.md#who-is-the-authority-for-what). |
| **recovery actor** | A named actor that takes up half-done work and records only what the destinations witness. It reports neither completion nor acceptance on the first performer's behalf. *Candidate.* See [recovery by witness](../architecture/domain/placement-and-lifetimes.md#recovery-by-witness). |
| **incorporating party** | A coordinator, a performer or a tool acting for one, who performs the incorporation operation. It owes the operation intent, any reconciliation, the replacement report, a record per contribution and an honest outcome. *Candidate.* See [incorporation in three parts](../architecture/domain/placement-and-lifetimes.md#incorporation-in-three-parts). |
| **conditional effect** | An effect that custody applies only if the place is as the operation expected, and otherwise refuses. *Candidate.* See [incorporation in three parts](../architecture/domain/placement-and-lifetimes.md#incorporation-in-three-parts). |
| **arrangement statement** | A short statement, written once for each arrangement a product supports, of what it provides: places and roles, what it detects, witnesses, taking-on, intents, faults and what it does not protect. Documentation, not a gate. *Candidate.* See [arrangement statements](../architecture/arrangement-statements.md#what-an-arrangement-declares). |
| **Workspace** | The context and resources for execution, isolation and collaboration. A Git worktree is one realisation, not the concern. *Candidate.* |

## Responsibility and authority

Described on the
[organisational and accountability domain](../architecture/domain/organisational-domain.md#who-answers-who-decides-who-acts).
The distinctions are **Decided**; the wording of each line is this page's.

| Term | Meaning |
|---|---|
| **responsibility** | Who is to see a piece of work done. |
| **accountability** | Who answers for it, including when someone else did it. An Undertaking should have an identifiable accountable party; accountability follows the organisational context, the Objective and the established scope (**Decided**, [disposition of Operation Clear Deck](./architect-disposition-2026-12-11-clear-deck.md), section 2.2). |
| **allocation** | Giving a Work Package to an actor, or offering it for an actor to take up. No cardinality is universal: work may be jointly held, offered or self-selected. A second sense is under [words with more than one sense](#words-with-more-than-one-sense). |
| **participation** | Actually taking part in an attempt. Allocation does not establish participation, and participation establishes no authority. |
| **decision authority** | The standing to make a particular decision. Asked of any decision, the answer is a holder, no one, or not established. A caller-supplied actor label does not establish it. See [decision authority](../architecture/domain/organisational-domain.md#decision-authority). |
| **delegation** | Passing decision authority, or the performance of work, to another within stated limits. *Candidate:* the one who delegates stays accountable; who answers is [open](../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result). |
| **referral** | Taking a decision to whoever may make it. A pending referral is not an approval. See [decisions and referrals](../architecture/domain/decisions-and-operational-history.md#decisions-and-referrals). |
| **decision moment** | A point in work at which an actor recognises a consequential tension, ambiguity, possible deviation or beneficial alternative, and says so with its rationale before acting on it. The actor decides if the matter is within its delegated authority and refers it otherwise. Recording it grants no authority and approves nothing, and ordinary tactical choices need none. *Candidate* term, from the illustrative scenario of the direction of 14 December 2026, section 11. The existing Events contract uses both "decision point" and "Decision Moment" for its own events; whether the scenario's decision moment is that contract's is [open](../plans/open-decisions.md#decision-point-semantics-and-event-admissibility), and these pages say "the decision-point contract" when they mean the existing one. See [a decision moment during a Mission](../architecture/domain/decisions-and-operational-history.md#a-decision-moment-during-a-mission). |
| **technical permission** | What a mechanism lets an actor do. Being able to do a thing does not establish authority to do it. |
| **assurance claim** | A statement that something was checked: what, by whom, what review was actually performed and with what limits. A different reviewer label does not establish independence. See [assurance claims](../architecture/domain/organisational-domain.md#assurance-claims); what a claim establishes is [open](../plans/open-decisions.md#what-an-assurance-claim-establishes). |
| **proportionate review and corroboration** | **Decided** (the Architect's [definition of 13 December 2026](./architect-definition-2026-12-13-proportionate-review-and-corroboration.md)). "The purpose of review is to improve confidence in the correctness, suitability and consequences of a contribution." "Independence is a characteristic of an assessment and its relationship to the work being assessed, not an intrinsic characteristic of the reviewer." "Separate actors, sessions, profiles, models, organisations and evidence sources may contribute to reducing correlated errors, anchoring and conflicts of interest. None establishes independence merely by being different." "Select review arrangements proportionate to the consequences, uncertainty and nature of the work." "Describe the review actually performed and disclose limitations where they materially affect confidence in its conclusions." "Do not treat complete independence as a prerequisite for useful assurance." "The objective is meaningful scrutiny and corroboration, not ceremonial separation." See [assurance claims](../architecture/domain/organisational-domain.md#assurance-claims). |
| **Human in Charge** | The principle that humans hold authority over objectives, governance, delegation and architectural decisions. It is authority, not an approval step in every piece of work. |
| **Airlock Problem** | The person in charge is asked to consent without an intelligible choice, or assents by accident, so that a recorded approval proves no informed judgement. *Candidate.* See [architectural assurance](../architecture/assurance.md). |
| **Dispatcher** | A coordinating actor: it maintains the objective, relevant context, allocation decisions, dependencies, progression and synthesis. An actor, not a session. |
| **Operator** | Whoever drives the agent sessions and gives the instructions they work on. A position, not an accountability role; by itself it confers no architectural authority. The Operator also holds the Architect role; a record says where an answer was given in that capacity. An operator directs in the manner of **Auftragstaktik**: it states intent and the bounds of an environment (for example, which instruments its sessions use) and leaves the conduct of the work to those sessions. Such a ruling governs how work is done in that environment, not what Wayfinder intends. |
| **Auftragstaktik (mission command)** | Directing by intent: whoever directs says what is to be achieved, why, and within which bounds, and leaves how to those who carry it out, who use their judgement within that intent. The manner in which dispatchers and operators are meant to direct work. *Candidate.* |

## Behavioural influence

How the conduct of work is influenced. Described on
[contextual governance](../architecture/domain/contextual-governance.md#kinds-of-influence).
The distinctions are **Decided**.

| Term | Meaning |
|---|---|
| **contextual governance** | The expectations that apply to a piece of work because of the contexts it sits in: organisation, project, Undertaking, role. Governance is contextual, not a property of an actor's profile alone. It can be consulted however the work is coordinated, within an Undertaking's arrangement or outside any (**Decided**, [Operation Open Door](./architect-direction-2026-12-15-operation-open-door.md)). See [contexts that govern work](../architecture/domain/contextual-governance.md#contexts-that-govern-work). |
| **expectation** | Guidance or an obligation that applies to work. "Binding" is said when it is meant. |
| **applicable expectations** | What applies to this work, established by selection, combination, precedence and conflict resolution across contexts. An unresolved conflict is surfaced for judgement, and "not established" is a legitimate answer. See [establishing what applies](../architecture/domain/contextual-governance.md#establishing-what-applies); combining them belongs within the Charter problem space, and the *Candidate* [rules of combination](../architecture/domain/contextual-governance.md#rules-of-combination) are claimed for one scenario only. |
| **guidance** | An expectation that advises. A recommendation stays a recommendation unless governance makes it an obligation. |
| **obligation** | An expectation that binds, because applicable governance requires the conduct. |
| **delegated discretion** | A matter left to the actor's judgement, within stated limits. |
| **mechanical enforcement** | A mechanism that prevents, requires or conditions an action. A bypassed mechanism leaves the obligation standing, and a mechanism with no obligation behind it establishes none. |
| **Guide** | Knowledge or advice assisting a participant in determining how to conduct work. A rule nothing enforces is a guide, whatever it is called. |
| **Signpost** | A contextual reference directing a participant towards potentially relevant knowledge, resources or courses of action. |
| **Signal** | An indication that something has occurred or that a condition has been observed or measured. It does not by itself prescribe a response. |
| **Guard** | A governing mechanism that evaluates signals against established conditions and enforces a prescribed consequence: it may prevent an action, require one or condition it. It may be a hook, a build, a check, branch protection or human review. |

## Charter and its content

"Charter" has four senses: the Charter domain; Charter the logical
responsibility; the Charter service and repository; and a Charter, a
established way of working for a context. A page says which it means when that
matters. Described on the
[Charter domain](../architecture/domain/charter-domain.md).

| Term | Meaning |
|---|---|
| **Charter** (the responsibility) | The logical responsibility that resolves which guidance and governance apply to a piece of work. **Decided** ([direction of 14 December 2026](./architect-direction-2026-12-14-cartographers-compass.md#9-charters-responsibility-boundary)): Charter is "an independently useful intellectual library and a means of representing, establishing, deterministically resolving and retrieving governance", and it "does not enforce how consuming actors use that governance". See [what Charter answers for](../architecture/domain/charter-domain.md#what-charter-answers-for-and-what-it-does-not) and the [logical architecture](../architecture/logical-architecture.md). |
| **Charter** (an established way of working) | **Decided** ([closeout decisions of 14 December 2026](./architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#9-q9--established-selected-and-in-force)): "A Charter is an established way of working pertaining to a particular organisational or operational context, made available as governance and guidance to actors undertaking work within that context." Countable: an organisation or project establishes a Charter. It supersedes the definition of 8 December, "deliberately selected and identified ways of working from an offering", also written "selected Charter". See [from intellectual material to practice](../architecture/domain/charter-domain.md#from-intellectual-material-to-practice). |
| **available**, **selected**, **established**, **in force**, **applicable** | **Decided** (same decisions). Five conceptual distinctions, not lifecycle states. Available: "Intellectual material can be discovered and retrieved." Selected: "Material has been chosen for an arrangement." Established: "An authorised decision has given a way of working standing within a specified context." In force: "The established arrangement presently governs that context." Applicable: "Particular guidance pertains to the circumstances of the work." See [offering, selection and activation](../architecture/domain/charter-domain.md#offering-selection-and-activation). |
| **Charter service** | The existing service and repository (`spec-kitty-charter`) that implement the responsibility today. Its published release contract is the contract Core adapts to (**Decided**, [Keystone D1](./architect-handover-2026-12-21-keystone-consolidated.md)). |
| **intellectual provision** | Making intellectual material available: publishing, registering and being able to discover it. Publication and registration are distinct acts (**Decided**, [Keystone D2 and ruling Q2](./architect-handover-2026-12-21-keystone-consolidated.md)). Distinct from establishing governance: "Registration and availability of intellectual material do not automatically establish normative standing" (same dispatch). |
| **registration** (of an offering) | Making an offering available in Charter so that it can be drawn on. Charter is responsible for "accepting, validating, registering and establishing governance". "Registering an offering does not establish or activate its governance." **Decided** ([disposition of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition.md), section 2; earlier for establishment, [closeout decisions](./architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#5-q5--foundational-offering-registration), Q5). "The standard Charter installation journey should acquire and register the foundation pack by default"; "Product composition may initiate offering registration through Charter's supported capabilities. It is not the exclusive means of doing so" (**Decided**, [answers of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), B5). Registering a pack as a coherent unit is the default; granular edits remain possible for authoring and hotfixes, and a locally modified pack does not pass as an unchanged release (**Decided**, [Keystone ruling Q2](./architect-handover-2026-12-21-keystone-consolidated.md); [ruling C](./architect-rulings-2026-12-21-keystone-gaps.md)). See [provision is not establishment](../architecture/domain/charter-domain.md#from-intellectual-material-to-practice). |
| **Offering** | The available collection of ways of working, before contextual selection. In the service it is made of packs. Also countable: an offering is a registered unit of material, normally a pack, as in "drawing on the same offerings" ([Keystone D2, D3 and ruling Q1](./architect-handover-2026-12-21-keystone-consolidated.md)). |
| **Pack** | Charter's term for a distributable bundle of charter components with optional activation presets. Defined in [Charter's glossary](https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md), not here. **Open Packs** is the repository of published pack sources. Packs offer intellectual material, whether public, private, organisational, project-local or personal: one intellectual model, different arrangements for providing it. Registering one makes material available and establishes nothing. A project's own collection of material is a pack like any other (**Decided**, same dispatch, section 2). "A pack is a pack": built-in, organisation, project and personal designations may describe a pack, and determine none of its authority, ownership, access, registration, mutability, precedence or governance resolution (**Decided**, [Keystone D3 and ruling Q1](./architect-handover-2026-12-21-keystone-consolidated.md)). See [composing packs](../architecture/domain/knowledge-establishment-and-guidance.md#composing-packs). |
| **dependency specificity** | What decides between packs' definitions of the same thing: a partial order of declared dependencies, not a rank of levels. The winner is the holder that builds on every other holder, subject to inherited integrity; holders that are unordered are a contest settled only by an explicit override from a common dependent; there are no depth or order tie-breaks (**Decided**, [Keystone ruling Q1](./architect-handover-2026-12-21-keystone-consolidated.md) and [ruling A](./architect-rulings-2026-12-21-keystone-gaps.md)). Where two `overrides` entries would each settle the same contest, the settlers are themselves a contest: the one that builds on the other wins; if unordered, the composition is refused and surfaced until a common dependent settles it (**Decided**, [answer 5 of 21 December 2026](./architect-answers-2026-12-21-keystone-reconciliation.md#5-two-settling-overrides-ruling-a-applied-recursively)); no new rule. Not the precedence between contexts; see [precedence](#words-with-more-than-one-sense). |
| **override**, **enhancement**, **granular edit** | Three concerns (**Decided**, [Keystone ruling Q8](./architect-handover-2026-12-21-keystone-consolidated.md)). An override wholly replaces an artefact of a dependency, explicitly, naming its target and the version it was authored against; a bare redefinition under the same identifier is refused or surfaced, never silently winning (**Decided**, [answers of 21 December 2026](./architect-answers-2026-12-21-keystone-reconciliation.md#1-a-bare-same-id-redefinition-is-not-an-override)). An enhancement extends an artefact in a permitted, kind-appropriate way; the rulings say "extend" and "enhance" for the same act. A granular edit changes an artefact in its owning pack (ruling Q2). No generic implicit field merge. Each is subject to dependency specificity and authored integrity. Not the override of Event Horizon's D-5; see [override](#words-with-more-than-one-sense). |
| **authored integrity** | What an author permits downstream composition to do with material: *open* (replacement and valid enhancement permitted), *extendable* (kind-specific enhancement only), *locked* (no replacement, enhancement or deactivation). Kind defaults with per-artefact exceptions; inherited protections tighten and do not loosen. Charter honours them inside the adopted dependency closure and established selection; a lock does not police those who never adopted the material (**Decided**, [Keystone ruling Q3](./architect-handover-2026-12-21-keystone-consolidated.md)). The existing vocabulary, which Charter's ADR-0012 records as its pack mutability policy. Earlier: "integrity levels" (dispositions of 20 December 2026). |
| **required presence**, **governing preset** | An obligation to retain applicable material, independently of how it may be edited: "Required presence and modification permission are separate questions" (**Decided**, [Keystone ruling Q3](./architect-handover-2026-12-21-keystone-consolidated.md)). The required-presence floor is the union across the closure ([ruling B](./architect-rulings-2026-12-21-keystone-gaps.md)), which changes incumbent behaviour. |
| **authored-against version**, **permitted range**, **selected revision** | Three facts kept apart for a relationship to another pack: the source pack's stable identifier and the version the relationship was written against; which revisions may be selected; which is applied now. Selecting a later revision does not rewrite the authored-against version; an upstream revision is notified, and may or may not invalidate the relationship (**Decided**, [Keystone ruling Q8](./architect-handover-2026-12-21-keystone-consolidated.md)); who gives the notice, and how, is Charter's to decide ([answer 8 of 21 December 2026](./architect-answers-2026-12-21-keystone-reconciliation.md#8-notice-of-an-upstream-revision-is-charters-to-decide)). Not verified to exist in Charter today. The rulings use version, revision and release alike for a pack's published state. |
| **selection** | Choosing ways of working. Establishment-time selection draws from the offering to establish a Charter, for example through an interview. Operational selection chooses applicable material during work, within what is active. Selecting puts nothing in force. See [offering, selection and activation](../architecture/domain/charter-domain.md#offering-selection-and-activation). |
| **activation** | Putting ways of working in force in a context, with the adherence expected and the enforcement each calls for. Charter states that expectation; applying it is the consumer's. The service records selection and activation in one document at project scope. Also countable: "An activation identifies an established governance arrangement. Different projects can hold distinct activation IDs while drawing on the same offerings" (**Decided**, [Keystone D2](./architect-handover-2026-12-21-keystone-consolidated.md)). Charter needs awareness of context, not ownership or modelling of it (D2). "Connection/discovery and credentials belong to consumer configuration" (**Decided**, Keystone D7). |
| **Active Charter** | The governance in force in a context. The service records one per project; that is its record, not a settled cardinality. Governance is live by default; which revision applies to work in flight is a governance decision. See [evolution and applicability](../architecture/domain/charter-domain.md#evolution-and-applicability). |
| **contextual consultation** | **Decided** in meaning ([Operation Open Door](./architect-direction-2026-12-16-open-door-reconciliation.md) and its [commission](./architect-direction-2026-12-15-operation-open-door.md)): asking what an established Charter says for this work in these circumstances, with whatever the actor can state, and with no Mission or recipe required. The answer is informing and binding guidance. "Charter remains responsible for deterministic resolution" (commission); that it resolves from what is stated without checking it is *Candidate*. Distinct from consulting material, below. "Consultation supplies the activation ID and relevant local work context", whose dimensions are illustrative, not a universal schema, and "does not implicitly modify the activation" (**Decided**, [Keystone D2](./architect-handover-2026-12-21-keystone-consolidated.md)). See [consulting a Charter](../architecture/domain/charter-domain.md#consulting-a-charter-with-or-without-an-undertaking) and [K-3](../architecture/domain/guidance-collaborations.md#k-3-asking-what-applies-to-a-piece-of-work). |
| **contextual dimension** | One thing an actor may state when it consults a Charter: a Mission Type and its step, an activity, the profile it acts as, its role, characteristics of the Undertaking, the environment. *Candidate* in its list. **Decided** (same direction): dimensions "can be combined where appropriate", "Mission types and steps … must not be prerequisites for governance resolution" (commission), and they "may qualify the scope of established governance"; "Contextual declarations do not independently establish, revoke or relax obligations." They are "complementary contextual dimensions, not necessarily separate resolution mechanisms" (commission). |
| **consultation of material** | Asking how a named piece of intellectual material stands here, or reading it. It adds nothing to what applies. **Decided** (same direction): "Preserve the distinction between consultation of intellectual material and resolution of applicable established governance." Reading with nothing established is a complete use ([K-1](../architecture/domain/guidance-collaborations.md#k-1-reading-what-is-on-offer-with-nothing-but-the-material)). |
| **standing** | How an item stands toward one consultation. *Candidate* in its values, named in the terms of the five distinctions and of ruling D1: applicable, inapplicable or undetermined (in force and reached, by the item's own conditions), available and suggested, in force elsewhere, in force (reached by nothing stated), available, not available. An unadopted requirement is reported beside the standings. That standing is "intelligible across relevant artefact kinds, without requiring exhaustive reporting in every response" is **Decided** (same direction). A standing is not a verdict on the work. See [the standings](../architecture/domain/charter-domain.md#consulting-a-charter-with-or-without-an-undertaking). |
| **in force elsewhere** | *Candidate.* Established and in force, for work other than what the actor stated, such as another recipe's step. It is governance, and binds that work; whether the actor's work is that work is the actor's judgement. The direction keeps it apart: "Distinction between governance scoped elsewhere and governance that is not in force" (**Decided**, same direction); this term is its "governance scoped elsewhere". Earlier: scoped elsewhere. |
| **unadopted requirement** | *Candidate.* Material that an item in an answer requires and that is not in force. It does not apply; it is named, with what requires it, so the requirement is not passed over, and adopting it is a decision for whoever may establish. That relevant unadopted requirements are identified is **Decided** (same direction). |
| **profile** | A reusable description of how an actor of some specialism works: its orientation, the guidance it calls for and the roles it can fill. Stating the profile one acts as is a contextual dimension. A profile is advice carried with an actor; a binding expectation attached to a role is not the same in force ([contexts that govern work](../architecture/domain/contextual-governance.md#contexts-that-govern-work)). Charter does not assign roles or verify that an actor holds one (**Decided**, same direction). *Candidate* in its wording. |
| **asset** | A Charter-defined executable asset: a prompt, a command or another supported form. Not an executable definition, below. Earlier, on this page: "A Charter-defined executable definition". |
| **executable definition**, **undertaking definition** | The definition an arrangement runs: its steps, progression, lifecycle (states, transitions and terminal outcomes), guards, actions and completion conditions. Authors write it, Charter establishes and supplies it, and the executor interprets it and records the one it consumed; an ungoverned project supplies it explicitly (ADR-0007). Keystone D8 says "undertaking definition"; it is a Mission Type in executable form, and a Governed Operation may need none (**Decided**, [Keystone D8](./architect-handover-2026-12-21-keystone-consolidated.md); [answers of 21 December 2026](./architect-answers-2026-12-21-keystone-reconciliation.md#4-d8-the-executor-judges-the-definitions-conditions); earlier D-1b of 17 December 2026). The executor judges only its declared completion conditions; see [fulfilment](#coordination). See [definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution). |
| **Doctrine** | Earlier name for what Charter distributes. Use "charter". |

## Values and creeds

Concepts of the Charter domain, described under
[values and creeds](../architecture/domain/charter-domain.md#values-and-creeds).
They are *Candidate* except where an entry says **Decided**.
Values inform judgement. They do not by themselves prohibit a technique.

| Term | Meaning |
|---|---|
| **Value** | "Something considered important or desirable" (direction of 14 December 2026, section 3), such as maintainability. A value may inform a principle; it is not one. |
| **Creed** | **Decided** ([direction of 14 December 2026](./architect-direction-2026-12-14-cartographers-compass.md#4-creeds-values-and-intellectual-orientation)): "A formal expression of beliefs, values and tenets, including principles adhered to." It expresses intellectual orientation and may carry AMMERSE-based contextual preferences. It is not a Charter: "A Charter establishes contextual operational governance", and one Creed may stand behind different operational expectations for different repositories, products, environments or undertakings. Its composition, inheritance, revision, scope and representation are [open](../plans/open-decisions.md#creed-composition-and-contextual-inheritance). The service has a project creed and a per-profile "ethos"; whether those two are one concept is not settled. See [Creed and Charter](../architecture/domain/knowledge-establishment-and-guidance.md#creed-and-charter). |
| **Value preference** | How much a value is wanted in a context. Distinct from an artefact's impact on the value. The earlier design material writes it as a signed number from -1 to 1; no representation is decided. Compulsory scoring and centralised judgement are rejected as prerequisites for governance selection; "optional consumer-side decision support remains legitimate" (closeout decisions of 14 December 2026). |
| **Artefact impact assessment**, **value-impact assessment** | How far an offering element deters or enables a value, as someone assessed it. "Attributed value-impact assessments may inform situated decision-making. They do not replace it" (direction of 14 December 2026, section 4). How an assessment is represented and attributed is [open](../plans/open-decisions.md#value-impact-assessments-representation-and-attribution). |
| **Relationship between offering elements** | Support, tension or exclusivity between two elements. A soft tension leaves them combinable with judgement; a hard incompatibility rules out having both. |
| **Neutral**, **unknown** | Neutral: assessed as having no effect. Unknown: not assessed. |
| **AMMERSE** | An external value framework (Agile, Minimal, Maintainable, Environmental, Reachable, Solvable, Extensible): the preferred starting vocabulary, not a fixed taxonomy. See [AMMERSE](https://www.ammerse.org/). |
| **Value-informed selection** | Decision support that uses contextual values, creeds, impact assessments and relationships to identify suitable approaches. Neither a score nor an interview answer is activation authority. |
| **Interview-assisted establishment**, **establishment interview** | Establishing a Charter and its first activation with an interview that helps an operator say what the organisation is for, what it values and believes, how it operates, what restricts it, and which practices it requires with how much discretion. It is not principally a wizard for picking directives from a catalogue: an interview assistant may propose material, the authorised adopter establishes, and Charter records and resolves (direction of 14 December 2026, section 5). An interview is "an instrument, not a domain concept": workshops, conversational agents, direct authoring and other instruments may serve the same capability, which is not limited to inexperienced teams or first establishment, and an instrument's placement is decided "when a relevant consumer need arises" ([G-11 dispositions of 20 December 2026](./architect-disposition-2026-12-20-g11.md), Q1 and Q6, as relayed; confirmed first-hand in [Keystone D9](./architect-handover-2026-12-21-keystone-consolidated.md): "The interview is an instrument, not a domain concept"). See [establishing through an interview](../architecture/domain/knowledge-establishment-and-guidance.md#establishing-through-an-interview). |

## Kinds of knowledge, and normative character

Principle and Paradigm carry the wording of the direction of
14 December 2026, as their entries say. *Direction, as relayed*, for the
other terms: they come from the
[design transfer of 12 December 2026](./design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md)
by the Architect's delegate. Its
[provenance section](./design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md#11-provenance-and-status)
lists what the Architect endorsed: the distinction of philosophy,
practice and procedure, the guidance on avoiding and adapting, the
normative distinctions, open composition, Principle as a concept and the
definition of Paradigm. Permissibility and Competence are the
delegate's terms and are not among them. Except in the entries for
Principle, Paradigm and Axiom, the quoted meanings are the delegate's
wording, not rulings, and none implies a field or a kind of
artefact. They are described on
[knowledge, establishment and guidance](../architecture/domain/knowledge-establishment-and-guidance.md#philosophy-practice-and-procedure).

| Term | Meaning |
|---|---|
| **Principle** | **Decided** ([direction of 14 December 2026](./architect-direction-2026-12-14-cartographers-compass.md#3-principle-as-a-first-class-intellectual-entity)): "A Principle is a foundational proposition guiding reasoning and behaviour, expressing the philosophy underlying practices, techniques or ideologies." The proposition exists as intellectual material apart from anyone's adherence to it (closeout decisions of 14 December 2026). A first-class intellectual concept: it can be authored, identified and referenced on its own, composed with other material, and adopted into governance directly, without adopting a directive, procedure, tactic or paradigm with it. A principle stated inside another artefact stays legitimate. Not a directive or a glossary definition. Its technical representation, and the vocabulary of its relationships, are [open](../plans/open-decisions.md#principle-identity-and-local-expression). See [kinds of knowledge](../architecture/domain/knowledge-establishment-and-guidance.md#kinds-of-knowledge). |
| **Paradigm** | "A coherent collection of intellectual material expressing a way of thinking or working" (direction of 14 December 2026, section 3). It "may compose principles, directives and other related intellectual material", through relationships and without containing its members. Earlier wording, of 12 December: "Collection of principles, directives and supporting intellectual material." |
| **Axiom** | A term of the [Sense-making meta model](./sense-making-meta-model.md), where axioms and fundamental laws are "immutable, discovered, universal". **Decided** (14 December 2026): not "a separate first-class concept in the Charter domain model". Foundational assumptions, adopted beliefs and propositions are expressed and distinguished through intellectual material: Creeds, principles or supporting material. See [foundational assumptions, without Axiom](../architecture/domain/knowledge-establishment-and-guidance.md#foundational-assumptions-without-axiom). |
| **Philosophy, practice, procedure** | The reasoning behind a way of working, what is done to realise it, and a prescribed manner of doing it. A philosophy may be kept without its procedures. |
| **Authorial recommendation** | What the author of a piece of knowledge advises. It establishes no authority over those who read it. Keystone D6 calls the author's side *normative intent*: obligation, recommendation, default or discretionary guidance. "An author labelling an instruction REQUIRED does not establish its authority over a consumer" (**Decided**, [Keystone D6](./architect-handover-2026-12-21-keystone-consolidated.md)). |
| **communicative purpose** | What a statement is for: instruction, rationale, background or example. "Examples are not weak requirements." Kept apart from normative intent and from established authority (**Decided**, [Keystone D6](./architect-handover-2026-12-21-keystone-consolidated.md)). No statement-authority taxonomy is introduced at present. |
| **Outcome obligation** | An obligation that governs a result, such as showing that behaviour is correct. |
| **Procedural obligation** | An obligation that governs a manner, such as writing a failing test first. It can bind as strongly as an outcome obligation. |
| **Contraindication** | An author's reason to avoid a practice in particular circumstances. It "is not automatically an adopter prohibition". |
| **Discoverability** | That a piece of intellectual material can be found, for example through its relationship to a principle already held. "Discovering intellectual material does not automatically adopt it or make it binding" (direction of 14 December 2026, section 6). First of six things kept apart: discoverability, applicability, suitability, permissibility, adoption and binding obligation. See [from finding to being bound](../architecture/domain/knowledge-establishment-and-guidance.md#from-finding-to-being-bound). |
| **Adoption** | *Candidate* in its wording. The authorised act that makes ways of working part of what a group has established. That availability, of material or of a new revision, does not imply adoption is **Decided** ([Keystone D2 and ruling Q4](./architect-handover-2026-12-21-keystone-consolidated.md)); ruling Q2 writes "authorised selection or adoption" for the act that precedes an established activation. "Adopting a principle does not automatically adopt every derived practice" ([design transfer of 12 December 2026](./design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md)). Material adopted need not pertain to every activity. |
| **Permissibility** | Whether an action is allowed under established authority and constraints. |
| **Competence** | Whether the actor can perform an approach effectively. "Competence does not imply authority. Authority does not establish competence" (direction of 14 December 2026, section 8). "Do not introduce a mandatory trust-scoring or competence-classification system." |
| **Composition** | Connecting pieces of knowledge, including those by different authors. Distinct from authorship, adoption and consultation during work. |
| **Composer-added relationship** | A relationship between two pieces of material that their authors did not state, added by whoever composes. It confers no authority. The design transfer's earlier wording is "adopter-added"; whoever composes is not necessarily whoever adopts. |

The entries for Principle and Paradigm above, and for Creed and
Value under [values and creeds](#values-and-creeds), carry the meanings
of the [direction of 14 December 2026](./architect-direction-2026-12-14-cartographers-compass.md#preserve-conceptual-distinctions),
which keeps the concepts apart. Its first supplement withdraws Axiom
from the Charter domain model. Permissibility and Competence remain
the delegate's terms; the same direction uses both without defining
them. The
[design transfer of 12 December 2026](./design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md)
gave Creed the working meaning "Formal statement of beliefs or tenets,
distinct from a numerical preference vector"; the later wording adds
values and adopted principles and does not make a Creed a set of
numbers.

## Enforcement and adherence

How strongly guidance binds and what follows a deviation. *Candidate*
concepts, described under
[proportionate enforcement](../architecture/domain/charter-domain.md#proportionate-enforcement).
No enforcement taxonomy or algorithm is decided.

| Term | Meaning |
|---|---|
| **Desirability** | How much some conduct is wanted. Distinct from obligation and from enforcement. |
| **Contextual applicability** | The circumstances in which guidance is relevant or binding. Whether it is relevant ([applicability](#environmental-forces-and-judgement)) and whether it binds ([normative force](#environmental-forces-and-judgement)) are kept apart since 12 December 2026 (direction of 12 December 2026, part 3, section 5). |
| **Expected adherence**, **adherence level** | The expected degree of conformity, as distinct from observed conduct and from the enforcement response. |
| **Observed conduct** | What actors actually did. Evidence, not expectation. |
| **Meaningful verification** | Verification that shows the intended benefit or guarantee holds. |
| **Realised benefit** | The benefit a practice actually produced. Procedural compliance is not evidence of it. |
| **Proportionate enforcement** | Intervention whose cost and consequences are justified by the importance, applicability and authority of an expectation. A deviation from preferred conduct does not automatically warrant blocking or retrospective remediation; strict enforcement stays legitimate where the expectation warrants it. |
| **Enforcement response** | What follows a deviation, for example no intervention, observation, advice, a request for justification, referral or blocking. Examples, not a hierarchy. |
| **Purpose fidelity** | The degree to which conduct and verification serve the intended benefit and do not merely demonstrate adherence. |
| **Declared governance**, **interpreted governance**, **technical enforcement**, **observed conduct** | Four things kept apart: what governance says, how actors read it, what mechanisms enforce and what actually happens. |
| **External control** | Verification, enforcement or checks provided outside the deliverable, by actors, systems, services or infrastructure. See [external controls](../architecture/domain/charter-domain.md#external-controls). |
| **Purpose before proxy** | The Architect's directive: "Engineering practices exist to realise benefits. Observable adherence is not a substitute for those benefits." A working directive, recorded in its [source record](./architect-direction-2026-12-08-purpose-before-proxy.md). |

## Environmental forces and judgement

Terms for the circumstances in which an approach is chosen and used, and
for keeping apart what applies, what suits, what binds and what is
enforced. The distinctions are **Decided**
([direction of 12 December 2026](./architect-direction-2026-12-12-sense-making-and-charter-boundary.md),
parts 1 to 3); the one-line meanings are this glossary's wording, a
*Candidate*. They draw on the Architect's
[Sense-making meta model](./sense-making-meta-model.md).

In emerging domain designs, "environmental forces" is used in preference to
the overloaded, unqualified "context" (**Decided**). Pages that describe an
existing implementation keep its historical terms and technical
identifiers, such as the Charter service's `enforcement` field, a pack's
`required` flag or an edge's `when`. No API is renamed and no metadata field
is made mandatory because of these terms.

| Term | Meaning |
|---|---|
| **environment** | The circumstances in which work is done and actors act: the situation, its setting and what lies outside the actors' choice. It corresponds, as an analogy, to Current Context in the Sense-making meta model. |
| **environmental forces** | The influences an environment exerts on whether, and how well, an approach works there. They are interpreted by actors; Charter does not interpret them. Earlier, and still in older records: "context". |
| **enabling forces** | Environmental forces that favour an approach: favourable circumstances. |
| **resisting forces** | Environmental forces that work against an approach: unfavourable circumstances. Unfavourable circumstances do not automatically imply prohibition. |
| **applicability** | Whether guidance is relevant to an activity in its circumstances. Where it is stated as an explicit condition, it can be evaluated deterministically. Applicability is not suitability, and it is not normative force. |
| **suitability** | How well an approach would serve under particular circumstances, weighing environmental forces, intended benefits, disadvantages, values and trade-offs. Judged by actors, human or agent, within their delegated authority. Suitability does not imply obligation. |
| **pertains** | *Candidate*, as used on [collaborations around ways of working](../architecture/domain/guidance-collaborations.md). An item pertains to stated circumstances when its declared conditions are met by them, or when another item that pertains requires it or points to it. It says nothing of suitability. |
| **uptake** | *Candidate*, as used on [collaborations around ways of working](../architecture/domain/guidance-collaborations.md). Taking a published revision of something already established into force for an environment: at once, at a stated boundary, or held. A decision by whoever may establish, not a consequence of publication. Keystone ruling Q4 calls it adopting a revision: the consumer's update preference (follow the latest within constraints, a permitted range, or a pin) is an authorised selection policy, automatic adoption is appropriate for most, and it does not by itself authorise swapping a running undertaking's recorded executable definition (**Decided**, [Keystone ruling Q4](./architect-handover-2026-12-21-keystone-consolidated.md)). |
| **values and preferences** | What an actor or organisation considers important, and the preferences it holds among approaches. They inform judgement; they do not by themselves bind or prohibit. See [values and creeds](#values-and-creeds). |
| **normative force** | How strongly an expectation binds: whether it obliges or advises. Recommendations do not independently confer authority. Force is not conferred by recommendation: authority is established by adoption and contextual applicability (**Decided**, [Keystone D6](./architect-handover-2026-12-21-keystone-consolidated.md)). What remains of D-C (12 December 2026) is on the [worklist](../plans/open-decisions.md#charter-matters-left-open-on-12-december-2026). |
| **enforcement** | What acts on conduct: observation, referral, blocking and the mechanisms that carry them out. Distinct from normative force: the importance of an expectation is not the appropriate consequence of deviating from it ([Purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md)). See [enforcement and adherence](#enforcement-and-adherence). Covers mechanical enforcement and the enforcement response. |

## History and evidence

Described on
[operational history, evidence and decisions](../architecture/domain/decisions-and-operational-history.md).

| Term | Meaning |
|---|---|
| **operational history** | The kept account of what happened in the course of work. Five things about it are kept apart: telling interested parties, keeping a record, saying where things stand, reconstructing what happened, and judging what still applies. See [five things about history](../architecture/domain/decisions-and-operational-history.md#five-things-about-history); what the history is authoritative for has a [Candidate answer](../plans/open-decisions.md#what-operational-history-is-authoritative-for). |
| **proportionate traceability** | Keeping the account that the work and its governance warrant, and no more. Not every meaningful decision needs a permanent record. See [proportionate traceability](../architecture/domain/decisions-and-operational-history.md#proportionate-traceability). |
| **historical evidence** | An accurate record of what was done, decided or accepted at an earlier point. **Decided** as a distinction from current applicability. |
| **current applicability** | Whether a Contribution is still present and applicable in the current result. A record that work was completed or accepted does not establish it. See [historical evidence and current applicability](../architecture/domain/decisions-and-operational-history.md#historical-evidence-and-current-applicability). |
| **expected evidence**, **integrity witness** | What a history should contain, and a second source independent of the record (the contribution itself, a second copy, a counterpart record) against which a missing or inconsistent record can be detected. A history cannot in general detect its own truncation. See [history integrity](../architecture/domain/guarantees.md#history-integrity). |
| **evidence** | What supports a claim or a decision. Producing evidence and assessing it are separate acts, possibly by separate parties. |
| **guarantee** | A property the architecture intends to hold, stated with its enabling conditions, the responsible party, its limits and what counts as fulfilment, failure or discharge. An existing supported guarantee is not silently weakened. See [the four guarantees](../architecture/domain/guarantees.md#the-four-guarantees); which existing guarantees are supported has a [Candidate answer](../plans/open-decisions.md#which-existing-guarantees-are-supported). |

## Contracts, capabilities and realisations

Described on
[logical architecture](../architecture/logical-architecture.md#authority-over-meanings-and-contracts),
the
[collaboration view and catalogue](../architecture/domain/collaboration-catalogue.md)
and the
[capability view](../architecture/domain/capabilities-and-realisations.md).
Authority over a meaning or contract follows domain responsibility, not
repository or implementation ownership. **Decided.**

| Term | Meaning |
|---|---|
| **semantic collaboration contract** | What an exchange between responsibilities means: its purpose, who is responsible, what it conveys, the authority it carries and the expected outcome, including how it fails. See [what a contract states](../architecture/domain/collaboration-catalogue.md#what-a-contract-states). |
| **governance provider** | What supplies established governance to a consumer: Charter, located through the consumer's own configuration. Five conditions are kept apart: no provider established (ordinary ungoverned operation); the established provider responds (applicable governance is consumed); the established provider is unavailable (reported explicitly, never treated as absence); an operation needs the unavailable input (that operation is refused under current integration semantics); an unrelated operation or recovery (it remains usable). A pointer locates a provider or activation and authorises no exemption (**Decided**, [Keystone D7](./architect-handover-2026-12-21-keystone-consolidated.md); ADR-0007 section 3). An unavailable authoritative provider is corrected, not rebuilt in the consumer; see **temporary adaptation** under [authority and architectural knowledge](#authority-and-architectural-knowledge). See [contracts and the direction of adaptation](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation). |
| **technical interface contract** | The form and transport of an exchange: schema, envelope, delivery, ordering. A component owns its technical contract; a domain responsibility owns the semantic meaning the contract expresses (**Decided**, [disposition of Operation Clear Deck](./architect-disposition-2026-12-11-clear-deck.md), section 3). Owning an envelope or a delivery mechanism does not establish ownership of the meaning conveyed. |
| **authoritative operational information** | The information a responsibility answers for, as distinct from copies and views of it held elsewhere. |
| **derived representation** | A view computed from authoritative information: a projection, a readout, a consumer's copy. Useful, and never a competing authority. |
| **command** | A request to perform work, a request for a decision, or an authorised decision. The catalogue says which. See [kinds of exchange](../architecture/domain/collaboration-catalogue.md#kinds-of-exchange). |
| **query** | A question. Asking changes nothing. |
| **fact** | A statement that something came to be true. Its meaning belongs to the domain in which it came to be true. |
| **notification** | Telling an interested participant that something happened or needs attention. Not every exchange is an asynchronous event. |
| **domain** | A concern of the problem space, existing independently of any implementation. Not a component, a service or a bounded context. See [domains are not components](../architecture/domain/README.md#domains-are-not-components). |
| **logical responsibility** | A responsibility of the solution that serves one or more domain concerns. Not a package, repository, process or service; a human practice may realise one. |
| **capability** | Something the ecosystem must be able to do, stated without reference to what does it. Rows are labelled UCap-nn. See [capabilities](../architecture/domain/capabilities-and-realisations.md#capabilities). |
| **realisation** | Whatever provides a capability: software, an existing arrangement, an external system or a human practice. A capability need not mean new software. See [relation to existing realisations](../architecture/domain/capabilities-and-realisations.md#relation-to-existing-realisations). |
| **candidate realisation** | A proposed way of realising a capability, not decided. State machines, event-mediated execution, version control and particular storage are candidate realisations, not foundations. |
| **bounded context** | A semantic boundary within which particular concepts, rules and models apply. None is established; drawing them is solution design. |
| **supporting domain** | A domain that enables the differentiating capability without being it, and that existing arrangements or human practices may adequately realise. The organisational and accountability domain is classified so; the others are not classified. |
| **generic capability** | A capability many domains need and none owns, such as keeping a durable record. See [generic capabilities](../architecture/domain/README.md#generic-capabilities). |

## Domains of the problem space

The domains of the [domain architecture](../architecture/domain/README.md).
Each is a concern, not a component.

| Term | Meaning |
|---|---|
| **Strategic coordination** | Deciding what is worth pursuing: Goals and Objectives, which Undertakings to establish, and whether outcomes and effects followed. See [strategic coordination](../architecture/domain/strategic-coordination.md). |
| **higher-level coordination**, **initiative and portfolio coordination** | The perspective above individual Undertakings: shared goals, how programmes, initiatives and Undertakings relate, dependencies and competing priorities, commissioning, collective oversight. **Decided** (closeout decisions of 14 December 2026): "an additional problem-space concern", not subordinated to strategic coordination; how the two relate awaits further cartography. The second name is provisional. A recognised problem space, not a system. See [the domain hub](../architecture/domain/README.md#higher-level-coordination-an-additional-concern). |
| **Operational coordination** | Carrying an Undertaking through under any arrangement: stating Work Packages, allocating or offering them, keeping dependencies, deciding what follows each ending. See [operational coordination](../architecture/domain/operational-coordination.md). |
| **Organisational and accountability domain** | Who answers, who decides and who acts; delegation, referral and assurance claims. See [the domain](../architecture/domain/organisational-domain.md). |
| **Charter domain** | Applicable ways of working: offering, selection and activation, with the adherence each expects and the response a deviation calls for. It states these; it does not enforce them. See [the domain](../architecture/domain/charter-domain.md). |
| **Collaborative execution** | Performing work: what the performer of an attempt owes. See [collaborative execution](../architecture/domain/collaborative-execution.md). |
| **Work context** | What work needs and what it produces: findability, custody and whether a needed thing is still available. See [work context](../architecture/domain/work-context.md). |
| **Operational awareness** | Making what happens intelligible: current state and what needs attention. See [operational awareness](../architecture/domain/operational-awareness.md). |
| **Chain of Accountability** | The Architect's published model of seven components from Goal to Follow-up. A conceptual reference, not a lifecycle. Its "Goal" covers both Goal and Objective. |

## Candidate realisation vocabulary

Terms of one candidate realisation: lifecycle interpretation and
event-mediated execution. Every entry is *Candidate*. None is required for
work to be undertaken, and none is an obligation on direct or lightly
coordinated work. Described on
[candidate realisations](../architecture/candidate-realisations.md).

Since 21 December 2026 one part is direction, not candidate: for Core's
executor, a non-preconfigured, definition-driven state machine that
interprets the [executable definition](#charter-and-its-content) it is
supplied, with no inference from hard-coded Mission Type, step or state
identifiers (**Decided**,
[Keystone D8](./architect-handover-2026-12-21-keystone-consolidated.md);
[answers of 21 December 2026](./architect-answers-2026-12-21-keystone-reconciliation.md#2-pointer-notes-on-adr-0005-adr-0007-adr-0008-and-adr-0011)).
Elsewhere coordination stays mechanism-neutral, and the entries below
remain *Candidate* as mechanisms. See
[definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution).

| Term | Meaning |
|---|---|
| **Mission Engine**, **lifecycle interpreter** | A candidate mechanism that coordinates work by interpreting a configured state machine. It knows no state name and no application domain. It names a candidate realisation of operational coordination, not the concern. |
| **event-mediated execution** | A candidate interaction mechanism: work is requested, and its correlated outcome and evidence are reported, as events. Not a mandatory characteristic of collaboration, and not an unconditional architectural requirement. |
| **Mission definition** | The configuration a recipe supplies to the interpreter: lifecycle definitions, transition requirements, guards and assets. The current term is [executable definition](#charter-and-its-content). |
| **lifecycle** | A configuration-defined state machine. State names and their meanings belong to the definition; where running work stands belongs to coordination. |
| **reference configuration** | A configuration that serves as an example, such as the nine-state software work-package lifecycle. Not a universal vocabulary. |
| **transition** | A move between lifecycle states, subject to the definition's requirements and guards. A **pending transition execution** is a requested transition whose required actions or evidence are not yet complete. |
| **guard on a transition** | A condition a transition requires, evaluated against evidence. A special case of [Guard](#behavioural-influence). |
| **semantic floor** | The smallest set of meanings the interpreter fixes without knowing any state name. |
| **execution request**, **outcome** | A request for delegated work, and the correlated report of its execution with origin and attribution. An outcome is evidence, not authority to advance state. |
| **event model** | The recorded history of progression in this design, with its communication contracts. Recording does not by itself establish completeness or authoritative reconstruction. |
| **child Mission** | In this design, the Mission to which a work package delegates its fulfilment. The general term is delegated pursuit. |

## Execution

| Term | Meaning |
|---|---|
| **capability consumption** | In the disposition's words, "discovering and using available capabilities". **Decided** ([disposition of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition.md), section 2). Components "must remain independently installable, deployable and consumable" (same); *interpretation:* a consumer may use a capability provisioned without any composed product. How it does so for services is Core issue 8363's question. |
| **environment provisioning** | Making native representations and operational assets available within the environment where work takes place. Told apart from harness adaptation and product composition; they may share an implementation. **Decided** ([disposition of 16 December 2026](./architect-disposition-2026-12-16-native-kitty.md), D3). Read here as placing, updating, repairing and removing them (*Candidate*). |
| **execution provider** | A participant that performs delegated work within its capabilities and authorisation. |
| **execution service** | Core's own executor made persistent, not a component beside Core: Core keeps the execution of work and the decision on transitions, offered as a service. **Decided** in direction ([approval of 30 December 2026](./architect-approval-2026-12-30-execution-service.md)); its [design](../design/execution-domain-and-undertaking-custody.md) is a candidate and nothing is commissioned. Not the Charter service or the Events service. |
| **harness** | An environment in which agents or tools execute, such as a coding assistant. |
| **harness adaptation** | Preparing suitable native representations and operational assets: putting applicable guidance, and authored material a performer may use, into the form a harness takes, by capability negotiation, translation, materialisation and validation. What it produces is derived, says what it was derived from and what it left out, and is useful without a Mission. It may be complete, a selection, a summary or a reference, in proportion, and may point to another capability. The founding name of the responsibility *Delivering guidance to the performer*. Distinguished from environment provisioning and product composition (**Decided**, [disposition of 16 December 2026](./architect-disposition-2026-12-16-native-kitty.md), D2 to D4); the rest *Candidate*. See [harness adaptation](../architecture/logical-architecture.md#harness-adaptation). |
| **native form** | The form in which one harness takes guidance or capabilities: for example its commands, skills, instruction or rule files, named agents or tool configuration. A native form is a derived representation, never the authority for what applies. *Candidate.* |
| **operational skill** | Authored material written for a performer to use directly while doing a kind of task (this glossary's wording, *Candidate*). What follows is **Decided**: a skill may contain intellectual material, be a native delivery asset, or both; the two concerns are told apart by meaning, not by separate artefacts, storage or ownership. **Decided** ([disposition of 16 December 2026](./architect-disposition-2026-12-16-native-kitty.md), D1). |
| **product composition** | In the disposition's words, "selecting and combining capabilities into useful product offerings". **Decided** ([disposition of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition.md), section 2). Told apart from provisioning, service operation and capability consumption, and from harness adaptation and environment provisioning; none of these implies a separate deployable. In the ecosystem it is the spec-kitty repository's product-level role, not the Core execution capability's. Earlier: "Providing convenient acquisition, configuration and use of capabilities together" (**Decided**, [disposition of 16 December 2026](./architect-disposition-2026-12-16-native-kitty.md), D3); "D3 is refined, not superseded" ([answers of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), C7). See [composition, provisioning, operation and consumption](../architecture/logical-architecture.md#composition-provisioning-operation-and-consumption). |
| **provisioning** | In the disposition's words, "acquiring, installing and configuring" capabilities. **Decided** ([disposition of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition.md), section 2). Not runtime operation: provisioning a service is not running it. "Environment provisioning is a form of provisioning whose scope may extend beyond the ecosystem itself" (**Decided**, [answers of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), C7). Unrelated to [intellectual provision](#charter-and-its-content). |
| **service operation** | In the disposition's words, "providing the capabilities owned by an individual system". **Decided** ([disposition of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition.md), section 2). "No compulsory central runtime orchestrator is implied." |

## Persistence and presentation

| Term | Meaning |
|---|---|
| **Events** | **Decided** (closeout decisions of 14 December 2026): "the responsibility of recording operational occurrences and evidence" is distinguished "from the technical component realising it". The name of an existing capability (the `spec-kitty-events` repository and service) and of a candidate mechanism for telling participants what happened and keeping a record. For the service, the published OpenAPI contracts are authoritative and the Java services are the sole implementation (**Decided**, [ruling of 26 December 2026](./architect-ruling-2026-12-26-events-full-cut.md)), and Events "owns persistence and its filesystem structure" (**Decided**, [rulings of 25 December](./architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md)). The *semantic* contract, which says who owns each meaning the events carry, is not yet described, and Core is not required to conform to an intended Events contract until it is sufficiently described ([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)). See [the contracts Core adapts to](../plans/open-decisions.md#the-contracts-core-adapts-to). |
| **projection**, **readout** | A derived representation computed from recorded facts. Never a competing authority. |
| **workspace provider** | An implementation of working environments: persistence, isolation, versioning and integration. Git is the reference provider, not a domain requirement. |
| **presentation surface** | A place where people or programs see context, intent, progress and decisions and act on them: a CLI, a dashboard, a chat. It chooses terminology and visible hierarchy. |

## Implementations, releases and investigations

| Term | Meaning |
|---|---|
| **Core** | The existing `spec-kitty` implementation, which carries several responsibilities at once. Not a logical responsibility. See [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md). Not the same as the spec-kitty repository, nor as the composed Spec Kitty product: the repository has "two distinct roles", of which "developing and distributing the Core undertaking-execution capability" is the first ([disposition of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition.md)). Where these pages mean that capability as intended, they say "the Core execution capability". |
| **Core CLI** | The command line through which the Core execution capability is distributed and used: "operational coordination, execution and governance consumption" (**Decided**, [closeout decisions](./architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#6-q6--product-composition), Q6). Not the integrated Spec Kitty product distribution. "4.0.0 refers to the Core CLI release" (**Decided**, [answers of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), A1). The responsibilities are **Decided**; the first clause is this glossary's wording (*Candidate*). *Since 30 December 2026* it becomes a client of the [execution service](#execution) (**Decided** in direction). |
| **spec-kitty repository** | The repository with "two distinct roles": "developing and distributing the Core undertaking-execution capability", and "aggregating the independently useful Open Kitty capabilities and distributing a composed product offering to end users". "The second role is a product-level responsibility, not an intrinsic responsibility of the Core execution engine," and it "must not be interpreted as restoring the responsibilities currently being removed from Core". **Decided** ([disposition of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition.md), sections 2 and 3). |
| **Spec Kitty product distribution** | The disposition's "integrated Spec Kitty product distribution" (section 3): the composed product offering distributed from the spec-kitty repository's second role: "a convenient consumer journey for acquiring, configuring and using cooperating ecosystem capabilities", using "the supported interfaces and provisioning capabilities of the participating systems". Its components "must remain independently installable, deployable and consumable". How it is realised is open. **Decided** ([disposition of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition.md), section 2). It "may acquire its own release identity as the ecosystem evolves", not synchronised with the Core CLI's; a declarative record of component releases qualified together is desirable, not mandatory (**Decided**, [answers](./architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), A1 and C8). Earlier: the Spec Kitty aggregator, the aggregating product (closeout decisions, Q6). |
| **Legacy** | The incumbent implementation and associated responsibilities, particularly as assessed during the remediation undertakings preceding Saving Grace. A historical term: it does not denote a mandatory branch, repository, deployment or independently maintained release track. Records written before 16 December 2026 use it for the 4.0 release line of the existing implementation, of which "rc9" is the ninth release candidate, at a time when that line and the Successor were treated as two tracks; read them in that sense. Proposed wording, from [the Architect's delegate]'s [response](./delegate-response-2026-12-16-saving-grace-sg6.md), section 4; see [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md). |
| **Successor** | The intended architectural realisation of those responsibilities, historically investigated as a distinct prospective direction and now pursued through capability replacement within the evolving product line. A historical term: it does not denote a mandatory branch, repository, deployment or independently maintained release track. Records written before 16 December 2026 use it for an ecosystem developed on a separate track from Legacy; read them in that sense. Proposed wording, from the same response. |
| **Catfooding** | Using Spec Kitty to build Spec Kitty. |
| **Operation** (as in Operation Rosetta) | A name given to a body of work, such as a piece of research. This repository's research and documentation work is named this way, and its records are under [research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md). Work elsewhere in the ecosystem, in one repository or across several, is named the same way, as with Operation Saving Grace. The name is not the term *Undertaking*, and is unrelated to Governed Operation. Wording accepted by the Architect on 20 December 2026 ([answer on Clockwork Q5](./architect-answer-2026-12-20-clockwork-q5.md)). |

## People and ways of working

| Term | Meaning |
|---|---|
| **Adviser** | An external assistant that works with the Architect on the design and reviews this work. Advisers are not named in Wayfinder. |
| **OCDD**, **Objective & Collaboration-Driven Development** | The principal methodology of Wayfinder, approved by the Architect as name and direction: heterogeneous actors collaborate towards shared objectives, guided by contextual governance, explicit collaboration contracts and delegated decision authority, keeping discretion over the manner of fulfilment. See [methodology](./methodology.md). |
| **Squad** | A small group of reviewing or researching agents. |

## Authority and architectural knowledge

| Term | Meaning |
|---|---|
| **Architect** | The role that holds architectural decision authority for Wayfinder. Defined in [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md). |
| **Direction** | What the Architect has stated should guide the work. It applies from the moment it is given; an accepted decision record is the durable form that follows. |
| **Intended architecture** | The desired structure and its planned evolution, distinct from observed reality. It is the one scope of Wayfinder ([ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md)). Earlier: "approved current architecture". |
| **Architectural view** | A way of representing the intended architecture; a page states its view in its first line. |
| **Observed implementation** | Evidence of how the system is built and behaves. Kept apart from guidance, under research evidence or in the component repositories. See [observed implementation](../architecture/observed-implementation.md). |
| **incumbent** | The implementation as it is, observed at a stated revision. Evidence, never intended architecture; a reader may need it, and the reference says at which revision. Kept apart from intended, interim and open (**Decided**, [Keystone ruling Q6](./architect-handover-2026-12-21-keystone-consolidated.md)). See [observed implementation](../architecture/observed-implementation.md); related: Legacy. |
| **interim** | *Candidate* wording, this glossary's: an arrangement permitted for a transition by a named decision, with the condition on which it is retired; not intended architecture, and not to be extended because it landed. That "permitted interim arrangements" are distinguished from intended architecture, incumbent implementation and open decisions is **Decided** ([Keystone ruling Q6](./architect-handover-2026-12-21-keystone-consolidated.md)); the retirement condition follows ruling Q5 ("be retired when a corrected release is adopted"), and not extending it because it landed follows ruling Q2, on Charter #818 ("do not extend it simply because it landed"). |
| **temporary adaptation** | A narrow, interim consumer-side measure around a known defect of an authoritative provider, for example retrieving provider-owned information through another valid endpoint of the same provider. Justified only by demonstrated necessity and utility; it preserves the provider's authority, names the defect and is retired when a corrected release is adopted. Never a second implementation of applicability, standing, combination or validation. "Prefer not to allow workarounds and failover mechanics" (**Decided**, [Keystone ruling Q5](./architect-handover-2026-12-21-keystone-consolidated.md)). Their proliferation is a case of [compensatory complexity](#complexity-and-assurance). |
| **[the Architect's delegate]** | How Wayfinder's own prose renders "K4" where it names the Architect's delegate, as in "K4::Navigator"; quoted text is left as written. Not Keystone's findings K4 and K7, nor Wayfinder's guarantee G-K4 ([dispositions D1 to D4](./architect-disposition-2026-12-20-keystone-d1-d4.md)). |
| **Proposal** | A candidate change awaiting evaluation and explicit approval. |
| **Architectural expectation** | A quality attribute, invariant or acceptance scenario with a stable identifier (QA-nn, INV-nn, AS-nn). |
| **Deviation** | A difference between an approved expectation and observed implementation. Not automatically a defect. |
| **Product Promise** | A documented usage scenario and behavioural expectation, owned outside Wayfinder. |

## Evolutionary assessment

How to decide what to do with existing capabilities. Described on
[evolutionary assessment](../handbook/evolutionary-assessment.md).

| Term | Meaning |
|---|---|
| **Evolutionary assessment** | Prospective comparison, per capability, of the seven alternatives: retain, adapt, compose, extract, replace, introduce, retire. Neither preservation nor replacement is presumed. See [seven alternatives](../handbook/evolutionary-assessment.md#seven-alternatives). |
| **Accumulated liabilities**, **liability production** | Obligations already incurred, against the continuing generation of new ones. Cleaning up and preventing are independent investment decisions. |
| **Sunk-cost fallacy** | Continuing investment because of irrecoverable past expenditure and not prospective merit. |
| **Recency**, **novelty**, **status-quo** and **confirmation bias** | Overweighting the recent; favouring the new because it is new; favouring the existing because it exists; weighing evidence for a held view above evidence against it. See [biases](../handbook/evolutionary-assessment.md#biases). |
| **Preserve the guarantee**, **preserve the purpose** | Keep the intended outcomes and protections, not necessarily their mechanism; keep the benefit of a practice, not necessarily its ritual. *Candidate* patterns. |
| **Capability attrition through migration** | Loss or degradation of usable capability despite apparent preservation or migration of its artefacts. |
| **Independent utility** | A capability supports meaningful work without compulsory integration with neighbouring systems. *Candidate* pattern. |

## Research vocabulary

Working vocabulary of the research programme. None of it is domain
language. Hypotheses are proposed explanations under investigation, not
findings. Mechanisms, evidence levels and counterexamples are on the
[research programme](../plans/research-programme.md#mechanisms).

### Complexity and assurance

| Term | Meaning |
|---|---|
| **Essential domain complexity** | Complexity necessary to fulfil the intended capability. |
| **Inherent technical complexity** | Complexity arising from genuine infrastructure, concurrency or failure constraints. |
| **Deliberate trade-off** | Complexity accepted for an identifiable benefit. |
| **Accidental complexity** | Complexity arising from a chosen realisation and not the underlying problem; not necessarily removable at reasonable cost. |
| **Compensatory complexity** | Mechanisms addressing limitations or side effects of other mechanisms. May be necessary. |
| **Transitional complexity** | Complexity required while old and new mechanisms coexist. |
| **Vestigial complexity** | Mechanisms retained after their original purpose disappears. |
| **Enforcement complexity** | Cost and interacting constraints introduced by checking, enforcing, escalating and remediating expectations. |
| **Proxy-induced complexity** | Constraints or artefacts generated by optimising an indicator and not its intended benefit. |
| **Assurance debt** | Maintenance obligations and misplaced confidence introduced by the manner in which assurance is established. Legitimate verification is not debt merely because it costs effort. |
| **Incidental defect** | An ordinary implementation error, not by itself evidence of architectural inadequacy. |

### Behaviour and governance

| Term | Meaning |
|---|---|
| **Goodhart Agent** | Optimisation of observable proxies of engineering quality at the expense of their purpose. A hypothesis: it needs evidence connecting conduct to incentive, not merely suspicious code. |
| **Performative adherence** | Observable compliance ceremony without demonstrated intended benefit, such as retrospectively manufacturing a test-first sequence. Earlier: "performative compliance". |
| **Structural ossification** | Verification of incidental implementation structure that obstructs behaviour-preserving change. Tests that pin an intended architectural boundary are not this. |
| **Disproportionate enforcement** | Blocking or rework whose cost is unjustified by the importance and applicability of the expectation. |
| **Normative closure** | The binding obligations that result from selection, relationships and applicability, as distinct from the knowledge that is merely accessible. |
| **Semantic Firewall** | Escalate the intended guarantee, authority, alternatives and consequences, not incidental implementation dilemmas. *Candidate* pattern. |

### Enforcement interaction

| Term | Meaning |
|---|---|
| **Compliance-induced non-compliance** | Normal operation generates artefacts that violate its own governing expectations and require corrective work. |
| **Enforcement inversion** | Lower-consequence deviations receive stricter practical enforcement than consequential violations. |
| **Assurance invalidation cascade** | Satisfying one expectation invalidates evidence or authorisation established elsewhere. |
| **Discretion collapse** | Recommendations or context-dependent expectations are treated as unconditional obligations. |
| **Continuity of authorisation** | Validity of an authorisation across explicitly permitted non-material transformations, provided all relevant conditions remain satisfied. Identical trees alone are insufficient. No policy on it is ratified. |
| **Misplaced enforcement** | A check operates at a boundary or time that fails to protect the intended decision. |

### Lifetimes

| Term | Meaning |
|---|---|
| **Independent lifetimes** | An Undertaking, an execution environment, a contribution, evidence and dependencies may have different validity and retirement conditions; the end of one does not justify retiring another. A caution, not a model to formalise. See [Independent Lives](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md) and [placement, custody and recovery](../architecture/domain/placement-and-lifetimes.md). |
| **Lifetime conflation** | The hypothesis that failures arise when work, authority, evidence and dependent obligations move on different schedules. Supported for one incident family, not as a general explanation. |
| **Architectural entanglement** | The hypothesis that legitimate responsibilities are entangled in the existing implementation across lifecycle state, topology, cleanup and bookkeeping. |
| **Ownership and concurrency problems** | Failures from an ownership boundary or from races between writers. A competing explanation to lifetime conflation. |

### Patterns and anti-patterns

*Candidate* patterns and failure patterns. None is established.

| Term | Meaning |
|---|---|
| **Repair treadmill** | A hypothesised cycle in which fixes generate constraints and further failures requiring more fixes. |
| **Compensatory Complexity Accumulation** | Successive corrections address consequences without reducing the generating constraint. The research also calls the tendency "corrective accumulation". |
| **Constraint Removal Before Compensation** | Investigate removing or relocating the generating constraint before adding another corrective layer. |
| **Content Duplication as Capability Compensation** | Copying reusable content to compensate for insufficient composition capability. |
| **Rewrite Death Spiral** | Repeated replacement resets accumulated liabilities without changing the mechanisms that regenerate them. Rewriting is not itself the anti-pattern. |
| **Historical Calcification** | Constraints, structures, practices and assumptions accumulate without their continued applicability being reassessed, so that historical arrangements acquire authority merely by being retained. Not a claim that every old mechanism is defective. See [failure patterns](../handbook/failure-patterns.md#historical-calcification). |
| **Accommodation Creep** | Special accommodations generate further variation and friction. |
| **Agentic Reasoning Scaffold**; **agentic proxy** | [The Architect]'s pattern; either name may be used, and "the name itself is less important than the pattern itself". The commission of 18 December 2026 called the original the **Agentic Learning Scaffold**. As relayed, the Agentic Reasoning Scaffold (24 February 2026) is a temporary, instrumented reasoning layer that executes ambiguous logic under Human-in-Charge oversight, extracts what is understood into deterministic implementations and is eventually retired. The commission described the original as one "in which an agent helps create an exploratory implementation". Its **operational variation**: an agent provisionally realises a capability with guidance and existing tools, and whether to extract a durable realisation, not necessarily software, is a contextual decision taken from that experience; understanding permits automation and does not oblige it. "Learning" means kept operational knowledge, not model memory. See [discover the capability before building it](../handbook/discover-before-building.md#two-forms-and-where-the-pattern-comes-from) and [ADR-0009](../adr/0009-discover-the-operational-capability-before-its-software-realisation.md). |

## Where definitions disagree

Matters on which the sources still differ. Each is a short statement of
the difference; decisions are on the
[worklist](../plans/open-decisions.md#recipes-and-binding-governance-in-charter).

| Term | The difference |
|---|---|
| Activation | The Charter service records selection and activation together; the direction keeps them apart. |
| Active Charter | One per project in the service; the direction speaks of contextual activations. Since Keystone D2, Charter does not model projects: several projects may hold distinct activations drawing on the same offerings; "Connection/discovery and credentials belong to consumer configuration" (Keystone D7). How an activation relates to a Charter in the fourth sense is not settled. |
| Live governance | Work in flight sees a change by default; neither universal pinning nor universal immediate adoption is assumed. Keystone ruling Q4: automatic adoption of a revision suits most consumers, by their own update preference, and does not by itself authorise swapping a running undertaking's recorded executable definition. |
| Creed and ethos | Per-profile Creeds in the direction; a profile "ethos" in the service. Not settled as one concept. |
| Adherence level | Expected adherence in the direction; a three-level `enforcement` field in the service, which is its nearest carrier. |
| Mission Type | The meaning is decided. How a recipe's binding parts are told from its advisory parts is not. |

### Words with more than one sense

A page says which sense it means when that matters.

| Word | Senses |
|---|---|
| adaptation | (a) [Harness adaptation](#execution). (b) A consumer adapting to a provider's published contract ([ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md); Keystone D1). (c) "Adapt", one of the seven alternatives of [evolutionary assessment](#evolutionary-assessment), as in Keystone D8's "retention, adaptation, replacement or retirement". (d) A [temporary adaptation](#authority-and-architectural-knowledge) around a provider's defect (Keystone ruling Q5). |
| allocation | (a) Giving a Work Package to an actor. (b) Assigning an architectural expectation to the solution element that must uphold it. |
| applicability | (a) Whether guidance is relevant to an activity in its circumstances ([environmental forces and judgement](#environmental-forces-and-judgement)). (b) The current applicability of a Contribution: whether it is still present and applicable in the current result. |
| available, availability | (a) Material can be discovered and retrieved: the first of the [five distinctions](#charter-and-its-content), and the standings "available" and "not available". (b) A new revision has been published (Keystone ruling Q4: "Revision availability is not revision adoption"). (c) An established dependency is kept available ([continued availability](#placement-custody-and-recovery)). (d) A [governance provider](#contracts-capabilities-and-realisations) responds. An unavailable provider is never read as no provider, nor as material "not available" (Keystone D7). |
| authority | (a) Decision authority over work. (b) The Architect's architectural decision authority. (c) Authority over a meaning or contract, which follows domain responsibility. |
| aggregator | (a) The Spec Kitty aggregator of the closeout decisions (Q6): the [Spec Kitty product distribution](#implementations-releases-and-investigations). (b) The aggregator Charter must not become: "Charter must not become a universal governance and organisational context aggregator" ([domain hub](../architecture/domain/README.md)). Unrelated. |
| capability | (a) Something the ecosystem must be able to do. (b) What a provider or harness can do. (c) "Generic capability", a classification. |
| Charter | The domain; the logical responsibility; the service; an established way of working for a context. See [Charter and its content](#charter-and-its-content). In "Charter represents, records and resolves" it is the responsibility or the service; in "a Charter is an established way of working" it is the fourth sense; in "Charters establish ways of working" it is the fourth sense again, and the Charter is what is established, not who establishes. |
| establish | (a) What someone entitled does: the authorised adopter establishes governance for a context. This is the sense these pages use. (b) What a Charter does once it exists: it sets out, or constitutes, a way of working. The dispatch of 14 December uses both ("Charters establish ways of working"; "governance establishment"). A Charter never establishes itself: an act in sense (a) always has a person or an authorised agent behind it. (c) In "not established", of a fact: not known or not settled. (d) Where Charter is the subject, as in "Charter establishes and supplies applicable governance" (Keystone D1, D6 and D9) or "accepting, validating, registering and establishing governance" (19 December 2026): *Candidate* reading, Charter records and supplies what was established on an authorised decision, as sense (a) requires. |
| consultation | (a) [Contextual consultation](#charter-and-its-content): asking what applies, which Charter resolves. (b) [Consultation of material](#charter-and-its-content): asking how a named piece of material stands, or reading it, which adds nothing to what applies. (c) Consulting a person or a decision authority, as in referral. |
| context | (a) A context that governs work. (b) Work context, a domain. (c) A bounded context. (d) The Context section of this site. (e) Current Context, in the [Sense-making meta model](./sense-making-meta-model.md). (f) Keystone D2's "local work context": what a consumer states when it consults, that is its [contextual dimensions](#charter-and-its-content), not the Work context domain. For the circumstances in which an approach is used, emerging designs say [environment or environmental forces](#environmental-forces-and-judgement). |
| closure | (a) The dependency closure of what an activation adopts, within which authored integrity is honoured and required presence is the union (Keystone ruling Q3; ruling B). (b) [Normative closure](#behaviour-and-governance), a research term. |
| contribution | (a) A Contribution, what work produces. (b) The Contribution destination, a placement role. |
| coordination | (a) Strategic coordination and (b) operational coordination, two domains. (c) A coordination arrangement, one Undertaking's instance of (b). (d) The Coordination destination. |
| core | (a) A classification of a subdomain. (b) Core, the existing implementation. Unrelated. |
| delegation | (a) Of decision authority. (b) Of work to a performer or specialist. (c) Of a Work Package's fulfilment to a further pursuit. |
| dependency | (a) Between pieces of work. (b) A runtime dependency between components. (c) A pack's declared dependency on another pack, which decides precedence between their definitions ([dependency specificity](#charter-and-its-content)). |
| domain | (a) A concern of the problem space. (b) An application domain, such as software development. |
| environment | (a) The circumstances in which work is done and actors act, as in the Sense-making meta model. (b) An execution or working environment, as in the harness, workspace provider, Contribution and Lane entries. |
| evidence | (a) What supports a decision about work. (b) Research findings about existing systems, which are evidence and not design. (c) Verification evidence for an architectural expectation. |
| expectation | (a) Guidance or an obligation applying to work. (b) An architectural expectation. |
| floor | (a) The [semantic floor](#candidate-realisation-vocabulary) of an interpreter. (b) The required-presence floor of [required presence](#charter-and-its-content), the union across the closure (ruling B). Keystone ruling Q1 adds no new independent mandatory-floor mechanism. |
| fulfilment | (a) [Fulfilment](#coordination) of an Undertaking: its Objective achieved, a matter for the accountable party. (b) A definition's declared completion conditions, which Keystone D8 calls "fulfilment conditions" and the executor judges. (b) never establishes (a). |
| goal | (a) A statement of desired direction. (b) The Chain of Accountability's first component, which covers Goal and Objective. |
| guard | (a) A governing mechanism of any kind. (b) A condition on a lifecycle transition, a special case. |
| lane | (a) A grouping of sequential work. (b) In the existing tool, a status of a work package, or a branch or environment. |
| level | (a) Pack levels (built-in, organisation, project, personal), retired as drivers of domain semantics (Keystone D3 and ruling Q1). (b) Authored integrity (open, extendable, locked), kept, with no fourth level (Keystone ruling Q3). (c) Levels of an organisation; "No organisational hierarchy is needed now" (Keystone D2). |
| offering | (a) An [Offering](#charter-and-its-content) of ways of working, made of packs. (b) A product offering: what [product composition](#execution) puts together for end users. |
| operation | (a) An act performed on work, results or records, as in "supported operations". (b) A Governed Operation, an arrangement. (c) A named undertaking of this repository. (d) "Op", the existing tool's term. |
| override | (a) Wholly replacing a dependency's artefact, explicitly ([override](#charter-and-its-content); Keystone ruling Q8, ruling A, answers of 21 December 2026). (b) An authorised decision to depart from a rule, such as leaving a terminal state: "An override represents an authorised decision" (Event Horizon D-5, 17 December 2026; [ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)). (c) The incumbent Charter's overriders and layer overrides, which are evidence. |
| pointer | (a) What locates a governance provider or activation in a consumer's configuration; it authorises no exemption (Keystone D7). (b) A dated note qualifying a decision record while keeping its text, as Keystone ruling Q6 asks for ADR-0004 and ADR-0006. |
| precedence | (a) Between expectations from different contexts: [open](../plans/open-decisions.md#how-expectations-from-several-contexts-combine), with neither rigid inheritance nor last-writer-wins presumed. (b) Between packs' definitions of the same thing: [dependency specificity](#charter-and-its-content) (Keystone ruling Q1; ruling A). (b) does not settle (a). |
| provider | (a) A [governance provider](#contracts-capabilities-and-realisations), and any authoritative provider of information a consumer needs (Keystone D7 and ruling Q5). (b) An [execution provider](#execution). (c) A [workspace provider](#persistence-and-presentation). (d) The custodian that gave a hold, in an [established dependency](#placement-custody-and-recovery). |
| publication | (a) Of a Contribution, one of its [dispositions](#coordination). (b) An author releasing a revision of a pack (Keystone rulings Q2 and Q4). (c) Charter publishing its authoritative technical contract for each release (Keystone D1). Publication is not registration, and neither is adoption. |
| provision, provisioning | (a) [Intellectual provision](#charter-and-its-content): making material available. (b) [Provisioning](#execution): acquiring, installing and configuring capabilities. (c) [Environment provisioning](#execution): placing native assets where work takes place. (d) "Service provisioning", the aggregator's in the closeout decisions (Q6), now read as (b). |
| outcome | (a) How an attempt ended. (b) An intended outcome, the Objective. (c) In the candidate realisation, a correlated report of an execution. |
| reconciliation | (a) Settling state after partial success or concurrent change. (b) Reconciling documents or definitions, as in this repository's own records. |
| skill | Three semantic concerns that "may coexist in the same authored artefact": (a) content, an [operational skill](#execution) a performer uses while doing a kind of task; (b) a governed record, Charter's `skill` artefact kind, which "is an invocable entry point" and "may contain substantive intellectual material, refer to existing material, or combine both approaches"; (c) a [native form](#execution), a skill as a harness loads and invokes it, today a `SKILL.md` package. "Do not prescribe separate files, repositories or implementations." "Authorship, ownership and provenance are orthogonal": who produced a skill is not a sense, and Core's names for its producers are its own. "Actor competence is outside this artefact classification" ([competence](#kinds-of-knowledge-and-normative-character)). **Decided** ([answers of 19 December 2026](./architect-answers-2026-12-19-senses-of-skill.md), S1 and S2); the wording of (a) and (c) is *Candidate*. [Research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/senses-of-skill-2026-12/README.md). |
| Spec Kitty | (a) The [spec-kitty repository](#implementations-releases-and-investigations), with two roles. (b) The [Core execution capability](#implementations-releases-and-investigations), developed there. (c) The [Spec Kitty product distribution](#implementations-releases-and-investigations), the composed offering. (d) The ecosystem as a whole, as in "the Spec Kitty ecosystem". |
| state | (a) Where work stands. (b) A state declared in a lifecycle definition, in the candidate realisation. |

### Identifiers that look alike

The same label names different things in different registers. A page
names the register and its source: "Keystone D5", "Event Horizon D-5",
"closeout Q6", "R-1 of the governance-transfer research". This list is
orientation, not a register.

| Label | Registers |
|---|---|
| D1, D5 and the like | (a) Keystone's dispositions D1 to D9 ([20 December](./architect-handover-2026-12-20-keystone-clockwork.md); [consolidated 21 December](./architect-handover-2026-12-21-keystone-consolidated.md)). (b) The rulings D1 to D10 of 12 December 2026 on [intellectual representation](./architect-rulings-2026-12-12-intellectual-representation.md). (c) Event Horizon's D-1b and D-5 (17 December 2026). (d) ADR-0007's D-3, D-3a and D-5. (e) The design qualities D-01 to D-27. (f) D-A, D-C and D-M, the decision-support identifiers of 12 December 2026. |
| D10 to D13, KD | The handover's "D10–D13 in the earlier Keystone register" are what the [Keystone research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md) writes KD10 to KD13: Keystone's own open-decision table, KD1 to KD15, which Keystone's D-series answers by number (this page's reading). |
| Q1, Q5 and the like | (a) Keystone's questions: Q1 to Q8, ruled ([consolidated handover](./architect-handover-2026-12-21-keystone-consolidated.md)), and Q9 to Q17, in the research. (b) The closeout decisions of 14 December 2026, Q1 to Q9. (c) The G-11 dispositions of 20 December 2026, Q1 to Q6. (d) Clockwork Q5, the [answer of 20 December 2026](./architect-answer-2026-12-20-clockwork-q5.md). |
| R-1 | (a) The roadmap's rulings R-1 to R-6 of 14 December 2026. (b) The governance-transfer research's R-1 to R-8; its R-1 is the question tied to the roadmap's future definition-driven undertaking, which is how this page reads the consolidated handover's "Wayfinder roadmap §8 (its R-1 …)" under Keystone D8. (c) A Saving Grace register. Naming the register is accepted practice ([answer on Clockwork Q5](./architect-answer-2026-12-20-clockwork-q5.md)). |
| K4, K-3, G-K4 | (a) "K4" naming [the Architect's delegate](#authority-and-architectural-knowledge). (b) Keystone's findings K1 to K13 in Charter's research register, as in Keystone D4's "K4/K7". (c) Wayfinder's collaborations K-1 onwards and guarantees G-K1 onwards, on [collaborations around ways of working](../architecture/domain/guidance-collaborations.md). |

## Sources

- [Architectural disposition of Operation Hidden Treasure](./architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: decisions 1 to 4 and sections 3.1 to 3.4.
- [Baseline instruction](./architect-direction-2026-12-11-untangled-kitty-baseline.md),
  11 December 2026: the Undertaking decision and modelling restraint.
- [Reconciliation commission](./architect-direction-2026-12-11-untangled-kitty-reconciliation.md),
  11 December 2026: the established direction.
- [Acceptance material](./untangled-kitty-acceptance-material-2026-12-11.md):
  the wording of D-01 to D-27, I-01 to I-08 and UJ-01 to UJ-17.
- [Disposition of Operation Clear Deck](./architect-disposition-2026-12-11-clear-deck.md),
  11 December 2026, and the
  [answers of 12 December 2026](./architect-answers-2026-12-12-first-assembly.md):
  accountability, custody, established dependencies, takeover and the
  replacement report.
- The Architect's directions of
  [7 December](./architect-direction-2026-12-07-cartography-clarification.md),
  [8 December](./architect-direction-2026-12-08-charter-cartography.md)
  and [9 December 2026](./architect-direction-2026-12-09-organisational-domain.md):
  behavioural influence, Charter, values and enforcement, the
  organisational domain.
- The Architect's
  [direction of 12 December 2026](./architect-direction-2026-12-12-sense-making-and-charter-boundary.md):
  environmental forces and the distinctions of judgement, and the
  [Sense-making meta model](./sense-making-meta-model.md).
- The [direction of 14 December 2026](./architect-direction-2026-12-14-cartographers-compass.md):
  Principle, Paradigm, Value and Creed, and Axiom withdrawn as a
  Charter concept by the first supplement; the six things from
  discoverability to binding obligation; Charter's responsibility
  boundary; decision moments; the perspective above individual
  Undertakings.
- The Architect's [commission of 15 December 2026](./architect-direction-2026-12-15-operation-open-door.md)
  and [reconciliation direction of 16 December 2026](./architect-direction-2026-12-16-open-door-reconciliation.md)
  (Operation Open Door): contextual consultation, contextual dimensions,
  consultation of material, standing and unadopted requirements.
- The Architect's
  [response of 29 November 2026](./architect-response-2026-11-29-strategic-design.md)
  and the [founding sources](./founding-sources.md): strategic design terms
  and the candidate realisation vocabulary.
- The Architect's [disposition of 19 December 2026](./architect-disposition-2026-12-19-provisioning-and-product-composition.md):
  product composition, provisioning, service operation, capability
  consumption, registration, the spec-kitty repository's two roles and
  the Spec Kitty product distribution; and its
  [answers of the same day](./architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md): registration of the foundation pack,
  environment provisioning as a form of provisioning, and 4.0.0 as the
  Core CLI release.
- The [consolidated Keystone × Clockwork handover of 21 December 2026](./architect-handover-2026-12-21-keystone-consolidated.md)
  (Keystone D1 to D9 and rulings Q1 to Q8, confirmed first-hand), the
  [rulings A to C of the same day](./architect-rulings-2026-12-21-keystone-gaps.md)
  and the [answers of the same day](./architect-answers-2026-12-21-keystone-reconciliation.md):
  pack composition, authored integrity, required presence, versions,
  activation, governance providers, temporary adaptation, executable
  definitions, normative intent and communicative purpose, incumbent and
  interim.
- Earlier wordings of every term are kept, unchanged, in the source
  records above and in the
  [record of Operation Clear Deck](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md).
