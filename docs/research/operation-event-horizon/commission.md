---
okf_version: "0.2"
title: "Operation Event Horizon: the commission as given"
description: "The research commission of 17 December 2026 on transition authority, as relayed by the dispatching session."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, events, core, charter, open-packs, event-horizon]
related:
  - research/operation-event-horizon
---

# Operation Event Horizon: the commission as given

Given on 17 December 2026 to a new research session by a dispatching
session, which relayed it as a commission from a navigator "on the
Captain's authority". The research session did not receive it from the
Architect directly, and does not know from a public record who holds the
two designations; the attribution is the dispatcher's. The text is
verbatim apart from designations, replaced by neutral phrases in square
brackets as on earlier records, and session identifiers, which are left
out. This page ratifies nothing.

## The commission

> **COMMISSION — Operation Event Horizon**
>
> From: [the navigator], on [the commissioning authority]'s authority. Relayed by the [dispatching session], 17 December 2026.
> Session: a new, independent research session. Primary repository: open-kitty/wayfinder.
> Deliverable: a reviewable DRAFT research PR in open-kitty/wayfinder.
>
> **0. Setup**
>
> - Attach these repositories with add_repo (read access is enough; push only to wayfinder): open-kitty/spec-kitty, open-kitty/spec-kitty-charter, open-kitty/spec-kitty-events, open-kitty/open-packs.
> - Work on a research topic branch in wayfinder, never main, and open the PR as a draft through the REST API.
> - Do not use the Spec Kitty CLI to coordinate this investigation. You may exercise it as a subject of the investigation. For that, install the released CLI rather than an editable copy: `python3 -m venv /opt/sk && /opt/sk/bin/pip install --pre --index-url https://open-kitty.github.io/spec-kitty/simple/ --extra-index-url https://pypi.org/simple/ spec-kitty-cli==4.0.0rc9`
> - Read wayfinder's AGENTS.md, README.md and CONTRIBUTING.md, and the research conventions under docs/research/. Consult: the 29 November configurable FSM agreement; the operational coordination model; ADR-0004 to ADR-0007; the Saving Grace decisions and recent research records.
> - Commits carry no model names; use Co-Authored-By: Claude <noreply@anthropic.com>.
>
> **1. Objective**
>
> Investigate whether the current allocation of transition authority across the Open Kitty ecosystem obstructs the intended architecture, configurable Mission Type FSMs, and whether it constitutes a mechanism that keeps producing architectural liabilities.
> Challenge the hypothesis. Seek counterexamples and contradictory evidence. Do not undertake research merely to substantiate it.
>
> **2. Architectural intent** ([the commissioning authority]'s intended responsibility split; logical responsibilities, not a deployment topology)
>
> - Intellectual material (Open Packs): authoring reusable Mission Types and FSM definitions.
> - Charter: establishing and supplying the applicable governance, guidance and Mission Type definitions.
> - Operational coordination: interpreting executable Mission definitions, determining whether a transition is legitimate, and coordinating execution.
> - Operational execution: performing the requested actions.
> - Harness adaptation: expressing guidance and capabilities natively for the performing agent.
> - Events: recording, conveying and exposing what occurred.
> - Organisational accountability: establishing decision rights and delegated authority.
>
> Mission phases and Work Package lifecycles are intended to be configurable FSMs, defined as part of a Mission Type. The current software-development lifecycle is one configuration, not a universal domain invariant. Events may legitimately protect the integrity of its records and contracts. That does not confer authority to define the permissible progression of an arbitrary Mission.
>
> **3. Hypothesis** ([the commissioning authority]'s anticipated failure scenario)
>
> 1. A pack author defines a new Mission Type with its own FSM.
> 2. The pack is registered with Charter.
> 3. Core obtains the definition and operates in accordance with it.
> 4. An agent receives guidance consistent with the definition.
> 5. The agent requests a legitimate transition.
> 6. Core submits the occurrence through the Events client.
> 7. Events refuses or misinterprets it, because it embodies a different lifecycle model (the "incumbent transition rules").
> 8. The agent attempts to compensate: extra validation, forced transitions, compatibility mechanisms, duplicated definitions, or modifications to correct code. That feeds back as new liabilities into Core, the Events client and the Events service.
>
> Claim: competing semantic authorities create conditions under which architectural liabilities are continuously manufactured.
>
> **4. Investigation**
>
> A. Responsibility archaeology. Establish where each of the following is actually realised, in Python and Java:
>
> - FSM definition and configuration, and which definitions packs can supply today;
> - Mission-level versus Work Package lifecycle interpretation;
> - transition validation, and which components validate independently;
> - actor authorisation and overrides;
> - execution of transition-associated actions;
> - event admissibility;
> - event reduction and state reconstruction;
> - concurrency and historical continuity.
>
> Find the transition assumptions encoded in schemas, generated clients, validators, reducers and tests. Trace actual consumer paths: an interface declaration is not evidence of a realised boundary. Establish whether a new Mission Type requires changes in components that should be independent of it.
>
> B. Experimental consumer journey. Use isolated scratch repositories and environments: (1) author a valid pack with a novel Mission Type and its own FSM; (2) register it with Charter; (3) establish governance and obtain the definition; (4) have Core load and interpret it; (5) deliver the instructions to an agent; (6) have the agent perform a small, meaningful undertaking; (7) request a transition that is legitimate under the custom FSM but differs from the incumbent workflow; (8) observe the full path through the CLI, the Events client, the service and the resulting state.
> Controls: a conventional Mission Type as the positive control, and a transition that is illegal under the custom FSM as the negative control.
> Establish the FIRST actual point of failure; it may be in Charter, Core, a contract, a generated client, Events or elsewhere. If the journey fails before reaching Events, establish why. Do not conceal earlier restrictions by silently changing the experiment. Bounded experimental modifications in local scratch checkouts are allowed, but mark clearly which capabilities are demonstrated existing ones, which are experimentally introduced, and which unreleased Saving Grace capabilities you relied on. Do not build an elaborate compatibility implementation to reach the anticipated failure.
>
> C. Agent behaviour. If contradictory feedback occurs, observe how a capable agent (for example a sub-agent briefed only with the native Mission guidance) responds. Does it: identify the responsibility conflict, or challenge the application's behaviour; retry or force the transition; modify the Mission definition; repair correct code or the event/state representation; introduce compatibility machinery; alter verification expectations?
> Do NOT prime it toward the anticipated failure modes. Preserve the actual interaction and the resulting changes, and distinguish what you observed from hypothetical consequences. Secondary question: do competing semantic authorities induce capable agents to manufacture compensatory complexity?
>
> D. Architectural consequences and integrity. Investigate how the intended split could preserve legitimate guarantees for: event integrity and provenance; historical Mission definitions and revisions; replay and state reconstruction; concurrent transition requests; terminal states and delayed events; authorised overrides and actor authorisation; recording a rejected request without representing it as successful progression; generic event consumption by independent systems.
> Do not assume that removing Events' domain-specific validator means abandoning operational integrity, and do not presume that a new service, shared library or universal validation component is needed. Assess alternatives for revising Events and its consumers without divergent interpretations of the same FSM.
>
> **5. Deliverables** (a draft PR in wayfinder, following its research conventions under docs/research/)
>
> 1. Executive findings.
> 2. Reproducible experiments with source revisions (repo@commit).
> 3. Actual call chains and responsibility mappings.
> 4. Evidence supporting and contradicting the hypothesis.
> 5. The first demonstrated point of incompatibility.
> 6. Observed agent behaviour.
> 7. Editable diagrams of the existing and intended arrangements, as text (for example Mermaid or PlantUML). [The commissioning authority] sketched the hypothesis loop: Pack, Charter, Core FSM interpreter, then on one branch native guidance, the agent and a legitimate transition request; on the other, the Events client, the Events service, the incumbent rules, a rejection, contradictory feedback, agent remediation, workarounds, and new liabilities in Core, the client and the service.
> 8. Proposed refinements to Wayfinder's domain descriptions and collaboration contracts.
> 9. Evolutionary alternatives, trade-offs, remaining uncertainties and decisions for [the commissioning authority].
>
> Mark every architectural proposal as Candidate unless it is already ratified.
>
> **6. Constraints**
>
> - Research and local experimentation only. No production implementation changes; no changes to the other repositories, contracts, releases or tags; no merges.
> - Do not interrupt Saving Grace, Clean Sweep or the ongoing release work.
> - Do not interfere with the Cloud Kitty Landers.
> - Do not interfere with the Custodian Lab's pragmatic remediation of spec-kitty-events #331 (13.0.0, interim; not a ratification of Events' authority).
> - Do not implement the successor architecture.
> - Do not preserve incumbent implementation details merely because existing tests assert them.
>
> Stopping condition: enough evidence to assess the hypothesis and inform an architectural decision, with limitations explicitly identified.
>
> **7. Reporting**
>
> Report consequential contradictions immediately, and a concise debrief (findings, PR link, open decisions) on completion. Send both to the Dispatcher […]. Do not poll or schedule recurring work.
>
> [The navigator]'s note: we are investigating why the system might refuse to do the right thing, not commissioning another mechanism to convince it that doing the right thing is permissible.

## How the session departed from the setup

- **The CLI was not installed by the session.** The session's attempt to
  run the install command was refused by its own permission controls. The
  environment already held `spec-kitty-cli` 4.0.0rc9 as a `uv` tool,
  installed from the same index and not editable (its receipt names
  `spec-kitty-cli==4.0.0rc9` and the index above). That installation was
  used.
- **Charter was not built or run.** Building the Charter service from
  source was likewise refused by the session's permission controls, and
  the session did not work around the refusal. Step 2 of the journey
  (registration) was therefore not executed. What stands in for it is
  stated in the [experiments](./experiments.md#what-was-not-run).
