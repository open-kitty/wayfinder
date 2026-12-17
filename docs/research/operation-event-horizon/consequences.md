---
okf_version: "0.2"
title: "Operation Event Horizon: arrangements, guarantees and alternatives"
description: "Diagrams of the existing and intended arrangements, how record integrity could be kept, alternatives, proposed refinements and decisions. All Candidate."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, events, core, charter, open-packs, lifecycle, alternatives, event-horizon]
related:
  - research/operation-event-horizon
  - research/operation-event-horizon/findings
  - research/operation-event-horizon/experiments
  - architecture/domain/decisions-and-operational-history
  - architecture/candidate-realisations
  - architecture/logical-architecture
  - adr/0006-component-contracts-and-semantic-authority
  - context/architect-disposition-2026-12-17-event-horizon
  - context/architect-disposition-2026-12-17-event-horizon-intended-architecture
  - architecture/domain/operational-coordination
---

# Arrangements, guarantees and alternatives

*Research advice, 17 December 2026. **Every proposal on this page is
Candidate.** Nothing here is a decision, and nothing here was built. The
diagrams are logical: they name who decides and who records, not
processes or transports. All three were rendered and inspected with
Mermaid 11.17 on 17 December 2026.*

Line numbers and paths cited here are at the
[revisions](./findings.md#revisions) on the findings page.

> [!NOTE]
> **Disposition, 17 December 2026**
> ([record](../../context/architect-disposition-2026-12-17-event-horizon.md)).
> This page is kept as written. Its "Candidate" labels were true when it
> was written; the table says what was then decided.
>
> | Put forward in section 7 | Disposition |
> |---|---|
> | D-1 lifecycle as part of a Mission Type | **Accepted**: a Mission Type specifies or references its Work Package lifecycle definitions; Mission-level and Work Package progression need not share a machine |
> | D-2 what admissibility may consult | **Decided**: Events answers for form and identity, attribution and provenance, ordering and correlation, and appropriate continuity; not for the legality of lifecycle transitions. This is the boundary of R-1, and it sets aside alternative D as a source of transition authority |
> | D-3 who states terminality and standing | **Decided in principle**: operational coordination determines legitimate progression and fulfilment; Events records; domain-aware projections may interpret records "using the applicable recorded definition or authoritative operational results" without becoming a competing authority. Which of the two a projection uses is not fixed |
> | D-4 a shared standing vocabulary | **Decided**: none is mandated. Completion, acceptance and cancellation "may remain meaningful" across definitions. The "shared standing" carried on a fact in section 3 and alternative C is therefore not required, and stays a Candidate |
> | D-5 override | **Decided**: an authorised decision, with attribution, authority, scope, rationale and evidence. Its representation is open |
> | D-6 derive the copies from the declared lifecycle | **Rejected as the direction.** The last paragraph of section 5 is not to be followed as written. Generated representations serving "a genuinely authoritative definition" are not precluded |
> | D-7 guidance for interim work | **Accepted**: remediation may continue; no further lifecycle-specific rules or compensating machinery |
> | D-8 Core's inconsistencies | **Referred** to Operation Saving Grace |
>
> **Later the same day**, an agreed design was relayed and confirmed
> ([record](../../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md)):
> **alternatives B and C of section 5 are adopted.** Mission-specific
> transition adjudication is to be removed from Events; a progression
> fact carries a reference to the executable definition; state names are
> open identifiers. Alternative D is ruled out ("runtime Charter lookup
> by Events for legality", "generated duplicate state machines"), as is a
> new service. Alternative A describes the interim only. The "shared
> standing" drawn on the fact in section 3 is not part of what was
> adopted. A future undertaking for definition-driven execution is on the
> [roadmap](../../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution).
>
> Still Candidate: alternatives A to E as implementation paths, the
> contents of a progression fact, the recording of refusals, and
> refinements R-4, R-5, R-8 and R-9. R-1, R-2, R-3, R-6 and R-7 were
> applied to their pages in the wording of the disposition, not in the
> wording proposed here. No implementation, release or further research
> is authorised.

## 1. The existing arrangement

What the [findings](./findings.md) and [experiments](./experiments.md)
show, for a Work Package transition on the released CLI.

```mermaid
flowchart TD
    subgraph OP["Open Packs"]
        MT["Mission Type<br/>linear step list"]
        LC["lifecycle kind<br/>one instance: Core's lanes, restated"]
    end
    subgraph CH["Charter"]
        CHV["validates both"]
        CHS["serves the Mission Type only"]
    end
    subgraph CORE["Core (one process)"]
        STEP["step-graph interpreter<br/>reads the definition"]
        WPM["wp_state: one hard-coded<br/>Work Package machine"]
        LOG[("status.events.jsonl")]
        VIEW["status.json (derived)"]
    end
    subgraph EVL["Events library (inside Core's process)"]
        ENUM["Lane enum<br/>'the lane authority'"]
        MIRROR["edge table<br/>'read-side mirror' of Core"]
        RED["reducer<br/>raises on an unknown lane"]
    end
    subgraph EVS["Events services (not on any released path)"]
        JW["write service<br/>LaneMachine 'ported from core'"]
        JR["read service<br/>lane-aware fold"]
    end
    subgraph PERF["Performer"]
        AG["Agent"]
    end

    MT --> CHV
    LC --> CHV
    CHV --> CHS
    MT -. "no field can name it" .-> LC
    CHS -. "not consumed by released Core" .-> STEP
    AG -- "next" --> STEP
    STEP -- "thin prompt" --> AG
    AG -- "transition request" --> WPM
    ENUM -- "vocabulary" --> WPM
    WPM -- "refuses, or appends" --> LOG
    WPM -. "copied by hand, pinned, parity-tested" .-> MIRROR
    WPM -. "ported" .-> JW
    LOG --> RED
    RED --> VIEW
    LOG -. "later adapter, unbound" .-> JW
    LOG -. "pinned at Core HEAD only" .-> JR
    LC -. "authored from wp_state, test-pinned" .- WPM
```

The Mission Type reaches the step interpreter and nothing else. The Work
Package machine takes no input from it.

## 2. The hypothesis loop, as sketched and as observed

The sketch in the [commission](./commission.md), with what was found at
each node. Solid edges were observed. Dashed edges are in the sketch and
were not observed.

```mermaid
flowchart TD
    P["Pack: Mission Type + FSM"]
    C["Charter"]
    I["Core FSM interpreter"]
    G["Native guidance"]
    A["Agent"]
    T["Legitimate transition request"]
    CR{{"Core's own machine<br/>FIRST REFUSAL"}}
    F["Agent uses --force<br/>(the tool's own override)"]
    REC[("Core records it:<br/>force: true, role: reviewer")]
    EC["Events client"]
    ES["Events service"]
    IR{{"Incumbent rules in the Events contract<br/>refuse the recorded event"}}
    X["Contradictory feedback"]
    R["Agent remediation"]
    W["Workarounds"]
    L["New liabilities in Core,<br/>the client and the service"]
    K["Liabilities already in the record:<br/>mirror, pin, parity corpus,<br/>wire-contract probe, 11-day silent rejection"]

    P -- "cannot bind the FSM<br/>to the Mission Type" --> C
    C -- "does not serve the FSM" --> I
    I -- "steps only" --> G
    G --> A
    A --> T
    T --> CR
    CR -- "names: no way through" --> A
    CR -- "edges: 'Illegal transition'" --> F
    F --> REC
    REC -- "probed in the library" --> IR
    REC -.-> EC
    EC -.-> ES
    ES -.-> IR
    IR -.-> X
    X -.-> R
    R -.-> W
    W -.-> L
    IR -- "historically: rejected at sync" --> K
    K -- "each fix adds a copy to keep agreed" --> CR
```

Two differences from the sketch matter for a decision:

1. The refusal is upstream of Events, and the definition never arrives
   to be refused.
2. The loop that is documented runs through **maintainers keeping copies
   agreed**. At run time, two agent trials produced no workaround in code
   or definitions. One of them, in the trial with the editor's
   expectation, compensated in the record: it translated the recipe's
   states into the incumbent's and kept the true ones in prose
   ([agent behaviour](./experiments.md#agent-behaviour)).

## 3. The intended arrangement (Candidate)

The commission's split, drawn for one transition. It is close to the
sequence already on
[candidate realisations](../../architecture/candidate-realisations.md);
what it adds is what the record does and does not consult.

```mermaid
sequenceDiagram
    participant PK as Pack author
    participant CH as Charter
    participant CO as Operational coordination
    participant HA as Harness adaptation
    participant PF as Performer
    participant OR as Organisational accountability
    participant EV as Events (record)
    participant RD as Any reader

    PK->>CH: Mission Type with its lifecycles, revision R
    CH-->>CO: applicable definition, identity and revision
    CO->>CO: record the definition consumed
    CO->>HA: guidance from the definition
    HA-->>PF: native form
    PF->>CO: request transition, with evidence
    CO->>CO: evaluate against definition R: edge, guards, evidence
    alt needs an authority coordination lacks
        CO->>OR: refer
        OR-->>CO: decision, attributable
    end
    alt legitimate
        CO->>EV: progression fact: subject, from, to, definition R, shared standing, actor
        EV->>EV: admissibility: identity, attribution, order, continuity of "from"
        EV-->>CO: accepted, or inadmissible (stale, duplicate, malformed)
    else not legitimate
        CO-->>PF: refused, with reason
        CO->>EV: refusal fact (changes no standing)
    end
    EV-->>RD: what occurred, with shared standing and the definition reference
```

The record never answers "may this Mission move from X to Y". It answers
"is this entry well-formed, attributable, new, and consistent with what I
already hold". Those are the first and second rows of the four questions
on [decisions and operational history](../../architecture/domain/decisions-and-operational-history.md),
kept apart.

## 4. Keeping the legitimate guarantees

For each guarantee the commission lists: what protects it today, and how
the intended split could protect it without the record holding a
lifecycle. The third column is Candidate throughout.

| Guarantee | Today | Under the intended split (Candidate) |
|---|---|---|
| **Event integrity and provenance** | Envelope validation, `event_id` dedup, byte-compare on replay, actor required. None of it depends on lane names (Events `SK/ordering.py:39-47`; `CC/application/write/ReplayClassifier.java:27-51`) | Unchanged. This is the part of Events' checking that is already lifecycle-neutral |
| **Historical definitions and revisions** | Not in any event: "No FSM definition, definition revision or digest field found in any payload" (sub-reader). Core rc9 does freeze the definition and its hash per run, for custom missions | The progression fact names the definition's identity and revision. ADR-0007 section 5 already states the principle: the definition an undertaking consumed "must remain distinguishable from subsequently applicable governance". Whether the record stores the definition or a reference to it is realisation |
| **Replay and state reconstruction** | The reducer knows the lanes: review rollback precedence and approval arbitration are coded by lane name (Events `SK/diary.py:1198-1239`) and it raises on an unknown one | Replay of *standing* needs only: subject, order, `from`/`to` as opaque tokens, and continuity. Lifecycle-specific readings (a review board, progress weights) become named projections that a reader applies when it knows the definition |
| **Concurrent transition requests** | A lock in Core; `STALE_FROM_LANE` in the write service (`CC/…/PipelineGuards.java:27-32`); `from_lane` continuity in the reducer | Continuity is a comparison of two tokens and needs no vocabulary. The record refuses or marks as conflicting an entry whose `from` is not what it holds. Which of two legitimate concurrent moves prevails where a recipe wants a rule (today: reviewer rollback wins) is the definition's to declare and coordination's to apply |
| **Terminal states and delayed events** | `TERMINAL_LANES = {done, canceled}` in three places; leaving one needs force | Terminality is one of the few meanings the [semantic floor](../../architecture/candidate-realisations.md#the-lifecycle-interpreter) fixes without a state name. Open choice, section 7 D-3: coordination states it on the fact, or the record reads it from the referenced definition. Either way a delayed entry after a terminal fact fails continuity and is kept as evidence, not applied |
| **Authorised overrides** | A boolean `force` with actor and reason. It bypasses edges and guards. Nobody's decision right is consulted, and identity is self-asserted | An override is a decision by someone entitled to make it: its own attributable fact, referring to the decision right. It does not turn an illegitimate transition into a legitimate one; it records that an authority set the rule aside. In the experiment, force was the only way to record *legitimate* work, which made every completion look like an override |
| **Actor authorisation** | Role inferred from the destination lane | Not the record's and not the lifecycle's: the organisational domain says who may, and coordination locates it (the third of the four questions) |
| **A rejected request, not shown as progress** | Nothing is recorded on refusal. On the force path the request is recorded *as* progress | A refusal is a fact of its own kind that changes no standing ([X-60](../../architecture/domain/collaboration-catalogue.md)). Whether the record keeps it is already [referred](../../plans/open-decisions.md#decision-point-semantics-and-event-admissibility) |
| **Generic consumption by independent systems** | A closed enum every consumer compiles against; a lane change is a major version. Events also keeps coarse projections, `SyncLaneV1`/`V2` (planned, doing, for_review, done[, approved]) (`SK/status.py:258-306`) | A consumer that does not know the recipe reads the *shared standing* carried beside the recipe's state name. Wayfinder already separates the two: "The meaning of standing is shared; a lifecycle is a recipe's" ([logical architecture](../../architecture/logical-architecture.md)). The sync projections show the idea is already practised, for one recipe |

What the table does not need: a new service, a shared validation
library, or a universal validator. The integrity checks that survive are
ones Events already performs. What leaves is the part that restates
Core's machine.

## 5. Evolutionary alternatives

All Candidate. They are not exclusive; B is contained in C.

| | Alternative | Removes the competing authority? | Main cost | Main risk |
|---|---|---|---|---|
| **A** | **Hold the present arrangement.** One lifecycle, mirrored; a new lifecycle is a coordinated major release. (This is also where an interim fix that only re-aligns the copies leaves things.) | No | None now. Every later lifecycle pays the ten-site, two-repository cost | The intended architecture stays unattainable, and each alignment fix adds to the parity machinery |
| **B** | **Opaque state names in the record.** Events stops gating on a lane enum and an edge table. It keeps envelope, identity, attribution, order and continuity. The software-development board (review rollback precedence, progress weights, sync lanes) becomes a named projection | Yes, for vocabulary and edges | A major version of Events; the read service's fold and its contract change; consumers on the closed enum adapt | Readers that relied on the record to have filtered illegal edges now see whatever coordination admitted. That is the intended allocation, and it must be said |
| **C** | **B, plus the fact carries its context**: definition identity and revision, the shared standing, terminality | Yes, and makes history and generic consumption work | A semantic contract for the progression fact, which Wayfinder has not yet described sufficiently (ADR-0005: "Do not require Core to conform to an intended Events contract that has not been sufficiently described") | Designing the shared standing set too early, or too software-shaped |
| **D** | **The record evaluates the declared lifecycle too**: Events reads the referenced definition and checks the edge | Partly. One definition, two interpreters | A second interpreter to keep agreed with the first: the present problem, moved from "two tables" to "two readings of one table" | Guards cannot be evaluated by the record at all (they need evidence and context), so it would check edges and trust coordination for the rest: defence in depth for the cheapest part only |
| **E** | **Leave Events off the transition path.** Coordination keeps its own log; Events receives facts afterwards, for those who want them | Yes, by absence | Little: it is what the released CLI already does | Without B, the library's enum and reducer still sit inside Core's process, so the lock stays |

**What has to come first, whatever is chosen.** The experiment's first
three failures are upstream of Events:

1. A Mission Type cannot name its Work Package lifecycle (Charter
   ADR-0050 item 9, `submachine`, unbuilt).
2. Charter does not serve lifecycles or guards (work-breakdown item 13,
   open).
3. Core's Work Package machine is not loaded from anything (Charter's
   work breakdown lists it for Core as C7 and C11).

Until those hold there is no second lifecycle for Events to be neutral
about. But they cannot be finished while the vocabulary is Events':
ADR-0050 decision 21 says so in terms, and step 8b shows a custom row
disabling the Mission. So the order that the evidence suggests is: decide
the authority; open the vocabulary on the read side (B) so that a second
lifecycle cannot break a reader; then bind, supply and interpret.

**On reducing the copies, independent of the above.** Even with one
lifecycle, six hand-aligned statements of it are a cost. The pack's
`work-package.lifecycle.yaml` is the only one in a declarative form that
Charter already validates. If any of the others were *derived* from it,
or checked against it, instead of each being authored from `wp_state.py`,
the direction of authority would already match the intent, with no change
of behaviour.

## 6. Proposed refinements to Wayfinder (Candidate)

None is applied in this pull request. Each names the page it would touch.

| # | Page | Refinement |
|---|---|---|
| R-1 | [Decisions and operational history](../../architecture/domain/decisions-and-operational-history.md), the four questions | Say what **event admissibility** may consult and what it may not. May: the entry's form, identity, attribution, order, and its continuity with what the record holds. May not: a recipe's set of states, its permitted moves, its guards, or what evidence a particular lifecycle wants. Those are domain legality, the second row. Today's implementation answers both rows in one validator, which is how the conflation looks in practice |
| R-2 | [Logical architecture](../../architecture/logical-architecture.md), the Operational record row | Add that the record treats a recipe's state names as opaque values, and that an entry about progression names the definition it was judged under |
| R-3 | [Collaboration catalogue](../../architecture/domain/collaboration-catalogue.md), X-04 "Change in where work stands" | State what the fact carries: the subject; the recipe's `from` and `to`; the shared standing; the definition's identity and revision; who decided. And that "was refused a move" is a separate fact that changes no standing |
| R-4 | [Candidate realisations](../../architecture/candidate-realisations.md), the boundary test | Widen it. Now: "A new Mission Type is introduced by configuration, and the interpreter is not modified." Proposed: nor is the keeper of the record, nor any reader of shared standing. The experiment fails the present test and would fail the wider one at more points |
| R-5 | [Candidate realisations](../../architecture/candidate-realisations.md), semantic floor | Name terminality and shared standing as the things a recipe must *declare* for each state, since they are what the record and generic readers need without knowing the name |
| R-6 | [Charter domain](../../architecture/domain/charter-domain.md) and [INV on applicable expectations](../../architecture/invariants.md) | The invariant already says lifecycle definitions "come from that Mission Type, which Charter holds and offers". Add that a Mission Type offered without the lifecycles it uses is an incomplete definition: supplying the steps and not the Work Package lifecycle is the gap found here |
| R-7 | [Organisational domain](../../architecture/domain/organisational-domain.md) | An override is a decision under a decision right, recorded as such. It is not a property of a transition request that the requester sets |
| R-8 | [Open decisions](../../plans/open-decisions.md#decision-point-semantics-and-event-admissibility) | Add the decisions of section 7 to the existing referral, and note that the referral's timing ("Before Events integration is taken up; not now") is affected: the vocabulary lock acts today, inside Core's process, with no integration |
| R-9 | [Observed implementation](../../architecture/observed-implementation.md) | Record the six statements of one lifecycle and the mutual attribution of authority between Core and Events, as observation |

## 7. Decisions for the Architect

| # | Decision | Why it is needed now | Options |
|---|---|---|---|
| D-1 | **Is a Work Package lifecycle part of a Mission Type's definition?** The 29 November direction and the glossary say lifecycles are configuration. The realised pack format has them as a separate kind that no Mission Type can reference | Everything else depends on it | Confirm, and treat the missing binding as a gap; or decide that the Work Package lifecycle is deliberately shared across types for now and only Mission-level steps vary |
| D-2 | **What may event admissibility consult?** (R-1) | It is the line between Events protecting its record and Events defining progression | The boundary of R-1; or a wider one that lets the record check declared edges (alternative D) |
| D-3 | **Who states terminality and shared standing on a fact:** coordination, per fact, or the record, by reading the referenced definition? | It decides whether Events ever reads a definition | Coordination asserts (Events stays definition-blind); the record reads (one more reader of definitions, no second validator); both |
| D-4 | **Is there a shared standing vocabulary, and whose is it?** Wayfinder says the meaning of standing is shared but does not list values | Generic consumers need it before the closed enum can go | Define a small set under operational coordination's authority; defer and let each consumer project |
| D-5 | **Override: a recorded decision, or a flag?** | Today the flag is the only route for a legitimate non-incumbent transition, and it misdescribes the work | R-7; or keep the flag and add a separate "legitimate under definition R" marker |
| D-6 | **Direction of derivation for the one lifecycle that exists.** Should Core's machine, the Events mirror and the Java port be derived from, or checked against, the pack's declared lifecycle, instead of the reverse? | A no-behaviour-change step that turns the authority round | Yes, as an early step; no, wait for the full design |
| D-7 | **Guidance for interim work on Events.** An interim remediation was commissioned elsewhere and was not assessed here | So that an interim fix does not read as ratification, and does not add a seventh copy | State that interim fixes may re-align copies and should not add lifecycle rules, new lane-named guards, or new consumers of the closed enum; or leave it to the lab |
| D-8 | **Two notions of Mission Type in Core**, and the mislabelled first step, found on the way | They are Core's, and belong to Operation Saving Grace | Refer to that operation; no architectural decision asked |

## 8. Remaining uncertainties

- Whether the write service behaves as its source reads. It was not run.
- What an agent does when a *service* contradicts Core. No such feedback
  could be produced.
- Whether opaque state names are enough for the read service's present
  consumers. Its dashboard contract fixes five Mission phases and nine
  display lanes (Events `contracts/mission-status/schemas/MissionPhase.yaml:17-25`);
  who reads it was not traced.
- Whether guards can be declared richly enough for a non-software recipe.
  The only guard implementations today are six built-ins named after
  Core's predicates, or an executable asset whose trust is undecided
  (Charter `service/packs/…/domain/BuiltinGuard.java:13-25`).
- How Mission-level and Work Package-level machines relate when both are
  declared. Core hard-codes the join at the step names `implement` and
  `review` (Core `src/runtime/next/runtime_bridge_decision_mapping.py:64-66`).
- The state of the interim remediation of `spec-kitty-events` issue 331.
