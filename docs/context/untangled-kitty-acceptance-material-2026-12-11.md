---
title: Untangled Kitty architectural acceptance material
description: The recovered design material for Untangled Kitty - desiderata D-01 to D-27, invariants I-01 to I-08, journeys UJ-01 to UJ-17 with 85 acceptance criteria.
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, untangled-kitty, acceptance-criteria, desiderata, invariants, user-journeys]
authors:
  - Supplied by the Architect; recovered from the design conversation with an adviser
related:
  - context/founding-sources
  - context/architect-direction-2026-12-11-untangled-kitty
  - context/architect-direction-2026-12-11-untangled-kitty-reconciliation
---

# Untangled Kitty architectural acceptance material

> [!NOTE]
> **Source record.** "Operation Untangled Kitty — Architectural acceptance
> source material", supplied by the Architect on 11 December 2026 as a file,
> as a source recovery for pull request #26. It was given with this
> statement of its standing: "The acceptance material constitutes agreed
> design direction and candidate criteria, not blanket ratification of
> implementation consequences." It holds the design desiderata D-01 to D-27,
> the candidate invariants I-01 to I-08, the journeys UJ-01 to UJ-17 with
> their 85 acceptance criteria, ten architecture review criteria and four
> diagrams. It is written in the first person, as the design conversation
> was; its "Status and use" section calls it "agreed design material and
> candidate criteria", and its opening says how it was recovered. Who wrote
> each passage is not stated.
>
> The text is unchanged, except that: its title line is this page's title
> and its headings are one level lower; one adviser designation, used twice,
> is replaced by a neutral phrase in square brackets; and the link to the
> page it was recovered from, in a system outside this repository, is
> replaced by a neutral phrase. Its section numbers (3, 4, 5, 10) are those
> of the page it was recovered from. The companion file it names, the
> Switchyard synthesis, is held as research evidence. This page ratifies
> nothing and is not edited to track later decisions.

## The instruction it came with

The Architect's message of 11 December 2026 that supplied the file, with the
first-published Switchyard synthesis, unchanged:

> The outstanding source material for Operation Untangled Kitty has been recovered.
> Attached:
>
> * `untangled-kitty-architectural-acceptance.md` — consolidated original design material, containing D-01–D-27, I-01–I-08, UJ-01–UJ-17, all 85 associated acceptance criteria, ten architecture review criteria and four original Mermaid diagrams.
> * `operation-switchyard-synthesis-2026-12-10.md` — original Switchyard investigation synthesis.
>
> Incorporate these sources into the ongoing reconciliation of PR #26 under the existing commission.
> Preserve their identifiers, intended guarantees, provenance and epistemic standing. Reconcile current architectural descriptions where appropriate rather than merely appending another historical layer.
> The acceptance material constitutes agreed design direction and candidate criteria, not blanket ratification of implementation consequences. Switchyard findings constitute historical investigation evidence, not automatically current implementation facts or approved remedies.
> Use the recovered material to resolve source-availability gaps and refine the remaining architectural decision topics. Do not duplicate completed work or introduce additional administrative requirements.
> All existing authority boundaries remain unchanged. PR #26 remains open and unapproved. Hidden Treasure remains held.

The Switchyard file supplied is the first-published synthesis (63,757 bytes,
sha256 `23c3923217cac59f8a7bac207f671f3fb567c5e00a438d313a3c9636c1eea676`).
The [research page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md)
was derived from a later version (sha256 `ff397f71…`), which differs from it
only by one added block recording the operator's decision on AD-5; the lead
session compared the two files.

## Operation Untangled Kitty — Architectural acceptance source material

11 December 2026 | Source recovery for PR #26

Source: Wayfinder — Architectural assurance and remediation ([an external knowledge store] page), revision 65, initial constructive design, Switchyard reconciliation and subsequent coordination discussions. Initial text recovered from `untangled.md`; additional material transcribed from the live page. Original identifiers and acceptance wording retained; section layout consolidated and four original Mermaid diagrams restored from the page. D-25–D-27 were recorded as short formulations, not expanded requirements.

### Status and use

Agreed design material and candidate criteria, not blanket ratification of requirements, contracts or implementation. The current reconciliation commission governs terminology and authority. Invariants are semantic distinctions, not complete collaboration contracts; responsibility, beneficiary, applicability, discharge and failure remain to be established. Mission and Governed Operation are non-exhaustive arrangements. Preserve purpose and guarantees, not historical implementation. Use the companion `operation-switchyard-synthesis-2026-12-10.md` as historical investigation evidence, not current architecture or approved remedies. No new gate, mandatory inventory, implementation authorisation, PR approval or Hidden Treasure dispatch.

### 3. Design desiderata

I would establish these as the guiding qualities of the intended operational coordination domain. They provide a basis for evaluating alternative realisations later.

| ID | Desideratum | Intended benefit |
|---|---|---|
| D-01 | Proportionate coordination | Simple undertakings remain simple. |
| D-02 | Independent lifetimes | Activities, contributions, resources and assurance can evolve independently. |
| D-03 | Operational autonomy | Participants retain discretion within legitimate constraints. |
| D-04 | Asynchronous collaboration | Participants need not be simultaneously available. |
| D-05 | Execution independence | Coordination does not prescribe execution environments or mechanisms. |
| D-06 | Contribution independence | Useful results remain intelligible independently of their production environment. |
| D-07 | Semantic integrity | Operational facts, assessments, decisions and outcomes remain distinguishable. |
| D-08 | Non-interference | Participants do not inadvertently destroy or invalidate independently produced work. |
| D-09 | Practicable recoverability | Interrupted or unsuccessful activities leave intelligible recovery options. |
| D-10 | Dependency continuity | Required capabilities, information and contributions remain available or are appropriately substituted. |
| D-11 | Contextual governance | Expectations and decision authority remain applicable to the undertaking. |
| D-12 | Composability | Coordination, isolation, incorporation and assurance capabilities can be combined when needed. |
| D-13 | Operational intelligibility | Participants can understand what happened, what remains outstanding and what requires attention. |
| D-14 | Evolutionary adaptability | Existing operational mechanisms can be substituted without unnecessarily disrupting collaboration. |
| D-15 | Placement independence | Logical associations survive alternative physical arrangements. |
| D-16 | Storage independence | Domain semantics remain independent of storage mechanisms, whilst guarantees available through particular arrangements remain explicit. |
| D-17 | Topological flexibility | Appropriate individual, shared or parallel execution arrangements. |
| D-18 | Mechanical transparency | Participants need not manually orchestrate incidental persistence and retrieval. |
| D-19 | Review signal preservation | Coordination records do not unnecessarily obscure substantive results. |
| D-20 | Bounded accommodation | Coherent supported variation without unlimited operator-specific exceptions. |

#### Subsequent coordination desiderata

- D-21 Incremental coherence: meaningful assessable increments.
- D-22 Decomposition independence: decomposition does not unnecessarily prescribe execution arrangements.
- D-23 Selective concurrency: sequencing and parallelisation reflect expected benefits, dependencies and interference.
- D-24 Proportionate orchestration: bounded activity without unnecessary Mission-level administration.
- D-25 Recipe independence.
- D-26 Independent coordination dimensions (planning, orchestration, durability).
- D-27 Context separation independent of physical topology.

Source refinement: distinguish orchestration sophistication from administrative overhead in D-24.

I would place particular emphasis on D-01 and D-12.

Our existing machinery appears to make several useful capabilities available as an indivisible package. We want those capabilities to be independently useful and composable.

### 4. Independent lifetimes and relationships

[The qualification function]'s observations suggest that our conceptual model should be organised around relationships between independently meaningful concerns rather than a single overarching lifecycle.

```mermaid
flowchart TD
 U[Undertaking] -->|pursues| O[Objective]
 U -->|decomposes| A[Allocated work]
 U -->|depends on| B[Other undertaking]
 A -->|uses| E[Execution context]
 A -->|produces| C[Contribution]
 B -->|requires| C
 V[Assurance evidence] -->|supports claims about| C
```

*Illustrative relationships. Not an entity model, exhaustive relationship set or cardinality specification.*

The interesting part is not necessarily the individual concepts. It is the semantics of their relationships.

For example, a dependency may establish a need for continued availability without requiring preservation of the original execution environment.

A contribution might be transferred elsewhere, reproduced, incorporated, or replaced by an equivalent contribution.

What matters is whether the dependency remains adequately satisfied.

#### Candidate operational invariants

| ID | Invariant |
|---|---|
| I-01 | Termination does not establish fulfilment. |
| I-02 | Production does not establish acceptance. |
| I-03 | Acceptance does not establish incorporation. |
| I-04 | Incorporation does not establish permission to retire resources. |
| I-05 | Resource retirement does not extinguish outstanding dependencies. |
| I-06 | Historical evidence does not establish present applicability. |
| I-07 | Technical capability does not confer legitimate authority. |
| I-08 | An operation must not silently reverse independently produced changes. |

These are distinctions we must preserve. They do not imply that each requires a separate entity, event store, state machine or approval ceremony.

Sometimes several of these facts will legitimately become established through one action.

### 5. User journeys

I propose that we use the following journeys as design probes.

They deliberately include software and non-software collaboration. If our model works only for Git repositories, we have probably modelled the wrong domain.

#### UJ-01 — A simple individual undertaking

**Actor:** Individual contributor.

**Intent:** Perform a small, well-understood task and communicate its outcome.

1. Establish the intended outcome and relevant expectations.
2. Undertake the work using an existing environment.
3. Report the outcome and any relevant evidence.
4. Establish fulfilment according to applicable expectations.

**Acceptance criteria**

- AC-01.1: The actor can undertake the work without provisioning a dedicated execution environment.
- AC-01.2: No decomposition, delegation or incorporation activity is required unless relevant.
- AC-01.3: The outcome remains intelligible to another participant.
- AC-01.4: Completion does not require unnecessary administrative activity.

**Desiderata exercised:** D-01, D-03, D-05, D-13.

#### UJ-02 — Parallel independent contributions

**Actors:** Coordinator and multiple contributors.

**Intent:** Obtain several contributions without requiring contributors to work synchronously or interfere with one another.

```mermaid
flowchart TD
 U[Shared undertaking] --> A[Contributor A] --> R1[Result 1]
 U --> B[Contributor B] --> R2[Result 2]
 U --> C[Contributor C] --> R3[Result 3]
 R1 -.- V[Available for subsequent use]
 R2 -.- V
 R3 -.- V
```

**Acceptance criteria**

- AC-02.1: Contributors can progress independently.
- AC-02.2: Required inputs and relevant dependencies are intelligible.
- AC-02.3: Contributions retain distinguishable provenance.
- AC-02.4: Completion of one contribution does not implicitly terminate another.
- AC-02.5: Contributions can become available independently of their incorporation.

#### UJ-03 — Collaborative work in a shared environment

**Actors:** Two or more collaborating contributors.

**Intent:** Develop a shared result without unnecessarily isolating each participant.

Examples include pair programming, joint document editing and collaborative modelling.

**Acceptance criteria**

- AC-03.1: Participants can collaborate directly on a shared result.
- AC-03.2: Separate execution environments are not mandatory.
- AC-03.3: Appropriate interference protections can be applied where needed.
- AC-03.4: The shared result can be assessed without manufacturing individual artefacts merely for coordination purposes.

This is an important counterexample to treating lanes as a universal abstraction.

#### UJ-04 — Incorporating concurrent contributions

**Actors:** Contributors, integrator and relevant decision authority.

**Intent:** Incorporate independently produced contributions into a coherent result.

```mermaid
flowchart TD
 A[Contribution A] --> I["Incorporation activity: Domain-specific mechanism"]
 B[Contribution B] --> I
 I --> Q{Acceptable outcome?}
 Q --> P[Preserve and resolve]
 Q --> E[Establish outcome]
```

*One possible incorporation journey, not a mandatory acceptance sequence.*

**Acceptance criteria**

- AC-04.1: Coordination can express the need for incorporation without prescribing its mechanics.
- AC-04.2: The resulting state can be assessed against relevant criteria.
- AC-04.3: Conflicts and unsuccessful incorporation remain intelligible.
- AC-04.4: Unrelated contributions are protected from unintended modification.
- AC-04.5: Required original contributions remain available until their preservation obligations are satisfied.

#### UJ-05 — Contradictory research findings

**Actors:** Independent researchers and an analyst.

**Intent:** Retain and assess competing interpretations of a problem.

**Acceptance criteria**

- AC-05.1: Contradictory contributions can both be considered valid research results.
- AC-05.2: Acceptance does not require agreement between contributors.
- AC-05.3: Synthesis may reference original findings without modifying them.
- AC-05.4: Unresolved disagreement remains distinguishable from failed execution.
- AC-05.5: The undertaking can fulfil its purpose without establishing a single definitive conclusion.

Independent Lives and Crime Scene themselves provide excellent illustrations.

#### UJ-06 — Selecting one of several valid alternatives

**Actors:** Proposal contributors and decision authority.

**Intent:** Select an appropriate solution from several acceptable proposals.

**Acceptance criteria**

- AC-06.1: A contribution can satisfy its assignment without being selected.
- AC-06.2: Selection and assessment are distinguishable.
- AC-06.3: Unselected alternatives can be retained when useful.
- AC-06.4: Decision authority is established independently of contribution production.
- AC-06.5: Non-selection does not automatically imply contributor failure.

Procurement, architectural exploration and creative design all exercise this journey.

#### UJ-07 — Continued work after resource retirement

**Actors:** Contributor, resource manager and dependent participant.

**Intent:** Retire an execution resource without disrupting continuing work.

```mermaid
gantt
 title Illustrative independent lifetimes
 dateFormat X
 axisFormat %s
 Undertaking : 0, 211
 Environment A : 11, 90
 Contribution : 54, 211
 Environment B : 76, 193
 Dependent work : 66, 211
 A retired : milestone, 90, 0
```

*The contribution remains available after its original environment is retired.*

**Acceptance criteria**

- AC-07.1: Outstanding needs are considered before resource retirement.
- AC-07.2: Preservation or transfer can satisfy a dependency without retaining the original resource.
- AC-07.3: Retirement authority is distinguishable from work acceptance authority.
- AC-07.4: A resource can be retired while its associated undertaking continues elsewhere.
- AC-07.5: Unresolved preservation obligations prevent unsafe retirement.

#### UJ-08 — Interrupted incorporation and concurrent modification

**Actors:** Integrator, independent contributor and recovery participant.

**Intent:** Recover from interrupted incorporation without losing independently produced work.

**Acceptance criteria**

- AC-08.1: An interrupted operation leaves its accomplished and outstanding effects intelligible.
- AC-08.2: Recovery does not silently reverse independently produced changes.
- AC-08.3: Conflicting changes requiring judgement are surfaced rather than silently discarded.
- AC-08.4: Required contributions remain practicably recoverable.
- AC-08.5: An operation may refuse to continue without falsely claiming successful recovery.
- AC-08.6: Participants can determine whether to resume, compensate, abandon or pursue an alternative course.

This journey directly addresses [the qualification function]'s abort-integrity concern.

The Crime Scene debrief confirms the documentary contradiction surrounding the abort behaviour, although that investigation did not reproduce the defect. It also distinguishes necessary consolidation complexity from compensatory complexity. [Source: operation-crime-scene-writeup.pdf, sections 6 and 9.]

Our acceptance criteria should preserve the intended guarantees rather than reproduce the existing recovery machinery.

#### UJ-09 — Dependency failure and substitution

**Actors:** Dependent contributor, coordinator and alternative provider.

**Intent:** Continue an undertaking when a required contribution or capability becomes unavailable.

**Acceptance criteria**

- AC-09.1: Affected participants can establish which dependency is no longer satisfied.
- AC-09.2: Unavailability is distinguishable from permanent impossibility.
- AC-09.3: An appropriate substitute can satisfy the dependency where permitted.
- AC-09.4: Changed expectations or risks are referred to legitimate decision authority.
- AC-09.5: Unaffected work can continue where appropriate.

#### UJ-10 — Asynchronous decision referral

**Actors:** Contributor and authorised decision-maker.

**Intent:** Obtain a decision without requiring unnecessary interruption of unrelated work.

**Acceptance criteria**

- AC-10.1: The decision required, its scope and relevant context are intelligible.
- AC-10.2: Applicable decision authority can be established.
- AC-10.3: A request for information is distinguishable from a request for authorisation.
- AC-10.4: Pending authorisation does not constitute approval.
- AC-10.5: Unaffected activities may continue.
- AC-10.6: Material changes to the decision context trigger appropriate reassessment of applicability.

This is where our Airlock Problem, Charter and organisational accountability work intersect.

#### UJ-11 — Ending an undertaking without fulfilment

**Actors:** Coordinator, contributors and relevant authority.

**Intent:** Stop pursuing an undertaking that is no longer appropriate.

**Acceptance criteria**

- AC-11.1: Termination and fulfilment remain distinguishable.
- AC-11.2: Useful partial results can be retained.
- AC-11.3: Outstanding dependencies and commitments are addressed.
- AC-11.4: Ending the undertaking does not automatically authorise destructive cleanup.
- AC-11.5: The reason for termination remains intelligible.

#### UJ-12 — Changing expectations during ongoing work

**Actors:** Contributor, Charter authority and coordinator.

**Intent:** Adapt to changed ways of working or governance without unnecessary reconstruction of completed work.

**Acceptance criteria**

- AC-12.1: Participants can establish which expectations apply.
- AC-12.2: Historical evidence remains distinguishable from current assurance applicability.
- AC-12.3: Changed expectations do not automatically invalidate unrelated work.
- AC-12.4: Necessary reassessment is proportionate to the affected guarantees.
- AC-12.5: Legitimate decisions concerning continued work, adaptation or exceptions remain possible.

This exercises our assurance compatibility, validity, applicability and durability distinctions.

#### UJ-13 — Separate product and coordination records

Maintain versioned traceability without including coordination bookkeeping in product changes.

- AC-13.1: Coordination records may reside independently of product artefacts.
- AC-13.2: Logical associations remain discoverable across destinations.
- AC-13.3: Participants can retrieve relevant coordination information without manually reconstructing its physical location.
- AC-13.4: Product review does not require reviewing unrelated coordination bookkeeping.
- AC-13.5: Separation does not unnecessarily sacrifice traceability.

#### UJ-14 — Coordination without version-control infrastructure

Coordinate research, procurement or authoring using suitable existing storage.

- AC-14.1: Coordination does not require Git-specific concepts or infrastructure.
- AC-14.2: Contributions can be associated with an undertaking independently of storage mechanism.
- AC-14.3: Applicable provenance and preservation guarantees remain achievable.
- AC-14.4: Participants need not perform irrelevant incorporation or branching activities.

#### UJ-15 — Alternative execution arrangements

- AC-15.1: A simple undertaking may use one shared destination.
- AC-15.2: Parallel participants may use separate contribution environments where appropriate.
- AC-15.3: Coordination semantics remain consistent across supported arrangements.
- AC-15.4: Isolation is available without becoming universally mandatory.
- AC-15.5: Participants can understand applicable interference and preservation guarantees.

#### UJ-16 — User-managed placement reconfiguration

- AC-16.1: Supported configured destinations are respected.
- AC-16.2: Existing logical references can be resolved when the user has correctly arranged their artefacts.
- AC-16.3: Missing or inconsistent arrangements produce intelligible diagnostics.
- AC-16.4: The system does not silently create competing authoritative records when expected artefacts cannot be located.
- AC-16.5: Automated relocation and historical storage migration are not required capabilities for placement reconfiguration.

#### UJ-17 — Partial success across destinations

Contributor, coordination participant and recovery participant establish an intelligible operational situation when a contribution persists but its associated coordination update fails.

- AC-17.1: Successfully accomplished effects remain distinguishable from unsuccessful effects.
- AC-17.2: Partial success is not reported as complete success.
- AC-17.3: Recovery does not unnecessarily destroy an otherwise useful contribution.
- AC-17.4: Reattempting an operation does not silently duplicate or overwrite independently produced work.
- AC-17.5: Participants can establish which obligations remain outstanding.
- AC-17.6: Where reconciliation requires judgement, relevant uncertainty is surfaced.

### 10. Proposed design acceptance criteria

Beyond the individual journeys, I would establish acceptance criteria for the architectural design itself.

**Architecture review checklist — original proposed review aid**

- [ ] The domain purpose is intelligible without referring to Git or existing Core commands.
- [ ] Responsibilities and boundaries are explained independently of implementation components.
- [ ] All twelve journeys can be expressed without introducing irrelevant mandatory activities.
- [ ] Operational facts, assessments, decisions and outcomes remain distinguishable.
- [ ] Independent lifetimes and dependency continuity are explicitly addressed.
- [ ] Failure, interruption, refusal and recovery have meaningful semantics.
- [ ] Charter and organisational authority relationships are explicit.
- [ ] Collaboration contracts describe intent, responsibility, guarantees and uncertainty.
- [ ] Existing capabilities can be mapped to the design without presuming their preservation or replacement.
- [ ] Open questions are identified without speculative implementation or compulsory new subsystems.

*Proposed review aid, not an additional automated compliance gate.*


Editorial note: the original third criterion refers to twelve journeys; the expanded design set contains seventeen. Apply the intent to the expanded set, without introducing a new gate.
