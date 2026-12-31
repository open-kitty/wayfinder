---
title: Strategic direction
description: The Architect's strategic direction since 2026-12-01 - Charter stability first, a deterministic Charter deployed independently, integration as a near-term objective.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Plan
kind: Planning
tags: [strategic-direction, charter, integration, roadmap]
sidebar:
  order: 0
related:
  - ref: context/architect-direction-2026-12-01-ecosystem-composition
    note: The direction itself, verbatim but for one shortened sentence. This page organises it.
  - ref: context/architect-direction-2026-12-01-core-adapts
    note: The direction on Core, Charter and Events, verbatim.
  - ref: context/architect-direction-2026-12-01-coherence
    note: The direction on ADR-0004, Wayfinder's purpose and architectural coherence.
  - ref: context/architect-direction-2026-12-01-reconciliation
    note: The direction on the reconciliation; it fixes the confirmed scope of ADR-0004.
  - ref: context/architect-interview-2026-12-01
    note: The Architect's seven answers of 2026-12-01, cited below as "interview, answer n".
  - ref: context/architect-direction-2026-12-12-sense-making-and-charter-boundary
    note: The direction of 2026-12-12 on Charter's deterministic boundary, independent deployment and the bounded continuation, cited below as "direction of 12 December".
  - ref: context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout
    note: The closeout decisions of 2026-12-14 on the first increment and on adoption.
  - ref: context/architect-answers-2026-12-21-keystone-reconciliation
    note: The Architect's answers of 2026-12-21; answer 7 supersedes the Legacy release's own-track sentence.
  - plans/roadmap
  - plans/charter-integration-dependencies
  - plans/composition-experiment
  - plans/discussion-agenda
  - plans/architectural-elaboration
  - ref: adr/0001-architectural-authority-and-knowledge-lifecycle
    note: The authority model, unchanged.
  - ref: adr/0003-wayfinder-scope-authority-and-views
    note: Wayfinder's scope, unchanged.
---

# Strategic direction

*Plan.*

This page sets out what the Architect directed on 2026-12-01, and what
the direction of 12 December 2026 adds to it: what the ecosystem works on
first, and how Wayfinder supports that work. It is direction, not a design
decision.

Sources, all of 2026-12-01:
["From architectural preparation to ecosystem composition"](../context/architect-direction-2026-12-01-ecosystem-composition.md);
the direction on
[Core, Charter and Events](../context/architect-direction-2026-12-01-core-adapts.md);
the direction on
[ADR-0004, Wayfinder's purpose and architectural coherence](../context/architect-direction-2026-12-01-coherence.md);
the direction on the
[architectural reconciliation](../context/architect-direction-2026-12-01-reconciliation.md);
and the Architect's
[seven answers](../context/architect-interview-2026-12-01.md), cited below as
"interview, answer *n*". Since 12 December 2026 also the
[direction of 12 December](../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md), parts 2 and 3.

Some names used on this page. **Charter** is the capability that determines
which guidance and governance apply to a piece of work; see the
[Charter overview](../architecture/domain/charter-domain.md). **Core** is the existing
spec-kitty implementation, which today carries several responsibilities at
once. **Legacy** is a historical name for Core's 4.0 release line, and
**rc9** is a release candidate of that line. The
**successor** is the intended architecture
that Wayfinder describes. The [glossary](../context/glossary.md) has an entry
for each.

## The direction

The direction has five priorities:

1. **Charter first.** Making the Charter service stable, easy to reach and
   useful in practice is the immediate engineering priority.
2. **Maturity before automation.** Each capability becomes mature on its own
   before anyone automates its composition with the others.
3. **Integration soon.** Integrating the ecosystem is a near-term objective.
   It does not wait until the whole successor architecture is specified.
4. **Guidance alongside the work.** Wayfinder guides this work while it
   happens. It is not a prerequisite for all implementation.
5. **Practice informs design.** What the work teaches is brought back into
   the architecture.

In the Architect's words: "The objective is to move from architectural
preparation towards useful, coherent system composition."

### What the direction of 12 December adds

The [direction of 12 December](../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md) keeps the five priorities and adds:

- **A deterministic Charter.** "Charter shall remain a purely deterministic
  service. It shall not contain an AI or reasoning component responsible
  for interpreting environmental forces, determining practical suitability
  or exercising judgement." "Actors, whether human or agent, remain
  responsible for interpreting the circumstances, assessing applicability
  and suitability where judgement is required, and deciding which
  approaches to use within their delegated authority." "Applicability and
  suitability are distinct concepts. Suitability does not imply
  obligation." See
  [a deterministic service, judgement with actors](../architecture/domain/charter-domain.md#a-deterministic-service-judgement-with-actors).
- **Independent deployment.** "Independent Charter deployment is endorsed.
  The deployer should determine the service lifecycle. Core-managed startup
  may remain a supported deployment arrangement, but must not be an
  architectural prerequisite."
- **Ownership of artefacts.** "Do not assume that the tool consuming an
  intellectual artefact must own or publish that artefact."
- **A representative scenario.** "The COBOL-to-Java migration book
  discussed with [the Architect's delegate] will serve as a representative
  mixed-domain collaboration scenario."
- **A bounded continuation**, authorised in the components'
  own repositories: Open-Packs content clarified for purpose, importance,
  applicability and rationale (U-1), without a new normative schema and
  without mechanically downgrading existing requirements; Charter #701
  (build-tool integrity); Charter #127 (removing incidental Core-specific
  request assumptions, subject to a compatibility assessment); reproducing
  a suspected pack identifier collision; correcting demonstrably outdated
  Charter documentation; and qualifying the 29 outstanding user-journey
  scenarios, where "Changing documentation status alone does not constitute
  qualification." Consequential interface, governance or architectural
  changes remain subject to referral.
- **Open for further design:** the semantic collaboration contracts
  (D-A); normative force, contextual preferences and requester discretion
  (D-C); ownership and portability of intellectual workflow artefacts
  (D-M); the initial integration responsibility and transitional
  activation arrangement; and the first dedicated non-software consumer.
  They are one entry on the
  [worklist](./open-decisions.md#charter-matters-left-open-on-12-december-2026).
- **Release planning unchanged.** "No change to the 4.0/5.0 release
  planning is authorised." See [the Legacy release](#the-legacy-release).
  **Superseded** by [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md#4-one-evolving-product-line-d-10),
  section 4 (16 December 2026), and on 19 December 2026: 4.0.0 is the Core CLI release,
  Charter integration gates it, and "The successor release version is not
  predetermined" (**Decided**, [answers](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), A1 to A3).

The Architect has also named the
[Sense-making meta model](../context/sense-making-meta-model.md) as a
conceptual foundation for Wayfinder, Charter and OCDD.

### The direction applies now

The Architect's stated direction guides work from the moment it is given. An
accepted decision record is the durable form that follows (interview,
answer 7). So the direction quoted here guides work today. Guiding work is
not approval: this page is a draft until the Architect's approval act
(ADR-0001 §2). The part of the direction on who adapts is an accepted
decision,
[ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md).
Engineering progress approves nothing.

### What the direction says about Charter

- **Who uses Charter first.** "Any client, agent or human. Usability is
  determined by the scenario or "can this be used to achieve my goal/describe
  how to do it?"" (interview, answer 3). Charter is usable on its own when a
  client can do that without any other Spec Kitty component.
- **Which copy of the selected governance is the record.** "In a multi-user
  environment, the service wins by default. Though, in general: the service is
  autorative, the local copy serves to identify discrepancies, or recover from
  failed persistance/changes. The operator decides what happens." (interview,
  answer 4). A local copy "does not constitute a competing source of
  authority", and the operator decides how to respond to a discrepancy, not
  which copy is authoritative
  ([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
  section 2). The Architect asked the Charter team to examine the
  difference with Charter's ADR-0033, which called the local file "the
  source of truth", and to propose explicit supersession where necessary.
  Charter did so: its ADR-0084, accepted on 5 December 2026, says "The
  service's stored activation document is the authoritative active
  charter", and that a local copy is optional and never competes; it
  supersedes ADR-0033 d1 to d3 (evidence: spec-kitty-charter `docs/adr/0084-the-charter-service-holds-the-authoritative-active-charter.md` at `914d0e6`, Accepted,
  5 December 2026; first reported in the
  [consolidated research transfer](https://github.com/open-kitty/wayfinder/blob/main/docs/research/productivity-stack-2026-12/consolidated-research-transfer.md),
  section C). This is intended authority. Operationally, Core's own
  activation ledger is still the only owner, because Core does not call
  the service (same source, section D). Intended authority transfers
  nothing until an authorised transition
  ([ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)).
  *Since 21 December 2026* Core's `main` holds no such ledger and asks the
  service ([what changed](../architecture/candidate-realisations.md#what-carries-the-responsibilities-today)).
  More on the [Charter page](../architecture/domain/charter-domain.md#authority-and-local-copies).
- **Governance is live.** When a pack is updated, the update takes effect for
  the projects that use it, and work in flight sees the change. This is the
  intended design, not a limitation (interview, answer 5). Charter's
  ADR-0085, of 5 December 2026, now agrees: governance is live unless the
  active charter pins a version, as the operator's choice; it supersedes
  ADR-0033 d7. *Since 21 December 2026*, read with Keystone ruling Q4
  (**Decided**): publishing a revision does not adopt it, and the
  consumer's update preference decides; "live" is one such preference
  ([Charter domain](../architecture/domain/charter-domain.md#evolution-and-applicability)) (evidence: spec-kitty-charter `docs/adr/0085-governance-is-live-a-pack-update-applies-at-once-unless-the-active-charter-pins-a-version.md` at `914d0e6`, Accepted). The service as
  built does not yet honour a pin (evidence: the
  [consolidated research transfer](https://github.com/open-kitty/wayfinder/blob/main/docs/research/productivity-stack-2026-12/consolidated-research-transfer.md),
  section D). Being able to reconstruct what applied to earlier work is a
  complementary capability, not an alternative; see the
  [Charter page](../architecture/domain/charter-domain.md#live-governance-and-historical-provenance).
- **How guidance reaches whoever does the work.** Two ways, which
  complement each other: the performer consults what applies, or finds it
  delivered in the native form of its harness. Delivery "should provide
  independent utility without requiring a Mission, Core's historical
  governance machinery or compulsory CLI mediation", and a native form
  keeps "authoritative meaning, provenance and applicable normative
  distinctions" ([commission of 16 December 2026](../context/architect-direction-2026-12-16-operation-native-kitty.md)). The Architect's
  [disposition of the same day](../context/architect-disposition-2026-12-16-native-kitty.md) decides the bounds: a native artefact
  may be a pointer, the objection being to unnecessary compulsory
  mediation (D2); harness adaptation, environment provisioning and product
  composition are distinct responsibilities that may share an
  implementation (D3); and delivery is proportionate with authoritative
  access, never silently omitting a consequential obligation (D4). The
  rest of the reading is a *Candidate*, on
  [harness adaptation](../architecture/logical-architecture.md#harness-adaptation).
  The first answer above, "Any client, agent or human", already implies
  the first way. Research of 15 and 16 December found the first way
  workable for a capable contributor on a bounded task, with
  qualifications, and found that what the existing implementation
  delivers natively mostly leads back to its own command line: in the
  Architect's words, "diminished independent utility despite increasing
  integration breadth" (evidence, accepted with its counterexamples and
  limits by the disposition:
  [Bike Shed](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bike-shed-2026-12/README.md),
  [Unencumbered Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/unencumbered-kitty/findings.md) and
  [Native Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/README.md);
  each states its limits).
- **How Charter is deployed.** Independently, with the lifecycle chosen by
  whoever deploys it; a start managed by Core is one supported arrangement,
  not a prerequisite (direction of 12 December). Charter's ADR-0011 (one service per worktree, started by Core) appears
  overtaken by the endorsement of independent deployment (*Candidate*
  reading, not directed); it is already superseded in part by ADR-0034
  (local and hosted deployment options); whether to amend it is Charter's
  (evidence: spec-kitty-charter `docs/adr/0011-seam-runtime-fail-closed-daemon-and-freshness.md` and spec-kitty-charter `docs/adr/0034-local-and-hosted-deployment-options.md` at `914d0e6`).

## What changes

| Before | Now |
|---|---|
| The [inception dossier](../context/inception-dossier.md#10-two-independent-development-tracks) gave a provisional sequence for successor development that began with Wayfinder and higher-level invariants, and came to "finalise and integrate Charter" later. It called itself "provisional sequencing, not a fixed schedule". | Charter's stability and practical use come first. See the [roadmap](./roadmap.md). The dossier is a historical record and is not rewritten. |

## What Wayfinder is for

Wayfinder says where we intend to go and how we intend to get there. It is a
compass as well as a map. The table of the six concerns it keeps apart, and
where each one lives, is on the [documentation home page](../README.md).

Wayfinder centralises architectural knowledge and direction. Engineering
responsibility stays with the components. In the Architect's words, it is
"not merely a repository of architecture descriptions, nor is it intended to
become a centralised operational approval system". A design dependency is
not a phase gate.

### Knowing and knowing how

Wayfinder is knowledge: what the architecture is meant to be, why, and how we
intend to get there. Charter is applicable ways of working: the guidance,
practices and constraints that apply to a piece of work. Wayfinder does not
prescribe how contributors work; that belongs to Charter. The human stays in
charge.

The Architect puts it this way
([reconciliation](../context/architect-direction-2026-12-01-reconciliation.md),
section 1), using the French words for knowledge ("savoir") and know-how
("savoir-faire"): "Wayfinder provides architectural savoir: the map, the
compass, and the rationale behind both. Charter provides applicable
savoir-faire. The human remains in charge."

```mermaid
flowchart TD
    W["Wayfinder<br/>Architectural knowledge<br/>Architecture, rationale,<br/>destination, direction"] --> J["Human and agent contributors<br/>Contextual understanding and judgement"]
    C["Charter<br/>Applicable ways of working<br/>Practices, governance,<br/>applicable guidance"] --> J
```

The arrows show what informs a contributor's judgement. Wayfinder and Charter
are independent: this documentation and its published site are meant to be
useful to people and agents with no integration with Charter. "The map and
compass support the navigator. They do not command the ship."

## What does not change

- **Who decides.** The Architect approves architectural knowledge by the act of
  [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).
  Components keep authority over their own contracts and design.
- **What Wayfinder describes.** The intended architecture
  ([ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md)). Research
  and experiment records are [evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md), kept apart
  from guidance.
- **How design is done.** The [design handbook](../handbook/README.md) stands.
- **The discussion agenda.** It stays "available for subsequent architectural
  sessions. It is not a checklist that must be completed before integration
  can begin."
- **The Legacy release.** The 4.0 line keeps its own track and its own
  qualification. This direction does not widen it. *Open since 20
  December 2026:* how this reads against the
  [answers of 19 December](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), A1 and A2, is a question for the
  Architect
  ([open decisions](./open-decisions.md#whether-the-40-line-still-keeps-its-own-track)).
  *Since 21 December 2026*, **superseded** (**Decided**,
  [the Architect's answer 7](../context/architect-answers-2026-12-21-keystone-reconciliation.md#7-the-40-line-keeps-its-own-track-and-capability-before-integration-are-superseded)):
  there is one evolving product line
  ([ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md#4-one-evolving-product-line-d-10),
  section 4), and "Successful Charter integration is a release gate for
  Core 4.0.0"
  ([answers of 19 December](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md),
  A2). The sentence is kept as the direction of its day.

## Direction, open semantics and implementation proposals, kept apart

| Kind | Example | Where it lives | Who settles it |
|---|---|---|---|
| **Strategic direction** | "Charter service stability, accessibility and practical utility constitute the immediate engineering priority." | This page and the [roadmap](./roadmap.md) | The Architect, by direction |
| **Unresolved semantic decision** | Who holds the authority to move running work to another definition. | The [open decisions](./open-decisions.md) | The Architect and an adviser in design sessions; ratified by ADR-0001 |
| **Implementation proposal** | A start script and a read script for the Charter service. | The component's own repository | That component, within its authority |

A strategic direction does not answer a semantic question, and an
implementation proposal does not become architecture by being built.

## Conditions for the first automated integration

The direction sets five conditions on the shape of the first automated
integration:

- Charter keeps authority over its applicable guidance and over resolving
  governance. The direction of 12 December confirms that this resolution remains
  deterministic; judging suitability stays with the actors.
- The capability that coordinates work uses Charter's capabilities "without
  unnecessarily reproducing them".
- The integration leaves fewer competing semantic authorities, not more:
  "Integration should reduce, rather than increase, competing semantic
  authorities."
- Provenance, failure behaviour and operational guarantees are understood.
- No integration infrastructure or compatibility machinery is built on
  speculation, without a demonstrated need.

**Decided** ([closeout decisions of 14 December 2026](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md),
sections 1 to 3). The first meaningful responsibility-transfer increment
is "establishing project governance in Charter, consulting it from
Charter and delivering the resulting guidance to actual operational
consumers". Offering registration, retrieval and client preparation
support it; replacing the backing of an offering interface "does not
constitute meaningful responsibility transfer". This supersedes the
offering-read-first increment of the
[rulings of the same day](../context/architect-rulings-2026-12-14-roadmap-and-integration.md)
(R-3). The Core command line consumes governance; it is no longer where
the first increment is defined.

Commissioning preparation, accepting useful contributions, adopting
Charter as an operational product dependency and publishing an
integrated product are four separate decisions. Preparation is
commissioned. Adoption "remains an explicit subsequent Architect
decision", and there is one product line, with no long-lived successor
branch. The first dedicated non-software consumer stays open
([D-14](./open-decisions.md#charter-matters-left-open-on-12-december-2026), the earlier register's).

What is known about each condition is set out under
[dependencies for Charter stability and initial integration](./charter-integration-dependencies.md);
the progression is on the [roadmap](./roadmap.md).

## Core adapts to the intended contracts

When Core and the intended Charter or Events contract disagree, Core adapts.
Nobody changes Charter or Events only to suit Core's history. A difference is
examined first; it need not be a fault on either side, and a real defect in a
contract is raised separately, with evidence. This fixes who adapts. It does
not fix how Core is built in future. The decision, the wider principle behind
it and the steps to follow are in
[ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md).

Since 11 December 2026 this is qualified for Events only: Core is not
required to conform to an intended Events contract that has not been
sufficiently described. *Since 26 December 2026* the published OpenAPI
contracts of Events are authoritative
([ruling](../context/architect-ruling-2026-12-26-events-full-cut.md)); the semantic contract, which says who owns each
meaning, is still not described
([contracts](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation)). The Charter
obligation stands as written
([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)).

### Planning from the intended contract

The Architect calls this "the most often overlooked planning approach". It
changes the first question asked about any work that touches the boundary
between Core and Charter or Events (the two questions below are the editors'
framing):

| Planning that starts from Core | Planning that starts from the intended contract |
|---|---|
| What must the contract become so that Core need not change? | What does the contract intend, and what must Core or its adaptation layer change to use it? |
| A difference is logged against Charter or Events. | A difference is examined first: what is the intended contract, what does Core actually do, and what kind of difference is it? |
| An upstream change is justified by Core's convenience. | An upstream change needs a violated guarantee or an unmet product requirement, with evidence. |

How this looks from the side of the logical responsibilities is on the
[logical architecture](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation)
page.

### Three things kept apart

The Architect's advisers propose keeping three efforts separate: qualifying
the Legacy release, maturing Charter and Events independently, and composing
the successor. The Architect has confirmed the first: Legacy qualification
stays separate, and release decisions remain the Architect's.

### The Legacy release

> [!NOTE]
> **Superseded in part, kept as history.** The 4.0/5.0 assumption below
> was overtaken by [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md#4-one-evolving-product-line-d-10), section 4 (one evolving product line,
> RC9 its baseline; accepted on 16 December 2026), and by the Architect's
> [answers of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md): "4.0.0 refers to the Core CLI
> release" (A1); "Successful Charter integration is a release gate for
> Core 4.0.0" (A2); "The successor release version is not predetermined"
> (A3). The text below is unchanged.

The release planning assumption is a stabilised Core 4.0 after Legacy
qualification, and a later 5.0 with Charter integration. The Architect
asked that the separation be retained as the current assumption, while
keeping release sequencing, architectural evolution, engineering
dependencies, incremental adoption, transfer of operational responsibility
and retirement of superseded mechanisms apart: "These need not share
identical boundaries or occur simultaneously." (supplementary commission
of 12 December 2026, section 3, kept as
[historical research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/productivity-stack-2026-12/supplementary-commission.md)).
"No change to the 4.0/5.0 release planning is authorised" (direction of
12 December).

Legacy gets no new service integration for the sake of the successor
architecture. Charter and Open Packs (the repository of published packs) do
not have to stay compatible with rc9. Core's current main branch may still be
examined for integration assessment and research, "without granting its
implementation normative authority over the intended contracts".

## Keeping architectural coherence

The Architect has stated a working hypothesis: engineering decisions that
each make sense locally may add up to architectural compromise when
contributors lack architectural context, responsibility boundaries or
strategic orientation. Wayfinder may be one of the candidate interventions;
that is a candidate, not a finding. The problem statement, the hypothesis and
the research that tests it are kept as
[research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md), not here.
The principle that guides it: "A contributor must understand not only what
they are trying to accomplish, but also what must remain true whilst
accomplishing it."

## The evidence behind the direction

Two investigations stand behind the direction of 2026-12-01, and one
assessment behind that of 12 December.

| Evidence | What it shows | Limits |
|---|---|---|
| [Operation Rosetta](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/README.md), 2026-11-30: a reading of the Charter ecosystem's documents, contracts and source | What the Charter ecosystem can express, and how the existing consumer uses it | The Java Charter service was not run; live probes used Core's Python charter |
| [Productivity stack assessment](https://github.com/open-kitty/wayfinder/blob/main/docs/research/productivity-stack-2026-12/consolidated-research-transfer.md), 2026-12-12: Charter triage, Open-Packs content review and design preparation | Charter's release candidate rc.3 runs on its own; its resolution is already deterministic; Core does not use it; pins are dropped, force does not reach the answer and applicability is mostly prose; Charter delivery has stalled since 28 November | Sessions started by one dispatching session, not independent of one another; most Charter issues classified from their titles; the design session did not read Core |
| Operation First Light, 2026-12-01: an assessment that ran the Charter service | The Charter service, built from its main branch and run without Core, registered packs, composed and changed an Active Charter (the governance in force for one project), resolved guidance for a task and traced its provenance | One assessment in one agent session; seven of eleven checks demonstrated, three with friction, one gap. Being recorded in the Charter repository, not here |

Rosetta never ran the Charter service. First Light did, so that caveat no
longer applies to the operations First Light exercised, and to those only.
