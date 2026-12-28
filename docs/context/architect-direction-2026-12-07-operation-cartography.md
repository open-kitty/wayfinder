---
title: Operation Cartography commission and design handover
description: The Architect's commission of 2026-12-07 to elaborate the domain architecture, with the design handover and the candidate structural diagram.
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, domain-architecture, operation-cartography]
authors:
  - The Architect
related:
  - context/founding-sources
  - architecture/domain
  - context/strategic-domain-proposal
  - operations/ways-of-working
---

# Operation Cartography commission and design handover

> [!NOTE]
> **Source record.** The document "Operation Cartography — Domain architecture
> elaboration", given by the Architect on 7 December 2026 to the agent session
> that prepared the [domain architecture pages](../architecture/domain/README.md).
> It names the Architect as commissioner, and the Architect and an adviser as
> design contributors. The Architect has since stated ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)) that the advisers'
> designations are not pertinent to Wayfinder; they are replaced by neutral
> phrases in square brackets, marked in place. The text is otherwise
> unchanged, except that:
>
> - lines that stand alone as titles are headings;
> - the three tables, supplied with `|` separators, are set as Markdown tables;
> - the two diagrams, supplied as Mermaid source, are in code fences;
> - the illustrative file tree is in a code fence.
>
> The [diagram](#the-diagram-supplied-with-the-handover) at the foot of the
> page was sent separately by the Architect during the same session, with the
> words "related diagram, for recreating ( mermaid / plantUML )".
>
> The handover distinguishes what the Architect has confirmed from what is
> candidate, hypothesis or open; the record keeps those words. It is a
> direction and a design handover, not an accepted decision record, and it
> ratifies nothing. This page is not edited to track later decisions.

> [!NOTE]
> **Repointed on 16 December 2026** (this note added on 28 December 2026).
> When the repositories moved to the `open-kitty` organisation, references to
> the `spec-kitty` organisation inside the quoted text were changed to
> `open-kitty`, in commit `73e3063`
> ([changelog](../changelog/2026-12-16-open-kitty-org-move.md)). Where the text
> now reads `open-kitty` in a repository reference or address, it read
> `spec-kitty` before. That commit changed nothing else in the quoted text.

## Operation Cartography — Domain architecture elaboration

Commissioned by: Architect
Design contributors: Architect and [an adviser]
Date: 7 December 2026
Repository: open-kitty/wayfinder
Nature of undertaking: Architectural documentation and conceptual elaboration

### 1. Objective

Extend Wayfinder's intended architecture documentation to reflect the latest domain design conversations.

Produce a coherent domain-level structural view and individual domain breakdown documents describing boundaries, roles, responsibilities, and incoming and outgoing events and notifications.

Preserve established architectural decisions, incorporate newly confirmed semantic distinctions, and make unresolved questions visible for subsequent design conversations.

This is not an implementation undertaking.

### 2. Sources and working agreements

Consult:

- Wayfinder's ratified ways of working.
- Existing domain decomposition and domain language documentation.
- Existing glossary, coordination semantics, and bounded-context canvases.
- Architectural principles, quality attributes, invariants, and accepted ADRs.
- Previous Architect directions and interview records.
- The Chain of Accountability: https://patterns.sddevelopment.be/concepts/chain_of_accountability/
- The design handover below.

The latest explicit Architect directions take precedence over conflicting exploratory positions. Preserve historical provenance.

Do not treat existing implementation structures as defining the intended domain architecture.

### 3. Design handover

#### 3.1 Intent, objectives and undertakings

The Architect has confirmed the following semantic distinctions:

| Concept | Meaning |
|---|---|
| Goal | A statement of desired direction. |
| Objective | A more tangible, measurable target to reach. |
| Mission | An undertaking to which we have committed in pursuit of an Objective. |
| Mission type | A reusable definition of how an undertaking may be conducted. |

Measurability need not imply numerical measurement. A verifiable condition or capability may constitute a measurable target. This is a design interpretation to preserve for discussion.

An Objective precedes the undertaking commissioned to pursue it. One Objective may motivate multiple Missions.

A Mission comes into existence through commitment to pursuing its objective, not merely through considering possible work.

Commissioning and commencement need not coincide.

#### 3.2 Mission Proposal and Commissioning

Mission Proposal is useful candidate domain vocabulary:

A proposed undertaking in pursuit of an Objective, without an established commitment to undertake it.

The Architect explicitly does not consider a modelled Mission Proposal entity necessary at present.

In particular, it does not belong in the Charter Service domain. If future needs warrant modelling it, the organisational or coordination domain may be an appropriate home.

Do not introduce a mandatory proposal stage.

Commissioning is candidate vocabulary for establishing an authorised commitment to undertake a Mission.

A declined proposal is not a cancelled Mission. A deferred proposal is not a suspended Mission.

The distinction between commissioning and assignment remains open for elaboration. The current hypothesis is that commitment to an undertaking can exist before responsibility for its execution is assigned.

#### 3.3 Research and planning Missions

Research and planning are genuine undertakings with objectives of their own.

A research Mission may investigate whether or how to pursue a broader Goal. A planning Mission may establish a viable approach to an Objective.

Commitment to exploration is not commitment to the explored course of action.

Research may produce findings, alternatives, recommendations and Mission Proposals without commissioning the proposed undertakings.

A research Mission can fulfil its own objective by demonstrating that the originally contemplated course of action is unsuitable.

Do not introduce special-case Mission semantics for research or planning.

#### 3.4 Strategic coordination

The Architect explicitly confirms that strategic coordination is distinct from operational coordination.

Strategic coordination concerns:

- Establishing and revising Goals and Objectives.
- Considering alternative undertakings.
- Determining priorities and relationships between undertakings.
- Deciding which undertakings to commission.
- Evaluating broader achievement and realised effects.

Existing realisations include epics and features in issue trackers, planning documents, and arguably parts of Wayfinder.

These are mechanisms supporting the concern, not its defining concepts.

Strategic coordination does not require a new portfolio management system.

#### 3.5 Operational coordination

Operational coordination concerns committed undertakings.

Its responsibilities include:

- Mission coordination and lifecycle progression.
- Work decomposition and recursive undertakings.
- Dependencies between units of work.
- Coordination of assignments and execution requests.
- Evaluation of evidence against progression requirements.
- Coordination of fulfilment.

The Mission Engine is principally concerned with operational coordination.

Commissioning is a candidate semantic entry boundary for the Mission Engine. The precise collaboration contract and allocation of commissioning responsibilities remain open.

Preserve the established distinction:

Termination is a property of the lifecycle. Fulfilment is a property of the undertaking relative to its objective and applicable acceptance conditions.

A terminal child Mission does not automatically establish fulfilment of its parent work package.

#### 3.6 Organisational domain

The Architect describes the organisational domain as a fleshed-out representation of the Chain of Accountability.

Its concern is establishing:

- Who owns what, and to what degree.
- Who is responsible and accountable for particular concerns.
- Which decisions may be delegated.
- The scope and limitations of delegated decision rights.
- Which decisions require referral to a human authority holder.
- Which humans, organisational capabilities, agents or conventional systems are responsible.
- Appropriate escalation and consultation relationships.

RACI and RAPID are illustrative approaches, not prescribed representations.

The organisational domain is richer than an organisational chart or access-control model.

Preserve distinctions between:

- Role and role holder.
- Responsibility and accountability.
- Competency and assignment.
- Decision authority and technical permission.
- Delegation and assistance.
- Operational autonomy and authority holder involvement.

Autonomy is not authority. Oversight is not delegation. Assistance is not a transfer of authority.

The organisational domain is orthogonal to Charter and coordination concerns.

#### 3.7 Charter domain

Charter concerns applicable ways of working, governance, and reusable definitions of how work may be conducted.

It should remain independently useful to humans, agents and conventional systems, without requiring the adoption of a particular execution harness or the Mission Engine.

Relevant concerns include:

- Charter offerings and packs.
- Composition, legitimate adoption, activation and contextual resolution.
- Rules, guidelines, practices, procedures and paradigms.
- Roles as requested by reusable work definitions.
- Mission types, lifecycle definitions, guards and assets.
- Values, creeds and lexicons.

Do not assume that Charter owns actual organisational topology or the allocation of decision rights to individual participants.

Candidate collaboration distinction:

Charter may prescribe that a particular decision requires architectural approval. The organisational domain determines who holds the applicable architectural authority.

Operational coordination encounters situations requiring the exercise of that authority.

Pack hierarchy need not mirror organisational hierarchy.

[A separate,] independent Charter alignment undertaking remains separate. Do not duplicate its implementation or capability investigations.

### 4. Chain of Accountability correlation

The Architect's published Chain of Accountability provides a conceptual reference for organisational responsibility.

The source distinguishes seven components:

Goal, Strategy, Tactics, Execution, Result, Rollout and Follow-up.

These contribute to an organisational effect that may or may not advance the original goal.

Organisational capabilities are mapped to these components through three relationships:

- Accountable for.
- Influences.
- Impacted by.

Capabilities can be realised through people, processes and technology independently of a particular organisational structure.

The following diagram is our exploratory correlation with the emerging domain architecture. It is not the original source diagram or a prescribed lifecycle.

```mermaid
flowchart TD
    subgraph S["Strategic concerns"]
        G[Goal] --> ST[Strategy]
    end

    subgraph O["Operational concerns"]
        T[Tactics] --> E[Execution] --> R[Result]
    end

    subgraph V["Value realisation"]
        RO[Rollout] --> F[Follow-up]
    end

    ST --> T
    R --> RO
    F --> EF[Effect]
    EF -. informs assessment .-> G

    C["Organisational capabilities:
    Accountable for / Influences / Impacted by"]

    C -.- G
    C -.- ST
    C -.- T
    C -.- E
    C -.- R
    C -.- RO
    C -.- F
```

The groupings do not establish exclusive semantic ownership.

A Mission may concern strategy, tactics, execution, rollout, follow-up, or evaluation.

Completing work, delivering results, realising value, and sustaining value are distinct concerns.

Preserve the original source terminology while distinguishing Wayfinder's newer Goal and Objective definitions.

### 5. Initial domain structural view

Use the following as a starting point, not a complete or ratified domain decomposition.

```mermaid
flowchart TD
    ORG["Organisational domain
    Accountability and decision rights"]

    CH["Charter domain
    Applicable ways of working"]

    S["Strategic coordination
    Goals, objectives, priorities,
    selection and commissioning"]

    O["Operational coordination
    Committed undertakings,
    progression and fulfilment"]

    ORG -->|Responsibility and authority| S
    ORG -->|Responsibility and authority| O

    CH -->|Applicable guidance| S
    CH -->|Applicable guidance| O

    S -->|Commissioned undertakings| O
    O -->|Outcomes and fulfilment evidence| S
```

Retain and reconcile the existing concerns of collaborative execution, work context, operational awareness, and generic capabilities.

Reconcile the existing Work Definition and Governance candidate subdomains with the emerging Charter and organisational distinctions.

Do not assume a one-to-one correspondence between problem domains, bounded contexts, logical responsibilities, and deployed components.

### 6. Requested documentation structure

Use existing repository conventions and navigation. The following structure is illustrative:

```text
docs/
  context/
    glossary.md
  architecture/
    domain/
      README.md
      decomposition.md
      domain-language.md
      strategic-coordination.md
      operational-coordination.md
      organisational-domain.md
      charter-domain.md
      collaborative-execution.md
      work-context.md
      operational-awareness.md
      generic-capabilities.md
    contexts/
      ...
```

Prefer one authoritative home per concern. Reuse or relocate existing material where appropriate, rather than introducing competing definitions.

Preserve published navigation and links when relocating documents.

### 7. Individual domain breakdowns

Create a consistent, lightweight document structure for each identified domain.

Each domain document should contain:

#### Purpose and scope

Explain the problem-space concern and why it exists independently of implementation.

#### Boundaries

Describe included and excluded concerns, neighbouring domains, and unresolved semantic boundaries.

#### Ubiquitous language

Identify relevant concepts and link to authoritative glossary definitions.

Do not create a second glossary.

#### Roles

Identify domain-relevant roles and their meaning.

Distinguish roles from participants, profiles, authority holders, reader personas, and implementation components.

#### Responsibilities

Describe what the domain must accomplish, what decisions it concerns, and which guarantees are relevant.

Distinguish semantic responsibility from physical data ownership and deployment allocation.

#### Incoming events and notifications

Describe meaningful occurrences originating outside the domain that it needs to know about.

Identify candidate origins, semantic meaning, relevance, and any resulting obligations or decisions.

#### Outgoing events and notifications

Describe meaningful occurrences within the domain that other participants or domains may need to know about.

Identify potential consumers, meaning, and the authority represented by the information.

#### Collaboration and decision boundaries

Describe requests, decisions, information exchanges and authority relationships with neighbouring domains.

#### Examples and scenarios

Provide concrete illustrations, including examples outside software development.

#### Open questions

Record unresolved decisions, alternatives and assumptions without silently resolving them.

#### Traceability

Link to relevant Architect directions, source material, architectural expectations and existing decisions.

### 8. Initial collaboration catalogue

The following are candidate semantic exchanges for investigation. They are not approved event names, schemas or transport contracts.

| Domain | Candidate incoming information | Candidate outgoing information |
|---|---|---|
| Strategic coordination | Mission outcomes, fulfilment evidence, realised effects, changed constraints | Objective changes, commissioning decisions, priority changes |
| Operational coordination | Commissioned undertaking, execution outcomes, applicable governance changes, authorised interventions | Progression facts, impediments, Mission outcomes, fulfilment assessments |
| Organisational | Changes in organisational responsibility, delegation decisions, escalation requests | Responsibility allocations, authority changes, delegation or escalation decisions |
| Charter | Changes to adopted governance, offering revisions, contextual guidance requests | Applicable guidance, definition revisions, governance changes, resolution diagnostics |
| Collaborative execution | Assignments, execution requests, applicable guidance | Execution outcomes, contributions, observations |
| Work context | Resource requirements, contribution references, contextual changes | Resource availability, contextual information, artefact changes |
| Operational awareness | Progression facts, execution observations, evidence, impediments | Readouts, relevant notifications, attention requests |

Distinguish:

- A request to perform work.
- A request for a decision.
- An authorised decision.
- A fact about something that has occurred.
- A notification communicating relevant information.

Do not assume all information exchanges require asynchronous events.

Notifications do not themselves confer decision authority.

For each proposed exchange, establish its semantic producer, interested consumers, meaning, and whether it is a request, fact, decision or notification.

Where ownership or necessity is uncertain, mark it as such.

### 9. Cross-domain scenario for validation

Use our current Charter extraction undertaking as an illustrative scenario.

Goal: extract Charter Service into a self-contained, consistent domain system.

Candidate objectives include:

- Independent operation of Charter.
- Faithful representation of agreed ways of working.
- Independent consumption of applicable guidance.

Strategic coordination establishes objectives and selects appropriate undertakings.

The organisational domain establishes the Architect's decision authority and the scope of delegated responsibilities.

Charter supplies applicable research and documentation practices.

Operational coordination coordinates a commissioned research Mission.

Collaborative execution produces findings and recommendations.

Operational awareness makes progress and relevant evidence intelligible.

The research outcome informs strategic coordination without automatically commissioning implementation.

Also validate the domain distinctions using a non-software example, such as improving workplace safety.

### 10. Guardrails

- Do not implement new capabilities.
- Do not create a mandatory Mission Proposal entity.
- Do not expand Charter into organisational or portfolio management.
- Do not introduce new lifecycle states or event schemas.
- Do not infer mandatory service boundaries.
- Do not modify the Legacy release commitments.
- Do not commence CLI integration.
- Do not reinterpret Architect-confirmed definitions to fit existing implementations.
- Do not silently ratify exploratory proposals.
- Do not introduce additional process merely to document the design.

### 11. Deliverables and review

Prepare a draft PR containing:

1. Reconciled domain decomposition and editable structural diagram.
2. Individual domain breakdown documents.
3. Chain of Accountability correlation and source attribution.
4. Updated glossary with confirmed and candidate terminology distinguished.
5. Candidate cross-domain collaboration catalogue.
6. Reconciliation notes identifying retained, refined, relocated and unresolved concepts.
7. A concise set of questions requiring Architect judgement.

Ensure the documentation site renders correctly, navigation works, and existing documentation validation passes.

Review for semantic coherence, intelligibility, orthogonality, independent utility and proportionality.

Return the draft for joint Architect and [adviser] review.

Do not merge or ratify it independently.

The objective is to make the emerging design intelligible and useful for our next design conversations, not to manufacture premature certainty.

## The diagram supplied with the handover

Sent by the Architect during the session, for recreation as an editable
diagram. Capture metadata is removed from the image file; the picture is
unchanged. Its caption, part of the image, reads: "Candidate domain-level
structural view. Relationships represent conceptual collaboration, not runtime
dependencies. Additional concerns remain subject to reconciliation."

![Candidate domain-level structural view: the organisational and Charter domains above strategic and operational coordination, within collaborative work coordination, with the additional existing domain concerns below](./assets/cartography/candidate-domain-structural-view.jpg)

The editable recreation is on the
[domain architecture](../architecture/domain/README.md#the-structural-view)
page.
