---
title: Untangled Kitty reconciliation
description: Current understanding after the Architect's decisions of 11 December 2026, the architectural worklist of open decision topics, and the record of the first pass.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, historical-record, untangled-kitty, reconciliation, undertaking, operational-coordination, open-questions]
audience:
  - profile: architect
    guidance_text: Read the current understanding, then the architectural worklist and the findings that depend on an open interpretation. Each UK entry says whether it is settled or open.
  - profile: kitty-maintainer
    guidance_text: The current understanding says what holds now. The record of the first pass shows which earlier wording was superseded, and why. Nothing here assesses an existing repository.
  - profile: software-engineer
    guidance_text: The concepts are semantic levels, not entities, services or states. The decision topics say what is deliberately left open and what the alternatives would change.
  - profile: innocent-bystander
    guidance_text: Start with the current understanding. The rest of the page is the questions still open and the record of how the understanding was reached.
related:
  - research
  - architecture/domain
  - research/cartography/reconciliation
  - research/cartography/questions
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/placement-and-lifetimes
  - research/untangled-kitty/capability-and-collaboration-views
  - research/untangled-kitty/coordination-scenarios
  - research/untangled-kitty/untangled-kitty-critical-review
  - context/methodology
  - context/methodology-in-practice
  - context/glossary
  - plans/open-decisions
  - handbook/evolutionary-assessment
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: The reconciliation commission. Its section 2 is the established direction stated under Current understanding; its section 7 asks for the decision topics.
  - ref: context/architect-direction-2026-12-11-historical-calcification
    note: The companion on Historical Calcification, applied to how this page was reorganised.
  - ref: context/architect-direction-2026-12-11-untangled-kitty
    note: The first commission, sections 1 to 21, which the first pass reconciled.
  - ref: context/design-debrief-2026-12-11-untangled-kitty
    note: The design debrief the first commission names as its source.
  - ref: context/architect-direction-2026-12-11-untangled-kitty-baseline
    note: The baseline instruction. Section 1 decides Undertaking. Sections 2, 4 and 5 give direction on modelling restraint, the worklist and the capability assessment.
  - handbook/design-from-the-problem
  - ref: context/untangled-kitty-acceptance-material-2026-12-11
    note: The recovered acceptance material. Desiderata D-01 to D-27, invariants I-01 to I-08, journeys UJ-01 to UJ-17 and their criteria. Agreed design direction and candidate criteria.
---

# Untangled Kitty reconciliation

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> its current understanding is stated on the domain hub and its topic pages,
> and its open questions are in the one
> [worklist](../../plans/open-decisions.md). Only this note, the frontmatter
> and link targets have changed, and the pages it links to have been rewritten
> since.

This page holds three things, in this order:

1. the [current understanding](#current-understanding) that Operation
   Untangled Kitty arrived at, as the Architect's direction and decision of
   11 December 2026 state it;
2. the [questions for the Architect](#questions-for-the-architect), grouped
   into decision topics that form the
   [architectural worklist](#architectural-worklist), each with what is
   settled, what is open, the alternatives and their consequences;
3. the [record of the first pass](#record-of-the-first-pass): what was
   received, the commission section by section, the discrepancy register
   (`UKR-nn`), scenario coverage and the first review.

The record is kept for provenance. It does not govern. Where it and the
current understanding differ, the current understanding holds.

*View: domain decomposition.*

Standing: draft. Nothing here is approved by being written, and approval
belongs to the Architect
([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
Statements of direction say whose and when ([marks](#marks)). A line
beginning **Recommendation** is **Proposed here** and nothing more.

## Current understanding

**Direction, 11 December 2026.** The Architect's
[reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#2-established-architectural-direction),
section 2, states the established architectural direction. It takes in the
two items the [first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md)
called "explicitly approved": the introduction of Undertaking, and the
separation between undertaking identity and coordination arrangement.

**Decision (Architect), 11 December 2026.** The Architect's
[baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking),
section 1, decides what an Undertaking is:

- "An Undertaking represents the pursuit of an objective within an
  established scope."
- The objective and scope inform appropriate coordination arrangements,
  required roles and competencies, the allocation of responsibilities,
  applicable decision authority and operational execution. "These
  arrangements remain subject to contextual governance and organisational
  authority."
- "An Undertaking is identifiable and referenceable. Its objective, scope
  and operational arrangements may evolve through legitimate operations.
  Authorised actors determine whether to amend an existing Undertaking or
  establish another."
- "We do not require a separate commitment ontology, formal identity
  calculus or elaborate continuity mechanism."

**Candidate interpretation** (this page's reading, not part of the decision
or the direction). The earlier wording, "committed pursuit of an Objective",
is read as compatible with the decision: a pursuit taken up, "not merely
through considering possible work" (confirmed 7 December). The decision does
not restate the word "committed", and it requires no separate concept of
commitment to be modelled. What establishes an Undertaking stays open
([UK-58](#uk-58-what-is-and-is-not-an-undertaking)).

Independence from the arrangement, in the first row below, stands unchanged
as direction.

| Subject | The direction | Described on |
|---|---|---|
| Objective and Undertaking | An Objective describes an intended outcome. An Undertaking is the pursuit of an Objective within an established scope (the decision above). It is identifiable and referenceable, and its Objective, scope and operational arrangements may evolve through legitimate operations. It is independent of the coordination arrangement, Mission Type, workflow, coordinating actor, topology, storage, formality, and the number of actors or Work Packages. Adding coordination structure need not change its identity. | [Undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md) |
| Mission and Governed Operation | Useful names for recognisable coordination arrangements. They are not an exhaustive or necessarily mutually exclusive partition, and no binary classification is imposed. Direct invocation, human-led coordination, autonomous dispatch without a recipe, reusable Mission Types, progressive formalisation and arrangements not yet named are all accommodated. | [Coordination arrangements](../../architecture/domain/undertakings-and-coordination.md#coordination-arrangements) |
| Characteristics that vary independently | Coordination knowledge, coordinating actors, planning depth, decomposition, orchestration, concurrency, isolation, administrative formality, durability and traceability. Heavy orchestration can be administratively light. A single actor may need substantial coordination. A recipe dictates neither topology nor administrative structure. | [Coordination arrangements](../../architecture/domain/undertakings-and-coordination.md#coordination-arrangements) |
| Mission Types | Reusable coordination knowledge, not prerequisites. Ad hoc approaches, reusable recipes, contextual compositions and progressively developed approaches are all valid. Repeated useful collaboration may be codified. An Undertaking is not restarted or reconstructed because its coordination becomes more elaborate. | [Mission Types as reusable coordination knowledge](../../architecture/domain/undertakings-and-coordination.md#mission-types) |
| Work Packages and attempts | A Work Package is a coherent unit of intended work, distinct from an attempt to perform it. Retry, interruption and reassignment need not create a new package. Shared semantics should support direct and elaborate coordination without requiring the package to know its enclosing mechanism. Shared properties, lifecycle and allocation cardinalities remain open. Responsibility, accountability, allocation, participation, decision authority and actual attempts are distinguished. Joint work, two-person controls and offered work challenge a universal single-responsible-individual assumption. | [Work Packages and execution](../../architecture/domain/work-packages-and-execution.md) |
| Proportionate traceability | Keep enough about intent, responsibility, consequential decisions, work, results and outstanding obligations. No universal mandatory artefact set follows. Semantic information requirements are not prescribed document structures. | [Decisions and operational history](../../architecture/domain/decisions-and-operational-history.md) |
| Governance and authority | Governance may derive from organisational, project, repository, undertaking, coordination and work contexts, not solely from actor profiles. Guidance, obligations, decision authority, delegated discretion, technical permission and mechanical enforcement are distinguished. The organisational and coordination domains collaborate on accountability and authority. | [Contextual governance](../../architecture/domain/contextual-governance.md) |
| Operational history and evidence | Event distribution, durable history, current state, reconstruction, and the assessment of historical evidence against current circumstances are distinct. A bus or a ledger does not establish completeness or authoritative reconstruction. | [Decisions and operational history](../../architecture/domain/decisions-and-operational-history.md) |
| Lifetimes and placement | Completion, acceptance, incorporation, persistence, publication, retirement and continuing dependencies are distinct; none is inferred solely from another. Target, Contribution and Coordination are logical destination roles that may coincide or be distributed. Topology, placement and storage are independent concerns. Semantic invariants, candidate guarantees and hypotheses are distinguished. | [Placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md) |
| Methodology | Objective & Collaboration-Driven Development (OCDD) is the approved principal methodology. Specifications, tests, behavioural examples and recipes are useful instruments, not universally mandatory organising mechanisms. | [Methodology](../../context/methodology.md) |

```mermaid
flowchart TD
    O["Objective"] --> U["Undertaking"]
    U --> C["Operational coordination"]
    C --> A["Ad hoc or reusable approach"]
    C --> B["Human, agent or mechanism"]
    C --> D["Direct or decomposed work"]
    C --> F["Lightweight or elaborate formality"]
    C --> T["Concurrency and isolation"]
    C --> E["Durability and traceability"]
```

The diagram is the reconciliation commission's own, redrawn. Its branches
are characteristics that vary independently, not kinds of coordination.

**Modelling restraint. Direction, 11 December 2026.** The distinctions above
are meanings to keep apart. They are not a list of things to build. For
further elaboration the baseline instruction
([section 2](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#2-pragmatic-modelling-restraint))
asks that four things be told apart: information the system needs to
represent, operations it needs to support, guarantees those operations must
preserve, and decisions appropriately delegated to actors. "Not every useful
conceptual distinction requires a corresponding software abstraction." The
guidance has one home, [modelling restraint](../../handbook/design-from-the-problem.md#modelling-restraint) in the handbook.

### What the acceptance material adds

**Agreed design direction and candidate criteria (acceptance material, 11
December 2026).** The Architect has supplied the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md)
that the first pass did not hold
([UK-12](#uk-12-material-not-received)), with this standing: "The acceptance
material constitutes agreed design direction and candidate criteria, not
blanket ratification of implementation consequences." Its own
[status](../../context/untangled-kitty-acceptance-material-2026-12-11.md#status-and-use)
says the reconciliation commission "governs terminology and authority". The
source record is the one home of its text. These pages cite it by identifier
and do not copy it.

| Part | What it is, in its own words | How these pages use it |
|---|---|---|
| [Desiderata D-01 to D-27](../../context/untangled-kitty-acceptance-material-2026-12-11.md#3-design-desiderata) | "the guiding qualities of the intended operational coordination domain", which "provide a basis for evaluating alternative realisations later". It places "particular emphasis on D-01 and D-12": proportionate coordination and composability. | Qualities to evaluate against. Not requirements, and not a feature inventory. |
| [Invariants I-01 to I-08](../../context/untangled-kitty-acceptance-material-2026-12-11.md#candidate-operational-invariants) | "These are distinctions we must preserve. They do not imply that each requires a separate entity, event store, state machine or approval ceremony." "Sometimes several of these facts will legitimately become established through one action." | Semantic distinctions. They are "not complete collaboration contracts; responsibility, beneficiary, applicability, discharge and failure remain to be established". |
| [Journeys UJ-01 to UJ-17](../../context/untangled-kitty-acceptance-material-2026-12-11.md#5-user-journeys), with 85 acceptance criteria | "design probes" that "deliberately include software and non-software collaboration. If our model works only for Git repositories, we have probably modelled the wrong domain." | Probes of the design, and candidate criteria for each journey. How they map to Wayfinder's scenarios is on [coordination scenarios](./coordination-scenarios.md). |
| [Ten architecture review criteria](../../context/untangled-kitty-acceptance-material-2026-12-11.md#10-proposed-design-acceptance-criteria) | "Proposed review aid, not an additional automated compliance gate." | An aid when the reference is reviewed. Not a gate. |

The material agrees with the direction on every subject in the table at the
head of this section. It does not change the direction. It refines six of
the [decision topics](#decision-topics-at-a-glance), each of which says what
the material settles, supports or leaves open.

Three of its wordings are older than the direction and are read under it:

- D-24 speaks of "bounded activity without unnecessary Mission-level
  administration". Read as the administrative overhead of any arrangement.
  The material's own refinement says to "distinguish orchestration
  sophistication from administrative overhead in D-24", and its status says
  "Mission and Governed Operation are non-exhaustive arrangements".
- Its relationship diagram has a node "Allocated work". Read as the Work
  Package, which may or may not be allocated
  ([allocation and participation](#allocation-and-participation)). The
  diagram is "Not an entity model, exhaustive relationship set or
  cardinality specification."
- The review aid says "All twelve journeys". Read as all seventeen, as the
  source's editorial note asks: "Apply the intent to the expanded set,
  without introducing a new gate."

The material's identifiers `D-01` to `D-27` have the same form as Wayfinder's
[open decisions](../../plans/open-decisions.md) `D-01` to `D-16`. They are
different lists. On this page a desideratum is always called "desideratum
D-nn", and a bare `D-nn` with a link to the open decisions is an open
decision.

**Sufficiently resolved.** The identity and continuity of an Undertaking
([UK-53](#uk-53-identity-of-an-undertaking),
[UK-54](#uk-54-the-limit-of-not-a-record-or-entity)) are "sufficiently
resolved for the present architectural reference and capability assessment"
(baseline instruction, section 1). The operational questions kept from them
are under [undertaking identity](#undertaking-identity).

**Still open.** Each is a decision topic on the
[architectural worklist](#architectural-worklist) below. None blocks a
capability assessment by being open
([readiness](#readiness-for-a-capability-assessment)).

- The precise definitions of Mission and Governed Operation, and any further
  governance implications ([arrangement semantics](#arrangement-semantics-mission-and-governed-operation)).
- Shared Work Package properties and lifecycle
  ([shared package properties and lifecycle](#shared-work-package-properties-and-lifecycle)),
  and allocation cardinalities ([allocation and participation](#allocation-and-participation)).
- How the organisational and coordination domains collaborate on
  accountability and authority
  ([accountability and authority](#accountability-and-authority);
  [governance failure and exceptions](#governance-failure-and-exceptions)).
- The authority and completeness of history, and how gaps are detected
  ([history authority](#history-authority-and-proportionate-traceability)).
- Obligations of continued availability, preservation, recovery and
  retirement, which need contractual elaboration
  ([guarantees and independent lifetimes](#guarantees-and-independent-lifetimes)).
  The acceptance criteria now say what each journey expects of them. None
  says who owes it.

**Where a candidate invariant says more.**
[INV-03](../../architecture/invariants.md#inv-03-derived-representations-do-not-compete-with-authoritative-information)
says that Mission progression "is derivable from the authoritative event
record. Every other view is reconstructed from it". The direction says that a
bus or ledger does not establish completeness or authoritative
reconstruction. The invariant is a candidate and is not edited here; the
difference is carried by
[UK-10](#uk-10-authoritative-history-and-the-five-responsibilities).

**What these pages are not.** They are documentation of intended
architecture. They implement nothing, assess no existing repository, and do
not begin Operation Hidden Treasure. That assessment is to be commissioned
separately, and its brief will follow
([what comes next](#what-comes-next)).

*How this changed.* The first pass of 11 December recorded the design beside
earlier wordings, added dated notes rather than revising, and treated how far
the approval extended as a question
([UK-52](#uk-52-how-far-the-approval-of-11-december-extends)). The
reconciliation commission of the same day states the direction above and
asks for coherent current descriptions in place of stacked qualifications
(sections 1, 6 and 9). The first pass is kept as the
[record](#record-of-the-first-pass). The acceptance material and the
Switchyard synthesis, which the first pass did not hold, were supplied
afterwards and are taken up here
([UK-12](#uk-12-material-not-received)). The
[baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md) of the same day then decided what an Undertaking
is, asked for restraint in modelling, and said that the remaining topics are
a worklist and not blockers.

## Reading map

| Page | What it holds |
|---|---|
| [Undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md) | Project, Objective, Undertaking, operational coordination; Mission and Governed Operation as names for arrangements; the characteristics that vary independently; Mission Types as reusable coordination knowledge and the learning loop. |
| [Contextual governance](../../architecture/domain/contextual-governance.md) | Governance over the whole operational context; the contexts it derives from; what Charter, the organisational domain and operational coordination each do. |
| [Work Packages and execution](../../architecture/domain/work-packages-and-execution.md) | Work Package, Task, Execution Attempt and Results; progression; dispatcher and specialists; dependencies and lanes. |
| [Decisions and operational history](../../architecture/domain/decisions-and-operational-history.md) | Proportionate traceability, decisions and referral, the distinctions around operational history, and the guarantees to establish later. |
| [Placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md) | Placement roles and independent lifetimes; the design desiderata and the semantic invariants. |
| [Capability and collaboration views](./capability-and-collaboration-views.md) | The capability view and the collaboration view. |
| [Coordination scenarios](./coordination-scenarios.md) | The nine scenarios, elaborated, the behavioural view, and how the scenarios relate to the journeys UJ-01 to UJ-17. |
| [Critical review](./untangled-kitty-critical-review.md) | The challenge by specialised reviewers, with their disagreements preserved. Its questions are numbered on this page. |
| This page | The current understanding; the architectural worklist of decision topics; the findings that depend on an open interpretation; readiness for a capability assessment; the record of the first pass. |
| [Methodology](../../context/methodology.md) and [methodology in practice](../../context/methodology-in-practice.md) | Objective & Collaboration-Driven Development; how the initiatives relate; convergence as a possibility. |
| [Glossary](../../context/glossary.md) | One current definition per term, with its provenance; earlier wordings in their own section. |
| [Failure patterns](../../handbook/failure-patterns.md) | Historical Calcification, among others: past arrangements keeping authority without reassessment. |
| Source records | The [first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md), the [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md), the [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md), its [companion](../../context/architect-direction-2026-12-11-historical-calcification.md), the [acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md) and the [baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md). They are records and are not edited to track later decisions. |
| [Operation Switchyard](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md) | Research evidence derived from the Switchyard synthesis. Historical investigation evidence, not current implementation fact or approved remedy. |

How the initiatives (Wayfinder, Untangled Kitty, Legacy and Switchyard,
Hidden Treasure, Common Ground) relate is on
[methodology](../../context/methodology.md#collaboration-between-initiatives),
from sections 6 and 7 of the
[supplementary commission](../../context/architect-direction-2026-12-11-ocdd.md).
It is not repeated here.

### Marks

| Mark | Used for |
|---|---|
| **Direction, 11 December 2026** | The established architectural direction of the [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md), section 2, and OCDD as the approved principal methodology (its section 3). It includes what the first commission called "explicitly approved" (section 4). Also sections 2, 4 and 5 of the [baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md): modelling restraint, the worklist, and the capability assessment and independent progress. Direction is not page approval. |
| **Decision (Architect), 11 December 2026** | What an Undertaking is, as section 1 of the baseline instruction decides it. A decision by the Architect on a concept is not page approval, and it marks no page approved. |
| **Approved direction (Architect, 2026-12-11)** | The first pass's mark for the two items the first commission calls "explicitly approved architectural directions" (section 4), and for OCDD as the principal methodology of Wayfinder (supplementary commission, sections 1 and 10). Both are now within the direction above. The mark may still appear on pages written in the first pass. |
| **Architect's direction (2026-12-11)** | Stated in the first commission or in the design debrief it names as its source, and not restated in the reconciliation commission. "The Architect approves the conceptual direction, not every inferred consequence or potential implementation." (first commission, section 17). A statement under this mark is open to the challenge section 17 asks for. |
| **Agreed design direction and candidate criteria (acceptance material, 11 December 2026)** | A desideratum, invariant, journey or acceptance criterion of the [acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md), cited by its identifier. "Not blanket ratification of implementation consequences." A criterion is a candidate: it says what a journey expects, not who owes it. |
| **Architect's report (not verified)** | What the Architect reports about existing implementations. Never a fact about code. |
| **Candidate** | A refinement the sources leave as a working description. |
| **Proposed here** | The preparing agent's suggestion. |
| **Open** | Unresolved. Where it needs the Architect it has an id `UK-nn` [below](#questions-for-the-architect). |

### Five kinds of thing kept apart

The debrief's section 13 instructs: "Preserve distinctions between problem
domains, bounded contexts, logical responsibilities, capabilities and deployed
services. Do not infer a service from a box in a diagram." How the pages of
this undertaking keep it:

| Kind | How the pages treat it |
|---|---|
| Problem domain | Every page of the set declares *View: domain decomposition*. The concepts are described as meanings in the problem. Which existing domain holds Undertaking is not stated ([UK-53](#uk-53-identity-of-an-undertaking)); for Execution Attempt it is a question ([UK-30](#uk-30-where-execution-attempt-sits)). |
| Bounded context | None is drawn or changed. The one existing canvas, [Mission Coordination](../founding-solution-architecture/contexts/mission-coordination.md), stays as transcribed (UKR-12). Whether its boundary still fits is open ([UK-03](#uk-03-the-mission-engine-and-the-canvas)). |
| Logical responsibility | "Mission Engine" and "Events" appear only where an earlier page or source is quoted. No concept is allocated to either, and the logical architecture is not redrawn (UKR-04, UKR-28, UKR-47). |
| Capability | "Shared work capabilities" (Figure 3) and "Events capability" (Figure 12) are the debrief's labels and are read as abilities, not components. What exists is not mapped to them: "existing capability mapping is not presumed". |
| Deployed service | None is named or implied. What the Architect reports about Core and Kitty Events carries **Architect's report (not verified)**. |

This agrees with the handbook's
[seven distinctions](../../handbook/evolutionary-assessment.md#from-problem-to-deployment)
(UKR-63). The limit: the instruction is stated here for the set. The sibling
pages keep it through their view line and their guardrails, and do not each
repeat it.

## Questions for the Architect

The `UK-nn` questions of Operation Untangled Kitty, grouped into decision
topics. Each topic says what the direction of 11 December already settles,
what is open, the alternatives in view and what each would change. The
entries keep their ids and headings, so links to them hold; each begins with
its standing. `UK-13` to `UK-20` are rows of the table
[retained open](#retained-open-as-the-debrief-asks), and each is also named
in its topic.

The ids are local to this undertaking. They are separate from the domain
questions (`DA-`) and the open decisions (`D-`); where a question is the same
as one of those it says so and does not replace it. How the register was
built is in the [record](#how-the-question-register-was-built).

| Standing | Means |
|---|---|
| **Settled, to reconcile** | The direction of 11 December decides the point. The entry says where the current pages reflect it. What remains is bringing older wording into line. |
| **Supported consequence** | Follows directly from the direction. Stated as current understanding, open to the Architect's correction. |
| **Candidate interpretation** | A reading the pages use. It is consistent with the direction and not decided by it. |
| **Open** | A genuine question for the Architect. |
| **Sufficiently resolved** | The Architect has said the question is "sufficiently resolved for the present architectural reference and capability assessment". The entry quotes the decision, keeps the question as it was asked, and keeps any operational question that is genuinely consequential. |
| **For the assessment** | Better answered by examining existing capabilities in a capability assessment than by deciding now. |

An entry can carry two standings when the direction settles part of it.
Reviewer challenges are kept in the entries, in lines beginning
**Challenged in the critical review** and paragraphs beginning **Sharpened
by**. A challenge does not by itself supersede the Architect's direction
(reconciliation commission, section 8). Where it challenges the direction,
the entry says so and what would follow.

The first commission, section 18: "Do not block formalisation of the
established conceptual direction merely because these areas remain open."
"Equally, do not silently resolve consequential architectural questions
without appropriate authority."

### Most consequential for the next step

**Direction, 11 December 2026** (baseline instruction,
[section 4](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#4-outstanding-architectural-decisions)):
"Do not treat every unresolved question as a blocker to capability
assessment. Identify the specific findings or decisions that depend on a
particular unresolved architectural interpretation."

No open topic has to be decided before the assessment. It "may proceed with
explicitly qualified assumptions and conditional findings where the intended
architecture remains open" (section 5). The table says, for each open topic
an assessment is likely to meet, which kind of finding would be conditional
on it and what assumption to state with the finding. The kinds of finding
are the [eight the first commission lists](#eight-things-hidden-treasure-is-to-distinguish).

The selection and the suggested assumptions are **Proposed here**. They are
an aid to whoever writes or reads a finding. They are not a form to
complete, and the assessment brief may set them differently.

#### Findings that depend on an unresolved interpretation

| Open interpretation | Topic | A finding that would be conditional on it | Assumption to state with the finding |
|---|---|---|---|
| Who answers for an Undertaking, how the organisational and coordination domains share accountability and authority, and who is authorised to amend an Undertaking or establish another ([UK-57](#uk-57-who-answers-for-an-undertaking), with [UK-64](#uk-64-jointly-held-and-self-selected-work)) | [Accountability and authority](#accountability-and-authority) | "Misplaced responsibilities": that a capability places accountability rightly or wrongly above the Work Package, or lets the wrong party amend or establish an Undertaking. | Which alternative is assumed, for example that governance in each context says who answers. Report what the capability lets a context express. The verdict on placement is conditional. |
| Which of precedence, sufficiency and gap detection is wanted of operational history ([UK-10](#uk-10-authoritative-history-and-the-five-responsibilities); [INV-03](../../architecture/invariants.md#inv-03-derived-representations-do-not-compete-with-authoritative-information) says more than the direction) | [History authority](#history-authority-and-proportionate-traceability) | That a record is or is not authoritative, complete or sufficient to reconstruct from; "Missing operational guarantees" about history. | Which of the three the finding tests. Whether a capability keeps distribution, durable history, current state and reconstruction apart can be found without the assumption. Whether INV-03 is met cannot. |
| Who owes each guarantee, to whom, and what follows when it cannot be met ([UK-68](#uk-68-the-form-of-a-guarantee), [UK-11](#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)) | [Guarantees](#guarantees-and-independent-lifetimes) | Any finding that a guarantee is met or failed, including continued availability, preservation, recovery and retirement. | No owner is assumed. Report what the capability allows, prevents or forces against a journey's criteria. Where a verdict is given, name the obligor and the beneficiary it assumes. |
| Which Work Package properties are shared across arrangements ([UK-55](#uk-55-shared-work-package-semantics-property-by-property), with [UK-09](#uk-09-shared-progression-and-the-semantic-floor) and [UK-65](#uk-65-acceptance-when-one-actor-performs-accepts-and-incorporates)) | [Shared package properties](#shared-work-package-properties-and-lifecycle) | "Duplicated semantics", or that direct and coordinated work are or are not equivalent; that a lifecycle is or is not shared. | The properties compared, named one by one. The settled part needs no assumption: a Work Package is distinct from an attempt, and retry, interruption and reassignment need not create a new one. |
| What counts as a governance failure ([UK-60](#uk-60-governance-failure-paths-and-derogation)) | [Governance failure](#governance-failure-and-exceptions) | That an override, a bypass, a silent default or dropped work is a defect. | The criterion applied. AC-10.4 and AC-12.5 are candidate criteria for a pending referral and for exceptions. Conflict between contexts, lapse and silence have none, so a finding on them is an observation, not a verdict. |
| Whether any obligation attaches to the names Mission and Governed Operation ([UK-01](#uk-01-what-makes-an-arrangement-a-mission), [UK-02](#uk-02-governed-operation)) | [Arrangement semantics](#arrangement-semantics-mission-and-governed-operation) | A finding that sorts existing behaviour into Mission or Governed Operation, or matches the existing tool's "Op" to Governed Operation by its name. | That no obligation attaches to a name. Compare capabilities by the characteristics that vary independently, and treat a name as a label. |
| Allocation cardinalities, and whether allocation is part of a Work Package ([UK-29](#uk-29-responsible-actor-delegation-and-reassignment), [UK-64](#uk-64-jointly-held-and-self-selected-work)) | [Allocation and participation](#allocation-and-participation) | That a single-assignee model is a gap, or is adequate. | The shapes tested: separate contributions (UJ-02), joint work on one result (UJ-03). No cardinality is assumed. |
| What is and is not an Undertaking ([UK-58](#uk-58-what-is-and-is-not-an-undertaking)) | [Undertaking identity](#undertaking-identity) | A finding that counts Undertakings, or says a capability fails to establish one for small or direct work. | Whether every request is taken to establish an Undertaking. The decision asks only that an Undertaking be identifiable and referenceable. It asks for no record. |

**Better left to the assessment.** Where existing logical responsibilities
and domains draw their lines: [UK-03](#uk-03-the-mission-engine-and-the-canvas),
[UK-30](#uk-30-where-execution-attempt-sits),
[UK-56](#uk-56-the-boundary-between-coordination-and-execution),
[UK-67](#uk-67-a-domain-for-events-history-and-incorporation); and
contribution identity and external references (UK-17 under
[retained open](#retained-open-as-the-debrief-asks)). Deciding these first
would presume a mapping onto what exists
([domain placement and boundaries](#domain-placement-and-boundaries)).

**No longer needed.** The identity and continuity criteria of an Undertaking
([UK-53](#uk-53-identity-of-an-undertaking),
[UK-54](#uk-54-the-limit-of-not-a-record-or-entity)): the Architect has
decided what an Undertaking is. Whether the acceptance material can be
supplied ([UK-12](#uk-12-material-not-received)): it has been, and so has
the Switchyard synthesis. What an assessment can use is under
[readiness](#readiness-for-a-capability-assessment).

*How this changed.* The first pass listed ten questions, then revised the
list after the critical review. The direction of 11 December settled the
binary reading of Mission and Governed Operation and the standing of Mission
Types, so UK-01 and UK-02 are asked only for their governance implications,
and UK-05 left the list; its open part is carried by UK-55 and UK-09. UK-12
left the list when the acceptance material was supplied. Until the baseline
instruction this section was a list of "decisions needed before a capability
assessment", with UK-53 and UK-54 first. The Architect then decided
Undertaking and said that an open question is not by itself a blocker, so
the list became the table above; its reasons are carried into the third
column. The earlier lists and the reasons for their changes are in the
[record](#how-the-question-register-was-built).

### Architectural worklist

**Direction, 11 December 2026** (baseline instruction,
[section 4](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#4-outstanding-architectural-decisions)):
"Retain the remaining decision topics as an explicit architectural worklist."
"The Architect and collaborators will continue exploring these independently
of the landing of this PR."

The table below is the worklist. Each row is a decision topic. Its own
section, further down, holds what is settled, the alternatives, the
reviewers' challenges and the `UK-nn` entries. The order is not a ranking
and not a sequence. A topic being open holds nothing up
([most consequential for the next step](#most-consequential-for-the-next-step)).
A topic leaves the worklist when the Architect decides it, as most of
undertaking identity now has. The other lists of open matters, the domain
questions (`DA-`) and the open decisions (`D-`), are separate and are named
on the [architecture overview](../../architecture/README.md#standing-of-statements).

#### Decision topics at a glance

The fourth column says what the acceptance material adds, as agreed design
direction and candidate criteria. A dash means it adds nothing to the topic.

| Topic | State | Settled by the direction or decided | Refined by the acceptance material | Open | Questions |
|---|---|---|---|---|---|
| [Undertaking identity](#undertaking-identity) | Decided in the main | **Decision, 11 December 2026:** the pursuit of an objective within an established scope; identifiable and referenceable; may evolve through legitimate operations; authorised actors determine whether to amend or establish another. Independence from arrangement; no restart when coordination is added | Supports ending without fulfilment (UJ-11) and continuing after a resource is retired (UJ-07) | What is an Undertaking at all. Operational, where consequential: who is authorised to amend or establish; what makes a scope established | UK-53 and UK-54 (sufficiently resolved); UK-58, UK-21, UK-22, UK-04, UK-07, UK-59 |
| [Accountability and authority](#accountability-and-authority) | Open | The distinctions between responsibility, accountability, allocation, participation, decision authority and attempts; between guidance, obligation, authority, discretion, permission and enforcement | Authority to select, to accept and to retire is apart from producing the work (AC-06.4, AC-07.3) | Who answers for an Undertaking, and who is authorised to amend or establish one; how the two domains collaborate | UK-57, UK-14, UK-35, UK-62, UK-28 |
| [Arrangement semantics](#arrangement-semantics-mission-and-governed-operation) | Open | Names, not a partition; characteristics vary independently; Mission Types are not prerequisites | Desiderata D-24 to D-27 state the independence of recipe, planning, orchestration, durability and topology in short form | Precise definitions; governance implications; recursion | UK-01, UK-02, UK-05, UK-06 |
| [Shared package properties and lifecycle](#shared-work-package-properties-and-lifecycle) | Open | Work Package distinct from attempt; endings distinct | A shared result need not be split per participant (UJ-03); simple work has no forced steps (AC-01.2) | Which properties are shared; lifecycle without a recipe; who establishes each ending | UK-55, UK-09, UK-33, UK-31, UK-32, UK-63, UK-65 |
| [Allocation and participation](#allocation-and-participation) | Open | No universal single responsible individual | Joint work on one result (UJ-03) and separate contributions (UJ-02) are both agreed shapes; no cardinality is given | Cardinalities; whether allocation is part of a Work Package | UK-29, UK-64 |
| [Guarantees and independent lifetimes](#guarantees-and-independent-lifetimes) | Open | Lifetimes distinct; invariants, candidate guarantees and hypotheses distinguished; existing supported guarantees stand | I-01 to I-08 are distinctions, not contracts; candidate criteria per journey for availability, preservation, recovery and retirement | Who owes each guarantee; dependency meaning; incorporation | UK-68, UK-11, UK-38, UK-13, UK-15, UK-16, UK-17, UK-18, UK-39, UK-69 |
| [History authority and proportionate traceability](#history-authority-and-proportionate-traceability) | Open | Five distinctions; a ledger does not establish completeness; no mandatory artefact set | What participants must be able to tell (desiderata D-07, D-13; UJ-17); partial success is not reported as success | Authority, completeness, gap detection; any floor of durable information | UK-10, UK-19, UK-20, UK-34, UK-37 |
| [Governance contexts](#governance-contexts) | Open | The contexts governance derives from | Participants can establish which expectations apply (AC-12.1) | Who states undertaking-level expectations; Charter and governance; scopes outside the organisation | UK-24, UK-25, UK-61 |
| [Governance failure and exceptions](#governance-failure-and-exceptions) | Open | Direct and autonomous work are governed too | Pending authorisation is not approval (AC-10.4); legitimate exceptions remain possible (AC-12.5) | What a failure is; derogation; refusal; silence | UK-60, UK-23, UK-26, UK-27, UK-36, UK-66 |
| [Domain placement and boundaries](#domain-placement-and-boundaries) | Left to the assessment | Domains, contexts, responsibilities, capabilities and services kept apart | - | Left to the assessment | UK-03, UK-30, UK-56, UK-67 |
| [Vocabulary](#vocabulary) | Open | Historical terminology does not constrain the capability | - | Which words to keep for which meaning | UK-70, UK-08 |
| [Methodology (OCDD)](#methodology-ocdd) | Open | OCDD is the approved principal methodology | - | Its scope and what it excludes | UK-40 to UK-51 |
| [Standing of the sources](#standing-of-the-sources-and-material-not-received) | Closed | The established direction is stated | The material is held, with the standing the Architect gave it | Nothing. An identifier collision is noted | UK-52, UK-12 |

### Undertaking identity

**Decided. Decision (Architect), 11 December 2026.** "An Undertaking
represents the pursuit of an objective within an established scope." It "is
identifiable and referenceable. Its objective, scope and operational
arrangements may evolve through legitimate operations. Authorised actors
determine whether to amend an existing Undertaking or establish another."
"We do not require a separate commitment ontology, formal identity calculus
or elaborate continuity mechanism."
([baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking),
section 1; set out under [current understanding](#current-understanding).)

**Settled by the direction.** The identity of an Undertaking is independent
of the arrangement, Mission Type, workflow, coordinating actor, topology,
storage, formality, and the number of actors or Work Packages. Additional
coordination structure need not change its identity. Reflected on
[undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md#objective-and-undertaking)
and under [progressive elaboration](../../architecture/domain/undertakings-and-coordination.md#progressive-formalisation).

**What the decision answers.**

- *What makes an Undertaking the same one.* No criterion has to be computed.
  An Undertaking can be identified and referred to, and authorised actors
  determine whether a change amends it or calls for another.
- *Whether it survives a change of Objective.* It can. Objective, scope and
  operational arrangements "may evolve through legitimate operations".
- *Whether anything durable must carry the identity.* An Undertaking is
  identifiable and referenceable. No continuity mechanism and no prescribed
  record is required.

**Open.** What makes something an Undertaking at all (UK-58). The
operational questions kept under UK-53 and UK-54: who is authorised to amend
an Undertaking or establish another, what makes a scope established, and
which domain holds the concept. They are operational, and each matters only
where something depends on it.

**Refined by the acceptance material** (agreed design direction and
candidate criteria).

- *Supports: an Undertaking can end without being fulfilled.*
  [UJ-11](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-11--ending-an-undertaking-without-fulfilment)
  asks that "Termination and fulfilment remain distinguishable" (AC-11.1),
  that useful partial results can be kept (AC-11.2), that "Outstanding
  dependencies and commitments are addressed" (AC-11.3), that ending "does
  not automatically authorise destructive cleanup" (AC-11.4) and that the
  reason stays intelligible (AC-11.5). I-01 states the distinction.
- *Supports: an Undertaking outlives the resources it uses.*
  [UJ-07](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-07--continued-work-after-resource-retirement):
  "A resource can be retired while its associated undertaking continues
  elsewhere" (AC-07.4). Its chart draws one undertaking across two
  environments. AC-14.2 adds that contributions "can be associated with an
  undertaking independently of storage mechanism".
- *Did not define identity; the decision since has.* No desideratum,
  invariant or criterion says what makes an Undertaking the same one. AC-07.4,
  AC-11.3 and AC-14.2 each presuppose that someone can tell which
  undertaking a resource, a commitment or a contribution belongs to. The
  decision meets that: an Undertaking is identifiable and referenceable. It
  prescribes no record.
- *Not in the direction.* The material's relationship diagram draws an
  Undertaking that "depends on" another undertaking. The diagram is
  illustrative and "Not an entity model"; the relation is noted and not
  adopted.

**Alternatives that were in view before the decision.** Kept for provenance.
The decision adopts none of them as a formal criterion. It asks for no
commitment ontology (first row), no identity calculus (first and second
rows) and no elaborate continuity mechanism (third row). What it keeps of
the third row is that an Undertaking is identifiable and referenceable. The
reviewers' positions stand as recorded in the
[critical review](./untangled-kitty-critical-review.md#models).

| Alternative | Consequence |
|---|---|
| Identity lies in the commitment: an act, by someone, to an Objective. Three reviewers propose versions of this that differ: a mandate (*governance*), an entity individuated by its commitment (*domain*), a relation held on the organisational side (*guarantees*). | An assessment has something to look for: the commitment and who made it. It does not cover a pursuit that emerges without a datable commitment (UK-58), and it has to say whether a changed Objective ends the Undertaking. |
| Identity lies in the Objective as committed to. | Simple. Conflicts with one Objective motivating several Undertakings (UK-22), and makes every change of Objective a new Undertaking. |
| Something durable identifies the Undertaking wherever a guarantee relies on it, without prescribing what (UK-54, option (a)). | Reconciles the guardrail against mandatory records with the guarantees of continuity. Three reviewers favour it. It needs wording that does not turn into a required record. |
| No criterion is stated; identity holds only where an arrangement or governance keeps what it needs (UK-54, option (b)). | Lightest. Leaves "not restarted or re-identified" without a subject an assessment can test. No reviewer argues for it. |

| Id | Standing |
|---|---|
| [UK-53](#uk-53-identity-of-an-undertaking) | Sufficiently resolved (Decision, 11 December 2026); operational questions kept |
| [UK-54](#uk-54-the-limit-of-not-a-record-or-entity) | Sufficiently resolved (Decision, 11 December 2026); one operational question kept |
| [UK-58](#uk-58-what-is-and-is-not-an-undertaking) | Open |
| [UK-21](#uk-21-one-undertaking-under-several-arrangements) | Supported consequence; parts Open |
| [UK-22](#uk-22-one-objective-and-several-undertakings) | Supported consequence |
| [UK-04](#uk-04-mission-proposal-and-commissioning) | Candidate interpretation |
| [UK-07](#uk-07-goal-and-project) | Settled in part; Candidate interpretation |
| [UK-59](#uk-59-where-a-deadline-sits) | Open, of lesser consequence |

#### UK-53 Identity of an Undertaking

**Standing:** Sufficiently resolved for the present architectural reference
and capability assessment.

**Decision (Architect), 11 December 2026:** "An Undertaking represents the
pursuit of an objective within an established scope." "An Undertaking is
identifiable and referenceable. Its objective, scope and operational
arrangements may evolve through legitimate operations. Authorised actors
determine whether to amend an existing Undertaking or establish another."
"We do not require a separate commitment ontology, formal identity calculus
or elaborate continuity mechanism." "UK-53 and UK-54 are sufficiently
resolved for the present architectural reference and capability assessment.
Preserve any genuinely consequential operational questions without reopening
the philosophical identity discussion."
([baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking),
section 1.) The direction of the same day stands with it: the identity of an
Undertaking is independent of the arrangement, Mission Type, workflow,
coordinating actor, topology, storage, formality, and the number of actors
or Work Packages, and added coordination structure need not change it.

**The question as it was asked.** The approved direction is "the separation
between undertaking identity and coordination arrangement". The pages said
what that identity is not. It is not the arrangement, by the direction
itself. It is not the Objective, if one Objective may motivate several
Undertakings (UK-22). No source and no page then said what it is. Each part
is followed by how the decision bears on it.

1. **What makes it the same Undertaking.** The act of commitment, the party who committed, the Objective as it stood at commitment, or some combination? *Now:* no such criterion is required. An Undertaking is identifiable and referenceable, and authorised actors determine whether to amend it or establish another.
2. **Whether it survives a change of Objective.** When an authorised decision alters the Objective, is that the same Undertaking with a changed Objective, or the end of one Undertaking and the start of another? [Decisions and operational history](../../architecture/domain/decisions-and-operational-history.md#decisions-and-referrals) keeps "Authority to alter the overarching objective." apart from the finding that prompts it. *Now:* it may survive. Its objective and scope "may evolve through legitimate operations". Whether a given alteration amends the Undertaking or establishes another is determined by authorised actors, not derived by a rule.
3. **Which domain holds the concept.** Strategic coordination, where the commitment is made, or operational coordination, which carries the pursuit through? The question is asked for Objective ([DA-03](../cartography/questions.md#da-03-where-objective-sits)) and for Execution Attempt (UK-30), and was not asked for the central concept. *Now:* not decided by the decision, and not a question of identity. Kept below as a question of placement.

**Operational questions kept.** They are operational, not questions of
identity. Each matters only where something depends on it, and none reopens
the discussion above. The selection is **Proposed here**.

- **Who is authorised to amend an Undertaking or to establish another, and on whose authority.** The decision says that authorised actors determine it, and that the arrangements "remain subject to contextual governance and organisational authority". Who those actors are in a given context is part of [UK-57](#uk-57-who-answers-for-an-undertaking) and of [DA-08](../cartography/questions.md#da-08-commissioning-assignment-and-who-commits). It is consequential wherever a capability amends or establishes an Undertaking, because a finding about it has to say whose act that is.
- **What makes a scope "established".** By what act and by whom a scope comes to be established, and how an amendment of it is told from drift by degrees. It is consequential only where adaptation within delegated authority may change what is pursued ([decisions and operational history](../../architecture/domain/decisions-and-operational-history.md)). The establishing act is with [UK-58](#uk-58-what-is-and-is-not-an-undertaking) and [UK-04](#uk-04-mission-proposal-and-commissioning).
- **Which domain holds the concept.** A question of placement, with [domain placement and boundaries](#domain-placement-and-boundaries) and [DA-03](../cartography/questions.md#da-03-where-objective-sits). It is better informed by an assessment than decided first.

Related: UK-04 (what act establishes it), UK-21 (several arrangements), UK-06
(a delegated Work Package as a further Undertaking), and
[DA-08](../cartography/questions.md#da-08-commissioning-assignment-and-who-commits).

**Supported consequence.** An assessment can ask whether an Undertaking can
be identified and referred to across a change of arrangement, objective or
scope, and whether such changes are made through legitimate operations. It
need not look for a record of commitment or for a continuity mechanism.

**Sharpened by the critical review** (all four lenses), before the decision:
the Undertaking has no stated identity criterion, and something durable is
implied wherever its identity is relied on. Three reviewers separately
propose that the identity is the mandate or commitment, and their readings
are not the same: a mandate (*governance*), an entity individuated by its
commitment (*domain*), a relation between a committer and an Objective held
on the organisational side (*guarantees*). *Domain* asks for a criterion in
one sentence, tested against counterexamples
([alternative models](./untangled-kitty-critical-review.md#models)). Three parts of the question have
entries of their own: who answers for an Undertaking
([UK-57](#uk-57-who-answers-for-an-undertaking)); what is and is not one,
including a pursuit that emerges without a datable commitment
([UK-58](#uk-58-what-is-and-is-not-an-undertaking)); and whether anything
durable carries the identity (UK-54). The challenges are kept as the
reviewers made them. The decision gives the one-sentence statement *domain*
asked for. It does not adopt the mandate or commitment readings as a model:
no commitment ontology is required.

#### UK-54 The limit of "not a record or entity"

**Standing:** Sufficiently resolved for the present architectural reference
and capability assessment.

**Decision (Architect), 11 December 2026:** "An Undertaking is identifiable
and referenceable." "We do not require a separate commitment ontology,
formal identity calculus or elaborate continuity mechanism."
([baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking),
section 1.) **Direction, 11 December 2026** (its section 2): "Not every
useful conceptual distinction requires a corresponding software
abstraction." "Retain explanatory knowledge where useful, but avoid
introducing entities, lifecycle mechanisms or governance machinery solely to
achieve conceptual completeness." ([Modelling restraint](../../handbook/design-from-the-problem.md#modelling-restraint).)

Read together: the guardrail against records does have a limit for the
Undertaking, and the limit is modest. An Undertaking can be identified and
referred to. Nothing further is required of the concept as such: no
prescribed record, and no mechanism of continuity. That is near reading (a)
below without its generality. It is not reading (b).

**The question as it was asked.** Every page repeats the guardrail: the
concepts are "semantic levels, not compulsory records, phases or one-to-one
containment relationships" (debrief, section 1), and a concept "does not
automatically require the introduction of a corresponding software component
or persistent entity" (commission, section 4). The same pages list
guarantees to establish later: that a Work Package keeps one identity across
interruption, retry and reassignment ("multiple execution attempts may serve
the same Work Package"); that the history of attempts can be told; that the
requester and the actual performer can both be told afterwards; that an
Undertaking is not restarted or re-identified when coordination is added.
Identity that outlasts a session, and attribution after the fact, need
something durable to carry them.

- (a) The guardrail has a limit. It rules out a prescribed record, form or component for each concept. It does not rule out that, for at least Undertaking, Work Package and Execution Attempt, something durable identifies the thing wherever one of these guarantees is relied on. What carries it is not prescribed.
- (b) No limit. Nothing durable is implied by the concepts themselves; each guarantee holds only where an arrangement, or governance, chooses to keep what it needs.

**Operational question kept.** Operational, and only where it is
consequential. **Proposed here.**

- **What a reference to an Undertaking must survive, where a guarantee relies on it.** AC-07.4, AC-11.3 and AC-14.2 rely on telling which Undertaking a resource, a commitment or a contribution belongs to. Whether that reference must outlast a session, an environment or a change of arrangement is a question about the guarantee and who owes it ([UK-68](#uk-68-the-form-of-a-guarantee), [UK-10](#uk-10-authoritative-history-and-the-five-responsibilities)). It is not a question about the concept.

The decision speaks of the Undertaking. Reading (a) also named Work Package
and Execution Attempt. **Candidate interpretation:** the same restraint
applies to them, and what their guarantees need is asked under
[UK-55](#uk-55-shared-work-package-semantics-property-by-property),
[UK-63](#uk-63-concurrent-attempts-and-who-holds-work-between-attempts) and
UK-68.

This is not UK-20. UK-20 asks what minimum governance may require. This asked
what minimum the guarantees themselves imply, whatever governance says.
Related: UK-53, UK-10, UK-19.

Challenged in the critical review, before the decision: *domain* says the question is not really open, because (b) is incompatible with section 8 of the commission and only (a) is coherent. *Guarantees* asks for a decision for (a). *Practice* says the question shows where the guardrail gives. *Domain* also rejects the guardrail's wording: Work Package and Undertaking are entities conceptually, and what the commission rules out is a mandatory persistent entity ([critical review](./untangled-kitty-critical-review.md#between-a-reviewer-and-the-pages-recommendations)). No reviewer argues for (b). The decision agrees with the reviewers that (b) does not hold for the Undertaking. It does not take up *domain*'s statement that the concepts are entities; the direction on modelling restraint asks that no entity be introduced for completeness alone.

#### UK-58 What is and is not an Undertaking

**Standing:** Open. The decision of 11 December says what an Undertaking is,
the pursuit of an objective within an established scope. It does not say
where the edges of the concept lie, and it resolves UK-53 and UK-54 only.
It bears on the second point below without settling it: authorised actors
determine whether to establish another Undertaking.

UK-53 asked what makes an Undertaking the same one. This asks what makes
something an Undertaking at all. Raised by *domain* and *practice* in the
[critical review](./untangled-kitty-critical-review.md#proposed-new-or-sharpened-questions-for-the-architect) and by the scenarios (N1, N5).

- **An exclusion criterion.** Is every request with a requester, a performer and a result an Undertaking? The debrief's Figure 1 places direct invocation beneath an Undertaking; no source says that every request establishes one.
- **The establishing act.** By what act is an Undertaking established? Can one come about without a datable act of commitment, as when separate pieces of work are seen afterwards to form one pursuit, or when volunteer work accretes?
- **Standing work.** Is ongoing work with no verifiable outcome (a rota, an on-call shift, keeping documentation tidy) inside the model, or is the model limited to work with an Objective that can be fulfilled?

Positions. *Domain* individuates an Undertaking by its commitment and
reports that this criterion does not cover the emergent pursuit. *Practice*
reports that in volunteer work commitment cannot be dated. No reviewer
offers a criterion that covers all three cases. One page is ahead of the
question:
[methodology in practice](../../context/methodology-in-practice.md#1-direct-editorial-correction)
tells a typo correction as an Undertaking, which the architecture pages
leave open. Related: UK-01, UK-02, UK-04, UK-53.

No recommendation.

#### UK-21 One Undertaking under several arrangements

**Standing:** Supported consequence; parts Open.

The direction says that added coordination need not change an Undertaking's
identity, and that the Undertaking is independent of the arrangement and of
the number of Work Packages. **Supported consequence:** it may equally move
to a lighter arrangement without becoming another. **Candidate
interpretation:** since the names are not necessarily mutually exclusive,
more than one recognisable arrangement may describe its coordination at
once. **Supported consequence:** the question in its binary form, "what
marks the moment a Governed Operation has become a Mission", falls away,
because the names are not a partition. Whether any governance attaches to
the names, and so whether a change of arrangement matters to governance,
stays open (UK-01, UK-02).

**Still open:** whether an arrangement is a countable thing with identity
of its own or a description of how an Undertaking is conducted (*domain*,
below); whether earlier work is re-verified when stricter governance
applies ([UK-60](#uk-60-governance-failure-paths-and-derogation)), and what
becomes of what a heavier arrangement kept
([UK-69](#uk-69-lifetimes-of-the-arrangement-the-work-package-and-the-attempt)).

*The question as the first pass asked it.*

The sources speak only of an undertaking acquiring "additional coordination".
May one Undertaking be served by more than one arrangement at a time, for
example a Mission with an occasional direct invocation beside it? May it move
to a lighter arrangement as well as a heavier one? What marks the moment a
Governed Operation has become a Mission? Related: UK-01.

No recommendation. The approved separation of identity from arrangement
permits all three; nothing states them.

**Sharpened by the critical review** (*domain*; *governance*, *practice*)
**and by the scenarios** (N5):

- Is an arrangement a countable thing with identity of its own, or a description of how an Undertaking is conducted? May one arrangement serve two Undertakings? (*domain*)
- When an Undertaking moves into stricter governance or a heavier arrangement, is earlier work re-verified, or is its thin record accepted as a deviation by someone entitled to accept it? What standing has completed work that later elaboration reclassifies? (*governance*, *practice*; the scenarios ask the same as bringing earlier work up to a later standard.) Related: UK-24, UK-35, UK-20.
- The move to a lighter arrangement is unaddressed (*domain*, *practice*, *guarantees*). What then becomes of what the heavier arrangement kept is [UK-69](#uk-69-lifetimes-of-the-arrangement-the-work-package-and-the-attempt).

#### UK-22 One Objective and several Undertakings

**Standing:** Supported consequence. "One Objective may motivate several
Missions" was confirmed on 7 December, when Mission meant the committed
pursuit. That meaning is now the Undertaking's, so it reads "several
Undertakings". Nothing in the direction contradicts it.

The glossary's "One Objective may motivate several Missions" (7 December) is
read on [undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md)
as "one Objective may motivate several Undertakings". The sources of 11
December do not restate it, and Figure 1 draws one of each. Is that the
intended restatement?

**Recommendation:** yes. Nothing in the sources contradicts it.

#### UK-04 Mission Proposal and Commissioning

**Standing:** Candidate interpretation. The direction makes the
Undertaking the committed pursuit, so the act that establishes the
commitment attaches to the Undertaking, and choosing an arrangement is
separate. Whether that act is called Commissioning, and whether every direct
invocation is one, stay open ([UK-58](#uk-58-what-is-and-is-not-an-undertaking),
[UK-70](#uk-70-homonyms-and-the-compounds-of-mission)).

If commitment establishes the Undertaking, is Commissioning the act that
establishes an Undertaking, with the choice of a Mission a separate and
optional act, and does a direct invocation by an operator count as
commissioning? Does the candidate name Mission Proposal stay for a proposed
undertaking? Neither source of 11 December uses either term. This continues
[DA-08](../cartography/questions.md#da-08-commissioning-assignment-and-who-commits); it
does not replace it. Who may establish an Undertaking, and with what
authority, stays with DA-08 and the organisational domain.

**Recommendation:** Commissioning attaches to the Undertaking. New pages say
"proposed undertaking" in prose and leave the candidate name unchanged until
chosen.

**Sharpened by the critical review** (*domain*, *practice*): Mission
Proposal and Commissioning are two of the compounds of Mission that still
carry the meaning of 7 December. Whether they are decided one by one or as a
set is [UK-70](#uk-70-homonyms-and-the-compounds-of-mission). By what act an
Undertaking is established, and whether every direct invocation is one, is
[UK-58](#uk-58-what-is-and-is-not-an-undertaking).

#### UK-07 Goal and Project

**Standing:** Settled in part; Candidate interpretation. The direction
lists project and repository as separate contexts from which governance may
derive, which answers whether they are one scope or two. Whether Goal is
kept beside Project, and what a Project is beyond a context, stay with the
recommendation below.

Goal, confirmed on 7 December, is absent from the 11 December hierarchy. Is
it retained beside Project? And what is a Project beyond "a context": how
does it relate to an organisation, a repository and the "project" at which
the Charter service records an Active Charter? The debrief's Figure 1 titles
the context "organisation / project / repository". As scopes of governance,
the commission lists project and repository separately and Figure 2 draws
them as one box: one scope or two?

**Recommendation:** Goal is retained. Project is entered in the glossary at
the commission's wording only, with its relations left open.

#### UK-59 Where a deadline sits

**Standing:** Open, of lesser consequence.

No source of 11 December places a date by which something is due. Raised by
*practice* in the [critical review](./untangled-kitty-critical-review.md#proposed-new-or-sharpened-questions-for-the-architect), which also asks for one walked case with an
external deadline.

- (a) Part of the Objective, which then says what is to be so and by when. This is the *practice* reviewer's reading.
- (b) An expectation at the scope of the undertaking (UK-24), or of a scope outside the organisation ([UK-61](#uk-61-scopes-outside-the-organisation-and-repository-as-a-scope)).
- (c) A condition on a Work Package or a dependency (UK-13).

More than one may hold. No recommendation.

### Accountability and authority

**Settled.** Responsibility, accountability, allocation, participation,
decision authority and actual attempts are distinct. So are guidance,
obligations, decision authority, delegated discretion, technical permission
and mechanical enforcement. Technical capability is not authority. The
organisational and coordination domains collaborate on accountability and
authority. Reflected on
[contextual governance](../../architecture/domain/contextual-governance.md#three-responsibilities)
and [work packages and execution](../../architecture/domain/work-packages-and-execution.md).

**Open.** Who answers for an Undertaking as a whole (UK-57), and who is
authorised to amend an Undertaking or establish another, an operational
question kept from [UK-53](#uk-53-identity-of-an-undertaking); how the two
domains share accountability and authority, which the direction names as open
with UK-60 and UK-64; who establishes fulfilment (UK-14); who judges
proportion (UK-35); who consults governance and who tells Events (UK-62).

| Alternative | Consequence |
|---|---|
| Whoever committed answers, delegation does not move answerability, authority passes only from someone entitled to pass it, and the chain ends at a human authority holder (*governance*'s statements of principle). | Gives an anchor above the Work Package. The reviewer records that it could be hardened into required fields, which section 20 of the first commission excludes. |
| Answerability for an Undertaking belongs to the organisational domain alone; coordination knows only who holds what (*governance*'s alternative). | Keeps accountability semantics out of coordination. An assessment then looks in the organisational domain, which is not yet described for Undertakings. |
| Governance in each context says who answers and for what. **Proposed here.** | Proportionate and consistent with the contexts of the direction. An assessment tests whether a capability can carry what a context requires, not one answer. |

| Id | Standing |
|---|---|
| [UK-57](#uk-57-who-answers-for-an-undertaking) | Open |
| UK-14, [retained open](#retained-open-as-the-debrief-asks) | Settled, to reconcile (fulfilment is distinct from termination and belongs to the Undertaking); Open (who establishes it) |
| [UK-35](#uk-35-who-judges-proportion) | Settled in part (no universal artefact set); Open (who judges) |
| [UK-62](#uk-62-who-consults-charter-and-the-organisational-domain-and-who-tells-events) | Open; partly for the assessment |
| [UK-28](#uk-28-authority-and-authorisation) | Candidate interpretation |

#### UK-57 Who answers for an Undertaking

**Standing:** Open. The direction names it: the organisational and
coordination domains collaborate on accountability and authority, and how
they do so is open, with [UK-60](#uk-60-governance-failure-paths-and-derogation)
and [UK-64](#uk-64-jointly-held-and-self-selected-work).

The sources name a responsible actor for a Work Package. Neither names a
party who answers for an Undertaking as a whole. Raised by *governance* and
*domain* in the [critical review](./untangled-kitty-critical-review.md#6-substantial-collaborative-undertakings-and-accountability).

- Who answers for an Undertaking: the one who committed, the one who coordinates, or someone else? On whose authority is the commitment made?
- Does delegating coordination or work leave that answerability where it was?
- Does authority to decide pass with an allocation, an attempt or a role named in a recipe? May delegated authority be delegated further, and who evidences the grant?
- Must the chain of answerability end at a human authority holder?
- Added from the decision of 11 December: "Authorised actors determine whether to amend an existing Undertaking or establish another." Who are they in a given context, and who says so? An operational question, kept from [UK-53](#uk-53-identity-of-an-undertaking). The decision adds that the arrangements "remain subject to contextual governance and organisational authority", which is consistent with the third alternative above and does not decide between the three.

Positions. *Governance* proposes
[statements of principle](./untangled-kitty-critical-review.md#statements-of-principle) that answer each of
these: someone committed and answers; delegation does not transfer
answerability; authority passes only where the one passing it was entitled
to; the chain ends at a human. The same reviewer would accept instead a
statement by the Architect that answerability for an Undertaking is
deliberately the organisational domain's alone. Whether such statements are
additions the commission permits is itself disputed, and the reviewers
differ on whether accountability in substantial undertakings holds as
written ([disagreements preserved](./untangled-kitty-critical-review.md#between-reviewers), items 3 and 10). Related: UK-04, UK-29, UK-53,
[DA-08](../cartography/questions.md#da-08-commissioning-assignment-and-who-commits) and
the earlier [chain of accountability](../cartography/chain-of-accountability.md), which
was not re-read for this question.

No recommendation.

#### UK-35 Who judges proportion

**Standing:** Settled in part; Open. The direction settles that no
universal mandatory artefact set follows, so proportion is judged in
context. Who judges, and whose judgement prevails, stay open.

Someone judges that a typo correction needs no plan and a release needs
several authorisations. Is that applicable governance, or the operator or
coordinating actor exercising delegated authority? Whose judgement prevails
when actors disagree, and who may add or remove coordination during an
undertaking? Asked from two sides: by decisions and operational history, and
by [methodology in practice](../../context/methodology-in-practice.md#open-questions).

No recommendation.

#### UK-62 Who consults Charter and the organisational domain, and who tells Events

**Standing:** Open; partly for the assessment. Whether who may decide is
asked or read is better seen in existing capabilities. Whose responsibility
consulting and telling are is a question of accountability.

The pages say what Charter, the organisational domain and Events each
answer. They do not say who asks or who tells. Raised by the scenarios and
by the
[collaboration view](./capability-and-collaboration-views.md#unresolved-in-this-view).
It is placed under governance because two of its three parts are; the third
belongs with UK-10.

- **Who consults.** In each arrangement, who asks which governance applies and who may decide: the requester, the coordinating actor, or the actor doing the work? In direct invocation there may be only one of them (UK-26).
- **Asked or read.** Is who may decide a given matter a question that is asked and answered, or standing knowledge that is read? The earlier catalogue has standing facts (X-12 to X-14) and no query for them (UC-04 on the collaboration view).
- **Who tells Events, and what telling establishes.** The scenario diagrams draw what happened being told to Events. UK-10 and UK-19 ask what that establishes. Neither asks whose responsibility the telling is: the actor's, the coordinator's, or whoever established the fact.

Whether the lightest direct invocation has to report anything at all is
carried under [UK-16](#retained-open-as-the-debrief-asks). No
recommendation.

#### UK-28 Authority and authorisation

**Standing:** Candidate interpretation. The direction distinguishes
decision authority, delegated discretion and technical permission. The
reading below fits that and is not decided by it.

The commission of 11 December says "legitimate authorisation" where earlier
sources say "legitimate authority". [Contextual governance](../../architecture/domain/contextual-governance.md#kinds-of-influence)
reads authority as standing to decide and an authorisation as one exercise of
it. Is that the intended reading? Related:
[DA-28](../cartography/questions.md#da-28-continuity-of-authorisation); UKR-53.

**Recommendation:** adopt the reading as working vocabulary.

### Arrangement semantics: Mission and Governed Operation

**Settled.** Mission and Governed Operation are useful names for
recognisable coordination arrangements. They are not an exhaustive or
necessarily mutually exclusive partition, and the implementation's binary
classification is not imposed. The characteristics of coordination vary
independently. Mission Types are reusable coordination knowledge, not
prerequisites. Historical terminology does not constrain the capability.
Reflected on [undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md#coordination-arrangements).

**Open.** Precise definitions of the two names; any governance that attaches
to a name rather than to characteristics; how Mission Type, Mission
definition and applicable Charter revisions relate; recursion.

| Alternative | Consequence |
|---|---|
| Governance attaches to characteristics (formality, durability, isolation, who coordinates), and the names carry none. Close to *governance*'s proposal in the critical review. | Nothing has to be classified before governance applies. An assessment compares characteristics, not names. The names stay as vocabulary for recognisable cases. |
| Some governance cites a name, for example "this kind of work requires a Mission Type". | Each name a rule cites needs an edge, at least where the rule applies. Only those names need precise definition. |
| The names are changed: *practice* would describe coordination by its characteristics and keep "Mission" only for coordination that has been written down; *domain* would bind Mission to a Mission definition and keep no noun for arrangements. | A vocabulary decision across many pages ([UK-70](#uk-70-homonyms-and-the-compounds-of-mission)). It changes words, not the direction. |

| Id | Standing |
|---|---|
| [UK-01](#uk-01-what-makes-an-arrangement-a-mission) | Settled, to reconcile (not a partition); Open (definition, governance implications) |
| [UK-02](#uk-02-governed-operation) | Settled, to reconcile (not a partition); Supported consequence (names an arrangement); Open (definition, governance implications) |
| [UK-05](#uk-05-mission-type-mission-definition-and-work-without-a-recipe) | Settled, to reconcile (not prerequisites); Open (relation to definition and Charter) |
| [UK-06](#uk-06-recursion) | Open |

#### UK-01 What makes an arrangement a Mission

**Standing:** Settled, to reconcile; Open in part.

**Direction, 11 December 2026:** Mission is a useful name for recognisable
coordination arrangements. It is not one side of an exhaustive or
necessarily mutually exclusive partition, and no binary classification is
imposed. **Candidate interpretation**, conditional on no governance
attaching to the name: no threshold makes an arrangement a Mission, and
nothing has to be classified as one before it can be coordinated or
governed. Reflected on [undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md#coordination-arrangements).

**Still open:** a precise definition of the arrangements the name
recognises, if one is wanted; and whether any governance attaches to the
name, for example a context that requires some kind of work to be
coordinated with a Mission Type. If none does, the name can stay informal
([arrangement semantics](#arrangement-semantics-mission-and-governed-operation)).

*The question as the first pass asked it.* The first pass's option (b), below, defined Mission by one characteristic,
the durability of coordination. The direction makes durability one of the
characteristics that vary independently, so (b) is superseded as a defining
criterion; option (c) is nearest to the direction. The *domain* challenge
to (b) agrees with the direction on this point.

The commission defines a Mission as "an arrangement supporting coordinated
pursuit of an Objective"; the debrief adds "not necessarily recipe-driven or
multi-actor" and calls arrangements B, C and D Missions. The commission's own
headings for B, C and D do not. What distinguishes a Mission from other
coordination?

- (a) Any arrangement that coordinates more than one Work Package is a Mission; only direct invocation is not.
- (b) A Mission is an arrangement whose coordination is itself kept as something identifiable (who coordinates, what was allocated, what depends on what), whatever the number of packages.
- (c) No threshold: "Mission" is a name people may give to an arrangement, as Campaign is for a large one.

Folded in from [undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md):
what, if anything, distinguishes a single-package, human-led Mission from a
Governed Operation; where a Mission begins under progressive elaboration; and
whether anything needs to depend on the answer. Something does if governance
may require a Mission Type for some kinds of work. That page also asks
whether Mission remains needed as a concept, and does not propose retiring
it.

**First-pass recommendation:** (b), without a rule for when it applies. It follows
"Required durability of coordination information" as an independently varying
concern, and it lets an undertaking "acquire additional coordination" without
a change of kind.

Challenged in the critical review: *domain* rejects (b), because it makes a record the defining criterion of a concept on pages that say no concept is a record, and defines Mission by one of the six concerns the commission says vary independently. *Practice* accepts (b) as a rescue with a reservation: if that is the meaning, Mission is a poor name for it and Governed Operation is not its opposite ([critical review](./untangled-kitty-critical-review.md#between-a-reviewer-and-the-pages-recommendations)).

**Sharpened by the critical review** (*guarantees*, *domain*, *practice*):
which guarantee, if any, differs between a Governed Operation and a Mission?
If none does, nothing may depend on the difference. *Domain* and *practice*
say the distinction does not hold, because the six independently varying
concerns are the model and two kinds have been laid over them; *governance*
and *guarantees* say it holds with qualification. The reviewers also differ
on what should be done ([disagreements preserved](./untangled-kitty-critical-review.md#between-reviewers), items 1 and 2).

#### UK-02 Governed Operation

**Standing:** Settled, to reconcile; Supported consequence; Open in part.

**Direction, 11 December 2026:** Mission and Governed Operation are "useful
names for recognisable coordination arrangements, not an exhaustive or
necessarily mutually exclusive partition". Governed Operation is not the
opposite of Mission, and the two names may describe the same coordination.
**Supported consequence:** Governed Operation names an arrangement, direct
invocation of work under applicable governance (first commission, section
4). The first commission's phrase "directly invoked Governed Operations", set beside
"Mission-allocated Work Packages" (section 8), is historical wording. The
work in either case is a Work Package, and the shared semantics are the Work
Package's. The existing tool's "Op" is still not presumed to be any of these
(UKR-22).

**Still open:** a precise definition; whether the arrangement always has
exactly one Work Package; any governance implication of the name; and
whether the name is kept, given the homonym "Op"
([UK-70](#uk-70-homonyms-and-the-compounds-of-mission)).

*The question as the first pass asked it.* The first pass's recommendation, below, made direct invocation the
arrangement and a Governed Operation one use of it. The direction names
Governed Operation as an arrangement, so that part is superseded; the rest
(the work is a Work Package) stands.

Is a Governed Operation an arrangement (the debrief), one occurrence of
directly invoked work (the commission, section 4), or the work itself (the
commission's section 8 sets "directly invoked Governed Operations" beside
"Mission-allocated Work Packages")? Is "direct invocation" a synonym or the
wider term? Is a Governed Operation always exactly one Work Package? The
existing tool's "Op" is not presumed to be any of these (UKR-22).

**First-pass recommendation:** direct invocation names the arrangement; a Governed
Operation is one use of it, and the work it invokes is a Work Package.
Confirming this changes only glossary wording. Whether it is always exactly
one package is left open.

#### UK-05 Mission Type, Mission definition and work without a recipe

**Standing:** Settled, to reconcile; Open in part.

**Direction, 11 December 2026:** Mission Types are reusable coordination
knowledge, not prerequisites. Ad hoc, reusable, composed and progressively
developed approaches are all valid. So work may proceed with no Mission
Type; points 3 and 4 ask what then applies, not whether it may proceed. Reflected on
[undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md#mission-types).

**Still open:** points 1 and 2, which DA-09 also carries; and where the
lifecycle of work without a recipe comes from, which belongs to
[shared package properties](#shared-work-package-properties-and-lifecycle)
(UK-55, UK-09).

Four connected points, the first being [DA-09](../cartography/questions.md#da-09-mission-type-mission-definition-and-the-founding-wording)
unchanged:

1. How Mission Type, Mission definition and applicable Charter revisions relate.
2. Whether a recipe of "collaboration logic, conditions, rationale and discretion" and a set of "lifecycle definitions, guards and assets" are one thing described twice, or two; and how a recipe's enforceable parts are told from its advisory parts.
3. What applies to work that has no Mission Type: is there still a definition in INV-02's sense for a directly invoked Work Package, and where does its lifecycle come from if work-package lifecycles are "defined in Charter's Mission types" (UKR-39)?
4. Whether a Mission with no Mission Type (arrangements B and C) has a Mission definition, a lifecycle or neither (UKR-36).

No recommendation. The pages assume only that Charter determines what
applies in every arrangement.

**Sharpened by the critical review** (*governance*, *practice*; *domain* and
*guarantees* on the floor): does a recipe that governance makes required
mark which of its parts bind? Are recipes for a single piece of work Mission
Types, profiles or Charter guidance? *Domain* and *guarantees* each say a
progression floor that needs no Mission Type is wanted before Mission Types
are optional in more than name (point 3 here; UK-09).

#### UK-06 Recursion

**Standing:** Open.

A Work Package "may delegate fulfilment to another Mission" (confirmed
2026-11-29). With Undertaking introduced, does it delegate to a further
Undertaking, coordinated however suits it, or specifically to a Mission? May
a directly invoked Work Package delegate at all? [Work packages and execution](../../architecture/domain/work-packages-and-execution.md)
adds a third possibility: that the delegation is a coordination arrangement
for the same package, or a kind of attempt, and not a further pursuit. This
is inside [D-06](../../plans/open-decisions.md#left-to-solution-design).

**Recommendation:** a further Undertaking. It keeps "The recursive mechanics
are identical at every level" and avoids requiring Mission scaffolding one
level down when none was required above.

Challenged in the critical review: *domain* rejects the recommendation. An Undertaking requires a commitment to an Objective; if an actor holding a package can create one, actors commission, which sits badly with the statement that the ability to spawn a specialist does not establish authority to commission ([critical review](./untangled-kitty-critical-review.md#between-a-reviewer-and-the-pages-recommendations)). The reviewers read delegation in three ways and agree only that the delegator stays answerable ([disagreements preserved](./untangled-kitty-critical-review.md#between-reviewers), item 7).

### Shared Work Package properties and lifecycle

**Settled.** A Work Package is a coherent unit of intended work, distinct
from an attempt to perform it. Retry, interruption and reassignment need not
create a new package. Shared semantics should support direct and elaborate
coordination without requiring the package to know its enclosing mechanism.
Completion, acceptance, incorporation and fulfilment are distinct. Reflected
on [work packages and execution](../../architecture/domain/work-packages-and-execution.md#work-package),
under [execution attempts](../../architecture/domain/work-packages-and-execution.md#execution-attempt).

**Open, by the direction.** Which properties are shared, and the lifecycle.
Within that: where the lifecycle of work with no Mission Type comes from;
who establishes each ending; whether attempts may overlap; who holds
acceptance when one actor does everything.

**Refined by the acceptance material** (agreed design direction and
candidate criteria).

- *Supports: separation per participant is not a property of every package.*
  [UJ-03](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-03--collaborative-work-in-a-shared-environment):
  participants "can collaborate directly on a shared result" (AC-03.1),
  "Separate execution environments are not mandatory" (AC-03.2), protections
  against interference "can be applied where needed" (AC-03.3), and "The
  shared result can be assessed without manufacturing individual artefacts
  merely for coordination purposes" (AC-03.4). The material calls this "an
  important counterexample to treating lanes as a universal abstraction".
  That favours the first alternative below, where lane belongs to the
  coordination.
- *Supports: simple work has no forced steps.* "No decomposition, delegation
  or incorporation activity is required unless relevant" (AC-01.2);
  participants "need not perform irrelevant incorporation or branching
  activities" (AC-14.4). Any floor
  ([UK-09](#uk-09-shared-progression-and-the-semantic-floor)) therefore
  cannot make those steps universal.
- *Supports: the endings stay distinct for results too.* A contribution "can
  satisfy its assignment without being selected" (AC-06.1); completing one
  contribution "does not implicitly terminate another" (AC-02.4);
  "Unresolved disagreement remains distinguishable from failed execution"
  (AC-05.4).
- *Supports, for one actor doing everything
  ([UK-65](#uk-65-acceptance-when-one-actor-performs-accepts-and-incorporates)):*
  "Sometimes several of these facts will legitimately become established
  through one action." It does not say on whose authority.
- *Leaves open:* which properties are shared (UK-55), any floor (UK-09), who
  establishes each ending (UK-31), and whether attempts may overlap (UK-63).
  The criteria say what a journey must allow. They are not a list of package
  properties.

| Alternative | Consequence |
|---|---|
| Shared semantics are claimed only for intrinsic properties: identity, the intended work, its results and its endings. Dependencies, ordering, lane, who may accept and a named lifecycle belong to the coordination (*domain*). | The proposition becomes testable, and direct invocation stays light. Who may accept becomes a property of the coordination, by default the requester under direct invocation, which is also *governance*'s way out on acceptance. |
| A minimum progression floor that needs no Mission Type (D-06, widened). | Work without a recipe has a lifecycle. *Domain* and *guarantees* want the floor stated before Mission Types are optional in more than name. |
| A table of property against arrangement: same, differs, not known. | Makes the gaps visible. Most cells are not given by the sources, so drawing it now would invent answers. |

| Id | Standing |
|---|---|
| [UK-55](#uk-55-shared-work-package-semantics-property-by-property) | Open |
| [UK-09](#uk-09-shared-progression-and-the-semantic-floor) | Open (with D-06) |
| [UK-33](#uk-33-the-earlier-work-package-entry) | Settled, to reconcile; Open (what a package belongs to) |
| [UK-31](#uk-31-who-establishes-the-endings-of-work) | Settled, to reconcile (endings distinct); Open (who establishes them) |
| [UK-32](#uk-32-reliance-on-partial-results) | Open |
| [UK-63](#uk-63-concurrent-attempts-and-who-holds-work-between-attempts) | Open |
| [UK-65](#uk-65-acceptance-when-one-actor-performs-accepts-and-incorporates) | Open |

#### UK-55 Shared Work Package semantics, property by property

**Standing:** Open. The direction names shared Work Package properties
and lifecycle as open. It settles that the package need not know its
enclosing mechanism, which any answer has to keep.

The commission asks the pages to "Formalise the proposition that directly
invoked Governed Operations and Mission-allocated Work Packages share the
same underlying work execution semantics." (section 8). The pages restate the
proposition and do not test it. In direct invocation the party who
requests, allocates, coordinates and accepts may be one person, and there are
no sibling packages. In a Mission those parties may differ, and dependency,
lane, allocation and acceptance are all described relative to the
coordination. Governance may also permit or forbid an arrangement for a piece
of work, so the arrangement is part of what makes the work legitimate.

- Which properties of a Work Package hold in the same sense under every arrangement, and which are relative to the arrangement? Candidates to go through one by one: allocation, the responsible actor, the authority to accept a result, the source of progression, dependencies, operational events.
- Is there a case in which the proposition would be false? If none can be named, it constrains nothing and an assessment cannot test it.

**Proposed here:** a table of property against arrangement (same, differs,
not known) would make the proposition assessable. This page does not draw it:
most cells would be answers the sources do not give. Related: UK-09, which
asks the same of progression alone; UK-05; UK-27; UK-29.

No recommendation.

**Sharpened by the critical review** (*domain*; all four on acceptance):
*domain* offers a split to accept or reject. Shared semantics would be
claimed only for intrinsic properties, and dependencies, ordering, lane, who
may accept and the named lifecycle would belong to the coordination
([alternative models](./untangled-kitty-critical-review.md#models)). The authority to accept is the property
on which the reviewers divide most, and it has an entry of its own:
[UK-65](#uk-65-acceptance-when-one-actor-performs-accepts-and-incorporates).

#### UK-09 Shared progression and the semantic floor

**Standing:** Open, with D-06.

Is "share progression semantics between direct invocation and
Mission-allocated work where their meanings coincide" the same question as
the candidate semantic floor of D-06, asked of Work Packages? If so it
belongs with D-06 and needs no decision of its own. Folded in from work
packages and execution: what is shared when work-package lifecycles are
configured per Mission Type (UKR-39); how one would tell where the meanings
do not coincide; and whether "Done" in Figure 7 stands for the performer's
report or for a judgement about it.

**Recommendation:** treat it as D-06, widened. No floor is proposed here.

#### UK-33 The earlier Work package entry

**Standing:** Settled, to reconcile; Open in part. The direction: a Work
Package is a coherent unit of intended work, distinct from an attempt to
perform it. The current meaning governs. The entry of 2026-11-29 ("inside a
Mission: at base a collection of tasks") and the first commission's
"allocated to a responsible actor" are earlier wordings, kept as history and
not as second definitions
([allocation and participation](#allocation-and-participation)). Still open:
what a Work Package belongs to.

*The question as the first pass asked it.* The first pass's recommendation, below, kept the earlier entry beside the
new meaning. It is superseded as to standing: the earlier wording is history,
not a current alternative.

The glossary entry confirmed on 2026-11-29 has a work package "inside a
Mission: at base a collection of tasks". Is it narrowed, replaced, or kept
beside the 11 December meaning? UKR-14 proposes kept beside, dated.

**First-pass recommendation:** kept beside, as UKR-14.

**Sharpened by the critical review** (*domain*): with the earlier entry no
longer the working meaning, what does a Work Package belong to: an
Undertaking, an arrangement, or nothing? How is a directly invoked package
for the same pursuit known at the level of the Undertaking?

#### UK-31 Who establishes the endings of work

**Standing:** Settled, to reconcile; Open. The direction distinguishes
completion, acceptance, incorporation, persistence, publication and
retirement, and none is inferred from another. Reflected under
[six endings](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows).
Who establishes each ending stays open.

The commission names interruption, unsuccessful execution, abandonment,
completion, acceptance and fulfilment, and defines none. Who can establish
each? Is abandonment a property of an attempt, a Work Package or an
Undertaking? Fulfilment is [UK-14](#retained-open-as-the-debrief-asks).

No recommendation. The [table of six endings](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows)
is a reading and marks five of its six "who" cells open.

Refusal was first asked here. It now has an entry of its own,
[UK-66](#uk-66-refusal-and-work-silently-dropped), and pointers to this
entry for refusal on other pages are to be read as pointing there.

**Sharpened by the scenarios** (N1, N2): an ending for work that is neither
completed nor abandoned. Five corrections of six, and a research package
attempted twice without success, fit none of the six endings cleanly. Is
there completion with a stated limitation, and may a Work Package be set
aside without being abandoned?

**Sharpened by the critical review** (*guarantees*; *domain*, *practice*):
whether attempts on one package are one at a time, and who holds the work
from an interruption until it is allocated again, are
[UK-63](#uk-63-concurrent-attempts-and-who-holds-work-between-attempts).

#### UK-32 Reliance on partial results

**Standing:** Open.

"Useful partial results may be transferred to another execution context." A
partial result has not been accepted and may not be coherent. May a later
attempt rely on it, and who says so?

No recommendation.

**Sharpened by the critical review** (*guarantees*): who answers for a
partial result and for side effects already made, and what a later attempt
can learn of an earlier attempt's effects, are asked under
[UK-63](#uk-63-concurrent-attempts-and-who-holds-work-between-attempts).

#### UK-63 Concurrent attempts and who holds work between attempts

**Standing:** Open.

The commission confirms that "multiple execution attempts may serve the same
Work Package" (section 9). The sources do not say whether they may do so at
the same time, or who holds the work when no attempt is running. Raised by *guarantees* and *governance* in the
[critical review](./untangled-kitty-critical-review.md#proposed-new-or-sharpened-questions-for-the-architect) and by the scenarios (N3, N4, N6).

1. **Exclusion.** Are attempts on one Work Package one at a time? If more than one may act, what reconciles them? What may an attempt that was presumed interrupted still do after the work has been reassigned?
2. **Between attempts.** Who answers for a partial result, and for side effects already made, from an interruption until the work is allocated again? What can a later attempt learn of an earlier attempt's effects?
3. **Work that cannot be repeated.** A further attempt assumes the work can be attempted again. *Domain*, *practice* and *guarantees* each say irreversible work breaks that assumption.
4. **The coordinator.** What becomes of the account of coordination when the coordinating actor, not an attempt, is interrupted or replaced?

Related: UK-29, UK-30, UK-31, UK-32, UK-56. *Guarantees* lists attempt
exclusion, interruption, retry safety and partial results among the
guarantees it asks to have stated before an assessment
([UK-68](#uk-68-the-form-of-a-guarantee)).

No recommendation.

#### UK-65 Acceptance when one actor performs, accepts and incorporates

**Standing:** Open.

In the commission's
[typo example](../../architecture/domain/decisions-and-operational-history.md) one
actor produces the result and nothing more is shown. Raised by all four
lenses in the [critical review](./untangled-kitty-critical-review.md#proposed-new-or-sharpened-questions-for-the-architect) and by the collaboration view.

- Who holds acceptance when one actor performs, accepts and incorporates? Is it the requester's unless governance places it elsewhere?
- Does [INV-09](../../architecture/invariants.md#inv-09-outcomes-are-evidence-not-authority) apply to that case?
- Does silence accept?
- What kind of thing is acceptance: a fact that follows from stated conditions, or an authorised decision that someone must take? The collaboration view leaves the kind of its row UC-19 unsettled for this reason.

Positions, which differ ([disagreements preserved](./untangled-kitty-critical-review.md#between-reviewers), item 5). *Governance* and *practice* read
acceptance as absent from the example, and say this either makes silence an
authorising act or shows that the semantics are not shared. *Guarantees*
reads production, acceptance and incorporation as one legitimate act of one
actor, and objects that INV-09 with shared semantics would force a second
party into it. *Domain* places who may accept among the properties that
belong to the coordination and gives the requester by default under direct
invocation, which is also the way out *governance* proposes. Related: UK-08,
UK-55, UK-15.

No recommendation.

### Allocation and participation

**Settled.** Responsibility, accountability, allocation, participation,
decision authority and actual attempts are distinguished. Joint work,
two-person controls and offered work challenge a universal
single-responsible-individual assumption. The debrief's "One responsible
actor per allocation", and the first commission's Work Package "allocated
to a responsible actor", are no longer read as universal. Reflected on
[work packages and execution](../../architecture/domain/work-packages-and-execution.md#work-package).

**Open, by the direction.** Allocation cardinalities. Whether allocation is
part of what a Work Package is or something it may acquire. How a nested
dispatcher's position is described.

**Refined by the acceptance material** (agreed design direction and
candidate criteria).

- *Supports: one result may be worked jointly.*
  [UJ-03](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-03--collaborative-work-in-a-shared-environment)
  has "Two or more collaborating contributors" on one shared result, assessed
  as shared (AC-03.4). This agrees with the direction that a single
  responsible individual is not universal.
- *Supports: several contributors may each hold their own contribution.*
  [UJ-02](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-02--parallel-independent-contributions):
  "Contributors can progress independently" (AC-02.1) and "Contributions
  retain distinguishable provenance" (AC-02.3). Both shapes are agreed design
  direction; neither is the general case.
- *Supports: authority is apart from allocation.* "Decision authority is
  established independently of contribution production" (AC-06.4);
  "Retirement authority is distinguishable from work acceptance authority"
  (AC-07.3).
- *Leaves open:* the cardinalities. Who answers for a jointly held result
  ([UK-64](#uk-64-jointly-held-and-self-selected-work)). Whether provenance
  must be distinguishable inside a shared result: AC-02.3 is stated for
  UJ-02 only, and AC-03.4 warns against manufacturing individual artefacts.
  Whether allocation is part of a Work Package: the diagram's "Allocated
  work" is read as the Work Package and settles nothing
  ([what the acceptance material adds](#what-the-acceptance-material-adds)).

| Alternative | Consequence |
|---|---|
| A Work Package is something that can be allocated; allocation is not part of its definition (*domain*). | Offered, self-selected and noticed work fit. The reviewer calls the change genuine but small. |
| One responsible actor per allocation, with joint work as several allocations or a group as the actor. | One answerable party per allocation. A group as actor needs the organisational domain to say who answers for the group. |
| Governance sets the cardinality where it matters, so that a two-person control is an obligation of a context. **Proposed here.** | Proportionate. Two-person controls become a governance matter, not a property of every package. |

| Id | Standing |
|---|---|
| [UK-29](#uk-29-responsible-actor-delegation-and-reassignment) | Settled in part (distinctions); Candidate interpretation (the nested dispatcher) |
| [UK-64](#uk-64-jointly-held-and-self-selected-work) | Open |

#### UK-29 Responsible actor, delegation and reassignment

**Standing:** Settled in part; Candidate interpretation. The direction
distinguishes responsibility, accountability, allocation, participation,
decision authority and actual attempts. It says that joint work, two-person
controls and offered work challenge a universal single-responsible-individual
assumption. So the premise "One responsible actor per allocation" is not
universal. The recommendation below stands as a candidate reading for the
nested case only, as *governance* proposed.

"One responsible actor per allocation." If a dispatcher is allocated a
package and hands all of it to a specialist, does the dispatcher stay
responsible while the specialist performs an attempt, or has a second
allocation been made? Does reassignment make a new allocation of the same
package, and is an allocation then something with a history of its own beside
the attempts? Related: [DA-08](../cartography/questions.md#da-08-commissioning-assignment-and-who-commits).

**Recommendation:** the dispatcher stays responsible and the specialist
performs an attempt. It keeps allocation and execution apart, as the
commission asks. No record of allocations is implied.

Challenged in the critical review: *governance* qualifies the recommendation. It is right for the nested case, where a dispatcher was itself allocated the package, and the entry should say that it is about that case; delegation at the top level is ordinary allocation by the coordinating actor. *Domain* and *guarantees* agree with the recommendation ([critical review](./untangled-kitty-critical-review.md#between-a-reviewer-and-the-pages-recommendations)).

**Sharpened by the scenarios** (N4, N6): the scenarios writer reads the
commission's sections on autonomous coordination as a dispatcher allocating
Work Packages to specialists, which sits against the recommendation above
unless it is limited as *governance* suggests. The stories also needed to
know whether a specialist's bounded work is a Work Package or an attempt.

**Sharpened by the critical review** (*domain*, *practice*, *guarantees*):
whether the responsible actor may be a group, and whether allocation is part
of what a Work Package is, are
[UK-64](#uk-64-jointly-held-and-self-selected-work). Who holds the work
between attempts is
[UK-63](#uk-63-concurrent-attempts-and-who-holds-work-between-attempts).

#### UK-64 Jointly held and self-selected work

**Standing:** Open. The direction names allocation cardinalities as
open, and recognises the challenge this entry records.

"One responsible actor per allocation." Raised by *domain*, *practice* and
*guarantees* in the [critical review](./untangled-kitty-critical-review.md#proposed-new-or-sharpened-questions-for-the-architect).

- **Jointly held work.** May the responsible actor for a Work Package be a group? How is jointly held work, or deliberate two-person responsibility as a control, described against one responsible actor per allocation?
- **Work nobody was given.** Is allocation part of what a Work Package is, or something it may acquire? How is work that is offered and taken, or noticed and done, described before anyone holds it?

Positions. *Practice* says the definition builds in allocation pushed to
exactly one actor, which misfits self-selected work, jointly owned work and
two-person controls. *Domain* proposes that a Work Package be something that
can be allocated, which removes a phase from its definition, and calls the
change genuine but small ([vocabularies](./untangled-kitty-critical-review.md#vocabularies)). The two agree
on the objection; neither proposal is adopted here. Related: UK-29, UK-55.

No recommendation.

### Guarantees and independent lifetimes

**Settled.** Completion, acceptance, incorporation, persistence,
publication, retirement and continuing dependencies are distinct, and none is
inferred solely from another. The intended guarantee for dependencies is
continuity of required availability, "not indefinite retention of every
original resource", and "Substitution, transfer or explicit renegotiation may
satisfy that guarantee" (first commission, section 14). Semantic invariants,
candidate guarantees and hypotheses are distinguished. Existing supported
upgrade, integrity and recovery guarantees stand until an explicit authorised
decision changes them; nothing here changes them. Who owes a guarantee, who
relies on it, its applicability, the obligation, its discharge and failure
handling are analytical concerns, not a mandatory schema (reconciliation
commission, section 5). Reflected on
[placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md).

**Agreed design direction and candidate criteria (acceptance material, 11
December 2026).** The
[invariants I-01 to I-08](../../context/untangled-kitty-acceptance-material-2026-12-11.md#candidate-operational-invariants)
are candidate semantic distinctions. Five say that one fact does not
establish another (I-01 to I-04 and I-06), I-05 that retirement "does not
extinguish outstanding dependencies", I-07 that "Technical capability does not
confer legitimate authority", and I-08 that "An operation must not silently
reverse independently produced changes." The material says of them: "These
are distinctions we must preserve. They do not imply that each requires a
separate entity, event store, state machine or approval ceremony." And:
"Sometimes several of these facts will legitimately become established
through one action." They are "not complete collaboration contracts;
responsibility, beneficiary, applicability, discharge and failure remain to
be established". On dependencies it says: "a dependency may establish a need
for continued availability without requiring preservation of the original
execution environment", and "What matters is whether the dependency remains
adequately satisfied."

For the four obligations the direction leaves for contractual elaboration,
the journeys now give candidate criteria. They say what a journey expects.
None names who owes it, to whom, or what follows when it is not met.

| Obligation | Candidate criteria | Not stated by the material |
|---|---|---|
| Continued availability | Desideratum D-10; I-05; AC-04.5; AC-09.1 to AC-09.3 ([UJ-09](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-09--dependency-failure-and-substitution)) | Who owes it. Who judges a substitute, which AC-09.3 allows only "where permitted". |
| Preservation | AC-04.5 ("until their preservation obligations are satisfied"); AC-07.2; AC-07.5; AC-14.3 | Who holds a preservation obligation, and what satisfies it. |
| Recovery | Desideratum D-09; AC-08.1 to AC-08.6 ([UJ-08](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-08--interrupted-incorporation-and-concurrent-modification)); AC-17.1 to AC-17.6 | Who answers for a recovery. AC-08.5 lets an operation refuse "without falsely claiming successful recovery". |
| Retirement | I-04; AC-07.1; AC-07.3; AC-07.5 ([UJ-07](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-07--continued-work-after-resource-retirement)); AC-11.4 | Who holds retirement authority. AC-07.3 says only that it is distinguishable from acceptance authority. |

Two criteria bear on points the reviewers raised. AC-07.1, "Outstanding
needs are considered before resource retirement", is closer to a duty to ask
before acting than any invariant is. AC-07.5 and AC-04.5 outline a release
condition: retirement is safe once preservation obligations are satisfied,
so keeping everything for ever is not what is asked. Both are candidate
criteria with no named obligor.

**Open.** Who owes each of these obligations, and to whom
([UK-68](#uk-68-the-form-of-a-guarantee)). Also open: what a dependency
means (UK-13), whose act incorporation is (UK-15), and whether any of I-01
to I-08 enters the register of candidate architectural invariants (UK-38).

| Alternative | Consequence |
|---|---|
| Name who owes each guarantee before an assessment (*guarantees*). | Each guarantee becomes testable. It needs decisions not yet made, and the research advised against giving continued availability an owner. |
| Use the journeys' criteria as probes of whether a capability keeps the distinctions and allows what a journey expects, and leave who owes each obligation to contractual elaboration. **Proposed here.** | Matches the material's standing as candidate criteria. An assessment reports what a capability allows or prevents; it cannot report that an obligation was met or breached. |
| Treat continued availability as a design aim until it is contractually elaborated, and leave it out of the assessment's criteria (*guarantees*' fallback). | The assessment does not test an unowned guarantee. The direction's "intended guarantee" stays an aim. Desideratum D-10 and I-05 are agreed design direction, so leaving them out would need the Architect's word. |
| Name someone to speak for latent dependants, such as the future reader of an account (*governance*). | Covers needs no present party holds. Adds a responsibility the direction does not name. |

| Id | Standing |
|---|---|
| [UK-68](#uk-68-the-form-of-a-guarantee) | Settled, to reconcile (the analysis); Open (who owes each) |
| [UK-11](#uk-11-standing-of-independent-lifetimes-and-dependency-continuity) | Settled, to reconcile (distinction, intended guarantee); Open (owner) |
| [UK-38](#uk-38-standing-of-the-desiderata-and-the-semantic-invariants) | Settled, to reconcile (their standing); Open (relation to the invariant register) |
| UK-13, [retained open](#retained-open-as-the-debrief-asks) | Open |
| UK-15, [retained open](#retained-open-as-the-debrief-asks) | Settled in part (acceptance and incorporation distinct); Open (whose act) |
| UK-16, [retained open](#retained-open-as-the-debrief-asks) | Open; partly for the assessment |
| UK-17, [retained open](#retained-open-as-the-debrief-asks) | For the assessment |
| UK-18, [retained open](#retained-open-as-the-debrief-asks) | Open; existing guarantees stand meanwhile |
| [UK-39](#uk-39-evidence-and-the-three-placement-roles) | Candidate interpretation |
| [UK-69](#uk-69-lifetimes-of-the-arrangement-the-work-package-and-the-attempt) | Open |

#### UK-68 The form of a guarantee

**Standing:** Settled, to reconcile (the analysis); Open (who owes each).
The reconciliation commission (section 5) asks of a guarantee who owes it,
who relies on it, its applicability, the obligation, its discharge and
failure handling, as analytical concerns and not a mandatory schema. That
answers the first point as to form. The direction leaves the obligations of
continued availability, preservation, recovery and retirement for
contractual elaboration, so who owes them is open. The acceptance material
does not change that: its criteria are candidate criteria for each journey
([table above](#guarantees-and-independent-lifetimes)), and its status says
that for the invariants "responsibility, beneficiary, applicability,
discharge and failure remain to be established".

The pages list guarantees to establish later and state some as direction.
The *guarantees* reviewer finds that none says who owes it
([strongest objections](./untangled-kitty-critical-review.md#by-reviewer)). Raised in the [critical review](./untangled-kitty-critical-review.md#proposed-new-or-sharpened-questions-for-the-architect).

- **Form.** For each guarantee the reference states: who owes it, to whom, under what condition is it discharged, and what happens when it cannot be met?
- **Release.** For continuity of required availability in particular: is there a condition under which retirement is permitted, so that keeping everything for ever does not count as compliance?
- **Recovery.** Is a named recovery a guarantee that someone answers for (UK-18)?
- **Which guarantees.** Is "Independent Lives guarantees" in section 17 of the commission to be read as the existing implementation's guarantees, the five-lifetime distinction, or continuity of required availability?
- **Standing.** Is section 14's "The intended guarantee is continuity of required availability" a decision of the Architect, to be recorded as one, and not a finding of the research?

Positions. *Guarantees* asks for thirteen guarantees to be stated in this
form before any assessment
([readiness](./untangled-kitty-critical-review.md#readiness-for-a-capability-assessment)). *Governance*
agrees that an unowned need cannot stand and would name someone to speak for
it. The research, as *guarantees* reports it, advised against formalising
the concern with an owner. *Guarantees* also holds that point 12 of the
commission's section 17 has no subject, since the research established no
guarantee; the other three accept the premise ([disagreements preserved](./untangled-kitty-critical-review.md#between-reviewers), items 4, 10 and 11).
This page's recommendation under UK-11 names no owner; it is challenged
there. Related: UK-11, UK-18, UK-38, UK-54.

No recommendation.

#### UK-11 Standing of independent lifetimes and dependency continuity

**Standing:** Settled, to reconcile; Open (who owes continuity). The
direction distinguishes the lifetimes and their endings, and leaves
continued availability for contractual elaboration
([UK-68](#uk-68-the-form-of-a-guarantee)).

The research left independent lifetimes as a hypothesis with counter-evidence
and advised against formalising continuity of required availability "as a
concern of the domain with an owner". Its first question for the Architect
was whether continued need is a concern of the domain at all.

The commission now speaks to this in its own words. Section 13: "Preserve
and reconcile the earlier findings concerning independent lifetimes and
execution arrangements." Section 14: "Retain the Independent Lives
distinction between undertaking, execution environment, contribution,
evidence and dependency lifetimes." "The completion or retirement of one
does not automatically justify the retirement of another." "The intended
guarantee is continuity of required availability, not indefinite retention
of every original resource." "Substitution, transfer or explicit
renegotiation may satisfy that guarantee." The debrief makes dependency
continuity a review criterion (UKR-26).

So the first half of the earlier question is answered as far as the design
goes: continuity of required availability is the guarantee the Architect
intends, and the pages record it as **Architect's direction (2026-12-11)**.
The research is not changed by that: it remains a hypothesis about what
explained the incidents, with the counter-evidence it reported, and the
glossary still marks the term a *Research hypothesis*. The commission itself
lists "Dependency satisfaction, substitution and continued availability"
among the areas "not yet sufficiently elaborated to prescribe their final
semantics or implementation" (section 18).

The acceptance material states the same intent in full, as agreed design
direction. Desideratum D-10, dependency continuity: "Required capabilities,
information and contributions remain available or are appropriately
substituted." I-05: "Resource retirement does not extinguish outstanding
dependencies." Neither names an owner, and the points below stay open.

What stays open:

- Who owes continued availability to whom.
- Who judges that a substitute or a transfer satisfies the guarantee, and
  with whom a need is explicitly renegotiated.
- What makes availability "required", and who establishes that.
- Whether the glossary entry should change from *Research hypothesis*, given
  that the research found the five-part model incomplete, and if so to what.
- Whether the guarantee is meant to hold outside the kind of realisation the
  research examined, which the research could not show.

**Recommendation**, **Proposed here**: keep the glossary's research standing
for the hypothesis as an explanation, and add beside it that the distinction
and the guarantee are the Architect's direction for the design, which is how
the glossary already shows the two standings. Name no owner until the
Architect does. The pages do not act beyond that:
[placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md)
records the guarantee as direction, names no owner and catalogues nothing.

Challenged in the critical review: *guarantees* rejects the recommendation as it stood at the commit reviewed (a desideratum with no owner or mechanism implied) and as it stands now, because a guarantee with no obligor cannot be violated, tested or kept. The reviewer asks either for a named owner or for continued availability to be called a design aid everywhere and taken out of the assessment criteria. *Governance* says the future reader of an account is a latent dependant and someone must speak for that need. The two agree the present position cannot stand and pull in different directions ([critical review](./untangled-kitty-critical-review.md#between-a-reviewer-and-the-pages-recommendations); [disagreements preserved](./untangled-kitty-critical-review.md#between-reviewers), item 11).

**Sharpened by the critical review** (*guarantees*): who owes the guarantee,
to whom, when it is discharged, and under what condition retirement is
permitted, are asked for every guarantee under
[UK-68](#uk-68-the-form-of-a-guarantee).

#### UK-38 Standing of the desiderata and the semantic invariants

**Standing:** Settled, to reconcile (their standing); Open (their relation
to the invariant register). The full statements are held in the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
and the Architect gave their standing: "agreed design direction and
candidate criteria, not blanket ratification of implementation
consequences". The desiderata are "guiding qualities" that "provide a basis
for evaluating alternative realisations later". The invariants are
"distinctions we must preserve", and the reconciliation commission says
semantic invariants are not complete contracts (section 5). So the
desiderata are design aids, as the question supposed, and their one home is
the source record. The numbering the first pass inferred from the debrief's
ranges is confirmed
([differences](#how-the-debriefs-summaries-differ-from-the-full-material)).

Still open: desiderata D-01 to D-27 and I-01 to I-08 stand beside QA-01 to
QA-13 and INV-01 to INV-13 (UKR-44, UKR-45, UKR-46). Should any of the eight
enter the register of candidate architectural invariants, and in what
wording? How do the desiderata relate to the quality attributes?

**Recommendation**, **Proposed here**: cite both by identifier from the
source record and keep no second list of them. Decide their relation to INV
and QA at the Architect's review. Copying them into the registers now would
give one question two homes.

*How this changed.* The first pass asked this while only the debrief's
names were held, and recommended keeping both "by name only" until the full
statements arrived ([record](#what-was-received-and-what-was-not)).

**Sharpened by the critical review** (*guarantees*): the eight semantic
invariants forbid inferences, bind no one to ask anything before acting, and
give no condition under which retirement is allowed. The reviewer rejects
I-05 (written I05 in the review) as an assessment criterion, since it
presupposes that continued need is a domain concern, and calls that
"formalisation by the back door" ([critical review](./untangled-kitty-critical-review.md#between-a-reviewer-and-the-pages-recommendations)).
Related: [UK-68](#uk-68-the-form-of-a-guarantee).

How the full material bears on the challenge. The reviewer read the
debrief's one-line forms. The full wording agrees with the reading that the
invariants forbid inferences: five of the eight say that one fact "does not
establish" another, and I-05 that retirement "does not extinguish" a
dependency. The material itself says they are not complete
contracts. Two acceptance criteria go further than the invariants, as
candidates: AC-07.1 asks that outstanding needs be considered before
retirement, and AC-07.5 with AC-04.5 outline when retirement is safe
([guarantees](#guarantees-and-independent-lifetimes)). I-05 is now agreed
design direction as a distinction. Whether it is a criterion an assessment
applies, and who would owe what it implies, the material does not say. The
challenge stands to that extent.

#### UK-39 Evidence and the three placement roles

**Standing:** Candidate interpretation. It is consistent with roles that
may coincide or be distributed, and with placement independent of storage.

"Do not assume a fourth role or dedicated storage." The independent-lifetimes
list includes evidence, which has no role of its own. Is evidence placed
under whichever of target, contribution and coordination fits it in context,
as [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md)
infers?

No recommendation.

#### UK-69 Lifetimes of the arrangement, the Work Package and the attempt

**Standing:** Open.

The commission retains five lifetimes from the research: "undertaking,
execution environment, contribution, evidence and dependency" (section 14).
The design of 11 December adds things that begin and end and are not among
the five. Raised by *domain* and *guarantees* in the [critical review](./untangled-kitty-critical-review.md#proposed-new-or-sharpened-questions-for-the-architect).

- What are the lifetimes of the coordination arrangement, the Work Package and the Execution Attempt, beside the five?
- When a Mission ends and its Undertaking continues, what becomes of what the Mission kept about its coordination?
- The same when an Undertaking moves to a lighter arrangement (UK-21).

Related: UK-11, UK-20, UK-21, UK-54. No recommendation.

### History authority and proportionate traceability

**Settled.** Event distribution, durable history, current state,
reconstruction, and the assessment of historical evidence against current
circumstances are distinct. A bus or a ledger does not establish
completeness or authoritative reconstruction. Traceability is proportionate:
keep enough about intent, responsibility, consequential decisions, work,
results and outstanding obligations, with no universal mandatory artefact
set. Reflected on
[decisions and operational history](../../architecture/domain/decisions-and-operational-history.md).
Candidate invariant INV-03 says more than the direction, and is not edited
([current understanding](#current-understanding)).

**Open, by the direction.** The authority of history, its completeness and
how gaps are detected (UK-10), with the guarantees of current-state queries
and reconstruction (UK-19). Whether governance may set a floor of durable
information, and who sets it (UK-20).

**Refined by the acceptance material** (agreed design direction and
candidate criteria).

- *Supports: what history is for, whatever keeps it.* Desideratum D-07,
  semantic integrity: "Operational facts, assessments, decisions and
  outcomes remain distinguishable." Desideratum D-13, operational
  intelligibility: "Participants can understand what happened, what remains
  outstanding and what requires attention." Both are qualities of what
  participants can tell. Neither names a mechanism, a record or a ledger.
- *Supports: a record can lag behind what happened.*
  [UJ-17](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-17--partial-success-across-destinations)
  is the case where "a contribution persists but its associated coordination
  update fails". Its candidate criteria: accomplished and unsuccessful
  effects stay distinguishable (AC-17.1), "Partial success is not reported
  as complete success" (AC-17.2), participants "can establish which
  obligations remain outstanding" (AC-17.5), and "Where reconciliation
  requires judgement, relevant uncertainty is surfaced" (AC-17.6). AC-08.1
  asks the same of an interrupted operation. This agrees with the direction
  that a ledger does not establish completeness, and it gives the *gap
  detection* alternative below a concrete case. It asks that the gap be
  intelligible to participants, not that a mechanism detect it.
- *Supports: evidence is not present applicability.* I-06, with AC-12.2:
  "Historical evidence remains distinguishable from current assurance
  applicability."
- *Supports: competing records are a failure where records are relied on.*
  AC-16.4: "The system does not silently create competing authoritative
  records when expected artefacts cannot be located." It presupposes that
  some record is authoritative in that arrangement. It does not say which,
  or that every context has one.
- *Leaves open:* which account prevails, whether any record is sufficient
  to reconstruct state, and who holds that authority (UK-10); whether these
  qualities bind every context or only where governance asks (UK-20); and
  the difference with INV-03, which is unchanged.

| Alternative | Consequence |
|---|---|
| Precedence: where a view and the record disagree, the record prevails. | Simple to state. Unsafe without sufficiency, says *guarantees*. |
| Sufficiency: the record is enough to reconstruct state. | INV-03's present wording. Against the direction unless limited to contexts that keep such a record. |
| Gap detection: a missing entry can be noticed. | An account can say what it does not know. Needs something to compare against. |
| Governance in each context says which of these it requires. **Proposed here.** | Proportionate and consistent with the direction. INV-03 would need rewording as a context-dependent guarantee. |

| Id | Standing |
|---|---|
| [UK-10](#uk-10-authoritative-history-and-the-five-responsibilities) | Settled, to reconcile (the distinctions); Open (authority, completeness, gap detection) |
| UK-19, [retained open](#retained-open-as-the-debrief-asks) | Open, with UK-10 |
| UK-20, [retained open](#retained-open-as-the-debrief-asks) | Settled in part (no mandatory artefact set); Open (any floor, who sets it) |
| [UK-34](#uk-34-what-makes-a-decision-operationally-significant) | Candidate interpretation |
| [UK-37](#uk-37-decision-provenance-and-operational-awareness) | Open; partly for the assessment |

#### UK-10 Authoritative history and the five responsibilities

**Standing:** Settled, to reconcile; Open.

**Direction, 11 December 2026:** event distribution, durable history,
current state, reconstruction and the assessment of historical evidence are
distinct, and a bus or a ledger does not establish completeness or
authoritative reconstruction. That answers whether the distinctions are to
be reflected in how Events is described: they are, on
[decisions and operational history](../../architecture/domain/decisions-and-operational-history.md).

**Still open, by the direction:** the authority of history, its
completeness and how gaps are detected. INV-03 says more than the direction
and is not edited. The first pass recommended deciding after the
assessment, and *guarantees* challenged that. Since the baseline instruction
no open topic has to be decided first: a finding on the authority or
completeness of history is conditional on which of precedence, sufficiency
and gap detection it tests
([findings that depend on an unresolved interpretation](#findings-that-depend-on-an-unresolved-interpretation)).

*The question as the first pass asked it.*

Does INV-03 stand as an intended guarantee to be established later, given the
commission's cautions (UKR-28)? Does it require that state be *reconstructed*
from the event record, or only that the record prevails where a view
disagrees with it? Does it extend to directly invoked work? Are the five
responsibilities of section 12 to be reflected in how the Events
responsibility is described (UKR-47)? Is "Audit history" in Figure 12 the
same claim as "authoritative history" (UKR-48)? Related and not replaced:
[D-09](../../plans/open-decisions.md#the-default-placement-of-coordination-records),
[D-10](../../plans/open-decisions.md#left-to-solution-design) and
[D-16](../../plans/open-decisions.md#a-home-for-custody-of-results-and-the-operational-record).

**First-pass recommendation:** leave INV-03 and the Events entry as they are; carry the
five responsibilities and the guarantees to establish on
[decisions and operational history](../../architecture/domain/decisions-and-operational-history.md);
decide after the capability assessment.

Challenged in the critical review: *guarantees* rejects the order. The assessment needs to know which of precedence, sufficiency and gap detection it is looking for, and precedence without sufficiency is unsafe. The reviewer adds that the statement "A transition can be legitimate and unrecorded" on the decisions page cannot stand beside INV-03, and calls the reconciliation of INV-03 with the commission's caution "formally correct and operationally evasive" ([critical review](./untangled-kitty-critical-review.md#between-a-reviewer-and-the-pages-recommendations)).

**Sharpened by the critical review** (*guarantees*): does INV-03 mean
precedence (the record prevails), sufficiency (the record is enough to
reconstruct), gap detection (a missing entry can be noticed), or which
combination? Can establishing a transition and recording it come apart? Is
this to be decided before the capability assessment and not after?

**Sharpened by the scenarios and by the collaboration view**: who tells
Events is
[UK-62](#uk-62-who-consults-charter-and-the-organisational-domain-and-who-tells-events);
which domain holds the distribution of events and durable history is
[UK-67](#uk-67-a-domain-for-events-history-and-incorporation).

#### UK-34 What makes a decision operationally significant

**Standing:** Candidate interpretation.

"Preserve operationally significant decisions and their provenance
proportionately." No source says where the line is, or who judges. Without a
test the judgement falls to the actor doing the work.

**Recommendation:** none adopted. [Decisions and operational history](../../architecture/domain/decisions-and-operational-history.md)
suggests a candidate test: a decision is significant when it changes what is
pursued, changes who is responsible, departs from applicable guidance, or
would be costly to reverse.

#### UK-37 Decision provenance and operational awareness

**Standing:** Open; partly for the assessment.

Figure 12 has "Actor decisions" as a source of operational events. Is making
decisions and their provenance intelligible part of
[operational awareness](../../architecture/domain/operational-awareness.md), which today concerns no
decisions? UKR-49.

No recommendation.

### Governance contexts

**Settled.** Governance may derive from organisational, project, repository,
undertaking, coordination and work contexts, not solely from actor profiles.
No rigid inheritance hierarchy or last-writer-wins override is presumed.
Reflected on [contextual governance](../../architecture/domain/contextual-governance.md#contexts-that-govern-work).

**Open.** Who states undertaking-level expectations and whether they can bind
(UK-24); whether all applicable governance is Charter content (UK-25);
contexts outside the organisation, such as law, contract or a client (UK-61).

**Challenges to the direction, retained.** Three reviewers say the
undertaking is what governance applies to, not a source of it. *Domain* and
*practice* say "repository" is a term of one realisation in a list of
contexts. The direction lists both. If the reviewers are right, the
undertaking context contributes only choices within what wider contexts
allow, and the repository context would need a counterpart outside software
for the list to stay technology-neutral.

| Id | Standing |
|---|---|
| [UK-24](#uk-24-the-undertaking-as-a-scope-of-governance) | Settled, to reconcile (a context governance may derive from); Open (who states it, whether it binds) |
| [UK-25](#uk-25-applicable-charter-or-applicable-governance) | Candidate interpretation; Open (whether all governance is Charter content) |
| [UK-61](#uk-61-scopes-outside-the-organisation-and-repository-as-a-scope) | Settled, to reconcile (repository is a listed context); Open (contexts outside the organisation) |

#### UK-24 The undertaking as a scope of governance

**Standing:** Settled, to reconcile; Open. The direction lists the
undertaking among the contexts from which governance may derive. Who states
its expectations, whether they bind, and whether they carry over a change of
arrangement stay open, with the reviewers' objection recorded under
[governance contexts](#governance-contexts).

Figure 2 has "Undertaking: approach and expectations" as a contributing
scope. Who states them: whoever commits, whoever coordinates, or an authority
holder? Are they Charter content, coordination content, or the commission of
the work, which is what governance applies *to*? Can an undertaking-level
expectation bind, or only select within what wider scopes allow? Do they
carry over when the arrangement changes? Related:
[DA-22](../cartography/questions.md#da-22-selection-activation-and-their-cardinality);
UKR-51.

No recommendation.

**Sharpened by the critical review** (*domain*, *governance*, *practice*):
three reviewers say the undertaking scope is the thing governed and not a
governor ([point 7](./untangled-kitty-critical-review.md#7-contextual-governance-at-appropriate-scopes)).

#### UK-25 Applicable Charter or applicable governance

**Standing:** Candidate interpretation; Open. The direction speaks of
governance, not of Charter alone, and names forms, such as technical
permission and mechanical enforcement, that need not be Charter content. The
pages use "applicable governance" as the general term. Whether all of it is
Charter content stays open.

Figure 1 says "Applicable Charter"; the commission says "applicable
governance". Is all applicable governance Charter content? If so, guards and
guarantees set up outside any Charter content are either not governance or
unstated Charter. Related: [DA-17](../cartography/questions.md#da-17-the-two-meanings-of-guard),
[DA-29](../cartography/questions.md#da-29-guarantees-provided-outside-charter); UKR-55.

No recommendation. The pages quote each source in its own words.

#### UK-61 Scopes outside the organisation and repository as a scope

**Standing:** Settled, to reconcile; Open. The direction lists the
repository as a context. The *domain* and *practice* objection to it is
retained under [governance contexts](#governance-contexts). Contexts outside
the organisation stay open.

The commission, section 5: "Organisational, project, repository, undertaking
and role-specific scopes may contribute to the applicable governance."
Raised in the [critical review](./untangled-kitty-critical-review.md#proposed-new-or-sharpened-questions-for-the-architect) and at
[point 7](./untangled-kitty-critical-review.md#7-contextual-governance-at-appropriate-scopes).

- **Outside the organisation.** Are scopes above and beside the organisation to be represented: law, regulation, contract, a client, a venue, a funder? *Governance* and *practice* each find the external party missing.
- **Repository.** Is repository a scope of governance in the domain, or a term of one realisation? *Domain* and *practice* say it is a software term in a scope position. UK-07 asks whether project and repository are one scope or two; this asks whether repository belongs in the list at all.

No recommendation. The commission's list says "may contribute" and does not
claim to be complete.

### Governance failure and exceptions

**Settled.** Direct invocation is governed too, and autonomous does not mean
ungoverned. Technical permission is not decision authority, and mechanical
enforcement is one form of governance among several.

**Open, by the direction.** What a governance failure is, and what follows:
conflicting contexts, a binding constraint never conveyed, an arrangement
governance does not permit, an unanswered referral, a record that was too
thin, delegation beyond authority, refusal and work silently dropped. UK-60
gathers them; each is also asked singly.

**Refined by the acceptance material** (agreed design direction and
candidate criteria).

- *Supports: a pending referral is not approval.*
  [UJ-10](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-10--asynchronous-decision-referral):
  "Pending authorisation does not constitute approval" (AC-10.4). The
  decision, its scope and context are intelligible (AC-10.1); "Applicable
  decision authority can be established" (AC-10.2); "A request for
  information is distinguishable from a request for authorisation"
  (AC-10.3); unaffected work may go on (AC-10.5); and "Material changes to
  the decision context trigger appropriate reassessment of applicability"
  (AC-10.6). AC-10.4 agrees with the *governance* reviewer's principle that
  silence leaves authority where it was, for the case of a referral still
  pending.
- *Supports: exceptions are possible, and are decisions.*
  [UJ-12](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-12--changing-expectations-during-ongoing-work):
  "Legitimate decisions concerning continued work, adaptation or exceptions
  remain possible" (AC-12.5). Changed expectations "do not automatically
  invalidate unrelated work" (AC-12.3), and reassessment "is proportionate
  to the affected guarantees" (AC-12.4). An exception is thus something
  decided under authority, not a default. Whose authority is not said.
- *Supports: changed risk is referred.* "Changed expectations or risks are
  referred to legitimate decision authority" (AC-09.4). I-07: "Technical
  capability does not confer legitimate authority."
- *Supports: an operation may refuse.* "An operation may refuse to continue
  without falsely claiming successful recovery" (AC-08.5). That is refusal
  by an operation. Refusal of work by an actor
  ([UK-66](#uk-66-refusal-and-work-silently-dropped)) has no journey.
- *Leaves open:* conflict between contexts, where AC-12.1 expects that
  "Participants can establish which expectations apply" and gives no rule; a
  constraint never conveyed; an arrangement governance does not permit; how
  long a referral may stay pending and what follows
  ([UK-36](#uk-36-an-unanswered-referral)); a record that was too thin;
  delegation beyond authority; work silently dropped. The *governance*
  reviewer asked whether the full invariants and UJ-10 to UJ-12 cover
  "silence, lapse and conflict". They cover a pending referral and
  exceptions. They do not cover lapse or conflict.
- *Read under the direction.* UJ-12 names a "Charter authority" among its
  actors. Governance derives from several contexts, so this is read as
  whoever holds authority over the expectations that changed. The reading is
  **Proposed here**.

| Alternative | Consequence |
|---|---|
| No rule now; only the stated limits hold (the first pass's recommendation under UK-23). | No new mechanism. An assessment has no criterion for an override, a bypass or a silent default (*governance*). |
| Statements of principle: what was made binding is relaxed only under the authority of whoever made it binding; two binding expectations that cannot both be met are referred; silence leaves authority where it was; a result made under an unpermitted arrangement is non-conforming whoever is at fault (*governance*). | Criteria without a mechanism. The reviewer records the risk that they are read as new mandatory governance, which the first commission excludes. *Practice* holds that no answer to conflicts is acceptable for now. |
| The reference names the failure paths, and each context's governance says what follows. **Proposed here.** | Proportionate. An assessment checks whether a capability lets a context express and detect them. AC-10.4 and AC-12.5 are candidate criteria for two of the paths. |

| Id | Standing |
|---|---|
| [UK-60](#uk-60-governance-failure-paths-and-derogation) | Open |
| [UK-23](#uk-23-composition-and-relaxation-between-scopes) | Open |
| [UK-26](#uk-26-what-binds-a-directly-invoked-actor) | Open |
| [UK-27](#uk-27-an-arrangement-that-governance-does-not-permit) | Open |
| [UK-36](#uk-36-an-unanswered-referral) | Open |
| [UK-66](#uk-66-refusal-and-work-silently-dropped) | Open |

#### UK-60 Governance failure paths and derogation

**Standing:** Open. The direction names it with UK-57 and UK-64.

The pages state how contextual governance is meant to work. The *governance*
reviewer finds every path by which it fails open, and none treated as
consequential for the next step
([strongest objections](./untangled-kitty-critical-review.md#by-reviewer)). Each path has a question
already; this entry asks about them together.

| Failure path | Asked singly under |
|---|---|
| Conflict between scopes | UK-23 |
| A binding constraint never conveyed | UK-26 |
| An arrangement governance does not permit | UK-27 |
| An unanswered referral | UK-36 |
| A record that was too thin | UK-20, UK-34, UK-35 |
| Delegation beyond authority | UK-29, [UK-57](#uk-57-who-answers-for-an-undertaking) |

1. **Scope of the assessment.** Is a capability assessment to judge how existing capabilities behave on these paths? If so the reference has to say what a failure is.
2. **Derogation.** Is a principle wanted now: what was made binding is relaxed only by or under the authority of whoever made it binding, and two binding expectations that cannot both be met are referred and not resolved by the actor?
3. **A non-conforming result.** What is the status of a result produced under an unpermitted arrangement, or in ignorance of a binding constraint, whoever is at fault?
4. **A record as a constraint.** Is an obligation to keep a record itself an applicable constraint, to be conveyed with the work before it starts? Where nothing is kept, is it an acceptable outcome that no account is possible, and who decides that? (*governance*, *practice*)
5. **Change over time.** Which governance binds a later attempt after reassignment, and an Undertaking that spans a change of rule: that in force at allocation or that in force when the work is done? (*guarantees*, *governance*)
6. **Silence.** Does an unanswered referral leave authority where it was, and does the absence of a record establish neither compliance nor breach?

Positions. *Governance* proposes
[statements of principle](./untangled-kitty-critical-review.md#statements-of-principle) for points 2, 3, 4
and 6 and says none is a mechanism, record, field, state, event or approval
step. It also records the opposite reading against itself: a reader could
harden them into required fields, and the Architect may judge them "New
mandatory governance mechanisms" within section 20 of the commission.
*Practice* holds that no answer to conflicts is acceptable for now. No
reviewer settles whether a statement that someone answers is governance
machinery ([disagreements preserved](./untangled-kitty-critical-review.md#between-reviewers), items 9 and 10). This page's recommendation under UK-23 is
for no rule now; it is challenged there.

No recommendation.

#### UK-23 Composition and relaxation between scopes

**Standing:** Open.

"Do not presume a rigid inheritance hierarchy or a last-writer-wins override
mechanism." When contributions from different scopes disagree, what decides?
Is a rule wanted at this stage at all? May a narrower scope relax an
expectation a wider scope made binding, and on whose authority? Related:
[DA-27](../cartography/questions.md#da-27-waiving-obligations-and-recording-deviations),
[DA-26](../cartography/questions.md#da-26-exclusivity-and-values-against-obligations).

- (a) No rule now: only the two stated limits hold (bindingness is not decided by position or prompt order; general principles need not be repeated).
- (b) A candidate rule is wanted before the capability assessment, so that an existing override mechanism can be judged against it.

**Recommendation:** (a). [Contextual governance](../../architecture/domain/contextual-governance.md)
proposes no rule.

Challenged in the critical review: *governance* rejects (a). A derogation principle is not an algorithm and is, in the reviewer's reading, already implied by the page's own candidate; without it an existing override mechanism cannot be judged against anything ([critical review](./untangled-kitty-critical-review.md#between-a-reviewer-and-the-pages-recommendations)). *Practice* holds that no answer to conflicts is acceptable for now ([disagreements preserved](./untangled-kitty-critical-review.md#between-reviewers), item 9).

**Sharpened by the critical review** (*governance*): the principle proposed
is that what was made binding is relaxed only by, or under the authority of,
whoever made it binding, and that an actor facing two binding expectations
it cannot both meet refers and does not resolve. It is asked with the other
failure paths under [UK-60](#uk-60-governance-failure-paths-and-derogation).

#### UK-26 What binds a directly invoked actor

**Standing:** Open.

In direct invocation there may be nothing between the request and the actor
but a prompt. How does the actor come to know what binds, and who answers for
a binding constraint that was left out: the requester, the actor, or whoever
maintains the profile?

No recommendation.

**Sharpened by the critical review** (*governance*) **and by the scenarios**
(N1, N7): what is the status of a result produced in ignorance of a binding
constraint, whoever is at fault
([UK-60](#uk-60-governance-failure-paths-and-derogation))? And who consults
Charter and the organisational domain in each arrangement
([UK-62](#uk-62-who-consults-charter-and-the-organisational-domain-and-who-tells-events))?

#### UK-27 An arrangement that governance does not permit

**Standing:** Open.

Governance may say which arrangements are "appropriate or permitted". What
follows when work is invoked through an arrangement that is not permitted for
it, and how is that noticed? It is not thereby a Mission.

No recommendation. This is one of the missing refusal cases noted under
[scenario coverage](#what-the-set-lacks).

**Sharpened by the critical review** (*governance*): what is the status of a
result produced under an arrangement that was not permitted? The reviewer
proposes that it is non-conforming whoever is at fault, and that a
constraint on the arrangement can realistically be checked only where
results are accepted, incorporated or published
([UK-60](#uk-60-governance-failure-paths-and-derogation)).

#### UK-36 An unanswered referral

**Standing:** Open.

A referral may wait hours or days. May the actor continue on parts the
question does not touch? Does work done meanwhile on the old objective count?
What if no answer comes? **The same question as** the open point "Unanswered
referral" on [interaction semantics](../cartography/interaction-semantics.md#open-questions);
related: [DA-20](../cartography/questions.md#da-20-failure-and-uncertainty-in-the-interactions).

No recommendation.

**Sharpened by the critical review** (*governance*, *practice*,
*guarantees*): three reviewers find the unanswered referral unhandled.
*Governance* proposes that it leaves authority where it was, that time
confers nothing and that referring does not discharge the referrer
([UK-60](#uk-60-governance-failure-paths-and-derogation), point 6).

#### UK-66 Refusal and work silently dropped

**Standing:** Open.

Moved here from UK-31. The debrief's review criteria ask that
"interruption/refusal/recovery are intelligible", and the 11 December
sources say nothing more about refusal. Raised by *practice* and
*governance* in the [critical review](./untangled-kitty-critical-review.md#proposed-new-or-sharpened-questions-for-the-architect) and by the collaboration view and the scenarios
(N7, and N6 implicitly).

- May an actor decline an allocation? What then becomes of the Work Package, and who must act?
- May an actor decline a referral, or decline to incorporate a result?
- Does the answer differ between direct invocation and allocation in a Mission?
- What of work that was taken and then silently dropped, where nobody declined and nothing was done?

The page on Work Packages
[sets out what existing pages hold](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows)
and proposes no semantics. The collaboration view's row UC-07 says only that
a decline, if made, is explicit. Related: UK-27 (an arrangement that is not
permitted), UK-36 (a referral nobody answers), UK-46, UK-31.

No recommendation.

### Domain placement and boundaries

**Settled.** Problem domains, bounded contexts, logical responsibilities,
capabilities and deployed services are kept apart, and no service is
inferred from a box in a diagram. An Execution Attempt is distinct from the
Work Package it serves.

**For the assessment.** These four ask where existing logical
responsibilities and domains draw their lines: whether the Mission Engine
and the canvas cover all coordination, where the attempt sits, where
coordination ends and execution begins, and where events, history and
incorporation belong. Evidence about existing capabilities bears directly on
them, and deciding first would presume a mapping, against the debrief's
criterion "existing capability mapping is not presumed".

| Id | Standing |
|---|---|
| [UK-03](#uk-03-the-mission-engine-and-the-canvas) | For the assessment |
| [UK-30](#uk-30-where-execution-attempt-sits) | For the assessment |
| [UK-56](#uk-56-the-boundary-between-coordination-and-execution) | For the assessment; Open as to whether the boundary differs by arrangement |
| [UK-67](#uk-67-a-domain-for-events-history-and-incorporation) | For the assessment |

#### UK-03 The Mission Engine and the canvas

**Standing:** For the assessment.

Does the logical responsibility named Mission Engine cover all operational
coordination, including direct invocation and the shared work semantics, or
Mission coordination only? The same question applies to the Mission
Coordination canvas ([DA-16](../cartography/questions.md#da-16-the-canvas-and-operational-coordination),
which this sharpens) and to the [operational coordination](../../architecture/domain/operational-coordination.md)
page, which is written with the Mission as its only unit (UKR-38). It bears
on ADR-0002, which is Proposed, and on INV-01, INV-02, INV-03 and INV-08, all
of which name the engine or a Mission.

- (a) The responsibility covers all of it and keeps its name. The Architect's picture of 2026-11-29 already lists "work-package lifecycle" and "governed operations" inside it.
- (b) The responsibility is Mission coordination; the shared work semantics are a responsibility of their own.
- (c) Not decided before the capability assessment.

**Recommendation:** (c), with (a) as the working reading. Redrawing the
logical architecture now would presume a mapping, against the debrief's
criterion. ADR-0002 should be re-read against the 11 December direction
before it is put for approval.

#### UK-30 Where Execution Attempt sits

**Standing:** For the assessment.

Is an Execution Attempt a concept of collaborative execution, which performs
the work, or of operational coordination, which knows that several attempts
served one package? How does it relate to "pending transition execution" in
the candidate semantic floor? UKR-41, UKR-42.

No recommendation. Work packages and execution offers a reading: the attempt
is an occurrence in collaborative execution and its relation to the package
is known to coordination.

#### UK-56 The boundary between coordination and execution

**Standing:** For the assessment; Open in part.

The commission lists "The precise boundary between coordination and
neighbouring execution responsibilities" among its outstanding design
questions (section 18). The debrief's list of outstanding questions does not
have it.

Current understanding, from the pages. Wayfinder has two domains here,
[operational coordination](../../architecture/domain/operational-coordination.md) and
[collaborative execution](../../architecture/domain/collaborative-execution.md), drawn before
Undertaking, Execution Attempt and the dispatcher arrangement were named.
The commission keeps allocation apart from execution, and the Work Package
apart from the attempts that serve it (sections 8 and 9). In the dispatcher
arrangement, "The coordinating actor maintains the objective, relevant
context, allocation decisions, dependencies, progression and synthesis."
(section 10), while specialists perform. "The existing Core is reported to
distinguish Mission coordination state from Work Package progression"
(section 9), which is **Architect's report (not verified)**.

Where the boundary is not settled:

1. **Execution Attempt.** Whether it is a concept of execution, of
   coordination, or known to both ([UK-30](#uk-30-where-execution-attempt-sits)).
2. **Progression.** Whether establishing that a Work Package has moved on is
   a coordination responsibility under every arrangement, including direct
   invocation where no coordinating party is distinct from the actor
   ([UK-09](#uk-09-shared-progression-and-the-semantic-floor),
   [UK-55](#uk-55-shared-work-package-semantics-property-by-property)).
3. **The dispatcher.** An actor that both coordinates and takes part in
   execution: which of its acts fall on which side
   ([UK-29](#uk-29-responsible-actor-delegation-and-reassignment)).
4. **Interruption and reassignment.** Who notices that an attempt has
   stopped, and who decides that the work is to be attempted again or by
   another ([UK-31](#uk-31-who-establishes-the-endings-of-work)).
5. **Results.** Where a result passes from the actor who produced it to
   whoever relies on it ([UK-08](#uk-08-result-outcome-contribution-and-acceptance),
   [UK-32](#uk-32-reliance-on-partial-results)).

Is the boundary to be drawn as one line between the two existing domains, or
is it expected to differ by arrangement? And does the existing split into
operational coordination and collaborative execution still fit, or is that
itself to be reviewed?

No recommendation. The question gathers points that the entries cited carry
singly; it adds the request that the boundary be stated as a whole. Nothing
here redraws a domain. The capability view on
[capability and collaboration views](./capability-and-collaboration-views.md)
distinguishes "domain responsibilities, logical capabilities and deployed
service boundaries", as the commission's section 16 asks, and does not
settle this either.

#### UK-67 A domain for events, history and incorporation

**Standing:** For the assessment.

The [capability view](./capability-and-collaboration-views.md#capabilities-by-domain-concern)
finds three capabilities that the sources place in no domain: distributing
operational events, preserving durable history, and accepting and
incorporating results. Raised by the writer of that view.

- (a) They are to be placed, in an existing domain or a new one.
- (b) "Events" is deliberately a logical responsibility only, and the domain model is not expected to hold it.
- (c) Not decided before the capability assessment.

The view records the finding and proposes no new domain. Incorporation is
also [UK-15](#retained-open-as-the-debrief-asks); the five responsibilities
are UK-10; operational awareness is UK-37; the boundary between coordination
and execution is UK-56. Related:
[D-16](../../plans/open-decisions.md#a-home-for-custody-of-results-and-the-operational-record).

No recommendation.

### Vocabulary

**Settled.** Historical terminology must not constrain the capability. Where
a compound of Mission (Mission Proposal, Commissioning, child Mission,
Mission outcome, Mission Type, Mission definition, Mission Engine,
Progression) carries the meaning of 7 December, when Mission meant every
committed pursuit, it is read in the current sense: what was said of that
pursuit is now said of the Undertaking. The glossary holds the entries.

| Id | Standing |
|---|---|
| [UK-70](#uk-70-homonyms-and-the-compounds-of-mission) | Settled, to reconcile (the compounds); Candidate interpretation (each homonym) |
| [UK-08](#uk-08-result-outcome-contribution-and-acceptance) | Candidate interpretation |

#### UK-70 Homonyms and the compounds of Mission

**Standing:** Settled, to reconcile (the compounds); Candidate
interpretation (each homonym). Historical terminology must not constrain the
capability. The compounds of Mission are read in the current sense
([vocabulary](#vocabulary)). Whether each name is kept is a choice for the
glossary, not a change of meaning. The homonyms are settled one by one.

The commission asks reviewers to "Distinguish genuine conceptual
deficiencies from differences in naming preference or implementation
convenience." (section 17). These are the points of naming the reviewers
raise that are more than preference, because one word is used for two
things. Raised across the lenses in the [critical review](./untangled-kitty-critical-review.md#proposed-new-or-sharpened-questions-for-the-architect) and at
[point 13](./untangled-kitty-critical-review.md#13-terminology-conflicts).

| Word | The two or more uses |
|---|---|
| Allocation | The glossary's sense, and the allocation of work |
| Arrangement | Coordination arrangement, and execution arrangement |
| Operation | Governed Operation, Wayfinder's named operations, and the existing tool's "Op" |
| Invariant, guarantee | Each used for two kinds of statement |
| "Resolved applicable guidance" | Used where binding constraints are meant |
| Responsible | Answerable on these pages; the organisational domain uses the word the other way (*domain*, *governance*, *practice*) |

And the compounds of Mission that still carry the meaning of 7 December:
Mission Proposal, Commissioning, child Mission, Mission outcome, Mission
Type, Mission definition, Mission Engine, Progression. Are they to be
decided as a set, and are the homonyms to be settled before the assessment
or left to it?

Positions. *Domain* says Undertaking is the Mission of 7 December renamed
and that what the design introduces is a narrowed Mission whose compounds
still mean the old thing. *Domain* and *practice* each propose a
[vocabulary](./untangled-kitty-critical-review.md#vocabularies); the two differ and neither is adopted.
Single compounds are asked under UK-03, UK-04 and UK-05; authority and
authorisation under UK-28; Governed Operation under UK-02. Related: UK-47.

No recommendation.

#### UK-08 Result, Outcome, Contribution and acceptance

**Standing:** Candidate interpretation.

Are the readings in UKR-16 and UKR-17 acceptable: Result as the general
word, Outcome as a report that is evidence, Contribution as a result offered
for incorporation, and "result acceptance" kept apart from taking on work?
Should Contribution leave the Exploratory section of the glossary?
[Work packages and execution](../../architecture/domain/work-packages-and-execution.md)
asks the same and adds that the three "should not be merged or ranked without
the Architect".

**Recommendation:** adopt the readings as working vocabulary; leave
Contribution exploratory until [UK-14](#retained-open-as-the-debrief-asks)
and [UK-15](#retained-open-as-the-debrief-asks) are further on.

**Sharpened by the collaboration view and by the critical review**: this
entry asks what result acceptance is called. It does not ask what kind of
thing it is (a fact that follows from stated conditions, or an authorised
decision) or who holds it when one actor does everything. Both are
[UK-65](#uk-65-acceptance-when-one-actor-performs-accepts-and-incorporates).

### Methodology (OCDD)

**Settled.** Objective & Collaboration-Driven Development is the approved
principal methodology: objective-driven, contract-first, contextually
governed, actor-centric, proportionately coordinated, evidence-informed and
evolutionary. Specifications, tests, behavioural examples and recipes are
useful instruments, not universally mandatory organising mechanisms.
Wayfinder is both guiding reference and living demonstration
(reconciliation commission, section 3). The definition is the supplementary
commission's "current working definition". These questions are about OCDD's
scope, its relation to what was already here, and the challenge the
supplementary commission asked for. None reopens the approval.

| Id | Standing |
|---|---|
| [UK-40](#uk-40-scope-of-the-principal-methodology) | Open |
| [UK-41](#uk-41-ocdd-and-the-ways-of-working) | Candidate interpretation |
| [UK-42](#uk-42-which-wording-of-each-principle) | Candidate interpretation |
| [UK-43](#uk-43-the-motto-and-the-guiding-principle) | Candidate interpretation |
| [UK-44](#uk-44-settling-or-revising-the-working-definition) | Open |
| [UK-45](#uk-45-what-ocdd-excludes) | Settled in part (instruments are not mandatory); Open |
| [UK-46](#uk-46-an-incomplete-or-contradictory-contract) | Open |
| [UK-47](#uk-47-terms-meant-in-a-strong-sense) | Open |
| [UK-48](#uk-48-the-arrangement-wayfinder-keeps-reusing) | Open |
| [UK-49](#uk-49-a-record-of-what-coordination-cost) | Open |
| [UK-50](#uk-50-ocdd-and-purpose-before-proxy) | Candidate interpretation |
| [UK-51](#uk-51-a-challenge-from-outside) | Open |

#### UK-40 Scope of the principal methodology

**Standing:** Open.

The decision names Wayfinder; the rationale speaks of "the ecosystem we are
designing". Is OCDD the methodology of the Wayfinder undertaking, of the
ecosystem's own development, or also what the product is meant to enable for
its users? UKR-56.

No recommendation.

#### UK-41 OCDD and the ways of working

**Standing:** Candidate interpretation.

OCDD is approved direction; the [ways of working](../../operations/ways-of-working.md)
were ratified on 5 December. [Methodology](../../context/methodology.md#relation-to-wayfinders-ways-of-working)
reads OCDD as the organising philosophy and the ways of working as
Wayfinder's authoritative local practice, the ratified page holding on any
difference. Is that the intended relation, and should the ways of working
eventually refer to OCDD? UKR-60.

**Recommendation:** confirm the reading. Any change to the ways of working is
a separate act under ADR-0001.

#### UK-42 Which wording of each principle

**Standing:** Candidate interpretation.

The commission's and the debrief's glosses of the seven principles differ,
for example "desired outcomes" and "verifiable outcomes". Methodology quotes
both and prefers neither. Should one be the working statement? Related:
[DA-07](../cartography/questions.md#da-07-what-measurable-means).

**Recommendation:** the commission's, with the debrief's as practical
meaning, which is how the table already reads.

#### UK-43 The motto and the guiding principle

**Standing:** Candidate interpretation.

"Coordinate through contracts. Collaborate through events. Specialise through
configuration." and "Be deliberate about intent. Be explicit about
expectations. Be flexible about execution." now stand side by side.
Methodology reads the first as about the product's architecture and the
second as about conduct. Is that right? UKR-57.

**Recommendation:** confirm the reading; neither replaces the other.

#### UK-44 Settling or revising the working definition

**Standing:** Open.

The commission calls the definition a "current working definition". What
review or experience would lead the Architect to settle it, and what
observation would count as evidence against OCDD as the principal
methodology? [Methodology](../../context/methodology.md#limitations-and-unresolved-questions)
proposes kinds of observation for and against, as a starting list.

No recommendation.

#### UK-45 What OCDD excludes

**Standing:** Settled in part; Open. The reconciliation commission says
specifications, tests, behavioural examples and recipes are not universally
mandatory organising mechanisms (section 3). That excludes one thing:
treating any of them as compulsory for all work. Whether OCDD should state
further exclusions stays open.

A methodology that can employ specification, tests, behaviour and domain
modelling as practices excludes little. Should Wayfinder state what conduct
is contrary to OCDD, so that the term excludes something?

No recommendation.

#### UK-46 An incomplete or contradictory contract

**Standing:** Open.

The primary commission twice arrived cut off, and the work proceeded on what
had been received until the full text was supplied. What should an actor do
with an incomplete or contradictory contract, and does a collaboration contract presume that the receiver can
question or refuse it? Related: UK-12; the missing refusal cases under
[scenario coverage](#what-the-set-lacks).

No recommendation.

#### UK-47 Terms meant in a strong sense

**Standing:** Open.

Are "heterogeneous actors", "shared objectives" and "delegated decision
authority" meant in a strong sense? Wayfinder's own record shows one
Architect, an adviser and agent sessions of one kind; objectives set by one
party and received by the others; and referral far more than delegation.

No recommendation.

#### UK-48 The arrangement Wayfinder keeps reusing

**Standing:** Open.

A commission, parallel specialists, a separate review and corrections by note
has been used in at least three earlier undertakings and again here. No record reflects on
whether it works or under what conditions. Should it be reflected on, and
then codified or dropped, before it is treated as the way things are done?
"Repeated use alone does not establish effectiveness, general applicability
or normative authority."

No recommendation.

#### UK-49 A record of what coordination cost

**Standing:** Open.

No cost of coordination is recorded for any undertaking, so proportion has
been judged and not checked. Is any light record wanted? It would be new
record-keeping, to be weighed against "Do not manufacture administrative work
solely to demonstrate that administrative requirements were satisfied."

No recommendation.

#### UK-50 OCDD and Purpose before proxy

**Standing:** Candidate interpretation.

The engineering directive of 8 December already states, with authority, much
of what OCDD says about practices and their purpose. How do the two relate,
as directive and as methodology? [Decisions and operational history](../../architecture/domain/decisions-and-operational-history.md)
reads them as aligned, not one derived from the other.

No recommendation.

#### UK-51 A challenge from outside

**Standing:** Open.

OCDD has been documented, illustrated and challenged by actors working under
it, commissioned by the authority that approved it. Is a challenge by someone
with no stake in the undertaking wanted?

No recommendation.

### Standing of the sources and material not received

| Id | Standing |
|---|---|
| [UK-52](#uk-52-how-far-the-approval-of-11-december-extends) | Settled, to reconcile |
| [UK-12](#uk-12-material-not-received) | Answered |

The acceptance material and the Switchyard synthesis are both held. Each
came with the standing the Architect gave it, and neither is ratified
further by being recorded:

| Source | Held as | Standing, in the Architect's words |
|---|---|---|
| Acceptance material | [Source record](../../context/untangled-kitty-acceptance-material-2026-12-11.md), verbatim | "The acceptance material constitutes agreed design direction and candidate criteria, not blanket ratification of implementation consequences." |
| Switchyard synthesis | [Research page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md), derived | "Switchyard findings constitute historical investigation evidence, not automatically current implementation facts or approved remedies." |

#### UK-52 How far the approval of 11 December extends

**Standing:** Settled, to reconcile. The reconciliation commission
states the established architectural direction in its section 2. For the
subjects it covers, that answers which statements are "the conceptual
direction", and the pages mark them **Direction, 11 December 2026**
([marks](#marks)). Statements of the first commission or the debrief that it
does not restate keep the mark **Architect's direction (2026-12-11)**, and
inferred consequences remain unapproved (first commission, section 17).

*The question as the first pass asked it.*

The commission, section 4: "The introduction of Undertaking and the
separation between undertaking identity and coordination arrangement are
explicitly approved architectural directions." Nothing else in it is called
"explicitly approved". The debrief, which an adviser wrote and the Architect
supplied as the commission's source, says on its cover: "[the
Architect]-approved conceptual direction; not an implementation
specification or release authorisation."

The commission's section 17, which was not held when this question was first
written, bears on it directly: "Do not treat the attached design as an
unquestionable specification." "The Architect approves the conceptual
direction, not every inferred consequence or potential implementation."

How it bears. It supports reading the conceptual direction as approved more
broadly than the two items section 4 calls "explicitly approved": the
Architect's own text now says what the debrief's cover said. And it excludes
from that approval "every inferred consequence or potential implementation",
which covers the readings marked **Candidate** and **Proposed here** on
these pages, and anything a reader might build from a diagram. The earlier
form of this question set two readings against each other, (a) only what a
commission calls approved and (b) the debrief's conceptual direction as a
whole. Section 17 sits between them, nearer (b), and the question is now
narrower:

- Which statements are "the conceptual direction"? Plainly the principal
  conceptual structure of section 4. Less plainly: the working vocabulary,
  the naming of arrangements B, C and D as Missions (UK-01), the three
  placement roles, the summaries of the desiderata and the semantic
  invariants, and the debrief's statements that the commission does not
  repeat.
- Is a statement of the commission that begins "candidate", such as "The
  candidate architectural direction is to reuse shared event semantics"
  (section 12), within the approval?
- Does approval of the conceptual direction change how a page should mark a
  statement, or only how firmly a reviewer may challenge it? Section 17 asks
  for challenge of the design in the same breath as it states the approval.

The pages' markings stay as they are: **Approved direction** for what a
commission explicitly calls approved, **Architect's direction (2026-12-11)**
for the rest of what the sources state. That claims less than section 17
would allow and nothing that it forbids, and it keeps every statement open
to the challenge on the
[critical review](./untangled-kitty-critical-review.md) page. It is a choice
of marking and not a finding about the extent of the approval. If the
Architect says which statements the approval covers, the marks can follow;
several rows of the
[tensions](#tensions-between-the-commission-and-the-debrief) table, where
the pages followed the commission against the debrief, would then be looked
at again.

No recommendation.

#### UK-12 Material not received

**Standing:** Answered. Both are held.

- **The acceptance material.** The Architect supplied it on 11 December
  2026 as a source recovery. It is recorded verbatim on the
  [acceptance material record](../../context/untangled-kitty-acceptance-material-2026-12-11.md):
  desiderata D-01 to D-27, invariants I-01 to I-08, journeys UJ-01 to UJ-17
  with their 85 acceptance criteria, ten architecture review criteria and
  four diagrams. Its standing: "The acceptance material constitutes agreed
  design direction and candidate criteria, not blanket ratification of
  implementation consequences."
- **The Switchyard findings.** The synthesis is held as research evidence,
  derived and not copied:
  [Operation Switchyard](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md)
  (Core at `7b376ae019`). Its standing: "Switchyard findings constitute
  historical investigation evidence, not automatically current implementation
  facts or approved remedies."
- **Are the debrief's summaries the intended basis?** No. The full material
  is the basis, and the debrief said so itself: "this summary is not a
  replacement for them." Where the two differ, the full material holds
  ([differences](#how-the-debriefs-summaries-differ-from-the-full-material)).

The instruction to "Preserve their full existing acceptance criteria where
available" (first commission, section 15) is now followed by the source
record. The criteria are not copied onto other pages.

*The question as the first pass asked it.*

The Switchyard findings; the full journeys UJ01–UJ17 with their acceptance
criteria; the full statements of D01–D27 and I01–I08. Can they be supplied,
or are the debrief's summaries the intended basis? The commission says
"Preserve their full existing acceptance criteria where available." and "The
debrief contains summaries and is not intended to replace more detailed
existing source material." (section 15); the more detailed material is not
available here. Are the Switchyard findings to be brought into Wayfinder, as
a source record or as research evidence, so that "Incorporate the relevant
Switchyard findings." (section 14) can be followed and what the debrief
relays can be checked? Until then the pages that rest on summaries say so.

An earlier form of this question also asked for the commission after the
first words of section 14. That part is answered: the full text was
supplied on 11 December and is on the
[commission record](../../context/architect-direction-2026-12-11-untangled-kitty.md).

#### How the debrief's summaries differ from the full material

The [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md#11-design-desiderata-and-invariants),
sections 11 to 13, summarised the material the first pass worked from. The
comparison below is with the
[full material](../../context/untangled-kitty-acceptance-material-2026-12-11.md).
No difference contradicts the direction. Several change what a page may say.

| Subject | The debrief's summary | The full material | Consequence |
|---|---|---|---|
| Identifiers | D01, I01, UJ01 | D-01, I-01, UJ-01, and AC-nn.m for criteria | The source's forms are used. `D-nn` now also names Wayfinder's open decisions `D-01` to `D-16`, a different list; this page says "desideratum D-nn". |
| Numbering of single desiderata | Five ranges of names; the first pass inferred the numbers from their order | Each desideratum has its number | The inferred numbering is confirmed. |
| What a desideratum says | Names only | D-01 to D-20 each have an intended benefit. D-21 to D-24 have short forms. D-25 to D-27 are names only, "recorded as short formulations, not expanded requirements". | Desiderata D-25 to D-27 are still names. Nothing is added to them here. |
| Qualifications inside a desideratum | Absent | D-16: storage independence "whilst guarantees available through particular arrangements remain explicit". D-20: variation "without unlimited operator-specific exceptions". D-24: "without unnecessary Mission-level administration", with the refinement to "distinguish orchestration sophistication from administrative overhead". | D-16 keeps arrangement-specific guarantees visible; storage independence does not erase them. D-24 is read under the direction. |
| Names | "autonomy"; "asynchronous work"; "intelligibility"; "independent planning/orchestration/durability" | "Operational autonomy"; "Asynchronous collaboration"; "Operational intelligibility"; "Independent coordination dimensions (planning, orchestration, durability)" | The source's names are used. |
| Emphasis | None | "I would place particular emphasis on D-01 and D-12." | Proportionate coordination and composability lead. |
| Name of the eight | "Eight semantic invariants" | "Candidate operational invariants"; its status calls them "semantic distinctions" | One list under two names. They are candidates. |
| Wording of the invariants | "is not": for example "I01 termination is not fulfilment" | "does not establish" for I-01 to I-04 and I-06; I-05 "does not extinguish outstanding dependencies"; I-07 "does not confer legitimate authority"; I-08 "An operation must not silently reverse independently produced changes." | Five forbid an inference, one says retirement does not end a dependency, and one denies that capability confers authority. Only I-08 is worded as a limit on what an operation does. |
| What the invariants do not imply | "Do not turn each distinction into a compulsory entity, event or state." | "They do not imply that each requires a separate entity, event store, state machine or approval ceremony." | The same guard, wider: no event store and no approval ceremony either. |
| Several facts at once | Absent | "Sometimes several of these facts will legitimately become established through one action." | New to these pages. Bears on [UK-65](#uk-65-acceptance-when-one-actor-performs-accepts-and-incorporates). |
| The journeys | Six rows of phrases for seventeen journeys; the first pass split them by order | Seventeen titled journeys | The split is confirmed. |
| What a journey holds | One phrase each | Actors, intent and four to six criteria each; 85 criteria. UJ-13 to UJ-16 have criteria and little else. Only UJ-01 lists the desiderata it exercises. | The first pass's challenges were of the phrases ([record](#the-journeys-uj01uj17)). The current mapping is on [coordination scenarios](./coordination-scenarios.md). |
| UJ-01 | "Simple individual work without scaffolding" | No dedicated execution environment (AC-01.1); "No decomposition, delegation or incorporation activity is required unless relevant" (AC-01.2). "Scaffolding" is not its word. | The criteria name what must not be forced. |
| UJ-04 | "Concurrent incorporation protects unrelated work" | That is AC-04.4. Also: the need for incorporation is expressed "without prescribing its mechanics" (AC-04.1), and originals stay available "until their preservation obligations are satisfied" (AC-04.5). | The summary carried one criterion of five. |
| UJ-16 | "User-managed placement reconfiguration" | Adds a limit: "Automated relocation and historical storage migration are not required capabilities" (AC-16.5). | A stated non-requirement, absent from the summary. |
| Failure and uncertainty | Not visible in the phrases | UJ-08, UJ-09, UJ-11 and UJ-17 are failure journeys; UJ-05 holds unresolved disagreement. No journey has an actor refusing work or a referral that lapses. | The first pass could not say whether a journey handles failure. Four do. Refusal by an actor and lapse stay uncovered ([governance failure](#governance-failure-and-exceptions)). |
| Non-software scope | "technology-neutral" as a challenge to make | "If our model works only for Git repositories, we have probably modelled the wrong domain." Examples in UJ-03, UJ-05, UJ-06 and UJ-14. | Neutrality is the material's own aim, not only a challenge to it. |
| Review criteria | Ten phrases in one sentence (section 13) | A checklist of ten, labelled "Proposed review aid, not an additional automated compliance gate." | See the next three rows. |
| Second review criterion | "boundaries and lifetimes are independent" | Two separate criteria: "Responsibilities and boundaries are explained independently of implementation components", and "Independent lifetimes and dependency continuity are explicitly addressed." | The summary merged two. The first is about independence from implementation components, which the phrase did not say. |
| Other review wordings | "Git is not the purpose"; "interruption/refusal/recovery are intelligible"; open questions "do not become speculative implementation" | "without referring to Git or existing Core commands"; "Failure, interruption, refusal and recovery have meaningful semantics"; "without speculative implementation or compulsory new subsystems" | The full wordings ask slightly more. The first pass's [review](#review-against-the-debriefs-criteria) was against the phrases and is kept as it was. |
| Number of journeys in the aid | "scenarios avoid irrelevant mandatory machinery" | "All twelve journeys can be expressed without introducing irrelevant mandatory activities." | Read as seventeen, by the source's editorial note. |
| Diagrams | None for this material | Four: relationships, parallel contributions, an incorporation journey, a lifetimes chart | Illustrative. "Not an entity model"; "not a mandatory acceptance sequence". Not redrawn here. |

### Retained open, as the debrief asks

"Formalise known design now while retaining these as open." (debrief,
section 13). The commission, section 18, lists nine areas that "are not yet
sufficiently elaborated to prescribe their final semantics or
implementation", and says: "Document the current understanding and
outstanding questions." "Do not block formalisation of the established
conceptual direction merely because these areas remain open." "Equally, do
not silently resolve consequential architectural questions without
appropriate authority."

Which question carries each of the commission's nine:

| Commission, section 18 | Carried by | Note |
|---|---|---|
| "Dependency satisfaction, substitution and continued availability." | UK-13; [UK-11](#uk-11-standing-of-independent-lifetimes-and-dependency-continuity) and [UK-68](#uk-68-the-form-of-a-guarantee) for continued availability | The debrief has "Dependency meaning and substitution". |
| "Contribution identity, provenance and external references." | UK-17 | The commission adds "provenance". |
| "Fulfilment determination and associated authority." | UK-14 | The same as the debrief's. |
| "Incorporation and reconciliation." | UK-15 | The same. |
| "Resource disposition and recovery." | UK-18 | The debrief has "disposition and recovery". |
| "Semantic collaboration contracts and failure guarantees." | UK-16, widened; [UK-60](#uk-60-governance-failure-paths-and-derogation), [UK-66](#uk-66-refusal-and-work-silently-dropped) and [UK-68](#uk-68-the-form-of-a-guarantee) for failure | The debrief has "semantic commands, queries, responses, events and notifications" and does not name failure guarantees. UK-16 now takes both. Related: [DA-20](../cartography/questions.md#da-20-failure-and-uncertainty-in-the-interactions). |
| "Required durability of coordination information." | UK-20 | The debrief has "minimum durable information under applicable governance". |
| "Guarantees associated with current-state queries and historical reconstruction." | UK-19 | The debrief has "current-state and history guarantees". |
| "The precise boundary between coordination and neighbouring execution responsibilities." | [UK-56](#uk-56-the-boundary-between-coordination-and-execution), new; [UK-63](#uk-63-concurrent-attempts-and-who-holds-work-between-attempts) for the time between attempts | Not among the debrief's eight. [UK-30](#uk-30-where-execution-attempt-sits) asks it for one concept only. |

The table below keeps the debrief's eight headings, under which these
questions were first written. Each is listed with the existing question it
coincides with and with what the sibling pages added. None is answered here.

| Id | Debrief's outstanding question | Same as, or related to | What the 11 December sources add | Added by the sibling pages |
|---|---|---|---|---|
| UK-13 | Dependency meaning and substitution | The synthesis's question on what "dependency" means; "dependency satisfaction" inside D-06. Related: UK-11. | Six meanings to distinguish; no ontology. Who may permit a substitution is unstated. | Nothing further; [work packages and execution](../../architecture/domain/work-packages-and-execution.md#dependencies) lists the six as meanings, not types. |
| UK-14 | Fulfilment determination and authority | **The same question as** [DA-10](../cartography/questions.md#da-10-who-assesses-fulfilment). | Fulfilment now clearly belongs to the Undertaking, not to an arrangement (UKR-18). | The other five endings have no stated authority either (UK-31). |
| UK-15 | Incorporation and reconciliation | The synthesis's question whether integration is an interaction between domains at all; the glossary's Consolidation entry. | Acceptance, incorporation and retirement permission are distinct; unrelated work is protected during incorporation. | Are "integration" and "incorporation" one concern or two? Whose act is incorporation, and on whose authority? (Not stated by the sources. UKR-27, the glossary and [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md) all leave it open.) Sharpened by the critical review (*guarantees*): in a destination shared by several Undertakings, whose records are whose, what may incorporation by one touch, and who may write a shared record while an incorporation runs? Related: [UK-65](#uk-65-acceptance-when-one-actor-performs-accepts-and-incorporates), [UK-67](#uk-67-a-domain-for-events-history-and-incorporation). |
| UK-16 | Semantic commands, queries, responses, events and notifications; in the commission's words, "Semantic collaboration contracts and failure guarantees" | The elaboration the Architect reserved on 7 December ([response](../../context/architect-response-2026-12-07-cartography-and-independent-lives.md), section 7); [DA-14](../cartography/questions.md#da-14-requests-for-information); [D-08](../../plans/open-decisions.md#left-to-solution-design). | Shared event semantics "wherever their meanings coincide"; no new catalogue now (UKR-32). | The risk that, to emit shared events, light work must be dressed as something it is not. What each party may rely on when an exchange fails, is refused or goes unanswered is stated for no exchange. The commission's section 16 says: "Where semantics remain unresolved, explicitly identify the open question rather than inventing a contract."; the candidate exchanges and their open points are on [capability and collaboration views](./capability-and-collaboration-views.md). Sharpened by the collaboration view: does the lightest direct invocation have to report facts about its attempt and its progression at all? Related: [UK-62](#uk-62-who-consults-charter-and-the-organisational-domain-and-who-tells-events). |
| UK-17 | Contribution identity and external references | The glossary's exploratory Contribution; D-09. | Identity and provenance independent of environment. "External references" is explained in neither source. | Nothing further. |
| UK-18 | Disposition and recovery | The synthesis's question whether a recovery statement is a guarantee someone answers for; D-08 (recovery); the response to [DA-20](../cartography/questions.md#da-20-failure-and-uncertainty-in-the-interactions). | "Preserve existing supported upgrade, integrity and recovery guarantees until an explicit authorised policy decision changes them." (commission, section 14). The debrief: "Existing supported upgrade and recovery guarantees remain binding until explicitly changed." | Which guarantees are meant? None is named in either source or recorded in Wayfinder. Who may take the "explicit authorised policy decision" is not said. Sharpened by the critical review (*guarantees*): is a named recovery a guarantee someone answers for, and to whom ([UK-68](#uk-68-the-form-of-a-guarantee))? |
| UK-19 | Current-state and history guarantees | INV-03, D-09, D-10. Related: UK-10. | The two "Do not assume" sentences of section 12. | A starting list of what to establish, on [decisions and operational history](../../architecture/domain/guarantees.md#the-four-guarantees). |
| UK-20 | Minimum durable information under applicable governance | New. Nearest: [DA-27](../cartography/questions.md#da-27-waiving-obligations-and-recording-deviations) on recording deviations. | The retrospective categories of section 11, which are "semantic information categories, not mandatory fields or documents". | Is there a floor below which no work may go, and who sets it? What is to be done where capture "through ordinary execution" is not practicable? Related: UK-34, UK-35. Sharpened by the critical review (*governance*, *practice*): is an obligation to keep a record itself a constraint conveyed with the work, and is it acceptable that no account is possible where nothing was kept ([UK-60](#uk-60-governance-failure-paths-and-derogation), point 4)? *Governance* rejects the sentence "A category that is empty is not a gap." for the purpose of a later account. |

## What comes next

**Direction, 11 December 2026** (baseline instruction,
[section 5](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#5-independent-progress)):
"The landed reference will support a separately commissioned, bounded Hidden
Treasure assessment. That assessment may proceed with explicitly qualified
assumptions and conditional findings where the intended architecture remains
open." "Its purpose is to inform architectural and evolutionary decisions,
including identifying omissions or weaknesses in the reference itself." "It
is not an implementation commission." "A separate assessment brief will
follow." And of other work: "Existing Legacy remediation, Decalcification
and investigation activities should continue within their established
authority. They need not wait for completion of the Wayfinder design
conversations."

The rest of this section is the first commission's account of the same next
step. The baseline instruction carries it forward and changes one thing:
the open questions need not be resolved before the assessment
([readiness](#readiness-for-a-capability-assessment)).

**Architect's direction (2026-12-11)**, commission section 19: "A subsequent
undertaking will assess the existing Spec Kitty ecosystem against the
architectural reference produced through this commission." "Its provisional
name is **Operation Hidden Treasure**." "**Do not commence Operation Hidden
Treasure as part of this commission.**" "The current undertaking establishes
the architectural reference required for that investigation."

Two pictures show the order. The commission's first supplied diagram is on
the
[commission record](../../context/architect-direction-2026-12-11-untangled-kitty.md#diagrams-supplied-with-the-full-text)
and is not redrawn here. It has five boxes in one line: "Untangled Kitty:
Formalise emerging architectural design", "Productivity Stack: Reconcile ·
Challenge · Document", "Architectural review: Resolve consequential design
questions", "Hidden Treasure: Assess existing capabilities against design",
"Evolutionary roadmap: Evidence-informed architectural changes". Its
caption: "Hidden Treasure begins after review of the architectural
reference, not merely after documentation has been generated."

The debrief's Figure 14, redrawn:

```mermaid
flowchart TD
    UK["Untangled Kitty: formalise and challenge design"] --> REF["Reviewed Wayfinder reference"]
    REF --> HT["Hidden Treasure: bounded capability assessment"]
    HT -- "counterevidence / refinements" --> REF
    HT --> SL["Evidence-informed evolutionary slices"]
```

Figure 14 of the debrief, redrawn as on the
[transcription](../../context/design-debrief-2026-12-11-untangled-kitty.md#14-evolutionary-assessment-comes-next).
Its caption: "Sequential authorisation, iterative learning." The PDF is
ambiguous at one point: between the second and third boxes it shows
arrowheads in both directions on what may be one line or two, and whether the
return line is dashed could not be determined. It is drawn here, as there, as
a downward edge and a solid, labelled return edge. The boxes are undertakings and their results, not
stages of one lifecycle, and the second is not authorised by the first.

How the two pictures agree and differ:

| | The commission's diagram | The debrief's Figure 14 |
|---|---|---|
| Order | Untangled Kitty, then the documentation work, then architectural review, then Hidden Treasure, then a roadmap. | Untangled Kitty, then a reviewed reference, then Hidden Treasure, then evolutionary slices. The same order. |
| The review | A box of its own: "Architectural review: Resolve consequential design questions". | Inside a box: "Reviewed Wayfinder reference". |
| Return path | None drawn. | "counterevidence / refinements" from Hidden Treasure back to the reference. |
| Where this undertaking stands | Past the second box. The Architect has authorised landing the reference as a baseline, and the review of the open topics continues independently of it (baseline instruction, sections 3 and 4). | At the second box, as a baseline of draft pages. No page is approved by the landing. |

They do not conflict. The commission's diagram makes one thing explicit
that Figure 14 leaves inside a label: the Architect's review, which resolves
"consequential design questions", stands between these pages and Hidden
Treasure. The [questions](#questions-for-the-architect) on this page are the
material for that review. The baseline instruction qualifies the order: the
review continues alongside, and a question still open makes a finding
conditional and does not hold the assessment back. Figure 14 makes one thing explicit that the
commission's diagram does not draw and its text states: Hidden Treasure may
send findings back, since it is to look for "Deficiencies or omissions in
the emerging architectural design itself."

- **Hidden Treasure is not begun here.** It is to be commissioned separately, by its own brief (baseline instruction, section 5). The first commission and the debrief said the same of their own scope: "**Do not commence Operation Hidden Treasure as part of this commission.**" (commission, section 19). "Hidden Treasure is deliberately not commissioned by this debrief." The supplement lists "Commencement of Operation Hidden Treasure" among the things it does not authorise. Nothing on these pages begins it.
- **No new excavation.** "Existing repository knowledge and prior research may inform the formalisation, but do not undertake a new broad implementation excavation or allow the current implementation to dictate the problem-domain model." (commission, section 19). The pages cite earlier research as evidence and examine no repository.
- **The hypothesis.** "The hypothesis to be investigated is that a substantial proportion of the original conceptual thinking and required mechanics already exists, but that insufficiently formalised boundaries, overlapping responsibilities and local optimisation have obscured or degraded their composition." "That investigation will seek both corroborating and contradictory evidence." (commission, section 19). It is not tested here (section 2: "Do not attempt to establish its truth as part of this commission.").
- **What it would do, when commissioned.** The debrief: "Once the design is captured and reviewed, assess pinned Core, Charter, Events and related repositories against it. Reuse Independent Lives, Crime Scene, Excavation and Switchyard evidence; avoid duplicating active Legacy work."
- **What it would look for.** The debrief: "Seek corroboration and counterexamples, genuine missing capabilities and design omissions. Distinguish missing interface from missing capability, semantic duplication from implementation similarity, existing mechanism from qualified guarantee."
- **Its limits.** The debrief: "No reuse quota, deletion target, rewrite presumption, release interference or new broad forensic programme."
- **Convergence.** "It may ultimately establish opportunities for convergence between Legacy remediation and the intended successor architecture." "Convergence is a possibility, not a predetermined objective or implementation constraint." (commission, section 19). The debrief: "Legacy and successor may converge, but convergence is an evidence-informed possibility, not a mandate." More on [methodology](../../context/methodology.md#potential-evolutionary-convergence).
- **Readiness.** The commission asks the executive debrief to say "Whether the resulting reference is sufficiently coherent to commission Operation Hidden Treasure." and "Any qualifications to that readiness assessment." (section 21). The Architect has since answered it: the landed reference will support the assessment, with qualified assumptions where the architecture is open. The qualifications are under [readiness for a capability assessment](#readiness-for-a-capability-assessment).

### Eight things Hidden Treasure is to distinguish

**Architect's direction (2026-12-11)**, commission section 19: "It will
distinguish:"

| The commission's eight (verbatim) | Nearest of the debrief's three discriminations |
|---|---|
| "Existing useful capabilities." | "existing mechanism from qualified guarantee" |
| "Missing or inadequate collaboration interfaces." | "missing interface from missing capability" |
| "Misplaced responsibilities." | None |
| "Duplicated semantics." | "semantic duplication from implementation similarity" |
| "Inappropriate coupling." | None |
| "Missing operational guarantees." | "existing mechanism from qualified guarantee" |
| "Genuine capability gaps." | "missing interface from missing capability"; "genuine missing capabilities" |
| "Deficiencies or omissions in the emerging architectural design itself." | "design omissions" |

The pairing in the second column is a reading, **Proposed here**. The eight
are kinds of finding for a later undertaking. They are not a classification
scheme adopted now, and none is applied to anything on these pages. The
last of the eight means the reference written here is itself under
assessment then: a finding against these pages is an expected result, not a
failure of the assessment.

### The classification vocabulary

The debrief: "Classify alternatives retain, adapt, compose, extract, replace,
introduce or retire." The commission's section 19 does not use the seven
words. These are the
[seven alternatives](../../handbook/evolutionary-assessment.md#seven-alternatives)
of the direction of 8 December, in the same order.

| | Evolutionary assessment (8 December) | 11 December | Agreement |
|---|---|---|---|
| The seven words | Retain, adapt, compose, extract, replace, introduce, retire | The same | Agree. The handbook's meanings for each word are **proposed** there and are not confirmed by the new sources. |
| Presumption | "Neither preservation nor replacement is presumed" | "No reuse quota, deletion target, rewrite presumption" | Agree. |
| What is preserved | "Historical expenditure is sunk; reusable knowledge and capabilities have prospective value" | "Preserve knowledge and guarantees, not code volume." "The amount of code previously produced is not, in itself, a reason to preserve that code." | Agree. |
| The alignment hypothesis | 7 December: "Treat this as a hypothesis to test, not an adequacy conclusion." | "This remains a hypothesis." | Agree. The 11 December wording is more hopeful in tone ("much original conceptual thinking and many mechanics are already useful"), which is where the handbook's caution about confirmation bias applies. |
| Unit of assessment | Each capability, "at each relevant architectural boundary", against six criteria | Whether existing capabilities "can satisfy those responsibilities" of the formalised reference | Compatible. The reference these pages give is what the handbook's "contract" would be assessed against. |
| Three discriminations | Not stated | Missing interface or missing capability; semantic duplication or implementation similarity; existing mechanism or qualified guarantee (debrief). The commission's section 19 lists [eight things to distinguish](#eight-things-hidden-treasure-is-to-distinguish). | An addition, not a difference. **Proposed here:** add them to the handbook page when Hidden Treasure is commissioned, not before. |

## Readiness for a capability assessment

**Direction, 11 December 2026** (baseline instruction, sections
[4](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#4-outstanding-architectural-decisions) and
[5](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#5-independent-progress)). The first commission asked this section
to say "Whether the resulting reference is sufficiently coherent to
commission Operation Hidden Treasure." (section 21). The Architect has now
answered:

- "The landed reference will support a separately commissioned, bounded
  Hidden Treasure assessment."
- "That assessment may proceed with explicitly qualified assumptions and
  conditional findings where the intended architecture remains open."
- "Its purpose is to inform architectural and evolutionary decisions,
  including identifying omissions or weaknesses in the reference itself."
- "It is not an implementation commission." "A separate assessment brief
  will follow."
- "Do not treat every unresolved question as a blocker to capability
  assessment."

So no question open on this page blocks the assessment. An open question
makes some findings conditional. Which findings, and what assumption to state
with each, is in the table of
[findings that depend on an unresolved interpretation](#findings-that-depend-on-an-unresolved-interpretation).
This section gives what an assessment can rely on, what it can use and the
limitations to state. It commissions nothing and sets no condition on the
brief.

**Other work does not wait.** "Existing Legacy remediation, Decalcification
and investigation activities should continue within their established
authority. They need not wait for completion of the Wayfinder design
conversations." (section 5). Nothing on these pages is a precondition for
them.

**What an assessment can rely on without an assumption.** The decision and
the direction state these:

- an Undertaking as the pursuit of an objective within an established scope,
  identifiable and referenceable, and distinct from the arrangement that
  coordinates it;
- coordination described by characteristics that vary independently, not
  by a classification into kinds;
- intended work as distinct from an attempt at it;
- completion, acceptance, incorporation, persistence, publication and
  retirement as distinct, none implying another;
- a finding, a decision and the authority to take it as three things, with
  technical permission and mechanical enforcement apart from all of them;
- event distribution, durable history, current state, reconstruction and
  the assessment of historical evidence against current circumstances as
  distinct, none assumed to give another;
- placement as roles that may coincide or be distributed, independent of
  topology and storage.

An assessment can ask of an existing capability whether it keeps each of
these apart, and can walk the journeys as probes. Keeping two facts apart
does not call for two mechanisms. "Semantic independence does not
necessarily require mechanical separation. Several independently meaningful
facts may legitimately be established through one operation." (baseline
instruction, section 2; [modelling restraint](../../handbook/design-from-the-problem.md#modelling-restraint)). A capability that
establishes several facts in one operation is not at fault for that alone.
It is at fault where one fact is inferred from another that does not imply
it.

**What an assessment can use.** The
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md)
is held, as agreed design direction and candidate criteria. Each part has a
use, and a use it does not have.

| Part | Use in an assessment | Not |
|---|---|---|
| Desiderata D-01 to D-27 | Qualities for evaluating a capability or an alternative realisation: does it keep simple work simple (D-01), can its abilities be combined when needed (D-12), and so on. | Requirements, or a feature inventory. Desiderata D-25 to D-27 are names only. |
| Journeys UJ-01 to UJ-17 and their criteria | Probes. Walk a journey against what exists and report what a capability allows, prevents or forces. | A test suite, or a list every capability must pass. A criterion names no one who owes it. |
| Invariants I-01 to I-08 | Distinctions. Ask whether a capability keeps each pair of facts apart, or infers one from the other. | Complete contracts, or a demand for a separate entity, record or approval for each. Several facts may be established by one action. |
| The ten review criteria | An aid for reviewing the reference itself. Its third criterion is read as all seventeen journeys. | "an additional automated compliance gate". |
| [Operation Switchyard](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md) | Historical investigation evidence, with findings pinned to Core at `7b376ae019`. Not automatically current implementation facts or approved remedies. | Current implementation fact, or approved remedy. |

A criterion not met would be a finding to weigh, about the capability or
about the criterion.

**The reference is itself under assessment.** The assessment is meant to
find "omissions or weaknesses in the reference itself", and the first
commission lists "Deficiencies or omissions in the emerging architectural
design itself." among its kinds of finding. A finding against these pages is
an expected result. It is not a failure of the assessment, and it is not a
reason to defer one.

**Limitations to state with the findings.** **Proposed here**, as a reading
by a participant in the undertaking, with the limits stated in the
[record](#limits-of-this-reconciliation). None is a precondition.

1. Some findings are conditional on an open topic ([the table](#findings-that-depend-on-an-unresolved-interpretation)). The assessment states the assumption it used. It does not choose a reading silently.
2. No guarantee on these pages names who owes it (UK-68), and no acceptance criterion does either. The criteria say what a journey expects. An assessment can report what a capability allows or prevents. A verdict that a guarantee was met or failed names the obligor it assumes.
3. The acceptance material is candidate criteria. How an assessment is to treat a criterion that is not met is for its brief to say. The Switchyard findings describe Core at a pinned revision on 10 December; they are historical investigation evidence, not the criteria an assessment would apply and not current fact.
4. The existing interactions were not re-read against the design, and the collaboration view names open points and writes no contract ([limits](#limits-of-this-reconciliation)).
5. The design pages follow the direction and the decision of 11 December. They have not adopted reviewer proposals; the challenges stand as questions.
6. The critical review was by four agent sessions started by one coordinating session, with the limits that page states. No person took part, and a challenge from outside has not happened ([UK-51](#uk-51-a-challenge-from-outside)).

**What the reviewers asked to have stated first**, from the
[critical review](./untangled-kitty-critical-review.md#readiness-for-a-capability-assessment),
written before the baseline instruction. No reviewer said the assessment
should not be commissioned. Their demands are kept as they made them. The
Architect has since decided the identity of an Undertaking and has said that
the rest need not be settled first. Each remaining demand is therefore a
source of conditional findings, not a precondition.

| Lens | To be stated precisely before an assessment | Carried by |
|---|---|---|
| *Guarantees* | Thirteen guarantees, each with who owes it, to whom, when it is discharged and what happens when it cannot be met. Which of precedence, sufficiency and gap detection INV-03 means. The standing of I-05 and of continued availability, since a criterion in the reference will be tested against the existing implementation. | [UK-68](#uk-68-the-form-of-a-guarantee), UK-10, UK-11, UK-38, [UK-63](#uk-63-concurrent-attempts-and-who-holds-work-between-attempts) |
| *Governance* | What a governance failure looks like, with the failure paths marked consequential and four negative scenarios added as candidates: refusal, unanswered referral, delegation beyond authority, a record that was too thin. | [UK-60](#uk-60-governance-failure-paths-and-derogation), [UK-66](#uk-66-refusal-and-work-silently-dropped), UK-36, [UK-57](#uk-57-who-answers-for-an-undertaking) |
| *Domain* | An edge for "Mission coordination". An identity criterion for Undertaking. A decision on the name Governed Operation, since the existing tool's "Op" will be matched to it by sound. | UK-01, UK-53, UK-02, [UK-70](#uk-70-homonyms-and-the-compounds-of-mission) |
| *Practice* | The identity of an Undertaking, given so far only by negation. A boundary between Mission and Governed Operation that can be located, in the one place where a matter of degree decides which obligations attach. | UK-53, UK-01, UK-02 |

The *domain* and *practice* demands for the identity of an Undertaking are
answered by the decision of 11 December
([UK-53](#uk-53-identity-of-an-undertaking)): it is stated positively, and
without the formal criterion *domain* asked to have tested. Their demands on
Mission and Governed Operation were made before the direction of 11 December
said that the names are not a partition. What survives of them is the
question whether any obligation attaches to a name
([arrangement semantics](#arrangement-semantics-mission-and-governed-operation)).
The four negative scenarios *governance* asked for are not added: the
baseline instruction says not to "expand the scenario catalogue merely to
achieve complete coverage" (section 3). The request stands with
[UK-60](#uk-60-governance-failure-paths-and-derogation).

Two reviewers also asked for the acceptance material itself. *Guarantees*
wanted the Switchyard findings and the full invariants supplied. Both are
held ([UK-12](#uk-12-material-not-received)). *Governance* wanted the full
invariants and UJ-10 to UJ-12, "if they cover silence, lapse and conflict".
They are held; they cover a pending referral and exceptions, and not lapse
or conflict ([governance failure](#governance-failure-and-exceptions)).

*How this changed.* Until the baseline instruction this section gave
qualifications without a verdict, said that Hidden Treasure "stays held",
and left to the Architect whether the latitude of the first commission's
section 18, not to "block formalisation of the established conceptual
direction merely because these areas remain open", extended to commissioning
an assessment. The Architect has said that it does.

## Open questions

All open questions of this page are the decision topics of the
[architectural worklist](#architectural-worklist). What the first pass left
undone is under [limits of this reconciliation](#limits-of-this-reconciliation).

## Record of the first pass

The first reconciliation pass of 11 December 2026 worked from the
[first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md)
and the [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md),
before the reconciliation commission was given. Its method was to keep
earlier wordings in place and add dated notes beside them, and to mark as
approved only what a commission explicitly called approved. The
reconciliation commission replaced the first with coherent current
descriptions (sections 1, 6 and 9) and stated the established direction,
which answers most of the second
([UK-52](#uk-52-how-far-the-approval-of-11-december-extends)).

What follows is kept as the record of that pass: its limits, what was
received, the commission section by section, the discrepancy register,
scenario coverage, its own review, and how the question register was built.
It is evidence of how the understanding developed, kept so that nothing
decided or disputed is lost. Where it differs from the
[current understanding](#current-understanding), the current understanding
holds.

The record says in several places that the Switchyard findings and the full
journeys, desiderata and invariants were not in Wayfinder. That was so when
it was written, and it is left as written. Both have since been supplied
([UK-12](#uk-12-material-not-received)).

### Limits of this reconciliation

*As the first pass recorded them.* The fourth item, on how far approval
extends, is overtaken by the direction of 11 December
([UK-52](#uk-52-how-far-the-approval-of-11-december-extends)). The fifth,
on missing material, is answered
([UK-12](#uk-12-material-not-received)). The others stand as limits of that
pass.

What this undertaking did not do, or did only in part. Each is declared here
so that it is not found later in a table cell.

- **The existing interactions were not re-read.** The commission's section 3 lists "Semantic collaboration contracts and system interaction descriptions" among the material to reconcile. The eight interactions on [interaction semantics](../cartography/interaction-semantics.md) were not re-read against the design of 11 December, and no contract is written for any new exchange. What exists is a proposed reading of some catalogue rows (UKR-32, UKR-33) and lists of guarantees to establish. This part of the commission is unfinished on this page ([review](#review-against-the-debriefs-criteria), eighth criterion). The collaboration view that the commission's section 16 asks for is on [capability and collaboration views](./capability-and-collaboration-views.md), written after this limit was first recorded.
- **Refusal is thin.** The debrief's criterion names "interruption/refusal/recovery". No page says what follows when an actor refuses work, a referral or an incorporation: [work packages and execution](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows) sets out what earlier pages hold and proposes no semantics. The scenario set summarised on this page has no refusal case ([what the set lacks](#what-the-set-lacks)). Refusal now has a question of its own ([UK-66](#uk-66-refusal-and-work-silently-dropped)). The commission's section 15 asks for "representative unsuccessful, interrupted and uncertain outcomes"; those are elaborated on [coordination scenarios](./coordination-scenarios.md).
- **The architectural approach and the cartography were reconciled only in part.** The handbook's distinctions and views were compared with the debrief's instruction to keep five kinds of thing apart (UKR-63). The earlier domain map and its companion pages were not compared row by row, and no page says which domain holds Undertaking ([UK-53](#uk-53-identity-of-an-undertaking)).
- **How far approval extends is read narrowly, as a choice.** The debrief's cover calls its conceptual direction approved; the commission singles out two items as "explicitly approved" (section 4) and says "The Architect approves the conceptual direction, not every inferred consequence or potential implementation." (section 17). The pages keep the mark **Approved direction** to what a commission explicitly calls approved, because they cannot say statement by statement where conceptual direction ends and inferred consequence begins ([tensions](#tensions-between-the-commission-and-the-debrief); [UK-52](#uk-52-how-far-the-approval-of-11-december-extends)).
- **Material is missing.** The Switchyard findings, and the full statements of the journeys, the desiderata and the semantic invariants, are not in Wayfinder. The commission is held in full; it arrived cut off at section 14, twice, before it arrived whole, and sections 14 to 21 were taken up after the pages were first written ([what was received](#what-was-received-and-what-was-not); [UK-12](#uk-12-material-not-received)).
- **Not every proposed reconciliation was applied, and none was agreed first.** The register's last column says which edits were made on this branch.
- **The register's reach.** It covers the pages named in the commission's section 3 that exist here. It reads the Independent Lives synthesis only, not its seven underlying reports. Rows `UKR-36` to `UKR-62` rest on the sibling writers' reports, each checked against the page cited; pages no writer reported on were not searched again.
- **The review on this page is not independent.** The last column of the [review table](#review-against-the-debriefs-criteria) is a reading of the finished pages by the owner of this page. Nothing was run or rendered. The challenge by specialised reviewers that the commission's section 17 asks for is on [critical review](./untangled-kitty-critical-review.md). Its proposed questions are merged into the [questions](#questions-for-the-architect) on this page, and where a reviewer rejects a recommendation made here the entry says so; no recommendation was changed or withdrawn in response.
- **No existing repository or code was assessed**, and the hypothesis that the original architecture was sound was not tested. Both are outside the commission.

### What the undertaking is

The Architect's
[commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#1-objective)
asks Wayfinder to "incorporate the emerging architectural design concerning
operational coordination, contextual governance, work execution,
accountability and their relationships to neighbouring problem domains", and
to reconcile it with what is already here. Its source is the
[design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
of the same day. The debrief's executive finding: "The missing abstraction is
Undertaking: committed pursuit of an objective, independent of the
arrangement used to coordinate it."

What it is not:

| Not this | In the sources' words |
|---|---|
| Implementation | "This is a documentation and architectural design undertaking. It is not an implementation commission." (commission, section 1) |
| An assessment of existing repositories | "**Do not commence Operation Hidden Treasure as part of this commission.**" and "do not undertake a new broad implementation excavation or allow the current implementation to dictate the problem-domain model" (commission, section 19). "Hidden Treasure is deliberately not commissioned by this debrief." (debrief, section 14). No existing repository or code is assessed on these pages. |
| A test of whether the original architecture was sound | "It is possible that much of the original architectural thinking was sound, but that its implementation progressively obscured the intended boundaries" and then: "This remains a hypothesis." "Do not attempt to establish its truth as part of this commission." (commission, section 2) |
| A reuse mandate | "This is a hypothesis, not a reuse mandate." (debrief, executive finding) |
| A new set of components | "The introduction of a concept does not automatically require the introduction of a corresponding software component or persistent entity." (commission, section 4). "Do not infer a service from a box in a diagram." (debrief, section 13) |

### What was received and what was not

The history, stated once. The commission first reached the session as
pasted text cut off in the first sentence of section 14, at "Incorporate
the relevant Switchyard findi". A second pasting, later the same day, was
cut off at the same place and came with the guiding principle. The pages of
the undertaking were first written from sections 1 to 13 and the debrief.
The Architect then supplied the full text as a file, with two diagrams
"added for convenience". Sections 14 to 21 were taken up afterwards: the
existing pages were corrected against them and three pages were added
([reading map](#reading-map)). The
[commission record](../../context/architect-direction-2026-12-11-untangled-kitty.md)
holds the full text and says the same under "How it was received".

| Material | State | Consequence |
|---|---|---|
| The commission | Written by the Architect. Held in full: sections 1 to 21, the guiding principle and two diagrams. Sections 14 to 21 arrived after the pages were first written. | Every section is taken up somewhere ([the commission, section by section](#the-commission-section-by-section)). [Placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md) was rebased on section 14, which is the Architect's own text on that topic. |
| The design debrief | Written by an adviser, "Synthesised from the 11 December [Architect]–[adviser] design discussion and earlier Untangled Kitty design context", and supplied by the Architect as the commission's source. Received whole, fifteen pages. Its cover: "[the Architect]-approved conceptual direction; not an implementation specification or release authorisation." | Transcribed as a [source record](../../context/design-debrief-2026-12-11-untangled-kitty.md). Its statements are marked **Architect's direction (2026-12-11)** on the strength of the cover sentence and of the commission's section 3; they are not marked **Approved direction** ([UK-52](#uk-52-how-far-the-approval-of-11-december-extends)). The commission's section 15: "The debrief contains summaries and is not intended to replace more detailed existing source material." |
| Operation Switchyard findings | Not in Wayfinder. A search of the repository for "Switchyard" finds only the two commissions of 11 December and the pages written from them. The commission's section 14 says "Incorporate the relevant Switchyard findings." and does not state them. | What section 14 itself states is used as the Architect's direction. What only the debrief's section 10 attributes to Switchyard is used marked as relayed. The commission's own qualifier in section 3 is "where available". |
| User journeys UJ01–UJ17 | Not in Wayfinder. A search for `UJ` followed by two digits finds nothing outside this undertaking's records. Outside research probe files, "user journey" occurs twice, both about the Charter service's own journeys. | The debrief gives six rows of summaries. They are [reproduced below](#scenario-coverage) and nothing is reconstructed. |
| Design desiderata D01–D27 and invariants I01–I08 | Not in Wayfinder. A search for `D01` to `D27` and `I01` to `I08` finds only unrelated identifiers in research pages (decision numbers of other records). The open decisions here are `D-01` to `D-16`, a different list. | The debrief's summaries are on [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md). |

The commission's section 15 says: "Reconcile the 27 design desiderata, eight
semantic invariants and seventeen existing user journeys referenced in the
debrief with the current Wayfinder documentation." "Preserve their full
existing acceptance criteria where available." The debrief says "Preserve
full existing journey acceptance criteria in Wayfinder; this summary is not
a replacement for them." The criteria are not available here: the journeys,
desiderata and invariants were never committed to this repository. What was
reconciled is the summaries. The instruction to preserve the full criteria
cannot yet be followed, and the commission's own "where available" allows
for that ([UK-12](#uk-12-material-not-received)). The commission asks the
executive debrief to say "Which source materials were unavailable"
(section 21); this table is that list.

The reconciliation commission of 11 December (section 4) asks for a
supplied Switchyard synthesis to be incorporated, and (section 5) for the
full journeys, desiderata and invariants to be recovered when available. At
this revision none of them is in Wayfinder
([UK-12](#uk-12-material-not-received)).

### The commission, section by section

So that coverage can be checked. One line per section; "this page" means
the section named.

| Section | Title | Taken up on |
|---|---|---|
| 1 | Objective | This page, [what the undertaking is](#what-the-undertaking-is). |
| 2 | Architectural intent | This page, the same section (the hypothesis that is not tested); [what comes next](#what-comes-next). |
| 3 | Required reconciliation | This page: the [register](#discrepancy-register), [tensions](#tensions-between-the-commission-and-the-debrief) and [limits](#limits-of-this-reconciliation); the [glossary](../../context/glossary.md). |
| 4 | Principal conceptual structure | [Undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md); [Work Packages and execution](../../architecture/domain/work-packages-and-execution.md) for Work Package, Task, Execution Attempt and Results. |
| 5 | Contextual governance | [Contextual governance](../../architecture/domain/contextual-governance.md). |
| 6 | Operational coordination and coordination arrangements | [Undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md). |
| 7 | Reusable coordination knowledge | [Undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md), the learning loop. |
| 8 | Shared Work Package semantics | [Work Packages and execution](../../architecture/domain/work-packages-and-execution.md). |
| 9 | Execution attempts and progression | [Work Packages and execution](../../architecture/domain/work-packages-and-execution.md). |
| 10 | Dispatcher and specialist execution | [Work Packages and execution](../../architecture/domain/work-packages-and-execution.md). |
| 11 | Proportionate traceability | [Decisions and operational history](../../architecture/domain/decisions-and-operational-history.md). |
| 12 | Decisions and operational history | [Decisions and operational history](../../architecture/domain/decisions-and-operational-history.md). |
| 13 | Dependencies, contributions and execution arrangements | [Work Packages and execution](../../architecture/domain/work-packages-and-execution.md); [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md) for independent lifetimes. |
| 14 | Placement, incorporation and independent lifetimes | [Placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md). The Switchyard findings it says to incorporate are not held ([UK-12](#uk-12-material-not-received)). |
| 15 | Design desiderata, invariants and scenarios | Desiderata and invariants: [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md), summaries only. The seventeen journeys: this page, [scenario coverage](#scenario-coverage), summaries only. The nine emerging scenarios: [coordination scenarios](./coordination-scenarios.md). |
| 16 | Architectural views and documentation deliverables | Conceptual structure: [undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md), with the revised operational context diagram. Capability view and collaboration view: [capability and collaboration views](./capability-and-collaboration-views.md). Behavioural view: [coordination scenarios](./coordination-scenarios.md). Learning view: the learning loop on [undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md). Terminology: the [glossary](../../context/glossary.md). |
| 17 | Critical challenge and independent review | [Critical review](./untangled-kitty-critical-review.md); the review table and [UK-52](#uk-52-how-far-the-approval-of-11-december-extends) on this page. |
| 18 | Outstanding design questions | This page, [retained open](#retained-open-as-the-debrief-asks), with [UK-11](#uk-11-standing-of-independent-lifetimes-and-dependency-continuity) and [UK-56](#uk-56-the-boundary-between-coordination-and-execution). |
| 19 | Relationship to Operation Hidden Treasure | This page, [what comes next](#what-comes-next); [methodology](../../context/methodology.md) for the initiatives and convergence. |
| 20 | Scope and authority | This page, [scope and authority](#scope-and-authority). |
| 21 | Expected outcome | The set as a whole. Its fifth item, to distinguish "approved direction from candidate refinements and open questions", is the [marks](#marks). Its seventh, "consequential decisions requiring Architect attention", is the [questions](#questions-for-the-architect). The executive debrief it asks for is given with the pull request and is not a page. |
| | Guiding principle | Quoted at the head of this page. |
| | The two diagrams | Kept on the [commission record](../../context/architect-direction-2026-12-11-untangled-kitty.md#diagrams-supplied-with-the-full-text) and not redrawn. The first is discussed under [what comes next](#what-comes-next); the second, "Objective-driven collaboration", is kept there only; it pictures the subject of the supplementary commission, which is set out on [methodology](../../context/methodology.md), and that page does not yet refer to it. |

#### Scope and authority

**Architect's direction (2026-12-11)**, commission section 20: "This
commission authorises architectural documentation, conceptual
reconciliation, critical review and preparation of a reviewable
documentation change."

It does not authorise:

| Not authorised (commission, section 20, verbatim) |
|---|
| "Production implementation changes." |
| "A new execution engine." |
| "A new persistence model." |
| "A replacement event architecture." |
| "New mandatory governance mechanisms." |
| "Changes to release qualification requirements." |
| "Changes to existing supported upgrade or recovery guarantees." |
| "Interference with active Legacy remediation." |
| "A wholesale repository redesign." |
| "Implementation of speculative abstractions." |
| "Automatic ratification of consequential new architectural decisions." |
| "Merging the resulting documentation changes without appropriate review and authorisation." |

"Do not interpret the twenty-plus sections of this commission as a
requirement to create an equivalent number of Work Packages, phases,
documents or approval gates." The pages of this undertaking are organised
by topic, not by section, and the table above is a map and not a checklist
of deliverables. "The completion criterion is a useful architectural
reference, not the production of a predetermined quantity of
documentation." (section 21).

Two consequences for how the pages are to be read. No page of the set is
approved by being written or merged: approval belongs to the Architect
([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
And no question on this page is settled by a recommendation: "Automatic
ratification of consequential new architectural decisions" is excluded.

#### Tensions between the commission and the debrief

The sources of 11 December disagree in places, and a figure sometimes
disagrees with its own text. Each row says which the pages followed. Where
neither could be followed without deciding something, the point is a question.
The last two rows concern the
[supplementary commission](../../context/architect-direction-2026-12-11-ocdd.md)
and the [methodology debrief](../../context/design-debrief-2026-12-11-ocdd.md).

| Point | Commission | Debrief | Which the pages followed |
|---|---|---|---|
| Standing of the debrief, and how far approval extends | Section 4: "The introduction of Undertaking and the separation between undertaking identity and coordination arrangement are explicitly approved architectural directions." Nothing else in the commission is called "explicitly approved". Section 17: "Do not treat the attached design as an unquestionable specification." "The Architect approves the conceptual direction, not every inferred consequence or potential implementation." Section 3: "Consult the attached architectural design debrief in its entirety." | Its cover, in the adviser's words: "[the Architect]-approved conceptual direction; not an implementation specification or release authorisation." That describes the debrief's conceptual direction as approved as a whole. | The two sources agree more than the pages first read them to: the commission's section 17 also says the conceptual direction is approved, and adds the limit, "not every inferred consequence or potential implementation". The pages keep the narrow marking all the same: **Approved direction** marks only what a commission explicitly calls approved, and everything else from either source is **Architect's direction (2026-12-11)**, open to the challenge section 17 asks for. What remains for the Architect is which statements are conceptual direction and which are inferred consequence ([UK-52](#uk-52-how-far-the-approval-of-11-december-extends)). |
| What counts as a Mission | Arrangements B, C and D are "Human-led coordination", "Autonomous coordination" and "Recipe-driven coordination". No arrangement is called a Mission. | The table in section 4 names them "Human-led Mission", "Autonomous Mission" and "Recipe-driven Mission". | The debrief's naming, as a **Candidate** working reading on [undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md#coordination-arrangements). Open ([UK-01](#uk-01-what-makes-an-arrangement-a-mission)). |
| Governed Operation | Section 4: "represents direct invocation of work under applicable governance". Section 8 sets "directly invoked Governed Operations" beside "Mission-allocated Work Packages", as if a Governed Operation were a piece of work. | "Direct invocation arrangement under applicable governance." Figure 1 writes "Direct invocation / Governed Operation" in one box. | Neither. One reads as an occurrence, one as an arrangement, one as the work itself ([UK-02](#uk-02-governed-operation)). |
| Fate of the earlier Mission definition | "should be reconciled with this refinement" | "supersedes the earlier working definition of Mission as every committed pursuit. Preserve historical terminology in dated records" | The commission. Both are quoted; the earlier wordings stay, dated (UKR-01). |
| Work Package | "a coherent, valuable increment of intended work allocated to a responsible actor" | "Coherent viable valuable increment"; and "One responsible actor per allocation". | The commission's wording; the debrief's additions are **Candidate**. |
| Role | "Role versus responsibility scope" is a distinction to preserve (section 8). | The vocabulary gives role as "function and responsibility". | The commission ([work packages and execution](../../architecture/domain/work-packages-and-execution.md#three-things-kept-apart)). |
| What governance may influence | Nine items (section 5). | Seven, merging some (section 3). | The commission's nine, with the debrief's examples beside them. Neither list is closed. |
| Name of what governs | "applicable governance" | "Applicable Charter" (Figure 1 and the executive finding). | Both are quoted. Whether they name the same thing is open ([UK-25](#uk-25-applicable-charter-or-applicable-governance)). |
| Scopes that contribute | Five: "Organisational, project, repository, undertaking and role-specific". | Figure 2 has four boxes: "Project / repository" is one and the last is "Role / profile". | The commission's list is quoted and the figure redrawn as given. Project and repository: open ([UK-07](#uk-07-goal-and-project)). Role and profile are kept distinct, after the commission's section 8. |
| Governance edges | "Applicable governance is not restricted to the guidance supplied to individual actors." | Figure 1 draws no governance edge to Undertaking or to direct invocation; its caption says governance applies to both. | The caption. The figure is redrawn as it is and read as a selection of edges. |
| What the Events capability is reported to provide | "an event bus, formalised operational events and historical inspection capabilities" | "Operator reports existing event bus and ledger; guarantees remain to be verified." | Both are **Architect's report (not verified)**. Neither is a finding. |
| Responsibilities around events | Five (section 12), including "Establishing legitimate state transitions" and "Supporting interested participants in coordinating subsequent work". | Four in the text; Figure 12 has no box for establishing legitimate transitions. | The commission's five ([decisions and operational history](../../architecture/domain/decisions-and-operational-history.md#five-things-about-history)). |
| Referral | "A referral is not approval." | The text agrees ("Referral is not approval"); Figure 11 draws "Refer" straight to "Record decision and provenance". | The text of both. The figure is redrawn as given, with a note that a decision lies between the two boxes. |
| The new scenarios | Section 15 lists nine "emerging scenarios", to "Incorporate and elaborate", "including" them. | The list under "New candidate scenarios from today" has the same nine in the same order, in shorter wording; the ninth is "codified as reusable recipe" where the commission has "formalised into a reusable Mission Type". | The commission's list, elaborated on [coordination scenarios](./coordination-scenarios.md). The debrief's wording stays in the table [below](#new-candidate-scenarios). |
| Placement and lifetimes | Section 14: the guarantees preserved are "upgrade, integrity and recovery"; "Substitution, transfer or explicit renegotiation"; "The intended guarantee is continuity of required availability". | Section 10 and 8: "upgrade and recovery"; "Substitution or renegotiation may suffice"; the findings "motivate" continuity. It alone has "Do not assume a fourth role or dedicated storage." and the sentences on partial success. | The commission where both speak; the debrief's additions marked as the debrief's. The full comparison is on [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md). |
| Full acceptance criteria | Section 15: "Preserve their full existing acceptance criteria where available." | Section 12: "Preserve full existing journey acceptance criteria in Wayfinder; this summary is not a replacement for them." | The commission's qualifier. The criteria are not available here ([UK-12](#uk-12-material-not-received)). |
| What comes after this undertaking | The first supplied diagram: Untangled Kitty, Productivity Stack, Architectural review, Hidden Treasure, Evolutionary roadmap, in one line. | Figure 14: Untangled Kitty, a reviewed reference, Hidden Treasure with a return edge, evolutionary slices. | Both are shown or cited under [what comes next](#what-comes-next). They agree on the order and differ in what they draw. |
| Wording of the OCDD principles | For example "establish intent, purpose and desired outcomes." | "Establish purpose and verifiable outcomes"; only the debrief mentions "failure semantics". | Both are quoted on [methodology](../../context/methodology.md#the-seven-principles) and neither is preferred ([UK-42](#uk-42-which-wording-of-each-principle)). |
| Opening of the OCDD definition | "Objective & Collaboration-Driven Development is an approach to purposeful development" | "OCDD is an approach to purposeful development" | The commission's, which calls it "The current working definition". The definition is not among the approved directions. The rest of the sentence is the same in both. |

One difference is of drawing only. In the debrief's Figure 1 the edge from
Applicable Charter to Objective appears as a solid line; the redrawing on
[undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md)
draws it solid, as the transcription does, and says that the PDF shows it so.

### Discrepancy register

The commission's method (section 3): "Identify the discrepancy", "Establish
whether it is historical, conceptual, terminological or normative", "Propose
an appropriate reconciliation", "Preserve provenance and relevant rationale",
"Refer consequential unresolved design decisions to the Architect." And: "Do
not indiscriminately replace established terminology throughout the
repository without considering its contextual meaning."

| Kind | Means here |
|---|---|
| Historical | The earlier statement is a dated record or rests on one. It stays as written; a later statement now governs. |
| Conceptual | The two statements carve the subject differently. |
| Terminological | The same word carries two meanings, or two words carry one. |
| Normative | The earlier statement is an expectation, an invariant or a proposed decision, so a change would need the approval act of [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md). |

No source record, research page, decision record, invariant or acceptance
scenario is edited by this undertaking. The reconciliations below propose
dated additions to the glossary and short notes on domain pages. Those that
the last column marks "Yes" were made on this branch by the preparing agents,
as part of the same proposal. No agreement preceded them and none is claimed:
an applied edit is still a proposal, on a draft page, for the Architect's
judgement. "Nothing to apply" means the row proposes no edit to an existing
page. Each row says whether the old word stays in its context.

The "Existing statement" column quotes each page as it stood before the
reconciliation edits of this undertaking. Rows `UKR-01` to `UKR-35` were
written from the sources; `UKR-36` to `UKR-62` were found by the writers of
the sibling pages and checked here against the page cited; `UKR-63` was added
after a review of the pages. The numbers are identifiers, not an order.

**Rows settled by the direction of 11 December.** The rows below were
written as proposals beside earlier wordings. Where the reconciliation
commission's section 2 now settles the point, the current pages state it
directly and the row is kept as the record of how it was reached. The rows
themselves are not edited.

| Rows | Now settled as | Where the open remainder is |
|---|---|---|
| UKR-01, UKR-02, UKR-36, UKR-37, UKR-38 | The committed pursuit is the Undertaking. Mission is a name for recognisable arrangements, not every committed pursuit, and not a partition. | [UK-01](#uk-01-what-makes-an-arrangement-a-mission) |
| UKR-05 | Commitment establishes the Undertaking; choosing an arrangement is separate. | [UK-04](#uk-04-mission-proposal-and-commissioning) |
| UKR-06, UKR-07 | Mission Types are reusable coordination knowledge, not prerequisites. INV-02 is not edited. | [UK-05](#uk-05-mission-type-mission-definition-and-work-without-a-recipe) |
| UKR-14, UKR-15 | A Work Package is a coherent unit of intended work, distinct from an attempt. "Inside a Mission" and "allocated to a responsible actor" are not universal. | [UK-33](#uk-33-the-earlier-work-package-entry), [UK-64](#uk-64-jointly-held-and-self-selected-work) |
| UKR-22 | Governed Operation is a name for a recognisable arrangement. The existing tool's "Op" is still not presumed to be it. | [UK-02](#uk-02-governed-operation) |
| UKR-26 | The lifetimes are distinct. Continued availability and related obligations need contractual elaboration. | [UK-11](#uk-11-standing-of-independent-lifetimes-and-dependency-continuity), [UK-68](#uk-68-the-form-of-a-guarantee) |
| UKR-28, UKR-47, UKR-48 | Distribution, durable history, current state and reconstruction are distinct; a ledger does not establish completeness. INV-03 is not edited and says more. | [UK-10](#uk-10-authoritative-history-and-the-five-responsibilities) |
| UKR-29, UKR-46 | Topology, placement and storage are independent; destination roles may coincide or be distributed. | [UK-39](#uk-39-evidence-and-the-three-placement-roles) |
| UKR-30, UKR-51 | Governance may derive from organisational, project, repository, undertaking, coordination and work contexts. | [UK-24](#uk-24-the-undertaking-as-a-scope-of-governance) |
| UKR-53 | Decision authority, delegated discretion and technical permission are distinct. | [UK-28](#uk-28-authority-and-authorisation) |
| UKR-60 | OCDD is the approved principal methodology. The ways of working are not edited. | [UK-41](#uk-41-ocdd-and-the-ways-of-working) |

The proposals in the register to add dated notes beside earlier wordings
belong to the first pass's method. The reconciliation commission prefers
coherent current descriptions (section 6), and the pages have been revised
on that basis.

#### Mission, Undertaking and coordination

| Id | Existing statement | 11 December statement | Kind | Proposed reconciliation | Referred | Applied on this branch |
|---|---|---|---|---|---|---|
| UKR-01 | [Glossary, Coordination](../../context/glossary.md#coordination): Mission is "An undertaking to which we have committed in pursuit of an Objective." *Confirmed, 2026-12-07.* Earlier, 2026-11-30: "A particular undertaking in pursuit of an objective." | "An Undertaking represents the committed pursuit of an Objective." "A Mission represents an arrangement supporting coordinated pursuit of an Objective." "Earlier working definitions in which Mission represented every committed pursuit of an objective should be reconciled with this refinement." (commission, section 4) | Conceptual; the earlier wordings become historical | **Approved direction.** The glossary gains Undertaking and gives Mission the new meaning; both earlier wordings stay in the entry with their dates. **Old word:** "Mission" stays wherever a page means the arrangement, and in every dated record. It is not replaced by "Undertaking" mechanically; each use is read for which of the two it means. | [UK-01](#uk-01-what-makes-an-arrangement-a-mission) | Yes: glossary, Mission and Undertaking |
| UKR-02 | [Distinctions](../../handbook/distinctions.md): "A Mission is a particular undertaking in pursuit of an objective", and a diagram in which Objective "motivates" Mission and Mission type "structures" it. | As UKR-01; and "A Mission Type represents a reusable approach to organising work, rather than a prerequisite for the existence of an Undertaking." (section 7) | Historical (the wording of 2026-11-30) | A dated note above the table and diagram saying that the 11 December direction refines them, with a link here. The diagram is not redrawn on that page; the current picture is on [undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md). **Old word:** stays, as a record of the 2026-12-01 guidance. | No | Yes: note on distinctions |
| UKR-03 | [Glossary, Domains](../../context/glossary.md#domains-of-the-problem-space): operational coordination is "The concern of carrying committed undertakings through". The [domain page](../../architecture/domain/operational-coordination.md) opens the same way. | "Operational coordination describes the arrangement through which that Undertaking is organised and its progression managed." (section 4) | Terminological: one phrase, two senses | Keep both and name them. The **domain** is the concern, across all undertakings. An **arrangement** is how one Undertaking is coordinated: one instance of the concern. The 7 December wording already said "committed undertakings", so it needs no change. The same pattern was used for the phrase's 2026-12-01 sense. **Old word:** stays. | No | Yes: glossary, Operational coordination |
| UKR-04 | Glossary, the domain page, [capabilities and realisations](../../architecture/domain/capabilities-and-realisations.md) and [reconciliation](../cartography/reconciliation.md) quote the handover: "The Mission Engine is principally concerned with operational coordination." [ADR-0002](../../adr/0002-founding-logical-architecture.md) (Proposed): "A generic Mission Engine that interprets configuration-defined state machines". | Operational coordination now spans "Direct invocation", "Mission coordination" and a possible "Future arrangement", over "Shared work capabilities" (debrief, Figure 3: "Shared semantic contract, not a prescribed plugin system."). | Conceptual; normative where ADR-0002 is concerned | The handover sentence stays as a dated quotation. A note says that it was written when Mission meant every committed pursuit, and that whether the logical responsibility covers direct invocation and the shared work semantics is open. The logical architecture is not redrawn: the debrief's criterion is that "existing capability mapping is not presumed". **Old word:** "Mission Engine" stays as the name of the logical responsibility. | [UK-03](#uk-03-the-mission-engine-and-the-canvas) | Partly: a dated addition on operational coordination and in the glossary. No note on capabilities and realisations, the earlier reconciliation, logical architecture or ADR-0002 |
| UKR-05 | Glossary: Mission Proposal, "A proposed undertaking in pursuit of an Objective, without an established commitment to undertake it"; Commissioning, "Establishing an authorised commitment to undertake a Mission." *Candidate vocabulary, 2026-12-07.* | "Commitment establishes the undertaking." (debrief, section 1) | Terminological, following from UKR-01 | Commissioning is read as establishing the commitment that makes an Undertaking; choosing an arrangement is a separate matter. The definition of Mission Proposal already says "proposed undertaking"; only its name carries the old sense. "A declined proposal is not a cancelled Mission" keeps its point with either word. **Old word:** both names stay as candidate vocabulary until the Architect chooses. | [UK-04](#uk-04-mission-proposal-and-commissioning) | Yes: glossary, both entries |
| UKR-06 | Glossary: Mission type, "A reusable definition of how an undertaking may be conducted: Charter's *recipe* … with its lifecycle definitions, guards and assets. It is introduced by configuration." *Confirmed, 2026-11-30.* | "A Mission Type represents a reusable recipe for coordinating work." It is "optional unless governance requires it" (debrief, section 2), may be "designed prospectively or derived from operational experience", and "should capture useful collaboration logic, conditions, rationale and discretion" (commission, section 7). | Conceptual refinement; largely consistent | The 2026-11-30 wording stays. Added: a Mission Type is not a prerequisite for an Undertaking; it may come from practice; repetition alone gives it no authority. The response to DA-09 of 7 December already said "Mission type describes a reusable recipe or approach." What is new and unsettled is whether a recipe of "collaboration logic … and discretion" is the same thing as a set of lifecycle definitions, guards and assets. **Old word:** "Mission type" and "Mission Type" are one term; the capital is the commission's. | [UK-05](#uk-05-mission-type-mission-definition-and-work-without-a-recipe) | Yes: glossary, Mission type |
| UKR-07 | Glossary: Mission definition, "The applicable configuration for a Mission". [INV-02](../../architecture/invariants.md#inv-02-charter-determines-what-applies): "Lifecycle definitions, transition requirements, guards and assets that apply to a Mission come from Charter." | Arrangements A, B and C proceed with no Mission Type. "No heavyweight specification, planning or Mission scaffolding is inherently necessary." "The complete execution graph need not be known before execution commences." (section 6) | Normative (a candidate invariant) | No change to INV-02. Its point, that Charter determines what applies, is widened by the commission (section 5), not contradicted. What it does not cover is work that has no Mission and no definition: which definition, if any, applies to a directly invoked Work Package is unstated. Recorded as a gap. **Old word:** stays. | [UK-05](#uk-05-mission-type-mission-definition-and-work-without-a-recipe) | Nothing to apply |
| UKR-08 | Glossary, Exploratory: Mission (exploratory wording), "An undertaking towards an objective under applicable governance. Its coordination and its operational account are independent of the execution environment." | The Undertaking, "independently of the mechanism used to coordinate its pursuit" (section 1). | Historical | The exploratory entry is kept as it is, with one sentence noting that the 11 December direction gives this ground to Undertaking. It is not rewritten to look like a forerunner. **Old word:** stays as an exploratory record. | No | Yes: glossary |
| UKR-09 | The [structural view](../../architecture/domain/README.md#the-structural-view) labels the arrow from strategic to operational coordination "Commissioned undertakings" and the operational box "Missions · Dependencies · Progression". Many pages say "undertaking" in its ordinary sense ("the Charter undertaking"; "Revised guidance during an ongoing undertaking" on the [Charter domain](../../architecture/domain/charter-domain.md)). | Undertaking is now a named concept. | Terminological | The diagram recreates the Architect's picture of 7 December and is not redrawn. A note under it points here. On new pages the concept is written "Undertaking" with a capital and the ordinary word stays lower-case. Existing lower-case uses are left alone: most already mean what the concept means, and the rest are ordinary English. **Old word:** stays. | No | Yes: note under the structural view |
| UKR-10 | [Operational coordination, Roles](../../architecture/domain/operational-coordination.md): "Whoever coordinates the undertaking … Whether this is a role people hold or only something the Mission Engine does is open." | The coordinating actor is an operator (arrangement B) or "A coordinating agent" that "receives an objective, applicable governance and delegated authority" (arrangement C). | Conceptual; the new statement bears on an open point and does not close it | A note on the role row: the commission describes the coordinating actor as an operator or a coordinating agent, and lists "Coordinating actor" among the concerns that vary independently. Whether coordinating is a role people hold, and what the Mission Engine does, is not answered by the commission and stays open. | No | Yes: note on the role row, reworded after review to "bears on" |
| UKR-11 | [Coordination semantics](../founding-solution-architecture/coordination-semantics.md#recursive-composition): "A work package may delegate its fulfilment to a child Mission." Also [INV-08](../../architecture/invariants.md#inv-08-delegated-fulfilment-uses-the-same-work-semantics-at-every-level), AS-03, the glossary entries Child Mission and Campaign, and ADR-0002, point 4. | Silent on recursion. "These are semantic levels, not compulsory records, phases or one-to-one containment relationships." (debrief, section 1) | Conceptual; normative for INV-08 and ADR-0002 | No change. **Proposed here** as a reading only: what a Work Package delegates to is a further Undertaking, whose arrangement is its own matter and need not be a Mission. The sources do not say so. **Old word:** "child Mission" stays where it is confirmed. | [UK-06](#uk-06-recursion) | Nothing to apply |
| UKR-12 | The [Mission Coordination canvas](../founding-solution-architecture/contexts/mission-coordination.md): "Enable participants to progress towards a shared objective according to a defined lifecycle"; owned concepts "Mission instance", "Lifecycle state", "Progression". | "Mission coordination" is one arrangement beside direct invocation. The Architect reports that the existing Core distinguishes "Mission coordination state from Work Package progression" (section 9; not verified). | Conceptual | The canvas transcribes the proposal of 2026-11-29 and stays unchanged. Whether its boundary is Mission coordination only, or all work coordination, was already open as [DA-16](../cartography/questions.md#da-16-the-canvas-and-operational-coordination) and is now sharper. No second canvas is drawn. **Old word:** the canvas keeps its name. | [UK-03](#uk-03-the-mission-engine-and-the-canvas) | Nothing to apply |
| UKR-13 | Goal: "A statement of desired direction." *Confirmed, 2026-12-07.* Objective: "A more tangible, measurable target to reach." No entry for Project; the word is used for a scope ("The governance in force for one project") and coordination semantics says the engine does not know "a predetermined hierarchy of projects, epics and tasks". | "A Project provides a context in which related Objectives and Undertakings are situated." "An Objective describes an intended, verifiable outcome." Goal does not appear. | Terminological; a gap for Goal | Glossary: add Project at the commission's wording and nothing more; add "intended, verifiable outcome" to Objective beside the 7 December wording. "Verifiable" agrees with the candidate reading under [DA-07](../cartography/questions.md#da-07-what-measurable-means). Goal is kept: nothing withdraws it. Project as a context does not conflict with the engine knowing no fixed hierarchy, given "Do not interpret the conceptual hierarchy as a mandatory persistence hierarchy". | [UK-07](#uk-07-goal-and-project) | Yes: glossary, Project and Objective. Goal is unchanged |
| UKR-36 | Glossary, Mission: the founding wording, "an intent pursued under an applicable Mission definition", is marked **Open** in the entry. | The debrief's Mission is "not necessarily recipe-driven or multi-actor"; arrangements B and C have no Mission Type. | Conceptual | No change. The founding wording reads as though every Mission has a definition. Whether a Mission with no Mission Type has a Mission definition, a lifecycle or neither is added to the question. **Old word:** stays, already marked open. | [UK-05](#uk-05-mission-type-mission-definition-and-work-without-a-recipe) | Nothing to apply |
| UKR-37 | The response of 7 December to [DA-09](../cartography/questions.md#da-09-mission-type-mission-definition-and-the-founding-wording): "Mission type describes a reusable recipe or approach. A Mission is a committed undertaking." | "An Undertaking represents the committed pursuit of an Objective." | Historical | The response is a source record and stays. Its first sentence agrees with 11 December (UKR-06); its second is the earlier working definition, now refined (UKR-01). A dated note under DA-09 points here. | No | Partly: DA-09 has a "See also" line that points to UK-05, not to this row |
| UKR-38 | [Operational coordination](../../architecture/domain/operational-coordination.md#boundaries) is written with the Mission as its only unit: included are "A Mission's current state and progression; work packages and their decomposition; child Missions; dependencies; coordinating assignments and execution requests". | Operational coordination "describes the arrangement through which that Undertaking is organised and its progression managed"; direct invocation is one such arrangement and has no Mission. | Conceptual; historical, since the page dates from 7 December | A dated note at the head of the page: from 11 December the domain covers every arrangement; "Mission" on the page is read as Undertaking where it means the pursuit and stays where it means the coordinated arrangement. The page is not rewritten. **Old word:** stays. | [UK-03](#uk-03-the-mission-engine-and-the-canvas) | Yes, in shorter form: the note says the committed pursuit is an Undertaking and a Mission one arrangement, and points here |

#### Work, execution and results

| Id | Existing statement | 11 December statement | Kind | Proposed reconciliation | Referred | Applied on this branch |
|---|---|---|---|---|---|---|
| UKR-14 | Glossary: Work package, "A unit of work inside a Mission: at base a collection of tasks to carry out. Its granularity is not predefined". *Confirmed, 2026-11-29.* | "A Work Package represents a coherent, valuable increment of intended work allocated to a responsible actor." Directly invoked work and Mission-allocated work "share the same underlying work execution semantics" (section 8). | Conceptual | The glossary gives the 11 December meaning and keeps the earlier one, dated. "inside a Mission" no longer holds in general; "Its granularity is not predefined" agrees with "Do not prescribe universal package sizes". **Old word:** one term; "work package" in lower case stays in earlier pages. | No | Yes: glossary |
| UKR-15 | Coordination semantics: "Mission, work package, execution attempt and session are distinct identities." (the dossier's). [Elaboration inputs](../../plans/elaboration-inputs.md) records that "execution attempt" and "session" are used and not defined. Glossary has no entry for Task. | "An Execution Attempt represents a particular occurrence of performing intended work." "A Task represents an activity contributing to a Work Package result." "multiple execution attempts may serve the same Work Package" (section 9). | None: the new statements fill a recorded gap | Glossary entries for Execution Attempt and Task. The founding sentence is confirmed in substance, not changed. | No | Yes: glossary, Execution Attempt and Task |
| UKR-16 | Glossary, Execution: Outcome, "A correlated report of an execution, with origin and attribution. An outcome is evidence, not authority to advance state." Exploratory: Contribution, "An identifiable output intended to advance an undertaking, independent of the environment that produced it." | "Results represent the outcomes or contributions produced through execution." "Results may be artefacts, findings, decisions or other outcomes." (debrief, section 1). "Preserve contribution identity and provenance independently of environment" (section 8). | Terminological: three near words | **Proposed here:** Result is the general word for what execution produces. Outcome keeps its glossary sense, a report about an execution, which is evidence ([INV-09](../../architecture/invariants.md#inv-09-outcomes-are-evidence-not-authority)). Contribution is a result offered for incorporation somewhere. Contribution stays under Exploratory until the Architect moves it. **Old words:** all three stay. | [UK-08](#uk-08-result-outcome-contribution-and-acceptance) | Yes: glossary, Result (new) and a note on Contribution. Outcome is unchanged |
| UKR-17 | The response of 7 December to DA-08: "Commissioning, allocation and acceptance of work are candidate distinct acts." There, acceptance means taking work on. Independent Lives asks whether "acceptance" should be kept for one of its two directions. | "Work completion versus result acceptance." "Result acceptance versus incorporation." (section 8). Here acceptance is of a result. | Terminological | New pages say "result acceptance" for the second sense and *taking on work* for the first. No existing page is changed. **Old word:** stays in the response, which is a source record. | [UK-08](#uk-08-result-outcome-contribution-and-acceptance) | Nothing to apply |
| UKR-18 | Glossary: Fulfilment, "A property of the undertaking relative to its objective and applicable acceptance conditions." Termination "is a property of the lifecycle". Earlier: "Whether a Mission or work package achieved its intent." | "Fulfilment of objective differs from termination of pursuit." (debrief, section 8). "preserve the semantic differences between interruption, unsuccessful execution, abandonment, completion, acceptance and fulfilment" (section 9). "I01 termination is not fulfilment". | Terminological, in the new design's favour | The 7 December wording already says "the undertaking" and now reads literally. Added: an arrangement can change or end while the Undertaking continues, so termination has more than one subject (an attempt, a Work Package, an arrangement, the pursuit). For a Work Package the 11 December words are completion and result acceptance. **Old word:** stays. Who determines fulfilment remains [DA-10](../cartography/questions.md#da-10-who-assesses-fulfilment). | [UK-14](#retained-open-as-the-debrief-asks) | Yes: glossary |
| UKR-19 | [D-06](../../plans/open-decisions.md#left-to-solution-design): the candidate semantic floor. Glossary: the nine-state software work-package lifecycle is a "Reference configuration". [INV-01](../../architecture/invariants.md#inv-01-coordination-holds-no-application-domain-knowledge): no state names in the engine. | "The design direction is to share progression semantics between direct invocation and Mission-allocated work where their meanings coincide." "The illustrative progression of to do, doing and done is not a proposed replacement state machine." (section 9) | None; a link between two open matters | No change. Which progression meanings are shared across arrangements is the semantic-floor question asked of Work Packages. It is recorded with D-06, not as a new decision. | [UK-09](#uk-09-shared-progression-and-the-semantic-floor) | Nothing to apply |
| UKR-20 | Glossary, People: Dispatcher, "A coordinating agent session for a line of work." | "The coordinating actor maintains the objective, relevant context, allocation decisions, dependencies, progression and synthesis." "Work progression versus actor-session progression." (sections 10 and 8) | Terminological | The glossary entry describes Wayfinder's own practice and stays. A second sentence gives the architectural sense: a coordinating actor, which may outlast any one session. **Old word:** stays. | No | Yes: glossary |
| UKR-21 | Glossary: Operator, "A position, not an accountability role; it confers no authority by itself." | Debrief, Figure 8: "Operator: objective and authority". Commission: "An operator invokes a single specialist". | Terminological; apparent only | No change. In the figure the operator holds authority because the organisational domain gives that person decision rights, not because they are at the wheel. The glossary's sentence and "Technical permission is not legitimate authority" say the same thing. | No | Nothing to apply |
| UKR-22 | The second picture on [logical architecture](../../architecture/candidate-realisations.md#the-design-in-brief) (2026-11-29) lists "governed operations" inside the Mission Engine. Coordination semantics cites the existing implementation's pages on Ops and governed profile invocation as informing "lineage and compatibility analysis only". The Charter composition trial records an agent opening unrequested Ops; the [brief](../../context/charter-composition-brief.md) says "Do not open an Op merely to satisfy an inferred procedural obligation." | "A Governed Operation represents direct invocation of work under applicable governance." | Terminological and historical | Glossary entry for Governed Operation at the commission's wording, with a sentence that it is a concept and is not presumed to be the existing tool's Op or its records. The trial's lesson and section 11 ("Do not manufacture administrative work solely to demonstrate that administrative requirements were satisfied") point the same way. **Old word:** "Op" stays in the trial records, where it names what the tool did. | [UK-02](#uk-02-governed-operation) | Yes: glossary, Governed Operation |
| UKR-23 | "Lane" has no entry. It appears as an implementation term in evidence: "a lane is a state of a work package in Core's status model" ([discussion agenda](../../plans/discussion-agenda.md)), and as a branch or environment in the incidents Independent Lives read. | Lane, "Optional grouping of sequential work in an execution arrangement." (debrief, section 2, a row of the vocabulary table). Lanes "are not necessarily fundamental units of work identity, contribution ownership, environment lifetime or retirement authority" (section 13). | Terminological: at least three senses | Glossary entry for the 11 December sense, naming the other two as reported implementation senses. No research page is touched. **Old word:** stays in evidence. | No | Yes: glossary, Lane |
| UKR-24 | Glossary: Execution request, "A request for delegated work, mediated through Events." ADR-0002, point 3: "requests and correlated outcomes are recorded or communicated through Events". | "A suitable actor is invoked with the relevant profile, supplied with the files and expectations, performs the corrections, incorporates the changes and reports the result." "Capture useful information through ordinary execution where practicable." (section 11) | Normative (a proposed decision) | No change. Whether every direct invocation is to be mediated through Events is not stated on 11 December. The commission asks only that shared event semantics be reused "wherever their meanings coincide". Recorded with UKR-28. | [UK-10](#uk-10-authoritative-history-and-the-five-responsibilities) | Nothing to apply |
| UKR-39 | [Coordination semantics](../founding-solution-architecture/coordination-semantics.md#a-generic-interpreter), confirmed 2026-11-29: "Mission phases and work-package lifecycles are both configurable state machines defined in Charter's Mission types." "The nine-state software work-package lifecycle is a reference configuration, not engine vocabulary." | Progression semantics are to be shared "between direct invocation and Mission-allocated work where their meanings coincide" (section 9). Arrangements A, B and C have no Mission Type. | Conceptual; normative where INV-02 is concerned | No change to the page. If a work-package lifecycle is defined in a Mission Type, a directly invoked Work Package has no Mission Type to supply one. Either what is shared is something other than a configured lifecycle, or direct invocation has another source for its definition. Recorded with UKR-07 and UKR-19. **Old word:** stays. | [UK-05](#uk-05-mission-type-mission-definition-and-work-without-a-recipe), [UK-09](#uk-09-shared-progression-and-the-semantic-floor) | Nothing to apply |
| UKR-40 | Glossary: Progression, "The authoritative sequence of a Mission's transitions, recorded in the event model." | "Work Package progression", which the Architect reports the existing Core keeps apart from "Mission coordination state" (section 9; not verified). | Terminological; a gap of scope | One word now has two subjects. Proposed: a dated addition to the glossary entry giving the second sense, the progression of a Work Package under any arrangement, beside the earlier wording. The entry is unchanged on this branch. Whether the authoritative-record expectation extends to the second sense is UKR-28. **Old word:** stays. | [UK-10](#uk-10-authoritative-history-and-the-five-responsibilities) | No: proposed, not applied |
| UKR-41 | Coordination semantics, the candidate semantic floor: "pending transition execution kept distinct from lifecycle state". | "An Execution Attempt represents a particular occurrence of performing intended work." | Conceptual | No change. Whether an Execution Attempt is what a pending transition execution waits for, or a different thing, is not said by either. The two are not merged. | [UK-30](#uk-30-where-execution-attempt-sits) | Nothing to apply |
| UKR-42 | [Collaborative execution](../../architecture/domain/collaborative-execution.md) has participants, assignments, execution requests and outcomes. The word "attempt" does not occur on the page. | Execution Attempt is a named concept; "multiple execution attempts may serve the same Work Package". | Conceptual: a gap | No change now. Performing work is that domain's concern, and knowing that several attempts served one package is operational coordination's. Where the concept sits is a question, not an edit. | [UK-30](#uk-30-where-execution-attempt-sits) | Nothing to apply |
| UKR-43 | The [organisational domain](../../architecture/domain/organisational-domain.md): "A role is not a person, a contributor or agent profile, a reader persona or an implementation component." The glossary has no entry for Profile; it uses the word for a level of Creed and for an agent's "ethos". | "Actor identity versus reusable profile"; "Role versus responsibility scope" (commission, section 8). Debrief vocabulary: "Actual participant / reusable specialist guidance / function and responsibility." | Terminological; a gap | Proposed: a glossary entry for Profile at the debrief's wording, "reusable specialist guidance", with the commission's two distinctions. No entry was added on this branch. Role keeps the organisational domain's meaning; the debrief's "function and responsibility" is not used to merge role with responsibility scope. | No | No: proposed, not applied |

#### Dependencies, lifetimes and placement

| Id | Existing statement | 11 December statement | Kind | Proposed reconciliation | Referred | Applied on this branch |
|---|---|---|---|---|---|---|
| UKR-25 | [Operational coordination](../../architecture/domain/operational-coordination.md#purpose-and-scope): "Dependencies between units of work." Dependency is "Named, not defined". Independent Lives asks what "dependency" means on Wayfinder's pages: ordering, need for availability, need for validity. | Six "potential dependency meanings" (section 13), with "The dependency semantics remain partially elaborated" and "Do not prematurely collapse every dependency into one generic relationship or introduce an elaborate dependency ontology." | Conceptual; open on both sides | No definition is added to the glossary. The six meanings are listed on [work packages and execution](../../architecture/domain/work-packages-and-execution.md) as distinctions, not as types. **Old word:** stays undefined. | [UK-13](#retained-open-as-the-debrief-asks) | Nothing to apply |
| UKR-26 | Glossary, Lifetimes: Independent lifetimes is a *Research hypothesis*, "exploratory model, not universal ontology". The [Independent Lives synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md) lists, under what should not be formalised yet, the five-part model and "Continuity of required availability as a concern of the domain with an owner". Its first question for the Architect is whether continued need is a concern of the domain at all. | The Architect, in the commission: "Preserve and reconcile the earlier findings concerning independent lifetimes and execution arrangements." (section 13). "Retain the Independent Lives distinction between undertaking, execution environment, contribution, evidence and dependency lifetimes." "The intended guarantee is continuity of required availability, not indefinite retention of every original resource." "Substitution, transfer or explicit renegotiation may satisfy that guarantee." (section 14). The debrief: "Earlier Independent Lives findings motivate continuity of required availability, not indefinite retention of original resources." "Preserve independent lifetimes of undertaking, environment, contribution, evidence and dependencies." (sections 8 and 10). Review criterion: "dependency continuity is preserved". | Normative in effect, since the standing of a term is at stake; historical for the research, which both sources call "findings" and state more firmly than its authors did | The research entry and the synthesis are not changed. The new pages carry independent lifetimes and dependency continuity as **Architect's direction (2026-12-11)** in the sense of the [marks](#marks): design aids ("not compulsory implementation features or compliance checklists"), not research findings and not approved direction. The glossary notes both standings side by side. With section 14 in hand, the commission does state the guarantee in its own words: continuity of required availability is "The intended guarantee". That is recorded as the Architect's direction. It names no owner and no mechanism, and the commission lists "Dependency satisfaction, substitution and continued availability" among its outstanding design questions (section 18). So the research's advice against formalising continued need "with an owner" is not contradicted, and who owes the availability stays open. **Old word:** stays, with its research standing. | [UK-11](#uk-11-standing-of-independent-lifetimes-and-dependency-continuity) | Yes: glossary, Independent lifetimes and Continuity of required availability |
| UKR-27 | Glossary, Exploratory: Consolidation "may conflate contribution integration, record reconciliation, acceptance evidence, dependency settlement, infrastructure retirement, recovery and Mission finalisation." | "Distinguish persistence, incorporation and publication." (commission, section 14). "Production, integration, verification, acceptance and retirement are distinguishable concerns, not a universal sequence. Persistence, incorporation and publication are also distinct." (debrief, section 8) | None; the new statement agrees | Glossary entry for Incorporation, cross-referred from Consolidation. The debrief says "integration" once and "incorporation" elsewhere. Whether they are one concern under two names or two concerns is not stated, and neither the glossary nor this register reads them as one: it is open (UK-15). **Old word:** "consolidation" stays exploratory and stays in evidence about the existing tool. | [UK-15](#retained-open-as-the-debrief-asks) | Yes: glossary, Incorporation (new) and a note on Consolidation |
| UKR-28 | Glossary: Events, "The logical responsibility that holds the authoritative event history"; Progression, "The authoritative sequence of a Mission's transitions, recorded in the event model." [INV-03](../../architecture/invariants.md#inv-03-derived-representations-do-not-compete-with-authoritative-information): "Mission progression is derivable from the authoritative event record. Every other view is reconstructed from it". ADR-0002, point 5. | Five logical responsibilities kept apart: "Establishing legitimate state transitions", "Distributing relevant operational events", "Preserving durable operational history", "Providing intelligible current-state queries", "Supporting interested participants in coordinating subsequent work". "Do not assume that event distribution guarantees durable history. Do not assume that durable history guarantees complete authoritative state reconstruction. Do not prescribe event sourcing, a dedicated ledger service or a new event catalogue as part of this commission." (section 12) | Normative (a candidate invariant and a proposed decision) | No change to INV-03 or ADR-0002. They state an intended guarantee; the commission warns against assuming that a capability provides it. The two are compatible as long as INV-03 is read as something to be established, not as a description. Two points are not compatible by silence: INV-03's subject is "Mission progression", and "Every other view is reconstructed from it" is close to prescribing a mechanism. The first responsibility already sits outside Events on [logical architecture](../../architecture/logical-architecture.md#the-responsibilities) ("Deciding whether progression is allowed"). **Old word:** stays. | [UK-10](#uk-10-authoritative-history-and-the-five-responsibilities) | Nothing to apply |
| UKR-29 | Coordination semantics, [Workspace](../founding-solution-architecture/coordination-semantics.md#workspace): the storage location of records is configurable; [D-09](../../plans/open-decisions.md#the-default-placement-of-coordination-records) asks "whether the record and Mission artefacts are located by separate rules". Glossary: Workspace (exploratory), Workspace provider. | "Distinguish logical destination roles: Target destination. Contribution destination. Coordination destination." (a list in the source). "Preserve the independence of execution topology, artefact placement and storage mechanism." "Do not assume that every coordination activity uses Git or that coordination records must reside alongside product artefacts." (commission, section 14). "Switchyard distinguishes target, contribution and coordination destinations. A single branch may serve all roles". (debrief, section 10; the attribution to Switchyard is relayed, the findings themselves are not in Wayfinder). "Separate agent sessions do not inherently require separate repositories, branches, worktrees, lanes or contribution destinations." (commission, section 10) | None; consistent, with one caution | No change. The three placement roles, and the commission's sentence against assuming that coordination records "must reside alongside product artefacts", bear on D-09 without settling it. Caution, from the Architect's own note of 7 December quoted in the synthesis: "We must not accidentally design a distributed worktree manager and call it a domain architecture". The placement vocabulary comes from experience with one storage arrangement, as far as Wayfinder can tell, and is marked so on [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md). | [UK-12](#uk-12-material-not-received) | Nothing to apply |
| UKR-44 | [Architectural invariants](../../architecture/invariants.md): the candidate register INV-01 to INV-13, restating the founding sources. | "Eight semantic invariants", I01 to I08, known here only as the debrief's one-line forms (section 11). | Terminological: one word, two registers; normative if any were to enter the register | The two are not merged and no INV entry is added, changed or renumbered. Partial correspondences only: I02 is close to INV-09; I07 is partly INV-13 and INV-07. The table is on [placement and lifetimes](../../architecture/domain/guarantees.md#semantic-invariants-i-01-to-i-08). **Old word:** both stay; new pages write "semantic invariant I0n" for the debrief's. | [UK-38](#uk-38-standing-of-the-desiderata-and-the-semantic-invariants) | Nothing to apply |
| UKR-45 | [Quality attributes](../../architecture/quality-attributes.md): the candidates QA-01 to QA-13. The open decisions are `D-01` to `D-16`. | Design desiderata D01 to D27, names only: "not compulsory implementation features or compliance checklists". | Terminological: three lists with near names | Not merged or renumbered. A plain match by name and meaning exists only for D09 (QA-06) and D16 (QA-09); the rest are partial or absent. `D01` (desideratum) and `D-01` (open decision) differ by a hyphen and nothing else, so new pages write "desideratum D01". | [UK-38](#uk-38-standing-of-the-desiderata-and-the-semantic-invariants) | Nothing to apply |
| UKR-46 | [INV-05](../../architecture/invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement): coordination semantics do not depend on the storage arrangement. | "Preserve the independence of execution topology, artefact placement and storage mechanism." (commission, section 14). "Execution topology, placement and storage mechanism vary independently." (debrief, section 10) | None; a gap | No change. INV-05 covers one of the three independences. Placement and execution topology have no counterpart in the register. Recorded, not filled. | [UK-38](#uk-38-standing-of-the-desiderata-and-the-semantic-invariants) | Nothing to apply |

#### Governance and collaboration

| Id | Existing statement | 11 December statement | Kind | Proposed reconciliation | Referred | Applied on this branch |
|---|---|---|---|---|---|---|
| UKR-30 | Glossary: Active Charter, "The governance in force for one project", with one per project "not one per Mission" as the service's record; cardinality open as [DA-22](../cartography/questions.md#da-22-selection-activation-and-their-cardinality). The [Charter domain](../../architecture/domain/charter-domain.md) leaves open whether a context narrower than a project carries an activation. | "Organisational, project, repository, undertaking and role-specific scopes may contribute to the applicable governance. Do not presume a rigid inheritance hierarchy or a last-writer-wins override mechanism." (section 5) | Conceptual; consistent with the direction of 2026-12-08 | No change to the entry. The 11 December direction names undertaking, repository and role scopes as possible contributors, which narrows DA-22 without closing it: "may contribute" is not a statement of cardinality. | No (DA-22 stands) | Nothing to apply |
| UKR-31 | Handover of 7 December, quoted on [operational coordination](../../architecture/domain/operational-coordination.md): "Charter may prescribe that a particular decision requires architectural approval. The organisational domain determines who holds the applicable architectural authority. Operational coordination encounters situations requiring the exercise of that authority". | "Charter establishes applicable expectations and may describe the kind of authority required for a decision. The organisational domain establishes actual decision rights … Operational coordination allocates work and accommodates the consequences of authorised decisions." (section 5) | None | The same three-way split, restated. Recorded so that a reader does not look for a change. | No | Nothing to apply |
| UKR-32 | [Collaboration catalogue](../../architecture/domain/collaboration-catalogue.md): X-02 "A commitment to undertake a Mission has been established"; X-01 "Missions pursuing the Objective may no longer serve it"; X-04 "A Mission or work package moved, or was refused a move"; X-06 Mission outcome, "A Mission ended, with what it produced"; X-08 Assignment; X-09 Execution request; X-20 Execution outcome; X-21 Contribution. | Commitment establishes the Undertaking; allocation is distinct from execution; an attempt is distinct from the intended work; results, acceptance and incorporation are distinct. | Terminological for X-01, X-02, X-03; conceptual for X-04, X-06, X-08, X-09, X-20 | The identifiers and rows stay. The sources of 11 December mention none of these exchanges, so what follows is **Proposed here** and is not the Architect's direction; a dated note at the head of the catalogue gives it as such. In X-01, X-02 and X-03 the subject can be read as the Undertaking. X-04 can be read as applying to a Work Package under any arrangement. X-06 is ambiguous between the end of an arrangement and the end of the pursuit. X-08 reads as allocation; X-09 and X-20 as attaching to an Execution Attempt. No row covers an interrupted attempt and its reassignment, or incorporation; the synthesis found the second gap independently. No row is added here: "Do not prescribe … a new event catalogue". **Old word:** "Mission" stays in the rows. | [UK-16](#retained-open-as-the-debrief-asks) | Yes: note at the head of the catalogue, reworded after review as a proposal |
| UKR-33 | [Cross-domain scenarios](../../architecture/domain/scenarios.md): "Coordinates a commissioned research Mission"; "It was never a Mission". [Interaction semantics](../cartography/interaction-semantics.md), interaction 1: "Out: a Mission that operational coordination now carries." AS-07: "A straightforward Mission runs on the reference Git provider without the operator manipulating Git directly." [Strategic coordination](../../architecture/domain/strategic-coordination.md) asks whether a Mission can exist for small ad hoc work with no stated Objective. | "No heavyweight specification, planning or Mission scaffolding is inherently necessary." (section 6). The typographical-corrections example (section 11). | Conceptual | The scenario pages are illustrations and stay as written. The sources of 11 December mention neither the walks nor the interactions, so the reading is **Proposed here**: a dated note on each page says, as a proposal, that each "Mission" in them can be read as an Undertaking and that the stories do not depend on which arrangement coordinates it. AS-07 is a registered candidate from the founding sources and is not edited; its intent ("merely to commission straightforward work") is served more directly by arrangement A. The 11 December direction bears on the strategic page's open question and does not answer it: on the reading here, small work would be an Undertaking under direct invocation. Whether that is so, and whether such work has a stated Objective, is still open. **Old word:** stays. | [UK-16](#retained-open-as-the-debrief-asks), [UK-53](#uk-53-identity-of-an-undertaking) | Yes: notes on scenarios, interaction semantics and strategic coordination, reworded after review as proposals. AS-07 is unchanged |
| UKR-34 | The response to DA-08: "Do not assume that a dedicated strategic coordination system must participate." | Arrangement A: an operator invokes a specialist directly. | None | Consistent. In direct invocation the commitment and the allocation can be one act by one person. Whether that act is "commissioning" is part of UKR-05. | [UK-04](#uk-04-mission-proposal-and-commissioning) | Nothing to apply |
| UKR-35 | [Evolutionary assessment](../../handbook/evolutionary-assessment.md#seven-alternatives): retain, adapt, compose, extract, replace, introduce, retire. | "retention, adaptation, composition, extraction, replacement, introduction or retirement" (section 2). | None | The same seven. See [what comes next](#what-comes-next). | No | Nothing to apply |
| UKR-51 | The [Charter domain](../../architecture/domain/charter-domain.md#offering-selection-and-activation) draws a box "Wider contexts" holding "organisation, undertaking", "whose activation is open". [Charter's collaboration contracts](../cartography/charter-collaboration.md#contextual-guidance-resolution) list the context of a question as "organisation, project, undertaking, step, role". | Figure 2: "Undertaking: approach and expectations" is a scope that contributes to the applicable governance. | Historical and conceptual | No change. On the earlier pages "undertaking" was the everyday word for what a Mission then was, and it names a context in which the question is asked. On 11 December it is a scope that contributes. Whether what it contributes is Charter content is a question. **Old word:** stays (UKR-09). | [UK-24](#uk-24-the-undertaking-as-a-scope-of-governance) | Nothing to apply |
| UKR-52 | Three contrasts for applicability: the glossary's "distinct from desirability"; the [handbook](../../handbook/distinctions.md)'s "Governance applicability and compliance"; the service chain's "Availability, adoption and applicability are distinct" on the Charter domain. Existing pages say Obligation; the Charter domain has Offering, a selected Charter and activation. | "Contextual applicability and general availability." "Recommendations and binding expectations." "Available governance material and deliberately selected governance." (section 5). The debrief says "requirements". | Terminological | No page is changed. The three contrasts hold together. "Binding expectation", "requirement" and Obligation are read as one; new pages say "binding" when they mean it, since "expectation" alone covers both kinds. The commission's pair available and selected spans three existing terms. Set out on [contextual governance](../../architecture/domain/contextual-governance.md#kinds-of-influence). | No | Nothing to apply |
| UKR-53 | "Technical permission does not confer legitimate authority" (8 December); "legitimate decision authority" (9 December); INV-13. | "Technical permission and legitimate authorisation." (section 5). The debrief's I07: "technical capability is not authority". | Terminological | **Proposed here**, on contextual governance: authority is standing to decide; an authorisation is one exercise of it. No existing page is changed. | [UK-28](#uk-28-authority-and-authorisation) | Nothing to apply |
| UKR-54 | The debrief of 9 December, quoted on the [organisational domain](../../architecture/domain/organisational-domain.md#boundaries): "Charter expresses applicable expectations and required kinds of authority." It has a fourth line: "Collaborative execution concerns actors undertaking and performing that work." | "Charter establishes applicable expectations and may describe the kind of authority required for a decision." Three lines; collaborative execution is not mentioned. | Terminological for the verb; none for the missing line | No change. Read as no change of meaning: Charter establishes which expectations apply, and the authority behind an expectation stays with whoever adopted the governance. The fourth line is neither repeated nor withdrawn. Beside UKR-31. | No | Nothing to apply |
| UKR-55 | Governance that no Charter content defines is already recorded: branch protection configured by hand ([DA-17](../cartography/questions.md#da-17-the-two-meanings-of-guard)) and guarantees provided outside Charter ([DA-29](../cartography/questions.md#da-29-guarantees-provided-outside-charter)). | Figure 1's node is "Applicable Charter"; "Applicable Charter governs the entire operational context". The commission says "applicable governance". | Conceptual | No change. If all applicable governance is Charter content, those guards are either not governance or unstated Charter; if not, the figure's node is narrower than the commission's sentence. | [UK-25](#uk-25-applicable-charter-or-applicable-governance) | Nothing to apply |

#### Decisions and operational history

UKR-24 and UKR-28 above belong with these. The fuller comparison is on
[decisions and operational history](../../architecture/domain/decisions-and-operational-history.md).

| Id | Existing statement | 11 December statement | Kind | Proposed reconciliation | Referred | Applied on this branch |
|---|---|---|---|---|---|---|
| UKR-47 | The [docs root](../../README.md): "Events hold the authoritative history." [Logical architecture](../../architecture/logical-architecture.md#the-responsibilities): Events "Provides the authoritative event history, communication contracts, projections and state readouts." | The five responsibilities, and "Do not assume that event distribution guarantees durable history." | Conceptual | The wording is kept and read as a statement of what the Events responsibility is for, not of what any software guarantees. One row gathers three of the five (history, distribution, current-state answers); where the Events contract is later described they are stated separately, each with its own guarantee. With UKR-28 for INV-03. **Old word:** stays. | [UK-10](#uk-10-authoritative-history-and-the-five-responsibilities) | Nothing to apply |
| UKR-48 | "Authoritative history", "authoritative event record" (docs root, logical architecture, INV-03). | Figure 12: "Audit history". | Terminological | Not treated as synonyms. An audit history serves inspection; an authoritative history is the reference other views are judged against. A history can be the first without being the second. | [UK-10](#uk-10-authoritative-history-and-the-five-responsibilities) | Nothing to apply |
| UKR-49 | [Operational awareness](../../architecture/domain/operational-awareness.md): "Decisions it concerns: none." Its lists of what it makes intelligible do not include decisions. | Figure 12 has "Actor decisions" as a source of operational events; "Preserve operationally significant decisions and their provenance proportionately." | Conceptual: a gap | No change. Whether making decisions and their provenance intelligible is part of operational awareness is not stated. It does not touch the rule that awareness makes no decisions. | [UK-37](#uk-37-decision-provenance-and-operational-awareness) | Nothing to apply |
| UKR-50 | [Chain of Accountability](../cartography/chain-of-accountability.md): "Accountable for", the people "who are ultimately responsible for the component". | "sufficient coordination and accountability"; "intelligible accountability, not maximal record production" (section 11). | Terminological | Two senses in use: a standing relationship of answering for something, and being able to give an account of what happened. New pages say which. No page is changed. | No | Nothing to apply |

#### Methodology and Wayfinder's own practice

From the [supplementary commission](../../context/architect-direction-2026-12-11-ocdd.md)
and the [methodology debrief](../../context/design-debrief-2026-12-11-ocdd.md).

| Id | Existing statement | 11 December statement | Kind | Proposed reconciliation | Referred | Applied on this branch |
|---|---|---|---|---|---|---|
| UKR-56 | [Vision](../../context/vision.md#wayfinder): "Wayfinder is where the ecosystem keeps its architecture." | Wayfinder has two purposes: a "Guiding architectural reference" and a "Living demonstration of OCDD" (supplement, section 3). | Historical; normative where the scope ruling of 2026-11-29 is quoted | The vision page is not rewritten. The second purpose is described on [methodology](../../context/methodology.md#wayfinders-dual-purpose), and a dated note on the vision page points there. The scope ruling it quotes concerns what Wayfinder holds, which the supplement does not change. | [UK-40](#uk-40-scope-of-the-principal-methodology) | Yes: note on vision |
| UKR-57 | The motto, in the repository README and on [vision](../../context/vision.md): "Coordinate through contracts. Collaborate through events. Specialise through configuration." | The guiding principle: "Be deliberate about intent. Be explicit about expectations. Be flexible about execution." | Conceptual: relation unstated | Both stay. The commission does not replace the motto. Methodology reads the first as about the product's architecture and the second as about conduct, **proposed here**. | [UK-43](#uk-43-the-motto-and-the-guiding-principle) | Nothing to apply |
| UKR-58 | No Wayfinder page written before 11 December uses the phrase "spec-driven". | "the ecosystem's earlier spec-driven development orientation", whose historical descriptions are to be preserved "where they remain relevant to its evolution" (supplement, section 8D). | Historical | Nothing to preserve or to change here: the commission is the only source for the description, and methodology says so. No earlier page is edited to add the phrase. | No | Nothing to apply |
| UKR-59 | [Research programme](../../plans/research-programme.md#emerging-patterns--experiments): "Emerging Patterns & Experiments", "Called Operation Common Ground in the archive." | "Common Ground" (supplement, section 6). | Terminological: two names | One initiative under two names, on the research programme's own statement. New pages say Common Ground and give the other name once. **Old word:** stays on the research programme. | No | Nothing to apply |
| UKR-60 | [Ways of working](../../operations/ways-of-working.md), ratified by the Architect on 5 December 2026. It prescribes no method: "Wayfinder prescribes no execution harness or coordination mechanism." | "The Architect approves Objective & Collaboration-Driven Development (OCDD) as the principal methodology of Wayfinder." (supplement, section 1) | Normative | The ways of working are not edited by this undertaking. Methodology reads OCDD as the organising philosophy and the ways of working as Wayfinder's authoritative local practice, the ratified page holding on any difference. That reading is **proposed here**; the supplement does not state the relation and authorises no "New mandatory governance mechanisms". | [UK-41](#uk-41-ocdd-and-the-ways-of-working) | Nothing to apply |
| UKR-61 | [Principles](../../context/principles.md): six architectural principles from the README, six operator-experience principles and two from the inception dossier. | Seven principles of OCDD. | Conceptual; none in substance | Two lists with different subjects: what guides architectural decisions for the product, and how the work is conducted. Neither is renumbered or merged. "Intent precedes implementation" and "Human in Charge" sit close to Objective-driven and Actor-centric; the correspondence is not drawn on either page. | No | Nothing to apply |
| UKR-62 | The [Independent Lives dossier](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/README.md) says its synthesis was revised "after an independent adversarial review". The changelogs of 8 and 9 December reworded such claims elsewhere: "The Crime Scene reviews are no longer called independent". | The supplement asks for the living demonstration to be recorded honestly; [methodology in practice](../../context/methodology-in-practice.md#where-it-did-not-go-smoothly) reports the rewording. | Historical and terminological | No research page is edited. The inconsistency is recorded: one dossier still uses the word that later entries withdrew for like cases. | No | Nothing to apply |

#### Architectural approach and cartography

The first item of the commission's list in section 3 is "Architectural
approach and problem-domain cartography".

| Id | Existing statement | 11 December statement | Kind | Proposed reconciliation | Referred | Applied on this branch |
|---|---|---|---|---|---|---|
| UKR-63 | [Evolutionary assessment](../../handbook/evolutionary-assessment.md#from-problem-to-deployment): "Seven things are kept apart. None follows mechanically from another, and there is no one-to-one correspondence between them." The seven are problem domain, bounded context, logical responsibility, capability, semantic collaboration contract, technical realisation and deployed service. [Design from the problem](../../handbook/design-from-the-problem.md#the-three-views) keeps three views apart, as does [ADR-0003](../../adr/0003-wayfinder-scope-authority-and-views.md). The [domain map](../../architecture/domain/README.md) of 7 December and the [earlier decomposition](../founding-solution-architecture/domain-decomposition.md) of 2026-11-29 name the domains. | "Preserve distinctions between problem domains, bounded contexts, logical responsibilities, capabilities and deployed services. Do not infer a service from a box in a diagram." (debrief, section 13). "The introduction of a concept does not automatically require the introduction of a corresponding software component or persistent entity." (commission, section 4) | None for the approach; a gap for the cartography | No change to the handbook or to ADR-0003. The debrief names five of the handbook's seven; it leaves out the semantic collaboration contract and the technical realisation, and withdraws neither. How the new pages keep the five apart is [above](#five-kinds-of-thing-kept-apart). **Partly done:** the comparison covered the two handbook passages and the view table of ADR-0003. The domain map, the earlier decomposition, [perspectives](../cartography/perspectives.md), the [responsibility mapping](../founding-solution-architecture/domain-responsibility-mapping.md) and [capabilities and realisations](../../architecture/domain/capabilities-and-realisations.md) were not compared row by row with the design of 11 December. The new pages are added beside the domain pages and the map is not redrawn; in which domain Undertaking sits is not stated by any source. **Old words:** stay. | [UK-53](#uk-53-identity-of-an-undertaking), [UK-03](#uk-03-the-mission-engine-and-the-canvas) | Nothing to apply |

#### Checked and found consistent

Looked at for conflict and found none; listed so that the absence is a
finding and not an omission.

- [INV-09](../../architecture/invariants.md#inv-09-outcomes-are-evidence-not-authority), outcomes are evidence, against "Incomplete or misleading specialist reports" and "Work completion versus result acceptance".
- [INV-12](../../architecture/invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step) against arrangement C and "Autonomous does not mean ungoverned."
- [INV-13](../../architecture/invariants.md#inv-13-distribution-confers-no-authority) and "Technical permission does not confer legitimate authority" against "The technical ability to spawn a specialist does not establish authority to delegate arbitrary work or commission additional objectives."
- The handover's "Research and planning are genuine undertakings with objectives of their own" against the research example of section 12.
- The Charter Cartography distinctions, which the commission lists in section 5 to be preserved. They agree in meaning; the differences of wording are UKR-52 and UKR-53.
- The [Charter domain](../../architecture/domain/charter-domain.md)'s "It holds no Goals, Objectives or priorities" against governance influencing "Which objectives may legitimately be pursued": governance limits or informs the choice and does not make it.
- [Coordination semantics](../founding-solution-architecture/coordination-semantics.md#recursive-composition), a hierarchy of Charter packs "expresses tiered governance, practices and constraints", with "No required organisational graph, fixed depth, precedence algorithm or runtime integration is to be inferred", against "Do not presume a rigid inheritance hierarchy or a last-writer-wins override mechanism."
- "Ledger" in the second picture on [logical architecture](../../architecture/candidate-realisations.md#the-design-in-brief) and in the title of D-09, against "Do not prescribe … a dedicated ledger service": the existing uses name a record and an open question about where it lives, not a service.
- [Ways of working](../../operations/ways-of-working.md#tools-coordination-and-traceability), which trace "in proportion to their weight", against section 11.
- [INV-05](../../architecture/invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement) against the debrief's criterion "Git is not the purpose".
- [Behavioural influence](../cartography/behavioural-influence.md): nothing on 11 December redefines guide, signpost, signal or guard.

### Scenario coverage

*The current mapping of the journeys UJ-01 to UJ-17 to Wayfinder's scenarios,
made from the full material, is on
[coordination scenarios](./coordination-scenarios.md). What follows was
written from the debrief's summaries.*

The commission, section 15: "Include representative unsuccessful,
interrupted and uncertain outcomes." "Ensure that the scenarios remain
intelligible outside software development." "Treat the desiderata and
scenarios as architectural reasoning and validation aids, not a mandatory
inventory of implementation features." The debrief asks: "Challenge whether each scenario is necessary, sufficient
and technology-neutral. Include failure and uncertainty, not merely happy
paths." Wayfinder's existing scenarios are the two
[cross-domain walks](../../architecture/domain/scenarios.md) (S1 extracting Charter, S2 a safer
packing line), the twelve [Charter scenarios](../cartography/charter-scenarios.md) (C1 to
C12) and the candidate [acceptance scenarios](../../architecture/acceptance-scenarios.md)
(AS-01 to AS-10).

Only the debrief's one-line summaries of the journeys exist here, so the
challenge below is of the summaries. It cannot say whether a full journey
handles failure well.

#### The journeys UJ01–UJ17

The debrief groups them in six rows. The split into single journeys follows
the order of the phrases in each row and is a reading.

| Journey | Essential behaviour (debrief, section 12) | Existing coverage | Challenge |
|---|---|---|---|
| UJ01 | Simple individual work without scaffolding | **Partly.** AS-07 and [QA-11](../../architecture/quality-attributes.md#qa-11-usability) state the intent; both assume a Mission. | Necessary: it is the base case of proportionate coordination. A happy path as summarised; the failure worth adding is small work that turns out not to be small. |
| UJ02 | Parallel contributions | **Not covered.** | Necessary. Neutral. The summary does not say what happens when two contributions conflict. |
| UJ03 | Shared collaboration without mandatory isolation | **Not covered.** | Necessary as a counterweight to assuming isolation. "Isolation" needs a meaning outside version control to be neutral; two editors on one manuscript would do. |
| UJ04 | Concurrent incorporation protects unrelated work | **Not covered** as a scenario. [QA-05](../../architecture/quality-attributes.md#qa-05-integrity) states the property. | Necessary; a failure-shaped journey. Evidence for it is from one implementation only (the synthesis, question B2). |
| UJ05 | Contradictory research can both be valid | **Not covered** as a scenario. The glossary's Consolidation entry mentions it. | Necessary: it stops incorporation being read as merging. Neutral. |
| UJ06 | Alternative selection distinct from successful assignment | **Not covered.** The glossary mentions a procurement that selects one of several valid contributions. | Necessary. The synthesis warns that selection rests "on constructed scenarios and unsourced illustrations only"; the journey should say what evidence it has. |
| UJ07 | Continue after resource retirement | **Not covered.** | Necessary if dependency continuity is a design concern ([UK-11](#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)). Technology-neutrality is the risk: the cases known are retired Git references. |
| UJ08 | Interrupted incorporation and recovery | **Partly.** AS-04 recovers pending *progression* after an interruption, not an incorporation. | Necessary; a failure path by nature. Not sufficient unless it says who is told and who may proceed ([DA-20](../cartography/questions.md#da-20-failure-and-uncertainty-in-the-interactions)). |
| UJ09 | Dependency disruption and permitted substitution | **Not covered.** | Necessary. Depends on the open meaning of dependency ([UK-13](#retained-open-as-the-debrief-asks)): who permits the substitution is an authority question the summary does not show. |
| UJ10 | Asynchronous authorised decision referral | **Partly.** S1 and S2 show the three-way split; interaction 5 on [interaction semantics](../cartography/interaction-semantics.md) lists the unanswered-referral gap; AS-10 covers deliberating without authorising. | Necessary. Sufficient only if it includes the referral nobody answers. |
| UJ11 | End without fulfilment | **Partly.** S2 ("Termination and fulfilment come apart") and S1 (a research undertaking that shows the course unsuitable). | Necessary; an uncertainty path. Should also cover ending by abandonment, which the commission lists apart from unsuccessful execution. |
| UJ12 | Changed expectations with proportionate reassessment | **Partly.** C10 (a governance revision during an ongoing undertaking) and C11. | Necessary. Covered for changed governance; not for a changed Objective. |
| UJ13 | Separate product and coordination records | **Partly.** AS-06 and coordination semantics on where records are kept. | Useful. Check neutrality: stated for the packing line it is *the attendance sheets are not kept in the machine manual*, which is trivially true. It may be a property of one realisation. |
| UJ14 | Non-VCS coordination | **Partly.** AS-06, INV-05; S2 has no software in it. | Necessary as a neutrality test. Defined by negation; a positive example (a shared document, a wall board) would make it a scenario. |
| UJ15 | Alternative execution arrangements | **Not covered.** | Necessary. Overlaps the new scenarios N3 and N4 below; one set should absorb the other. |
| UJ16 | User-managed placement reconfiguration | **Not covered.** | Possibly not necessary at this level: it reads as an operating procedure of one storage arrangement. Keep it if a non-software case exists. |
| UJ17 | Intelligible partial success across destinations | **Not covered.** | Necessary; failure-shaped. "Destinations" needs a neutral meaning. |

#### New candidate scenarios

These are the nine "emerging scenarios" of the commission's section 15,
which says to "Incorporate and elaborate" them. They are elaborated, with
unsuccessful, interrupted and uncertain outcomes, on
[coordination scenarios](./coordination-scenarios.md); this table is the
first challenge of them, written from the debrief's list before section 15
was held. The debrief lists the same nine under "New candidate scenarios
from today", and the wording in the second column is the debrief's. The ids
N1 to N9 are local to this page and follow the order of both lists.

| Id | Scenario | Existing coverage | Challenge |
|---|---|---|---|
| N1 | Direct editorial correction without Mission scaffolding | **Partly** (AS-07, as UJ01). | Necessary. Overlaps UJ01. Add the uncertainty: the editor finds a correction that changes meaning, which is not theirs to decide. |
| N2 | Structured writing with recipe | **Partly.** AS-01 adds a non-software Mission type by configuration. | Necessary as the reference case for arrangement D. Sufficient only with the recipe's discretion exercised at least once. |
| N3 | Human-led orchestration of same packages | **Not covered.** | Necessary: it shows the same Work Packages under a different arrangement, which is the test of shared semantics. |
| N4 | Autonomous dispatcher without predefined recipe | **Not covered.** | Necessary. The failure paths matter most here: a specialist's report that is incomplete or misleading, and a dispatcher that reaches the edge of its delegated authority. |
| N5 | Progressive elaboration without restart | **Not covered.** | Necessary: it is the direct test of the approved separation. Must show what is *not* duplicated or re-identified. |
| N6 | Interrupted attempt followed by reassignment | **Partly.** AS-04 concerns progression, not an attempt. | Necessary; a failure path. Should include partial results that cannot be transferred. |
| N7 | Contextual governance constraining recipe and direct invocation | **Partly.** C9 (a binding restriction that overrides a desirable approach). | Necessary. Should include the case where governance requires a Mission Type and the operator wanted direct invocation, and a refusal. |
| N8 | Research finding triggering authorised decision or referral | **Partly.** S1; interaction 5. | Necessary. Covered in outline; the new part is the finding that undermines the Objective itself. |
| N9 | Repeated practice codified as reusable recipe | **Not covered.** | Necessary for the learning loop. As summarised it is a happy path; the counter-case is a recipe that does not transfer, since "Repeated use alone does not establish effectiveness, general applicability or normative authority." |

#### What the set lacks

**Proposed here**, from reading the two tables against the commission. None
is added as a scenario by this page. The list was drawn up against the
one-line summaries; whether the elaborated
[coordination scenarios](./coordination-scenarios.md) fill any of these
gaps is said there.

- **Refusal.** The debrief's criterion names "interruption/refusal/recovery". Interruption and recovery have journeys; refusal has none, apart from AS-08, which is about unsupported semantics.
- **An unanswered or contested referral.** Already a recorded gap ([DA-20](../cartography/questions.md#da-20-failure-and-uncertainty-in-the-interactions)).
- **Delegation beyond authority.** A specialist that can spawn further work and may not.
- **Traceability that was too thin.** Every proportionality example shows less record being enough. None shows the case where the retrospective account was needed and was missing.
- **A non-software, non-document case.** Every 11 December example is writing or software. S2 remains the only walk with neither.
- **Recursion.** No journey has a Work Package that becomes an undertaking of its own ([UK-06](#uk-06-recursion)).

Whether any of the journeys or new scenarios becomes a registered acceptance
scenario is the Architect's decision; none is added to the
[register](../../architecture/acceptance-scenarios.md) by this undertaking.

### Review against the debrief's criteria

The ten criteria are those of the debrief's section 13. The second and third
columns were written from the sources, before the sibling pages existed. The
last column was filled in afterwards by reading the finished pages against
each criterion. It is a check by a participant in the undertaking, not a
separate review, and it reads the pages only: nothing was run or rendered.

| Criterion | How the pages are meant to meet it | Residual risk | Checked against the finished pages |
|---|---|---|---|
| "Git is not the purpose" | Concepts are defined without a storage term. Placement is described as roles ("Logical roles may coincide or be distributed"). | The placement roles, lanes and several journeys come from experience with one Git-hosted realisation (UKR-29). They may be realisation properties presented as domain concepts. | **Met for the concepts, weak for placement.** [Undertakings](../../architecture/domain/undertakings-and-coordination.md#objective-and-undertaking) and [work packages](../../architecture/domain/work-packages-and-execution.md#delegation-to-specialists) ("Two kinds of separation") use no storage term, and the lanes figure says a lane is not a branch. [Placement roles](../../architecture/domain/placement-and-lifetimes.md#placement-roles) is stated as roles and now quotes the commission's "Do not assume that every coordination activity uses Git or that coordination records must reside alongside product artefacts." (section 14). The debrief's instances still speak of "A single branch", and the page's own critical review says the three roles cannot be tested from here outside a version-controlled realisation. Every worked example on the five pages is writing or software. |
| "boundaries and lifetimes are independent" | Undertaking identity is separate from the arrangement; Work Package from attempt; attempt from session and environment; the five lifetimes are kept apart. | The five-part lifetime model was found incomplete by the research (UKR-26). Stating independence is easier than saying who answers for continuity. Identity is said to be separate from the arrangement, and nothing says what the identity consists in ([UK-53](#uk-53-identity-of-an-undertaking)). | **Met as stated.** [What the refinement changes for Mission](../../architecture/domain/undertakings-and-coordination.md) and [progressive elaboration](../../architecture/domain/undertakings-and-coordination.md#progressive-formalisation); [execution attempts](../../architecture/domain/work-packages-and-execution.md#execution-attempt) and the [eight distinctions](../../architecture/domain/work-packages-and-execution.md#three-things-kept-apart); [independent lifetimes](../../architecture/domain/placement-and-lifetimes.md#custody-and-continued-availability), which sets research and direction side by side. Left open on the pages themselves: whether one Undertaking may have several arrangements at once ([UK-21](#uk-21-one-undertaking-under-several-arrangements)), and who owes continuity. |
| "scenarios avoid irrelevant mandatory machinery" | Arrangement A and the typographical example need no specification, plan or approval artefact. Information categories are "not mandatory fields or documents". | The opposite error has no scenario: too little record when an account is needed. A reader may also take the eleven concepts as eleven required records. The guardrail against records has no stated limit, although several guarantees need a durable identifier ([UK-54](#uk-54-the-limit-of-not-a-record-or-entity)). | **Met, with one shortfall.** [The typo example](../../architecture/domain/decisions-and-operational-history.md) and [prospective and retrospective information](../../architecture/domain/decisions-and-operational-history.md); [what the relationships are not](../../architecture/domain/undertakings-and-coordination.md); the note above the [six scenarios](../../context/methodology-in-practice.md#six-scenarios). Shortfall: the six scenarios are all written to one nine-row form. The page says the rows are not mandatory fields, but the form is the first thing a reader would copy. The too-thin-record case is named in a critical review ("Minimal records fail silently"). [Coordination scenarios](./coordination-scenarios.md), added after this row was first written, uses one six-part form for its nine stories and says in its warning that nothing drawn is required; the same caution about a copied form applies. Its N5 reaches the too-thin record as an uncertain outcome of a story about elaboration; no scenario is built around it, and the *governance* reviewer asks for one ([critical review](./untangled-kitty-critical-review.md#readiness-for-a-capability-assessment)). The verdict is unchanged. |
| "facts, assessments, decisions and outcomes remain distinct" | The research example separates the finding, the assessment of its implications, the authority to adapt, the referral and the decision. "A referral is not approval." | Result, outcome and contribution are near-synonyms (UKR-16). Fulfilment is still either a fact or a decision (DA-10). | **Met.** The seven-row table under [Decisions](../../architecture/domain/decisions-and-operational-history.md#decisions-and-referrals) and the notes on Figure 11; [six endings that are not the same](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows). The same residual risk stands and the pages say so: Result, Contribution and Outcome are left unmerged, and who establishes each ending is "Open" in five of six rows ([UK-31](#uk-31-who-establishes-the-endings-of-work)). |
| "dependency continuity is preserved" | Dependency meanings are distinguished; a dependency may be on findings and not on a package's completion; substitution or renegotiation may suffice. | Its standing: a research hypothesis, stated by the commission as an intended guarantee (UKR-26). No party is named who owes the continuity. | **Met as direction and as a distinction; who owes it is open.** [Dependencies and contributions](../../architecture/domain/work-packages-and-execution.md#dependencies); [what the research supports, and what 11 December adds](../../architecture/domain/placement-and-lifetimes.md). The placement page "records the guarantee as the Architect's direction and catalogues nothing". The commission's sentence, "Preserve and reconcile the earlier findings concerning independent lifetimes and execution arrangements." (section 13), asks for preservation and reconciliation. Section 14 goes further and states the guarantee: "The intended guarantee is continuity of required availability, not indefinite retention of every original resource." The placement page now records that as the Architect's direction. No owner is named by either source, section 18 keeps "Dependency satisfaction, substitution and continued availability" open, and the page names none. So the criterion is met as direction recorded and as a distinction kept; a guarantee that someone answers for is not yet described ([UK-11](#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)). |
| "interruption/refusal/recovery are intelligible" | Interruption does not end the intended work; partial results may transfer; partial success across destinations "must be intelligible". | Refusal is not elaborated on 11 December at all. What happens next after a failure is the least-stated aspect of the existing interactions too. | **Partly met. Refusal is not met ([limits](#limits-of-this-reconciliation)).** Interruption: [execution attempts](../../architecture/domain/work-packages-and-execution.md#execution-attempt). Partial success and retries: [placement](../../architecture/domain/placement-and-lifetimes.md#partial-success-reconciliation-and-recovery). Recovery appears only as a label in Figure 6 and as unnamed "upgrade and recovery guarantees". Refusal has no stated semantics on any page: [work packages and execution](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows), added after this row was first written, sets out what earlier pages hold and proposes none, and [coordination scenarios](./coordination-scenarios.md) has a refusal in one scenario and marks what follows as open. Each of its nine scenarios has an unsuccessful, interrupted or uncertain outcome, so interruption is now walked (N6, and N3 for an interrupted coordinator); recovery is still not. Refusal is asked as [UK-66](#uk-66-refusal-and-work-silently-dropped). Besides those there is a question on [methodology in practice](../../context/methodology-in-practice.md#4-can-explicit-contracts-support-independent-actors) ([UK-46](#uk-46-an-incomplete-or-contradictory-contract)). The verdict is unchanged. |
| "Charter and organisation authority are explicit" | The three-way split of section 5; "Technical permission is not legitimate authority"; spawning a specialist confers no authority to delegate. | The split is stated, not operationalised: how a coordinating agent learns the limits of its delegated authority is not described anywhere. | **Met.** [Three responsibilities, kept apart](../../architecture/domain/contextual-governance.md#three-responsibilities) with a worked case; "Capability is not authority" under [dispatcher and specialists](../../architecture/domain/work-packages-and-execution.md#delegation-to-specialists); the "Who can produce it" column under [Decisions](../../architecture/domain/decisions-and-operational-history.md#decisions-and-referrals). The residual risk stands unchanged, and one more is named on the page: a scope says where guidance applies, not who had standing to state it. |
| "contracts specify intent, responsibility, guarantees and uncertainty" | The pages list guarantees "to establish in later capability assessment" and do not claim them. | No collaboration contract is written on 11 December in the form [interaction semantics](../cartography/interaction-semantics.md) uses. The eight existing interactions are not yet re-read for Undertaking (UKR-32, UKR-33). | **Partly met; was not met when this row was first written. The re-reading of the existing interactions is still unfinished ([limits](#limits-of-this-reconciliation)).** The [collaboration view](./capability-and-collaboration-views.md#collaboration-view), added since, lists twenty-one candidate interactions with the kind, the parties and the meaning of each, [what each promises and does not](./capability-and-collaboration-views.md#what-is-promised-and-what-is-not), and what is unresolved. That covers intent and uncertainty. For delivery, durability and ordering its answer for every row is "**not established**", and responsibility rests on questions that are open ([UK-29](#uk-29-responsible-actor-delegation-and-reassignment), [UK-62](#uk-62-who-consults-charter-and-the-organisational-domain-and-who-tells-events)). It is a view with open points named, as the commission's section 16 asks, and not a set of contracts. What follows is the earlier finding, which still holds for the other pages. Three pages end with guarantees to establish ([work](../../architecture/domain/guarantees.md#the-four-guarantees), [decisions](../../architecture/domain/guarantees.md#the-four-guarantees), [placement](../../architecture/domain/guarantees.md#the-four-guarantees)); undertakings and contextual governance have no such list. No page writes a contract with intent, responsibility, guarantees and uncertainty for any exchange, and the existing interactions were not re-read. What exists is a list of questions a contract would have to answer. |
| "existing capability mapping is not presumed" | Statements about Core and Kitty Events carry **Architect's report (not verified)**. No page maps a concept to a repository. | Familiar names (Mission, Work Package, lane, Events, Governed Operation) invite the mapping. UKR-22 and UKR-23 exist to resist it. | **Met.** The reports are marked under [progression](../../architecture/domain/work-packages-and-execution.md) and [operational events](../../architecture/domain/decisions-and-operational-history.md). Two places cite an existing implementation at a pinned commit, both marked as evidence and not assessed: the override mechanism on [contextual governance](../../architecture/domain/contextual-governance.md) and the lane branch on [work packages](../../architecture/domain/work-packages-and-execution.md#decomposition-and-execution-arrangement). Figure 12 keeps the debrief's box "Events capability" and caption "Candidate reuse of Kitty Events"; the page warns against reading it as a component. |
| "open questions do not become speculative implementation" | Open items are listed as questions with options; no state machine, event catalogue, dependency ontology or lifecycle is introduced. | A recommendation marked **Proposed here** can be read as a decision. Each is labelled and none is applied to a normative page. | **Met, with three places to watch.** No page introduces a state, transition, event, record or service. (1) Undertakings adopts the debrief's naming of B, C and D as Missions as its working reading while UK-01 is open, and its table of what changed reads small, directly invoked work as an Undertaking under direct invocation. That reading presupposes part of an answer to UK-02; the page now marks it **Proposed here** and leaves UK-02 open. (2) The table of [six endings](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows) assigns each ending a subject; it is marked a reading, and it is the nearest thing on the pages to a state list. (3) The candidate test for "operationally significant" on the decisions page is a suggestion and says so. |

### How the question register was built

The first pass numbered its questions as they arose and grouped them by the
page that raised them. The reconciliation commission asked for them to be
grouped into decision topics with alternatives and consequences (section 7);
the [questions for the Architect](#questions-for-the-architect) are now so
grouped, and every id is kept. The first pass's own account of how the
register grew, and its list of the most consequential questions, follow
unchanged except that the list's heading is now a line of text.


`UK-01` onwards are local to this undertaking. They are separate from the
domain questions (`DA-`) and the open decisions (`D-`); where a question is
the same as one of those, it says so and does not replace it. A line
beginning **Recommendation** is **Proposed here** and nothing more.

`UK-01` to `UK-20` were written from the sources. `UK-21` onwards were raised
by the writers of the sibling pages; where a writer's question was the same
as an earlier one it was folded into that entry, which then says so. The
sibling pages list the same questions under their own Open questions
sections. `UK-52` to `UK-55` were added after an adversarial review of the
pages, which found them unasked. `UK-56` was added when sections 14 to 21 of
the commission were taken up; `UK-11`, `UK-12`, `UK-16`, `UK-18` and `UK-52`
were reworded then. `UK-57` to `UK-70` were added from the
[critical review](./untangled-kitty-critical-review.md#proposed-new-or-sharpened-questions-for-the-architect)
and from the writers of the
[capability and collaboration views](./capability-and-collaboration-views.md)
and the [coordination scenarios](./coordination-scenarios.md). Where one of
their proposals sharpens an earlier question, that entry has a paragraph
beginning **Sharpened by**. Where a reviewer rejects a recommendation made
here, the entry has a line beginning **Challenged in the critical review**;
the recommendation is left as it was and the disagreement stands for the
Architect. The four reviewers are named by lens, as on that page: *domain*,
*governance*, *practice* and *guarantees*. The numbers are identifiers, not
an order of importance.

The commission, section 18, on questions like these: "Document the current
understanding and outstanding questions." "Do not block formalisation of the
established conceptual direction merely because these areas remain open."
"Equally, do not silently resolve consequential architectural questions
without appropriate authority."

**The list of the most consequential questions, as the first pass left it.**

Hidden Treasure, when commissioned, is to assess existing capabilities
against this reference. These ten decide what the reference says at the
points an assessment would test first. The selection and the order are the
preparing agent's judgement, **Proposed here**. They are not the Architect's
ranking and not the reviewers'.

| Id | Why an assessment needs it |
|---|---|
| [UK-53](#uk-53-identity-of-an-undertaking) | The approved separation is of "undertaking identity" from the arrangement. An assessor cannot look for that identity without knowing what makes an Undertaking the same one, and which domain holds it. All four reviewers raise it. |
| [UK-57](#uk-57-who-answers-for-an-undertaking) | No party is named who answers for an Undertaking as a whole. Without one an assessment cannot say whether an existing capability places accountability rightly above the Work Package. |
| [UK-01](#uk-01-what-makes-an-arrangement-a-mission) | Without it, "Mission coordination" has no edge: an assessor cannot say which existing behaviour is a Mission and which is direct invocation. Two reviewers say the distinction does not hold as drawn. |
| [UK-02](#uk-02-governed-operation) | Whether a Governed Operation is an arrangement, an occurrence or the work decides what the existing tool's "Op" would be compared with. Read with UK-01: if the two are regions of one set of dimensions, both questions change. |
| [UK-54](#uk-54-the-limit-of-not-a-record-or-entity) | Whether anything durable is implied by the concepts decides whether an assessment may look for a carrier of identity and history at all. |
| [UK-55](#uk-55-shared-work-package-semantics-property-by-property) | "Direct operation equivalence requires verification": equivalence of what, exactly. Which properties of a Work Package are the same under every arrangement, and which are relative to the arrangement. It takes in UK-09. |
| [UK-05](#uk-05-mission-type-mission-definition-and-work-without-a-recipe) | Where the lifecycle of a Work Package comes from when there is no Mission Type. |
| [UK-10](#uk-10-authoritative-history-and-the-five-responsibilities) | Whether INV-03 means that the record prevails, that it suffices to reconstruct, or that gaps in it can be detected. They are different guarantees to look for, and the assessment has to be told which. |
| [UK-68](#uk-68-the-form-of-a-guarantee) | A guarantee is assessable only when it says who owes it, to whom, when it is discharged and what follows when it cannot be met. It carries the owner question of [UK-11](#uk-11-standing-of-independent-lifetimes-and-dependency-continuity) for continuity of required availability. |
| [UK-60](#uk-60-governance-failure-paths-and-derogation) | What a governance failure is. Without it an assessment could find an override, a bypass or a silent default and have no criterion for calling it right or wrong. |

**What changed, and why.** The list had eight entries before the
[critical review](./untangled-kitty-critical-review.md). Four are added. UK-60 is added because the
*governance* reviewer found that no governance failure path was on the list.
UK-68 is added because the *guarantees* reviewer found that the guarantees
name no obligor. UK-57 is added because *governance* and *domain* each found
no party answering for an Undertaking. UK-54 is added because three
reviewers say identity and history are promised without a carrier. Two are
removed to keep the list to ten. UK-03 is removed because this page's own
recommendation for it is to decide after the assessment. UK-11 is removed as
a row because its open part, who owes continuity, is now asked in general
form by UK-68; UK-11 itself stands. UK-10 stays, and its reason is reworded:
the *guarantees* reviewer says it must be decided before the assessment, and
this page's recommendation under UK-10 still says after. Both are shown
there. UK-01 and UK-02 stay as two rows, although *domain* and *practice*
say that the distinction between Mission and Governed Operation does not
hold as drawn; if the Architect agrees, the two become one question about
the dimensions of coordination. UK-53 is moved to the top because all four
reviewers reached it independently. Left out, and argued for by a reviewer:
concurrency of attempts ([UK-63](#uk-63-concurrent-attempts-and-who-holds-work-between-attempts),
*guarantees*) and the single questions UK-23, UK-26, UK-27, UK-29, UK-34,
UK-35 and UK-36 (*governance*), which UK-60 gathers and does not replace.

Two further questions are conditions of the whole, not points of design, and
are left out of the ten for that reason only:
[UK-12](#uk-12-material-not-received) (the Switchyard findings and the full
journeys, desiderata and invariants are the acceptance material an
assessment would use) and
[UK-52](#uk-52-how-far-the-approval-of-11-december-extends) (which statements
of the reference are the approved conceptual direction and which are
inferred consequences). [UK-09](#uk-09-shared-progression-and-the-semantic-floor)
stands; for this list it is carried by UK-55. What the list means for
commissioning is under
[readiness for a capability assessment](#readiness-for-a-capability-assessment).

## Traceability

- [Reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md), section 2 for the [current understanding](#current-understanding) and the settled part of each decision topic; section 3 for OCDD; section 5 for the analysis of guarantees under UK-68 and UK-38; sections 1, 6 and 9 for the reorganisation of this page; section 7 for the decision topics and standings; section 8 for how reviewer challenges are kept.
- [Baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md) of 11 December 2026: section 1 for the decision on Undertaking under [current understanding](#current-understanding), [undertaking identity](#undertaking-identity), UK-53 and UK-54; section 2 for modelling restraint, whose home is the [handbook](../../handbook/design-from-the-problem.md#modelling-restraint); section 4 for the [architectural worklist](#architectural-worklist) and the [findings that depend on an unresolved interpretation](#findings-that-depend-on-an-unresolved-interpretation); section 5 for [what comes next](#what-comes-next) and [readiness](#readiness-for-a-capability-assessment). It marks no page approved.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md), supplied by the Architect on 11 December 2026 as agreed design direction and candidate criteria: for [what the acceptance material adds](#what-the-acceptance-material-adds), the paragraphs beginning "Refined by the acceptance material" in six decision topics, UK-12, UK-38, the [differences from the debrief's summaries](#how-the-debriefs-summaries-differ-from-the-full-material) and [readiness](#readiness-for-a-capability-assessment). The Architect's sentence on its standing is quoted on the source record. The sentence on the standing of the Switchyard findings was given in the same instruction of 11 December 2026 and is quoted under UK-12; the source record carries the material's own line on Switchyard, not that sentence.
- [Historical Calcification companion](../../context/architect-direction-2026-12-11-historical-calcification.md), applied to this page: dated qualifications replaced by current statements, the first pass moved out of the principal path and kept as a record.
- The first pass, below, is traced as it was.
- [Commission](../../context/architect-direction-2026-12-11-untangled-kitty.md), sections 1 to 3 (objective, intent, reconciliation method), and sections 4 to 13 for the statements set against existing pages. Sections 13 and 14 for the Architect's direction on independent lifetimes and placement; section 15 for the scenarios and the qualifier "where available"; section 16 for the views in the section-by-section table; section 17 for UK-52; section 18 for the outstanding questions and UK-56; section 19 for what comes next; section 20 for scope and authority; section 21 for the outcome; the guiding principle and the first supplied diagram. The commission first arrived cut off at section 14, twice; this page was first written from sections 1 to 13 and the debrief, and sections 14 to 21 were taken up after the full text arrived.
- [Design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md), written by an adviser and supplied by the Architect: the cover, for its standing; executive finding; sections 2, 4, 8 and 10 for the statements quoted in the register; section 12 (scenario coverage); section 13 (the five kinds of thing to keep apart, review criteria, outstanding questions); section 14 (what comes next, Figure 14).
- [Supplementary commission](../../context/architect-direction-2026-12-11-ocdd.md), sections 1 to 3, 6, 7, 8D and 11, and the [methodology debrief](../../context/design-debrief-2026-12-11-ocdd.md), sections 01 and 04, for the methodology rows and questions; otherwise by reference to [methodology](../../context/methodology.md).
- The sibling pages of this undertaking, read in full for the review table and for `UKR-36` and `UK-21` onwards: the first five domain pages in the [reading map](#reading-map), [methodology](../../context/methodology.md) and [methodology in practice](../../context/methodology-in-practice.md).
- Existing pages read for `UKR-36` onwards, beyond those below: [operational coordination](../../architecture/domain/operational-coordination.md), [collaborative execution](../../architecture/domain/collaborative-execution.md), [organisational domain](../../architecture/domain/organisational-domain.md), [operational awareness](../../architecture/domain/operational-awareness.md), [chain of accountability](../cartography/chain-of-accountability.md), [Charter domain](../../architecture/domain/charter-domain.md), [Charter's collaboration contracts](../cartography/charter-collaboration.md), [quality attributes](../../architecture/quality-attributes.md), [vision](../../context/vision.md), [principles](../../context/principles.md), [research programme](../../plans/research-programme.md) and [ways of working](../../operations/ways-of-working.md).
- Existing pages read for the register: the [glossary](../../context/glossary.md); the [domain pages](../../architecture/domain/README.md), their [reconciliation](../cartography/reconciliation.md), [questions](../cartography/questions.md), [catalogue](../../architecture/domain/collaboration-catalogue.md), [interaction semantics](../cartography/interaction-semantics.md), [capabilities](../../architecture/domain/capabilities-and-realisations.md) and [scenarios](../../architecture/domain/scenarios.md); [coordination semantics](../founding-solution-architecture/coordination-semantics.md); [logical architecture](../../architecture/logical-architecture.md); the [Mission Coordination canvas](../founding-solution-architecture/contexts/mission-coordination.md); [invariants](../../architecture/invariants.md); [acceptance scenarios](../../architecture/acceptance-scenarios.md); the [decision records](../../adr/README.md); [open decisions](../../plans/open-decisions.md); [distinctions](../../handbook/distinctions.md); [evolutionary assessment](../../handbook/evolutionary-assessment.md); and, for `UKR-63` only, [design from the problem](../../handbook/design-from-the-problem.md) and the view table of [ADR-0003](../../adr/0003-wayfinder-scope-authority-and-views.md).
- A review of the pages on 2026-12-11 by a reviewer who wrote none of them, whose findings led to the [limits](#limits-of-this-reconciliation), the "Applied on this branch" column, `UKR-63` and `UK-52` to `UK-55`.
- The [critical review](./untangled-kitty-critical-review.md), for `UK-57` to `UK-70`, the paragraphs beginning "Sharpened by the critical review", the lines beginning "Challenged in the critical review", the revised list of most consequential questions and the reviewers' part of the readiness section. The reviewers' reports are not in this repository; that page is the record of them.
- [Capability and collaboration views](./capability-and-collaboration-views.md) and [coordination scenarios](./coordination-scenarios.md), read for the two rows of the review table that changed and for the questions their writers proposed (`UK-58`, `UK-62`, `UK-63`, `UK-65`, `UK-66`, `UK-67`, and the sharpening of `UK-16`, `UK-21`, `UK-29` and `UK-31`).
- The handover of [7 December](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 3.1 to 3.7, and the [response](../../context/architect-response-2026-12-07-cartography-and-independent-lives.md) of the same day, for the earlier confirmed wordings.
- Research evidence, cited and not relied on as guidance: the [Independent Lives synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md), sections 9 and 10.
- Repository searches behind "not in Wayfinder", run on 2026-12-11 over all Markdown files: `UJ` followed by two digits; `D01` to `D27`; `I01` to `I08`; "Switchyard"; "Hidden Treasure"; "user journey"; "desiderat".
