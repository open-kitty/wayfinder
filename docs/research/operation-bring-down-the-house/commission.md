---
okf_version: "0.2"
title: "Operation Bring Down the House: the commission as given"
description: "The research commission of 16 December 2026, verbatim, with the working rules the dispatching session attached to it."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, core, charter, bring-down-the-house]
related:
  - research/operation-bring-down-the-house
---

# Operation Bring Down the House: the commission as given

Given on 16 December 2026 by the dispatching session of the lab of [the Architect's delegate],
which relayed it as the commission of the operator and Architect. The squad
did not receive it from the Architect directly; the attribution is the
dispatcher's. The commission text below is verbatim, apart from designations,
replaced by neutral phrases in square brackets as on earlier records. The dispatcher's notes
after it are summarised.

## The commission

> **Operation Bring Down the House**
>
> Classification: Architectural investigation and implementation preparation
> Parent undertaking: Operation Saving Grace
> Authority: Research, local experimentation and preparation. No production demolition or landing authority.
>
> **1. Commander's intent**
>
> Remove Core's internal governance and guidance machinery, replacing it with proportionate consumption of the independently useful Charter capability.
>
> Preserve meaningful guarantees, useful engineering capital and native harness integration.
>
> We are not attempting to reproduce the incumbent implementation through a different interface.
>
> **2. Established direction**
>
> - Charter is the provider of governance and guidance capabilities.
> - Core may consume Charter but must remain independently useful without it.
> - Native harness integration and proportionate delivery of governance material remain useful responsibilities.
> - Compulsory mediation, duplicated governance authority and unnecessary internal machinery are undesirable.
> - Events and I/O redesign are deferred to subsequent undertakings.
>
> The anticipated extent of removal is a hypothesis, not a deletion target.
>
> **3. Research foundations**
>
> Consult the existing architectural decisions, implementation evidence and experimental findings, particularly:
>
> - Operation First Contact.
> - Operation Parallax.
> - Operation Bike Shed.
> - Operation Unencumbered Kitty.
> - Operation Open Door.
> - Operation Native Kitty.
> - Relevant Wayfinder architectural decisions.
> - [the delegate lab's] remediation and qualification findings.
>
> Use the current Open Kitty repositories as the implementation baseline.
>
> Do not repeat investigations whose findings remain applicable.
>
> Mandatory implementation prior art
>
> - "Core PR #8257 — First Contact" (https://github.com/open-kitty/spec-kitty/pull/8257)
>
> Inspect the contribution, implementation diff, review findings and associated architectural decisions.
>
> Assess which integration mechanisms, experimental findings and engineering assets can be reused directly in Operation Bring Down the House.
>
> Distinguish demonstrated feasibility from completed responsibility transfer.
>
> Do not assume the implementation approach taken in #8257 must be retained. Equally, do not commission fresh experiments or implementations where existing evidence and assets are sufficient.
>
> Explain how the proposed replacement relates to this prior work, including any consequential departures and their rationale.
>
> **4. Investigation**
>
> *A. Identify the desired consumer journeys*
>
> Establish the smallest coherent set of interactions required for:
>
> - Core coordinating work without Charter.
> - Core coordinating work with Charter.
> - Contributors consuming Charter independently of Core.
> - Native harnesses receiving applicable governance and guidance.
> - Existing projects transitioning to the new arrangement.
>
> Distinguish required capabilities from incumbent implementation conventions.
>
> *B. Establish the demolition inventory*
>
> Identify Core's internal governance machinery and its dependants.
>
> Classify implementation assets according to their prospective usefulness:
>
> - Retain.
> - Adapt.
> - Replace through Charter consumption.
> - Remove.
> - Investigate further.
>
> Include production code, tests, configuration, schemas, CLI commands, documentation, installation assets, compatibility mechanisms and CI infrastructure.
>
> Identify shared utilities that genuinely serve other responsibilities.
>
> *C. Investigate removal-first alternatives*
>
> Conduct local experiments to determine the consequences of removing coherent bodies of governance machinery.
>
> Prefer investigating wholesale removal over progressively extracting individual classes, modules or functions.
>
> Establish:
>
> - What breaks.
> - Which failures expose meaningful responsibilities.
> - Which failures merely expose incidental coupling.
> - Which responsibilities Charter already fulfils.
> - What minimal consumer integration is required.
> - Which apparent guarantees are obsolete, redundant or unsupported by actual consumer needs.
>
> A failing test is evidence to investigate, not an automatic instruction to restore deleted behaviour.
>
> *D. Establish the replacement architecture*
>
> Propose a minimal, coherent realisation of Core's remaining governance-related responsibilities.
>
> Do not introduce:
>
> - A second governance authority.
> - Permanent fallback resolvers.
> - Synchronisation between competing governance models.
> - Compatibility facades that reproduce obsolete abstractions.
> - Compulsory Charter establishment.
> - Speculative infrastructure for subsequent Events or I/O redesign.
>
> Identify any actual deficiencies in Charter separately from Core's integration requirements.
>
> *E. Establish verification and transition needs*
>
> Identify the meaningful guarantees that must survive the intervention and propose proportionate verification through actual consumer journeys.
>
> Investigate installation, upgrade and existing project transition implications.
>
> Preserve historical evidence where necessary without requiring obsolete operational machinery to remain functional indefinitely.
>
> **5. Evolutionary approach**
>
> Recommend an implementation and integration sequence based on the findings.
>
> Prefer coherent capability replacement and decisive retirement of superseded machinery over prolonged coexistence.
>
> Use ordinary topic branches and PRs. Do not establish another long-lived product line.
>
> Identify opportunities for parallel work, integration dependencies and appropriate decision points without prematurely prescribing work packages.
>
> **6. Deliverables**
>
> Produce:
>
> 1. Proposed target architecture and consumer journeys.
> 2. Evidence-backed retention and demolition inventory.
> 3. Experimental findings, including counterexamples and limitations.
> 4. Meaningful guarantees and verification approach.
> 5. Transition and compatibility assessment.
> 6. Recommended implementation sequence.
> 7. Outstanding decisions requiring the Architect's judgement.
>
> Provide approximate estimates of implementation effort and removal extent where evidence permits. Neither estimate constitutes an acceptance criterion.
>
> **7. Boundaries**
>
> - Operation Open Arms retains priority for community contribution handling.
> - Core PR #8305 already has an active landing undertaking.
> - Events and I/O redesign remain outside scope.
> - Incidental removal of machinery exclusively supporting retired governance responsibilities is within investigative scope.
> - Local destructive experiments are permitted in isolated working copies.
> - No production implementation, landing, publication or irreversible repository changes are authorised by this commission.
>
> **8. Behavioural expectations**
>
> Challenge the proposed direction where evidence warrants it.
>
> Do not manufacture justification for demolition, preserve machinery out of habit, or transform recommendations into compulsory mechanisms.
>
> Exercise situated engineering judgement.
>
> Preserve the guarantee. Not the fucking implementation.
>
> Remove the constraint. Not the fucking symptom.
>
> Cum gaudio facta · Ad gaudium facta.

## The dispatcher's working rules, summarised

- Findings go into Wayfinder's research section, in this folder, on a topic
  branch opened as a draft pull request. That is the only repository write
  allowed; nothing is landed, and nothing is pushed to Core or Charter.
- Experiments run in local, throwaway working copies.
- Earlier findings are read, not redone. The dispatcher named where each
  lives.
- Focused tests only, except that removal experiments may run what they
  need locally.
- State what is verified and what is inferred or unverified.
