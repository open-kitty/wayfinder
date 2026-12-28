---
title: "Operation Keystone × Clockwork: the consolidated handover of 21 December 2026"
description: "The Operator and [the Architect's delegate]: D1 to D9 consolidated with rulings Q1 to Q8, confirmed first-hand as the Architect's direction; the reconciliation commission."
doc_status: active
updated: 2026-12-21T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, disposition, keystone, clockwork, charter, core, execution, packs]
authors:
  - The Operator
  - K4::Navigator
related:
  - context/founding-sources
  - context/architect-handover-2026-12-20-keystone-clockwork
  - context/architect-disposition-2026-12-20-keystone-q1-q4
  - context/architect-rulings-2026-12-21-keystone-gaps
  - architecture
  - plans/open-decisions
---

# Operation Keystone × Clockwork: the consolidated handover of 21 December 2026

> [!NOTE]
> **Source record.** "Operation Keystone × Clockwork — Consolidated
> architectural handover", dated 21 December 2026, "From: Operator and
> K4::Navigator". It consolidates the dispositions D1 to D9 of
> 20 December (recorded as
> [the handover of 20 December](./architect-handover-2026-12-20-keystone-clockwork.md))
> and gives the rulings Q1 to Q8 on the questions of section 9 of the
> [Keystone research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md#9-questions-requiring-architectural-judgement).
> Q1 to Q4 restate and elaborate
> [the dispositions of 20 December](./architect-disposition-2026-12-20-keystone-q1-q4.md);
> Q5, pending there, is now ruled; Q6 to Q8 are new.
>
> **How it reached Wayfinder.**
> 1. The Operator uploaded the file to the Cloud Kitty Root Dispatcher's
>    session (`session_019C2Tk4FVcpEaNNTZmcgAVV`), which gave its
>    SHA-256 as `da5a91b43d030f04412858e51012050910f6f5143c98bdeb4baf464f6f5725ef` and its size as 46,470 bytes.
> 2. The Root Dispatcher relayed its text, with the Operator's commission,
>    by session message to the session that made this record
>    (`session_019C2Tk2zc9E9hRBappP5tyM`).
>
> The text below is the relayed text, inside a fenced block so that its
> headings and diagrams stay as written. With one trailing blank line
> added, as the uploaded file ends, it hashes to the upload's SHA-256
> above and has its size: the relay did not alter it. As it stands
> between the fences, with one trailing newline, it hashes to
> `5f722916f752711584516544c812ac76eb289400fa06ed41b0cb51c5f84c24dc`.
>
> **Confirmation.** In the recording session on 21 December 2026, the
> Operator, who also holds the Architect role, answered a question asking
> whether D1 to D9 and Q1 to Q8 are the Architect's direction, to be
> recorded as Decided and reconciled into the reference pages. The answer
> was "Yes, all D1–D9, Q1–Q8".
>
> **Standing.** The Architect's direction, which applies from the moment
> it is given
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2). This record accepts no decision record and ratifies no page. The
> [rulings A to C of 21 December](./architect-rulings-2026-12-21-keystone-gaps.md)
> refine Q1 and Q3 beyond the handover's "Navigator interpretation for
> review" in its Q1: the reference follows the rulings where they are
> more specific. Not edited to track later decisions.
>
> **What could not be read.** Section 2 cites a "Central Databank
> Wayfinder page" at `chatgpt.com`. It is not reachable from this
> repository's sessions, and its content is not known here; nothing in
> Wayfinder rests on it.
>
> **Where it is applied.** The reference's
> [architecture overview](../architecture/README.md#the-direction-in-brief)
> states the current direction it settles, and links each line to the
> page that holds it, which says what is decided, incumbent, interim and
> open.

<!-- handover: begin -->
````markdown
# Operation Keystone × Clockwork — Consolidated architectural handover

**Date:** 21 December 2026  
**From:** Operator and K4::Navigator  
**To:** Cloud Kitty Root Dispatcher; Wayfinder, Charter, Open Packs, Core and Custodian Lab as relevant  
**Standing:** Operator-agreed direction, relayed for repository reconciliation and recorded acceptance under Wayfinder ADR-0001. No new implementation or release gate is authorised.

## 1. Executive direction

Complete Saving Grace and the already established 4.0.0 governed Charter integration qualification. Do not preserve incumbent governance machinery or extend Core's remaining hard-coded execution logic merely to get through the transition. Assess the surviving executor after demolition and qualification.

Keystone's D1–D9 (20 December) and the eight follow-up questions Q1–Q8 (20–21 December) are agreed. This document consolidates both sets, including the original diagrams and new explanatory diagrams. The follow-up dispositions qualify the earlier decisions where explicitly indicated. In particular, Q5 is no longer provisional.

**The architectural descriptions must now be reconciled, not merely supplemented with additional ADRs.** A performer entering the ecosystem must be able to read current domain descriptions, logical architecture, collaboration contracts and roadmap, and obtain coherent current direction without being required to reconstruct a week's decision chronology.

The intended ecosystem comprises independently useful capabilities:
- Open Packs and other authors supply reusable intellectual material and undertaking definitions.
- Charter establishes and supplies applicable governance and executable definitions; it does not own every consumer's work context, orchestration, or organisational authority.
- Core executes work on supplied definitions; its future FSM should not have a preconfigured software-development methodology.
- Events records facts with continuity and consistency, not lifecycle legality.
- Presentation composes authoritative information without becoming a second authority.
- Product composition makes supported component combinations available and demonstrates interoperability. The Spec Kitty repository may fulfil aggregation/distribution as a product role, distinct from Core's domain responsibility.

## 2. Provenance and reading instructions

This is a consolidated transfer of direct Operator/K4 discussions, not a claim that every repository has accepted or implemented them. The 20 December D1–D9 handover was recorded in [Wayfinder #119](https://github.com/open-kitty/wayfinder/pull/119); consult its [source record](https://github.com/open-kitty/wayfinder/blob/main/docs/context/architect-handover-2026-12-20-keystone-clockwork.md). The Q1–Q8 follow-up answers respond to [Keystone #117 §9 at the reviewed revision](https://github.com/open-kitty/wayfinder/blob/675c202d09a2eba327df48b106d86af693c4dfbc/docs/research/keystone-dispositions-2026-12/README.md#9-questions-requiring-architectural-judgement). The latest direct rulings are recorded in the Central Databank [Wayfinder page](https://chatgpt.com/space/page_86b6f858f7d88191b414ffe85368e468).

The earlier D-series question source is [Keystone Charter §9](https://github.com/open-kitty/spec-kitty-charter/blob/64f2002da1a1241fd57e33034a7aacec197c4e90/docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md#9-open-decisions). Also consult:
- [Wayfinder ADR-0007](https://github.com/open-kitty/wayfinder/blob/main/docs/adr/0007-core-executes-work-and-consumes-established-governance.md), ADR-0004 and ADR-0006, and Event Horizon ADR-0008 (confirm current standing).
- [Clockwork implementation archaeology](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/implementation-archaeology.md) and [execution traces](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-clockwork-2026-12/execution-traces.md).
- G-11 establishment/interview research [#93](https://github.com/open-kitty/wayfinder/pull/93), Charter Keystone [#822](https://github.com/open-kitty/spec-kitty-charter/pull/822), and relevant current contract/schema/ADR records.

D-series and Q-series identifiers are different registers. Do not confuse D5 with Q5, D1 with Q1, or R-1 with unrelated uses of the same label. Cite the register and source.

Sections 3–5 reproduce the substantive earlier handover and preserve its editable Mermaid diagrams; contemporaneous evidence is historical and not live status. Section 6 adds the agreed follow-up dispositions and elaborations. Explanatory examples are not mandated endpoint names, schemas, additional service boundaries or implementation plans. The handover is self-contained for orientation; performers must still consult authoritative repository material and actual consumer journeys.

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

## 6. Keystone #117 — eight follow-up dispositions, 20–21 December

### Q1 — Precedence follows dependency specificity, not pack classification

**Ruling:** "A pack is a pack." Retire built-in, organisational, project and personal levels as drivers of domain semantics. Existing semantic relationships and activation are sufficient. Follow a regular dependency chain: the most specific applicable dependent definition wins over its dependencies, except where upstream content is protected. C depends on A and B; C's permitted overrides win.

**Rationale:** An organisation's pack and an externally authored pack are the same kind of offering. The reason a more specific definition wins is its declared dependency and semantic relationship, not its author, deployment location, registration date, load order or historical level. Preserve protections and established obligations without inventing a substitute tier system.

```mermaid
flowchart BT
    C["C — dependent pack"]
    A["A — dependency"]
    B["B — dependency"]
    C -->|"depends on"| A
    C -->|"depends on"| B
    C -.->|"permitted override of target in A"| A
    C -.->|"permitted enhancement of target in B"| B
```

Dependency arrows point from dependent to dependency. This is a partial order, not a global rank. A and B are incomparable absent another relationship. **Navigator interpretation for review:** resolve competing claims explicitly in C or established selection; do not make a sibling win by incidental traversal order. The exact handling of a conflict is a Charter-owned realisation question, not an additional ratified ordering rule.

Preserve meaningful existing governing-preset required-presence semantics (see Q3), not a new independent mandatory-floor mechanism solely to replace tier mechanics.

**Evidence to recover:** incumbent [LayerMerge.java](https://github.com/open-kitty/spec-kitty-charter/blob/c1aa2a3bd8cdb235e0c143ec0720c45e7816b252/service/packs/src/main/java/ai/speckitty/charter/packs/domain/LayerMerge.java) and [resolution model](https://github.com/open-kitty/spec-kitty-charter/blob/c1aa2a3bd8cdb235e0c143ec0720c45e7816b252/docs/architecture/resolution-model.md) couple level to precedence and required-presence floors. This was source inspection, not execution qualification. Reconsider how to preserve the actual guarantees as level-based mechanics retire. Do not add a new tier or automatically revert incumbent fixes.

### Q2 — Pack registration is the normal write journey, not the only one

**Ruling:** Default to registering a pack as a coherent unit. Retain the ability to change individual artefacts, relationships or other parts of packs for authoring and legitimate hotfixes.

**Rationale:** A wholesale registration-only API would constrain interactive authorship and local remediation for no established domain reason. Granular authoring and upstream distribution are different journeys. Conversely, no obligation exists to retain every legacy helper if its responsibility is redundant.

```mermaid
flowchart TD
    A["Author material"] --> P["Publish release"]
    P --> R["Register offering"]
    E["Authorised granular edit / hotfix"] --> R
    R --> V["Available offering / revision"]
    V --> S["Authorised selection or adoption"]
    S --> T["Established activation"]
    T --> Q["Contextual consultation"]
```

Conceptual distinctions, not mandated persistence stages. A hotfix must not masquerade as an unchanged upstream publication. Preserve provenance and honour authorisation and protection. Exact local revision/digest handling and API granularity remain design choices. No mandatory staging, publication or separate version-management subsystem.

**Impact:** amend the Q2/phase-3 recommendation in #117 that would retire all helper writes. Reconcile Charter ADR-0065 D3, #773 and #818 (the latter's level-based mutability guard was an incumbent fix; do not extend it simply because it landed).

### Q3 — Authored integrity, not origin-based rank

**Ruling:** Recover the existing distinction between fully overridable, extension-only and fully immutable material (the existing vocabulary is open / extendable / locked). Combine authored integrity with dependency specificity. Authors and organisations must be able to protect all or selected parts of a pack, including sine-qua-non elements, to prevent nominal subscription followed by replacement of the essential guidance.

The existing design already supports kind defaults and per-artefact exceptions, inherited protections and tightening rather than loosening. Consult [Charter ADR-0012](https://github.com/open-kitty/spec-kitty-charter/blob/1469b5f043958150eace21517bc3947bf841db1d/docs/adr/0012-pack-mutability-policy.md), ADR-0030/0031, ADR-0063 and the current policy schema; preserve their meaningful guarantees. Do not manufacture a fourth level or a redundant general rule.

| Existing concept | Meaning to preserve |
| --- | --- |
| Open | Replacement and valid enhancement are permitted under applicable policy. |
| Extendable | Legitimate kind-specific enhancement is permitted; wholesale replacement is not. |
| Locked | Protected material cannot be replaced, enhanced or deactivated through downstream composition. |
| Required presence / governing preset | Establishes an obligation to retain applicable material independently of how it may be edited. |

Existing ADRs distinguish removal, deactivation and integrity. Open/extendable removal semantics must be read with actual established obligations; the table is a conceptual orientation, not a replacement for the contract. Locked implies non-deactivation within the established arrangement. Required presence and modification permission are separate questions.

```mermaid
flowchart TD
    O["Upstream authored artefact"] --> I{"Authored integrity"}
    I -->|"Open"| R["Permitted replacement or enhancement"]
    I -->|"Extendable"| E["Permitted enhancement only"]
    I -->|"Locked"| L["Preserve protected material"]
    R --> G["Respect established required presence"]
    E --> G
    L --> G
    G --> C["Applicable composed governance"]
```

**Authority boundary:** Charter honours authored protections inside the adopted dependency closure and established selection. An authorised decision to cease adoption or change an activation is distinct. A lock is not a means to police unrelated consumers who never adopted that offering. Future organisational authority propagation (e.g. RAPID/RACI) is a possible distinct capability, not a present prerequisite. Do not derive authority from a label or location.

A pack-wide lock may be expressible through current kind defaults. A convenience pack-default field is not a mandated addition. Review actual policy semantics and avoid duplicate enforcement layers.

### Q4 — Revision availability is not revision adoption

**Ruling:** Publication or availability of a new version does not itself constitute adoption. For most end users automatic adoption is appropriate; approval on every update is unwarranted. The consumer controls its preference. A CLI or Charter feature/configuration option such as "always pull latest version" is a candidate realisation.

**Rationale:** Limit operator burden without confusing availability, authority and applicability. An authorised automatic policy is still a selection policy, not implicit authority conferred by the upstream author.

```mermaid
flowchart LR
    P["Publisher makes revision available"] --> N["New revision known"]
    N --> U{"Consumer's update preference"}
    U -->|"Follow latest, within constraints"| A["Adopt permitted revision"]
    U -->|"Pin / hold"| H["Keep current selection"]
    U -->|"Other allowed range"| A
    A --> C["Established activation uses selection"]
    H --> C
```

Candidate choices: latest, permitted range, explicit pin. Exact placement, refresh timing, and how the update is communicated remain design questions. Do not imply a new version manager or an approval or review rite. Automatic adoption of guidance does not by itself authorise swapping a running undertaking's recorded executable definition; reconcile that separate execution continuity question with Clockwork. Q8 adds authored-against provenance and notification.

### Q5 — Correct the authoritative provider; do not rebuild it in a consumer

**Ruling:** Prefer not to allow workarounds and failover mechanics. Their proliferation is grounds for inadvertently rebuilding the same provider internally, a demonstrated tendency of the engineering arrangements under remediation. Refuse an operation that needs unavailable authoritative input; report unavailability explicitly. Unrelated or recovery operations should remain usable (D7).

A narrow temporary adaptation may be justified by demonstrated necessity and utility. It must preserve provider authority, identify the actual defect, and be retired when a corrected release is adopted. Example: retrieve provider-owned information through another valid provider endpoint while a particular route is defective. This does not authorise a second implementation of applicability, standing, combination or validation.

```mermaid
flowchart TD
    C["Consumer operation"] --> N{"Needs provider input?"}
    N -->|"No"| W["Continue permitted operation"]
    N -->|"Yes"| P{"Authoritative provider available?"}
    P -->|"Yes"| W
    P -->|"No"| R["Report / refuse dependent operation"]
    P -.->|"Known defect in a route"| X["Correct provider; exceptional bounded adaptation only"]
    X --> P
```

The consumer still owns safe local application (e.g. path containment), integration/DTO transformation, adherence to established governance, its execution and presentation. Provider-owned semantics remain with the provider. Distinguish no established provider from unavailable established provider; neither a pointer nor a fallback flag grants an exemption. No universal fallback/retry/availability framework, shadow resolver, second pack validator or new release gate.

### Q6 — Consolidate the architecture, not only the decision log

**Ruling:** Qualify Wayfinder ADR-0004 and ADR-0006 through dated pointers to D1, while preserving historical original text and rationale. When the rulings are reconciled, also consolidate the ADRs and their latest statuses into the wider current architectural description.

**Rationale:** Agents consulting outdated ADRs without their successors can faithfully implement superseded directions. Requiring every performer to mentally replay a long chronological history recreates the very orientation and commissioning burden that Wayfinder is intended to address.

```mermaid
flowchart LR
    H["Historical ADRs and source records"] --> R["Reconcile accepted dispositions"]
    E["Current implementation evidence"] --> R
    R --> A["Current architectural reference"]
    A --> D["Domain responsibilities"]
    A --> L["Logical architecture and collaborations"]
    A --> M["Roadmap and transitional arrangements"]
    D --> P["Performers consult applicable direction"]
    L --> P
    M --> P
```

Historical decisions explain why; the current reference explains what applies. Distinguish:
- intended architecture / accepted decisions;
- incumbent implementation (as-is, observed at a specified revision);
- permitted interim arrangements;
- deferred work and genuine open decisions.

Use existing reference pages, terminology, decision status and cross-links. Do not build a parallel documentation authority, new decision register service, approval receipt machinery or universal traceability artefact. Keep research provenance and dissent, qualify rather than rewrite the historical record.

### Q7 — Typed content resources, generic discovery, shared business services

**Ruling:** Preserve canonical typed content endpoints for retrievable resources. Generic navigation/catalogue and metadata are legitimate. A universal artefact-body DTO is not necessary; consumers requiring semantic access to a new kind adopt its typed contract. A raw representation may be justified for an actual transfer/export journey. The optional /meta suffix remains a favoured convention, not a blanket requirement.

**Operator clarification:** API read resources and the business service layer are distinct. Five endpoints may call the same business service and return or represent the same artefacts. Each endpoint does not need its own route to the database. Passing a retrieval through shared domain/application logic is fine. This is not a mandate to construct a universal service, rewrite Charter's internal layering or enforce endpoint-to-class cardinality.

```mermaid
flowchart TD
    A["Typed pack resource"] --> D["Shared domain/application retrieval"]
    B["Typed artefact resource"] --> D
    C["Effective guidance resource"] --> D
    M["Catalogue / metadata resource"] --> D
    D --> S["Authoritative domain and data"]
```

Illustrative possibility only. Resource semantics dictate the public contract; domain responsibility dictates business logic; neither dictates a dedicated storage path per endpoint.

**Impacts:** reconcile D4, #796 and the reported route collisions at their source. Do not solve overlapping generic and typed paths with artificial kind enums, taxonomy exclusions or universal DTOs. Hypermedia, generated client, direct API and potentially MCP are delivery choices; they must not create competing governance semantics.

### Q8 — Explicit replacement/enhancement and versioned relationships

**Ruling:** Wholly replacing an artefact via an explicit semantic override differs from extending it with a permitted kind-appropriate enhancement. A granular edit in its owning pack is a third concern (Q2). No generic implicit field merge. Apply Q1 dependency specificity and Q3 authored integrity to each relationship.

**Operator addition:** an artefact that depends on, overrides or enhances material in another pack must identify the source pack by stable ID and declare the version on which it depends. The target artefact and relationship must be identifiable when applicable. When an updated upstream version becomes available, notify the relevant consumer/author. It may or may not invalidate the downstream relationship.

Example: a downstream enhancement was authored against a procedure containing five steps. The upstream author later adds two steps. The enhancement might still be sensible, become redundant, or interfere with a new step. The new version is useful information, not automatic evidence of a defect.

```mermaid
flowchart TD
    B["Pack A, v1.0: procedure P, 5 steps"] -->|"authored against"| E["Pack C: enhancement of P"]
    B --> V["Pack A, v1.1: procedure P, 7 steps"]
    V --> N["Upstream revision available: notify"]
    E --> D["Evaluate relationship against selected revision"]
    N --> D
    D -->|"Compatible / valid"| K["Continue under consumer selection"]
    D -->|"Invalid according to contract"| F["Refuse invalid composition"]
    D -->|"Intent unclear"| Q["Surface uncertainty to author / operator"]
```

**Preserve three distinct facts:**

| Fact | Example (illustrative) | Why it matters |
| --- | --- | --- |
| Authored-against source pack ID and version | A stable ID, 1.0 | Basis of the author's relationship and intent |
| Permitted resolution constraint, if applicable | >=1.0,<2.0 | Which revisions may be selected |
| Actually selected revision | 1.1 | What is currently applied |

A permitted range does not replace the authored-against reference. Selecting v1.1 must not quietly rewrite the fact that the enhancement was written against v1.0. An update notice is not necessarily a refusal or a requirement for manual approval. Q4 controls adoption, while Q3 controls permitted enhancement/replacement. Structural invalidity must be refused according to the contract; ambiguity about changed author intent should be surfaced rather than invented away.

**Existing evidence:** the [pack descriptor schema](https://github.com/open-kitty/spec-kitty-charter/blob/main/contracts/packs/schemas/pack-descriptor.schema.json) already specifies pack identity and dependency version ranges. [Charter ADR-0050 d24](https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/adr/0050-mission-types-and-lifecycles-as-declared-state-machines.md) anticipates whole replacement and drift warnings for mission steps/types. Recover what exists. General artefact-level authored-against version and notification have not been verified to exist; do not claim they do. Review identity, existing qualified-reference syntax and resolution semantics with Charter owners. No mandated schema shape, cache, notification service or new release prerequisite.

## 7. Consequential reconciliation points and sequencing

| Concern | Direction |
| --- | --- |
| Wayfinder #117 proposed sequence | Rework it to reflect Q1–Q8. Do not blindly retire all granular writes or use explicit override as the only composition mechanism. |
| Charter #822 | Bring its D1–D9 reconciliation and the follow-up answers together; preserve unresolved D10–D13 where not actually settled by these answers. |
| Charter #773 / #818 | Investigate origin-independent registration and integrity. Treat level-based mutability enforcement as incumbent, not the intended invariant. |
| Charter #796 | Recover unambiguous resources/routes; do not introduce a universal body DTO or duplicate business services. |
| Charter #823 and contract/client evolution | Publish an accurate versioned contract and align consumers. Consider stored-material treatment and compatibility recognition explicitly; no shadow compatibility architecture. |
| Charter #826 / Open Packs #443 | Reconcile requirement-kind semantics and sequencing. The Operator said #826 is not deferred beyond 4.0.0; distinguish contract availability, pack authoring and Core adoption, without silently creating a new release gate. |
| Core #8334 / #8373 / #8384 and #8363 | Previously recorded A2 qualification was exact released rc.6, Linux x64; check the current status and resulting post-Saving-Grace journey. Do not extrapolate to all platforms or releases. |
| Saving Grace / Clockwork | Finish retirement and qualification; assess the actual remaining execution capability afterwards, without letting historical 12/9-lane rules define the successor. |
| Event Horizon | Keep coordination decisions separate from ledger consistency. Events 13 adoption, richer reconciliation records and definition-driven execution remain subsequent design work; no new Events gate for 4.0.0. |
| G-11 / #93 | Interview remains an instrument, not a domain concept. Establishing and modifying a Charter must be supported independently of the placement of that instrument; avoid transcript bookkeeping mandates. |
| Open Reach / #97 | MCP/plugin possibilities remain research and delivery options; independently useful access, no compulsory mediation or new gate. |

These are reconciliation targets, not a new backlog or predetermined implementation sequence. Consult existing issues and active work before proposing additional tickets. Do not conflate an architectural decision with a release prerequisite.

The Q1–Q8 register is closed at the Operator/K4 level. D10–D13 in the earlier Keystone register (release archive/version identity, stale/Proposed decision reconciliation, governance combination semantics and incomplete/unreadable offering responses) must be checked against the new rulings, not assumed resolved or blindly reopened. Only surface material residual uncertainty.

## 8. Commission for Cloud Kitty — architectural reconciliation

Select the appropriate operational unit according to existing ecosystem guidance. Use released RC9 as the operational instrument, distinct from development builds. Recover the prior research and current reference pages first; use existing consultant profiles, review procedure and applicable Charter. Commission by reference, not by replicating an operating manual.

1. Recover existing records and active work, including #117, #119, Charter #822, Clockwork and Event Horizon. Check current revisions/statuses rather than assuming this handover describes today's implementation. Identify who already owns related work.
2. Run a lightweight research/architecture squad before substantial design reconciliation. Include an opposed lens; assess domain responsibilities, contract/consumer journeys, pack composition and execution boundaries. Re-check consequential findings. Distinguish independence of judgement from model identity; shared model family does not invalidate review.
3. Reconcile the direct rulings with current Wayfinder reference pages and applicable ADRs. Ensure an entering performer can discover the resulting current direction without reconstructing the research chronology. Qualify, supersede or consolidate contradictory descriptions using existing conventions. Keep source records intact and distinguish intended/current/interim/open.
4. Coordinate Charter's technical contract/design records and Open Packs authoring implications with their owners. Refer relevant findings to Core, Events and other active sessions, not the whole handover to every runner. Preserve active scope and apply only accepted direction that affects the undertaking. Avoid treating the as-is as canonical.
5. Present a coherent reviewed draft contribution; have the relevant architecture/review and writer/editor profiles check it. Surface actual contradictions and necessary Operator decisions with options and rationale. Where existing guidance or records suffice, reuse them; no additional framework or directive.
6. Bring back concise evidence of reconciled reference pages, affected ADRs/issues, relevant session referrals, genuine residual design questions, and any recommended implementation sequencing. Keep retirement and release scope distinct; no production implementation, new release prerequisite, compatibility machinery or expansion of Saving Grace authorised by this commission.

The goal is not more documents. The goal is that the documents expressing our current architecture agree, are navigable, and support real engineering decisions.

### Acceptance of the documentation undertaking

A reader should be able to answer: What owns this responsibility? Which semantic contract applies? Which older statement is qualified or superseded? What is transitional? What is still unresolved? Which current work needs to know? A coherent answer backed by the existing sources is the evidence; do not create a new compliance checklist or automated gate.

**Preserve the useful guarantee, not the historical mechanism.**
````
<!-- handover: end -->
