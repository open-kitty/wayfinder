---
title: Operation Hidden Treasure commission
description: The Architect's commission of 2026-12-11 for a capability assessment of the existing ecosystem and a critical review of Wayfinder's intended architecture.
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, hidden-treasure, capability-assessment, evolutionary-assessment]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-11-untangled-kitty-baseline
  - context/untangled-kitty-acceptance-material-2026-12-11
  - handbook/evolutionary-assessment
---

# Operation Hidden Treasure commission

> [!NOTE]
> **Source record.** "Operation Hidden Treasure: Architectural capability
> assessment and evolutionary discovery", given by the Architect on
> 11 December 2026 to the agent session that ran the investigation. The text
> is unchanged, except that its title lines are this page's headings and its
> numbered section titles are headings. This page marks nothing approved, and
> it is not edited to track later decisions. The investigation it
> commissions is kept under
> [research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/README.md).

## Operation Hidden Treasure

### Architectural capability assessment and evolutionary discovery

**Commissioning authority:** Architect  
**Architectural reference:** Wayfinder, landed revision `a9d6475`  
**Preceding undertaking:** Operation Untangled Kitty, PR #26  
**Nature:** Investigation, architectural challenge and decision support

### 1. Objective

Establish how the existing Spec Kitty ecosystem can contribute to the realisation of Wayfinder's intended architecture.

Identify valuable existing conceptual models, capabilities, mechanisms, collaboration semantics and engineering guarantees. Establish where these remain useful, where their current implementation arrangements compromise their utility, and where the intended architecture itself warrants reconsideration.

The objective is to inform an evidence-based evolutionary direction.

This is neither a compliance audit against an immutable target architecture nor an investigation commissioned to justify a predetermined rewrite.

### 2. Context and working hypotheses

Operation Legacy, Independent Lives, Crime Scene, Switchyard and Untangled Kitty have identified several potentially related concerns:

- Architectural entanglement between independently meaningful responsibilities.
- Compensatory complexity and structural ossification.
- Conflation of operational semantics with particular execution or persistence mechanisms.
- Local optimisation that compromises wider system properties.
- Historical Calcification and insufficient reassessment of inherited arrangements.
- Valuable original architectural intentions whose implementation may no longer adequately serve their purpose.

A working hypothesis is that substantial intellectual and engineering capital already exists within the ecosystem, but that some of its utility has been obscured by implementation entanglement and accumulated adaptations.

A further hypothesis is that the evolutionary direction emerging from Wayfinder and the remediation direction emerging from Legacy may converge.

Neither hypothesis is an established conclusion.

Actively seek corroborating evidence, contrary evidence and alternative explanations.

### 3. Establish the investigation baseline

Use Wayfinder revision `a9d6475`, incorporating the landed Operation Untangled Kitty reference.

Identify and record the actual revisions examined for:

- Spec Kitty Core.
- Kitty Events.
- Charter.
- Relevant reusable governance, profile, skill and Mission Type assets.
- Other existing ecosystem capabilities where relevant.

Review the existing research and remediation findings, particularly:

- Operation Cartography.
- Operation Independent Lives.
- Operation Crime Scene.
- Operation Excavation, where available.
- Operation Switchyard.
- Operation Legacy and current Decalcification work.
- Operation Untangled Kitty.

Reuse existing evidence rather than repeating investigations without a concrete reason.

Distinguish historical observations from current implementation facts. Switchyard's original implementation evidence is pinned to Core revision `7b376ae019`; subsequent findings and remediation may alter its applicability.

Record inaccessible sources and material evidence limitations.

Do not interfere with ongoing remediation or release activities.

### 4. Critically review Wayfinder's intended architecture

This is an explicit and substantive part of the commission, not an optional editorial review.

Before assessing implementation compatibility, establish a working understanding of Wayfinder's current architectural direction, including:

- Problem-domain decomposition.
- Domain responsibilities and boundaries.
- Proposed bounded contexts, where established.
- Capability descriptions and capability relationships.
- Semantic collaboration contracts.
- Commands, queries, events and notifications.
- Structural, behavioural and interaction models.
- Governance and organisational authority relationships.
- Undertaking and operational coordination semantics.
- Work Packages, execution attempts and contribution semantics.
- Dependency relationships and independent lifetimes.
- Placement, persistence, incorporation and publication.
- Failure, interruption, recovery and operational intelligibility.

Review the architectural decisions and rationale supporting these models.

Evaluate whether the proposed architecture:

1. Represents the actual problem domains rather than merely reorganising existing implementation concepts.
2. Assigns responsibilities coherently and at an appropriate level of abstraction.
3. Establishes meaningful boundaries without introducing unnecessary fragmentation.
4. Enables independent evolution and useful composition of capabilities.
5. Preserves necessary guarantees across collaborations.
6. Accommodates both simple and elaborate undertakings proportionately.
7. Leaves appropriate judgement with actors.
8. Avoids prescribing unnecessary implementation mechanisms.
9. Accounts for legitimate operational variation and failure conditions.
10. Omits responsibilities, relationships or capabilities that existing operational experience demonstrates are necessary.

Challenge the proposed domains, boundaries, responsibilities and architectural decisions where evidence warrants it.

Identify alternative decompositions or interpretations where these offer meaningful advantages.

In particular, investigate whether Wayfinder has:

- Mistaken an implementation concern for a problem-domain responsibility.
- Introduced conceptual distinctions without meaningful operational consequences.
- Separated responsibilities that are more usefully treated together.
- Combined responsibilities with incompatible purposes, authority or lifetimes.
- Overlooked existing capabilities that could simplify its intended architecture.
- Assumed guarantees that cannot be established under its proposed collaboration arrangements.
- Reproduced historical assumptions without sufficient justification.

Do not assume that Wayfinder's architecture is correct merely because it is the current reference.

Where architectural changes appear warranted, explain the evidence, rationale, consequences and alternatives. Refer substantive decisions to the Architect rather than silently ratifying them.

### 5. Discover existing capabilities

Map the actual capabilities of the existing ecosystem independently of its current component and repository structure.

Investigate the meaningful operations and guarantees already available, including where relevant:

- Objective and undertaking representation.
- Mission and Governed Operation invocation.
- Work decomposition and Work Package progression.
- Execution attempts, interruption and resumption.
- Actor selection, profiles and delegated work.
- Coordination and orchestration.
- Recipe discovery, selection and application.
- Contextual governance resolution.
- Decision referral and authorisation.
- Operational event distribution and history.
- State representation and reconstruction.
- Dependency and continued-availability management.
- Workspace and destination resolution.
- Contribution production and preservation.
- Incorporation, reconciliation and publication.
- Verification, assessment and acceptance.
- Retirement, cleanup and recovery.

For each material capability, establish its purpose, consumers, inputs, outputs, authority assumptions, dependencies and meaningful guarantees.

Distinguish:

- A capability that does not exist.
- A capability that exists but is not exposed usefully.
- A capability whose semantics are fragmented across several mechanisms.
- A capability that exists but is entangled with unrelated responsibilities.
- A mechanism that appears capable of providing a guarantee but has not been qualified to do so.
- A capability that is already adequate for its intended purpose.

Do not infer missing functionality merely from missing interfaces, terminology or dedicated components.

### 6. Compare intended and existing capabilities

Relate the existing capability landscape to Wayfinder's domain and collaboration models.

Use representative operational traces and targeted implementation inspection to establish how capabilities actually collaborate.

Investigate where responsibilities cross proposed boundaries, including:

- Coordination decisions embedded in execution mechanics.
- Governance interpretation embedded in unrelated operational paths.
- Persistence or placement mechanisms determining domain semantics.
- Technical permissions substituted for decision authority.
- Multiple competing representations of the same operational fact.
- Resource lifetimes implicitly coupled to unrelated undertaking lifetimes.
- Infrastructure responsibilities duplicated across actors, skills or orchestration mechanisms.

Distinguish genuine semantic conflicts from harmless implementation similarities.

Shared execution machinery is not inherently architectural entanglement. Separate software components are not inherently architectural independence.

Evaluate the consequences for purpose, guarantees, composability, intelligibility, change cost and operational utility.

### 7. Preserve and identify valuable capital

Identify what is worth carrying forward.

This includes:

- Sound original conceptual models.
- Useful domain distinctions.
- Established collaboration semantics.
- Architectural rationale and historical learning.
- Proven integrity and recovery mechanisms.
- Meaningful verification assets.
- Reusable operational capabilities.
- Useful interfaces and integration mechanisms.
- Effective governance and coordination practices.

The value of an existing asset is not determined by the effort already invested in producing it.

Distinguish the value of the underlying knowledge, purpose and guarantees from the value of retaining its current implementation.

Conversely, do not recommend replacement merely because an existing implementation is unfamiliar, imperfect or historically complicated.

Identify stable and successful subsystems as counterexamples to broad architectural deterioration hypotheses.

### 8. Examine the relationship with ongoing remediation

Review the current direction of Operation Legacy and Decalcification.

Establish where remediation activities:

- Restore useful original architectural intentions.
- Preserve important supported guarantees.
- Remove mechanisms that produce recurring liabilities.
- Improve capability boundaries or independent utility.
- Reduce incidental coupling.
- Address implementation defects without changing architectural semantics.
- Reveal architectural questions that Wayfinder has not yet addressed.

Pay particular attention to Switchyard's finding concerning migrations grouped by execution mechanism rather than purpose and lifetime.

Investigate whether comparable grouping occurs elsewhere and whether it has meaningful adverse consequences.

Distinguish genuine defects, legitimate supported variation and unnecessary accommodation.

The approved migration support-floor decision and existing remediation authority remain unchanged.

Explore whether the Legacy and Wayfinder directions could converge through evolutionary changes. Do not assume convergence, and do not commission changes to achieve it.

### 9. Use the architectural acceptance material

Use the recovered and incorporated material:

- D-01–D-27: design desiderata.
- I-01–I-08: candidate semantic invariants.
- UJ-01–UJ-17: operational user journeys.
- The 85 associated candidate acceptance criteria.

These provide architectural expectations and practical investigation probes.

They are not a blanket implementation mandate.

Select representative journeys that reveal meaningful capability relationships, boundary problems or guarantee limitations.

Eight journeys are not covered by the additional scenario catalogue. This does not require the creation of eight new scenarios. Use the original journeys directly where appropriate.

Classify material findings against relevant expectations using the following interpretations:

| Finding | Interpretation |
|---|---|
| Satisfied | Evidence supporting compatibility with the expectation |
| Partially satisfied | Identify limitations and missing guarantees |
| Not satisfied | Identify the gap and its practical consequences |
| Not applicable | Explain contextual irrelevance |
| Insufficient evidence | Preserve uncertainty |
| Expectation challenged | Refer the architectural expectation itself for reconsideration |

An unmet candidate criterion is a finding, not automatically a defect, implementation ticket or remediation obligation.

Avoid treating these categories as a compulsory exhaustive compliance matrix.

### 10. Handle unresolved architectural decisions

Wayfinder's landed reference is an accepted documentation baseline, not a fully ratified architecture.

The remaining decision topics do not prevent this investigation.

Where a finding depends on an unresolved interpretation, state the assumption and qualify the conclusion.

In particular:

| Concern | Required qualification |
|---|---|
| Accountability and responsibility placement | Identify the assumed allocation of responsibility and authority. |
| Authoritative history | Distinguish precedence, sufficiency, completeness and gap detection. |
| Guarantee fulfilment | Identify the assumed responsible party, beneficiary and applicability. |
| Work Package equivalence | Identify which shared properties and semantics are being compared. |
| Governance failure | State the criterion used to distinguish failure from legitimate discretion or exception. |
| Arrangement terminology | Do not infer governance obligations merely from the names Mission or Governed Operation. |

The Undertaking definition is sufficiently established: pursuit of an Objective within an established scope.

Do not reopen its philosophical identity discussion without a concrete operational modelling problem.

Retain the distinction between architectural questions that must be decided by the Architect and questions that investigation evidence can help resolve.

Where possible, use the investigation to reduce uncertainty around open decisions.

### 11. Investigate actual operational behaviour

Use proportionate, representative probes where source inspection alone cannot establish the relevant behaviour.

Prefer existing meaningful tests, reproducible operational traces and small isolated experiments.

Where appropriate, examine:

- Direct invocation and coordinated pursuit using shared work semantics.
- Interruption and resumption across execution attempts.
- Independent contributions and concurrent changes.
- Shared coordination with separate contribution destinations.
- Retirement whilst another activity still requires a resource or result.
- Governance resolution under changing context.
- Asynchronous decision referral.
- Partial success across operational destinations.
- Refusal and recovery following conflicting or incomplete operations.

Select probes for their ability to distinguish competing explanations or establish consequential guarantees.

Do not run an exhaustive test census or manufacture scenarios solely to increase coverage.

Do not modify production code, active branches, release candidates or operational records as part of these probes.

### 12. Evaluate evolutionary alternatives

For each consequential finding, consider the applicable alternatives:

- Retain.
- Adapt.
- Compose.
- Extract.
- Replace.
- Introduce.
- Retire.

There is no preferred alternative in advance.

Evaluate prospective benefits, costs, risks, dependencies and preservation of guarantees.

Distinguish accumulated liabilities from mechanisms that continue producing liabilities.

Identify changes that could improve capability independence or composability without requiring wholesale replacement.

Where replacement appears appropriate, explain why adaptation or extraction would be inadequate.

Where retention appears appropriate, explain the value of retaining the existing mechanism and its relevant limitations.

Identify plausible evolutionary slices that deliver useful outcomes independently, rather than assuming a single coordinated architectural transformation.

These are decision-support options, not implementation instructions.

### 13. Research discipline

Apply the established OCDD principles to this undertaking.

Organise the investigation proportionately. Select appropriate specialist profiles and independent lines of inquiry where useful.

The investigation should include distinct perspectives on:

- Wayfinder's architecture and domain decomposition.
- Existing ecosystem capabilities and implementation semantics.
- Operational guarantees and evidence.
- Evolutionary options and the relationship with Legacy remediation.

Avoid anchoring every investigator on the hypothesis that existing implementation is defective or that Wayfinder is correct.

A separate agent session is not automatically independent corroboration. Report shared sources, assumptions and commissioning context where relevant.

Seek evidence that could disprove the working hypotheses.

Distinguish:

- Directly observed facts.
- Reproduced operational behaviour.
- Historical evidence.
- Interpretations.
- Hypotheses.
- Architectural recommendations.
- Authorised decisions.

Do not confuse a plausible explanation with a demonstrated causal relationship.

### 14. Deliverables

Produce a coherent, navigable investigation record in Wayfinder.

Use existing documentation conventions and avoid unnecessary duplication.

#### A. Executive debrief

Summarise:

- The most consequential findings.
- Valuable existing intellectual and engineering capital.
- Material capability gaps and boundary problems.
- Challenges to Wayfinder's intended architecture.
- Evidence supporting or contradicting the working hypotheses.
- Potential convergence with Legacy remediation.
- Recommended next architectural decisions.

#### B. Architectural review

Document the review of Wayfinder's domains, responsibilities, boundaries, architectural decisions, capability models and collaboration contracts.

Identify what appears sound, what warrants refinement, what remains uncertain and what may be unnecessary.

Include concrete alternatives and their consequences where appropriate.

#### C. Capability assessment

Provide an evidence-linked mapping between intended and existing capabilities.

Distinguish existing utility, implementation entanglement, missing capabilities, insufficient qualification and architectural uncertainty.

Use a matrix where useful, without requiring every capability to populate an exhaustive schema.

#### D. Representative operational evidence

Preserve relevant implementation references, traces, probes, results and limitations.

Link to prior investigations rather than duplicating their full contents.

#### E. Evolutionary options

Describe plausible approaches to preserving useful capital and improving the architecture.

Include meaningful evolutionary slices, dependencies, risks, trade-offs and decision points.

#### F. Architectural feedback

Identify:

- Proposed corrections or refinements to Wayfinder.
- Newly discovered responsibilities or collaboration relationships.
- Open decisions that the evidence helps resolve.
- Candidate decisions that remain dependent on Architect judgement.
- Architectural questions that proved unnecessary or disproportionately elaborate.

#### G. Diagrams

Where they materially aid understanding, provide editable Mermaid diagrams depicting:

- Existing capability relationships.
- Material responsibility and boundary conflicts.
- Representative collaboration traces.
- Alternative evolutionary arrangements.
- Potential relationships between Legacy remediation and Wayfinder realisation.

Do not create diagrams merely to satisfy a numerical deliverable expectation.

### 15. Authority and boundaries

This commission authorises investigation, analysis, isolated probes and documentation.

It does not authorise:

- Production implementation changes.
- Unrequested remediation.
- Release restrictions or changes to release qualification.
- Withdrawal of supported guarantees.
- Changes to active Legacy or Decalcification commissions.
- Blanket redesign or rewrite.
- Automatic ratification of architectural recommendations.
- New mandatory governance gates, censuses or compliance mechanisms.

Coordinate with the dispatcher to avoid duplicated investigation and interference with active work.

Refer decisions that materially alter scope, supported guarantees or architectural direction to the Architect.

Proceed independently where the established objective and authority are sufficient.

### 16. Completion expectations

Submit the investigation as a reviewable documentation contribution, accompanied by an executive debrief.

Completion requires sufficient evidence and reasoning to support useful architectural and evolutionary decisions.

It does not require:

- Exhaustive repository analysis.
- Resolution of every architectural question.
- A finding for every acceptance criterion.
- A predetermined quantity of reusable assets.
- A deletion target.
- Proof of the initial hypotheses.
- A complete successor implementation design.

Stop investigating when further work is unlikely to materially improve the relevant decisions. Report remaining uncertainty rather than extending the undertaking indefinitely.

The Architect will review the findings and determine subsequent commissions.

### Guiding principle

Preserve the purpose, knowledge and guarantees that remain valuable. Reconsider the arrangements through which they are realised.

Challenge both the existing implementation and the intended architecture.

We are looking for the best evolutionary direction, not vindication of either the past or the present.
