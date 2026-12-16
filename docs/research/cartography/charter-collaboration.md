---
title: Charter's collaboration contracts
description: What Charter's neighbours contribute and may rely on, candidate inbound and outbound exchanges, and six material interactions with editable diagrams.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, historical-record, domain-architecture, charter, collaboration, semantic-contract]
audience:
  - profile: architect
    guidance_text: The proposed reconciliations and the new exchanges X-36 to X-50 are for your review. Who holds each authority is deliberately left to the organisational domain.
  - profile: software-engineer
    guidance_text: These are meanings and responsibilities, not endpoints, schemas or deployment interfaces. No row here is an event name.
  - profile: kitty-maintainer
    guidance_text: Check what your component is thought to contribute or rely on, and where the existing Charter service is cited as evidence.
  - profile: innocent-bystander
    guidance_text: Each section says what one party asks of another, who decides, and what nobody has yet settled.
related:
  - research
  - architecture/domain/charter-domain
  - architecture/domain/collaboration-catalogue
  - research/cartography/interaction-semantics
  - research/cartography/charter-scenarios
  - research/cartography/behavioural-influence
  - architecture/domain/organisational-domain
  - ref: context/architect-direction-2026-12-08-charter-cartography
    note: The commission whose work package F this page elaborates.
---

# Charter's collaboration contracts

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> the [Charter
> domain](../../architecture/domain/charter-domain.md#collaboration) and the
> [collaboration view and
> catalogue](../../architecture/domain/collaboration-catalogue.md). Only this
> note, the frontmatter and link targets have changed, and the pages it links
> to have been rewritten since.

What the [Charter domain](../../architecture/domain/charter-domain.md) and its neighbours contribute
to one another, what each may rely on, and how six material interactions are
meant to work.

*View: domain decomposition.*

Standing: the neighbours and the kinds of exchange are the commission's
([section 8](../../context/architect-direction-2026-12-08-charter-cartography.md#8-work-package-f--semantic-collaboration-contracts)).
The contributions, the new exchanges and the interaction tables are
**proposed here**, from the 8 December direction and the transfer archive,
with each source's standing marked. Nothing is ratified.

These are **semantic collaboration contracts, not REST endpoints, event
schemas or deployment interfaces**. **Decision authority is not derived from
message transport, component ownership or technical permission.** Who holds
an authority is always the [organisational domain](../../architecture/domain/organisational-domain.md)'s
to say.

## What each neighbour contributes and may rely on

The design adviser's summary (**Proposed interpretation**, following the
8 December direction): "Organisation supplies authority/context; Charter
supplies ways of working and selection support; coordination/execution apply
them" (transfer archive, `sources/wayfinder.md` § Values, Creeds and
relationships).

| Neighbour | Contributes to Charter | May rely on Charter for | Exchanges | Standing |
|---|---|---|---|---|
| Organisational responsibilities and authority | Who may select, activate, declare values, grant exceptions and decide referrals; organisational context. Possibly value declarations (ownership open). | Naming the *kind* of authority a rule requires, never the holder. "Charter may prescribe required approval practices without owning the identity of the authority holder." | X-12, X-13, X-14, X-44, X-45, X-49 | Proposed interpretation (7 December); value ownership **Open** |
| Strategic coordination | Direction and commissioning; commissioning authority when a guard requires an investigation. | Guidance on how to plan and choose; reusable definitions; a guard's requirement that something be investigated. "A guard requiring commissioning must respect legitimate commissioning authority." | X-16, X-50 | Proposed interpretation (7 December) |
| Operational coordination | The undertaking's state and its definition in use; what a change means for work in flight. | Definitions, applicable guidance with expected adherence, and notice of governance and definition changes. | X-16, X-17, X-18, X-29 | Existing rows; adherence **proposed here** |
| Collaborative execution | Questions about what applies; requests for selection advice; preference answers; deviation accounts. | Applicable guidance, approach recommendations and explanations, with the discretion each leaves. Participants apply it with "fulfilment within delegated freedom". | X-16, X-29, X-38, X-41, X-42, X-43 | Proposed here; 7 December wording |
| Work context | The context a question is asked in; resources and artefacts that guidance refers to. | Lexicons and vocabulary: "Charter lexicons retain their own authority for applicable organisational/application-domain language" (transfer archive, `sources/wayfinder.md` § Strategic domain elaboration). | X-24, X-25 | Proposed interpretation (3 December) |
| Operational awareness | Observed conduct, signals and evidence for reassessment. "Signals do not inherently prescribe responses" ([behavioural influence](./behavioural-influence.md)). | Knowing what governance applied when, so that observation can be read against it. Whether events cite the governance applied is open. | X-22, X-27, X-28, X-47, X-40 | Proposed here; citation **Open** (Rosetta R4 F11) |

```mermaid
flowchart TB
    ORG["Organisational responsibilities and authority"]
    SC["Strategic coordination"]
    OC["Operational coordination"]
    CE["Collaborative execution"]
    WC["Work context"]
    OA["Operational awareness"]
    CH["Charter domain<br/>ways of working, selection support"]

    ORG -->|"who may decide, context"| CH
    CH -->|"kinds of authority required"| ORG
    CH -->|"guidance for planning, investigation required"| SC
    CH -->|"definitions, applicable guidance, changes"| OC
    CH -->|"applicable guidance, selection advice"| CE
    CE -->|"questions, answers, deviation accounts"| CH
    WC -->|"context of a question"| CH
    CH -->|"lexicons"| WC
    OA -->|"observed conduct, evidence"| CH
    CH -->|"what applied when"| OA
```

Candidate semantic relationships between domains, not runtime dependencies or
message flows. An arrow says what one domain contributes to another, not who
calls whom.

## Candidate interaction catalogue

Existing rows keep their identifiers from the
[collaboration catalogue](../../architecture/domain/collaboration-catalogue.md). New candidates are
X-36 to X-50, added there too. None is an archive-named event; each is
proposed here from archive wording. "In" and "Out" are relative to the
Charter domain.

### Commands: requests and authorised decisions

| Id | Exchange | In or out | From → to | Kind |
|---|---|---|---|---|
| X-44 | Charter selection decision | In | Whoever holds authority to select → Charter | Authorised decision. Selects and identifies a Charter; puts nothing in force. |
| X-30 | Change to adopted governance | In | Whoever holds authority over the governance in force → Charter | Authorised decision. Read here as activation or its change. |
| X-45 | Value or creed declaration | In | Owner open → Charter | Authorised decision (reading) |
| X-49 | Exception decision | Neither | Authority holder → participant; operational coordination | Authorised decision. Charter may be told, for provenance. |
| X-48 | Enforcement response | Neither | Whoever realises a guard or reviews → participant | Varies with the response: advice is a notification, a request for justification is a request for information, a referral is a request for a decision (X-10), a block is an enforced consequence. |
| X-50 | Investigation required by a guard | Neither | Whoever realises a guard → commissioning authority | Request for a decision, not a commission. |
| X-10 | Referral for a decision | Neither | Operational coordination → authority holder | Request for a decision |

### Queries and responses

| Id | Exchange | In or out | From → to | Kind |
|---|---|---|---|---|
| X-29 | Contextual guidance request | In | Any client → Charter | Request for information |
| X-16 | Applicable guidance | Out | Charter → whoever asked | Information in reply to X-29. **Proposed here:** it carries expected adherence and enforcement type. |
| X-42 | Selection advice request | In | Whoever selects → Charter | Request for information, at establishment or during work |
| X-36 | Interview definition | Out | Charter → whoever selects; interview facilitator | Information in reply to X-42 at establishment |
| X-43 | Preference answers | In | The person whose preferences they are → Charter | Information supplied by its owner, with provenance |
| X-37 | Candidate Charter | Out | Charter → whoever selects | Advice in reply to X-42 and X-43. Not in force. |
| X-38 | Approach recommendation | Out | Charter → whoever selects during work | Advice in reply to X-42 during work |
| X-39 | Tension explanation | Out | Charter → whoever selects or activates | Information, with X-37 or X-38 or on request |

### Domain events

| Id | Exchange | In or out | From → to | Kind |
|---|---|---|---|---|
| X-18 | Governance change | Out | Charter → coordination, execution, awareness | Fact about an authorised decision |
| X-17 | Definition revision | Out | Charter → operational coordination, pack users | Fact |
| X-31 | Offering revision | In | Pack authors → Charter | Fact |
| X-46 | Offering annotation | In | Offering authors or assessors → Charter | Fact about a claim: an impact assessment or relationship changed |
| X-41 | Deviation account | In, among others | Collaborative execution → operational awareness; Charter where reassessment needs it | Fact, with the participant's reason |
| X-47 | External verification evidence | In, among others | External actor or system → operational awareness; whoever enforces | Fact. An observation, not an obligation. |
| X-13 | Authority change | In | Organisational domain → every domain | Fact about an authorised decision |

### Notifications

| Id | Exchange | In or out | From → to | Kind |
|---|---|---|---|---|
| X-19 | Resolution diagnostics | Out | Charter → whoever asked; pack authors | Notification |
| X-40 | Reassessment notice | Out | Charter → whoever selected or activated; authority holder | Notification. A request for attention, not for a decision. |
| X-27, X-28 | Relevant notification; attention request | In, among others | Operational awareness → whoever it concerns | Notification |

### Attention and decisions

A request for attention asks someone to look. A request for a decision asks
someone entitled to decide. They are different exchanges and are not to be
merged: X-40 and X-28 ask for attention; X-10, X-50 and the referral form of
X-48 ask for a decision. A decision request should carry what the Airlock
testimony asked for, "enough context and trade-off descriptions TO ACTUALLY
MAKE A FUCKING CHOICE" ([assurance](../../architecture/assurance.md#the-airlock-problem)):
the intended guarantee, the authority, the alternatives and their
consequences, rather than incidental implementation dilemmas (the candidate
"semantic firewall"; transfer archive, `sources/legacy-remediation.md`
§ Proposed semantic firewall). Discretion needs the same care: guidance
should say *when* exercising discretion is appropriate, not merely that it
exists (commission).

### Observations and obligations

An observation says what was seen. An obligation says what must be done, and
rests on binding governance and authority. "An obligation to consider
information does not imply an obligation to follow its recommendation"; the
candidate principle is to "separate observation from obligation, and
obligation from the manner of its fulfilment" (transfer archive,
`sources/wayfinder.md` § Guides, signposts, signals and guards, 7 December).
X-22, X-41 and X-47 are observations. Applicable guidance (X-16) may express
an obligation; a recommendation (X-37, X-38) never does. The existing service
shows the failure: a cascade "stores targets as `selected`, so a suggestion
becomes binding and is indistinguishable" (evidence: First Light delivery
mapping, L7; transfer archive,
`sources/supporting/operation-first-light-delivery-mapping-v2.md`).

## Material interactions

Each table follows the commission's seven aspects. "Proposed here" marks a
reading of this page.

### Interview-assisted establishment

```mermaid
sequenceDiagram
    participant P as Whoever selects
    participant F as Interview facilitator
    participant C as Charter domain
    participant A as Authority holder
    participant O as Organisational domain
    P->>C: Selection advice request (X-42)
    C-->>F: Interview definition (X-36)
    F->>P: Questions, explained
    P->>C: Preference answers, with provenance (X-43)
    C-->>P: Candidate Charter and tensions (X-37, X-39)
    O-->>A: Who may select here (X-12)
    Note over P,A: May be the same person
    A->>C: Charter selection decision (X-44)
    Note over C: Selected and identified, not in force
    A->>C: Activation (X-30)
    C-->>P: Governance change (X-18)
```

A candidate semantic sequence, not a required workflow: answers may be
revised, steps skipped, and nothing adopted.

| Aspect | What is proposed | Standing |
|---|---|---|
| Semantic purpose | Help an organisation or project establish a Charter that fits its intent, values and constraints. "The human expresses intent and preferences. The system proposes coherent governance. The human retains authority over its adoption." | Endorsed direction (3 December); Direction (8 December) |
| Initiating and receiving | Whoever selects initiates; Charter supplies questions and candidates; a facilitator, human or agent, may help; the authority holder decides. | Proposed here |
| Context and provenance | Offering, project context, organisational constraints and the answers, each with who gave it and how (operator, model-suggested and confirmed, default). The interview should elicit "intended benefit, acceptable enforcement cost, scope and discretion". | 3 December material; adviser's interpretation (8 December) |
| Authority and discretion | The person owns their answers; the facilitator "must not own its authoritative answers or adoption decisions"; "neither a score nor an interview response constitutes activation authority". | Endorsed direction (3 December); Proposed interpretation (8 December) |
| Expected guarantees | A candidate is inspectable without being in force; selection and activation are separate acts; unanswered questions stay unanswered. | Candidate (composition material, `CG-1` to `CG-10`) |
| Failure or uncertainty | Unanswered or conflicting answers stay visible in the candidate. No authority holder identified: nothing is selected. A recommendation the person cannot follow is an [Airlock](../../architecture/assurance.md#the-airlock-problem) failure. | Proposed here |
| Open design questions | Whether elicitation stands apart from composition (CQ-6); how a budget of points and a signed scale relate; whether lightweight optimisation helps or obscures. | **Open** |

### Contextual guidance resolution

```mermaid
sequenceDiagram
    participant P as Participant
    participant W as Work context
    participant C as Charter domain
    W-->>P: Contextual information (X-24)
    P->>C: Contextual guidance request (X-29)
    Note over C: Resolve the activation for this context
    C-->>P: Applicable guidance, with adherence and enforcement (X-16)
    C-->>P: Resolution diagnostics (X-19)
    Note over P: Decides within the discretion left
```

A candidate semantic sequence, not a call protocol; the answer may equally be
read from a page.

| Aspect | What is proposed | Standing |
|---|---|---|
| Semantic purpose | Say what applies to this work, here, now, and with what force. | Confirmed purpose ([interaction 2](./interaction-semantics.md#2-asking-what-applies)); force **proposed here** |
| Initiating and receiving | Any participant asks; Charter answers. | **Confirmed** (handover, 3.7; [interaction 2](./interaction-semantics.md#2-asking-what-applies)) |
| Context and provenance | The context of the question (organisation, project, undertaking, step, role); the source of each item and the activation it came from. | Context **Open**; provenance proposed on the [Charter domain](../../architecture/domain/charter-domain.md#responsibilities) |
| Authority and discretion | Charter determines what applies. It does not decide what the participant does. Expected adherence and enforcement type say how much discretion is left. | INV-02 **Candidate**; the rest proposed here |
| Expected guarantees | The answer distinguishes what binds from what advises, and says why each item applies. | Proposed here, taking up "Force of guidance" |
| Failure or uncertainty | No answer, or two: the diagnostics say why. Whether the participant may then proceed, stop or refer is not stated in any source. | **Open** |
| Open design questions | Whether "contextual activation" is a separate activation or this resolution; where expected adherence is carried. | **Open** |

### Operational selection during work

No separate diagram: it follows contextual resolution, with X-42 and X-38.

| Aspect | What is proposed | Standing |
|---|---|---|
| Semantic purpose | Help a participant choose among applicable approaches in the situation at hand, informed by values and creeds. Example: where extensibility is not valued, prefer empirical development over speculative abstraction. | Direction (8 December) |
| Initiating and receiving | Whoever selects during work asks; Charter recommends. | Proposed here |
| Context and provenance | Resolved values and creeds for the context, impact assessments, relationships, and the applicable guidance. | Direction (8 December) |
| Authority and discretion | The participant chooses within the discretion governance leaves. Values inform; they do not prohibit. Binding governance still binds. | Direction and endorsed candidate (8 December) |
| Expected guarantees | The recommendation is intelligible: trade-offs, uncertainty and applicable constraints. It is not authorisation. | Proposed interpretation (8 December) |
| Failure or uncertainty | Unknown impact is shown as unknown, not as neutral. Exclusive options are shown as exclusive. A recommendation that conflicts with binding governance yields to it. | Proposed here, from the adviser's refinements |
| Open design questions | Score semantics; additive effects; how much computation is worth its opacity. | **Open** |

### Governance or activation revision during ongoing work

```mermaid
sequenceDiagram
    participant PA as Pack authors
    participant C as Charter domain
    participant A as Authority holder
    participant OC as Operational coordination
    participant P as Participant
    PA->>C: Offering revision (X-31)
    C-->>A: Reassessment notice (X-40)
    alt Live adoption, the default reading
        Note over C: Revision applies as the governance decision says
    else Revision selected explicitly
        A->>C: Change to adopted governance (X-30)
    end
    C-->>OC: Governance change (X-18)
    C-->>P: Governance change (X-18)
    Note over OC,P: What work in flight must do is Open
```

A candidate semantic sequence showing two branches of the proposed
reconciliation; it does not settle which applies where.

| Aspect | What is proposed | Standing |
|---|---|---|
| Semantic purpose | Let ways of working evolve while work is under way, without losing what applied before. | Confirmed ([interaction 3](./interaction-semantics.md#3-governance-and-definitions-changing-under-work-in-flight)) |
| Initiating and receiving | Pack authors revise; the authority holder decides what revision is in force; Charter makes the change known; coordination interprets it for work in flight. | Proposed here |
| Context and provenance | Which revision, selection and activation applied when; what changed and why. | Direction (1 December): historical provenance is a capability beside live governance |
| Authority and discretion | "Revision selection is a governance concern, not merely a version-management operation." Live adoption is the default reading, not a universal property. | Commission; **Proposed reconciliation** on [evolution and applicability](../../architecture/domain/charter-domain.md#evolution-and-applicability) |
| Expected guarantees | Continuity of required guidance: what an undertaking relies on stays available, or is replaced or renegotiated. Earlier work is judged by what applied then. | Proposed here, from the archive's research vocabulary |
| Failure or uncertainty | A change arrives unnoticed: "Whole-artefact replacement has no upstream-change notice" (First Light, L2). A deactivation changed the next read at once, "38 directives before, 37 after" ([R4](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r4-resolution-integrity.md), F4). | Evidence |
| Open design questions | What a Mission under way must do; whether those who selected an earlier revision are told; who may grant transitions and exceptions ([D-07](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter), [D-13](../../plans/open-decisions.md#settled-earlier)). | **Open** |

### Observation, deviation and proportionate enforcement

```mermaid
flowchart TD
    G["Applicable guidance<br/>expected adherence, enforcement type"] --> C["Participant conduct"]
    C --> O["Observed conduct<br/>observation, external evidence"]
    C --> D["Deviation account<br/>with reason"]
    B["Binding policy and authority"] --> R
    O --> R{"Proportionate response<br/>scope, timing, authority, cost"}
    D --> R
    R --> N["No intervention"]
    R --> OB["Observation"]
    R --> AD["Advice"]
    R --> J["Justification"]
    R --> RF["Referral"]
    R --> BL["Blocking"]
    RF --> X["Decision or exception<br/>by the authority holder"]
```

Exploratory categories, not a ratified hierarchy or a required sequence; who
chooses the response for a given deviation is open.

| Aspect | What is proposed | Standing |
|---|---|---|
| Semantic purpose | Respond to a deviation in proportion to the importance, applicability and authority of the expectation. A deviation from preferred conduct does not by itself warrant blocking or retrospective remediation. | Direction (8 December 2026); the wording of the proportion test is an Endorsed candidate |
| Initiating and receiving | Charter expresses the expected adherence and the kind of response. A participant, an observer or an external system notices; whoever realises the guard or reviews responds; an authority holder decides referrals and exceptions. | **Proposed reconciliation** on [proportionate enforcement](../../architecture/domain/charter-domain.md#proportionate-enforcement) |
| Context and provenance | The guidance as it applied at the time; the observation and who made it; the participant's own account. Declared, interpreted, technically enforced and observed conduct are kept apart. | Proposed interpretation (8 December) |
| Authority and discretion | Actors keep discretion over remediation cost unless binding policy requires otherwise. Technical permission, for example a bypass, confers no authority. | Direction (8 December 2026) |
| Expected guarantees | An honest account of a deviation is a legitimate response, and is not penalised as non-compliance. "Never fabricate historical process evidence." | Proposed interpretation (8 December); [Charter scenarios](./charter-scenarios.md) |
| Failure or uncertainty | Advice read as blocking ("discretion collapse"); strict handling of cosmetic deviations while consequential ones pass ("enforcement inversion"). These are candidate research vocabulary ([glossary](../../context/glossary.md#enforcement-interaction)), not established findings. | Research hypothesis |
| Open design questions | Who chooses the response; whether a severity vocabulary is needed ("must / should / may", its remediation, and who may waive it, the coordinating agent's recommendation, not dispatched); how exceptions are recorded. | **Open** |

### External verification and enforcement

```mermaid
flowchart LR
    CH["Charter domain<br/>expresses the practice and expected adherence"] --> IG["Intended guarantee"]
    IG --> SG["Subject of guidance<br/>conduct or artefact"]
    EM["Enforcement mechanism<br/>infrastructure, external system, review"] -->|"constrains"| SG
    EP["Evidence provider"] -->|"shows"| IG
    RA["Responsible authority"] -->|"decides, waives, changes"| EM
    AJ["Actor exercising judgement"] -->|"weighs"| SG
    ORG["Organisational domain"] -->|"locates"| RA
```

The commission's six distinctions as conceptual relationships, not a
deployment view; any box may be a person, an external service or a setting.

| Aspect | What is proposed | Standing |
|---|---|---|
| Semantic purpose | Let a practice be met, checked or enforced outside the deliverable, by external actors, systems or infrastructure. | Direction (8 December) |
| Initiating and receiving | Charter says what is expected; an external provider supplies evidence or enforcement; operational awareness and whoever enforces read the evidence. | Proposed here |
| Context and provenance | Which external mechanism provides the guarantee, and on whose authority. The existing service cannot say "met by / defined in X outside Charter" (First Light, L5). | Evidence |
| Authority and discretion | The responsible authority is located by the organisational domain, not by who operates the mechanism. | Proposed here |
| Expected guarantees | Existing external guarantees are assessed before application-level mechanisms are added: "check existing protection before adding enforcement". | Direction (8 December); the Architect's direction, [source record](../../context/architect-direction-2026-12-08-purpose-before-proxy.md) ("Establish whether an existing actor, mechanism or boundary already provides the necessary protection.") |
| Failure or uncertainty | A check at a boundary or time that cannot protect the decision ("misplaced enforcement", for example a security scan run only nightly). A rewrite that changes a revision identifier voids an authorisation that names it. | Research vocabulary; witness evidence |
| Open design questions | Continuity of authorisation across non-material transformations: see below. | **Open** |

**A preserved discrepancy.** The coordinating agent's witness account
recommends "Authorise a tree or a `range-diff`-equivalent head" (transfer
archive, `sources/supporting/orchestrator-friction-analysis.md` § 6, recommendation 4,
"not dispatched"). The qualification function's record of 8 December says
"SHA authorisation remains in force pending explicit policy change; tree
equality alone insufficient" (transfer archive,
`sources/legacy-remediation.md` § 8 December — landing and assurance
checkpoint), and the archive's terminology
agrees: "Identical trees alone are insufficient." That is the
[recorded operational position](../../context/glossary.md#enforcement-interaction),
not ratified policy; the question is open
([DA-28](./questions.md#da-28-continuity-of-authorisation)).
The archive gives no reason why tree identity is insufficient, and none is
supplied here.

## Open questions

- **Selection and activation as exchanges.** X-30 combines adopting,
  activating and changing; X-44 separates selection. Whether activation needs
  its own exchange, apart from change, is open.
- **Who chooses an enforcement response** for a given deviation, and whether
  Charter is told of the response or the exception.
- **Value declarations.** Who produces X-45, and whether it is one exchange
  for organisational, project and profile values.
- **Reassessment.** What counts as a relevant change, and whether a
  reassessment notice ever obliges anyone.
- **Citation of governance.** Whether observations and outcomes cite the
  governance that applied when they occurred (Rosetta R4 F11).
- **Guard-required investigation.** Whether X-50 is a request for a decision
  or, under some governance, a commission in its own right.
- **Continuity of authorisation.** Under what conditions an authorisation
  survives a non-material transformation.

## Traceability

- [Commission of 2026-12-08](../../context/architect-direction-2026-12-08-charter-cartography.md), sections 6 and 8.
- Transfer archive (not published), `sources/wayfinder.md` § 8 December — Charter domain elaboration: value-informed selection; § Strategic versus operational coordination; § Guides, signposts, signals and guards.
- Transfer archive, `sources/supporting/charter-composition.md` (3 December), held in Wayfinder as the [composition proposal](../../context/charter-composition-proposal.md).
- Transfer archive, `sources/legacy-remediation.md` and `sources/supporting/orchestrator-friction-analysis.md` (the coordinating agent's witness account): evidence levels as recorded there.
- Transfer archive, `sources/supporting/operation-first-light-delivery-mapping-v2.md`: L2, L5, L7.
- [Operation Rosetta R4](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r4-resolution-integrity.md): F4, F11.
- [Collaboration catalogue](../../architecture/domain/collaboration-catalogue.md): existing rows and X-36 to X-50.
- [Interaction semantics](./interaction-semantics.md): interactions 2 and 3, which this page elaborates for Charter.
- [Charter domain](../../architecture/domain/charter-domain.md): the reconciliations referred to.
