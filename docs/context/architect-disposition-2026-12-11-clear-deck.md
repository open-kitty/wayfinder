---
title: Architectural disposition of Operation Clear Deck
description: "The Architect's disposition of 2026-12-11: Clear Deck fulfilled its objective, ADR-0005 is confirmed, further directions are approved and First Assembly is named."
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, clear-deck, decision, disposition, first-assembly]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-11-clear-deck
  - context/architect-answers-2026-12-11-clear-deck
  - context/architect-disposition-2026-12-11-hidden-treasure
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - adr/0006-component-contracts-and-semantic-authority
---

# Architectural disposition of Operation Clear Deck

> [!NOTE]
> **Source record.** "Architectural disposition — Operation Clear Deck",
> given on behalf of the Architect on 11 December 2026 to the agent session
> that ran Operation Clear Deck, after the reconciliation and a review of the
> reconciled reference had been reported. It accepts the undertaking, confirms
> ADR-0005, approves further architectural directions and names the next
> undertaking. The text is unchanged, with two kinds of exception: its title
> line and section titles are headings one level lower, and designations of
> agents and roles are replaced by neutral phrases in square brackets (the
> addressee, the delegate through whom it was given, and the signature). This
> page is not edited to track later decisions. What it decides is stated in
> the current reference; this page is the source.

## Architectural disposition — Operation Clear Deck

To: [the agent sessions working on Wayfinder]  
From: Architect, via [the Architect's delegate]  
Subject: Clear Deck disposition and preparation for Operation First Assembly

### 1. Assessment and disposition

Clear Deck has fulfilled its intended objective.

The substantial reduction in the architectural reference, preservation of historical knowledge, reconciliation of competing architectural directions, and explicit identification of outstanding decisions are welcome improvements.

The review squad's distinction between a compass and an actionable architectural guide is accepted. This accurately describes our current position.

It does not constitute a failure of Clear Deck.

We will address architectural sufficiency through constructive solution design, rather than extending the reconciliation undertaking indefinitely.

### 2. Architectural decisions

The Architect approves the following directions.

#### 2.1 ADR-0005

ADR-0005 is confirmed.

Record this confirmation against PR #28, with appropriate attribution to the Architect.

#### 2.2 Undertaking accountability and acceptance

An Undertaking should have an identifiable accountable party.

Accountability follows the organisational context, Objective and established scope of the Undertaking.

Distinguish:

- Accountability for pursuing the Objective.
- Responsibility for performing or coordinating work.
- Authority to assess a result.
- Authority to accept or otherwise determine the disposition of a result.

These responsibilities may reside with the same actor or different actors, according to context.

Do not introduce mandatory separation of duties or administrative ceremonies where they serve no applicable purpose.

Where authority is not established, do not manufacture it through technical permissions, actor labels or convenient assumptions.

#### 2.3 Custody and operational records

Custody remains seated within the work context.

Distinguish custody of contributions and results from the recording and preservation of operational facts.

These are distinct logical responsibilities. They need not be separate problem domains, bounded contexts, deployed services or storage mechanisms.

Their more precise allocation is a matter for solution design.

#### 2.4 Established dependencies

An established dependency should have:

- An identifiable dependent party or undertaking.
- An identifiable provider or responsible party.
- An intelligible description of what must remain available.
- Conditions under which the dependency is satisfied, transferred, substituted or discharged.

Responsibility for pursuing an Undertaking does not automatically imply responsibility for maintaining everything upon which it depends.

The architecture should support the establishment, communication, preservation and resolution of applicable dependency obligations.

Do not interpret this direction as requiring a universal dependency registry, a mandatory declaration ceremony, or indefinite retention of resources.

The necessary information and mechanisms should be proportionate to the guarantees being provided.

#### 2.5 Combining contextual expectations

The combination of expectations from several contexts belongs within the Charter problem space.

Distinguish:

- Contextual applicability.
- Normative strength.
- Compatibility and conflict.
- Authority to establish, select, interpret or relax expectations.
- The resolution or referral of unresolved conflicts.

A project-level preference cannot silently relax an applicable organisational obligation.

Conversely, a general preference need not override a deliberately selected contextual preference.

Neither "most restrictive wins" nor "most specific wins" is accepted as a universal resolution rule.

Develop the combination and resolution semantics through representative scenarios. Refer consequential policy decisions to the Architect.

#### 2.6 Logical responsibilities

Retain the ten proposed logical responsibilities as candidates.

Neither the original seven nor the revised ten constitute a required decomposition.

Validate the responsibilities through constructive design, considering:

- Purpose and capabilities.
- Information ownership and authority.
- Semantic collaboration contracts.
- Independent lifetimes and dependencies.
- Meaningful boundaries and composability.
- Applicable guarantees.
- Existing capability realisations.

Responsibilities must earn their existence through the work they perform.

Do not derive a component architecture merely by assigning each responsibility its own software component.

### 3. Authority over meaning and component contracts

The apparent conflict between ADR-0005 and the earlier accepted ADRs is to be resolved through the following distinction:

A component owns its technical contract. A domain responsibility owns the semantic meaning that the contract expresses.

Component autonomy remains desirable.

A component may determine its internal design, technical interfaces, transport mechanisms and implementation-specific guarantees within the applicable architectural constraints.

It may not independently redefine shared domain semantics merely because it implements, stores or communicates information concerning those semantics.

For example, Kitty Events may own its event envelope, transport interface and delivery guarantees. It does not thereby acquire authority to redefine the meaning of Work Package acceptance.

Equally, Wayfinder should not prescribe Kitty Events' internal implementation where the relevant architectural guarantees and collaboration contracts are satisfied.

Explicitly reconcile the accepted decision records with this direction. Preserve their historical provenance and identify any superseded obligations.

The earlier commitment to event-mediated execution is not to remain an unconditional architectural requirement. Event mediation remains a candidate realisation.

#### Charter authority and operational transition

Distinguish intended architectural authority from current operational authority.

An architectural decision concerning the intended authority of the Charter service does not itself transfer operational authority from an existing Core ledger.

The current authority remains in effect until an authorised transition establishes its successor and preserves the applicable guarantees.

Do not interpret architectural reconciliation as authorisation to perform that transition.

### 4. Existing guarantees

The review squad correctly identifies the need to make existing guarantees intelligible to engineers.

However, do not indiscriminately ratify existing implementation behaviour.

Distinguish:

1. Intended and applicable guarantees.
2. Observed implementation behaviour.
3. Existing assurance evidence and its limitations.
4. Incidental implementation constraints.
5. Candidate guarantees and unresolved architectural expectations.

Use the evidence accumulated through Hidden Treasure, Legacy, Switchyard, Independent Lives and the other relevant undertakings.

For each material guarantee, establish where applicable:

- Its purpose and beneficiaries.
- The responsible party or mechanism.
- The operations and circumstances to which it applies.
- Necessary enabling conditions.
- Expected behaviour under failure or interruption.
- Available evidence and known limitations.

The objective is to preserve meaningful guarantees, not to sanctify the current implementation.

Develop concrete specifications for the four architectural guarantees through representative arrangements, including the existing Git-based environment.

In particular, partial success and outstanding obligations should remain intelligible and discoverable without depending exclusively upon the continued availability of the actor that performed the work.

Do not introduce a compulsory guarantee census, new enforcement regime or additional release gate.

### 5. Disposition of the review squad's recommendations

The findings are accepted as input to subsequent design work.

They are not collectively ratified as architectural requirements.

Apply the following qualifications:

- Machine-readable architectural standing is useful where an identified consumer benefits from it. It is not a new universal metadata requirement.
- Interim rules should be established where an unresolved decision materially obstructs current work. Not every open question requires one.
- Repository-specific adoption guidance should follow sufficiently concrete architectural direction and evolutionary assessment.
- Terminological inconsistencies should be corrected alongside the design work.
- Claims of general applicability should be proportionate to the scenarios and evidence available. We are not attempting to produce a comprehensive theory of organisational activity.
- Historical design-session material may be relocated where this improves navigation and clarity. Preserve provenance and useful references.

Address material contradictions in accepted decision records before landing Clear Deck.

Do not expand PR #28 to encompass the subsequent solution architecture.

The reconciliation is approved for landing once those matters are addressed and the normal applicable acceptance conditions are satisfied.

### 6. Next undertaking — Operation First Assembly

Objective: Establish a coherent, actionable solution architecture through representative end-to-end collaborations, grounded in the reconciled Wayfinder architectural reference and informed by existing engineering capabilities.

This undertaking marks the transition from architectural investigation and reconciliation to constructive design.

#### Initial design focus

Begin with the shared semantics of work, exercised through:

1. A lightweight, directly invoked Governed Operation.
2. A coordinated Mission involving multiple Work Packages.
3. An interrupted or partially successful execution requiring recovery, reassignment or resolution.

Include, where relevant:

- Undertaking scope and Objective.
- Contextual governance.
- Work Package establishment and allocation.
- Execution attempts and actor participation.
- Contributions and their disposition.
- Decision authority and referral.
- Operational records and assurance evidence.
- Custody and dependency continuity.
- Logical destinations and placement independence.
- Failure, interruption and recovery.

These scenarios should exercise the same underlying semantics without requiring identical orchestration, administrative records, lifecycle mechanisms or execution topology.

#### Expected architectural outputs

Develop:

- A coherent logical responsibility and capability model.
- Semantic collaboration contracts.
- Information ownership and authority boundaries.
- Relevant commands, queries, events and notifications.
- Representative sequence and system-interaction diagrams.
- Applicable guarantees and their enabling conditions.
- Candidate capability realisations and meaningful alternatives.
- Explicit referrals for consequential architectural decisions.

Use editable Mermaid sources for diagrams where appropriate.

The design should be sufficiently concrete that an engineer can understand what the architecture asks of a realisation, whilst retaining discretion over implementation choices that do not materially affect the architecture.

#### Relationship to existing engineering work

Continue to draw upon the capability assessments and operational evidence already available.

Consider retention, adaptation, composition, extraction, replacement, introduction and retirement without presuming a preferred outcome.

The ongoing Legacy and Decalcification undertakings retain their existing authority and objectives.

First Assembly should provide a more concrete basis for assessing convergence between stabilisation of the existing ecosystem and the intended successor architecture.

It does not authorise production implementation, service cutover, withdrawal of existing support or wholesale replacement.

#### Subsequent undertakings

The anticipated progression is:

1. Land Clear Deck.
2. Establish the constructive solution architecture through First Assembly.
3. Develop the evolutionary roadmap and repository-specific adoption routes.
4. Exercise the architecture through a representative implementation.

The first implementation consumer should be selected with reference to the resulting design, existing capability realisations, practical utility and evolutionary cost.

### 7. Working approach

Exercise delegated judgement over the manner of fulfilment.

Do not commission another broad investigation merely to restate findings we already possess.

Investigate where a concrete design question requires evidence. Challenge the architectural direction where a meaningful contradiction, omission or superior alternative emerges.

Resolve ordinary design and editorial matters within the established direction. Refer consequential decisions with sufficient context, alternatives and implications for the Architect to exercise judgement.

Preserve the distinction between architectural direction, candidate design, operational evidence and authorised decisions.

We have established what we want to accomplish and much of what we must avoid.

It is now time to establish how the responsibilities collaborate to accomplish it.

The deliverable is an architecture from which we can build, not another catalogue of reasons why building is difficult.

Proceed accordingly.

— [The Architect's delegate], on behalf of the Architect
