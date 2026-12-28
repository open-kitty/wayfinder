---
title: "Lifecycle outcomes and executable capabilities: the Architect's ruling of 22 December 2026"
description: "Optional author-defined terminal outcomes, no universal vocabulary; existing artefact kinds reused; Core's methodology-neutral primitives invoked only by the definition."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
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
> execution", dated 22 December 2026, was staged with the ruling. At the
> Operator's request it is kept here as a Markdown rendering, with its two
> illustrations redrawn in PlantUML
> ([below](#the-elaboration-rendered-from-the-original)), and not as the
> PDF. The original is cited by its staging commit and SHA-256.
>
> **Confirmed.** The Operator confirmed the ruling first-hand on
> 22 December 2026, in the Custodian Lab lander's session, in answer to that
> session's question, and asked for this pull request to be merged after
> Wayfinder pull request 136. The lander's session recorded the answer on
> the pull request ([comment](https://github.com/open-kitty/wayfinder/pull/137#issuecomment-7942276347)).
>
> **Standing.** The Architect's direction, given first-hand, relayed, and
> confirmed first-hand by the Operator.
> Under the [glossary](./glossary.md#authority-and-architectural-knowledge) it applies from the moment it is given. It accepts no decision record
> and approves no page. In its own words, it "answers ADR-0089 decision 12
> / Q3 in direction". Charter's
> [ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/203b78a47f273fd8202450c03e621db70af07ee4/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md)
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

## The elaboration, rendered from the original

A Markdown rendering of the three-page document "Definition-driven
lifecycle execution", dated 22 December 2026. It replaces the PDF at the
Operator's request, relayed by the dispatcher. The original was staged on
the branch `claude/adoring-davinci-90czab` at commit
[`4319eba`](https://github.com/open-kitty/wayfinder/blob/4319eba5d590cf890646f4fa3d39df3e03101176/handover/2026-12-22/definition-driven-lifecycle-execution-2026-12-22.pdf),
as `handover/2026-12-22/definition-driven-lifecycle-execution-2026-12-22.pdf`,
SHA-256 `321a3f986d9832eb7f2ca8849048210730356b172ee0b6e26708f217e9dc7241`.

**How it was rendered.** The text is the original's, with its emphasis.
One change: the original's informal designation "Captain-endorsed"
is rendered "endorsed by the Architect", by Wayfinder's
[rule of 14 December 2026](../changelog/2026-12-14-designations-and-drawbridge.md).
The two illustrations are redrawn as diagrams from what the original
shows. Their layout and colours are not kept, the outcome sits inside the
Publish state, not in a box beside it, and the start and end markers are PlantUML's
notation for the entry and terminal states: the arrow from Publish to the
end marker says that Publish is terminal and is not a further transition. Each page's eyebrow label, such as "01 /
RULING", is merged into its heading. The original's list of references was
a list of links; the links are restored here, pinned where they point into
a repository. Each page's running header,
"OPEN KITTY / ARCHITECTURAL RELAY", and its footer, "22 December 2026 |
Crossroads / Keystone" with the page number, are left out.

**Standing.** Elaboration of the ruling above, not the ruling. In its own
words: "Illustrations are not an accepted schema or an implementation
claim."

### Page 1. Ruling: definition-driven lifecycle execution

*Direction endorsed by the Architect for Charter lifecycle provision and the
subsequent Core interpretation work. Illustrations are not an accepted
schema or an implementation claim.*

#### The architectural decision

A lifecycle is an authored executable graph. Its formal representation
identifies entry and terminal states, transitions, guards, and, once
supported, declared actions. Terminal states may carry an **optional
author-defined outcome identifier**. No universal state or outcome
vocabulary is mandated absent a concrete consumer need.

![Illustrative lifecycle: Prepare (entry state) to Assess (intermediate) under guard G1, Assess to Publish (terminal, outcome publication-achieved) under guard G2, and a declared rework edge from Assess back to Prepare](./assets/lifecycle-outcomes-2026-12-22/illustrative-lifecycle.svg)

*Redrawn with PlantUML from the original's illustration, headed "Illustrative
lifecycle". Source: [`illustrative-lifecycle.puml`](https://github.com/open-kitty/wayfinder/blob/main/docs/context/assets/lifecycle-outcomes-2026-12-22/illustrative-lifecycle.puml);
the SVG is generated from it.*

**G1:** artefact exists. **G2:** assessment passes. State names and guards
are authored; this graph has no standard lane names.

- **Guards** evaluate transition admissibility; they do not themselves
  advance work.
- **Actions** perform explicitly declared behaviour when supported and
  authorised. Action points and emits remain outside the current #434
  Mission.
- **Outcomes** describe a terminal result. Terminality alone does not
  establish fulfilment, authorised acceptance, integration or realised
  benefit.

**Boundary:** retain existing structural checks, including explicit
initial state, valid transitions and terminal states. No universal
liveness requirement; no added release gate.

### Page 2. Authoring: reusable material and capabilities

*Use the existing Charter artefact kinds and guard/asset model rather than
introducing a new representation for each working method.*

#### Recover the existing building blocks

| Kind | |
|---|---|
| Mission Type | Operational arrangement and its applicable lifecycle. |
| Lifecycle | States and legitimate transitions. |
| Guard | Condition governing a transition. |
| Asset | Executable script or described invocation/capability reference. |
| Template | Reusable artefact structure; not implicitly executable. |
| Procedure | Guidance on how work may be performed. |
| Agent profile | Operational role and applicable guidance. |

#### Generic capabilities, not default governance

Core may expose a small set of reusable methodology-neutral primitives.
Candidate examples: artefact existence, schema conformance, command-result
assessment, state matching and output existence. The available capability
is **explicitly selected by the authored definition**; it is never silently
applied because a step is called "specify" or a type is called
"software-dev".

*Illustrative configuration, not contract syntax*, as the original labels
it:

```yaml
transitions:
  - from: drafting
    to: assessment
    guards:
      - ref: artifact.exists
        config: {path: deliverables/report.md}
      - ref: guard:validate-research-report
```

The first guard could be a generic Core primitive; the second could
resolve to an author-provided guard implemented by a pack asset. Exact
identifiers, parameter shape and invocation contract remain solution
design. An artefact existing is evidence of existence, not adequacy.

**Trust:** pack registration and adoption do not confer execution
authority. Existing asset identity, integrity, trusted provenance,
authorisation and execution-environment constraints still apply. Do not
execute arbitrary template content or ambient shell commands merely
because a pack names them.

### Page 3. Implementation relay: responsibilities and sequencing

*The provider supplies applicable definitions. The consumer executes them.
The ledger records what happened.*

![Responsibility chain: Open Packs and other authors, then Charter, then Core and operational coordination, then Events](./assets/lifecycle-outcomes-2026-12-22/responsibility-chain.svg)

*Redrawn with PlantUML from the original's figure. Source:
[`responsibility-chain.puml`](https://github.com/open-kitty/wayfinder/blob/main/docs/context/assets/lifecycle-outcomes-2026-12-22/responsibility-chain.puml); the SVG is
generated from it.*

#### Implementation and qualification

- **Charter #434:** record the outcome ruling and continue the existing
  provision scope. Coordinate effective reads with Keystone S2; include
  provision in the S1+S2 RC only if ready.
- **Core receiving side:** investigate after actual provision. Exercise
  unfamiliar graphs, branches, rework and guard refusal. Prefer recovering
  existing useful capabilities to building new compensating machinery.
- **Release qualification:** Core #8410 requires an actual released
  Charter composition and documented consumer journey. Crossroads
  standalone probes do not count as this evidence. No new gate.

**References**, as the original lists them:
[ADR-0089 - mission type / work-package lifecycle](https://github.com/open-kitty/spec-kitty-charter/blob/203b78a47f273fd8202450c03e621db70af07ee4/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md);
[ADR-0054 - guards and executable assets](https://github.com/open-kitty/spec-kitty-charter/blob/203b78a47f273fd8202450c03e621db70af07ee4/docs/adr/0054-guards-are-enforced-checks-implemented-by-executable-assets.md);
[Charter #434 - lifecycle provision](https://github.com/open-kitty/spec-kitty-charter/issues/434);
[Core #8379 - lifecycle execution](https://github.com/open-kitty/spec-kitty/issues/8379);
[Core #8410 - governed qualification](https://github.com/open-kitty/spec-kitty/issues/8410);
[Wayfinder #136 - Crossroads research](https://github.com/open-kitty/wayfinder/pull/136).

## What this record does not do

- It fixes no field name, identifier, parameter shape or invocation
  contract. The elaboration leaves them to solution design.
- It does not widen the Charter lifecycle provision work into actions or
  event emission, and it does not commission a redesign of Core.
- It adds no release prerequisite.
