---
title: Objective & Collaboration-Driven Development (OCDD)
description: OCDD, Wayfinder's approved principal methodology - definition, seven principles, relation to other approaches and the architecture, application to Wayfinder, limits.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Context
kind: Explanation
tags: [untangled-kitty, ocdd, methodology, historical-calcification, candidate]
audience:
  - profile: innocent-bystander
    guidance_text: Start here to learn how the people and agents behind Wayfinder work together. The words box and the first three sections need no prior knowledge.
  - profile: software-engineer
    guidance_text: OCDD does not replace specifications, behavioural examples or tests. Read the section on other approaches, then the mapping to the architecture.
  - profile: kitty-maintainer
    guidance_text: The initiatives and convergence sections say what is and is not implied for existing components. Nothing here changes release or recovery guarantees.
  - profile: architect
    guidance_text: The decision and the working definition are quoted from your commissions. The elaborations, illustrations and open questions are for you to confirm or correct.
related:
  - context/methodology-in-practice
  - context/vision
  - context/sense-making-meta-model
  - context/principles
  - operations/ways-of-working
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
  - handbook/evolutionary-assessment
  - handbook/failure-patterns
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: The reconciliation commission, which restates OCDD as the approved principal methodology and asks that it be applied to the reconciliation itself.
  - ref: context/architect-direction-2026-12-11-ocdd
    note: The supplementary commission that approves the name and principal methodological direction and gives the current working definition.
  - ref: context/design-debrief-2026-12-11-ocdd
    note: The methodology debrief, written by an adviser, that the commission names as its primary source.
  - context/architect-direction-2026-12-14-cartographers-compass
---

# Objective & Collaboration-Driven Development (OCDD)

How the people and agents who develop the Spec Kitty ecosystem intend to work
together: agree what is sought, agree what each may expect of the others, and
leave the manner of doing the work to those who do it.

> [!NOTE]
> **Standing.** OCDD is the approved principal methodology. The Architect
> approved it on 11 December 2026 ("The Architect approves Objective &
> Collaboration-Driven Development (OCDD) as the principal methodology of
> Wayfinder.",
> [supplementary commission](./architect-direction-2026-12-11-ocdd.md#1-architectural-and-methodological-decision),
> section 1) and restated it the same day as the methodology that governs
> the reconciliation of Wayfinder itself
> ([reconciliation commission](./architect-direction-2026-12-11-untangled-kitty-reconciliation.md#3-ocdd),
> section 3). The definition below is the current working definition; the
> commission does not call it approved, and what would settle it is open
> ([UK-44](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-44-settling-or-revising-the-working-definition)).
> This page is a draft and has not been approved.
>
> Three marks are used below. **Architect's direction (2026-12-11)** is a
> commission's own words. **Debrief (primary source named by the
> commission)** is the wording of the
> [methodology debrief](./design-debrief-2026-12-11-ocdd.md): an adviser
> wrote it, and the Architect supplied it as "the primary source for the
> definition, principles and intended relationships", so it is the source to
> work from and not the Architect speaking. **Proposed here** is an
> illustration or reading by this page.

OCDD in one paragraph, as the Architect restated it (reconciliation
commission, section 3): it is "objective-driven, contract-first, contextually
governed, actor-centric, proportionately coordinated, evidence-informed and
evolutionary". "Specifications, tests, behavioural examples and recipes are
useful instruments, not universally mandatory organising mechanisms."
"Wayfinder is both guiding reference and living demonstration." And: "Apply
OCDD to this reconciliation itself"
([below](#applying-ocdd-to-the-way-we-evolve-ocdd)).

Words used on this page:

| Word | Meaning here |
|---|---|
| Commission | A written instruction from the Architect for a piece of work, kept unchanged as a source record. Four were given on 11 December 2026: the [primary commission](./architect-direction-2026-12-11-untangled-kitty.md) on the architecture (Untangled Kitty), the [supplementary commission](./architect-direction-2026-12-11-ocdd.md) on OCDD, the [reconciliation commission](./architect-direction-2026-12-11-untangled-kitty-reconciliation.md) and the [Historical Calcification commission](./architect-direction-2026-12-11-historical-calcification.md). "The commission" below means the supplementary one. |
| Debrief | A design summary written by an adviser and attached to a commission. "The debrief" below means the [methodology debrief](./design-debrief-2026-12-11-ocdd.md). |
| Undertaking | The pursuit of an objective within an established scope ([glossary](./glossary.md#coordination); [baseline instruction](./architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking)). |
| Work Package | A coherent unit of intended work, distinct from any attempt to carry it out ([glossary](./glossary.md#coordination)). |
| Charter | The part of the ecosystem that determines which guidance and governance apply to a piece of work ([glossary](./glossary.md#charter-and-its-content)). |
| Mission Type | Reusable coordination knowledge, such as a recipe; not a prerequisite for an Undertaking ([glossary](./glossary.md#coordination)). |

## The definition, read slowly

The current working definition, from the commission (section 2):

> Objective & Collaboration-Driven Development is an approach to purposeful
> development in which heterogeneous actors collaborate towards shared
> objectives, guided by contextual governance, explicit collaboration
> contracts and delegated decision authority, whilst retaining discretion
> over the manner of fulfilment.

The readings in the right-hand column are **proposed here**.

| Phrase | Plain reading |
|---|---|
| "purposeful development" | Work that is meant to bring something about. Software is one case, not the only one. |
| "heterogeneous actors" | People, software agents and deterministic tools, each able to do different things. |
| "collaborate towards shared objectives" | They work on the same intended outcome, and know what it is. |
| "contextual governance" | The principles, values and constraints that apply depend on where and for whom the work is done. |
| "explicit collaboration contracts" | What each party may expect of the others is stated, not assumed. |
| "delegated decision authority" | Who may decide what has been allocated by someone entitled to allocate it. |
| "discretion over the manner of fulfilment" | Within those limits, the actor doing the work chooses how. |

The commission closes with a three-line guiding principle, which the debrief
repeats (page 1):

> Be deliberate about intent.
> Be explicit about expectations.
> Be flexible about execution.

A reading, **proposed here**: the three lines correspond to objectives,
collaboration contracts and actor discretion. They sit beside the ecosystem's
existing motto, "Coordinate through contracts. Collaborate through events.
Specialise through configuration." ([vision](./vision.md)); the commission
does not replace it. How the two relate is open
([UK-43](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-43-the-motto-and-the-guiding-principle)).

## Rationale and history

**Architect's direction (2026-12-11)**, commission section 1. The name
"reflects an important development in our understanding of the ecosystem we
are designing": "We are not exclusively constructing a spec-driven
development ecosystem, nor an ecosystem specifically concerned with
AI-assisted software development." And: "Software development is our
principal proving ground, but the underlying principles are applicable to
other purposeful undertakings."

The [vision](./vision.md) already says the product is not only for software:
"Software development is one supported application. It does not define the
domain." The commission's rationale is consistent with that (a reading,
**proposed here**). The vision's sentence is about the product, not about a
method of working.

**How this changed.** OCDD was named and approved on 11 December 2026.
Before that date no Wayfinder page names a methodology; source records from
before it are not rewritten to suggest otherwise. The commission speaks of
"the ecosystem's earlier spec-driven development orientation" (section 8D)
and asks that historical descriptions of it be preserved "where they remain
relevant to its evolution". Wayfinder's own earlier pages do not use the
phrase "spec-driven"; the commission is this page's source for that
description. Specifications remain an instrument OCDD can use (see
[Relationship to other approaches](#relationship-to-other-approaches)).

## The seven principles

The commission lists seven supporting principles and directs: "These
principles should be elaborated and illustrated, not converted into a
mandatory procedural checklist." It adds: "The methodology deliberately
preserves room for contextual judgement." (section 2). The debrief says the
same more sharply (section 02): "Do not convert these principles into a
compulsory checklist, a new approval gate or a universal workflow."

So nobody is asked to show adherence to seven items. A principle is something
to reason with when deciding how to do a piece of work.

The seven names are settled: the Architect restated them on 11 December as
the characteristics of the approved methodology. The table quotes two glosses
of each. The second column is the **Architect's direction (2026-12-11)**. The
third is the **debrief (primary source named by the commission)**, section
01. The two differ in emphasis; which gloss is the working one is open
([UK-42](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-42-which-wording-of-each-principle)).

| Principle | Commission, section 2 | Debrief, "Practical meaning" |
|---|---|---|
| Objective-driven | "establish intent, purpose and desired outcomes." | "Establish purpose and verifiable outcomes; distinguish objective, undertaking and coordination." |
| Contract-first | "establish collaboration expectations, responsibilities, boundaries and guarantees." | "Clarify expectations, responsibilities, boundaries, guarantees and failure semantics." |
| Contextually governed | "apply relevant principles, values, constraints and ways of working." | "Resolve relevant Charter principles, values and constraints; distinguish advice, obligation and enforcement." |
| Actor-centric | "leverage appropriate competencies, judgement and delegated authority." | "Use human, agent and deterministic capabilities appropriately; distinguish role, profile, authority and technical permission." |
| Proportionately coordinated | "organise work according to the actual needs of the undertaking." | "Select direct, human-led, autonomous or recipe-informed coordination according to need." |
| Evidence-informed | "assess outcomes, preserve accountability and learn from experience." | "Assess outcomes and record consequential decisions; preserve provenance and distinguish historical evidence from current applicability." |
| Evolutionary | "adapt both the product architecture and the ways of working." | "Learn from practice, codify useful recipes and adapt product and production architecture. Preserve understanding and guarantees rather than sunk code." |

The elaborations and illustrations below are **proposed here**, except where
the debrief is quoted.

### Objective-driven

Work starts from what is sought and how one would know it had been achieved.
The objective, the commitment to pursue it (the Undertaking) and the way the
pursuit is organised are three different things; changing the third does not
change the first two.
*Illustration.* "Readers can find the methodology from the README" is an
objective. "Add a link in the second paragraph" is one way of meeting it. An
actor given only the second cannot tell whether a better way exists.

### Contract-first

Before actors depend on one another, they establish what each may rely on:
who is responsible for what, where the boundaries are, what is guaranteed,
and what happens when something fails. A contract here is a stated
expectation. It is not necessarily a schema, an interface file or a legal
document.
*Illustration.* A writer commissioned to draft one page is told which file is
theirs, which sources govern, and what to hand back. The writer can then work
without asking permission at each step, and the commissioner knows what to
expect.

### Contextually governed

The governance that applies is worked out for the context of the work. It is
not one fixed rulebook, and it is not attached only to the actor. Three
things are kept apart: advice, obligation and enforcement
([contextual governance](../architecture/domain/contextual-governance.md)).
*Illustration.* The same editing agent works in two repositories. In one, a
house style is advice. In the other, a regulated one, a named reviewer must
authorise publication. The agent is the same; the applicable governance is
not.

### Actor-centric

Work is given to actors who are able to do it, and their judgement is used.
Four things are kept apart: the role an actor fills, the profile that
describes it, the decision authority it has been given, and what the tooling
technically allows it to do.

The debrief, under "Discretion is not absence of governance" (section 01):
"An actor can choose a sensible approach within delegated authority. Binding
constraints still apply. Findings do not automatically authorise a change of
objective; consequential decisions may require referral. Technical permission
is not legitimate authority." The ratified ways of working already hold the
last point: "Legitimate authority is recorded there. It is not inferred from
technical permissions."
([ways of working](../operations/ways-of-working.md#authority-and-participation)).

*Illustration.* An agent with write access to a repository is technically
able to merge. Whether it may merge depends on an explicit instruction from
someone authorised to give it.

### Proportionately coordinated

The amount of organisation matches what the undertaking needs. The debrief,
under "Proportionate formalisation" (section 01): "A small editorial
correction may require only a direct Work Package invocation. A regulated
release may require explicit assessments and authorisations. The methodology
does not mandate equal administrative effort for both."

Coordination is chosen along several lines that vary independently: what
coordination knowledge is used, who coordinates, how far ahead the work is planned, how it is decomposed and
orchestrated, how much concurrency and isolation it needs, and how much
formality, durability and traceability. Direct invocation, human-led
coordination, autonomous coordination without a recipe and recipe-informed
coordination are recognisable combinations, not a menu of four modes.
Mission and Governed Operation are useful names for some of them, not a
classification every arrangement must fit (Architect's direction,
reconciliation commission, section 2). Their precise definitions are open
([UK-01](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission),
[UK-02](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-02-governed-operation)).
*How this changed:* the first sources named the arrangements variously as
"coordination" or "Mission"; the 11 December reconciliation commission
settles that no binary classification is imposed.

### Evidence-informed

Outcomes are assessed against the objective. Decisions that matter are
recorded with their reasons and sources. Evidence about how something was is
kept apart from a claim that it still applies.

*Illustration,* the debrief's own (section 02, "Example: architectural
research"): "Commission a researcher to investigate a hypothesis. Establish
the objective, evidential standards, resources, authority and expected
result. Leave the investigative route and conclusion to the researcher. If
the hypothesis is unsupported, preserve that finding; refer changes of
direction outside delegated authority."

### Evolutionary

Both the product and the way of producing it are expected to change with
experience. A collaboration that works repeatedly may be written down as
reusable coordination knowledge. What is preserved is understanding and
guarantees, not code for its own sake.
*Illustration.* After several similar documentation undertakings, the
arrangement that worked is described so that the next one can start from it.
The description is offered; it is not imposed on undertakings it does not
suit. The debrief's caution applies (section 02): "Repetition alone does not
establish effectiveness or normative authority."

Six fuller scenarios, from a direct editorial correction to a regulated
release, are on [OCDD in practice](./methodology-in-practice.md#six-scenarios).

## Relationship to other approaches

**Architect's direction (2026-12-11)**, commission section 4: "OCDD is an
organising philosophy that may employ these approaches where they contribute
to the intended outcome." The commission directs: "Use the comparisons in the
attached debrief as a starting point."

The table below is that starting point: the **debrief (primary source named
by the commission)**, section 02, quoted. The debrief gives its own caveat:
the comparisons "are working descriptions of emphasis, not exhaustive
definitions or externally researched claims." They are not a survey of the
literature on any of these approaches, and practitioners of each would
describe their practice more fully.

| Approach | Relationship to OCDD (debrief section 02, quoted) |
|---|---|
| Spec-driven development | "Explicit specifications guide development. Use them where ambiguity, risk or coordination warrants them; do not make exhaustive specification a prerequisite for all work." |
| Behaviour-driven development | "Shared understanding of desired behaviour, often through examples. Useful for meaningful behavioural guarantees, without prescribing every actor action." |
| Test-driven development | "Tests guide implementation and feedback. Preserve the purpose of the practice rather than manufacturing red/green history." |
| Contract-first development | "Clarifies expectations and guarantees at collaboration boundaries; a central supporting principle." |
| Objective-driven development | "Establishes intended outcomes and delegates pursuit; a central supporting principle." |
| OCDD | "Organises development around shared objectives and collaboration among capable, contextually governed actors. Can employ all the above practices." |

The Architect restated the point when approving OCDD as the principal
methodology: "Specifications, tests, behavioural examples and recipes are
useful instruments, not universally mandatory organising mechanisms"
(reconciliation commission, section 3). The supplementary commission gives
one sentence on each of the five approaches in the same sense (section 4).
Three points follow.

- **They are instruments, not alternatives to choose between.** "It is not necessary to
  reject specifications, behavioural examples, tests, reusable recipes or
  established engineering practices. Their usefulness depends on context."
  An undertaking conducted under OCDD may be specified in detail, driven by
  examples and implemented test-first, where that serves its objective.
- **Two of them are inside OCDD.** "Contract-first and objective-driven
  development are particularly important supporting principles of OCDD."
- **No claim of novelty, ownership or superiority is made.** "Do not claim
  external novelty, exclusive ownership of the terminology or empirical
  superiority without supporting evidence." The methodology "should help
  actors select appropriate practices, not introduce another layer of
  methodological dogmatism."

The debrief's remark on test-driven development matches the engineering
directive [Purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md)
of 8 December 2026: "Do not retrospectively manufacture procedural
compliance."

## Relationship to the architecture

The primary commission supplies architectural concepts. The supplementary
commission (section 5) asks how they support the methodology. The debrief
draws the relationship as one chain (section 03).

```mermaid
flowchart TD
    O["Objective"] --> U["Undertaking"]
    U --> C["Proportionate coordination"]
    C --> W["Work Packages and actors"]
    W --> R["Results and evidence"]
    R --> A["Assess fulfilment and learn"]
```

*Redrawn from the methodology debrief, section 03, "Operational
collaboration". The debrief's caption: "Contextual Charter and organisational
authority apply throughout, not merely to actor profiles. Learning informs
subsequent objectives and reusable coordination recipes. This diagram is
conceptual, not a mandatory lifecycle or persistence hierarchy."*

The Architect supplied a second picture of the same idea with the full text
of the primary commission, titled "Objective-driven collaboration". It
shows intent and objective at the top; contracts, governance and authority
informing the actor's judgement; coordinated execution "Proportionate to
the undertaking"; and results, evidence and learning feeding back to
intent. It is kept, redrawn, on the
[commission record](./architect-direction-2026-12-11-untangled-kitty.md#diagrams-supplied-with-the-full-text).

Read the diagram with these cautions:

- The arrows say what gives rise to what. They are not stages an undertaking
  must pass through, and they are not states, events or records.
- Charter and organisational authority apply throughout. They are not a box
  in the chain because they are not a step in it.
- Do not infer a service from a box in a diagram. The primary commission:
  "The introduction of a concept does not automatically require the
  introduction of a corresponding software component or persistent entity."
  ([section 4](./architect-direction-2026-12-11-untangled-kitty.md#4-principal-conceptual-abstraction)).
- The same holds for the methodology as a whole. The
  [direction of 14 December 2026](./architect-direction-2026-12-14-cartographers-compass.md#relationship-to-ocdd)
  restates OCDD as "an organising approach to purposeful development
  through shared objectives, contextual governance, explicit
  collaboration contracts and delegated decision authority", and adds:
  "Not every problem domain or coordination capability described by OCDD
  needs a dedicated software component within the Spec Kitty ecosystem.
  Possible realisations include people, working agreements, shared
  documentation, existing tools and future specialised capabilities."
  The concern it names in that place, coordination above individual
  Undertakings, is described under
  [the domain hub](../architecture/domain/README.md#higher-level-coordination-an-additional-concern).

### Where each concept is described

The second column is the **Architect's direction (2026-12-11)**, commission
section 5, quoted. The third column explains it in one plain sentence and is
**proposed here**; it also names the principle the concept mainly serves.

| Concept | The commission's statement | How that supports the methodology | Described on |
|---|---|---|---|
| Objectives | "Objectives establish intended outcomes." | An actor who knows the outcome sought can choose its own way of reaching it and can tell when it has. Objective-driven. | [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md); [strategic coordination](../architecture/domain/strategic-coordination.md) |
| Undertakings | "Undertakings represent committed pursuit of objectives." | Because the commitment is separate from how it is organised, the organisation can be light, heavy or changed midway without the work becoming something else. Objective-driven. | [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md) |
| Operational coordination | "Operational coordination organises work proportionately." | It is where the amount of organisation is decided, so that a small job is not given the apparatus of a large one. Proportionately coordinated. | [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md); [operational coordination](../architecture/domain/operational-coordination.md) |
| Mission Types | "Mission Types provide reusable coordination knowledge without being mandatory prerequisites." | What was learned about organising one kind of work can be reused, and work that fits no recipe can still go ahead. Proportionately coordinated; Evolutionary. | [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md#mission-types) |
| Work Packages | "Work Packages provide coherent units of valuable work." | A Work Package is the unit about which expectations are stated: what is wanted, by whom, within what limits. Contract-first. | [Work Packages and execution](../architecture/domain/work-packages-and-execution.md) |
| Actors | "Actors contribute competencies and exercise legitimate discretion." | The methodology leaves the manner of the work to whoever does it, so it needs a notion of who that is and what they may decide. Actor-centric. | [Work Packages and execution](../architecture/domain/work-packages-and-execution.md); [collaborative execution](../architecture/domain/collaborative-execution.md) |
| Charter | "Charter provides contextual governance." | It tells an actor which principles and constraints apply in this context, and which of them are advice and which bind. Contextually governed. | [Contextual governance](../architecture/domain/contextual-governance.md); [Charter domain](../architecture/domain/charter-domain.md) |
| Organisational responsibilities | "Organisational responsibilities establish decision rights and delegated authority." | Discretion is only safe when it is clear who may decide what; this is where that is settled. Actor-centric; Contextually governed. | [Organisational and accountability domain](../architecture/domain/organisational-domain.md) |
| Execution capabilities | "Execution capabilities enable actors to perform work." | They are the means of doing the work. Having the means is not the same as being entitled to use them. Actor-centric. | [Work Packages and execution](../architecture/domain/work-packages-and-execution.md); [capabilities and realisations](../architecture/domain/capabilities-and-realisations.md) |
| Events | "Events and associated historical information support accountability and coordination." | A record of what happened lets others rely on the work, and lets outcomes be assessed later. Evidence-informed. | [Decisions and operational history](../architecture/domain/decisions-and-operational-history.md); [operational awareness](../architecture/domain/operational-awareness.md) |
| Reflection | "Reflection upon results supports learning and the evolution of ways of working." | Looking back at results is how a way of working is kept, changed or dropped on evidence and not on habit. Evolutionary. | [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md#mission-types); [evolutionary assessment](../handbook/evolutionary-assessment.md) |

The commission then sets a limit (section 5): "Preserve the distinction
between these conceptual responsibilities and their technical realisations.
OCDD does not imply a particular workflow engine, repository structure,
execution topology, persistence mechanism or event architecture."

How the concepts are placed, and how their lifetimes differ, is on
[placement and lifetimes](../architecture/domain/placement-and-lifetimes.md).
Differences from earlier Wayfinder pages are registered on the
[Untangled Kitty reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md).

### Conceptual foundation

The Architect has identified their
[Sense-making meta model](./sense-making-meta-model.md) as "a guiding
conceptual foundation for Wayfinder, Charter and the broader OCDD
approach" ([direction of 12 December 2026](./architect-direction-2026-12-12-sense-making-and-charter-boundary.md),
part 1). It shows how current context, values and fundamental laws drive
creeds and behaviours, and how behaviours, context and laws bring about
effects. It is a way of thinking about why actors act as they do, not a
software component model. Its bearing on OCDD is that judgement in
circumstances belongs to the actor, and that following a creed is not the
same as achieving an effect.

## Wayfinder's dual purpose

**Architect's direction (2026-12-11)**, commission section 3: "Wayfinder has
two complementary purposes."

```mermaid
flowchart TD
    W["Wayfinder"] --> A["Guiding architectural reference"]
    W --> B["Living demonstration of OCDD"]
    A --> C["Product and ways of working co-evolve"]
    B --> C
```

*Redrawn from the methodology debrief, page 1, "Wayfinder has two purposes".*

**A. Guiding architectural reference.** Wayfinder captures architectural
intent and objectives; problem-domain semantics; domain responsibilities and
boundaries; capabilities and semantic collaboration contracts; intended
operational guarantees; architectural decisions and their rationale; and
outstanding questions and evolutionary alternatives (the commission's list,
section 3A). "It provides a reference against which existing and proposed
technical realisations can be assessed." Look in the
[architecture](../architecture/README.md) pages and the
[decision records](../adr/README.md).

**B. Living demonstration of OCDD.** "Wayfinder also captures the
collaborative efforts through which the architectural understanding emerges."
The commission's list (section 3B): human architectural direction and
decision-making; specialist human and agent contributions; independent but
related engineering initiatives; architectural challenge and counterexample
development; progressive elaboration of domain understanding;
evidence-informed reconsideration of earlier decisions; transfer of knowledge
between undertakings; and evolution of reusable approaches and ways of
working. Look in the [source records](./founding-sources.md), the
[changelog](../changelog/README.md) and
[OCDD in practice](./methodology-in-practice.md).

Two guardrails apply, one to each purpose. Both are the Architect's
direction:

- "Do not present Wayfinder solely as a static architectural description of
  a future system."
- "Equally, do not claim that its application constitutes empirical
  validation of the methodology's general effectiveness." In the debrief's
  words, its application is "a living case study, not empirical proof of
  superiority".

## Application to Wayfinder

**Architect's direction (2026-12-11)**, commission section 3B: "The
development of Wayfinder is itself an application of OCDD."

In plain terms, **proposed here**: each piece of Wayfinder's work begins with
a commission from the Architect that states what is wanted and what is out of
bounds. Agents and advisers choose how to do the work within it. The results,
the reviews of them and the corrections are kept, and decisions that matter
go back to the Architect. The name OCDD was given to this on 11 December
2026; the earlier work was not run under that name, and describing it in
these terms is a description after the fact.

This is a case study. It shows that something was done in one setting and
what happened. It does not show that the approach would work elsewhere, or
that it works better than another.

The fuller account is on OCDD in practice:
[how Wayfinder's undertakings were run](./methodology-in-practice.md#applying-ocdd-to-wayfinder-itself),
including [where it did not go smoothly](./methodology-in-practice.md#where-it-did-not-go-smoothly),
and whether [Wayfinder's practice contradicts the principles](./methodology-in-practice.md#7-do-wayfinders-actual-ways-of-working-contradict-any-stated-principle).

### Relation to Wayfinder's ways of working

The [ways of working](../operations/ways-of-working.md) were ratified on 5
December 2026, six days before OCDD was named. They remain the authoritative
statement of how contributors work in Wayfinder, and this page does not
change them. The correspondences below are a reading, **proposed here**; the
ways of working were not written as an application of OCDD and are not
presented as one.

| OCDD principle | What the ways of working already say |
|---|---|
| Objective-driven | "Intent precedes implementation." ([Evidence and intent](../operations/ways-of-working.md#evidence-and-intent)) |
| Contract-first | Changes reach `main` through pull requests; merges happen on explicit instruction; each item has one authoritative home. These are stated expectations between contributors. |
| Contextually governed | The practices are Wayfinder's local allocation, "not an ecosystem-wide rule"; a Charter may later carry them ([Charter](../operations/ways-of-working.md#charter)). |
| Actor-centric | "Human and agent participants alike may fulfil roles"; decision rights are "allocated explicitly"; "Exercise judgement within the authority you were given." |
| Proportionately coordinated | "Wayfinder prescribes no execution harness or coordination mechanism." Use an Op or a Mission "when it serves a real coordination, governance or execution need, not merely because an agent is doing the work". |
| Evidence-informed | "In proportion to the claims made: apply evidence discipline"; three kinds of trace kept apart ([Tools, coordination and traceability](../operations/ways-of-working.md#tools-coordination-and-traceability)). |
| Evolutionary | Gaps found in Charter "should inform Charter's development, not make Wayfinder compromise these practices." |

Where the two appear to differ, the ratified page holds, and the difference
is raised, not settled here
([UK-41](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-41-ocdd-and-the-ways-of-working)).

### Applying OCDD to the way we evolve OCDD

**Architect's direction (2026-12-11).** "Apply OCDD to this reconciliation
itself" (reconciliation commission, section 3), and, in its companion on
Historical Calcification: "Apply OCDD to the way we evolve OCDD." The purpose
it gives: "learn to preserve valuable historical understanding without
perpetuating obsolete arrangements."

What that means for revising Wayfinder, **proposed here** as a reading and
not a procedure:

- **The objective is understanding, not edits.** A revision aims at a
  current reference that a reader can understand without reconstructing its
  history. It is not measured by pages changed, words removed or length; the
  Architect rules out "arbitrary length limits or deletion quotas".
- **Current pages say what is understood now.** Where a direction changes
  the understanding, the page is rewritten to state it, with one short line
  on how it changed. A dated qualification stacked on wording that no longer
  holds keeps two authorities answering one question.
- **History is kept as evidence.** Earlier wordings, decisions and
  disagreements stay in source records, reconciliation records and reviews.
  They show what was understood at the time; they do not keep current
  authority because they were kept.
- **Age is not obsolescence.** Wording stays where it carries a guarantee, a
  decision record or a disagreement that is still open. Removing an old
  safeguard can remove a real guarantee.

The failure this guards against is
[Historical Calcification](../handbook/failure-patterns.md#historical-calcification):
historical arrangements acquiring continuing authority merely through
retention. Its recognition and response are reflective guidance, not a gate
or a checklist. How the reconciliation of 11 December went, including where
the first pass fell into the pattern, is on
[OCDD in practice](./methodology-in-practice.md#this-undertaking-operation-untangled-kitty).

## Collaboration between initiatives

**Architect's direction (2026-12-11)**, commission section 6. Several
initiatives are under way around Wayfinder. "These initiatives retain their
own objectives, responsibilities, authority and lifetimes. Their
collaboration should not be represented as mandatory stages of a single
overarching execution lifecycle."

The second column is quoted from the commission. The third gives only what
the sources, or an existing Wayfinder page, say; where they say nothing, the
cell says so.

| Initiative | What the commission says of it (section 6) | Authority and lifetime, as the sources state them |
|---|---|---|
| Wayfinder, this repository | "Establishes intended architecture, domain semantics, collaboration contracts and operational guarantees." | Architectural authority rests with the Architect ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)). Lifetime not stated. |
| Untangled Kitty, the undertaking that wrote this page | "Formalises and critically reviews the emerging operational coordination design." | A documentation undertaking under the two commissions of 11 December 2026. The debrief (section 05): "The Architect reviews the resulting reference before capability assessment." Lifetime not stated. |
| Legacy and Switchyard | "Investigate existing implementation capabilities, restore operational guarantees and identify opportunities for more coherent responsibilities." | Not stated in the commission, which also does not say what either is. See the notes under the table. |
| Hidden Treasure, then a later assessment; since completed ([disposition of 11 December 2026](./architect-disposition-2026-12-11-hidden-treasure.md)) | "Will subsequently assess existing capabilities against the reviewed architectural reference." "Its purpose is to identify corroborating evidence, contradictory evidence, missing capabilities, misplaced responsibilities and potentially overlooked complexity." | "It remains explicitly held until the architectural reference has been reviewed." Its authority and lifetime are not stated. |
| Common Ground, a collection of transferable knowledge | "Captures transferable knowledge emerging from engineering, architectural research, pattern writing, education, authoring and actor collaboration." | Not stated. Wayfinder's [research programme](../plans/research-programme.md#emerging-patterns--experiments) describes it under the name Emerging Patterns & Experiments. |

*Legacy.* Wayfinder's [strategic direction](../plans/strategic-direction.md#what-does-not-change)
said on 11 December that "**Legacy** is Core's 4.0 release line", Core being the existing
spec-kitty implementation, and that "The 4.0 line keeps its own track and its
own qualification." (*Since 21 December 2026* that sentence is superseded:
[the Architect's answer 7](./architect-answers-2026-12-21-keystone-reconciliation.md#7-the-40-line-keeps-its-own-track-and-capability-before-integration-are-superseded).) That the commission's "Legacy" initiative is the work on
that release line is an identification made here, not a statement of the
commission. *Switchyard.* The primary commission (section 1) names "Operation
Switchyard" among the earlier work the design builds on. Its
[synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md)
is now in Wayfinder as research evidence. For all the initiatives the
debrief adds (section 04): "Independent initiative objectives, lifetimes and
release authority remain intact."

```mermaid
flowchart TD
    LS["Legacy / Switchyard"] --> HT["Hidden Treasure assessment"]
    WF["Wayfinder"] --> UK["Untangled Kitty formalisation"]
    UK --> RC["Architect review checkpoint"]
    RC --> HT
    HT --> EO["Evidence-informed evolutionary options"]
    EO --> PC["Potential convergence"]
```

*Redrawn from the methodology debrief, section 04, "Initiatives and potential
convergence". The debrief's text beneath it: "Hidden Treasure remains held
until the architectural reference has been reviewed. It will seek
corroboration, counterexamples and missing complexity. Convergence is
conditional, not a required outcome."*

Read this diagram with care, because it looks more like a pipeline than the
text allows:

- The arrows show what informs what. They are not stages of one lifecycle,
  and no initiative is a phase of another.
- Hidden Treasure is drawn as it stood in the commission, not started. It has
  since been "accepted as a completed research undertaking"
  ([disposition](./architect-disposition-2026-12-11-hidden-treasure.md)).
- "Potential convergence" is the last box because it is the least certain,
  not because it is the destination. The next section says why.
- The debrief (section 04) also says what three advisers and others each do.
  It does not say which initiative each belongs to, and this page does not
  infer it. It ends: "[The Architect] retains architectural decision
  authority."

## Potential evolutionary convergence

**Architect's direction (2026-12-11)**, commission section 7: "Preserve the
possibility that Legacy remediation and successor architectural development
may converge." The successor is the ecosystem built to the architecture
Wayfinder describes ([glossary](./glossary.md#implementations-releases-and-investigations)).

The possibility rests on a hypothesis, which the commission states as a
hypothesis: "It is possible that the original conceptual architecture was
substantially sound, whilst implementation decisions, local optimisation and
overlapping responsibilities progressively obscured it." And: "If this
hypothesis is corroborated, Legacy remediation and Wayfinder's architectural
direction may converge through evolutionary change."

The commission then directs: "Do not assume this outcome."

| What this section says | What it does not say |
|---|---|
| Convergence is a possibility to keep open. | That convergence is planned, scheduled or expected. It is not a roadmap: the commission's words are "not as a predetermined roadmap". |
| It is "to be evaluated through evidence". | That the hypothesis is true. Its truth is not established here; the primary commission reserves that for later work. |
| The evidence would come from a later assessment against the reviewed reference. | That any assessment of existing code has been made for this page. None has. |
| Initiatives keep their responsibilities. | "an instruction to merge the responsibilities of the initiatives". |
| "Retain the existing authority boundaries and release qualification safeguards." | Any change to release or recovery guarantees. |

What the Architect wishes to preserve is intellectual investment. The
commission lists original conceptual models, architectural understanding,
progressive learning, knowledge acquired through remediation, established
user needs, operational guarantees and useful ways of working. "Preserving
existing code is not an objective in itself."

This agrees with the existing principle "Preserve guarantees, not mechanisms"
([principles](./principles.md)). The handbook sets out
[seven evolutionary alternatives](../handbook/evolutionary-assessment.md#seven-alternatives);
convergence, if evidence ever supported it, would be weighed among them, not
ahead of them (a reading, **proposed here**).

## Limitations and unresolved questions

The commission asks for "substantive counterexamples, limitations and
disagreements" to be preserved (section 10). The critical challenge, taking
the commission's nine considerations in turn, is on
[OCDD in practice](./methodology-in-practice.md#critical-challenge); it
covers how far OCDD differs from existing approaches, whether the term is
too broad, and the risk that it becomes the checklist it rejects. This
section states the limits a reader of this page should carry away. Unless
quoted, they are **proposed here**.

| Limitation | What it means |
|---|---|
| No external validation | Nobody outside the ecosystem has examined OCDD. The debrief: "Do not claim external novelty or empirical superiority: neither has been established." |
| One ecosystem, one Architect | Everything known about OCDD in use comes from one ecosystem under one person's architectural authority. Nothing shows how it behaves with several authorities, in a larger organisation, or under commercial pressure. |
| The principles are young | The name was approved on 11 December 2026. The debrief calls them "the emerging principles". The reconciliation commissioned the same day is the first undertaking to begin under them, and it is still in draft. |
| The demonstration is retrospective | Most of Wayfinder's work predates the name. Describing it afterwards as OCDD risks fitting the account to the label. |
| Software is the only proving ground so far | The commission says the principles "are applicable to other purposeful undertakings". That is a claim of applicability, not a report of application. |
| Dependence on judgement | Proportion and discretion require actors who judge well and contracts that are clear enough. Where either is missing, the methodology gives little protection of its own. |

**What would count as evidence.** OCDD is not validated, so it helps to say
what would bear on it. Kinds of observation, **proposed here** as a starting
list and not a measurement programme:

- *For:* undertakings of very different sizes are each coordinated with
  effort those involved judge proportionate; actors given an objective and a
  contract meet the objective without step-by-step instruction; findings
  that contradict a hypothesis are kept and change later decisions.
- *Against:* small work regularly attracts the apparatus of large work;
  results miss the objective until detailed instruction is supplied;
  technical permission is routinely treated as authority.

### Open questions

Each question is stated once, on the
[Untangled Kitty reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#methodology-ocdd),
and is for the Architect. The direction of 11 December settles that OCDD is
the approved principal methodology and names its seven characteristics; it
does not settle these. They are questions about the methodology, not
architectural decisions, so they are not on the architectural worklist; the
[question triage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/question-triage.md#the-methodology-questions-uk-40-to-uk-51)
keeps them for the methodology's maintainers.

- [UK-40](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-40-scope-of-the-principal-methodology): whose work "principal methodology of Wayfinder" covers.
- [UK-41](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-41-ocdd-and-the-ways-of-working): how OCDD stands to the ratified ways of working.
- [UK-42](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-42-which-wording-of-each-principle): which gloss of each principle is the working one.
- [UK-43](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-43-the-motto-and-the-guiding-principle): how the motto and the guiding principle relate.
- [UK-44](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-44-settling-or-revising-the-working-definition): what would settle or revise the working definition.
- [UK-45](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-45-what-ocdd-excludes): what conduct is contrary to OCDD. The statement that no instrument is a universally mandatory organising mechanism bears on it without answering it.
- [UK-46](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-46-an-incomplete-or-contradictory-contract) to [UK-51](https://github.com/open-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-51-a-challenge-from-outside): incomplete contracts, terms in a strong sense, the recurring arrangement, the cost of coordination, Purpose before proxy and an outside challenge; set out with the [critical challenge](./methodology-in-practice.md#open-questions).

## Traceability

Each section cites its source where it uses it. The page rests on the
[supplementary commission](./architect-direction-2026-12-11-ocdd.md)
(sections 1 to 8 and 10, and its closing "Guiding principle"); the
[reconciliation commission](./architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
(sections 2, 3 and 9) and its
[companion](./architect-direction-2026-12-11-historical-calcification.md); the
[methodology debrief](./design-debrief-2026-12-11-ocdd.md) (page 1 and
sections 01 to 05); the
[primary commission](./architect-direction-2026-12-11-untangled-kitty.md)
(sections 1, 4 and 6) and the
[debrief attached to it](./design-debrief-2026-12-11-untangled-kitty.md)
(section 4); and the existing Wayfinder pages linked above. The debrief's
definition begins "OCDD is an approach"; the commission's begins with the
full name, and the commission's wording is the one quoted.
