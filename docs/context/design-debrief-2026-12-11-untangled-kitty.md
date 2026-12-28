---
title: Untangled Kitty architectural design debrief
description: The architectural design debrief of 2026-12-11 attached to the Operation Untangled Kitty commission, transcribed from the PDF with its fourteen figures redrawn.
doc_status: active
updated: 2026-12-11T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, untangled-kitty, design-debrief, undertaking, operational-coordination]
authors:
  - An adviser to the Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-11-untangled-kitty
  - context/design-debrief-2026-12-11-ocdd
---

# Untangled Kitty architectural design debrief

> [!NOTE]
> **Source record.** The design debrief of 11 December 2026, attached as a
> PDF to the
> [Operation Untangled Kitty commission](./architect-direction-2026-12-11-untangled-kitty.md).
> The text below is transcribed from the PDF, unchanged; page headers,
> footers and page numbers are omitted. The 14 figures are redrawn as
> Mermaid diagrams from the PDF's figures; the debrief itself says its
> diagrams are "reconstructed conceptual views". Adviser and operator
> designations are replaced by neutral words in square brackets, on the
> Architect's instruction recorded on
> [pull request #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)
> of this repository. The name of the system the debrief was kept in is
> replaced by "[an external knowledge store]": on 8 December 2026, in the
> session that carried out
> [Charter Cartography](./architect-direction-2026-12-08-charter-cartography.md), the Architect instructed that such names are not
> to be included in Wayfinder pages. The hyperlinks under "Source
> references" pointed to [an external knowledge store] and are given as
> text only. This page ratifies nothing
> beyond what the commission states, and it is not edited to track later
> decisions.

## Operation Untangled Kitty

### Architectural design debrief | 11 December 2026

[an adviser] — for the Wayfinder Productivity Stack. Design source material for documentation formalisation and critical review. [the Architect]-approved conceptual direction; not an implementation specification or release authorisation.

### Executive finding

The missing abstraction is Undertaking: committed pursuit of an objective, independent of the arrangement used to coordinate it. Direct invocation and Mission coordination share Work Package semantics. Mission Types are reusable coordination recipes, not prerequisites for meaningful work. Applicable Charter governs the entire operational context, not merely individual profiles.

The valuable investment is accumulated problem understanding, original models, remediation learning and operational guarantees, not code volume or sunk effort. Legacy stabilisation and successor design may converge if existing concepts and mechanisms can be reconciled with coherent boundaries. This is a hypothesis, not a reuse mandate.

### Reading map

1–3: conceptual hierarchy, terminology and governance. 4–7: coordination, recipes, work identity and dispatcher. 8–10: dependencies, decisions, events and placement. 11–13: design guarantees, journeys and review. 14: formalisation and evolutionary assessment sequence.

### Provenance and status

Synthesised from the 11 December [Architect]–[adviser] design discussion and earlier Untangled Kitty design context. [An external knowledge store] checkpoints: Wayfinder revision 62, Actual Projects 73, Terminology 3, Emerging Patterns 11, Legacy 16. Existing implementation descriptions are operator reports unless explicitly qualified by earlier investigations. Diagrams are reconstructed conceptual views, not exact screenshots or verified implementation diagrams.

## 1. The operational context

```mermaid
flowchart TD
    subgraph OC["Operational context: organisation / project / repository"]
        P["Project"]
        AC["Applicable Charter"]
        O["Objective"]
        MT["Mission Type (optional recipe)"]
        U["Undertaking"]
        OPC["Operational coordination"]
        DI["Direct invocation / Governed Operation"]
        MC["Mission coordination"]
        WP["Work Package"]
        AR["Actor / role / profile / authority"]
        EA["Execution attempt"]
        R["Result"]
        P --> O
        AC --> O
        O --> U
        U --> OPC
        AC -.-> OPC
        AC -.-> MT
        MT -. informs .-> MC
        OPC --> DI
        OPC --> MC
        DI --> WP
        MC --> WP
        AC -.-> WP
        WP --> AR
        WP --> EA
        AR --> EA
        AC -.-> AR
        AC -.-> EA
        EA --> R
        AC -.-> R
    end
```

*Figure 1. Governance applies to every relevant subject, including undertaking and direct invocation; selected edges shown for legibility. Organisation supplies decision rights. No class hierarchy implied.*

Project contextualises the objective. Commitment establishes the undertaking. Coordination organises work; packages describe valuable increments; attempts perform them. Results may be artefacts, findings, decisions or other outcomes. These are semantic levels, not compulsory records, phases or one-to-one containment relationships.

## 2. Working vocabulary

| Concept | Meaning |
|---|---|
| Project | Context for related objectives and undertakings. |
| Objective | Intended, verifiable outcome. |
| Undertaking | Committed pursuit of an objective, independent of coordination. |
| Operational coordination | Arrangement organising work and progression. |
| Governed Operation | Direct invocation arrangement under applicable governance. |
| Mission | Arrangement supporting coordinated pursuit; not necessarily recipe-driven or multi-actor. |
| Mission Type | Reusable coordination recipe; optional unless governance requires it. |
| Work Package | Coherent viable valuable increment of intended work allocated to a responsible actor. |
| Task | Activity contributing to the package result. |
| Execution attempt | Particular occurrence of performing intended work. |
| Actor / profile / role | Actual participant / reusable specialist guidance / function and responsibility. |
| Lane | Optional grouping of sequential work in an execution arrangement. |

The approved Undertaking abstraction supersedes the earlier working definition of Mission as every committed pursuit. Preserve historical terminology in dated records; reconcile current glossary and design views.

## 3. Governance is contextual

```mermaid
flowchart TD
    OG["Organisation: general governance"]
    PG["Project / repository: contextual governance"]
    UG["Undertaking: approach and expectations"]
    RG["Role / profile: specialist guidance"]
    RAG["Resolved applicable guidance"]
    C["C"]
    W["W"]
    X["X"]
    OG --> RAG
    PG --> RAG
    UG --> RAG
    RG --> RAG
    RAG -- coordination --> C
    RAG -- work --> W
    RAG -- execution --> X
```

*Figure 2. Scope composition, not rigid inheritance or last-writer-wins.*

Charter influences legitimate objectives, recipe availability and permitted use, coordination and deliberation, package expectations, actor guidance, execution safeguards, and result assessment or publication. General principles need not be duplicated in every profile. Profile guidance cannot override binding constraints by prompt order.

Charter establishes applicable expectations and required kinds of authority. Organisation establishes actual holders, delegated scope, reserved decisions and escalation. Coordination allocates work and accommodates authorised decisions. Technical permission is not legitimate authority.

Recommendations, requirements and enforcement remain distinct. A typo correction may permit direct invocation; an unfamiliar defect may allow dispatcher discretion; a structured writing recipe may be recommended; a regulated release may require specific assessments and authorisations. Autonomous does not mean ungoverned.

## 4. Coordination arrangements

```mermaid
flowchart TD
    OPC["Operational coordination"]
    DI["Direct invocation"]
    MC["Mission coordination"]
    FA["Future arrangement"]
    SW["Shared work capabilities<br/>Allocation / execution / progression / results / events"]
    OPC --> DI
    OPC --> MC
    OPC -.-> FA
    DI --> SW
    MC --> SW
    FA -.-> SW
    style FA stroke-dasharray: 5 5
```

*Figure 3. Shared semantic contract, not a prescribed plugin system.*

| Arrangement | Illustrative use |
|---|---|
| Direct invocation | Operator calls Coms Cleo for one editorial package. |
| Human-led Mission | Operator manually invokes and coordinates researchers, writer and editor. |
| Autonomous Mission | Dispatcher elaborates the graph and selects specialists as knowledge emerges. |
| Recipe-driven Mission | Reusable approach informs coordination; contextual discretion remains. |

Arrangement, coordinating actor and source of approach vary independently. Planning depth, orchestration sophistication and record durability also vary independently. A single actor may need substantial coordination; multiple actors may need little formal planning. Progressive elaboration should not require restarting or duplicating the undertaking.

## 5. Reusable coordination knowledge

```mermaid
flowchart TD
    I["Idea and original intent"]
    RC["Research: corroborate"]
    RP["Research: counterpoints"]
    RA["Research: alternatives"]
    S["Synthesis and drafting"]
    E["Editorial pass"]
    L["Layout / formatting"]
    CR["Architect / researcher consistency review"]
    R["Result"]
    I --> RC
    I --> RP
    I --> RA
    RC --> S
    RP --> S
    RA --> S
    S --> E
    E --> L
    L --> CR
    CR -. feedback .-> S
    CR --> R
```

*Figure 4. Structured writing example; actual package count and iteration are contextual.*

```mermaid
flowchart TD
    UW["Undertake work"]
    CE["Coordinate and execute"]
    RF["Reflect on effectiveness and conditions"]
    CM["Codify reusable Mission Type"]
    SA["Select / adapt under Charter"]
    UW --> CE
    CE --> RF
    RF --> CM
    CM --> SA
    SA -.-> UW
```

*Figure 5. Recipes may emerge from practice or be designed prospectively.*

Capture collaboration logic, conditions, rationale and discretion, not the exact history of one run. Repetition alone does not establish effectiveness or normative authority.

## 6. Work identity and progression

```mermaid
flowchart TD
    SWP["Stable Work Package"]
    AA["Attempt A: interrupted"]
    AB["Attempt B: completed"]
    R["Result"]
    SWP --> AA
    SWP --> AB
    AA -. "partial result / recovery context" .-> AB
    AB --> R
```

*Figure 6. Work identity survives interruption and reassignment.*

```mermaid
flowchart TD
    MA["Mission allocation"]
    DI["Direct invocation"]
    TODO["To do"]
    DG["Doing"]
    DN["Done"]
    OE["Operational events"]
    MA --> TODO
    DI --> TODO
    TODO --> DG
    DG --> DN
    TODO -.-> OE
    DG -.-> OE
    DN -.-> OE
```

*Figure 7. Illustrative shared progression, not replacement state machine.*

[the Architect] confirms attempts are distinct from intended work. Atomic means coherent valuable increment, not transactional atomicity. One responsible actor per allocation; attempts can differ in actor and environment. Attempt termination does not imply package termination. Completion, acceptance, incorporation and retirement remain separate meanings. Existing Core reportedly already separates Mission coordination and package state; direct operation equivalence requires verification.

## 7. Proportionate work and dispatcher context

```mermaid
flowchart TD
    OP["Operator: objective and authority"]
    D["Dispatcher: purpose, coordination, synthesis"]
    RC["Researcher context"]
    EC["Engineer context"]
    VC["Reviewer context"]
    OP --> D
    D <--> RC
    D <--> EC
    D <--> VC
```

*Figure 8. Specialist context separation does not imply separate branches or environments.*

[the Architect] reports that a main runner delegating most execution to profile-loaded, Charter-aligned specialist sessions improves focus and reduces context rot, even sequentially. This is experiential evidence, not a universal benchmark. Handover loss, repeated grounding, latency and coordination overhead remain possible costs.

Work decomposition is distinct from execution arrangement. Specifications, planning, concerns, acceptance criteria and tasks are useful when warranted. Concerns guide attention; criteria specify verifiable conditions. A package aggregates tasks into a coherent valuable increment. Too-small packages increase administration; too-large packages delay feedback and increase integration risk.

```mermaid
flowchart LR
    A["WP A"]
    B["WP B"]
    C["WP C"]
    D["WP D"]
    F["Finalisation"]
    A --> B
    C --> D
    B --> F
    D --> F
```

*Figure 9. Parallel lanes may contain sequential packages; grouping is an arrangement, not work identity.*

For five or six typo corrections, a prompt containing file, intent, profile, expected result and applicable constraints may suffice. Capture requester, actual actor, work, outcome and relevant decisions through ordinary execution. Do not manufacture half a phone book of administrative evidence.

## 8. Dependencies and contributions

```mermaid
flowchart TD
    RA["Research A"]
    RB["Research B"]
    FA["Findings A"]
    FB["Findings B"]
    S["Synthesis"]
    RA --> FA
    RB --> FB
    FA -- requires --> S
    FB -- requires --> S
```

*Figure 10. Dependency on findings may differ from dependency on package completion.*

Open design question: distinguish ordering requirements, required contributions, conditions and decisions. A result may become available before producer completion, already exist, or be substitutable. A completed producer may leave its result inaccessible. Do not eliminate explicit work-order dependencies where sequencing itself matters.

Earlier Independent Lives findings motivate continuity of required availability, not indefinite retention of original resources. Substitution or renegotiation may suffice. Preserve contribution identity and provenance independently of environment, and protect unrelated work during incorporation.

Production, integration, verification, acceptance and retirement are distinguishable concerns, not a universal sequence. Persistence, incorporation and publication are also distinct. Fulfilment of objective differs from termination of pursuit. These remaining semantics require further design before implementation decisions.

## 9. Decisions and operational history

```mermaid
flowchart TD
    RF["Research finding"]
    Q{"Within delegated authority?"}
    AD["Actor decides"]
    RD["Refer to authorised decision maker"]
    REC["Record decision and provenance"]
    AU["Adapt undertaking within scope"]
    RF --> Q
    Q -- yes --> AD
    Q -- no --> RD
    AD --> REC
    RD --> REC
    REC --> AU
```

*Figure 11. Finding is not authorisation to change the objective.*

A researcher may conclude the original hypothesis is false without authority to redefine the writing objective. Record operationally significant decisions, actual decision maker, scope, relevant evidence and resulting change proportionately. Referral is not approval; historical decision is not necessarily currently applicable.

```mermaid
flowchart TD
    MC["Mission coordination"]
    WPR["Work progression"]
    AD["Actor decisions"]
    SE["Semantic operational events"]
    EC["Events capability"]
    SQ["State queries"]
    AH["Audit history"]
    SB["Subscribers"]
    MC --> SE
    WPR --> SE
    AD --> SE
    SE --> EC
    EC --> SQ
    EC --> AH
    EC --> SB
```

*Figure 12. Candidate reuse of Kitty Events; no new event-sourcing architecture implied.*

Distinguish transition authority, distribution, durable history and current-state query. Reconstruction requires sufficient complete, ordered/correlated facts and defined interpretation. Operator reports existing event bus and ledger; guarantees remain to be verified.

## 10. Placement and independent lifetimes

```mermaid
flowchart TD
    T["Target: incorporated work belongs here"]
    CN["Contribution: work performed / recorded here"]
    CO["Coordination: planning and operational records"]
    PD["Configured physical destinations"]
    T --> PD
    CN --> PD
    CO --> PD
```

*Figure 13. Logical roles may coincide or be distributed; roles are contextual.*

Switchyard distinguishes target, contribution and coordination destinations. A single branch may serve all roles; parallel runners may converge through intermediate incorporation. Do not assume a fourth role or dedicated storage. Execution topology, placement and storage mechanism vary independently. Router/finder resolves location, not authority.

User-managed placement reconfiguration is sufficient where supported: transparent configured destinations, intelligible missing/inaccessible diagnostics, no silent competing records. Do not invent automated relocation, historical-route search or speculative migration lifecycle. Existing supported upgrade and recovery guarantees remain binding until explicitly changed.

Preserve independent lifetimes of undertaking, environment, contribution, evidence and dependencies. Partial cross-destination success must be intelligible; retries must not silently duplicate or overwrite independent work. No distributed transaction, saga or reconciliation daemon is prescribed.

## 11. Design desiderata and invariants

Carry forward the existing design aids; these are not compulsory implementation features or compliance checklists. D01–D27 are consolidated below from prior discussion.

| Range | Design desiderata |
|---|---|
| D01–D07 | Proportionate coordination; independent lifetimes; autonomy; asynchronous work; execution independence; contribution independence; semantic integrity. |
| D08–D14 | Non-interference; practicable recoverability; dependency continuity; contextual governance; composability; intelligibility; evolutionary adaptability. |
| D15–D20 | Placement independence; storage independence; topological flexibility; mechanical transparency; review signal preservation; bounded accommodation. |
| D21–D24 | Incremental coherence; decomposition independence; selective concurrency; proportionate orchestration. |
| D25–D27 | Recipe independence; independent planning/orchestration/durability; context separation independent of physical topology. |

### Eight semantic invariants

I01 termination is not fulfilment; I02 production is not acceptance; I03 acceptance is not incorporation; I04 incorporation is not retirement permission; I05 retirement does not extinguish dependencies; I06 historical evidence is not current applicability; I07 technical capability is not authority; I08 no silent reversal of independent changes.

The new abstraction strengthens these invariants rather than replacing them. Do not turn each distinction into a compulsory entity, event or state.

## 12. Scenario coverage

| Journey | Essential behaviour |
|---|---|
| UJ01–03 | Simple individual work without scaffolding; parallel contributions; shared collaboration without mandatory isolation. |
| UJ04–06 | Concurrent incorporation protects unrelated work; contradictory research can both be valid; alternative selection distinct from successful assignment. |
| UJ07–09 | Continue after resource retirement; interrupted incorporation and recovery; dependency disruption and permitted substitution. |
| UJ10–12 | Asynchronous authorised decision referral; end without fulfilment; changed expectations with proportionate reassessment. |
| UJ13–15 | Separate product/coordination records; non-VCS coordination; alternative execution arrangements. |
| UJ16–17 | User-managed placement reconfiguration; intelligible partial success across destinations. |

### New candidate scenarios from today

Direct editorial correction without Mission scaffolding; structured writing with recipe; human-led orchestration of same packages; autonomous dispatcher without predefined recipe; progressive elaboration without restart; interrupted attempt followed by reassignment; contextual governance constraining recipe and direct invocation; research finding triggering authorised decision or referral; repeated practice codified as reusable recipe.

Preserve full existing journey acceptance criteria in Wayfinder; this summary is not a replacement for them. Challenge whether each scenario is necessary, sufficient and technology-neutral. Include failure and uncertainty, not merely happy paths.

## 13. Formalisation review

Reconcile existing domain descriptions, glossary, structural diagrams, capability maps and semantic exchanges. Preserve distinctions between problem domains, bounded contexts, logical responsibilities, capabilities and deployed services. Do not infer a service from a box in a diagram.

### Review criteria

Check that Git is not the purpose; boundaries and lifetimes are independent; scenarios avoid irrelevant mandatory machinery; facts, assessments, decisions and outcomes remain distinct; dependency continuity is preserved; interruption/refusal/recovery are intelligible; Charter and organisation authority are explicit; contracts specify intent, responsibility, guarantees and uncertainty; existing capability mapping is not presumed; open questions do not become speculative implementation.

### Outstanding questions

Dependency meaning and substitution; contribution identity and external references; fulfilment determination and authority; incorporation and reconciliation; disposition and recovery; semantic commands, queries, responses, events and notifications; current-state and history guarantees; minimum durable information under applicable governance. Formalise known design now while retaining these as open.

### Source references

Wayfinder: [an external knowledge store] page

Terminology: [an external knowledge store] page

Actual Projects: [an external knowledge store] page

Emerging Patterns: [an external knowledge store] page

Legacy / Switchyard: [an external knowledge store] page

## 14. Evolutionary assessment comes next

```mermaid
flowchart TD
    UK["Untangled Kitty: formalise and challenge design"]
    RW["Reviewed Wayfinder reference"]
    HT["Hidden Treasure: bounded capability assessment"]
    ES["Evidence-informed evolutionary slices"]
    UK --> RW
    RW --> HT
    HT -- "counterevidence / refinements" --> RW
    HT --> ES
```

*Figure 14. Sequential authorisation, iterative learning.*

Hidden Treasure is deliberately not commissioned by this debrief. Once the design is captured and reviewed, assess pinned Core, Charter, Events and related repositories against it. Reuse Independent Lives, Crime Scene, Excavation and Switchyard evidence; avoid duplicating active Legacy work.

Hypothesis: much original conceptual thinking and many mechanics are already useful; unclear boundaries and local optimisation may have degraded their composition. Seek corroboration and counterexamples, genuine missing capabilities and design omissions. Distinguish missing interface from missing capability, semantic duplication from implementation similarity, existing mechanism from qualified guarantee.

Classify alternatives retain, adapt, compose, extract, replace, introduce or retire. Preserve knowledge and guarantees, not code volume. No reuse quota, deletion target, rewrite presumption, release interference or new broad forensic programme. Legacy and successor may converge, but convergence is an evidence-informed possibility, not a mandate.

## Transcription notes

- Section headings are written "1. The operational context" where the PDF has "1 | The operational context".
- Figure 1: the dashed lines from Applicable Charter run close together; they are read as ending at Operational coordination, Mission Type, Work Package, Actor / role / profile / authority, Execution attempt and Result, and the line from Applicable Charter to Objective is read as solid.
- Figure 2: the three lower nodes are labelled only "C", "W" and "X" in the PDF; the words "coordination", "work" and "execution" are the labels of the edges leading to them.
- Figure 6: the label "partial result / recovery context" is read as belonging to the dashed line from Attempt A to Attempt B; the solid line from Stable Work Package to Attempt B crosses the same label.
- Figure 14: between "Reviewed Wayfinder reference" and "Hidden Treasure" the PDF shows arrowheads in both directions on what appears to be one or two overlapping solid lines, labelled "counterevidence / refinements"; it is redrawn as a downward edge and a labelled return edge, and whether the return line is dashed could not be determined.
- Colour in the PDF's figures (green, orange and lilac node fills) is not reproduced.
