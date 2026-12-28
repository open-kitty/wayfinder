---
title: Architectural disposition of Operation Hidden Treasure
description: "The Architect's disposition of 2026-12-11: the research is accepted, four architectural decisions are approved and supplementary direction is given."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, hidden-treasure, decision, disposition]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-11-hidden-treasure
  - context/architect-direction-2026-12-11-clear-deck
---

# Architectural disposition of Operation Hidden Treasure

> [!NOTE]
> **Source record.** "Architectural disposition — Operation Hidden Treasure",
> given by the Architect on 11 December 2026 with the commission for
> Operation Clear Deck. It accepts the research, approves four architectural
> decisions and gives supplementary direction. The text is unchanged, except
> that its title line and section titles are headings one level lower. This
> page is not edited to track later decisions. The decisions it approves are
> stated in the current reference; this page is their source.

> [!NOTE]
> **Repointed on 16 December 2026** (this note added on 28 December 2026).
> When the repositories moved to the `open-kitty` organisation, references to
> the `spec-kitty` organisation inside the quoted text were changed to
> `open-kitty`, in commit `73e3063`
> ([changelog](../changelog/2026-12-16-open-kitty-org-move.md)). Where the text
> now reads `open-kitty` in a repository reference or address, it read
> `spec-kitty` before. That commit changed nothing else in the quoted text.

## Architectural disposition — Operation Hidden Treasure

**Date:** 11 December 2026  
**Authority:** Architect-approved direction  
**Reference:** Wayfinder PR #27, main `173498b`  
**Status:** Research accepted; architectural direction established  
**Documentation:** https://open-kitty.github.io/wayfinder/

### 1. Disposition of the investigation

Operation Hidden Treasure is accepted as a completed research undertaking.

Its findings provide sufficient decision support to proceed with architectural reconciliation and subsequent evolutionary solution design.

The investigation's limitations remain applicable. Acceptance of the research record does not constitute ratification of every interpretation, recommendation or proposed remedy.

No further general investigative round is requested.

### 2. Architectural decisions

#### Decision 1 — Precedence of architectural direction

**Approved:** The current problem-space architectural direction takes precedence over incompatible historical solution-space assumptions.

The direction established through Operation Untangled Kitty is the basis for subsequent architectural reconciliation, subject to the substantiated corrections and omissions identified through Hidden Treasure.

In particular:

- Undertakings are independent of their coordination arrangements.
- Mission-based coordination and direct governed invocation are legitimate, non-exhaustive arrangements.
- Mission Types are reusable coordination recipes, not prerequisites for undertaking work.
- State machines are candidate mechanisms for operational coordination, not universal architectural foundations.
- Event-mediated execution is a candidate interaction mechanism, not a mandatory characteristic of collaboration.
- Domain responsibilities and semantic collaboration contracts precede decisions about their technical realisation.

Reassess earlier solution-space descriptions, including the Mission Engine, Mission Coordination canvas, applicable invariants and ADR-0004.

Retain earlier decisions where they remain applicable. Explicitly revise or supersede those that do not.

Historical provenance must be preserved, but historical decisions must not retain normative authority merely because they remain documented.

#### Decision 2 — Authority over architectural meanings and contracts

**Approved:** Establish authoritative meanings and contracts according to domain responsibility, rather than existing repository boundaries or implementation ownership.

Distinguish between:

- Architectural meaning and intended guarantees.
- Semantic collaboration contracts.
- Technical interface and transport contracts.
- Authoritative operational information.
- Derived representations and projections.
- Implementations that realise the relevant capabilities.

For example, ownership of an event envelope or delivery mechanism does not establish ownership of the domain meaning conveyed by an event.

Reconcile duplicated definitions concerning work progression, event ordering, Mission Types and governance artefacts accordingly.

Identify the appropriate authority for each meaning. Consumers may maintain derived representations where useful, provided these do not become competing semantic authorities.

The concrete repository, package or service responsible for each contract remains a solution-design decision where not already established.

Do not require Core to conform to an intended Events contract that has not been sufficiently described.

#### Decision 3 — Shared work semantics

**Approved, with refinement:** Establish shared work semantics across direct governed invocation and more elaborate coordination arrangements.

The investigation's proposed minimum — identity, actor, start, ending with outcome and governance context — is useful as a starting point for execution traceability. It must not conflate intended work with its execution.

Preserve the following distinctions:

**Work Package**

A coherent unit of intended work, containing sufficient information about its intent, expected outcome, relevant inputs, constraints and applicable expectations.

**Execution attempt**

An occurrence of performing that work, with sufficient information to establish the participating actor or actors, applicable operational and governance context, progression, outcome and relevant evidence.

**Contribution and disposition**

The results of performing work, together with any applicable assessment, acceptance, incorporation, publication or preservation decisions.

A Work Package may exist before allocation or commencement. It may survive interruption, reassignment and subsequent attempts.

Direct governed invocation and Mission-based execution should share these underlying semantics without requiring identical administrative procedures, records or lifecycle machinery.

A simple invocation may represent the relevant information in a single lightweight record.

More elaborate coordination may establish additional information as required by dependencies, collaboration, governance and operational complexity.

Progressive formalisation must remain possible without unnecessarily restarting the undertaking or duplicating its history.

Do not prescribe universal allocation cardinalities, mandatory review stages or compulsory artefacts where the context does not require them.

#### Decision 4 — Placement of coordination records

**Approved:** Logical destination roles remain independent of physical placement, execution topology and storage mechanism.

This reaffirms the direction established through Operation Switchyard.

Distinguish:

- **Target destination:** where incorporated work belongs.
- **Contribution destination:** where allocated work is performed or recorded.
- **Coordination destination:** where coordination information is maintained.

These are logical roles. They need not correspond to separate repositories, branches, workspaces or storage systems.

Support both co-located and separated arrangements, subject to their respective operational conditions and applicable guarantees.

Co-location may permit atomic persistence of certain changes. Separation may improve review clarity, independent lifetimes and operational flexibility.

Neither arrangement establishes universal atomicity.

Partial success must be intelligible and recoverable within the supported operational context. The system must distinguish accomplished effects from outstanding obligations and must not silently duplicate, overwrite or reverse independent work during recovery.

The default placement arrangement is a separate product decision.

No automated relocation mechanism, speculative migration lifecycle or universal historical-location search is implied by this direction.

### 3. Supplementary architectural direction

#### 3.1 Custody, preservation and recovery

Give explicit architectural consideration to:

- Custody and continued availability of contributions and results.
- Preservation of established dependencies.
- Safe retirement and deletion.
- Interruption, refusal and recovery.
- Reconciliation following partial success or concurrent changes.

These responsibilities are insufficiently represented in the existing capability view.

Determine their appropriate domain relationships and collaboration contracts before deciding whether separate components or services are warranted.

#### 3.2 Practicable guarantees

Preserve the intent of the four challenged guarantees whilst establishing their enabling conditions, responsible parties, applicability and limits.

| Desired property | Direction for reconciliation |
|---|---|
| History completeness and integrity | Establish what evidence is expected and which integrity witnesses permit detection of missing or inconsistent records. Do not claim that a history can universally detect its own truncation. |
| Continued availability | Preserve established dependencies until discharged, transferred, substituted or otherwise legitimately resolved. |
| Applicable expectations | Establish contextual selection, combination, precedence and conflict-resolution semantics. Surface unresolved conflicts for appropriate judgement. |
| Protection against silent overwrite | Protect independent contributions within supported operations and establish meaningful detection, refusal, reconciliation or recovery behaviour. State limitations explicitly. |

These are architectural directions, not final contract specifications.

Do not silently weaken existing supported guarantees. Material changes to obligations, supported conditions or accepted risks require explicit architectural consideration.

#### 3.3 Decision authority and assurance

Retain the distinction between:

- Responsibility and accountability.
- Allocation and participation.
- Decision authority.
- Technical capability and permission.
- Evidence production and assessment.

A caller-supplied actor label does not establish decision authority.

A different reviewer label does not establish independence.

Establish what relevant assurance claims mean, which conditions support them and what limitations apply. Avoid imposing universal independent-review requirements where proportionate contextual assurance is sufficient.

#### 3.4 Historical evidence and current applicability

The F7 probe reinforces the distinction between historical completion and current result integrity.

A record that work was completed or accepted at an earlier point does not establish that its contribution remains present or applicable in the current result.

Preserve accurate historical evidence whilst ensuring that current-state representations do not make unsupported claims about continuing validity or availability.

### 4. Relationship to Legacy and Decalcification

Existing stabilisation and bounded remediation continue under their established authority.

Hidden Treasure supports partial convergence between those undertakings and Wayfinder, particularly concerning assurance, preservation of guarantees and retirement of obsolete responsibilities.

It does not establish convergence in placement, topology and resolution architecture.

Distinguish reduction of accumulated liabilities from changes to the mechanisms that produce them.

Refer the operational integrity findings to the existing remediation and release-triage channels, including:

- Undetected shortening of status history.
- Recovery requiring manual removal of internal lock files.
- F7 contribution overwrite and the meaning of the retained completion state.
- Weaker rollback protection through the automation interface.
- Outstanding destructive-operation protection work.

Assess their significance against existing guarantees and supported behaviour. Do not defer genuine integrity defects merely because successor design is underway.

Conversely, do not introduce structural redesign under the guise of routine remediation.

### 5. Documentation reconciliation

The next architectural undertaking should establish a coherent current Wayfinder reference.

Authorise substantive editorial reconciliation, including consolidation, replacement, relocation, retirement and explicit supersession of material where appropriate.

The resulting reference should:

- Describe one coherent current architectural direction.
- Incorporate substantiated corrections and omissions from Hidden Treasure.
- Preserve meaningful domain distinctions, responsibilities, contracts and guarantees.
- Distinguish current direction from historical decisions, implementation observations and research hypotheses.
- Establish authoritative definitions without unnecessary repetition.
- Retain representative user journeys and acceptance expectations.
- Present consequential open decisions in an intelligible and proportionate manner.

The investigation's estimate that approximately nine of seventy questions are consequential is prioritisation advice, not a deletion mandate. Only six entries were read in full during the reported review.

Resolve questions already answered by established direction. Consolidate overlapping questions. Defer matters that do not yet require a decision. Retain genuinely consequential uncertainties.

No documentation-volume target, question-count target or compulsory new governance mechanism is authorised.

### 6. Subsequent solution design

Once the architectural reference is sufficiently coherent, proceed towards intended solution architecture and evolutionary engineering choices.

Use the existing capability assessment and preserved engineering knowledge to consider:

- Retain.
- Adapt.
- Compose.
- Extract.
- Replace.
- Introduce.
- Retire.

There is no presumption of wholesale replacement, nor an obligation to retain existing implementation merely because effort has been invested in it.

Prefer representative implementation slices that demonstrate meaningful collaboration, composability and operational guarantees before committing to extensive structural change.

The objective is a working, intelligible and evolvable ecosystem, not exhaustive architectural formalisation.

### 7. Authority and continuation

The four decisions and supplementary directions above are approved.

Detailed solution-design decisions remain open where not explicitly resolved.

This disposition does not authorise production implementation, release changes, withdrawal of supported guarantees or wholesale replacement of existing components.

Prepare the subsequent architectural reconciliation undertaking on this basis.

Refer genuinely consequential decisions to the Architect. Exercise delegated judgement on editorial organisation, consolidation and other matters within the established direction.

**Preserve the knowledge. Preserve the purpose. Reconsider the machinery.**
