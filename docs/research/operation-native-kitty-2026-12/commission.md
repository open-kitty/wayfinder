---
okf_version: "0.2"
title: "Operation Native Kitty: the commission as given"
description: "The commission of 16 December 2026, verbatim, with the working rules and the quoted direction the dispatching session attached to it."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, harness, native-kitty]
related:
  - research/operation-native-kitty-2026-12
---

# Operation Native Kitty: the commission as given

Given on 16 December 2026 by a dispatching session, which relayed it as a
commission the Architect had given to it directly. The squad did not receive
it from the Architect; the attribution is the dispatcher's. The commission
text below is verbatim.

## Commission

> **Operation Native Kitty**
>
> Repository: "open-kitty/wayfinder"
> Goal: Reviewable pull request against "main"
> Supporting repositories: Spec Kitty, Charter, Open Packs, Doc Kitty
>
> **1. Research — Harness capability evolution**
>
> Investigate the Architect's hypothesis that Spec Kitty's native harness adaptation capabilities have atrophied in recent months whilst its internal governance, coordination and enforcement machinery has expanded.
>
> Compare representative historical and current implementations and consumer journeys.
>
> Investigate:
>
> - Native skills, commands, instructions, profiles and tool configuration.
> - Harness-specific adaptation and provisioning.
> - Support for different agent harnesses.
> - Independent utility outside the Mission lifecycle.
> - Coupling to internal governance and coordination machinery.
> - Capabilities lost, neglected, deliberately retired, relocated or improved.
>
> Seek counterexamples. Do not equate implementation volume with capability.
>
> Use the Bike Shed and Unencumbered Kitty findings as supporting evidence, respecting their stated limitations.
>
> Keep the investigation proportionate to the architectural decisions it informs.
>
> **2. Refine the intended architecture**
>
> Recover and elaborate the existing harness adaptation responsibility within Wayfinder's domain and logical architecture.
>
> Distinguish:
>
> - Authored intellectual material.
> - Authored operational skills.
> - Governance establishment and contextual resolution.
> - Harness-specific translation and materialisation.
> - Native capability provisioning and installation.
> - Agent interaction and execution.
> - Operational coordination and progression.
>
> Harness adaptation should provide independent utility without requiring a Mission, Core's historical governance machinery or compulsory CLI mediation.
>
> Direct consultation of Charter and harness-native delivery are complementary possibilities.
>
> Preserve authoritative meaning, provenance and applicable normative distinctions when projecting governance into native harness representations. Do not silently discard unsupported information.
>
> Do not prematurely prescribe a new service, universal intermediate representation or component allocation.
>
> Update the existing domain descriptions, logical responsibilities, collaboration contracts and relevant diagrams. Reconcile affected strategic direction and roadmap material with the direct-consumption research and subsequent architectural decisions.
>
> Prefer refinement of existing material over additional architectural documents.
>
> **3. Docsite navigation remediation**
>
> Correct the section navigation behaviour of the Wayfinder documentation site.
>
> A section's overview should be displayed when the section itself is selected. It should not appear as a redundant, separately listed child page.
>
> Expected behaviour:
>
> - Selecting a section opens its overview.
> - Nested pages remain individually navigable.
> - Expansion and collapse remain intuitive.
> - Overview content remains accessible through direct links.
> - Existing cross-references continue to resolve.
> - Behaviour is consistent across nested sections.
>
> Inspect the Doc Kitty navigation mechanism before choosing a solution.
>
> If the defect belongs to Doc Kitty rather than Wayfinder's configuration, address it at the appropriate ownership boundary. Coordinate a separate upstream contribution if necessary; avoid a Wayfinder-specific workaround for a generic publishing defect.
>
> Verify the rendered site and actual navigation behaviour.
>
> **4. Completion**
>
> Deliver a reviewable Wayfinder PR containing:
>
> - Historical research findings, with sources and limitations.
> - Reconciled architectural descriptions and diagrams.
> - Documentation navigation remediation, or an appropriately coordinated upstream fix.
> - Relevant verification evidence.
> - Outstanding architectural questions requiring the Architect's judgement.
>
> Distinguish established direction, observed evidence, interpretation and proposed decisions.
>
> Do not modify Core's production implementation as part of this undertaking.
>
> No automatic merge or publication authority.
>
> Recover the purpose. Preserve the useful capabilities. Question the machinery.

The header of the commission also named a session, a model and an effort
level for the work. They are left out: they concern how the work was run,
not what was asked.

## What the dispatching session added

In the dispatcher's words where quoted, otherwise summarised.

- The repositories moved from the `spec-kitty` organisation to `open-kitty`.
- Work on one branch and open one pull request to `main`; never merge and
  never push to `main`. "The operator authorised this PR through the
  commission."
- "Do not modify Core's production implementation. Historical inspection of
  Core (git log, old tags such as 2.x/3.x, past releases) is the research."
- For the site: inspect Doc Kitty's navigation mechanism first. "If the
  defect is Doc Kitty's, make a separate draft PR in open-kitty/doc-kitty at
  that ownership boundary and reference it from the wayfinder PR. No
  Wayfinder-specific workaround for a generic defect." Verify the rendered
  site in a browser.
- "Escalate consequential ambiguity to the dispatcher rather than inventing
  obligations."

## Direction quoted by the dispatcher

The dispatcher quoted three sentences from "the Architect's 2026-12-16 Open
Door direction". No source record of that direction is in this repository,
so they are held here as relayed and are not followed to a record:

- "Authored profile material and structured relationships should be
  semantically congruent".
- "Roles may inform consultation and contextual resolution".
- "Contextual declarations do not independently establish, revoke or relax
  obligations".

The dispatcher also said that Operation Open Door's change in the Charter
repository (pull request 780, resolution independent of a Mission) was
being reconciled, and to "read it as in progress, not settled". It was not
read for this work.
