---
title: "Lifecycle outcomes and executable capabilities: the Architect's ruling of 22 December 2026"
description: "Optional author-defined terminal outcomes, no universal vocabulary; existing artefact kinds reused; Core's methodology-neutral primitives invoked only by the definition."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [source-record, ruling, lifecycle, terminal-outcome, guards, executable-assets, definition-driven]
authors:
  - The Architect, as relayed
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-22-crossroads
  - architecture/domain/operational-coordination
  - architecture/logical-architecture
  - plans/open-decisions
---

# Lifecycle outcomes and executable capabilities: the Architect's ruling of 22 December 2026

> [!NOTE]
> **Source record.** The Architect gave this ruling first-hand in the
> Custodian Lab dispatcher session on 22 December 2026. The dispatcher
> relayed it verbatim to the session that wrote this record, and that
> session did not receive it first-hand. The first relay elided one
> sentence; the dispatcher supplied it in a second message the same day,
> and it is restored in place below. Otherwise the text is copied
> unchanged.
>
> **Its elaboration.** A three-page document, "Definition-driven lifecycle
> execution", dated 22 December 2026, was staged with the ruling on the
> branch `claude/adoring-davinci-90czab` of this repository, at commit
> `4319eba`. At the dispatcher's request it is kept with this record as
> [`assets/lifecycle-outcomes-2026-12-22/definition-driven-lifecycle-execution-2026-12-22.pdf`](https://github.com/open-kitty/wayfinder/blob/main/docs/context/assets/lifecycle-outcomes-2026-12-22/definition-driven-lifecycle-execution-2026-12-22.pdf)
> (SHA-256 `321a3f986d9832eb7f2ca8849048210730356b172ee0b6e26708f217e9dc7241`,
> the same as the staged file). It calls itself an "architectural relay". It describes the
> direction as endorsed under an informal designation which, by
> Wayfinder's
> [rule of 14 December 2026](../changelog/2026-12-14-designations-and-drawbridge.md),
> reads "the Architect". Its prose is cited here as elaboration, not as
> the ruling. It says of itself: "Illustrations are not
> an accepted schema or an implementation claim." Passages from it are
> quoted below where they make the ruling more precise.
>
> **Standing.** The Architect's direction, given first-hand and relayed.
> Under [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2 it applies from the moment it is given. It accepts no decision record
> and approves no page. In its own words, it "answers ADR-0089 decision 12
> / Q3 in direction". Charter's
> [ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/203b78a7c3bc6a48e1d64fbe82d6a1ac26b6b20f/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md)
> is Charter's own record, and Charter records the answer there. Not
> edited to track later decisions.
>
> **What it bears on.**
> [Supply, consumption and recording](../architecture/domain/operational-coordination.md#supply-consumption-and-recording);
> the worklist entry
> [questions left by Operation Crossroads](../plans/open-decisions.md#questions-left-by-operation-crossroads);
> [executable assets: trust and authority](../architecture/logical-architecture.md#executable-assets-trust-and-authority),
> which it leaves in force.

## The ruling, as relayed

```text
Architectural ruling — Lifecycle outcomes and executable capabilities. The Architect confirms:
- Lifecycle definitions may declare optional, author-defined terminal outcome identifiers. No universal outcome vocabulary is mandated.
- Formal lifecycle representations identify initial and terminal states, transitions, applicable guards and declared operational behaviour.
- Existing template, asset and guard artefact kinds provide the means to express associated material and executable behaviour. Recover these mechanisms before proposing new ones.
- Pack authors may bundle specialised checks, scripts and references to execution-environment capabilities.
- Core may provide reusable, methodology-neutral execution and verification primitives, such as checking the existence of an explicitly declared artefact.
- Such capabilities are invoked by the applicable authored definition. They must not become implicitly applied, hard-coded Mission Type or step-specific governance.
- Existing trust, executable-asset integrity and execution-authority decisions remain applicable.
This answers ADR-0089 decision 12 / Q3 in direction. Reconcile the outcome semantics with the current Charter lifecycle-provision Mission. This ruling does not broaden the current Mission into action execution, event emission or Core redesign. Those remain separately scoped. No additional release prerequisite is introduced.
```

## From the elaboration

Quoted from the document, by page. Its illustrations and the
configuration it shows are left out: it marks them "not contract syntax".

**Page 1, the decision.**

> A lifecycle is an authored executable graph. Its formal representation
> identifies entry and terminal states, transitions, guards, and, once
> supported, declared actions. Terminal states may carry an optional
> author-defined outcome identifier. No universal state or outcome
> vocabulary is mandated absent a concrete consumer need.

> Guards evaluate transition admissibility; they do not themselves advance
> work.

> Actions perform explicitly declared behaviour when supported and
> authorised. Action points and emits remain outside the current #434
> Mission.

> Outcomes describe a terminal result. Terminality alone does not establish
> fulfilment, authorised acceptance, integration or realised benefit.

> Boundary: retain existing structural checks, including explicit initial
> state, valid transitions and terminal states. No universal liveness
> requirement; no added release gate.

**Page 2, reusable material and capabilities.** It lists the building
blocks to recover: Mission Type, lifecycle, guard, asset ("Executable
script or described invocation/capability reference"), template
("Reusable artefact structure; not implicitly executable"), procedure and
agent profile.

> Core may expose a small set of reusable methodology-neutral primitives.
> Candidate examples: artefact existence, schema conformance,
> command-result assessment, state matching and output existence. The
> available capability is explicitly selected by the authored definition;
> it is never silently applied because a step is called "specify" or a
> type is called "software-dev".

> Exact identifiers, parameter shape and invocation contract remain
> solution design. An artefact existing is evidence of existence, not
> adequacy.

> Trust: pack registration and adoption do not confer execution
> authority. Existing asset identity, integrity, trusted provenance,
> authorisation and execution-environment constraints still apply. Do not
> execute arbitrary template content or ambient shell commands merely
> because a pack names them.

**Page 3, responsibilities and sequencing.**

> The provider supplies applicable definitions. The consumer executes
> them. The ledger records what happened.

> Charter #434: record the outcome ruling and continue the existing
> provision scope. Coordinate effective reads with Keystone S2; include
> provision in the S1+S2 RC only if ready.

> Core receiving side: investigate after actual provision. Exercise
> unfamiliar graphs, branches, rework and guard refusal. Prefer recovering
> existing useful capabilities to building new compensating machinery.

> Release qualification: Core #8410 requires an actual released Charter
> composition and documented consumer journey. Crossroads standalone
> probes do not count as this evidence. No new gate.

## What this record does not do

- It fixes no field name, identifier, parameter shape or invocation
  contract. The elaboration leaves them to solution design.
- It does not widen the Charter lifecycle provision work into actions or
  event emission, and it does not commission a redesign of Core.
- It adds no release prerequisite.
