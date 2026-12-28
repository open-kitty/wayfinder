---
title: Operation Untangled Kitty commission
description: The Architect's commission of 2026-12-11 to formalise and critically review the design on operational coordination, with Undertaking as the new abstraction.
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, untangled-kitty, undertaking, operational-coordination, work-package]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/design-debrief-2026-12-11-untangled-kitty
  - context/architect-direction-2026-12-11-ocdd
---

# Operation Untangled Kitty commission

> [!NOTE]
> **Source record.** The commission given by the Architect on 11 December
> 2026 to the agent session that carried out Operation Untangled Kitty,
> together with the
> [design debrief](./design-debrief-2026-12-11-untangled-kitty.md) it names
> as its source. The text is the Markdown file the Architect supplied,
> unchanged, except that its opening title line, "Operation Untangled
> Kitty", is this page's title and the backslash before the full stop in
> each numbered heading is removed. It ratifies nothing beyond what it
> states, and this page is not edited to track later decisions.

> [!NOTE]
> **How it was received.** The commission first reached the session as
> pasted text that was cut off in the first sentence of section 14, at
> "Incorporate the relevant Switchyard findi". A second pasting, later the
> same day, was cut off at the same place and came with the guiding
> principle recorded at the foot of this page. The pages of the undertaking
> were first written from sections 1 to 13 and the debrief. The Architect
> then supplied the full text as a file, with two diagrams "added for
> convenience". This page holds the full text. Sections 14 to 21 were
> taken up afterwards; the
> [changelog entry](../changelog/2026-12-11-untangled-kitty-and-ocdd.md)
> says how.

## Operational coordination — Architectural formalisation and critical review

**Commissioning authority:** Architect / Operator  
**Destination:** Wayfinder Productivity Stack  
**Source material:** Attached *Operation Untangled Kitty — Architectural Design Debrief*, 11 December 2026  
**Undertaking:** Architectural formalisation, documentation reconciliation and critical review

---

## 1. Objective

Update Wayfinder to incorporate the emerging architectural design concerning operational coordination, contextual governance, work execution, accountability and their relationships to neighbouring problem domains.

The attached design debrief represents the outcome of an extended constructive architectural discussion. It builds upon the previous Wayfinder formalisation work, Charter Cartography, Independent Lives, Operation Switchyard and the accumulated findings of our architectural assurance and remediation undertakings.

A particularly significant conceptual abstraction has emerged: the **Undertaking**, representing the committed pursuit of an objective independently of the mechanism used to coordinate its pursuit.

The purpose of this commission is to establish a coherent, discoverable and critically reviewed architectural reference against which subsequent evolutionary assessments of the existing Spec Kitty ecosystem can be conducted.

This is a documentation and architectural design undertaking. It is not an implementation commission.

## 2. Architectural intent

Our objective is not necessarily to design an entirely new system.

We wish to establish coherent problem-domain semantics, logical responsibilities, collaboration contracts and operational guarantees independently of their current technical realisations.

We subsequently intend to assess whether existing capabilities can satisfy those responsibilities through retention, adaptation, composition, extraction, replacement, introduction or retirement.

The intellectual investment we wish to preserve consists primarily of:

- Original conceptual models and architectural reasoning.
- Knowledge acquired through progressive experimentation.
- Understanding gained through remediation and operational failures.
- Established user needs and operational guarantees.
- Knowledge of useful and unsuitable ways of working.
- Evidence concerning the consequences of architectural and behavioural decisions.

The amount of code previously produced is not, in itself, a reason to preserve that code.

It is possible that much of the original architectural thinking was sound, but that its implementation progressively obscured the intended boundaries through local optimisation, compensatory complexity and the accumulation of unrelated responsibilities.

This remains a hypothesis.

Do not attempt to establish its truth as part of this commission. A subsequent undertaking, Operation Hidden Treasure, will investigate it against the formalised architectural reference.

## 3. Source material and reconciliation

Consult the attached architectural design debrief in its entirety.

Reconcile its contents with the relevant existing Wayfinder documentation, including:

- Architectural approach and problem-domain cartography.
- Existing domain descriptions and capability mappings.
- Charter Cartography and Charter domain design.
- Organisational authority and supporting responsibilities.
- Independent Lives research and design implications.
- Operation Switchyard findings, where available.
- Existing architectural decisions and decision candidates.
- Terminology and glossary.
- Existing user journeys, acceptance criteria and design desiderata.
- Semantic collaboration contracts and system interaction descriptions.

Retain the distinction between historical design records and current intended architectural direction.

Do not silently rewrite historical research findings or architectural decisions to make them appear consistent with newly emerging terminology.

Where existing documentation conflicts with the new design:

1. Identify the discrepancy.
2. Establish whether it is historical, conceptual, terminological or normative.
3. Propose an appropriate reconciliation.
4. Preserve provenance and relevant rationale.
5. Refer consequential unresolved design decisions to the Architect.

Do not indiscriminately replace established terminology throughout the repository without considering its contextual meaning.

## 4. Principal conceptual abstraction

Incorporate the following conceptual hierarchy and relationships.

- A Project provides a context in which related Objectives and Undertakings are situated.
- An Objective describes an intended, verifiable outcome.
- An Undertaking represents the committed pursuit of an Objective.
- Operational coordination describes the arrangement through which that Undertaking is organised and its progression managed.
- A Governed Operation represents direct invocation of work under applicable governance.
- A Mission represents an arrangement supporting coordinated pursuit of an Objective.
- A Mission Type represents a reusable recipe for coordinating work.
- A Work Package represents a coherent, valuable increment of intended work allocated to a responsible actor.
- A Task represents an activity contributing to a Work Package result.
- An Execution Attempt represents a particular occurrence of performing intended work.
- Results represent the outcomes or contributions produced through execution.

The introduction of Undertaking and the separation between undertaking identity and coordination arrangement are explicitly approved architectural directions.

Earlier working definitions in which Mission represented every committed pursuit of an objective should be reconciled with this refinement.

Do not interpret the conceptual hierarchy as a mandatory persistence hierarchy, object inheritance hierarchy, aggregate structure or prescribed service topology.

The introduction of a concept does not automatically require the introduction of a corresponding software component or persistent entity.

## 5. Operational context and governance

Preserve and elaborate the operational context diagram contained in the debrief.

Applicable governance is not restricted to the guidance supplied to individual actors.

It may influence:

- Which objectives may legitimately be pursued.
- Which coordination arrangements are appropriate or permitted.
- Which Mission Types are available, recommended or required.
- How reusable recipes may be selected, composed and adapted.
- Which deliberation, review and authorisation practices apply.
- Work Package expectations and constraints.
- Role-specific and profile-specific guidance.
- Execution safeguards and verification.
- Assessment, incorporation, publication and disposition of results.

Organisational, project, repository, undertaking and role-specific scopes may contribute to the applicable governance.

Do not presume a rigid inheritance hierarchy or a last-writer-wins override mechanism.

Preserve the distinctions established through Charter Cartography between:

- Available governance material and deliberately selected governance.
- Contextual applicability and general availability.
- Recommendations and binding expectations.
- Guidance and enforcement.
- Decision support and decision authority.
- Technical permission and legitimate authorisation.

Charter establishes applicable expectations and may describe the kind of authority required for a decision.

The organisational domain establishes actual decision rights, delegated authority, responsibility scopes and reserved decisions.

Operational coordination allocates work and accommodates the consequences of authorised decisions.

Do not relocate all these responsibilities into Charter merely because they influence actor behaviour.

## 6. Alternative coordination arrangements

Elaborate the separation between the Undertaking and its operational coordination arrangement.

The architecture should support at least the following illustrative arrangements:

### A. Direct invocation

An operator invokes a single specialist to perform a bounded Work Package.

For example, an editor is supplied with an existing document, relevant expectations and a request to perform an editorial pass.

No heavyweight specification, planning or Mission scaffolding is inherently necessary.

### B. Human-led coordination

An operator manually invokes multiple Work Packages and coordinates their relationships.

The operator may select researchers, request synthesis, commission editorial work and obtain a final consistency review without first defining a reusable Mission Type.

### C. Autonomous coordination

A coordinating agent receives an objective, applicable governance and delegated authority.

It determines which specialist actors to invoke, how work should be decomposed, which dependencies matter and how the undertaking should progress.

The complete execution graph need not be known before execution commences.

### D. Recipe-driven coordination

A reusable Mission Type informs the organisation of work.

The recipe may prescribe or recommend activities, collaboration relationships, relevant competencies, assessments and decision practices.

It may also deliberately permit contextual discretion and progressive elaboration.

These are illustrative combinations of independently varying concerns, not necessarily four distinct execution engines or mandatory product modes.

Distinguish:

- Coordination arrangement.
- Coordinating actor.
- Source of approach.
- Planning depth.
- Orchestration sophistication.
- Required durability of coordination information.

An undertaking may acquire additional coordination as its needs become apparent.

Such progressive elaboration should not unnecessarily require restarting the undertaking, duplicating records or changing the identity of already established work.

## 7. Mission Types as reusable coordination knowledge

Reconcile the existing Mission Type concept with its emerging architectural meaning.

A Mission Type represents a reusable approach to organising work, rather than a prerequisite for the existence of an Undertaking.

Reusable approaches may be designed prospectively or derived from operational experience.

For example, an operator may repeatedly coordinate a writing undertaking through research, synthesis, drafting, editorial review, formatting and conceptual consistency assessment.

Having discovered that this arrangement is useful, the operator may formalise its collaboration logic as a reusable Structured Writing Mission Type.

Preserve the experiential learning loop depicted in the design debrief:

1. Pursue an objective.
2. Perform and coordinate work.
3. Reflect upon effectiveness and contextual applicability.
4. Codify a reusable approach where useful.
5. Select and adapt that approach in subsequent undertakings.

Repeated use alone does not establish effectiveness, general applicability or normative authority.

A reusable recipe should capture useful collaboration logic, conditions, rationale and discretion rather than blindly reproducing one historical execution trace.

Do not introduce a mandatory recipe-authoring lifecycle or organisational learning service merely to represent this relationship.

## 8. Shared Work Package semantics

Formalise the proposition that directly invoked Governed Operations and Mission-allocated Work Packages share the same underlying work execution semantics.

A Work Package represents intended work, not an execution session.

Its identity remains meaningful across interruption, retry, reassignment and changes in execution environment.

The coordinating mechanism should not unnecessarily influence the fundamental semantics of performing the work.

Preserve the following distinctions:

- Intended work versus execution attempt.
- Work allocation versus actual execution.
- Actor identity versus reusable profile.
- Role versus responsibility scope.
- Work progression versus actor-session progression.
- Work completion versus result acceptance.
- Result acceptance versus incorporation.
- Incorporation versus retirement permission.

A Work Package is intended to represent a coherent viable increment of valuable work.

The term atomic, where used in prior discussions, concerns incremental coherence rather than transactional atomicity.

The appropriate size of a Work Package involves trade-offs between coordination overhead, feedback latency, execution duration, interference and integration cost.

Do not prescribe universal package sizes or require decomposition into the smallest technically executable activities.

Distinguish implementation concerns from acceptance criteria. Concerns guide attention and judgement; acceptance criteria establish explicit verifiable conditions where useful.

Not every concern should be converted into a deterministic acceptance criterion.

## 9. Execution attempts and progression

The Architect confirms that multiple execution attempts may serve the same Work Package.

An interrupted execution attempt does not inherently terminate the intended work.

An actor may be replaced, a profile-loaded session may be restarted, or useful partial results may be transferred to another execution context.

Preserve the history of these occurrences without requiring higher-level coordination to treat every retry as a new Work Package.

The existing Core is reported to distinguish Mission coordination state from Work Package progression, with formalised transitions communicated through Kitty Events.

This is implementation knowledge supplied by the Architect. Its exact current guarantees have not been independently established by this commission.

The design direction is to share progression semantics between direct invocation and Mission-allocated work where their meanings coincide.

The illustrative progression of to do, doing and done is not a proposed replacement state machine.

Do not prematurely specify an exhaustive transition catalogue.

In particular, preserve the semantic differences between interruption, unsuccessful execution, abandonment, completion, acceptance and fulfilment.

## 10. Dispatcher and specialist execution

Capture the dispatcher arrangement described in the debrief.

The coordinating actor maintains the objective, relevant context, allocation decisions, dependencies, progression and synthesis.

Dedicated specialist sessions perform bounded work using appropriate profiles and applicable Charter guidance.

The Architect reports that this arrangement often improves focus and reduces context degradation, including in sequential execution scenarios.

Record this as experiential evidence rather than a universal empirical finding.

Recognise potential costs, including:

- Handover loss.
- Repeated contextual grounding.
- Additional latency and computational expenditure.
- Coordination complexity.
- Incomplete or misleading specialist reports.

Distinguish cognitive context separation from physical execution isolation.

Separate agent sessions do not inherently require separate repositories, branches, worktrees, lanes or contribution destinations.

The technical ability to spawn a specialist does not establish authority to delegate arbitrary work or commission additional objectives.

## 11. Proportionate coordination and traceability

A primary architectural objective is to support sufficient coordination and accountability without disproportionate administrative overhead.

Consider the following example:

An operator requests five or six typographical corrections across a corpus of Markdown files.

A suitable actor is invoked with the relevant profile, supplied with the files and expectations, performs the corrections, incorporates the changes and reports the result.

The undertaking should not inherently require extensive upfront specification, formal planning, task decomposition or multiple approval artefacts.

Distinguish information needed prospectively to perform work from information needed retrospectively to account for what transpired.

Relevant retrospective information may include:

- Who requested the work.
- Which actor actually performed it.
- Applicable context and guidance.
- What occurred.
- Where relevant results were produced.
- Operationally significant decisions and their authors.
- Outcomes, interruptions, exceptions and limitations.

These are semantic information categories, not mandatory fields or documents.

Capture useful information through ordinary execution where practicable.

Do not manufacture administrative work solely to demonstrate that administrative requirements were satisfied.

The intended benefit is intelligible accountability, not maximal record production.

## 12. Decisions and operational events

Elaborate the role of decisions in operational coordination.

Use the writing example in which a researcher discovers that the original hypothesis is unsupported.

Distinguish:

- The research finding.
- Assessment of its implications.
- Authority to adapt the work.
- Authority to alter the overarching objective.
- Referral to an authorised decision maker.
- The resulting decision.
- Subsequent adaptation of the undertaking.

A finding does not automatically authorise a change of objective.

A referral is not approval.

An actor may possess authority to establish a research conclusion without possessing authority to redefine the undertaking.

Preserve operationally significant decisions and their provenance proportionately.

Relate these concerns to the existing Events capability.

The Architect reports that Kitty Events provides an event bus, formalised operational events and historical inspection capabilities.

The candidate architectural direction is to reuse shared event semantics for directly invoked and Mission-coordinated work wherever their meanings coincide.

Distinguish the following logical responsibilities:

- Establishing legitimate state transitions.
- Distributing relevant operational events.
- Preserving durable operational history.
- Providing intelligible current-state queries.
- Supporting interested participants in coordinating subsequent work.

Do not assume that event distribution guarantees durable history.

Do not assume that durable history guarantees complete authoritative state reconstruction.

Do not prescribe event sourcing, a dedicated ledger service or a new event catalogue as part of this commission.

Identify the guarantees that would need to be established during subsequent capability assessment.

## 13. Dependencies, contributions and execution arrangements

Preserve and reconcile the earlier findings concerning independent lifetimes and execution arrangements.

Distinguish potential dependency meanings:

- Required ordering of work.
- Availability of a contribution.
- Satisfaction of a condition.
- Availability of a decision.
- Practical grouping to reduce interference.
- Relationships arising from a common intended result.

The dependency semantics remain partially elaborated.

For example, synthesis may require findings produced by research rather than completion of a particular research Work Package.

Those findings might already exist, become available before the package concludes, or be replaceable by an acceptable alternative.

Conversely, successful completion of the research package does not establish that its findings remain available to dependent work.

Preserve ordinary sequencing dependencies where ordering itself is meaningful.

Do not prematurely collapse every dependency into one generic relationship or introduce an elaborate dependency ontology.

Retain the distinction between work decomposition and execution arrangement.

Lanes may represent useful groupings of related sequential work, including parallel arrangements that subsequently converge.

They are not necessarily fundamental units of work identity, contribution ownership, environment lifetime or retirement authority.

## 14. Placement, incorporation and independent lifetimes

Incorporate the relevant Switchyard findings.

Distinguish logical destination roles:

- Target destination.
- Contribution destination.
- Coordination destination.

These roles may coincide physically or be distributed across different locations and mechanisms.

They may be contextual and relational rather than intrinsic properties of particular storage destinations.

Preserve the independence of execution topology, artefact placement and storage mechanism.

Do not assume that every coordination activity uses Git or that coordination records must reside alongside product artefacts.

Distinguish persistence, incorporation and publication.

Preserve the ability to perform user-managed placement reconfiguration where supported, with transparent destination resolution and intelligible diagnostics.

Do not introduce speculative relocation automation or historical-route search mechanisms.

Preserve existing supported upgrade, integrity and recovery guarantees until an explicit authorised policy decision changes them.

Retain the Independent Lives distinction between undertaking, execution environment, contribution, evidence and dependency lifetimes.

The completion or retirement of one does not automatically justify the retirement of another.

The intended guarantee is continuity of required availability, not indefinite retention of every original resource.

Substitution, transfer or explicit renegotiation may satisfy that guarantee.

## 15. Design desiderata, invariants and scenarios

Reconcile the 27 design desiderata, eight semantic invariants and seventeen existing user journeys referenced in the debrief with the current Wayfinder documentation.

Preserve their full existing acceptance criteria where available.

The debrief contains summaries and is not intended to replace more detailed existing source material.

Incorporate and elaborate the emerging scenarios, including:

1. Direct editorial correction without Mission scaffolding.
2. Structured writing using a reusable coordination recipe.
3. Human-led orchestration of the same Work Packages.
4. Autonomous dispatcher coordination without a predefined recipe.
5. Progressive elaboration of a small undertaking.
6. Interrupted execution followed by reassignment.
7. Contextual governance affecting both direct invocation and Mission coordination.
8. Research findings requiring an authorised change of direction.
9. Repeated useful practice formalised into a reusable Mission Type.

Include representative unsuccessful, interrupted and uncertain outcomes.

Ensure that the scenarios remain intelligible outside software development.

Treat the desiderata and scenarios as architectural reasoning and validation aids, not a mandatory inventory of implementation features.

## 16. Architectural views and documentation deliverables

Produce or reconcile the following architectural views.

### Conceptual structure

Describe the concepts, relationships and responsibility boundaries established by this design.

Include the revised operational context diagram with Undertaking, operational coordination, Mission Types, Work Packages, execution attempts and contextual governance.

### Capability view

Identify the capabilities needed to realise the intended behaviour.

Distinguish domain responsibilities, logical capabilities and deployed service boundaries.

Do not assign each capability to a dedicated software component.

### Collaboration view

Describe representative semantic interactions between operational coordination, Charter, organisational authority, execution actors and Events.

Identify relevant candidate commands, queries, responses, events and notifications.

Where semantics remain unresolved, explicitly identify the open question rather than inventing a contract.

### Behavioural view

Provide representative sequence or interaction diagrams covering direct invocation, human-led coordination, autonomous coordination and recipe-driven coordination.

Include decision referral and interrupted execution where useful.

### Learning view

Preserve the relationship between operational experience, reflection, reusable coordination knowledge and subsequent undertakings.

### Terminology

Reconcile the shared glossary and make the new conceptual hierarchy discoverable from the documentation site.

Preserve editable Mermaid sources for diagrams wherever practicable.

Ensure that diagrams are consistent with the surrounding descriptions and do not accidentally prescribe implementation structures.

## 17. Critical challenge and independent review

Do not treat the attached design as an unquestionable specification.

The Architect approves the conceptual direction, not every inferred consequence or potential implementation.

Use appropriately specialised reviewers to challenge the design.

In particular, investigate whether:

- Undertaking and operational coordination are meaningfully distinct.
- The distinction between Mission and Governed Operation remains useful.
- Shared Work Package semantics introduce ambiguities or inappropriate constraints.
- Single-actor responsibility is compatible with legitimate delegation.
- The abstraction supports simple work without unnecessary ceremony.
- The abstraction supports substantial collaborative undertakings without losing accountability.
- Contextual governance is represented at appropriate scopes.
- Decision authority is correctly separated from guidance and technical permission.
- Progressive elaboration preserves work identity and relevant history.
- Mission Types remain useful without becoming mandatory.
- The design accommodates non-software undertakings.
- Existing Independent Lives guarantees remain intact.
- The proposed terminology introduces conflicts with established concepts.

Use counterexamples and alternative interpretations.

Distinguish genuine conceptual deficiencies from differences in naming preference or implementation convenience.

Where reviewers disagree, preserve the disagreement and its rationale.

Do not manufacture consensus.

## 18. Outstanding design questions

The following areas are not yet sufficiently elaborated to prescribe their final semantics or implementation:

- Dependency satisfaction, substitution and continued availability.
- Contribution identity, provenance and external references.
- Fulfilment determination and associated authority.
- Incorporation and reconciliation.
- Resource disposition and recovery.
- Semantic collaboration contracts and failure guarantees.
- Required durability of coordination information.
- Guarantees associated with current-state queries and historical reconstruction.
- The precise boundary between coordination and neighbouring execution responsibilities.

Document the current understanding and outstanding questions.

Do not block formalisation of the established conceptual direction merely because these areas remain open.

Equally, do not silently resolve consequential architectural questions without appropriate authority.

## 19. Relationship to Operation Hidden Treasure

A subsequent undertaking will assess the existing Spec Kitty ecosystem against the architectural reference produced through this commission.

Its provisional name is **Operation Hidden Treasure**.

The hypothesis to be investigated is that a substantial proportion of the original conceptual thinking and required mechanics already exists, but that insufficiently formalised boundaries, overlapping responsibilities and local optimisation have obscured or degraded their composition.

That investigation will seek both corroborating and contradictory evidence.

It will distinguish:

- Existing useful capabilities.
- Missing or inadequate collaboration interfaces.
- Misplaced responsibilities.
- Duplicated semantics.
- Inappropriate coupling.
- Missing operational guarantees.
- Genuine capability gaps.
- Deficiencies or omissions in the emerging architectural design itself.

It may ultimately establish opportunities for convergence between Legacy remediation and the intended successor architecture.

Convergence is a possibility, not a predetermined objective or implementation constraint.

**Do not commence Operation Hidden Treasure as part of this commission.**

The current undertaking establishes the architectural reference required for that investigation.

Existing repository knowledge and prior research may inform the formalisation, but do not undertake a new broad implementation excavation or allow the current implementation to dictate the problem-domain model.

## 20. Scope and authority

This commission authorises architectural documentation, conceptual reconciliation, critical review and preparation of a reviewable documentation change.

It does not authorise:

- Production implementation changes.
- A new execution engine.
- A new persistence model.
- A replacement event architecture.
- New mandatory governance mechanisms.
- Changes to release qualification requirements.
- Changes to existing supported upgrade or recovery guarantees.
- Interference with active Legacy remediation.
- A wholesale repository redesign.
- Implementation of speculative abstractions.
- Automatic ratification of consequential new architectural decisions.
- Merging the resulting documentation changes without appropriate review and authorisation.

Use applicable Charter guidance and existing repository conventions.

Exercise proportionate discretion in how this documentation undertaking is organised.

Do not interpret the twenty-plus sections of this commission as a requirement to create an equivalent number of Work Packages, phases, documents or approval gates.

## 21. Expected outcome

Produce a coherent, navigable and reviewable update to Wayfinder that:

1. Captures the emerging architectural design accurately.
2. Reconciles the relevant existing documentation and terminology.
3. Preserves architectural reasoning, provenance and historical findings.
4. Provides consistent structural, behavioural and collaboration diagrams.
5. Distinguishes approved direction from candidate refinements and open questions.
6. Records substantive reviewer challenges and counterexamples.
7. Identifies consequential decisions requiring Architect attention.
8. Establishes a sufficiently stable reference for subsequent capability assessment.

Submit the changes through a reviewable documentation pull request.

Provide an executive debrief describing:

- What was formalised.
- Which existing descriptions were reconciled.
- Which conceptual inconsistencies were identified.
- Which challenges materially affected the design.
- Which decisions remain unresolved.
- Which source materials were unavailable.
- Whether the resulting reference is sufficiently coherent to commission Operation Hidden Treasure.
- Any qualifications to that readiness assessment.

The completion criterion is a useful architectural reference, not the production of a predetermined quantity of documentation.

## Guiding principle

*Typed by the Architect with the second pasting of the text, 11 December
2026.*

Preserve the understanding. Preserve the purpose. Preserve the guarantees.  
The implementation must earn its place through its contribution to those objectives.

## Diagrams supplied with the full text

*Two pictures came with the full text, "added for convenience". They are
redrawn here as Mermaid; wording is as in the pictures.*

```mermaid
flowchart TD
    UK["Untangled Kitty: Formalise emerging architectural design"]
    PS["Productivity Stack: Reconcile · Challenge · Document"]
    AR["Architectural review: Resolve consequential design questions"]
    HT["Hidden Treasure: Assess existing capabilities against design"]
    ER["Evolutionary roadmap: Evidence-informed architectural changes"]
    UK --> PS --> AR --> HT --> ER
```

*Hidden Treasure begins after review of the architectural reference, not merely after documentation has been generated.*

```mermaid
flowchart TD
    subgraph OC["Objective-driven collaboration"]
        IO["Intent and objective: Desired outcome and purpose"]
        C["Contracts: Expectations"]
        G["Governance: Ways of working"]
        A["Authority: Decision rights"]
        AJ["Actor judgement and capabilities: Select a sensible course of action"]
        CE["Coordinated execution: Proportionate to the undertaking"]
        RL["Results, evidence and learning: Assess fulfilment and adapt"]
        IO --- G
        C --> AJ
        G --> AJ
        A --> AJ
        AJ --> CE --> RL
        RL -.-> IO
    end
```
