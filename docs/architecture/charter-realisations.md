---
title: Realisations of the Charter responsibilities
description: Existing and candidate realisations of the responsibilities around ways of working, mapped to responsibilities and guarantees. Evidence and candidates, not direction.
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Architecture
kind: Explanation
tags: [solution-space, charter, open-packs, realisation, evolutionary-assessment, intended-architecture]
audience:
  - profile: architect
    guidance_text: A realisation view. Rows about existing software are evidence at pinned revisions, several of them relayed. The readings (retain, adapt and so on) are advice. Nothing here transfers operational authority.
  - profile: kitty-maintainer
    guidance_text: Find your component's row. It says which responsibility it is read as carrying and which guarantee that asks for, not what you must build. Say where the reading is wrong.
  - profile: software-engineer
    guidance_text: The system interaction diagram and the table of mechanisms that are a consumer's own are the useful parts.
  - profile: innocent-bystander
    guidance_text: This page is about existing software. Start with the problem-space pages instead.
related:
  - architecture/logical-architecture
  - architecture/candidate-realisations
  - architecture/observed-implementation
  - architecture/domain/knowledge-establishment-and-guidance
  - architecture/domain/guidance-collaborations
  - architecture/domain/charter-domain
  - architecture/domain/capabilities-and-realisations
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0006-component-contracts-and-semantic-authority
  - handbook/evolutionary-assessment
  - plans/open-decisions
sidebar:
  order: 9
---

# Realisations of the Charter responsibilities

*View: logical architecture, read against existing and candidate
realisations.*

> [!WARNING]
> **Evidence and candidates. Nothing on this page is intended
> architecture by being written here.** Statements about existing software
> are observations at pinned revisions; many were relayed by other
> sessions and not read at source by the writer. Existing mechanisms keep
> their operational authority until an authorised transition
> ([ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)).
> A component owns its technical contract and internal design. The
> readings in the tables are advice on evidence.

The problem is described on
[knowledge, establishment and guidance](./domain/knowledge-establishment-and-guidance.md)
and its collaborations on
[collaborations around ways of working](./domain/guidance-collaborations.md).
This page says what exists that could carry the responsibilities R1 to R8
and the guarantees G-K1 to G-K15 named there, and which alternatives there
are for their evolution. The responsibilities are logical. A responsibility
is not a component, and one realisation may carry several.

## Capabilities, not implementations

*Direction, as relayed*: this section follows two debriefs by the
Architect's delegate on the Architect's clarification of 12 December 2026
(see [Sources](#sources)). The words quoted are the delegate's, and
nothing so marked is a ruling.

- **Wayfinder is map and compass.** "The map describes problem domains,
  responsibilities, capabilities, relationships and existing or candidate
  realisations; the compass establishes intended guarantees and guides
  evolutionary choices. It is not a retrospective justification of the
  repositories we happen to own." This page is part of the map. It
  justifies none of the things it lists.
- **Who the ecosystem must serve** (**Decided**, [the Architect's revised rulings of 12 December 2026](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#9-governing-purpose),
  section 9). "The ecosystem must support organisations that establish
  their preferred ways of working using Charter, document them using Doc
  Kitty, and distribute the resulting material through their own
  infrastructure or proprietary AI systems, without requiring Spec
  Kitty." "Preserve meaningful user journeys and guarantees, not
  historical interface or implementation equivalence."
- **No implementation is an invariant.** The existing command-line tool
  "is presently the principal distribution point and a significant
  prospective consumer. Its continued existence is not an architectural
  invariant." "The same test applies to every component. Preserve valuable
  capabilities and guarantees, not code for its own sake." That applies to
  the Charter service and to Open Packs as much as to Core.
- **What each realisation is, in one line.** Charter is "an independently
  deployable, deterministic service, not an AI decision-maker or workflow
  engine". Packs are "heterogeneous intellectual offerings, not executable
  infrastructure by default". Doc Kitty is "a general-purpose
  documentation toolkit". A capability for mapping an organisation is
  "prospective", and is "not a committed service allocation".

## Guidance for further work on the realisations

From the design transfer by the Architect's delegate (see
[Sources](#sources)); the delegate's wording, "design investigation
input", not a specification. A bullet marked *Architect-endorsed
direction, relayed* is among what the transfer's
[provenance section](../context/design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md#11-provenance-and-status)
says the Architect endorsed: the distinction of philosophy, practice and
procedure, the guidance on avoiding and adapting, the normative
distinctions, open composition, Principle as a concept and the definition
of Paradigm. A bullet marked *Direction, as relayed* is not among them.
The distinctions themselves are on
[knowledge, establishment and guidance](./domain/knowledge-establishment-and-guidance.md#philosophy-practice-and-procedure).

- **Recover before inventing** (*Direction, as relayed*, not among the distinctions §11 lists as endorsed; transfer §4). "Assess existing expressive capabilities
  and recover intent first." The existing kinds (directives, paradigms,
  examples, templates, anti-patterns, procedures, profiles) and the
  relationships between them are the starting point. A paradigm is
  composed by relationship, "not necessarily physical containment".
- **Principle exists as a concept; whether it is a kind is open** (*Architect-endorsed direction, relayed*).
  "Whether Principle warrants a distinct technical artefact type remains
  open. Do not silently replace existing paradigm semantics or require
  all artefacts to fit one uniform shape."
- **Composer-added relationships are a first-class use** (*Architect-endorsed direction, relayed*). "The Architect
  identifies the existing Charter add-relationship capability as intended
  support." Its "current endpoint behaviour, authority, scope, persistence
  and resolution effects have not been independently verified". The
  published contract has a relationships resource on a pack (*read*, as a
  path name only); nothing more was examined here.
- **Normative character is five concerns, not one field** (*Architect-endorsed direction, relayed*). An author's
  recommendation, the adopter's force, applicability, discretion and
  enforcement are distinct, and an obligation may govern an outcome or a
  manner. Today one author-set value stands for several of these (see
  [Open Packs](#open-packs)).
- **What to investigate** (*Direction, as relayed*, not among the distinctions §11 lists as endorsed; transfer §10), in the transfer's list: the actual kinds and
  relationship grammar; expressive fidelity, as "genuine gaps rather than
  missing mandatory fields"; the effect of traversing relationships on
  normative force; composition of five collections with added
  relationships, provenance, authority and conflict; principles and
  paradigms against values, creeds and applicable environments; and
  scenarios that "assess meaningful capability, not just schema presence".
- **What it does not do** (*Direction, as relayed*; transfer §1). It "does not expand" the scope of the first
  increment "automatically or reopen its approval", and commissions "no
  implementation or publication".

## Posture and purpose

**Decided** ([the Architect's revised rulings of 12 December 2026](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md), sections 1, 8 and 9; see
[Sources](#sources)).

- **Governing purpose.** "Enable purposeful collaborative work through
  accessible intellectual knowledge, contextual governance and delegated
  judgement, whilst reducing unnecessary coordination and administrative
  burdens." "Independent utility and optional composition are success
  criteria." "Preserve meaningful user journeys and guarantees, not
  historical interface or implementation equivalence."
- **Development posture.** "Charter is an unwired, pre-stabilisation
  service. There is no externally imposed rc.4 deadline." "Additional
  implementation effort, measured in several agent-days, is not by itself
  a sufficient reason to defer coherent capability development." "Develop
  incrementally, but do not deliberately retain known conceptual
  inconsistencies merely to achieve a narrower release increment. Sequence
  construction according to dependencies, coherent capability
  development, expected utility and genuine design uncertainty."
- **Limitations are reassessed, not settled.** "Reassess the documented
  limitations against intended capabilities, rather than treating the
  rc.4 limitation register as an accepted long-term disposition", with
  particular attention to "semantic correctness of relationship
  resolution and normative character; offering identity, composition and
  failure isolation; security and governance authority; practical service
  startup and guidance retrieval; revision fidelity and intelligible
  historical evidence; complete establishment and operational guidance
  journeys; meaningful verification of representative consumer
  scenarios".
- **Integration is later.** "Core integration remains a later coherent
  undertaking." "Do not commission Core integration yet."

### Three things a supported journey needs

**Decided** (same rulings, section 7). An assessment of whether a journey
is supported distinguishes "representability; operational capability;
practical utility". "The existence of a contract operation does not
establish that a user journey is adequately supported." The rows on this
page that say a guarantee is "served" are about the first two at most.

### Design direction for twelve consumer journeys

**Decided** (same rulings, section 7). The journeys are those of an
engineering analysis by the client-integration strand, which the rulings
call "a useful engineering baseline". The direction, in the rulings'
words, with where it meets this reference:

| | Journey | Direction | Meets |
|---|---|---|---|
| J1 | Interview | "The interaction belongs to a consumer, not necessarily Core. Charter should independently provide the deterministic knowledge, relationship, value-assessment and establishment capabilities that support an incremental interview. The historical interview journey is not equivalent to the intended interview capability." | K-2 |
| J2 | Selection | "Prefer explicit adoption over implicit universal inclusion. Distinguish omitted update fields from explicitly empty selections. Starter presets can support convenient initial establishment." | K-2; the open point on what applies where nothing was selected |
| J3 | Presets | "Preserve unmentioned selections unless replacement is explicitly intended. Establishment, modification and scoped replacement are meaningful consumer intentions. Investigate whether current semantics adequately distinguish them." | K-2 |
| J4 | Governance | "Investigate governing presets, required artefacts and pack mutability against the distinctions between intellectual integrity, composition, adoption, normative force and governance authority. Publisher authority must not be conflated with adopter authority. Investigate the requirement-kind use case before deciding its representation or retirement." | The five normative concerns; R1 and R5 |
| J5 | Guidance | "Provide practicable retrieval of coherent guidance. Address the reported excessive request count and latency. Distinguish relationship traversal from presentation and progressive disclosure. Consumer-specific presentation remains external." | K-3; delivering guidance |
| J6 | Diagnostics | "Preserve meaningful diagnosis of pack validity, composition, established governance and resolution failures; retire checks only where their underlying responsibilities genuinely disappear." | X-19 |
| J7 | Distribution | "Preserve independent publication, registration and revision-selection capabilities." | R2; K-5 |
| J8 | Synthesis | "Preserve intellectual authoring and the organisational learning loop, rather than the historical compilation machinery." | R1 |
| J9 | Projection | "Consumer-specific delivery and installation remain consumer responsibilities." | Delivering guidance; what is a consumer's own |
| J10 | Review | "Preserve reviewable governance without making Git topology a domain invariant." | G-K3 |
| J11 | Offline | "Preserve local independent deployment and make service operation practicable." | Independent deployment |
| J12 | Supporting operations | "Assess their underlying consumer needs rather than demand command-for-command equivalence." | — |

The "Meets" column is this page's reading. J2 gives direction on a point
the reference still holds open as a Candidate with alternatives; it is
noted on the worklist and not applied there by this page.

## How to read the evidence

| Mark | Means |
|---|---|
| *read* | Read by the writing session in the repository named, at the revision named. |
| *relayed* | Reported by another agent session through the dispatcher on 12 December 2026, and not read at source here. |
| *dated* | From earlier research at an older revision; not re-checked. |

Revisions: Charter (`spec-kitty/spec-kitty-charter`) at `914d0e6`; Open
Packs (`spec-kitty/spec-kitty-open-packs`) at `f3349a7`; Core at
`b7b31eceeb` for dated rows and `c38b45f` for relayed ones. Nothing was
executed. The full findings, with paths, are in the research record linked
under Sources. Readings use the vocabulary of the
[evolutionary assessment](../handbook/evolutionary-assessment.md): retain,
adapt, compose, extract, replace, introduce, retire.

## The realisations at a glance

```mermaid
flowchart LR
    AUT["Authors of ways of working"]
    subgraph OP["Open Packs: one publisher"]
        PK["Packs<br/>practices, rules, recipes, vocabulary"]
        GR["Authored relationships<br/>between artefacts"]
        PR["Presets"]
    end
    OTH["Other publishers<br/>an organisation's own packs"]
    subgraph CH["Charter service"]
        CK["Pack checker<br/>runs with no service"]
        REG["Pack registration<br/>and the offering"]
        RG["Relationship graph<br/>merged across packs"]
        ACT["Activation management<br/>what is in force"]
        RES["Deterministic resolution<br/>what pertains"]
        REN["Rendering for a performer<br/>prompts, profiles"]
    end
    subgraph CON["Consumers"]
        GC["Generated clients"]
        CORE["Core<br/>its own resolution and ledger today"]
        HUM["A person or agent<br/>reading pages or asking directly"]
    end
    DK["Doc Kitty<br/>documentation toolkit"]
    EST["Whoever may establish"]

    AUT --> PK
    AUT --> GR
    PK --> CK
    OTH --> REG
    PK --> REG
    GR --> RG
    REG --> RG
    PR --> ACT
    EST -- "authorised decision" --> ACT
    RG --> RES
    ACT --> RES
    RES --> REN
    RES --> GC
    REN --> GC
    GC -. "not connected today" .-> CORE
    GC --> HUM
    PK -- "readable as files" --> HUM
    DK -- "renders pack pages and sites" --> PK
```

*Existing realisations and how they relate, as read and relayed. The
dotted line is a connection that does not exist today. Not a deployment
diagram, and not the intended architecture.*

## Responsibilities, and what carries them today

| Responsibility | Carried today by | Evidence | Reading |
|---|---|---|---|
| **R1 Authoring and maintaining** | Pack authors in Open Packs, and any organisation for its own packs | 19 packs, all for software work; content readable as files (*read*). A practice's purpose, applicability and remedies sit partly in relationship reasons and in prose that nothing evaluates (*relayed*) | **Adapt**, in content: a practice should be understood from itself. Bounded improvement of this kind is authorised for Open Packs, without a new normative schema |
| **R2 Representing and offering** | The pack form (schemas owned by Charter) and Open Packs as one publisher; registration in the Charter service | Schemas in Charter `contracts/packs/`; Open Packs validates against them and "aligns to the charter … not to spec-kitty core" (*read*). No released version of either pairing (*read*) | **Retain** the division. **Adapt**: a named, paired release |
| **R3 Discovering and assessing** | Reading pack files and generated pack pages; the service's offering reads | (*read*) | **Retain**; see R1 for what limits it |
| **R4 Selecting and composing** | Presets in packs; a consumer's interview; a dry run of a write in the service | Presets with must-have items; dry run decided in Charter ADR-0081 (*read*). No selection apart from its activation (*dated*, *relayed*) | **Compose**: a dry run with the tension read gives the consequences of a selection (X-75) |
| **R5 Adopting** | Activation management in the Charter service, as intended authority; Core's activation ledger, as operational authority today | Charter ADR-0084, accepted 5 December 2026: the service's stored document is authoritative (*read*). Core's ledger is the only operational owner (*relayed*). No decider or basis on an activation; no history of one (*read*, *relayed*) | **Retain** as intended authority. **Introduce**: a stated decider and basis; the record's own history. No operational authority moves by this reading |
| **R6 Resolving** | Deterministic resolution in the Charter service; Core's own resolution, operationally | The resolving and merging code reads only its arguments; the register and the pack store enter through two ports; no entry point without the service (*relayed*, from the sources). The question is keyed by Mission Type and action (*read*) | **Retain** the mechanism: it is deterministic as directed. **Adapt** what the question may state and what the answer says of each item. **Introduce**: a way to resolve without the register |
| **R7 Keeping history intelligible** | A revision and a fingerprint on each answer; digests and source references per pack | (*read*). The fingerprint is not a content-addressed name of its inputs; a superseded revision is not retrievable (*relayed*; Charter ADR-0085 names the gap) | **Retain** the witnesses. **Introduce**, minimally: an honest answer to "what did this reference name?". No mechanism is chosen |
| **R8 Using what applies** | Generated clients; Core; a person reading | A Java client generated from the published contract (*read*). Core does not consume the service (*relayed*) | See [consumers](#consumer-interfaces-and-generated-clients) |
| *Delivering guidance to the performer* | Prompt rendering, profile selection and model recommendation in the Charter service | Separate reads from the neutral answer (*read*) | **Retain** the separation. A client that wants only the answer should be able to take only that |

## The realisations, one by one

### The Charter service

A Java service on a published contract at version 0.x, with two contracts
versioned apart (the service's, and the pack form's), built and usable
without Core (*read*; First Light, *dated*).

- **Carries:** R2 in part, R4 in part, R5 as intended authority, R6, R7 in
  part, and delivery.
- **Guarantees it already serves:** G-K2 in the sense that a dry run puts
  nothing in force; G-K4 as to source and reason, and as to "never a
  disguised failure": errors carry stable codes, and a composition the
  service cannot serve is refused whole, not answered in part
  (*relayed*, E8); G-K11 by its own ADR-0084; G-K12, on the evidence that
  resolution is a function of its inputs.
- **Guarantees it serves in part** (*relayed*, E8, observed on `914d0e6`
  unless said otherwise):
  - G-K5: a required or a locked item cannot be removed. Deactivating one
    is refused, and applying a preset leaves the required floor in place.
  - G-K7: tensions are surfaced; a required item that the effective set
    prunes is listed in the skipped report; an unsettled contest between
    packs at one level is refused with a code that names the packs. A
    binding conflict therefore surfaces as an answer or a refusal.
    Referral to someone who may judge is not built.
  - G-K8: a version pin the service no longer holds is reported on reads
    and on the write that drops it, and a registration reports the
    activations it changes. The accurate description is "reported but not
    held", not "silently dropped". The hold itself is not kept, by
    ADR-0085's own account.
  - G-K10: a reference to an artefact that no pack holds says that it does
    not resolve. What cannot be resolved is a fingerprint back to the
    content it named.
- **Guarantees it does not yet serve:** G-K3 (no decider or basis); G-K4 as
  to force, which is on a directive's own record and not on the answer's
  items; G-K6 (a suggestion is written in as a selection; an unmet
  requirement is silent; both confirmed in the sources, *relayed*, E2);
  G-K9 (a change can be noticed, not described).
- **These are gaps against Candidate guarantees, not release blockers.**
  The release-readiness assessment classifies every one of them as
  desirable later, none as out of scope and none as blocking an
  independently useful release candidate; it asks that the limits on G-K6
  and G-K8 be stated in release notes (*relayed*, E8). Separately, it
  reports one defect among its release blockers, which is not a guarantee
  gap: two packs at one level that define the same artefact identifiers
  can both be registered, after which reads of the offering fail for
  every pack (reproduced, and referred to the Architect for the design of
  a fix).
- **Deployment.** **Decided** (and recorded as the established direction
  in the [release-runway rulings](../context/architect-rulings-2026-12-12-release-runway.md)):
  independent deployment is endorsed, the deployer determines the
  lifecycle, and Core-managed start-up is a
  supported arrangement and not a prerequisite
  ([Charter domain](./domain/charter-domain.md#a-deterministic-service-judgement-with-actors)).
  The service's recorded design of a daemon per worktree started by Core
  is therefore one arrangement among others.

### Open Packs

A collection of packs and the tooling to check and publish them (*read*).

- **Carries:** R1 for the public collection; R2 as one publisher.
- **It is not the offering mechanism.** The form is Charter's; any
  organisation may publish in it. Open Packs also keeps a pack of its own
  project's contributor governance beside the public ones, which is a
  worked example of an organisation's own layer.
- **Two kinds of content share one form** (*relayed*): practices, and one
  coordinating tool's workflow definitions (recipes with steps, guards, a
  lifecycle, prompts, templates). Whether the second kind is part of an
  offering's form or is distributed through it is
  [open](../plans/open-decisions.md#charter-matters-left-open-on-12-december-2026).
  **Decided:** the tool that consumes an artefact need not own or publish
  it.
- **Allowances** (**Decided**, D10). An author's allowances have three
  states: unspecified, explicitly none, specified. Today 28 of the 29
  directives marked `required` in the base pack carry no allowances
  (*relayed*, E3). Whether the form can tell "said nothing" from "said
  none" was not checked here. Either
  way that does not bar an authority from granting an exception.
- **Identity and incompatibility are different** (**Decided**,
  [the Architect's revised rulings of 12 December 2026](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#3-authority-and-security), section 3, B3 and B1). The Architect endorses "the distinction
  between valid offering identity and composition incompatibility", and:
  "Do not globally reject legitimate intellectual offerings merely
  because they are incompatible with one established Charter." The
  precise direction for the reported collision of identifiers is still to
  be supplied for decision.
- **Declared strength.** 50 of 63 directives declare `enforcement:
  required` (*read*; E3's figures, *relayed*, agree, with 29 of 35 in the base pack, 28
  of them without stated allowances). The share was high from the start
  and has neither risen steadily nor fallen. The first schema had only
  "required" and "advisory"; a requester's own setting for strictness
  became an author's level when the third value was added (*relayed*,
  E3). What that field means is part of the open matter on
  normative force.

### The relationship graph

Typed relationships between artefacts, authored in packs and merged by the
service across the packs in force: requires, suggests, scope, tension and
others (*read*). It is named differently in different places: "Charter
Reference Graph", "Charter Relationship Graph" and, in Open Packs,
"Doctrine Relationship Graph" (*read*; the names are recorded here, not
reconciled).

- **Carries:** the stated relationships that R4 and R6 traverse.
- **Reading: retain.** It is the existing carrier for "artefact
  relationships" in the derived assessment model, and traversal of it is a
  deterministic mechanism the direction allows.
- **Adapt:** a relationship's condition and reason are accepted and never
  evaluated. They are served on some reads (suggestion candidates, a
  profile's governance entries, tensions) and not on others (the action
  context, references, other graph edges) (*relayed*, E2). Content that
  matters to a reader, such as an anti-pattern's remedy, lives only there
  (*relayed*).
- **Its name.** In Charter's own documents it is the "Charter Reference
  Graph", abbreviated CRG, beside an older "Doctrine Reference Graph",
  DRG, that survives in paths and class names; the published contract
  uses neither name (*relayed*, E2).

### Activation management

The record of what is in force: a document naming packs, selections and
deactivations, stored by the service, with a revision (*read*).

- **Carries:** R5.
- **Intended and operational authority differ, by decision.** The service
  is the intended authority (**Decided**); Core's ledger is the
  operational one until an authorised transition (**Decided**). The choice
  of the initial integration responsibility and of a transitional
  activation arrangement is
  [open](../plans/open-decisions.md#charter-matters-left-open-on-12-december-2026).
- **One activation serves changing actors, and not yet changing
  activities.** In the mixed-domain example the activities and the actors
  change and what is in force does not. A change of actor is served
  today, by profile selection on each request. A change of activity that
  is not a recipe step has no address (*read*; *relayed*, E2, by
  experiment).

### Deterministic resolution

Layer merge, the in-force set, the walk that says what governs an action,
profile selection and ranking (*read*; *relayed*, E2, from the sources at
`914d0e6` with experiments).

- **Carries:** R6.
- **It fits the boundary.** Every algorithm reads only its arguments
  (*relayed*, E2). What is not pure is around them:

  | Kind | What |
  |---|---|
  | Pure mechanism | In-force resolution, layer merge and the required floor, the context walk, profile selection, ranking |
  | Persistence | The activation register; the pack store, with the files that hold graph documents and step prompts |
  | Transport | Conditional reads and writes, paging, polling for long operations, the error form. Conditional-write semantics reach into the activation service |
  | Deployment | Registration and source switches, the version-control binary, locks, the clock and executor of registration jobs, and the minting of identifiers, which is the only non-deterministic step |

- **What it evaluates today.** Scope from a recipe or an action;
  requirement, lock and override by level; and one applicability filter,
  by programming language. That filter is set on the activation and not
  by the asker, locked and required items bypass it, and an absent filter
  admits everything: what was not stated is treated as admitted
  (*relayed*, E2).
- **Which questions need a recipe.** Reads about an actor or an artefact
  do not: the effective list, a role's profile selection, a model
  recommendation, references, the graph, tensions. Reads about an
  *activity* do: the action context and the step prompt are addressed by
  Mission Type and action, and an activity that is not a recipe step is
  answered "not found". The walk already has two passes that start from
  no recipe step, one over what nothing scopes and one over what a
  Mission Type scopes (*relayed*, E2).
- **What the [rulings of 12 December](../context/architect-rulings-2026-12-12-applicable-environment-semantics.md) ask of it.** An obligation that is
  applicable, inapplicable or undetermined by its own conditions;
  uncertainty kept and not resolved by default; established and stated
  information combined. Today an item whose condition cannot be evaluated
  is admitted without a mark, and the one filter is set at establishment
  only. No change to a schema or an interface is approved; the capability
  is being designed.
- **Where "undetermined" would be produced.** At the one place that
  admits or filters an item, which is two-valued today. An undetermined
  outcome needs that test to have three values, a state or a reason of
  its own beside active, inactive and excluded, and a decision on whether
  the walk lists such an item and continues through it (*relayed*, E2;
  the three needs are that strand's interpretation).
- **Direction for the language filter** (**Decided**, rulings on
  intellectual representation, D6). It becomes "a particular application
  of the broader applicability capability", and its eventual replacement
  is intended. The replacement mechanism is not approved: it waits on
  "compatibility and migration evidence", with intentional changes of
  behaviour told apart from migration of representation.
- **A first increment is authorised, with a transitional arrangement**
  (the Architect's authorisation of 12 December 2026). Construction of a
  first applicable-environment increment may proceed under rulings D1 to
  D10, as a preferred inclusion in the next release candidate with an
  agreed fallback to the following minor release. For it, the existing
  language mechanism is retained temporarily, its inconsistency with D4
  documented, with generalised applicability "the intended successor" and
  "a tracked convergence item"; no deprecated alias is introduced. A
  known limit where an overriding item does not pertain is accepted "as a
  bounded limitation, not ratified as the intended final semantics".
  An earlier ruling of the same day placed convergence in a second
  increment. **Decided** since, superseding both ([the Architect's revised rulings of 12 December 2026](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md),
  section 2, A1): "Converge language applicability with the general
  environmental facet mechanism within the current constructive
  undertaking, before qualifying the coherent resulting capability.
  Supersede staging B as the intended qualification baseline." "Do not
  preserve the temporary language-specific mechanism for hypothetical
  backwards compatibility." And on the limit on overriding: "Investigate
  and reconcile the inapplicable-override limitation L22 against the
  intended distinction between replacement and conditional applicability.
  Do not accept it indefinitely merely because it has been documented."
  Publication needs its own authorisation ("Publication remains separately
  authorised", in the Architect's
  [authorisation of 12 December 2026, section 1](../context/architect-authorisation-2026-12-12-enlightened-kitty-i1.md)).
- **Facets and considerations** (**Decided**, D5 and D7). Conditions refer
  to facets that packs declare, under a grammar with nothing specific to
  a domain in it; considerations are optional and are served without
  interpretation. Neither exists in the form or the service today. Fixed
  programming-language tokens are the nearest thing to a facet.
- **What an applicable environment would add** is being designed
  separately. This page records only where it would attach: to what the
  question may state (X-73), and to the conditions an artefact may carry.
- **Affected activations.** A registration reports the activations it
  changes by resolving each before and after. A change to content alone
  therefore names none (*relayed*, E2), which bears on G-K9.

### Consumer interfaces and generated clients

A published OpenAPI contract; a Java client generated from it; guidance on
generating others (*read*). Charter's stated intent is that Core uses a
generated client (*read*).

- **Carries:** the technical side of every exchange with a consumer.
- **Exercised without Core** (*relayed*, E7, observed on 12 December
  2026). A Python client generated from the released contract, run against
  the released service on its own example packs, with no Core checkout
  and no Core process: twelve of fourteen probes passed, among them the
  offering, creating and reading an activation, the action context, the
  step prompt and the error forms. The two failures are gaps on the
  client's side: a "not modified" answer is raised as an exception, and
  the contract document in its own format cannot be decoded by the
  generated client. The Java client had not yet been run against a
  current build.
- **Reading.** The generated client is the established route for a first
  consumer. Which semantic contract the
  technical contract is taken to express is the open matter on semantic
  collaboration contracts.
- **Delivery is partly offered by the provider.** The composed prompt for
  a step is a read of the service, so putting guidance into a performer's
  form is not only a consumer's work today (*relayed*, E7).
- **A consumer's mechanisms inside the provider's contract** (*read*,
  *relayed*): a consumer's worktree identity on the wire, a fingerprint
  taken over a consumer's configuration files, fixed names of one tool's
  guards, and skills that expand to that tool's command line. Removal of
  the first two is authorised bounded engineering in Charter, subject to
  compatibility assessment.

### Relevant Core capabilities

Core is read here as a prospective consumer. It is not the specification
of what a consumer needs (**Decided**,
[ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md);
the supplementary commission of 12 December 2026).

| In Core today | In the intended collaboration it is | What must survive | Evidence |
|---|---|---|---|
| Its own resolution of guidance | A consumer-side reproduction of R6, and the operational authority today | An answer where the work is, offline; refusal when governance cannot be read | *dated*, *relayed* |
| Its activation ledger | The operational record for R5 today | Recovery, comparison and offline use, which a copy may give | *relayed* |
| No single boundary for guidance: the offering is reached through a set of facades and a number of direct reaches kept in a shrink-only baseline; writers of the activation ledger bypass its interface; the calls that resolve governance for work are on no interface | Three things with three different degrees of separation: reading the offering, keeping what is in force, and resolving for work. There is no one place at which resolution could be asked of another party today | Whatever is built first on the consumer's side is a port, the consumer's own to design | *relayed*, E7, read at Core `5db8b1c` and `1d1a0c0`. An earlier relayed statement here, that offering reads sit behind one boundary, was wrong: that module's own text says it is not a runtime door |
| No service pin, client, token or routing | Core is not a consumer | — | *relayed*, E7 |
| The record of a directly invoked operation, with a governance reference | The consumer-side keeper of the reference | It is already the right shape | First Assembly, *dated* |
| No governance reference on a Mission's records | A missing reference | — | *dated* |
| Lane and state names; behaviour keyed on one recipe's name | One recipe's lifecycle, held in code | A recipe says which shared fact each state establishes | *dated* |

### Doc Kitty

**Decided** ([the Architect's revised rulings of 12 December 2026](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#9-governing-purpose), section 9): organisations
"document them using Doc Kitty". Documenting established ways of working
is therefore one of the three things the ecosystem offers an organisation
that uses no coordinating tool, beside establishing them and distributing
them.

A general-purpose documentation toolkit. It bears here in three ways.

- **It renders what R1 and R3 need.** Open Packs' pack pages and site, and
  this site, are built with it (*read*). A selected set of practices
  rendered as one page a person reads would be the same technique on a
  different input.
- **Its documentation convention is itself a way of working** that no pack
  yet states (*relayed*).
- **A term.** Doc Kitty's own "documentation charter" file uses *charter*
  in a further sense beside the four on the
  [Charter domain](./domain/charter-domain.md) page (*relayed*). Recorded
  as terminology drift; not reconciled here.

## What is a consumer's own

Mechanisms that belong to a consumer, the legitimate need behind each,
and how the intended design meets that need without placing the mechanism
in the provider. **Candidate.**

| A consumer's mechanism | The need behind it | Met by |
|---|---|---|
| A local file as the authority for what is in force | Offline work; recovery | A copy that names its revision (G-K11) |
| A service lifecycle owned by the consumer's launcher | An answer where the work is | Any arrangement the deployer chooses (**Decided**) |
| The consumer's state and step names as fixed vocabulary | A recipe the consumer can follow | The recipe states them, as content |
| Fixed guard names | A recipe can require a check | The recipe names a check; whoever follows it binds it |
| "Everything applies" where nothing was selected | A useful start with no decisions | A named, deliberately small starting selection; the default itself is an [open policy point](../plans/open-decisions.md#how-expectations-from-several-contexts-combine) |
| The consumer's file layout | Interchange | Alignment of content, not of file shape |

## Evolutionary alternatives

### Capability before integration

*Direction, as relayed.*

```mermaid
flowchart TD
    LEG["An existing tool that is useful to its users now<br/>(the Legacy undertaking)"] --> I["A later integration undertaking"]
    ARC["The intended architecture<br/>(this reference)"] --> C["Charter and Open Packs evolved<br/>and qualified on their own"]
    C --> T["A stable integration contract<br/>and its guarantees"]
    T --> I
    I --> R["Responsibilities transferred;<br/>redundant governance removed"]
```

*After the diagram in the delegate's debrief, with its labels expanded.
Two undertakings run in parallel and meet later. Not a schedule.*

- **Two tracks that do not wait for each other.** One delivers "a sensible
  working CLI to existing users". The other establishes the intended
  architecture and evolves Charter and Open Packs towards it. "Neither
  undertaking should wait unnecessarily for the other."
- **Evolve before stabilising.** Charter "is currently unwired and
  pre-stabilisation". "Backwards compatibility with earlier RCs is not a
  present architectural requirement; keep actual cooperating components
  coherent and preserve meaningful security, data integrity, intellectual
  fidelity and verification. Avoid aliases, dual mechanisms and migration
  infrastructure without an identifiable need." A stronger commitment to
  compatibility is made "when preparing actual consumer integration".
- **Integration is a transfer, not an addition.** "When Charter is
  independently useful and qualified, establish the integration contract
  and compatibility commitment." Then "a coherent integration undertaking
  (which may be executed in increments): transfer governance
  responsibilities out of Core, adapt the consumer, remove redundant
  legacy mechanisms and preserve required guarantees. Do not permanently
  run duplicate governance authorities."
- **A working hypothesis, stated as one.** That the entanglement of
  governance in the existing tool impedes its evolution is "a working
  hypothesis, not established causation".

**Decided** ([the Architect's revised rulings of 12 December 2026](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#6-integration-preparation), section 6, E7-D4, labelled E-D4 on the earlier sheet): "Retire the proxy/shadow
approach as the intended target architecture. This does not prohibit
justified temporary transition mechanisms." The revised rulings also
refine N1: "Preserve reviewable and attributable governance changes,
including the Git-based PR-review journey. Distinguish proposals,
established governance and historical evidence. A committed export is a
promising realisation, not a universal domain requirement." They add:
"Core integration remains a later coherent undertaking."

**How the six alternatives below stand against this direction**
(interpretation). A consumer that proxies or shadows the capability
beside its own engine is AA-3 in standing form; as a target it is now
retired by decision, and as a bounded transition it is not prohibited. AA-1 and AA-2 are what "independently useful and
qualified" asks for first. AA-5, executed in increments, is the shape the
direction gives to integration. AA-3 as a standing arrangement is what
"do not permanently run duplicate governance authorities" excludes. AA-4
and AA-6 are ways of cutting increments, to be judged when the integration
undertaking is commissioned, and AA-6 needs two things that do not exist.
None is ratified, and the choice of the initial integration
responsibility is still open.

**What success would look like**, in the debrief's words: an "independent
Charter consumer can establish and consult useful governance without
Core"; "real packs preserve intellectual reasoning and contextual
variation"; "humans and agents receive relevant guidance and exercise
legitimate discretion"; the "integration contract is sufficiently coherent
to support a real compatibility commitment"; "later Core integration
removes redundant responsibilities and improves extensibility rather than
adding another layer"; and "capabilities remain useful if particular
consumers or tools are replaced".

### The alternatives

How the intended collaborations could come into use. Six alternatives,
none ratified. The first threshold, one consumer usefully asking what
applies, needs no decision about meaning. A full transfer of operational
responsibility needs most of the open decisions and the Architect's
authorisation. The release planning assumption (a stabilised 4.0, a later
5.0 with Charter) is unchanged and no change to it is proposed.

| | Alternative | Gives | Costs |
|---|---|---|---|
| AA-1 | **Content first.** People and agents read the material and a rendered selection; nothing is asked | Use by anyone, with no service | No narrowing, no force, no change notice |
| AA-2 | **New work first.** The capability is used by work that has no governance mechanism to displace | Real use with one authority per piece of work; evidence of generality | Says little about existing coordinated work |
| AA-3 | **Read beside.** A consumer asks and records the reference while still following its own engine | The reference appears early | Two answers for one piece of work; invites fitting the provider to the consumer; no natural end |
| AA-4 | **By kind of content.** Some kinds from the capability, others from the consumer's ledger | Early dependence at low stakes | The consumer assembles "what applies" from two sources |
| AA-5 | **One transfer.** Authority moves once, at a release boundary | No coexistence; one moment to check guarantees | Late feedback; everything must be true at once |
| AA-6 | **By responsibility.** Resolution first, against a document the consumer supplies; the record of what is in force later | One authority per fact throughout; uses the deterministic function directly | Two things that do not exist. On the consumer's side, a single place at which resolution is asked. On the provider's side, a read that resolves a supplied document and stores nothing: today a stored document becomes the record, by the service's own ADR-0084. Decider, basis and uptake stay with the consumer meanwhile |

The six are set out with their trade-offs, thresholds and retirement in
the research record. AA-6 was first proposed on a relayed reading of
Core that has since been corrected (see
[relevant Core capabilities](#relevant-core-capabilities)); it remains an
alternative, and is dearer than it first appeared. The choice among them for existing work is the open
"initial integration responsibility and transitional activation
arrangement".

## Open

All on the
[worklist](../plans/open-decisions.md#charter-matters-left-open-on-12-december-2026):
the semantic collaboration contracts and so the standing of the published
contract; normative force; workflow artefacts; the initial integration
responsibility; the first dedicated non-software consumer. In design
elsewhere, and to be reconciled here: the representation of an applicable
environment; values and creeds; the service's functional structure in
detail; generated-client integration; release readiness.

## Sources

- The design preparation and assessments this page summarises, kept as
  research and not as guidance:
  [Wayfarer](https://github.com/spec-kitty/wayfinder/blob/e16f726/docs/research/wayfarer-charter-open-packs/README.md) (evidence on a working branch, at `e16f726`),
  pages 1, 6, 7 and 9 (that branch is not merged), and the
  [consolidated research transfer](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/productivity-stack-2026-12/README.md)
  with the two specialists' findings.
- E2's account of the machinery, for the confirmations and corrections
  marked E2: `spec-kitty/spec-kitty-charter`, branch
  `claude/e2-charter-machinery` at `2db5fd0`,
  `docs/plans/engineering-notes/charter-machinery-e2-2026-12-12.md`.
  Relayed by that session on 12 December 2026 and not read at source
  here.
- E3's review of Open Packs content, for the counts, the history of
  declared strength and the three kinds of fidelity:
  `spec-kitty/spec-kitty-open-packs`, branch
  `claude/open-packs-content-review` at `f6ed0b7`. Relayed by that session
  on 12 December 2026 and not read at source here.
- E7's interim facts on generated clients and on Core's boundaries,
  relayed by that session on 12 December 2026; its report is to be on
  `spec-kitty/spec-kitty-charter`, branch `claude/e7-client-integration`,
  `docs/plans/engineering-notes/core-client-integration-2026-12-12.md`,
  not read here.
- [The Architect's authorisation of 12 December 2026 to construct the
  first applicable-environment increment](../context/architect-authorisation-2026-12-12-enlightened-kitty-i1.md).
- [The Architect's revised rulings of 12 December 2026 on the afternoon
  decision sheet and the journey analysis](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md),
  for the statements marked with them. They supersede the
  [earlier afternoon decision sheet](../context/architect-rulings-2026-12-12-afternoon-decision-sheet.md)
  where the two differ, "notably A1, N1–N3"; the earlier record is cited
  here only as history.
- [The Architect's rulings of 12 December 2026 on the afternoon decision
  sheet](../context/architect-rulings-2026-12-12-afternoon-decision-sheet.md), for the statements marked with them: section A
  (A1, A2), section B (B1, B3), section C (V-B, V-D), section E (E-D4,
  N1, N2) and the general direction. Prepared by the Architect's delegate
  as proposed rulings and given by the Architect.
- [The design transfer of 12 December 2026 by the Architect's delegate](../context/design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md),
  "Charter: knowledge, composition and delegated judgement", for
  everything marked *Architect-endorsed direction, relayed* or
  *direction, as relayed*. Its own status: "Architect-endorsed conceptual
  direction and design investigation input. Not an implementation
  specification". Its
  [provenance section](../context/design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md#11-provenance-and-status)
  names what the Architect endorsed: the distinction of philosophy,
  practice and procedure, the guidance on avoiding and adapting, the
  normative distinctions, open composition, Principle as a concept and
  the definition of Paradigm. The wording, diagrams and examples are the
  delegate's.
- Two debriefs of 12 December 2026 by the Architect's delegate, conveying
  the Architect's clarification of that day, for everything marked
  *direction, as relayed*:
  ["Capability before integration"](../context/design-debrief-2026-12-12-capability-before-integration.md) and
  ["Recover the purpose"](../context/operational-debrief-2026-12-12-recover-the-purpose.md). They are the delegate's
  wording; the Architect's own words are not in them.
- [The Architect's rulings of 12 December 2026 on intellectual
  representation](../context/architect-rulings-2026-12-12-intellectual-representation.md), D5 to D10.
- E8's release-readiness assessment, for the classification of gaps and
  the guarantees served in part: `spec-kitty/spec-kitty-charter`, branch
  `claude/e8-release-readiness` at `b0a7e55`,
  `docs/plans/engineering-notes/charter-release-readiness-2026-12-12.md`,
  section 7. Relayed by that session on 12 December 2026 and not read at
  source here.
- [Hidden Treasure](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/hidden-treasure/README.md)
  and
  [First Assembly](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md),
  for the dated rows.
- [Direction of 12 December 2026](../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md):
  the Decided statements cited.
- [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md)
  and
  [ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md).
