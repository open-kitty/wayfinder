---
title: What the charter interview showed
description: Synthesis of the Wayfinder charter interview - composition patterns, independent utility and three traceability concerns - traced to existing knowledge, for review.
doc_status: draft
updated: 2026-12-05T00:00:00Z
type: Plan
kind: Explanation
tags: [charter, composition, independence, traceability, candidate]
related:
  - plans/charter-composition
  - context/charter-composition-follow-up-brief
  - context/architect-interview-2026-12-04-wayfinder-charter
---

# What the charter interview showed

*Plan.* Design-session material: [index](./README.md).

This page answers the Architect's
[follow-up assignment](../../context/charter-composition-follow-up-brief.md)
of 5 December 2026. A grounding-and-writing squad of three agents prepared it,
and one agent integrated it. Its evidence is the
[interview record](../../context/architect-interview-2026-12-04-wayfinder-charter.md)
(cited as A1 to A13), Wayfinder's architecture and accepted ADRs, and the
intended Charter model. Charter and pack citations are evidence of their design
at `spec-kitty-charter@5999af1` and `spec-kitty-open-packs@88c38e6`, not
Wayfinder architecture.

**It proposes no new principle, invariant or ADR.** All three squad members
reached that conclusion independently. Its findings either restate or clarify
existing direction, add evidence, or expose open questions. The proposed
documentation changes at the end are for review, and none has been applied to
an architecture page.

## 1. Practices and their realisation

> [!NOTE]
> **Revised on 5 December 2026.** The first reading of this section concluded
> that partial adoption needs a fork, and that the `refines` relation is
> dormant. On the Architect's clarification that Charter is "deliberately
> designed as a modular, composable and extensible model"
> ([clarification](../../context/architect-interview-2026-12-04-wayfinder-charter.md#architectural-clarification-on-the-composition-findings-2026-12-05)),
> the intended composition semantics were investigated. Both claims were wrong
> as stated. The first reading is kept as
> [research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/charter-interview-composition-first-reading.md),
> with its qualification. This section replaces it.

The question is whether Charter's model and resolution support the adaptation
the interview asked for, at a suitable granularity, while keeping provenance,
obligations and a coherent composition. Four layers are kept apart:

- **intended design:** the conceptual model and Charter's ADRs;
- **representable:** what the contracts and schemas can express;
- **built:** what the service does, where verified;
- **shipped granularity:** how the current packs cut their content.

A limitation in the shipped content is not a limitation of the model.

### Five ways to adapt an offering

Evidence: `spec-kitty-charter@5999af1` (composition and activation rules C18
to C27 and W26, resolution model, service code) and
`spec-kitty-open-packs@88c38e6`.

| Way | Intended and representable | Built | Remaining limits |
|---|---|---|---|
| **Fork:** maintain an upstream pack's contents independently | Not needed for local adaptation. Removing an upstream artifact or edge means editing the pack itself. A derived pack removing content is ruled but not built (C26). | - | A fork loses upstream upgrades; that is why the other four ways exist. |
| **Local override or extension** of an inherited artifact | The same id at a nearer level, or an `overrides` relationship, replaces one inherited artifact. This is allowed only when the target's integrity level is `open`; otherwise it is refused (C21) or reported as not applied (C27). `enhances` adds to an artifact without replacing it. A derived artifact can name its origin (`specializes_from`). | Yes. Provenance is reported: the winning and losing artifact with pack and level, `overriddenBy`, `satisfiedBy`. An override satisfies a requirement on its target (W26). | An override replaces the *whole* artifact; no construct addresses a single provision. The overriding copy gets no notice when the upstream artifact changes: Charter ADR-0066 concedes it "drifts from the base". The upstream *pack* is still consumed and upgraded. |
| **Adapt relationships** in the composed graph | An overriding artifact brings its own relationships. The overridden artifact's outgoing relationships are dropped (C19), and relationships pointing to it are re-pointed to the winner (C20). | Yes | A relationship can't be removed or retyped without overriding its source artifact. The cost is a local copy of that one artifact. |
| **Select some components, decline others** | Selection, deactivation and deny entries; requirements (`must_have`) and integrity levels bound what can be declined. | Yes. A deny holds against cascading selects, and nothing pulls a denied artifact back in at read time. | A decline records no reason. |
| **Substitute an existing local mechanism** | A project-layer artifact can override and satisfy an offered one. `supports` is a candidate, undecided relation. | Partly: within Charter only | Nothing names a realisation *outside* Charter, such as ADR-0003, as meeting a practice. |

The `refines` relation is live in the service. The activation cascade and the
action context both follow it. It narrows or sharpens a target without
replacing or satisfying it, so a refinement is delivered beside its target,
and the narrowing is expressed in prose. Charter's glossary entry calling it
"intended-but-dormant" describes the legacy Python source. The packs author 25
`refines` relationships.

### The interview's patterns, re-assessed

| # | Pattern | Interview | Verdict | What remains |
|---|---|---|---|---|
| P1 | Adopt a practice and its supporting mechanism | A10 | **Supported** | Shipped granularity: DIRECTIVE_047 only `suggests` the directive that carries the `audience:` field, and the styleguide calls the persona reference a `profile`. These are content matters for the packs. |
| P2 | Adopt a practice through an existing local mechanism | A6 | **Partly** | Inside Charter, a local override can satisfy the offered artifact. A6 declined that route for Wayfinder, which was Wayfinder's choice, not a model limit. Naming a realisation outside Charter has no construct (CQ-17). |
| P3 | Adopt selected elements of a paradigm | A9 | **Supported at artifact level** | Override the paradigm locally and re-author its `requires` relationships, or deny the tactical artifacts. The costs are a whole-artifact copy without a drift notice, and no recorded reason. Selecting single principles is a content and field matter. |
| P4 | Keep an existing practice; take no further guidance | A11 | **Supported** | Cannot be told apart from P5, because a decline records no reason (CQ-15). |
| P5 | Decline guidance for a concern that does not apply | A13 | **Supported** | Same as P4. |
| P6 | Adopt a practice for a limited scope | A5 | **Unresolved** | A directive's `scope` is prose; only languages and path patterns are structured. |
| P7 | Adopt with a proportionality refinement | A7, A8, A13 | **Supported, as representation** | Through `refines` (beside the target) or a local override (in place of it). Proportionality itself stays judgement, carried in prose. |
| P8 | Adopt most of an artifact; decline one provision | A12 | **Partly** | Routes: a local whole-artifact override (not a fork), or a `refines` note. Remaining gaps: no addressing of single provisions, and no drift notice on the copy. Shipped granularity: DIRECTIVE_044 and 045 bundle several provisions. Provisions also differ between versions: the test-deletion rule is only in the legacy copy of 045. |

These are observed candidate patterns, not a taxonomy.

### Seven distinctions against the model

The brief lists seven things to keep apart. They are layers of *what* is
adopted. The [seven semantic distinctions](./terms-and-boundaries.md#the-seven-distinctions)
are stages of *how*. The two sets cross without contradicting each other.

| Distinction | Carried by today | Collapses into |
|---|---|---|
| Desired practice | Nothing distinct. The nearest are paradigm principles and directive intent; "way of working" is only a candidate term. | Offered guidance: adopting a practice means selecting an artifact, or overriding one locally |
| Applicable obligation or preference | Requirement (preset with `must_have`) and integrity level. Directive `enforcement` is a field. Preference has no carrier. | "Required" has three meanings: the lever, the field and the human's obligation |
| Offered guidance | Offering artifacts | Supporting mechanism, when both sit in one shipped artifact (044, 045): a granularity matter |
| Supporting mechanism | Resources; `supports` is a candidate, undecided relation | Offered guidance |
| Existing local realisation | Project-layer artifacts, which can override and satisfy offered ones | A declined artifact, when the realisation is outside Charter |
| Adoption decision | Nothing distinct ([reconciliation](./reconciliation.md#active-charter-semantics); CG-4, CG-5) | Operational activation |
| Operational activation | The activation document's selections and exclusions | Adoption decision |

### Agreeing with a purpose without taking every prescription

The model supports this better than the first reading said. A project can
adopt a purpose and adapt the rest locally:
- decline separate artifacts;
- override one inherited artifact, with provenance kept and requirements
  satisfied;
- re-author that artifact's relationships;
- refine it beside the original.

What remains is narrower:
- **Granularity of addressing.** The unit of override is the artifact, not
  the provision. Whether that suffices depends largely on how finely the packs
  cut their content, which is a matter for the packs.
- **Drift visibility.** An overriding copy is not told when its upstream
  artifact changes.
- **Reasons.** No selection, decline or override records why.
- **Outside realisations.** Nothing can point to a practice met outside
  Charter.

## 2. Independent utility and selective adoption

### The principle is a clarification, not a new one

"Adoption of one ecosystem capability should not unnecessarily require adoption
of another" is not stated in general terms anywhere. Each instance already is:

| Instance | Where it is stated |
|---|---|
| Components evolve independently | README "Independent evolution": "independently buildable, operable, and evolvable within their defined responsibilities and contracts" ([principles](../../context/principles.md)) |
| Wayfinder is useful without Charter | [Strategic direction](../strategic-direction.md): "Wayfinder and Charter are independent" |
| Charter is usable on its own | [Roadmap](../roadmap.md): usable "with no other Spec Kitty component" |
| Charter is consumable without Core, its CLI or a harness | A3 direction |
| Wayfinder is usable without agentic tooling | A13 direction |
| Intended contracts take precedence over incidental implementation | [ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md) Part B |

The general form extends "Independent evolution" from building and running
to **adopting**. "Unnecessarily" plays the part of the existing qualifier
"within their defined responsibilities and contracts". The A3 and A13
directions live only in the source record so far, and no architecture or plan
page carries them.

### Four kinds of relationship

| Kind | Test | Ecosystem examples |
|---|---|---|
| **Genuine capability dependency** | The capability cannot meet its purpose without the other | Charter needs pack content. A pack's `depends_on` names the packs it references, "and on nothing else". Wayfinder validates with the Doc Kitty toolkit. |
| **Incidental implementation coupling** | Comes from the current build or the current placement of a responsibility | The service's "defaults assume Core's launcher". Charter ADR-0020's "Core owns the interview" leaves a standalone consumer no way to be interviewed. The legacy CLI is pinned to an older pack revision. |
| **Distribution arrangement** | A packaging or deployment choice | `built-in` as a distribution pack that holds no artifacts; stacks shipped as presets; the service bound to loopback; hosting as "a possible deployment arrangement" (A3) |
| **Prescribed working method** | A rule about how people work, arriving with a tool or a pack | DIRECTIVE_053 (declined, A13). The legacy CLI installing global agent skills, one of which says to open an Op (trial, O-1). `dispatch` writing records into a repository not set up for them (trial, F-12). |

*Interpretation:* the harms in the evidence come from kinds arriving together.
In the trial, a distribution carried a working method, and a legacy coupling
looked like a dependency. Telling the kinds apart extends ADR-0004 B3's
caution against classifying an incompatibility as a defect in either party.

**Independence does not forbid dependency.** Existing wording already holds
the balance:
- "A design dependency is not a phase gate" (strategic direction).
- "Ecosystem integration is an explicit near-term objective".
- A13 allows "Spec Kitty, other coordination tools, or ordinary manual
  collaboration".

The test is whether a dependency is **necessary for the purpose**, not whether
one exists.

### Implications

| Area | Already covered | Unresolved |
|---|---|---|
| Independent Charter consumption | Roadmap; [Charter page](../../architecture/domain/charter-domain.md); A3 | Who offers the interview to a standalone consumer (CQ-19); accessible consumption "Not started" |
| Open Packs composition | `depends_on` is a reference closure | Whether activating a pack puts more of its dependencies in force than it references (CQ-21) |
| Harness-independent collaboration | A13; Harness Adaptation is its own responsibility | Whether harness-native skills belong to a capability's distribution (CQ-20) |
| Knowledge accessibility | Strategic direction; A3's repository-local guidance | Whether forks of the Wayfinder repository can reach its validation toolkit |
| Incremental adoption | QA-12 Adoptability | Nothing says that adopting one capability leaves another's activation, installs and records alone (CAS-15) |
| Humans without agentic tooling | A13; "Any client, agent or human" (2026-12-01 interview, answer 3) | Charter reads need a token and a call per item; no human-friendly read path yet (CAS-14) |

## 3. Three traceability concerns

| Concern | Question it answers | Natural steward, as currently allocated |
|---|---|---|
| **Operational traceability** | How was the work performed, coordinated and completed? | **Events**, in the product ("the authoritative event history", [logical architecture](../../architecture/logical-architecture.md); INV-03). For Wayfinder's contributors, whatever mechanism they chose (A13). |
| **Knowledge provenance** | Where did this knowledge come from, and why is it credible? | **Wayfinder**, for architectural knowledge: commit-pinned citations, verbatim source records, research limits. **Charter**, for governance content: each item of guidance names its pack, level and reason. |
| **Decision traceability** | What was decided, by whom, and why? | **Wayfinder**, for architectural decisions (ADR-0001's recorded act, and ADRs). **Charter adoption decisions: no steward.** Charter ADR-0020 left per-entry provenance out, and Charter's open questions rows 9 and 10 leave the activation ledger and governance citations undecided. |

What follows:
- **Stewardship.**
  - Wayfinder keeps pull requests, commits, source records, ADRs and research
    evidence. It links to operational records rather than holding them (A13).
    A link gives provenance only while its target can be retrieved, as the
    Architect said of fingerprints ([direction](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
    section 3).
  - Operational evidence is incorporated deliberately when it serves a
    purpose. The [configuration evidence page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/wayfinder-charter-proposal-trial-configuration/README.md)
    is a worked example: an explicit decision, a stated purpose, a place
    outside operational paths, checksums, a provenance table and a status
    banner. It is an example, not a procedure.
- **Three records that must not substitute for each other:** the adoption
  decision (CG-4), the activation that carries it out (CG-5), and the
  governance citation on later work.
  - Wayfinder already records its own adoption without Charter. Under A4, the
    ADR-0001 approval of the ways-of-working page is the adoption record.
  - A later Charter activation would realise that adoption, not replace it.
- **Recording is not authority.** "Recording a decision does not confer
  authority to make it" (A6) extends INV-13 from distribution to recording. An
  activation, an Op record or an agent-written `verified` field is not the act.
- **Where the register conflates the concerns:** QA-07 Observability bundles
  all three in one sentence, and its only invariant is INV-04 (CQ-24).
  "Provenance" and "traceability" are not defined in the glossary or the
  domain language.

## Classification against the brief

| Insight | Class |
|---|---|
| Adoption is not activation | Restates existing direction (CG-4, CG-5; reconciliation) |
| Wayfinder keeps provenance and decision history; Ops are not required | Restates A11, A13, ADR-0001 and the research rules |
| A practice is not the artifact that offers it | Clarifies "Preserve guarantees, not mechanisms" |
| Adoption should not unnecessarily require adoption | Clarifies "Independent evolution" |
| The four kinds of relationship | Clarifies; extends ADR-0004's incidental-versus-intended distinction to adoption |
| Recording, activation or an Op record confers no authority | Clarifies INV-13 and ADR-0001 §3 |
| Provisions differ between versions (P8) | Supporting evidence for CQ-8 |
| The trial's activation-as-adoption, Ops-as-records, global installs | Supporting evidence |
| Local overrides keep provenance and satisfy requirements; `refines` is live; relationships adapt with their source | Restates Charter's intended composition semantics (answers CQ-14 in part) |
| Bundled directives; a paradigm requiring tactical guidance; the persona field naming | Content granularity of the shipped packs (CQ-16, CQ-18) |
| Drift notice on overriding copies; reasons for declines; scope by kind of page; realisations outside Charter | Unresolved questions (CQ-14 residual, CQ-15, CQ-17; P6) |
| The interview's placement; skills in distributions; what `depends_on` puts in force | Unresolved questions (CQ-19 to CQ-22) |
| No steward for Charter adoption decisions; QA-07 bundling | Unresolved questions (CQ-23 to CQ-26) |
| A new principle, invariant or ADR | **None warranted** |

## Candidate acceptance scenarios and open questions

Seven candidate acceptance scenarios, CAS-11 to CAS-17, are added to
[candidate guarantees](./candidate-guarantees.md#scenarios-from-the-charter-interview).
Thirteen open questions, CQ-14 to CQ-26, are added to
[questions and approaches](./questions-and-approaches.md#questions-from-the-charter-interview).
They are kept on those pages and not repeated here.

## Proposed documentation changes, for review

None is applied. Each names the page that is the authoritative home.

| # | Target | Proposed change | Why there | Needs |
|---|---|---|---|---|
| D1 | [Principles](../../context/principles.md), "Independent evolution" | One sentence extending it to adoption, with the allowance for necessary dependency, citing A3 and A13 | The principles summary; the README is the Architect's (CQ-22) | The Architect |
| D2 | [Charter page](../../architecture/domain/charter-domain.md), "What usable on its own means" | The three points of the A3 direction on accessibility | Charter's architecture page, which lacks them | Review |
| D3 | [Charter integration dependencies](../charter-integration-dependencies.md) §1 | Classify the existing rows with the four kinds of relationship | It already accounts for independent use | Review |
| D4 | [Quality attributes](../../architecture/quality-attributes.md), QA-12 | Cite A3 and A13 as evidence | The register entry for adoptability | Review |
| D5 | [Quality attributes](../../architecture/quality-attributes.md), QA-07 | A note recording CQ-24; no rewording | The register entry | Any rewording: the Architect |
| D6 | [Distinctions](../../handbook/distinctions.md), "What the Architect has since clarified" | The three traceability concerns, quoting A13, and "recording is not authority", quoting A6 | Holds the Architect's confirmed distinctions | Review |
| D7 | [Charter page](../../architecture/domain/charter-domain.md), "Live governance and historical provenance" | Map the direction's four elements onto the three concerns; add CQ-23 to "What is still open" | The direction's elements live there | Review |
| D8 | [Research index](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md) | One paragraph on deliberately incorporated operational evidence, linking the worked example | It says what research holds and on what terms | Review |
| D9 | [Open decisions](../open-decisions.md) | CQ-19 and CQ-20 as notes under D-11 and the Charter / Harness Adaptation line, not as new D-numbers | The list of record for what is undecided | Review |
| D10 | The [ways-of-working page](../../operations/ways-of-working.md) under `docs/operations/` (A4; drafted on 2026-12-05 for review) | Name each practice's local realisation, so the page can serve as the reference case for evaluating Charter (A4); proportionate traceability; link versus incorporate | Home of Wayfinder's own practice | The Architect, by the ADR-0001 act |

Not proposed:
- `logical-architecture.md` should not change until CQ-23 is decided, to
  avoid allocating a responsibility before the decision.
- `domain-language.md` should gain "provenance" and "traceability" only if
  CQ-24 splits them.
