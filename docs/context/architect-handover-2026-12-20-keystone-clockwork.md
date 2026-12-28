---
title: "Operation Keystone × Clockwork: the Operator's dispositions and design handover"
description: "The Operator and K4::Navigator's handover of 2026-12-20: dispositions D1 to D9 on Keystone's open decisions, Clockwork evidence and candidate research, verbatim."
doc_status: active
updated: 2026-12-20T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, disposition, keystone, clockwork, charter, core, execution]
authors:
  - The Operator
  - K4::Navigator
related:
  - context/founding-sources
  - context/architect-rulings-2026-12-20-outstanding-decisions
  - context/architect-answers-2026-12-20-clockwork
  - adr/0007-core-executes-work-and-consumes-established-governance
  - plans/open-decisions
---

# Operation Keystone × Clockwork: the Operator's dispositions and design handover

> [!NOTE]
> **Source record.** "Operation Keystone × Clockwork — Architectural
> dispositions and design handover", dated 20 December 2026, "From:
> Operator and K4::Navigator". The Custodian Lab dispatcher
> (`session_01E5wJU8baCXrqRPo7NdkXTY`) staged the file verbatim on the
> branch `claude/adoring-davinci-90czab` of this repository, commit
> `7cfc076`, as
> `handover/keystone-clockwork-handover-2026-12-20.md`, and relayed its
> standing and the commission to record it. The session that made this
> record read it from that commit, not first-hand from the Operator. The
> text below is that file, byte for byte, inside a fenced block so that
> its own headings and diagrams stay as written. It hashes to SHA-256
> `6704215ecdd06f7ae5b9b5c1d1310dca20a10aaabd387ed1629f1580a461d3ad`
> (UTF-8, the text between the fences with one trailing newline), which
> matches the hash the dispatcher gave.
>
> **Standing**, in the handover's own words: "Direct Operator-agreed
> architectural direction (D1–D9), with illustrative realisations and
> separately identified research interpretations. Repository-level
> reconciliation and acceptance under Wayfinder ADR-0001 remain pending.
> No new production implementation or release gate is commissioned by
> this handover." It accepts no decision record and changes no page of
> the reference. Under the
> [glossary](./glossary.md#responsibility-and-authority), the Operator's
> position confers no architectural authority by itself. Not confirmed in
> a public record. This page is not edited to track later decisions.
>
> **What it bears on in Wayfinder.**
>
> - D1 to D9 answer Keystone's open decisions of the same number. D10 to
>   D13 stay open.
> - D8 bears on the
>   [future undertaking for definition-driven transition execution](../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution),
>   whose label it gives as "its R-1".
> - D9 bears on ADR-0007's release condition 4.
> - Section 6 commissions the reconciliation, which is not made here.
>
> Its Mermaid diagrams appear as source. The handover says they
> "illustrate semantics; none is a prescribed schema, endpoint
> implementation, state machine configuration or deployment topology".

<!-- handover: begin -->
````markdown
# Operation Keystone × Clockwork — Architectural dispositions and design handover

**Date:** 20 December 2026  
**From:** Operator and K4::Navigator  
**To:** Cloud Kitty Root Dispatcher, Wayfinder, Keystone, Clockwork and Custodian Lab  
**Standing:** Direct Operator-agreed architectural direction (D1–D9), with illustrative realisations and separately identified research interpretations. Repository-level reconciliation and acceptance under Wayfinder ADR-0001 remain pending. No new production implementation or release gate is commissioned by this handover.

## 1. Executive direction

The goal is an independently useful ecosystem of capabilities, not the distribution of an incumbent monolith into cooperating services.

Charter offers, establishes and supplies applicable governance and reusable executable undertaking definitions. Open Packs authors reusable material. Core interprets and executes supplied definitions, rather than inventing their semantics. Events records operational facts and preserves record consistency without deciding transition legality. Presentation and higher-level coordination consume relevant capabilities without becoming additional authorities. Product composition makes supported component combinations available and demonstrates their interoperability.

**Core is to become a non-preconfigured, definition-driven finite state machine executor.** It should not be a software-development state machine disguised as a generic engine. The current implementation is evidence, not the blueprint. After Saving Grace, assess whether the surviving machinery is suitable for reuse, adaptation, replacement or retirement. Do not select any of these in advance.

The Operator's direction remains just-enough upfront design. Discover missing capabilities through actual integration seams and representative user journeys. Avoid unnecessary coupling and do not spend months theorising before building. Keep the 4.0.0 qualification boundary intact: a supported released Charter component and governed Core journey, with proportionate ungoverned controls. A qualified pinned release candidate is acceptable. Subsequent Events integration and definition-driven execution remediation can follow after 4.0.0.

## 2. Source and authority

The decisions concern the numbered questions in [Keystone §9 — Open decisions](https://github.com/open-kitty/spec-kitty-charter/blob/64f2002da1a1241fd57e33034a7aacec197c4e90/docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md#9-open-decisions).

They consolidate the direct Operator/K4 discussions of 20 December, including the earlier D1–D4 relay and subsequent D5–D9 agreements. They supplement, not silently rewrite, the following records:

- [Wayfinder ADR-0007 — Core executes work and consumes established governance](https://github.com/open-kitty/wayfinder/blob/main/docs/adr/0007-core-executes-work-and-consumes-established-governance.md).
- [Clockwork implementation archaeology](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/implementation-archaeology.md) and [execution traces](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/execution-traces.md), reported landed in Wayfinder #110, main `9ae3b5d`.
- Operation Event Horizon, including B+C allocation and Wayfinder ADR-0008; consult current standing rather than infer acceptance from a merge.
- G-11 establishment/interview deliberations (Wayfinder #93), including the decision that the interview is an instrument rather than a domain concept.
- K5 → K4 SISMAIL, “The methodology that survived the demolition”, 20 December; the supplied Clockwork debriefs and requirement-kinds specification template. See §5 for research interpretations rather than ratified requirements.

The supplied diagrams below are editable Mermaid sources. They illustrate semantics; none is a prescribed schema, endpoint implementation, state machine configuration or deployment topology.

## 3. Agreed dispositions

### D1 — Contract authority

Wayfinder describes intended domain semantics and collaboration contracts. Charter owns and publishes its authoritative technical contract for each release. Core and other consumers adopt supported contracts via appropriate instruments, including generated clients. Where the published contract fails to represent intended semantics, correct Charter, not Core's duplicated representations.

A release contract is authoritative for interaction with that release, not an immutable architectural commitment. No parallel canonical schema or universal contract-management repository. A qualified released Charter RC may satisfy the present Core release journey.

### D2 — Activation and context

Charter needs awareness of context, not ownership or modelling of it. An activation identifies an established governance arrangement. Different projects can hold distinct activation IDs while drawing on the same offerings.

Consultation supplies the activation ID and relevant local work context: for example documentation, testing or coding; Java, Python or Angular; role, task and circumstances. These are illustrative dimensions, not a universal schema. Consultation does not implicitly modify the activation. Selection, establishment, activation and applicability are conceptual distinctions, not required separate commands or persistence stages. No organisational hierarchy is needed now.

Availability does not imply adoption. Publication, registration, authorised selection or adoption, contextual consultation and historical evidence are distinct. A later organisational domain might support authority propagation, but is not a prerequisite.

```mermaid
flowchart LR
    P["Available offerings"] --> A["Activation A"]
    P --> B["Activation B"]
    X["Project A: local work context"] -->|"Consult A"| C["Charter"]
    Y["Project B: local work context"] -->|"Consult B"| C
    A --> C
    B --> C
    C -->|"Applicable guidance for A"| X
    C -->|"Applicable guidance for B"| Y
```

Illustration: the consumer provides context; Charter supplies applicable material. The diagram does not dictate persistence or project identity modelling.

### D3 — A pack is a pack

Built-in, organisation and personal pack designations are historical artefacts of CLI-bundled distribution. They may be descriptive labels, but must not intrinsically determine authority, ownership, access, registration, mutability, precedence or governance resolution.

Origin/provenance, ownership, explicit authority, mutability and provisioning lifecycle are separate concerns. An authorised install, replacement or retirement of a read-only offering is distinct from ordinary consumer editing. Register conforming published offerings through normal supported Charter capabilities; do not require reclassification or direct storage manipulation.

Retain genuine read-only guarantees, not historical classification-dependent machinery. Reconcile Charter ADR-0065 D3, [#773](https://github.com/open-kitty/spec-kitty-charter/issues/773) and [#818](https://github.com/open-kitty/spec-kitty-charter/pull/818). No general permissions framework, provisioning service or extra storage-guard layer is implied.

### D4 — Resource-oriented addressing

Each independently retrievable aggregate root/resource has an unambiguous canonical address within its scope and a defined representation. Prefer resource-specific endpoints; expose finer-grained artefacts via containing resources or pack identity, enabling iterative deepening. Distinct authored and effective/resolved representations may have distinct addresses when meaningful.

The Operator favours `/meta` as an optional path convention for retrieving metadata separately. It is not mandated for every kind, and there is no blanket `/raw` requirement.

Examples only:

- `/packs/{id}`
- `/packs/{id}/meta`
- `/packs/{id}/procedures/{slug}`
- `/activations/{id}`
- `/activations/{id}/mission-types/{slug}`

The published API contract describes the operations and representations. Hypermedia supports discovery/navigation, generated clients provide convenient invocation, and direct HTTP consumers remain legitimate. Neither hypermedia traversal nor a generated client is compulsory, and neither is a competing contract.

Investigate the common cause of all twelve route collisions reported by Keystone and the duplicate consultation reads, rather than patching each or imposing artificial taxonomy restrictions or universal DTOs. Reconcile [Charter #796](https://github.com/open-kitty/spec-kitty-charter/issues/796), ADR-0007/0021/0074 and K4/K7 within the Charter research register.

### D5 — Relationship identity and cardinality

Relationship identity follows semantic meaning, not occupancy of a graph-edge slot. Multiple meaningful relationships between the same artefacts, including reciprocal relationships, are legitimate. Retire the universal one-relationship-per-unordered-pair restriction; do not replace it with a universal one-per-direction restriction.

Distinguish substantively different propositions from genuine duplicates. Cardinality, symmetry and acyclicity constraints require justification specific to relationship semantics, within or across packs. A traversal algorithm's need to avoid cycling is not in itself a domain invariant.

**Operator qualification:** if implementation experience shows that the chosen representation makes graph walking extremely difficult, alternative modelling or storage approaches may be proposed. There is no conceptual prohibition on multiples.

```mermaid
flowchart TD
    A["Practice A: test-first development"]
    B["Practice B: evolutionary development"]
    A -->|"supports: rapid feedback"| B
    A -->|"tension: exploratory conditions"| B
    B -->|"suggests: useful verification practice"| A
```

Illustrative propositions, not ratified relationship kinds or a required physical multigraph. Strict prerequisites and inheritance may warrant cycle restrictions; suggestions and support need not. Charter owns interpretation and acceptance; Open Packs authors material. Reconcile ADR-0027, [#808](https://github.com/open-kitty/spec-kitty-charter/issues/808), K9. Investigate deletion of obsolete constraints before adding validation.

### D6 — Statement-level normative force

Distinguish:

- The author's normative intent (obligation, recommendation, default or discretionary guidance).
- Authority established by adoption and contextual applicability.
- Communicative purpose (instruction, rationale, background or example).

Examples are not weak requirements. An author labelling an instruction REQUIRED does not establish its authority over a consumer.

Do not introduce the universal five-value statement-authority taxonomy proposed in [Charter #516](https://github.com/open-kitty/spec-kitty-charter/issues/516) (INVARIANT / REQUIRED / DEFAULT / EXAMPLE / BACKGROUND) at present. Existing artefact kinds, applicability, relationships, established governance and explicit normative language provide meaningful expressive capacity. Charter establishes and supplies governance, not microscopic prompt classification, compilation, ranking or enforcement. Reconsider the issue; revisit structured statement semantics when a concrete consumer journey establishes a need. This is not a prohibition on structured governance.

The Saving Grace ATDD waiver illustrates why meaningful established authority and applicability matter more than unconditional labels or performative adherence.

### D7 — Provider discovery and unavailable governance

Connection/discovery and credentials belong to consumer configuration. Charter owns activation identity, its service interface and semantics of established governance. Product composition/First Contact may provide convenient connection conventions without imposing them on independent consumers.

A pointer locates a provider/activation; it does not intrinsically authorise a governance exemption. Core owns operational failure handling, not authority to grant exemptions.

| Condition | Current agreed handling |
|---|---|
| No provider established | Ordinary ungoverned operation. |
| Established provider responds | Consume applicable governance. |
| Established provider unavailable | Report explicitly; never treat it as absence. |
| Operation requires unavailable input | Refuse that operation under current integration semantics. |
| Unrelated operation or recovery | Remain usable. |

A recorded executable definition may permit progression without a fresh Charter call if no applicable obligation requires one. Missing policy and explicit refusal are equivalent for operations genuinely requiring unavailable input. Defer richer authorised continuation policy until a concrete need establishes it. No universal pointer schema, blanket gate, shadow resolver or fallback governance engine.

Reconcile [Wayfinder #83](https://github.com/open-kitty/wayfinder/issues/83), ADR-0007 D-3/D-3a and Keystone K13.

### D8 — Definition-driven undertaking execution

**Direct Operator clarification:** Core should be a non-preconfigured FSM loop defined by the supplied configuration from Charter. Clockwork shows that this is not the incumbent implementation. Avoid coupling between systems and ensure that current Core does not accidentally take over the successor design. Assess salvageability after Saving Grace.

Authored undertaking definitions and Charter's published contract carry executable steps, progression arrangements, applicable lifecycle semantics (states, transitions, terminal outcomes), guards, actions and fulfilment conditions.

| Concern | Supplied definition | Operational executor |
|---|---|---|
| Steps | Which steps exist and what they represent | Execute or facilitate them |
| Progression | Permitted sequences and dependencies | Determine available next moves |
| Lifecycle | States, transitions and terminal outcomes | Maintain operational state |
| Guards | Conditions applicable to transitions | Evaluate conditions or obtain their results |
| Actions | What a step or transition entails | Invoke available execution capabilities |
| Completion | Declared fulfilment conditions | Determine whether fulfilled |

Core interprets and executes the definition; it must not infer undertaking semantics from hard-coded Mission Type, step or state identifiers. Distinguish declared conditions/actions from implementation of the corresponding capabilities. Human, agent, deterministic and external execution remain legitimate; no arbitrary-code execution requirement or universal workflow language follows.

#### Responsibility allocation

```mermaid
flowchart TD
    P["Open Packs / other authors"] -->|"Author reusable definitions"| C["Charter"]
    C -->|"Supply established definitions"| E["Core / Execution"]
    E -->|"Record progression facts"| L["Events ledger"]
    C -->|"Supply definitions and guidance"| U["Consumer UI"]
    L -->|"Supply recorded facts"| U
```

The arrows denote collaboration/information flow, not mandatory live calls for every operation. Charter supplies definitions; Events validates record continuity, not transition legality. Core owns the operational decision. A UI can combine Charter's meaning with Events' facts and display the active Charter without becoming another status authority. No dependency from Events to Charter is required to validate transitions. If a separate transition management capability is later useful, consider it on its own merits.

#### Same execution semantics, different undertakings

```mermaid
flowchart TD
    subgraph S["Software development — example"]
      S1["Specify"] --> S2["Implement"]
      S2 --> S3["Review"]
      S3 -->|"Rework"| S2
      S3 -->|"Accept"| S4["Completed"]
    end
    subgraph R["Architectural research — example"]
      R1["Frame question"] --> R2["Investigate"]
      R2 --> R3["Challenge findings"]
      R3 -->|"More evidence"| R2
      R3 -->|"Sufficient"| R4["Publish findings"]
    end
```

These examples illustrate configurations, not mandatory stages or canonical state names. Work-package decomposition is contextual; delegating work does not by itself establish another undertaking. Shared expressions and recursive composition remain legitimate intentions without requiring identical execution realisations at every scale.

#### Evolutionary sequence (candidate, not a production commission)

1. Complete Saving Grace and the current 4.0.0 Charter qualification.
2. Recover requirements from contrasting real journeys; specify minimum expressive definition semantics, not an ambitious generic workflow platform.
3. Assess surviving Core capabilities for retention, adaptation, replacement or retirement against those semantics. Do not presume restoration of RC9's partial definition-driven layers or preservation of current Core.
4. Reconcile Open Packs and Charter's contract, then retire hard-coded progression in favour of definition interpretation through the appropriate realisation.
5. Qualify meaningfully different undertaking definitions via the same generic execution mechanism; remove obsolete special cases and assurance machinery.

Preserve operational integrity, recorded-definition continuity and relevant governance obligations. Avoid introducing compulsory runtime mediation or importing the incumbent design into new services. Coordinate Clockwork, Event Horizon, Keystone and Wayfinder roadmap §8 (its R-1, not the similarly named Saving Grace register). This is not a new 4.0.0 gate.

### D9 — Project-authored governance

Project-authored material is legitimate through Charter's ordinary offering, registration and establishment mechanisms. Manual registration and activation of conforming independently authored material is sufficient for the present release direction; qualify within the existing governed journey where practicable. No separate release gate.

Do not resurrect Core's synthesiser/interview, special project-pack representation, compatibility translation or automated legacy-governance migration as a 4.0.0 prerequisite. Reconsider [Charter #452](https://github.com/open-kitty/spec-kitty-charter/issues/452) against this direction; its original acceptance criteria target a synthesiser being retired. Reconcile ADR-0007 condition 4. The interview is an instrument, not a domain concept.

## 4. Clockwork evidence and the open realisation question

The debrief reports these pinned states:

| Component/state | Commit |
|---|---|
| RC9 release | `5876f31f` |
| Core main | `0a610f50` |
| Saving Grace implementation lane at time of archaeology | `059b20c3` |
| Orchestrator repository, 0.1.3 | `55df93b1` |

Reported findings:

- Work-package lifecycle is hard-coded at all three Core states; no supplied definition decides its moves or guards; Events has a second edge table.
- RC9 had partial definition-driven layers: authored step graph and dependencies, step contracts, selectable/overridable workflow, a data-bound gate and frozen run template.
- The sampled Saving Grace lane removes most of those layers with the governance package; interim strict sequence and gate constant remain, while recorded definition/digest improves continuity.
- Core sequences unfamiliar steps but obtains work-package/worktree/gate behaviour by naming a step `implement`; not a general claim of behavioural configurability.
- Orchestrator drives a single software-development Mission. Higher-level coordination is carried by actors with guidance; absence of a demonstrated dedicated software foundation is not absence of capability.
- RC9 scratch reproductions: dependency refusal bypass via blocked then in_progress (later review refusal still held; #8382 reported filed); stale-claim doctor advice conflicts with the FSM.

**Limits:** mainly source reading, two one-off RC9 observations, no full suite or Orchestrator execution. A moving Saving Grace lane is not characterised by a historical pin forever. The opposed reviewer challenged the yardsticks and untested reuse. Preserve dissent and avoid using this report as evidence of a current defect without checking current code.

## 5. Candidate research: methodological entanglement and the Agentic Reasoning Scaffold

K5's Common Ground finding: a particular way of working can become embedded in implementation, terminology, guidance, artefacts and assurance until its assumptions are mistaken for domain semantics. Merely moving the methodology to Open Packs and Charter does not cure that entanglement.

```mermaid
flowchart TD
    A["A particular way of working"] --> B["Templates and guidance"]
    B --> C["Implementation assumptions"]
    C --> D["Validation and assurance"]
    D --> E["Mandatory conformity"]
    E --> F["Apparent domain semantics"]
    F --> B
    F --> G["Successor architecture"]
    G --> B
```

Candidate reinforcing mechanism, not a demonstrated repeated empirical cycle.

The supplied requirement-kinds template directly requires software user stories with independently deployable MVPs, measurable NFR and success thresholds, delivery/no-op labels, fixed ID grammar enforced by setup-plan and prescribed CLI consultation.

| Preserve valuable practice | Reconsider contextual prescription |
|---|---|
| Functional, quality and constraint distinctions | Mandatory user stories and deployable increments |
| Traceability and meaningful references | Universal ID grammar |
| Behavioural examples and observable acceptance | Mandatory numerical thresholds |
| Non-vacuity and preservation of existing guarantees | Mandatory delivery/no-op labels |
| Consultation of relevant governance | Tool-specific CLI commands as the definition of practice |

Analytical concerns: intent, requirements/constraints, acceptance, verification, operational realisation. These are not five mandatory files, stages or services. Acceptance is distinct from evaluation of benefits; qualitative evidence can be appropriate. Saving Grace is a counterexample to compulsory incrementally deployable functionality: satisfactory fulfilment may be the demonstrable absence of an engineering liability.

The dispatcher, specialist sessions and landers already realise many prospective higher-level coordination capabilities with agents, humans and existing instruments. False Dawn, relay burden, omissions and unclear ownership provide learning signals. This is the operational Agentic Reasoning Scaffold / Living Blueprint approach: discover responsibilities, useful capabilities, failure modes and stable reasoning paths before choosing a durable realisation. Understanding permits automation; it does not oblige automation. Independence of systems, contextual arrangements and human judgement remain legitimate.

For post-Saving Grace design, consider software delivery, research, retirement, analysis, migration and documentation as contrasting journeys. Do not mandate a new universal template, enforcement framework, software service or orchestration platform.

## 6. Reconciliation and review commission

Consult existing sources, including relevant accepted ADRs and source records, current implementations/contracts and active work. Use released operational instruments and existing specialist profiles; commission by reference, not a retyped operating manual.

Extend the already commissioned D1–D4 architecture review to encompass D5–D9 rather than create competing efforts. Select lightweight appropriate lenses: domain architecture, contract/consumer semantics, execution/coordination, and an opposed lens. Challenge the decisions and their implications. Re-check consequential findings in sources; preserve genuine dissent and counterexamples. Do not disqualify a review merely because of shared model family.

Examples of questions to investigate:

- Are the nine decisions jointly coherent? Which current records require qualification or supersession?
- Which Charter features or restrictions can be removed rather than replaced?
- Can ordinary pack registration, distinct activations, contextual consultation and direct resource access support real consumer journeys without Core?
- What minimal definition semantics permit distinct execution behaviours? What can survive independently from incumbent Core? **Do not start this implementation assessment before Saving Grace's result is available.**
- Which current assurance mechanisms merely preserve historical methodology?
- Which existing issues should be redirected, closed, deferred or reframed around needs rather than copying old acceptance criteria?

Return a coherent Wayfinder contribution with the agreed source decisions and rationale, counterarguments, candidate refinements, concrete impacts on owners, retirement candidates and genuine missing capabilities. Reconcile with existing Keystone/Clockwork/Event Horizon material and the ongoing landing/qualification work. Refer proposed design changes and any necessary decisions to the Operator/Architect. Do not silently turn candidate designs into Accepted records.

D10–D13 remain open: release archive/version identity; stale and Proposed decision record reconciliation; governance combination semantics; incomplete/unreadable offering responses. Do not presume their dispositions.

This handover does not commission new production code, a universal DTO/context model, unavailability framework, graph validator, protocol or compatibility layer, additional release gate or higher-level orchestration service. Continue authorised Saving Grace and Charter integration qualification. Investigate the next realisation only against the resulting system and intended semantics.

**Design principle:** preserve the responsibility and the useful guarantee, not the historical mechanism. The as-is is evidence, not the design authority.
````
<!-- handover: end -->
