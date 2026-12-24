---
okf_version: "0.2"
title: "Operation Front Door II: the commission, as relayed"
description: "The Operator's three dispatches for Front Door II, the transcribed direction diagram and the Root Dispatcher's practicalities, as relayed to the research session on 24 December 2026."
doc_status: draft
updated: 2026-12-24T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, front-door-ii, charter, pack-composer, kitty-studio]
related:
  - research/operation-front-door-ii-2026-12
  - research/operation-front-door-ii-2026-12/debrief
audience:
  - profile: architect
    guidance_text: The commission as it reached the research session, so that you can check the relay against what was given. The direction diagram is the Operator's, relayed; it is not recorded here as ratified.
  - profile: kitty-maintainer
    guidance_text: What the research was asked to do and not to do. It authorises no implementation and adds no release prerequisite.
---

# Operation Front Door II: the commission, as relayed

The Root Dispatcher (`session_019C2Tk4FVcpEaNNTZmcgAVV`) created the research
session (`session_019C2Tk6aF2vDUzu5zmtnW8m`) on 24 December 2026. The
Dispatcher said the Operator had issued the commission as three dispatches,
and quoted them verbatim; they are reproduced below unchanged. The Dispatcher
asked that they be read as one commission, with the broader wording taken
where they overlap and the Operator asked where they seem to conflict. No
conflict was found that needed asking. This is a relayed record. The
Operator's own words were not seen by this session.

## The Dispatcher's framing, as relayed

- **Unit:** a research Op in Wayfinder (`spec-kitty dispatch` on a topic
  branch), whose deliverables are a debrief and a draft Wayfinder pull
  request.
- **Ownership and coordination:** Cloud Kitty owns it. The Navigator (K4)
  coordinates the architecture. The session reports to the Dispatcher.
- **Practicalities, in short:**
  - Consult Wayfinder before designing: Rosetta R5, the Front Door and Open
    Reach records (draft pull request #97), the Keystone records and Common
    Ground. Do not infer intended architecture from incumbent code.
  - Use the published Charter rc.10 once it is out. Until then, rc.9's
    contracts and a locally built service from the rc.10 release pull
    request #874 may support exploratory work, labelled pre-release.
  - Any proof of concept is bounded and disposable: no production
    implementation, no new backend, no live user data, no mandatory MCP
    deployment. Mocked Events projections are design aids, not evidence of
    integration.
  - A research squad has distinct lenses, one of them opposed, and its
    findings are checked first-hand.
  - The work runs in parallel. It must not delay Charter rc.10, Core adoption
    or Operation Departure, and must not ask those sessions for work.
  - Evidence tags: observed incumbent capability, demonstrated API
    consumption, experimental feasibility, architectural proposal, unresolved
    dependency. Technology choices are proposals.
  - Never mark a page `active` or an ADR Accepted.
  - Merging goes through the Wayfinder lander, with the Operator's
    confirmation.
  - Decisions, permissions and guidance from the Operator are asked for with
    the AskUserQuestion tool.

## The direction diagram, as transcribed by the Dispatcher

> **The architectural direction.** Future Kitty Studio, an optional composition host, contains:
> - **Pack Composer** (Charter administration) and **Mission Status** (operational observability);
> - beneath both, a **shared atomic component library** (tokens, atoms, molecules, organisms);
> - beneath that, **Charter feature state** and **Mission feature state**, each a reactive service adapter.
>
> Those adapters sit on the **Charter API** (definitions and governance) and the **Events API** (ledger and status projections).
>
> "The important distinction is that frontend events express **user intentions and changes in view state**, whereas the Events ledger records operational facts."

## (A) Operation Front Door II

> Commission: Operator
> Owner: Cloud Kitty
> Architectural coordination: Navigator
> Nature: Research and feasibility assessment
>
> 1. Objective
>
> Establish how human users and agent harnesses can conveniently administer the successor Charter ecosystem.
>
> Investigate the feasibility of reviving Pack Composer as a consumer of Charter's public API, alongside native agent skills and a potential operational MCP adapter.
>
> The objective is accessible governance administration, not constructing another governance system.
>
> 2. Recover existing intellectual capital
>
> Consult:
>
> - "Pack Composer" (https://github.com/open-kitty/pack-composer)
> - "Charter" (https://github.com/open-kitty/spec-kitty-charter) and its OpenAPI contract
> - "Open Packs" (https://github.com/open-kitty/open-packs)
> - "Operation Rosetta, R5" (https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r5-ecosystem-boundaries.md)
> - "Ocelle Studio" (https://github.com/Ocelle-HQ/studio), where relevant to presentation reuse
> - Existing Front Door research, skills, toolguides and documentation surfaces
>
> Distinguish reusable presentation and authoring capabilities from obsolete assumptions about doctrine, pack structure, Core commands, validation and persistence.
>
> Do not presume the existing UI or backend must be retained in its entirety.
>
> 3. Human consumer journey
>
> Assess how a human operator could:
>
> 1. Connect to their Charter instance.
> 2. Discover and register Open Packs or custom packs.
> 3. Browse registered packs, their contents and dependencies.
> 4. Understand registration failures and composition conflicts.
> 5. Establish or modify an activation.
> 6. Inspect effective governance, selections and provenance.
>
> Distinguish administration of registered packs from authoring and versioning pack source material.
>
> Determine which operations are already supported by Charter, which remain unavailable, and where meaningful UI adaptation is required.
>
> Compare selective reuse of Pack Composer's frontend with a small fresh presentation implementation if adaptation proves disproportionately expensive.
>
> Charter remains authoritative for registration, composition, resolution and authorisation. Do not retain PocketBase as a competing pack registry.
>
> Assess deployment, browser connectivity and existing scoped authentication without introducing unnecessary infrastructure or broadly exposing the service.
>
> 4. Agent consumer journey
>
> Assess how an unfamiliar agent session could discover Charter and perform comparable administration activities without relying on undocumented knowledge or repeated operator guidance.
>
> Consider:
>
> - An independently discoverable bootstrap skill.
> - Native administrative skills and toolguides using the generated client or REST API.
> - An operational Charter MCP adapter.
> - Complementary combinations of these approaches.
>
> Distinguish Doc Kitty's documentation MCP from an operational Charter interface.
>
> Recover existing guidance before proposing additional material. Ensure the bootstrap instructions are discoverable before Charter has been configured.
>
> An MCP adapter must consume existing Charter capabilities. Do not reproduce governance resolution, authorisation or validation within it, nor assume every REST endpoint warrants a separate MCP tool.
>
> 5. Evidence and deliverables
>
> Where practical, exercise a small representative consumer interaction against a disposable Charter instance using the intended released composition.
>
> Return a concise Markdown debrief and a draft Wayfinder PR covering:
>
> - Current Pack Composer capabilities and obsolete dependencies.
> - Reusable components and architectural boundaries.
> - Actual Charter API coverage.
> - Human and agent interaction journeys.
> - Feasibility, effort and trade-offs.
> - Recommended minimal useful implementation.
> - Outstanding architectural questions.
>
> Distinguish observed behaviour, source inspection, proposed design and unverified assumptions.
>
> 6. Boundaries
>
> Research only, with bounded disposable experiments where useful.
>
> No production implementation, new backend, mandatory MCP deployment, live user-data modification or release commitment is authorised.
>
> Coordinate with the Root Dispatcher. Do not delay Charter rc.10, Core adoption or Operation Departure.
>
> The results will inform our subsequent rc.11 scope decisions.

## (B) Operation Front Door II — Towards Kitty Studio

> Date: 24 December 2026
> Commissioned by: Operator
> Responsible environment: Cloud Kitty
> Architectural coordination: K4::Navigator
> Type: Architectural research and feasibility assessment
>
> 1. Objective
>
> Investigate how Open Kitty can provide practical human and agent interfaces to its independently developed capabilities, beginning with Charter.
>
> Assess the feasibility of reviving Pack Composer as a usable Charter frontend, whilst establishing architectural foundations that permit subsequent composition into a broader Kitty Studio.
>
> The objective is to make the ecosystem accessible and useful, not to commission another comprehensive application platform.
>
> 2. Research sources
>
> Consult the existing implementations and architectural records:
>
> - "Pack Composer" (https://github.com/open-kitty/pack-composer)
> - "Charter" (https://github.com/open-kitty/spec-kitty-charter)
> - "Open Packs" (https://github.com/open-kitty/open-packs)
> - "Events" (https://github.com/open-kitty/spec-kitty-events)
> - "Ocelle Studio" (https://github.com/Ocelle-HQ/studio), as a comparative architectural reference
> - "Wayfinder" (https://github.com/open-kitty/wayfinder), including Operation Rosetta's ecosystem boundary findings
>
> Establish the current implementation state rather than relying exclusively on historical design documentation.
>
> 3. Human-facing Charter administration
>
> Assess how Pack Composer could consume Charter's published API to support actual user journeys:
>
> - Connect to a Charter backend.
> - Register Open Packs and custom packs.
> - Browse registered packs, versions, artefacts and dependencies.
> - Inspect governance definitions, agent profiles, skills, undertaking types and lifecycles.
> - Understand registration failures and composition conflicts.
> - Establish and manage activations.
> - Inspect effective definitions and their provenance.
> - Author or modify pack source material where supported.
>
> Distinguish source authoring from registered and activated content.
>
> Identify which incumbent UI components are reusable, which require adaptation and which should be retired.
>
> Compare selective rehabilitation against a small fresh implementation where the latter may be more economical.
>
> Do not reproduce Charter's registry, validation, resolution or governance authority in the frontend or another backend.
>
> 4. Agent-facing Charter administration
>
> Investigate complementary mechanisms through which agents can perform the same administrative activities.
>
> Evaluate:
>
> - Independently discoverable bootstrap and administration skills.
> - Toolguides describing operation of Charter through its client or API.
> - An optional operational MCP adapter.
> - Reuse of existing client libraries and published contracts.
> - Connection discovery, authentication, authority and refusal handling.
>
> An agent must be capable of discovering how to configure Charter before Charter has been configured.
>
> Distinguish operational MCP capabilities from documentation retrieval.
>
> Establish actual consumer value before recommending another service or mandatory integration mechanism.
>
> 5. Atomic Design and reusable frontend components
>
> Frontend component architecture should follow Atomic Design.
>
> Assess an arrangement comprising:
>
> - Shared design tokens, typography, colours and spacing.
> - Atoms and visual primitives.
> - Molecules composed from reusable primitives.
> - Organisms and composite interface elements.
> - Domain-oriented feature modules.
> - Templates, pages and application shells.
>
> Investigate the suitability of Pack Composer's existing component structure and the portability of useful components.
>
> Presentation components should, where appropriate, receive data and communicate user intentions without directly owning service interactions or governance decisions.
>
> Consider accessibility, theming, documentation, component preview facilities and independent testing in proportion to demonstrated needs.
>
> 6. Reactive frontend architecture
>
> Investigate an event-driven or reactive frontend architecture.
>
> Pack Composer already declares RxJS as a dependency. Assess RxJS, Angular signals and other suitable state-management mechanisms against actual feature requirements.
>
> Consider:
>
> - User intentions and commands.
> - Asynchronous service interactions.
> - Reactive state propagation.
> - Feature-local state ownership.
> - Derived view state.
> - Data invalidation and refresh.
> - Communication between independently composed modules.
> - Error, loading and unavailable-service states.
>
> Distinguish frontend interaction events from authoritative operational events recorded in the Events ledger.
>
> Do not presume the necessity of a universal frontend event bus, centralised state store or custom orchestration framework.
>
> 7. Federated frontend modules and Kitty Studio
>
> Investigate how independently useful domain features could subsequently be assembled into a coherent Kitty Studio.
>
> Potential future modules include:
>
> - Pack Composer and Charter administration.
> - Agent profile and governance exploration.
> - Undertaking and lifecycle visualisation.
> - Mission Status and operational observability.
> - Mission history and evidence inspection.
>
> Compare appropriate composition mechanisms:
>
> - Shared frontend libraries and packages.
> - Independently composable feature modules.
> - Web Components and framework-independent interfaces.
> - Runtime module federation, where independently deployed modules demonstrate a requirement for it.
>
> Assess component ownership, dependency boundaries, authentication, host integration and cross-module communication.
>
> Recommend the simplest arrangement that preserves meaningful reuse and independent evolution.
>
> Kitty Studio is a prospective composition of useful instruments, not a prerequisite for developing those instruments.
>
> 8. Events and Mission Status
>
> Investigate the feasibility of subsequently consuming the published Events Mission Status API and operational projections once the backend is integrated.
>
> Preserve the established responsibilities:
>
> - Charter: definition and governance provision.
> - Core: undertaking execution.
> - Events: operational facts, history and status projections.
> - Frontend: presentation and communication of user intentions.
>
> The frontend must not reconstruct Core's execution state machine, independently adjudicate lifecycle transitions or assume that every undertaking uses work packages and the incumbent lane vocabulary.
>
> Consider how unfamiliar, externally authored lifecycles could be visualised.
>
> 9. Evidence and experimentation
>
> Where practical, conduct a bounded proof of concept demonstrating an actual Charter consumer journey.
>
> Consider whether a small second feature can establish the plausibility of component reuse and frontend composition.
>
> Clearly distinguish:
>
> - Observed incumbent capabilities.
> - Demonstrated API consumption.
> - Experimental feasibility.
> - Architectural proposals.
> - Unresolved integration dependencies.
>
> Mocked Events projections may support frontend design experiments but do not constitute evidence of Events integration.
>
> No production implementation or modification of live user data is authorised.
>
> 10. Deliverables
>
> Produce:
>
> 1. A Markdown research debrief containing findings, evidence, limitations and recommendations.
> 2. A proposed frontend architecture, including component boundaries, service interfaces, reactive state ownership and composition mechanisms.
> 3. An assessment of Pack Composer rehabilitation versus selective reconstruction.
> 4. Recommendations for agent-facing skills, toolguides and MCP capabilities.
> 5. A proposed sequence of coherent, independently useful implementation slices.
> 6. A Wayfinder PR updating the relevant ecosystem architecture, responsibility boundaries, diagrams and open questions.
>
> Record confirmed architectural direction as such. Present unresolved technology choices and implementation recommendations as proposals, not accepted decisions.
>
> 11. Operational constraints
>
> - This undertaking may proceed in parallel with Departure.
> - RC11 is a potential delivery horizon, not a commitment.
> - No additional RC10 release prerequisites are introduced.
> - No Events integration or complete Kitty Studio implementation is commissioned.
> - No competing governance authority or replacement backend is authorised.
> - Challenge inherited machinery before accommodating it.
> - Reuse existing capabilities where they provide genuine value.
>
> Build useful instruments. Compose them into a cockpit. Fly the bloody ship.

## (C) Front Door II — Composable frontend architecture

> Extend the existing Pack Composer feasibility investigation with the following architectural considerations.
>
> 1. Atomic Design
>
> Frontend components should follow the Atomic Design approach.
>
> Assess the existing component hierarchy and identify opportunities for reuse across:
>
> - Shared design tokens and visual primitives.
> - Atoms, molecules and organisms.
> - Domain-specific feature components.
> - Templates, pages and application shells.
>
> Distinguish reusable presentation components from components containing domain-specific behaviour or service dependencies.
>
> 2. Reactive state management
>
> Investigate an event-driven or reactive frontend architecture, evaluating RxJS, Angular signals and other suitable alternatives.
>
> Pack Composer already declares RxJS as a dependency.
>
> Consider:
>
> - User intentions and asynchronous service responses.
> - Reactive state propagation.
> - Feature-local state ownership.
> - Cache invalidation and refresh.
> - Communication between independently composed features.
> - Separation of presentation, application behaviour and service access.
>
> Do not presume that a global event bus or centralised state store is necessary.
>
> 3. Federated frontend modules
>
> Assess how independently useful frontend modules could initially serve individual Open Kitty components and subsequently be composed into a unified Kitty Studio.
>
> Potential modules include:
>
> - Charter administration and Pack Composer.
> - Mission Status and operational observability.
> - Undertaking and lifecycle visualisation.
> - Agent and governance administration.
>
> Investigate the feasibility of ordinary package composition, Web Components and runtime federation where appropriate. Recommend the simplest arrangement that preserves component autonomy and practical reuse.
>
> 4. Future Events integration
>
> Kitty Studio should eventually be capable of consuming the Mission Status projections supplied by the Events backend.
>
> Preserve the architectural boundaries:
>
> - Charter provides definitions and governance.
> - Core executes undertakings.
> - Events records operational facts and provides status projections.
> - Frontend modules present information and relay user intentions.
>
> The frontend must not reconstruct the execution state machine or embed assumptions about particular Mission Types or work-package lanes.
>
> 5. Expected findings
>
> Supplement the existing research debrief with:
>
> - An assessment of reusable incumbent components.
> - Recommended component and feature boundaries.
> - A comparison of suitable reactive state management approaches.
> - A proposed frontend composition architecture.
> - Migration effort, constraints and trade-offs.
> - Opportunities for a bounded proof of concept.
>
> Distinguish demonstrated capability from architectural feasibility.
>
> This extends the existing research undertaking. It does not commission Kitty Studio, Events integration, a comprehensive frontend framework or an additional release prerequisite.
