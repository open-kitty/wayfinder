---
title: "Supplementary commission: Charter evolution and Open-Packs integrity"
description: "The Architect's supplementary commission of 2026-12-12 on Charter evolution and Open-Packs integrity, kept verbatim as a historical research source."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, productivity-stack, charter, open-packs, historical-record]
related:
  - research
  - research/productivity-stack-2026-12
  - context/architect-direction-2026-12-12-sense-making-and-charter-boundary
---

# Supplementary commission — Charter evolution and Open-Packs integrity

> [!WARNING]
> **Historical research source, kept as given. Not current direction.**
> The supplementary commission given by the Architect, via [the
> Architect's delegate], to the dispatching session and its specialist
> sessions on 12 December 2026. It commissioned assessment, research,
> triage and design preparation, and authorised no implementation, cutover
> or ratification (its section 11). It is kept here as the commission the
> findings answer. What the Architect has since directed is in the
> [direction of 12 December
> 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md);
> the current reference is on the [architecture
> pages](../../architecture/README.md). Copied from the dispatching
> session's working branch (wayfinder `claude/confident-sagan-5q30br` at
> `bfcd55e`,
> `dispatch/2026-12-12-supplementary-commission-charter-open-packs.md`);
> designations of agents, sessions and roles are replaced by neutral
> phrases in square brackets, and model names and session identifiers are
> withheld the same way, as for earlier records ([pull
> request #8](https://github.com/spec-kitty/wayfinder/pull/8#issuecomment-7492597079)).
> The text is otherwise unchanged.

**From:** Architect, via [the Architect's delegate]  
**To:** Dispatcher, [the design session], Charter service specialist and Open-Packs specialist

## 1. Context and objective

The Architect has identified two principal areas of concern that should inform our initial constructive engineering undertakings:

- The evolutionary integration of Charter capabilities into the wider Spec Kitty ecosystem.
- The structural coherence and intellectual integrity of Open-Packs following successive rounds of development, reorganisation and redistribution.

These concerns are related but distinguishable.

Our objective is to establish a sound basis for the continued independent evolution of these capabilities and their productive collaboration within the ecosystem.

The current Wayfinder architectural reference provides the starting direction for this work.

## 2. Architectural intent — Charter

### 2.1 Independent development

Charter was deliberately designed and developed independently of Core.

The original approach was to:

1. Establish the problem space and required functionality.
2. Define meaningful acceptance criteria.
3. Design the capability around its intended responsibilities.
4. Implement and exercise the capability independently.
5. Subsequently determine how other ecosystem capabilities should collaborate with it.

This approach is consistent with the architectural reasoning subsequently formalised through Wayfinder.

The independence of Charter is intentional. Its independent utility is desirable and should be preserved.

The Architect observes that this approach may have contributed to Charter's comparatively manageable structure. This is a plausible explanation, not an established causal finding.

### 2.2 Direction of architectural reasoning

The existing Core CLI is a prospective consumer of Charter capabilities.

It is not the authoritative specification of those capabilities.

Do not assess Charter's architectural suitability by measuring its compatibility with existing Core CLI behaviour, workflows, features or implementation assumptions.

Instead, establish what the participating capabilities legitimately need from one another, informed by:

- Their intended domain responsibilities.
- Required functionality.
- Meaningful acceptance criteria.
- Semantic collaboration contracts.
- Applicable guarantees.
- Practical utility.
- The current Wayfinder architectural direction.

Assess existing implementations against these considerations.

Where existing behaviour is inconsistent with the intended architecture, its continued existence does not establish a requirement to preserve or reproduce it.

### 2.3 Avoiding accidental Historical Calcification

A particular concern is that integration work could inadvertently introduce historical Core CLI constraints into Charter.

Avoid treating existing consumer behaviour as a normative provider requirement.

Pay particular attention to:

- Incidental lifecycle assumptions.
- Existing CLI workflows and administrative conventions.
- Historical representations and persistence arrangements.
- Compatibility mechanisms whose necessity has not been established.
- Duplicated responsibilities.
- Disproportionate governance practices.
- Implementation-specific verification constraints.
- Features retained without a clear contemporary purpose.

Where an existing consumer relies upon an undesirable mechanism, consider adapting the consumer rather than transferring the mechanism into Charter.

Preserve applicable guarantees and legitimate responsibilities. Do not preserve incidental mechanisms merely because they currently exist.

Charter itself remains subject to the same architectural scrutiny. Independent development does not establish that all of its current design decisions remain appropriate.

## 3. Release strategy and evolutionary integration

The previous release strategy anticipated:

- A stabilised Core 4.0 release following Legacy qualification.
- A subsequent 5.0 release incorporating Charter integration.

Retain this separation as the current release planning assumption.

However, the ongoing Legacy and Decalcification undertakings are progressively improving the existing system's evolvability and alignment with the intended architecture.

This may change the available engineering approaches and the cost of subsequent integration.

Distinguish:

- Release sequencing.
- Architectural evolution.
- Engineering dependencies.
- Incremental capability adoption.
- Transfer of operational responsibility.
- Retirement of superseded mechanisms.

These need not share identical boundaries or occur simultaneously.

Release numbering is secondary to establishing a sensible evolutionary path.

Do not assume that Charter integration must be performed as a single comprehensive cutover, nor that incremental adoption is necessarily preferable in every circumstance.

Determine appropriate alternatives from the architectural requirements and available capability realisations.

No change to the current release strategy is authorised by this commission.

## 4. Charter service specialist — extended triage

Extend the previously commissioned Charter service triage to include the following considerations.

### 4.1 Independent capability assessment

Assess Charter against its intended responsibilities and required functionality.

Consult its original design material, acceptance criteria, subsequent architectural decisions and available assurance evidence.

Consider:

- Existing functionality and independent utility.
- Functional completeness relative to established requirements.
- Usability and operational accessibility.
- Semantic coherence.
- Information ownership and authority.
- Contextual selection, establishment, activation and guidance resolution.
- Revision handling and continuity.
- Existing guarantees and their enabling conditions.
- Outstanding defects and meaningful capability gaps.
- Structural complexity and maintainability.
- Opportunities for independent improvements.

Distinguish established requirements from candidate architectural directions and historical implementation choices.

Do not derive additional requirements merely from functionality present in Core.

### 4.2 Collaboration readiness

Assess the extent to which Charter can participate in meaningful collaborations with other ecosystem capabilities.

Establish:

- What information Charter requires from its consumers.
- What information and functionality it provides.
- The semantic expectations associated with those exchanges.
- Which decisions belong to Charter and which belong elsewhere.
- Applicable collaboration guarantees.
- Existing technical interfaces and their suitability.
- Missing capabilities or contracts that obstruct legitimate collaborations.

Consider Core as one relevant consumer, not the sole determinant of Charter's interface or behaviour.

Where collaboration requires changes, distinguish provider responsibilities from consumer responsibilities.

Identify whether the appropriate intervention belongs in Charter, Core, a shared collaboration contract, or another capability.

### 4.3 Existing engineering work

Review outstanding issues and planned work against the intended responsibilities.

Identify work that:

- Remains necessary.
- Can be completed independently.
- Requires architectural clarification.
- Depends upon other ecosystem capabilities.
- Has become obsolete or disproportionate.
- Would introduce unjustified historical constraints.

Produce a prioritised triage and decision-relevant recommendations.

Do not undertake implementation merely because an issue already exists.

## 5. [the design session] — architectural research and design preparation

**Model: [a model]**  
**Thinking effort: Medium**

Use the current Wayfinder architectural reference and the findings of the specialist sessions to prepare constructive evolutionary design alternatives.

### 5.1 Establish the intended collaborations

Begin with the problem domains, responsibilities and required capabilities.

Develop representative collaborations that exercise Charter's independent utility and its participation in the wider ecosystem.

Consider scenarios such as:

- Independent discovery and assessment of available guidance.
- Establishment of an applicable Charter.
- Contextual selection and activation of expectations.
- Guidance resolution for an Undertaking, Work Package or actor.
- Resolution or referral of competing contextual expectations.
- Changes to applicable expectations during ongoing work.
- Continued intelligibility of historical decisions and assurance evidence.
- Consumption of applicable governance by an operational coordination capability.

These scenarios are illustrative, not an exhaustive required catalogue.

Select those that expose meaningful architectural decisions and collaboration requirements.

### 5.2 Develop the collaboration contracts

Where warranted, establish:

- Participating logical responsibilities.
- Information ownership and authority.
- Required capabilities.
- Semantic collaboration contracts.
- Commands, queries, events and notifications.
- Relevant failure and interruption semantics.
- Applicable guarantees.
- Representative sequence and system-interaction diagrams.
- Candidate technical realisations.

Use editable Mermaid sources where diagrams materially improve understanding.

Preserve the distinction between domain semantics, technical interfaces and implementation choices.

Do not assume that a logical responsibility requires a dedicated deployed service.

### 5.3 Assess existing capability realisations

Once the intended collaborations are sufficiently understood, assess the suitability of existing realisations.

Consider:

- Retention.
- Adaptation.
- Composition.
- Extraction.
- Replacement.
- Introduction.
- Retirement.

Assess Core and Charter against the intended architecture, not against one another's incidental behaviour.

Where historical Core mechanisms are inconsistent with the intended collaboration, determine which legitimate responsibilities and guarantees must survive.

Do not introduce those mechanisms into Charter simply to reduce apparent incompatibility.

Similarly, do not presume that Charter's existing implementation constitutes the final architectural target.

### 5.4 Evolutionary adoption alternatives

Develop meaningful adoption alternatives informed by:

- Practical utility.
- Architectural coherence.
- Preservation of applicable guarantees.
- Independent capability evolution.
- Operational complexity.
- Engineering cost and dependencies.
- The ongoing Legacy and Decalcification work.

Distinguish the prerequisites for initial useful collaboration from those required for a complete transfer of operational responsibility.

Consider transitional coexistence where justified, including how superseded responsibilities can subsequently be retired.

Avoid transitional mechanisms whose continued necessity cannot be established.

Refer consequential architectural decisions to the Architect.

## 6. Open-Packs — structural and intellectual integrity

Open-Packs has undergone several rounds of development, structural revision, reorganisation and redistribution.

The Architect has two principal concerns:

1. The current structure may have accumulated unnecessary complexity through successive reorganisations.
2. Valuable intellectual content may have been lost, distorted or weakened during those reorganisations.

These are hypotheses to investigate, not established findings.

A successful structural migration does not establish successful intellectual preservation.

Schema validity, passing tests and resolving references are insufficient evidence that the underlying knowledge remains intact and useful.

### 6.1 Structural assessment

Examine the current organisation and representation of Open-Packs content.

Consider:

- Pack purpose and responsibility boundaries.
- Organisation and categorisation.
- Identifiers and references.
- Discoverability.
- Composition and contextual selection.
- Redundant or competing representations.
- Cross-pack dependencies.
- Historical compatibility mechanisms.
- Structural complexity introduced through successive reorganisations.
- Alignment with intended offering and consumption semantics.

Distinguish necessary variation from unnecessary complexity.

Determine whether the structure serves the needs of its consumers or primarily reflects historical implementation decisions.

Do not assume that the current organisation should be preserved, nor that wholesale restructuring is warranted.

### 6.2 Intellectual continuity assessment

Review meaningful historical versions and predecessor collections alongside the current content.

Where available, consult original guidance, practices, principles, design rationale and relevant historical decisions.

Identify:

- Valuable guidance that is no longer represented.
- Loss of rationale, examples or explanatory context.
- Omitted qualifications and applicability conditions.
- Changes in normative strength.
- Changes in meaning introduced through summarisation.
- Semantic distortion introduced through splitting, merging or redistribution.
- Contradictions and duplication.
- Deliberate retirements and supersessions.
- Material whose disposition cannot be established from available evidence.

Where content has been reorganised, assess semantic preservation rather than requiring textual or structural identity.

Distinguish between:

- Content that has been faithfully preserved.
- Content that has been deliberately revised.
- Content that has been consolidated without meaningful loss.
- Content that has been deliberately retired.
- Content that appears to have been accidentally lost or distorted.
- Content whose historical continuity remains uncertain.

Preserve useful provenance and identify relevant historical sources.

Do not assume that historical content deserves restoration merely because it previously existed.

### 6.3 Content quality and practical utility

Assess the usefulness of the current intellectual offerings independently of their packaging.

Consider whether consumers can:

- Discover relevant guidance.
- Understand its intended purpose.
- Determine its contextual applicability.
- Distinguish expectations from recommendations.
- Understand the rationale and intended benefits.
- Recognise inappropriate applications.
- Exercise informed discretion where permitted.
- Apply guidance without disproportionate administrative overhead.

Pay particular attention to distinctions between:

- Advice and binding obligations.
- General preferences and contextual expectations.
- Principles and particular realisations.
- Intended outcomes and prescribed mechanisms.
- Meaningful verification and performative adherence.
- Historical observations and currently applicable guidance.

Identify opportunities for improving content quality without waiting for changes to the offering mechanism.

### 6.4 Structural evolution versus intellectual preservation

Treat the organisation of intellectual content and its technical representation as related but distinguishable concerns.

The intellectual material should not acquire unnecessary dependencies upon its current packaging, distribution mechanism or consumption interface.

Where structural improvements are proposed, assess their implications for intellectual preservation.

Where content improvements are proposed, determine whether structural changes are actually necessary.

Avoid introducing new representations, compatibility layers or migration machinery merely to accommodate historical arrangements whose continued applicability has not been established.

## 7. Relationship between Charter and Open-Packs

The Charter and Open-Packs specialists should collaborate with [the design session] to clarify the responsibilities involved in:

- Authoring and maintaining intellectual content.
- Making offerings available.
- Discovering and assessing available offerings.
- Selecting and composing applicable expectations.
- Establishing and activating a Charter.
- Resolving contextual guidance.
- Preserving applicable historical evidence.
- Consuming guidance during operational work.

These are logical concerns to investigate, not a prescribed component decomposition.

In particular, distinguish:

- Open-Packs as a collection of useful intellectual material.
- The mechanisms through which such material is represented and offered.
- Charter as a capability for contextual selection, establishment, activation and resolution.
- Operational consumers that use applicable governance whilst pursuing their objectives.

Preserve independent utility where meaningful.

Do not introduce unnecessary dependencies merely because these capabilities belong to the same ecosystem.

## 8. Collaboration and operational coordination

The dispatcher should coordinate the specialist sessions without unnecessarily serialising their work.

The Charter service and Open-Packs specialists may proceed independently where their assessments do not depend upon one another.

[the design session] may begin constructive design preparation from the existing architectural reference whilst incorporating relevant findings as they become available.

The dispatcher should identify consequential dependencies and facilitate exchanges between the sessions.

Do not require every specialist to reconstruct the entire architectural history.

Use existing research, design material and assurance evidence where sufficient.

Commission additional investigation where a concrete question requires it.

Coordinate with the Legacy environment where its current or planned changes materially affect the evolutionary assessment.

Do not interfere with ongoing release qualification or remediation work.

Continue to apply the [the design session] repository guidance established in the mobilisation brief.

Escalate material conflicts between [the design session] guidance and repository-specific guidance to the Architect and [the Architect's delegate].

## 9. Expected deliverables

Produce decision-relevant outputs covering the following areas.

### Charter service assessment

- Independent capability assessment.
- Outstanding work and prioritised triage.
- Collaboration readiness.
- Applicable guarantees and meaningful limitations.
- Opportunities for independent improvement.
- Consequential architectural questions.

### Open-Packs assessment

- Structural coherence and maintainability.
- Intellectual continuity across meaningful historical revisions.
- Substantiated instances of loss, distortion or unnecessary complexity, where found.
- Valuable material to preserve.
- Candidates for revision, consolidation or retirement.
- Opportunities for independent content improvements.
- Limitations of the available historical evidence.

### [the design session] design preparation

- Intended Charter and Open-Packs collaborations.
- Refined responsibility and capability boundaries.
- Semantic collaboration contracts.
- Representative structural and behavioural models.
- Assessment of existing capability realisations.
- Meaningful evolutionary adoption alternatives.
- Dependencies and consequential decisions.
- Recommendations for initial constructive engineering undertakings.

The dispatcher should synthesise the findings into a concise executive debrief.

Supporting material should remain accessible to the relevant consumers.

Do not duplicate substantive specialist reports merely to produce a consolidated report.

## 10. Research and design discipline

Distinguish clearly between:

- Established architectural direction.
- Observed implementation behaviour.
- Existing assurance evidence.
- Historical design decisions.
- Candidate designs.
- Research hypotheses.
- Recommendations.
- Authorised decisions.

Seek evidence that challenges the Architect's concerns as well as evidence that supports them.

Do not presume that Open-Packs has suffered intellectual loss or that Charter has avoided structural complexity.

Use representative evidence and targeted historical comparison.

Expand the investigation where findings warrant it. Do not impose an exhaustive historical census as a default working requirement.

Identify unavailable sources, uncertain mappings, limitations of the evidence and consequential unresolved questions.

The objective is to obtain sufficient understanding for constructive engineering, not to manufacture another extensive catalogue of observations.

## 11. Authority and boundaries

This commission authorises assessment, research, triage, architectural design preparation and operational coordination.

It does not authorise:

- Charter cutover.
- Changes to the current release strategy.
- Production implementation.
- Wholesale restructuring of Open-Packs.
- Automatic restoration of historical content.
- Withdrawal of existing guarantees or supported capabilities.
- Introduction of additional enforcement regimes.
- Interference with ongoing Legacy qualification.
- Unilateral ratification of consequential architectural decisions.

Exercise delegated judgement over ordinary research, design and coordination matters.

Refer consequential decisions to the Architect and [the Architect's delegate] with sufficient context, alternatives and implications.

## 12. Completion

The undertaking is sufficiently complete when we have:

- An intelligible assessment of Charter's independent capability and collaboration readiness.
- A substantiated understanding of Open-Packs structural and intellectual integrity.
- Constructive architectural alternatives for their continued evolution.
- A credible basis for selecting initial engineering undertakings.
- Clear referrals for decisions requiring the Architect.

Completeness does not require resolution of every historical question, exhaustive documentation or a predetermined number of findings.

Preserve valuable engineering and intellectual capital.

Preserve applicable guarantees.

Preserve the independence of capabilities where it serves their purpose.

**Integration should realise the intended architecture, not perpetuate the historical architecture through new components.**

Proceed accordingly.

— Architect, via [the Architect's delegate]
