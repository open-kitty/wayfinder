---
okf_version: "0.2"
title: "Operation Open Reach: the commission as relayed"
description: "The Operator's dispatch of 19 December 2026 on ecosystem capability access, as relayed verbatim by the Root Dispatcher, with the Dispatcher's working rules."
doc_status: draft
updated: 2026-12-19T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, open-reach, mcp, distribution]
related:
  - research/operation-open-reach-2026-12
---

# Operation Open Reach: the commission as relayed

The Operator commissioned this undertaking on 19 December 2026. The Cloud
Kitty Root Dispatcher relayed the dispatch to the research session that
prepared this record, with its own working rules before it. **The research
session did not receive the dispatch from the Operator directly.** The
dispatch is reproduced below as relayed. The Dispatcher's rules are
summarised after it; they are not part of the dispatch.

Under the [glossary](../../context/glossary.md#responsibility-and-authority),
the Operator's position confers no architectural authority by itself. This
page ratifies nothing and is not edited to track later decisions.

## The dispatch, as relayed

> Operation Open Reach — Ecosystem capability access
>
> Commissioned by: Operator
> Assigned to: Cloud Kitty or Custodian Lab, according to available capacity
> Nature: Architectural research and consumer-journey investigation
>
> 1. Objective
> Investigate how the Open Kitty ecosystem can make its capabilities and intellectual material readily accessible to human operators, productivity agents and external consumers. Pay particular attention to MCP interfaces, native agent plugins, hosted services and convenient ecosystem installation. The objective is to improve accessibility and adoption while preserving the independent utility and responsibility boundaries of the participating systems. No implementation is commissioned at this stage.
>
> 2. Research arrangements
> Establish an appropriately bounded research undertaking using the released Spec Kitty operational instrument and applicable governance. Deploy a research squad drawing upon existing specialist profiles and the adversarial squad procedure. Include the following perspectives:
> - Agent and human consumer experience.
> - Architectural responsibility and capability allocation.
> - MCP and native agent integration.
> - Deployment, distribution, security and operational considerations.
> - An opposed perspective challenging the necessity of additional interfaces, services and infrastructure.
>
> Commission by reference to the relevant existing guidance. Consult Wayfinder, particularly the recent decisions concerning Native Kitty, Open Door, Front Door, Event Horizon, product composition, independent utility and the Agentic Learning Scaffold.
>
> 3. Capability accessibility
> Investigate which capabilities and knowledge bases would benefit from MCP access. Consider at least:
>
> | | |
> |---|---|
> | Wayfinder | Architectural knowledge, decisions, rationale, terminology and research |
> | Charter | Contextual governance consultation, established Charters, profiles, procedures and guidance |
> | Open Packs | Discovery and retrieval of reusable intellectual material and available offerings |
> | Core | Undertaking execution and operational interaction |
> | Events | Operational history, state and observations |
> | Doc Kitty | Documentation discovery, retrieval and authoring |
>
> This table identifies candidates, not requirements for six MCP servers.
>
> For each candidate, establish: who would consume it, and for what purpose; which interactions would benefit from MCP; whether existing REST, CLI, native skill or documentation interfaces are sufficient; whether an existing MCP implementation could provide the capability; whether a dedicated MCP adapter is justified; which capabilities are read-only and which involve consequential actions.
>
> Investigate the suitability of Doc Kitty's existing MCP implementation for exposing Wayfinder and other documentation sources before proposing additional machinery. Charter's potential MCP interface should be assessed as an adapter to its existing domain capabilities, not as another governance implementation.
>
> 4. Deployment alternatives
> Open Kitty has an existing DNS name and access to a hosted environment. Consider: local MCP processes installed alongside agent tooling; remotely hosted MCP endpoints; shared organisation-level services; project-specific and self-hosted deployments; hybrid arrangements combining public knowledge services with private or local operational capabilities.
>
> Investigate the actual hosting environment and available deployment capabilities where accessible. Identify missing information without assuming infrastructure access or authorisation.
>
> Assess the implications for: independent deployment and availability; public versus private knowledge and operational data; authentication, authorisation and trust; tenant and project isolation where applicable; service discovery and configuration; operational cost and maintenance; versioning and compatibility; offline and partially provisioned environments.
>
> Do not assume that hosted infrastructure should become compulsory for using the ecosystem.
>
> 5. Product composition and native distribution
> Investigate how the spec-kitty repository, in its product composition role, could provide a convenient integrated consumer journey. Consider: harness-native plugins and extensions; MCP server configuration and discovery; distribution of native skills and operational guidance; standalone component installations; integrated installation scripts or manifests; a one-line installation journey published through the organisation website.
>
> Assess existing plugin distribution mechanisms across relevant agent harnesses. Distinguish harness adaptation from domain implementation. Plugins should consume existing capabilities rather than duplicate their logic. The organisation website should be considered the unified discovery and adoption entry point. Do not presume that a universal plugin manager, central provisioning service or dedicated aggregator runtime is required.
>
> 6. Expected architectural contribution
> Prepare a Wayfinder research contribution containing:
> 1. Consumer journeys and demonstrated accessibility needs.
> 2. A capability-to-interface assessment, including recommendations against unnecessary interfaces.
> 3. Existing implementations and assets that could be reused.
> 4. Local, hosted and hybrid deployment alternatives.
> 5. Native plugin and ecosystem distribution alternatives.
> 6. Relevant security and trust boundaries.
> 7. Recommended initial realisation and evolutionary path.
> 8. Consequential decisions requiring the Architect's judgement.
>
> Include diagrams where they clarify capability relationships and deployment alternatives. Distinguish demonstrated findings, architectural recommendations, candidate realisations and unresolved questions. Conduct an architectural, adversarial and editorial review before presenting the contribution.
>
> 7. Constraints
> - Preserve independent component utility.
> - Avoid duplicating domain responsibilities.
> - Prefer reuse and composition over new implementation.
> - No compulsory hosted dependency.
> - No infrastructure changes, deployment or publication without authorisation.
> - Do not interrupt Saving Grace or expand the minimum viable 4.0.0 scope by implication.
>
> Return a research contribution suitable for architectural discussion and subsequent decision-making. The objective is to make the ecosystem easier to adopt, not to make its architecture larger.

## The Dispatcher's working rules, summarised

Not part of the dispatch.

- **Unit of work.** A research Op in Wayfinder, run with the released
  Spec Kitty RC9 by `spec-kitty dispatch` on a topic branch, with the Op
  record kept with the work.
- **Method.** Start at the Wayfinder hub and the ways of working. Consult
  the named decisions before forming views. Deploy the squad by
  `procedure:adversarial-squad-deployment` and verify its findings
  first-hand. Read the other repositories read-only. Investigate the
  hosting environment only as far as it can be reached.
- **Authority.** No implementation, infrastructure change, deployment or
  publication. Never mark a page `active` or an ADR Accepted. Pushing the
  research branch and opening a draft Wayfinder pull request is
  commissioned. Saving Grace and the 4.0.0 scope are not touched.
- **Report.** Separate what was demonstrated from what is recommended, the
  candidate realisations and the open questions. Name the decisions the
  Architect must take, and say what remains unverified.
