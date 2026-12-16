---
title: Operation Native Kitty commission
description: "The Architect's commission of 2026-12-16: research on harness capability evolution, refining harness adaptation in the intended architecture, and remediating the site's section navigation."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Context
kind: Reference
tags: [direction, source-record, commission, harness, native-kitty]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-16-native-kitty
  - research/operation-native-kitty-2026-12
  - research/operation-native-kitty-2026-12/commission
  - architecture/logical-architecture
---

# Operation Native Kitty commission

> [!NOTE]
> **Source record.** A commission the Architect gave on 16 December 2026
> to [the dispatching session], which relayed it to the agent session
> that carried out the undertaking (Wayfinder pull request 60). That
> session did not receive it from the Architect, and first kept it with
> the research as relayed. The same day the Architect ruled that it may
> be recorded as a source record; the ruling reached the agent session
> that prepared this page in the dispatching session's brief, with the
> [disposition](./architect-disposition-2026-12-16-native-kitty.md). The
> text is unchanged from its title line, which is a heading here. The
> commission's header also named a session, a model and an effort level
> for the work; they are left out, because they concern how the work was
> run and not what was asked. What the dispatching session added to the
> commission is not part of it and is kept with the
> [research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/commission.md).
> This page ratifies nothing and is not edited to track later decisions.

## Operation Native Kitty

Repository: "open-kitty/wayfinder"
Goal: Reviewable pull request against "main"
Supporting repositories: Spec Kitty, Charter, Open Packs, Doc Kitty

**1. Research — Harness capability evolution**

Investigate the Architect's hypothesis that Spec Kitty's native harness adaptation capabilities have atrophied in recent months whilst its internal governance, coordination and enforcement machinery has expanded.

Compare representative historical and current implementations and consumer journeys.

Investigate:

- Native skills, commands, instructions, profiles and tool configuration.
- Harness-specific adaptation and provisioning.
- Support for different agent harnesses.
- Independent utility outside the Mission lifecycle.
- Coupling to internal governance and coordination machinery.
- Capabilities lost, neglected, deliberately retired, relocated or improved.

Seek counterexamples. Do not equate implementation volume with capability.

Use the Bike Shed and Unencumbered Kitty findings as supporting evidence, respecting their stated limitations.

Keep the investigation proportionate to the architectural decisions it informs.

**2. Refine the intended architecture**

Recover and elaborate the existing harness adaptation responsibility within Wayfinder's domain and logical architecture.

Distinguish:

- Authored intellectual material.
- Authored operational skills.
- Governance establishment and contextual resolution.
- Harness-specific translation and materialisation.
- Native capability provisioning and installation.
- Agent interaction and execution.
- Operational coordination and progression.

Harness adaptation should provide independent utility without requiring a Mission, Core's historical governance machinery or compulsory CLI mediation.

Direct consultation of Charter and harness-native delivery are complementary possibilities.

Preserve authoritative meaning, provenance and applicable normative distinctions when projecting governance into native harness representations. Do not silently discard unsupported information.

Do not prematurely prescribe a new service, universal intermediate representation or component allocation.

Update the existing domain descriptions, logical responsibilities, collaboration contracts and relevant diagrams. Reconcile affected strategic direction and roadmap material with the direct-consumption research and subsequent architectural decisions.

Prefer refinement of existing material over additional architectural documents.

**3. Docsite navigation remediation**

Correct the section navigation behaviour of the Wayfinder documentation site.

A section's overview should be displayed when the section itself is selected. It should not appear as a redundant, separately listed child page.

Expected behaviour:

- Selecting a section opens its overview.
- Nested pages remain individually navigable.
- Expansion and collapse remain intuitive.
- Overview content remains accessible through direct links.
- Existing cross-references continue to resolve.
- Behaviour is consistent across nested sections.

Inspect the Doc Kitty navigation mechanism before choosing a solution.

If the defect belongs to Doc Kitty rather than Wayfinder's configuration, address it at the appropriate ownership boundary. Coordinate a separate upstream contribution if necessary; avoid a Wayfinder-specific workaround for a generic publishing defect.

Verify the rendered site and actual navigation behaviour.

**4. Completion**

Deliver a reviewable Wayfinder PR containing:

- Historical research findings, with sources and limitations.
- Reconciled architectural descriptions and diagrams.
- Documentation navigation remediation, or an appropriately coordinated upstream fix.
- Relevant verification evidence.
- Outstanding architectural questions requiring the Architect's judgement.

Distinguish established direction, observed evidence, interpretation and proposed decisions.

Do not modify Core's production implementation as part of this undertaking.

No automatic merge or publication authority.

Recover the purpose. Preserve the useful capabilities. Question the machinery.
