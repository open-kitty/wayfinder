---
title: Operation Clear Deck commission
description: The Architect's commission of 2026-12-11 to reconcile the Wayfinder reference into one coherent current account of the intended architecture.
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, clear-deck, reconciliation]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-11-hidden-treasure
---

# Operation Clear Deck commission

> [!NOTE]
> **Source record.** "Operation Clear Deck — Architectural Reconciliation",
> given by the Architect on 11 December 2026 to the agent session that ran
> the undertaking, with the
> [disposition of Operation Hidden Treasure](./architect-disposition-2026-12-11-hidden-treasure.md).
> The text is unchanged, except that its title line and section titles are
> headings one level lower. This page marks nothing approved, and it is not
> edited to track later decisions.

> [!NOTE]
> **Repointed on 16 December 2026** (this note added on 28 December 2026).
> When the repositories moved to the `open-kitty` organisation, references to
> the `spec-kitty` organisation inside the quoted text were changed to
> `open-kitty`, in commit `73e3063`
> ([changelog](../changelog/2026-12-16-open-kitty-org-move.md)). Where the text
> now reads `open-kitty` in a repository reference or address, it read
> `spec-kitty` before. That commit changed nothing else in the quoted text.

## Operation Clear Deck — Architectural Reconciliation

**Commissioned by:** Architectural leadership  
**Date:** 11 December 2026  
**Target:** Wayfinder architectural reference  
**Baseline:** Wayfinder `173498b`, following the landing of PR #27  
**Companion instruction:** Architectural disposition — Operation Hidden Treasure

### 1. Objective

Establish a concise, internally coherent and practically useful architectural reference for the intended ecosystem.

Reconcile the established problem-space architecture with earlier solution-space descriptions, incorporating the approved architectural direction and substantiated findings from Operation Hidden Treasure.

The resulting reference must provide a reliable basis for subsequent solution architecture, evolutionary engineering decisions and incremental realisation.

This undertaking is about improving the architecture's intelligibility, coherence and usefulness. It is not an undertaking to accumulate further documentation about the architecture.

**The deliverable is a better architectural reference, not a larger one.**

### 2. Authoritative inputs

Consult the current Wayfinder repository and published documentation:

- https://github.com/open-kitty/wayfinder
- https://open-kitty.github.io/wayfinder/

Use the following as primary architectural inputs:

- The approved architectural disposition accompanying this commission.
- The established direction from Operation Untangled Kitty.
- The architectural decisions and acceptance material supplied on 11 December.
- Operation Hidden Treasure's landed research record, including its architectural feedback, capability assessment, operational evidence and evolutionary recommendations.
- Operation Switchyard's synthesis and subsequent approved architectural decisions.
- Existing domain descriptions, capability maps, collaboration contracts, architectural views, terminology and ADRs.

Consult Independent Lives, Legacy, Crime Scene and other historical research where relevant to understanding a guarantee, decision, responsibility or architectural finding.

Do not conduct another general investigation.

The approved Hidden Treasure disposition establishes direction where it explicitly resolves a question. The investigation's remaining recommendations retain their existing epistemic standing.

Historical decisions remain applicable where compatible with current direction. Publication date alone establishes neither precedence nor obsolescence.

Record the actual repository revision used.

### 3. Architectural reconciliation

Review the architectural reference as a whole, not merely the pages introduced by the recent undertakings.

Reconcile:

- Problem-domain decomposition.
- Domain responsibilities and boundaries.
- Logical capabilities and their relationships.
- Semantic collaboration contracts.
- Information ownership and authoritative meanings.
- Operational coordination and execution.
- Contextual governance and organisational authority.
- Decision-making and assurance.
- Operational history and traceability.
- Contribution custody, preservation, recovery and retirement.
- Placement, topology and storage independence.
- Existing solution-space descriptions and architectural decisions.

Ensure that the structural, behavioural, capability and interaction views describe compatible understandings of the intended architecture.

Do not preserve incompatible architectural descriptions as parallel current authorities.

Where the established direction is sufficient, apply it directly. Where genuinely consequential decisions remain necessary, prepare intelligible decision support and refer them to the Architect.

Do not manufacture uncertainty by reopening settled decisions.

### 4. Established architectural direction

Apply the accompanying Hidden Treasure disposition in full.

In particular, preserve the following:

#### Undertakings and operational coordination

An Undertaking represents the pursuit of an objective within an established scope.

Its objective and scope inform appropriate coordination arrangements, roles, competencies, responsibilities, decision authority and operational execution.

An Undertaking is independent of its coordination arrangement.

Mission-based coordination and direct governed invocation are legitimate, non-exhaustive arrangements.

Mission Types provide reusable coordination knowledge. They are not prerequisites for undertaking work.

Planning depth, orchestration sophistication, concurrency, isolation, administrative formality, durability and traceability are independently variable characteristics.

Progressive formalisation must remain possible without unnecessary reconstruction or duplication of history.

#### Shared work semantics

Distinguish intended work, execution attempts, contributions and applicable disposition decisions.

Support shared Work Package semantics across direct invocation and more elaborate coordination arrangements.

Do not conflate shared semantics with mandatory uniform procedures, lifecycle machinery or administrative artefacts.

#### Governance and authority

Preserve the distinction between contextual guidance, obligations, responsibility, accountability, allocation, participation, decision authority, technical permission and mechanical enforcement.

Governance is contextual, not solely a characteristic of an actor profile.

Technical ability does not establish authority.

#### Independent lifetimes and placement

Preserve the semantic distinctions between completion, acceptance, incorporation, persistence, publication, retirement and continued dependency.

Target, Contribution and Coordination destinations are logical roles, independent of physical placement, execution topology and storage mechanism.

Support proportionate operational arrangements without imposing unnecessary isolation, branching or storage structures.

#### Mechanism independence

State machines, event-mediated interaction, version control, particular storage arrangements and existing execution mechanisms are candidate realisations of capabilities.

They must not become universal problem-domain assumptions merely because existing implementations employ them.

### 5. Reconcile historical solution architecture

Examine earlier solution-space descriptions against the established problem-space direction.

Give particular attention to the conflicts identified by Hidden Treasure, including:

- The Mission Engine as a state-machine interpreter.
- Event-mediated execution as an architectural foundation.
- The Mission Coordination canvas.
- Candidate invariants INV-02, INV-03 and INV-08.
- ADR-0004 and its reference to the intended Events contract.
- Duplicated definitions of work progression, event ordering and Mission Types.
- Existing descriptions that conflate logical responsibilities with repositories, services or implementation mechanisms.

These are known points of concern, not an exhaustive inventory or a predetermined list of material to remove.

Retain earlier solution decisions where they remain justified.

Revise, supersede or retire those that conflict with established direction, subject to the applicable architectural authority.

Where an earlier solution decision is neither established nor contradicted by current direction, present it as a candidate realisation rather than silently promoting or rejecting it.

Do not invent an intended technical contract merely to make an earlier ADR appear coherent.

### 6. Responsibilities and collaboration contracts

Review whether the current architectural decomposition provides an appropriate home for the capabilities and responsibilities identified through Hidden Treasure.

Pay particular attention to:

- Objectives above individual Missions.
- Decision authority.
- Shared work semantics.
- Custody of contributions and results.
- Continued availability of established dependencies.
- Preservation, retirement and deletion.
- Interruption, refusal, reconciliation and recovery.

These concerns must be intelligible within the architecture.

They do not necessarily warrant separate domains, bounded contexts, components or services.

Establish authoritative meanings according to domain responsibility. Distinguish semantic collaboration contracts from technical interface and transport contracts.

Where appropriate, describe inbound and outbound commands, queries, facts and notifications in terms of their purpose, responsibility, meaning, applicable authority and expected outcomes.

Do not require every collaboration to use asynchronous events.

Use representative interactions and sequences to clarify boundaries and responsibilities where static descriptions alone are insufficient.

### 7. Guarantees and enabling conditions

Reconcile the intended guarantees against the approved Hidden Treasure disposition and the existing acceptance material.

Distinguish:

- The desired property.
- The conditions and information necessary to establish it.
- The responsibility for preserving it.
- Its applicability and limitations.
- What constitutes fulfilment, failure or legitimate discharge.

Give particular attention to history integrity, continued availability, contextual expectation resolution and protection against silent overwrite.

A guarantee must not imply knowledge that the responsible mechanism cannot possess.

For example, detecting missing history requires some basis for knowing what evidence should exist. Preserving a dependency requires that its relevant existence and conditions be established.

Preserve the purpose of the guarantees whilst making their meaning practicable.

Do not silently weaken supported guarantees or introduce universal obligations unsupported by the established direction.

Retain the distinction between historical evidence and current applicability.

The F7 finding is particularly relevant: historical completion does not establish that the reviewed contribution remains present in the current result.

Do not turn this reconciliation into a universal guarantee-description schema or a new compliance mechanism.

### 8. Knowledge architecture and editorial authority

Organise architectural knowledge according to its continuing purpose and intended consumers, not according to the undertaking, investigation or review process that produced it.

| Knowledge purpose | Appropriate destination |
|---|---|
| Current architectural understanding | Architectural reference |
| Architectural decisions and their rationale | Decision records |
| Consequential unresolved decisions | Existing architectural worklist |
| Historical investigations and findings | Research and undertaking records |
| Reusable engineering guidance | Handbook or methodology reference |
| Terminology and definitions | Appropriate authoritative reference or glossary |
| Implementation observations | Capability assessments or implementation documentation |

These are editorial distinctions, not a mandatory physical directory structure.

Use the existing documentation organisation where it serves the intended consumers.

You are explicitly authorised to:

- Rewrite existing descriptions.
- Consolidate overlapping material.
- Relocate content to a more appropriate existing home.
- Replace superseded explanations.
- Remove redundant copies.
- Retire obsolete reference pages.
- Preserve historical material outside the current normative narrative.
- Adjust navigation and cross-references accordingly.

Do not restrict yourself to appending dated qualifications to existing material.

An architectural reference describes the architecture. It need not narrate the process by which the architecture came to be understood.

Preserve traceability without imposing permanent narrative accumulation on the reader.

### 9. Worked example — Untangled Kitty reconciliation

Use the following page as an initial worked example of the editorial problem:

https://open-kitty.github.io/wayfinder/architecture/domain/untangled-kitty-reconciliation/

The page currently combines:

- Current architectural understanding.
- Architectural questions and decision topics.
- Historical reconciliation records.
- Review findings and discrepancy registers.
- Explanations of source standing and earlier revisions.

These are individually legitimate forms of knowledge, but their combination makes the current architectural reference unnecessarily cumbersome.

The intended disposition is to retire this page as a combined current architectural reference in its present form.

Integrate its current architectural content into the appropriate domain descriptions and architectural views.

Transfer its consequential unresolved decisions into the existing architectural worklist.

Preserve its historical investigation, review and reconciliation material in an appropriate historical record.

Retain useful provenance and address affected references and navigation.

Where retaining a short landing page or historical index provides practical value, exercise editorial judgement.

Do not reproduce the original page's entire contents in several new locations.

Apply the same reasoning elsewhere in the reference where comparable problems exist.

### 10. Architectural decision worklist

Review the existing architectural questions and open decisions, including the UK, DA and D registers.

Organise the active worklist around the decisions themselves rather than the historical investigations that discovered them.

Historical identifiers may remain useful as source references. They need not determine the organisation of current decision support.

For each relevant question, determine whether it is:

- Already answered by established architectural direction.
- A duplicate or consequence of another decision.
- An editorial or explanatory matter.
- A solution-design choice that can appropriately be deferred.
- An implementation decision within delegated engineering discretion.
- A genuinely consequential unresolved architectural decision.

Resolve or consolidate the first categories as appropriate. Retain the latter where they require further judgement.

The Hidden Treasure assessment that approximately nine of seventy Untangled Kitty questions are consequential is useful prioritisation advice, not a deletion mandate.

The reported review examined only six entries in full.

Do not discard unresolved questions solely on the strength of that assessment.

Conversely, do not retain questions merely because they have identifiers, review histories or extensive existing explanations.

For consequential decisions, provide proportionate decision support:

- The decision actually required.
- Why it matters.
- The credible alternatives.
- Their relevant consequences and trade-offs.
- A recommendation where justified.
- Which subsequent activities depend upon the decision.

Do not create another question register to reconcile the existing question registers.

### 11. Architectural decisions and historical fidelity

Review the continued applicability of relevant ADRs and other established architectural decisions.

Distinguish historical fidelity from current normative authority.

A historical record should accurately preserve what was understood, observed or decided at the time.

The current reference should accurately represent the architecture we now intend.

Where the accompanying disposition explicitly authorises a change of direction, reflect that change through the appropriate decision lifecycle.

Do not silently rewrite an accepted historical decision to make it appear that a different decision was originally made.

Where additional architectural authority is necessary, propose the relevant revision or supersession and refer the decision.

Preserve the rationale for retained decisions where it remains useful.

Avoid creating new ADRs for editorial rearrangements or ordinary consequences of already approved direction.

### 12. Architectural views and acceptance material

Preserve the substantive design knowledge accumulated through Untangled Kitty, Switchyard and the related undertakings.

This includes the 27 desiderata, eight candidate operational invariants, seventeen user journeys and their 85 candidate acceptance criteria.

Their standing remains as established by the Architect. They are not a universally mandatory feature inventory or a new automated compliance gate.

Use the material to assess the coherence and practical usefulness of the reconciled architecture.

Ensure that the reference provides appropriate views of:

- Domain relationships and responsibilities.
- Capability relationships.
- Semantic collaboration and system interactions.
- Representative operational sequences.
- Information ownership and lifetimes.
- Contextual governance and decision authority.
- Placement and execution alternatives.

Reuse and revise existing diagrams where appropriate.

Prefer editable diagram sources.

Remove redundant or misleading diagrams from the current reference where their continuing purpose is not justified, preserving historical versions where relevant.

Do not produce additional diagrams merely to satisfy a view inventory.

The reference must remain useful for both software and non-software collaboration scenarios.

### 13. Modelling restraint

Apply the Architect's established modelling-restraint guidance throughout.

Distinguish:

1. Information the system needs to represent.
2. Operations it needs to support.
3. Guarantees those operations must preserve.
4. Decisions appropriately delegated to actors.

Not every useful conceptual distinction requires a corresponding software abstraction.

Not every responsibility requires a service.

Not every collaboration requires an event.

Not every operational arrangement requires a state machine.

Not every meaningful decision requires a permanent record.

Do not introduce a commitment ontology, formal identity calculus, universal lifecycle, elaborate authority hierarchy or other speculative abstraction without a demonstrated architectural need.

The intended architecture must be sufficiently explicit to support practical solution design, without becoming an exhaustive treatise on collaborative work.

### 14. Relationship to solution design

This undertaking establishes a coherent architectural reference.

It should prepare subsequent solution design, but must not prematurely settle technical realisations that require further engineering judgement.

Preserve the existing capability assessment and identify its relevance to the reconciled architecture.

Where helpful, distinguish:

- Capabilities already adequately realised.
- Existing mechanisms that may be adapted or recomposed.
- Missing capabilities.
- Responsibilities currently entangled across implementation boundaries.
- Guarantees requiring further design or qualification.

Retain the evolutionary alternatives established through Hidden Treasure:

Retain, adapt, compose, extract, replace, introduce or retire.

Do not presume wholesale replacement or impose a reuse quota.

Do not commission implementation slices, introduce production components or undertake structural remediation as part of Clear Deck.

Those activities will follow under separately established authority.

### 15. Relationship to Legacy and Decalcification

Existing stabilisation and bounded remediation continue independently.

Coordinate with the dispatcher and relevant maintainers where findings or proposed architectural changes affect their undertakings.

Use existing communication and triage channels.

Ensure that the operational integrity findings from Hidden Treasure are appropriately referred for disposition, as directed in the accompanying architectural response.

Do not duplicate remediation work.

Do not interrupt legitimate release qualification or bounded remediation merely because architectural reconciliation is underway.

Preserve the distinction between accumulated liability reduction and changes to the mechanisms producing liabilities.

Potential convergence remains an evolutionary engineering opportunity, not an instruction to merge the undertakings or their backlogs.

### 16. Approach and delegated discretion

Pursue this undertaking according to the established OCDD methodology.

The objective, applicable expectations and authority are established by this commission and its accompanying disposition.

Determine an appropriate approach, decomposition, collaboration arrangement and review strategy.

Use relevant specialist competencies where useful.

Exercise delegated judgement over editorial organisation, consolidation, explanatory wording and the resolution of matters already settled by architectural direction.

Refer genuinely consequential decisions requiring additional authority.

A plan notification does not require approval unless it contains a decision outside the established authority.

Continue unaffected work whilst referred decisions are pending, where practical.

Do not impose a fixed number of agents, review rounds, Work Packages or procedural stages.

Do not introduce a new methodology compliance checklist.

Apply the same architectural criticism to the documentation and working practices used to perform this undertaking.

In particular, avoid Historical Calcification, performative adherence and disproportionate formalisation.

### 17. Review and completion expectations

Review the resulting architectural reference for:

- Fidelity to approved architectural direction.
- Internal coherence across its architectural views.
- Meaningful domain and responsibility boundaries.
- Preservation of applicable guarantees and useful knowledge.
- Clear separation of current direction, candidate design, historical evidence and unresolved decisions.
- Proportionate traceability and decision support.
- Practical intelligibility for intended consumers.
- Documentation integrity, navigation and reference correctness.

Challenge the revised architecture where warranted. Do not equate agreement with the Architect's earlier thinking with review quality.

Where multiple reviewers are used, describe the actual independence and limitations of their assessment.

Apply the repository's existing documentation validation and build checks.

Inspect representative rendered pages where practical, particularly those substantially reorganised.

Do not introduce additional automated gates.

There is no required percentage reduction in documentation, number of pages, number of questions or volume of historical material.

Completion is determined by the usefulness and coherence of the resulting reference, not by a reduction metric.

### 18. Deliverables

Produce:

#### A. Reconciled Wayfinder architectural reference

The substantive deliverable is the revised documentation itself.

Update the existing authoritative descriptions and views rather than producing a parallel proposed architecture that leaves the current contradictions intact.

#### B. Consolidated architectural worklist

Maintain the existing decision-support mechanism, containing the consequential unresolved decisions relevant to subsequent design.

Distinguish matters requiring immediate judgement from those that can appropriately be deferred.

#### C. Decision and provenance reconciliation

Reflect approved architectural decisions and preserve appropriate historical provenance.

Identify consequential proposed supersessions or changes requiring additional authority.

#### D. Concise executive debrief

Provide a short account of:

- The resulting architectural direction.
- Material changes and their rationale.
- Significant contradictions resolved.
- Knowledge consolidated, relocated or retired.
- Consequential decisions still requiring the Architect.
- Remaining limitations and uncertainties.
- Readiness for subsequent solution design.

The debrief is an undertaking record, not another authoritative architectural reference.

Use existing changelog, decision and research-record mechanisms where appropriate.

Do not produce a comprehensive new discrepancy register unless a concrete need justifies it.

#### E. Reviewable pull request

Deliver the changes as a reviewable PR against Wayfinder.

Use the existing repository review and validation mechanisms.

Mark it ready when appropriate.

Do not merge without the applicable authorisation.

### 19. Authority and boundaries

This commission authorises architectural documentation reconciliation and the editorial operations described above.

It does not authorise:

- Production implementation changes.
- Structural remediation of existing components.
- Release or compatibility-policy changes.
- Withdrawal of supported guarantees.
- Unilateral ratification of consequential unresolved architectural decisions.
- Wholesale replacement of existing components.
- Another general research programme.
- New compulsory governance or assurance mechanisms.

Where a proposed action exceeds this authority, refer the decision.

The companion Hidden Treasure disposition is authoritative for the decisions it explicitly establishes.

No additional architectural decision is established merely by inclusion in a draft document.

### 20. Termination criterion

Operation Clear Deck is complete when the resulting Wayfinder reference provides a sufficiently coherent, intelligible and useful account of the intended architecture to support subsequent solution design.

Not every uncertainty needs to be resolved.

Not every historical question needs an answer.

Not every possible technical realisation needs to be described.

The remaining uncertainties must be discoverable, proportionate and relevant to decisions that still need to be made.

The next undertaking will use this reference and the existing capability assessment to develop the intended solution architecture and evolutionary engineering roadmap.

---

**Preserve the knowledge. Remove competing authorities. Restore clarity.**

The architecture should guide the work, not require the work to accommodate the history of the architecture.
