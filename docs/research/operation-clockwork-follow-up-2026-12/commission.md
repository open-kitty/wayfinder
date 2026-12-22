---
okf_version: "0.2"
title: "Operation Clockwork, follow-up: the commission, as relayed"
description: "The Operator's instructions of 22 December 2026 and the commission 'Surviving execution machinery and its boundaries', as the dispatcher relayed them."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, clockwork, core, events, orchestrator, definition-driven]
related:
  - research/operation-clockwork-follow-up-2026-12
  - research/operation-clockwork-2026-12
  - research/operation-crossroads-2026-12
  - context/architect-disposition-2026-12-22-crossroads
  - context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities
audience:
  - profile: architect
    guidance_text: Your instructions and commission as they reached the research session, so that you can check the relay against what you gave.
  - profile: kitty-maintainer
    guidance_text: What the research was asked to do and not to do. It authorises no implementation and adds no release prerequisite.
---

# Operation Clockwork, follow-up: the commission, as relayed

The dispatcher of the lab of [the Architect's delegate]
(`session_01E5wJU8baCXrqRPo7NdkXTY`) created the
research session (`session_01E5wJU8T1kYQRoeXvy8gxhN`) on 22 December 2026 with
the two texts below, each described as verbatim. The research session did not
receive either first-hand and has not compared them with a copy held
elsewhere. They are kept here as relayed. This page is not a source record
and carries no authority of its own.

**How they are reproduced.** The wording is unchanged. The layout is adjusted
for Markdown: headings keep their level under this page's own, list markers
are made uniform and blank lines are added between paragraphs. The diagram of
section 3.B reached the session as one sentence of arrows and is kept as that
sentence. The Operator's instructions reached the session with one elision,
marked "..." by the dispatcher; it is kept.

**Standing.** The dispatcher's message describes the human as "the Operator
(the Architect when ruling on architecture)". The commission gives its
authority as "Operator / Architect". Under the
[glossary](../../context/glossary.md#responsibility-and-authority), the
Operator's position confers no architectural authority by itself, and this
page does not settle in which role each text was given. It accepts no
decision record and changes no page of the reference.

## The Operator's instructions of 22 December, as relayed

The instructions are addressed to two research sessions. The other,
Operation Ancestral Debt, keeps the same text in its own record
([Wayfinder pull request 141](https://github.com/open-kitty/wayfinder/pull/141),
a draft when this was written). Neither copy has been compared with the
other.

> Saving Grace has landed. You are authorised to commission the two attached research undertakings: Operation Ancestral Debt; Operation Clockwork — Follow-up. Launch separate research sessions. They may proceed in parallel, coordinating their findings with one another and drawing upon the existing Wayfinder, Keystone, Crossroads, Canary and Shattered Glass research.
>
> Before undertaking new research, recover the relevant existing findings and establish what genuinely remains to be investigated. Avoid duplication.
>
> Ensure both sessions understand our current architectural direction, particularly the ongoing Charter lifecycle provision undertaking and our intention to evolve Core towards generic, definition-driven execution.
>
> Neither investigation is to interrupt the ongoing implementation or release qualification work. Relay consequential findings to active implementation sessions where appropriate.
>
> The commissions authorise research and its publication through the existing Wayfinder contribution process. They do not authorise product implementation, additional release prerequisites, new governance machinery or premature technology commitments.
>
> Preserve the distinction between observed facts, historical evidence, candidate explanations, architectural decisions and proposed remediations. ...
>
> Have both sessions challenge their findings through appropriate research and review lenses before presenting their conclusions.
>
> Apply our standing implementer authorisation. Escalate consequential uncertainties and decisions, but do not seek repeated permission to perform the research already commissioned. Proceed.

## The commission, as relayed

### Operation Clockwork — Follow-up

#### Research commission — Surviving execution machinery and its boundaries

Date: 22 December 2026. Recipient: Custodian Lab dispatcher. Commissioning
authority: Operator / Architect. Status: Authorised for research; no
implementation, technology selection commitment or new release gate implied.

##### 1. Purpose

Saving Grace has landed. The incumbent in-tree governance implementation has
been retired, but Core's surviving executor is not thereby established as a
general-purpose execution system.

Operation Clockwork's initial implementation archaeology and Crossroads have
exposed the extent of hard-coded Mission Type, step and lane semantics.
Charter's lifecycle provision is now being realised separately.

Investigate the actual surviving execution and coordination machinery,
particularly its coupling to Events and its capacity to consume the intended
Charter contract.

Central question: What does the remaining machinery actually do, what
responsibilities does it embody, what warrants preservation, and what must
change to realise definition-driven execution?

Do not select replacement or retention in advance. The immediate intent is to
connect the provider capability and its consumer, then establish utility
rather than design around a speculative contract.

##### 2. Recover the authoritative direction and prior research

Start by reconciling existing evidence, not repeating previous
investigations:

- Saving Grace, Core #8393 (https://github.com/open-kitty/spec-kitty/pull/8393), reported landed at e7ad884e.
- Clockwork implementation archaeology (https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/implementation-archaeology.md) and execution traces (https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/execution-traces.md).
- Crossroads research, Wayfinder #136, and its subsequent curated findings and Operator dispositions.
- The current Wayfinder architectural reference, Keystone decisions, Event Horizon, ADR-0007 and ADR-0008, including subsequent amendments and distinctions.
- Charter lifecycle provision, #845 (https://github.com/open-kitty/spec-kitty-charter/pull/845), Charter ADR-0089 and ADR-0050 as subsequently amended; #821 effective-read revision identity and the S2 contract transition.
- Events #331 (https://github.com/open-kitty/spec-kitty-events/pull/331), the relevant Events contract revisions, and the reconciliation-event research.
- Core #8410 (https://github.com/open-kitty/spec-kitty/issues/8410), the actual governed journey qualification boundary.

Check present repository revisions and PR status. Do not treat the state or
titles quoted here as live verification. Use the latest compatible Core,
Charter, Open Packs and Events versions for actual composition trials; report
the exact commits, artefacts and versions used, rather than silently mixing
incompatible heads. A local stand-in, fixture or source analysis is not the
governed journey.

The established direction is:

- Charter supplies contextually applicable, resolved definitions: undertaking/Mission Type, steps, lifecycle graphs, authored guards and associated assets. It does not execute the lifecycle or evaluate the guards.
- Core should execute against supplied definitions, not implement a historically configured software-development FSM with alternate-type branches. Generic execution primitives and reusable guard implementations are legitimate; hidden preconfigured methodological semantics are not.
- Events records facts and establishes record/state continuity, not transition legality. Preserve the distinction between record integrity, lifecycle legality, contextual admissibility and actor authority.
- Coordination concerns allocation, delegation, dependencies, monitoring and fulfilment; it is not identical to executing an individual transition.
- Presentation consumes authoritative definitions and recorded facts without becoming a competing source of state.

Preserve entry and terminal state semantics, optional authored outcome
identifiers without universal outcome vocabulary, and authored guard
references. Step transitions with guards but no actions are the commissioned
Charter scope. Do not infer authorisation for an action engine or arbitrary
script execution. Identify any missing trust or execution semantics for
pack-supplied assets; do not implement them.

##### 3. Scope of the follow-up

###### A. Establish the execution boundary

Trace the current Core implementation from definition acquisition and
revision identity through: Mission initiation and definition recording; step
selection, progression and prerequisite checking; work-package creation,
transitions and guard evaluation; actor authority and review decisions;
dispatch and delegated fulfilment; acceptance, integration, undertaking
fulfilment and lifecycle terminality; recovery, retry, cancellation, resume
and migration.

Identify which modules, symbols and contract fields implement each
capability. Distinguish genuine generic behaviour, deliberate transition
accommodations, incidental implementation structure and hard-coded
methodological assumptions.

Crossroads' initial findings are starting evidence, not a reason to
recommission the same investigation: unfamiliar types unable to finish
without a literal `review` step, named-step file requirements, unchecked
recorded-definition digests, loss of run state, dispatch without governance
consultation, and implicit software-development defaults. Recheck only as
needed against the current composition and track already commissioned fixes.

###### B. Trace the FSM–Events coupling

Investigate the hypothesis that Core's surviving execution machinery is
materially intertwined with Events such that safe FSM remediation may require
event-related changes.

Follow representative journeys through: Resolved Charter definition →
Execution and guard evaluation (with Coordination and actor decisions also
feeding execution) → Event production and persistence → Replay and state
projection → Consumers and presentation, with projection also feeding back
into execution. This is a research lens, not a prescribed implementation
topology. Establish the actual dependency direction, authority and seams.

Identify: where lifecycle semantics are inferred, duplicated or hard-coded;
which component decides, which records, which folds, and which presents;
which event schemas, reducers, validators, command contracts and local
projections assume historical lane names or transition rules; what happens to
normal, refused, failed, retried, repaired and conflicting histories; whether
recorded-state continuity can remain independent of lifecycle legality; what
changes would break replay, acceptance, recovery, old readers or in-flight
undertakings; where revision identity and definition provenance are needed to
make interpretation reliable.

Distinguish the existing local Events library/contracts from Events service
integration. No automatic requirement to deploy or integrate either Events
service follows from this research.

###### C. Investigate the separate Orchestrator repository

Read the actual current implementation of open-kitty/spec-kitty-orchestrator,
not merely Core's adapter or its README.

Establish: its actual supported consumer journeys and contract versions;
whether it coordinates, executes, tracks status, or duplicates another
component's responsibility; where its collaboration with Core succeeds or
fails under legitimate guarantees; whether it has reusable capabilities,
should be adapted, or can reasonably remain unchanged while higher-level
coordination is realised through guided actors.

Recover the prior apparent-interoperability findings. A demonstrated
inability to complete a journey does not automatically make Core's safety
refusal defective.

If useful, reference Kestra, Garrison, Muster and Studio using our existing
distinction between architectural reference, independent contractual
interoperability and officially supported integration. No new integration
commitment follows.

###### D. Use representative undertaking journeys as the yardstick

Reuse Crossroads' U1 and materially different probe definitions, extending
only where needed to expose an otherwise untested boundary. Cover: a
work-package-based software undertaking; an undertaking without work
packages, such as research; an unfamiliar definition with different state and
step semantics; cancellation, failed/refused progression, retry or recovery;
contribution completion versus integration, fulfilment versus acceptance, and
terminality without successful fulfilment.

Do not infer universal semantics from the software-development Mission Type
or make the success of one familiar journey evidence of generic
configurability.

##### 4. Coordinate with Crossroads, Keystone and the lifecycle implementation

The sequencing is already decided: 1. Charter lifecycle provision establishes
the actual provider capability and contract. 2. Core's receiving end is
investigated against that contract and evolved as warranted. 3.
Representative real undertakings qualify the composition. 4. Retention,
selective reconstruction or further design is decided from the resulting
evidence.

Read-only implementation archaeology may proceed immediately. Avoid
duplicating Crossroads findings, re-running speculative experiments, or
commissioning parallel executors. Relay relevant findings affecting the
provider's ongoing work promptly to the lifecycle implementation session
through the dispatcher. Do not interrupt or expand that Mission without
authorisation.

Crossroads did not run an actual Charter service; its evidence does not
qualify #8410. Keep that qualification limitation explicit. Live end-to-end
trials depend on compatible provider and pack artefacts, including the S1/S2
changes where relevant. Report unavailable dependencies honestly and defer
only the affected trials.

Ancestral Debt is a complementary historical investigation. Reuse its
evidence when ready; it is not a prerequisite for this research.

##### 5. Assess options proportionately

Against the same representative journeys and legitimate guarantees, identify:
what can remain unchanged; what can be made generic through a small, coherent
adaptation or removal of hard-coded semantics; what needs decoupling from
Events or governance-provider semantics; what warrants selective
reconstruction if adaptation cannot satisfy the intended capability; what may
be satisfied by independently available tools or guided actors rather than
building dedicated machinery.

Do not turn this into a comprehensive technology-selection exercise. No
speculative universal FSM, event taxonomy, orchestration platform,
compatibility layer or new service is commissioned.

Classify each material finding as a demonstrated defect, confirmed
limitation, design uncertainty, deliberate transition accommodation or
deferred capability. Distinguish the minimum needed for operational recovery
from later evolution. If a necessary event-related change affects the
existing release allocation, present the evidence for an explicit decision
rather than silently expanding the 4.0 gate.

##### 6. Working arrangements and deliverables

Orient through the current reference and existing repository guidance. Use
specialist research lenses and opposing readings where helpful, then
consolidate and verify decisive findings against the code, contracts and
actual traces.

Exercise standing implementer authorisation for routine research and
reporting. Escalate critical uncertainty, architecture decisions and actions
outside scope. Do not create another layer of governance, receipts or
enforcement for the investigation.

Produce a focused, evidence-linked research contribution for Wayfinder's
research section, cross-linked with Clockwork, Crossroads and Keystone:
actual module/contract dependency and responsibility map; representative
traces with exact composition and qualification limitations; the inventory of
surviving generic, transitional, duplicated and hard-coded semantics;
FSM–Events coupling and compatibility implications; separate Orchestrator
capability and interoperability findings; minimum coherent remediation
options, dependencies and recommended sequencing; questions that genuinely
need an Architect/Operator decision.

Consolidate with existing records rather than duplicating research and issue
trackers. Identify corrections to current architectural descriptions
separately from research interpretations. No product changes, implementation
commission, new release gate or supported integration is implied by findings.

The existing 4.0 Charter integration prerequisite remains in force. Events
service integration and automated provisioning remain outside current release
commitments unless the Operator explicitly revises them.

> Establish what the machinery actually does. Connect the missing capability.
> Make the surviving executor earn its place.

## The dispatcher's context, as given with the commission

The dispatcher added its own account of the state of the work on 22 December,
marked "verify at source; it may be stale". It is the dispatcher's, not the
Operator's. In summary: Core `main` at `fc3e5231` or later with eight fixes
the dispatcher calls P0 merged and Core pull request 8446 in review;
Charter's latest release `service-v0.1.0-rc.7`, "composition without levels
(S2)" in implementation ("S1" and "S2" are the dispatcher's names for two
Charter contract changes), and lifecycle provision in Charter pull request
845 as a draft; Open Packs at
`v0.3.0`; the Crossroads curation and the ruling of 22 December in Wayfinder;
Operation Ancestral Debt commissioned in parallel; four active sessions not
to be interrupted, findings for them to go through the dispatcher; the
Orchestrator repository to be attached read-only; publication by a draft pull
request through that lab's lander; released 4.0.0rc9 as the
instrument, in a governed Op. What the research session found at source is on
[the record's first page](./README.md).
