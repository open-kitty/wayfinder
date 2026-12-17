---
okf_version: "0.2"
title: "Operation Open Channel: findings"
description: "Responsibilities, scenarios, realised capability, authority, alternatives and questions on interoperability with external trackers. Evidence and candidates."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Explanation
tags: [research, interoperability, events, trackers, intake, correspondence, disclosure, open-channel]
related:
  - research/operation-open-channel-2026-12
  - research/operation-open-channel-2026-12/evidence
  - research/operation-open-channel-2026-12/commission
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/operational-awareness
  - architecture/domain/collaboration-catalogue
  - architecture/logical-architecture
  - architecture/invariants
  - adr/0007-core-executes-work-and-consumes-established-governance
---

# Operation Open Channel: findings

*Research evidence, 17 December 2026. Evidence and candidates for a design
session; not architecture and not a decision. One research session; three
sub-readers it started are not independent of it. Nothing was run,
changed or pushed in any other repository, and no external API was
called.*

**Question** ([commission](./commission.md)). How can independently
useful systems of work collaborate without becoming unnecessarily
responsible for one another's internal operation?

## Short answer

1. **The four working hypotheses hold as distinctions, and need two more.**
   Outbound telling, inbound acquisition, establishment and reconciliation
   are different things with different authorities. Two further things
   have to be kept apart from them: *recording a correspondence* (this
   undertaking relates to that ticket), which is neither acquisition nor
   reconciliation, and *publication as work*, where updating an external
   record is itself something an undertaking owes (section 2).
2. **Wayfinder already states most of the semantics, partly as decided
   direction and partly as candidates.** A notification
   confers no authority; a derived representation never competes with the
   authoritative one (INV-03); a tracker is a realisation of strategic
   coordination, not its model; Events is distinct from the transport
   that carries what it keeps; "told" and "kept" are different. What is
   missing is not a principle but the *allocation* of the outward-facing
   work, and one statement the founding dossier made and no page adopted:
   "External tracker mappings do not define the domain model" (section 3).
3. **Outbound, what is realised is keeping, not telling.** Events defines
   the occurrences a consumer would want, Core writes them to local
   append-only logs, mostly committed to git, and a loopback service
   streams a *projection* of one Mission's status. Nothing delivers an
   occurrence off the machine, and the package says transport is not its
   job. Decisions are kept but dropped from the only stream; a Mission's
   fulfilment and its external origin exist as types and are not produced
   at all (evidence E-3 to E-7).
4. **The hypothesis that execution stays independent of tracker
   availability holds**, provided the external party *reads* what was kept
   rather than being *pushed to* as part of a transition. Its legitimate
   counterexample is narrow: an undertaking whose fulfilment includes an
   external effect. That is ordinary work, performed and evidenced like
   any other, not infrastructure (section 5.5).
5. **Inbound, existing tools already retrieve.** Vendor CLIs and MCP
   servers for GitHub, Jira, Linear and Monday let a capable contributor
   read a ticket today. What they do not do, and what no tool can do, is
   establish an undertaking: that is an authorised decision. The gap in
   the ecosystem is small: a place to *record* the external origin as
   provenance. Both Events (`MissionOriginBound`) and Core (`origin_ticket`)
   declare one; neither is wired (section 6).
6. **Most correspondence needs a reference, not synchronisation.**
   Identity, reference, correspondence, provenance, authority, field
   ownership and reconciliation are seven different things. The incumbent
   tracker's ownership policies answer a real question (who is
   authoritative for which field), but the answer the architecture already
   gives (INV-03) makes most of its conflict machinery unnecessary outside
   deliberate two-way synchronisation (section 7).
7. **Permission is not authority, and disclosure is the sharpest open
   matter.** Occurrences carry decisions, rationale and context. Events
   declares a data tier that nothing enforces; Core's egress consent is
   project-wide and all or nothing (section 8).
8. **Candidate direction, for discussion only:** keep the ledger as the
   only thing the originating system owes; let independently useful
   adapters read it and own their own delivery; let contributors use
   existing external tools for intake under the authority they already
   have; reserve two-way synchronisation for undertakings that ask for it.
   A separately deployed interoperability system is not supported by any
   scenario examined (section 9).

The questions put to a design session are in
[section 11](#11-questions-requiring-an-architectural-decision).

## 1. How to read this page

| Marked | Means |
|---|---|
| **Decided** | Accepted direction in Wayfinder, with its record linked |
| *Evidence* | What a repository or a vendor's documentation shows, at a pinned revision or access date. Numbers E-*n* refer to the [evidence register](./evidence.md) |
| *Inference* | The research session's reading of the evidence |
| **Candidate** | A proposal for discussion. Not direction |

Role names follow
[open-kitty/wayfinder#51](https://github.com/open-kitty/wayfinder/pull/51).
"Core" is `open-kitty/spec-kitty`; "Events" is
`open-kitty/spec-kitty-events`; "the tracker" is the inherited
`spec-kitty-tracker` package, read only through what Core imports.

## 2. Problem-domain responsibilities

*Inference, from the commission's four hypotheses tested against the
scenarios of section 4.* Eight things recur. They are meanings, not
components; one actor or tool may do several.

| # | Responsibility | The question it answers | Holder of authority (Wayfinder where linked; otherwise inference) |
|---|---|---|---|
| R-1 | **Keeping occurrences** | What happened in this work, attributably? | The operational record keeps; the author owns the meaning ([logical architecture](../../architecture/logical-architecture.md#the-responsibilities)) |
| R-2 | **Telling interested parties** | Who has been told what happened? | No authority; telling confers none ([five things about history](../../architecture/domain/decisions-and-operational-history.md#five-things-about-history)) |
| R-3 | **Representing externally** | What does a Jira issue, a board or a status page say about this work? | The consumer that keeps the representation; it is derived (INV-03) |
| R-4 | **Acquiring external work information** | What does that ticket say, now? | None. Retrieval is a query |
| R-5 | **Establishing and commissioning** | Is there now a pursuit of this, and is work asked for? | Whoever is authorised to establish (X-02); "An Objective set by someone without the authority is a suggestion" ([catalogue](../../architecture/domain/collaboration-catalogue.md#1-establishing-an-undertaking)) |
| R-6 | **Recording correspondence and provenance** | Which external records does this work relate to, and where did it come from? | The record's keeper, for the fact that the relation was stated; the stater, for its meaning |
| R-7 | **Publication as owed work** | Has the external effect this undertaking promised been produced? | Whoever judges fulfilment ([answering for an Undertaking](../../architecture/logical-architecture.md#the-responsibilities)) |
| R-8 | **Reconciling representations** | Where two maintained representations disagree, which prevails and what is done? | Whoever is authoritative for the field; where both claim it, an authorised decision |

```mermaid
flowchart LR
    subgraph EXT["External systems of work"]
        T["Ticket, issue, item, request"]
        XR["External representation<br/>of the work"]
    end
    subgraph OK["Open Kitty"]
        E["R-5 Establish and commission<br/>(authorised decision)"]
        W["Coordinate and perform"]
        K["R-1 Keep occurrences"]
        C["R-6 Correspondence<br/>and provenance"]
    end
    T -- "R-4 acquire (query)" --> E
    E --> W
    W -. "facts worth keeping" .-> K
    E -. "origin, as provenance" .-> C
    K -- "R-2 tell / be read" --> A["Adapter or consumer"]
    A -- "R-3 represent (derived)" --> XR
    W -- "R-7 publication as owed work" --> XR
    XR -. "R-8 reconcile, both ways<br/>(only when asked for)" .- W
```

*Meanings, not components. Solid edges are the common paths; dotted
edges are proportionate. The edge R-8 is the only one in both
directions, and the only one that needs field ownership.*

Three distinctions the commission's hypotheses do not draw, and the
scenarios need:

- **R-6 is not R-4 and not R-8.** Saying "this Mission pursues PROJ-123"
  needs no retrieval and no synchronisation. It is a fact with an author.
- **R-7 is not R-2 or R-3.** When an undertaking promises an external
  effect, producing it is owed work, and its absence is an unfulfilled
  obligation, not a delivery failure.
- **R-3 belongs to the consumer.** The originating system tells or keeps;
  what a Jira issue says is the Jira adapter's representation, and its
  choices are its own.

## 3. Current architectural correspondence

Each is **Decided** unless marked.

| What Wayfinder already says | Bears on | Where |
|---|---|---|
| A notification confers no decision authority and obliges no response (**Candidate**) | R-2, R-3 | [Kinds of exchange](../../architecture/domain/collaboration-catalogue.md#kinds-of-exchange) |
| Derived representations never become competing authorities; for each kind of information one representation is authoritative | R-3, R-8 | [INV-03](../../architecture/invariants.md#inv-03-derived-representations-do-not-compete-with-authoritative-information) |
| Told, kept, current state, reconstruction and present applicability are five things; a bus or a ledger establishes none of the others | R-1, R-2 | [Five things about history](../../architecture/domain/decisions-and-operational-history.md#five-things-about-history) |
| Events "preserves evidence of what occurred"; it is distinct "from the event bus or transport mechanisms through which information is exchanged"; recording a decision is not holding authority over it | R-1, R-2 | [What keeping a record makes Events](../../architecture/domain/decisions-and-operational-history.md#a-decision-moment-during-a-mission) |
| Awareness and presentation does not own "general distribution of events: no collaboration needed it" (**Candidate**) | R-2 | [The responsibilities](../../architecture/logical-architecture.md#the-responsibilities) |
| Strategic coordination "exists wherever work is coordinated, whether it is kept in a tracker, a planning document or a conversation. Those are realisations of it" (**Candidate**) | R-4, R-5 | [Strategic coordination](../../architecture/domain/strategic-coordination.md#purpose-and-scope) |
| An Undertaking is independent of its arrangement | R-5 | [Undertakings](../../architecture/domain/undertakings-and-coordination.md#objective-and-undertaking) |
| Considered is not established; establishing, allocating and taking on are distinct acts (**Candidate**) | R-5 | [Strategic coordination](../../architecture/domain/strategic-coordination.md#boundaries); [Undertakings](../../architecture/domain/undertakings-and-coordination.md#objective-and-undertaking) |
| Nothing but authority confers authority; technical permission does not | R-5, R-7, R-8 | [Decision authority](../../architecture/domain/organisational-domain.md#decision-authority) |
| Proportionate traceability; an information need is not a prescribed document | R-6 | [Proportionate traceability](../../architecture/domain/decisions-and-operational-history.md#proportionate-traceability) |
| Owning an envelope or a delivery mechanism is not owning the meaning | R-1, R-3 | [Authority over meanings](../../architecture/logical-architecture.md#authority-over-meanings-and-contracts); [ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md) |
| Core interprets, executes and coordinates; absence of a governance provider is ordinary; unavailability is never read as absence; no blanket gates | R-1, R-7 | [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md), sections 1 and 3 |
| Independent utility and optional composition are success criteria | All | [Roadmap, section 1](../../plans/roadmap.md#1-established-direction) |
| Events integration remains deferred; Core adapts to the Events contract only once it is sufficiently described | R-1, R-2 | Same; [ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md) |

**Not adopted on any page.** The inception dossier's "External tracker
mappings do not define the domain model"
([dossier 04](../../context/inception-dossier.md#04-generic-coordination-and-recursive-composition))
is recorded as unplaced in the
[elaboration inputs](../../plans/elaboration-inputs.md#1-mission-definition)
and raised as a design-session question
([1.5](../../plans/design-sessions.md)). *Inference:* this research
supports adopting it; see question OC-Q1.

**Not stated anywhere.** Who, if anyone, owes outbound telling to parties
outside the ecosystem; who holds credentials for an external system; what
may be disclosed outside; how an external origin is recorded.

## 4. Representative collaboration scenarios

Each scenario names the responsibilities of section 2 it exercises. The
analysis is in sections 5 to 8.

| # | Scenario | Exercises |
|---|---|---|
| S-1 | **Jira updater.** A team's Jira issue moves to "In Review" when the corresponding Mission's Work Packages reach review, and gets a comment linking the merged change when the Mission completes. | R-1, R-2, R-3, R-6 |
| S-2 | **GitHub Issues.** An open-source maintainer starts a Mission from an issue; the issue is closed by the merge that delivers it, with a link back. | R-4, R-5, R-6, R-3 |
| S-3 | **Programme dashboard.** A programme lead sees thirty undertakings across six repositories, their standing, blockers and decisions awaiting an authority holder. | R-1, R-2, R-3 |
| S-4 | **Markdown status publisher.** A `STATUS.md` in the repository, regenerated from what was kept, read by people who use no tracker. | R-1, R-3 |
| S-5 | **Several independent consumers.** S-1, S-3 and S-4 read the same occurrences; one is down for a day. | R-2 |
| S-6 | **Intake from a request system.** A Workday or Monday request asks for a change; a lead decides to pursue part of it. | R-4, R-5, R-6 |
| S-7 | **Local tracker.** A solo developer keeps work in Beads and asks an agent to work the top-ready item. | R-4, R-5, R-6 |
| S-8 | **One ticket, several undertakings; several tickets, one undertaking.** An epic splits into three Missions; three bug reports are fixed by one. | R-6 |
| S-9 | **External change after establishment.** The ticket's acceptance criteria are edited, its priority drops, or it is closed as "won't do" while the Mission runs. | R-4, R-5, R-8 |
| S-10 | **Publication owed.** A regulated release must update its change-management ticket with evidence before the release counts as done. | R-7 |
| S-11 | **Deliberate two-way synchronisation.** A team keeps planning in Jira and execution in Missions and wants both to show the same title, assignee and standing. | R-8 |
| S-12 | **The tracker is the coordination arrangement.** An organisation plans and allocates in Jira or in a Beads graph, and performers take Work Packages from it. Contributed by Operation Loose Ends (section 13). | R-4, R-5; operational coordination realised by another tool |

## 5. Stream A: outbound communication

### 5.1 What exists

*Evidence (E-2 to E-7).*

| Occurrence a consumer wants | Exists as a type | Produced by Core | Kept | On the read stream |
|---|---|---|---|---|
| Mission established | MissionCreated | Yes | Local log | Yes |
| Lifecycle change | MissionStarted to Cancelled, PhaseEntered | Phase events and MissionReopened yes; MissionStarted, Completed, Closed not referenced | Local log | Seven types only |
| Work Package standing | WPStatusChanged | Yes | `status.events.jsonl`, committed | Yes |
| Decision raised, resolved, overridden | DecisionPoint* | Yes | `decisions.events.jsonl` | **Dropped** |
| Contribution, verification, acceptance | `DoneEvidence`, `ReviewVerdict` in the transition | Yes | In the status log | As part of a transition |
| Fulfilment | MissionCompleted, MissionClosed | **Not referenced** in Core's `src` at this revision | No | Not among the seven |
| External origin | MissionOriginBound | **No producer found** | No | **Dropped** |

So the ledger is closer to what external consumers need than the stream,
and neither says that a Mission was *fulfilled*. A consumer today infers an
ending from its Work Packages reaching `done`, which is not the same thing
(I-01: ending is not fulfilment).

### 5.2 Kept is not told

*Evidence.* No mechanism carries an occurrence off the machine. Events:
"producing and shipping events is the CLI's and the host's job" (E-1).
Core: "nothing here has a transport" (E-7). The former SaaS transport,
clock and offline queue were deleted (E-7). The relay is declared, with
"acceptance is not delivery" and a dropped moment "lost by design" (E-5).

*Inference.* There is one distribution that already works and is easy to
miss: **the git repository**. `status.events.jsonl` is append-only,
committed and pushed with the work. Any consumer able to read the
repository can read it, from the beginning, in order per Mission, after
any outage, at its own pace. A GitHub Action on push, a scheduled job or a
local hook can be the S-1, S-4 or S-5 consumer today with no new
capability in Core or Events. Its limits: the occurrences arrive when the
work is pushed, not when they happen; consumers must parse the log format
(Events' reducers and fixtures exist for exactly that, E-1); and what is
committed is public wherever the repository is.

### 5.3 Who carries delivery

```mermaid
sequenceDiagram
    autonumber
    participant W as Work (Core)
    participant L as Kept occurrences<br/>(ledger in the repository)
    participant A1 as Jira adapter
    participant A2 as Markdown publisher
    participant J as Jira
    W-)L: append occurrence (local, always)
    Note over W,L: Execution completes whether or not anything is told
    A1->>L: read after my cursor
    L-->>A1: occurrences, in order per Mission
    A1->>J: update issue (its credentials, its rate limit)
    alt Jira unavailable or refuses
        Note over A1: retry later from the same cursor,<br/>the work is not affected
    else accepted
        A1-)A1: advance cursor
    end
    A2->>L: read after my cursor
    L-->>A2: the same occurrences
    A2->>A2: regenerate STATUS.md (derived, says as of when)
```

*A pull arrangement, drawn as a candidate. The ledger owes nothing to
either consumer; each keeps its own cursor and credentials. No component
is implied for the ledger beyond what is kept today.*

**Candidate allocation**, read from the decided distinction between told
and kept and from ADR-0007's "no blanket gates":

| Concern | Carried by | Why |
|---|---|---|
| Delivery failure, external unavailability | The consumer | It knows the destination; the producer cannot act on Jira's outage |
| Retries | The consumer, from its cursor | Re-reading is safe when the ledger is append-only |
| Duplicates | The consumer, by `event_id`, and by an upserting write such as a Jira remote link's `globalId` where the destination has one (E-10) | At-least-once is what a cursor gives; Events already dedups by `event_id` (E-5) |
| Ordering | Per Mission, as kept; nothing across Missions | That is what the ledger and the stream guarantee (E-5); a dashboard that needs more says so |
| Replay | The ledger's, by being kept | A consumer started late reads from the beginning |
| Credentials, rate limits | The consumer | The producer never holds a Jira token |
| Representation | The consumer | R-3; INV-03 |
| What may be disclosed | **Open** | Section 8 |

Exactly-once delivery is not assumed and is not needed when each consumer
is idempotent against its destination.

### 5.4 Expressiveness for external consumers

*Evidence and inference.*

- **Correlation.** The envelope has `correlation_id` and `causation_id`
  but no Mission id or actor; those are in payloads (E-2). A consumer
  correlating to a Jira issue needs the Mission-to-issue relation, which
  is not kept anywhere that is wired (E-3, E-9). This is the single most
  consequential gap for S-1 and S-2.
- **Projection is the consumer's.** The read service's choice to forward
  status and seven lifecycle types is a projection for a dashboard
  (E-5). A dashboard (S-3) that wants "decisions awaiting an authority
  holder" cannot get them from it. *Inference:* the stream is a consumer
  of the ledger like any other, not the distribution of it.
- **Occurrence against notification.** The ledger keeps occurrences.
  "Mission ready for review" sent to a Jira issue is a notification and a
  representation derived from them. The difference matters: the
  occurrence is authoritative about what happened; the Jira status is
  not authoritative about anything in the Mission.
- **Cross-repository view.** Ordering and replay are per Mission; S-3 over
  six repositories must merge six ledgers and accept no global order.

### 5.5 Is execution independent of tracker availability?

*Inference.* **Yes**, in every scenario except one kind, provided telling
is not part of a transition. If Core had to update Jira before a Work
Package could move, Jira's outage would stop work; ADR-0007 section 3's
reasoning for Charter ("no blanket gates") applies equally here.

**Legitimate counterexamples** (S-10 and its neighbours):

- An undertaking whose objective includes an external effect: "close the
  customer's ticket with the fix version", "file the change record before
  release". Here the external update is a **Work Package or an
  obligation**, performed by a performer and evidenced like any other
  contribution. Jira being down means that piece is not done, and the
  undertaking is not fulfilled. It does not mean other work stops.
- Applicable governance that binds such an obligation ("every release
  links its change ticket"). Charter may state it; a performer
  discharges it; nothing in Charter performs it
  ([ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md);
  [INV-02](../../architecture/invariants.md#inv-02-charter-determines-what-applies)).
- A gate that reads an external fact before a transition: Core's
  `issue-matrix.json` already gates approval on GitHub issue references
  (E-9). *Inference:* that gate reads what the Mission's own artefacts
  say; it does not call GitHub, so it is not a counterexample to
  availability, but it hard-codes one repository and is an example of an
  integration that is not independently useful.

The distinction: **publication as owed work** (R-7) can block
fulfilment; **telling** (R-2) never blocks anything.

## 6. Stream B: inbound acquisition and intake

### 6.1 Seven acts, not one

```mermaid
flowchart TD
    D["Discover: there is a ticket"] --> R["Retrieve: read it, now"]
    R --> I["Interpret: what is being asked"]
    I --> O["Identify an objective"]
    O --> Q{"May I establish this?"}
    Q -- "a holder: me, within delegation" --> E["Establish the Undertaking"]
    Q -- "someone else, or not established" --> F["Refer: pending is not approval"]
    F --> E
    E --> C["Commission execution"]
    E -. "proportionate" .-> P["Record origin and provenance"]
    P -. "only if asked for" .-> X["Ongoing relationship<br/>with the external record"]
```

*Meanings, after the
[decision diagram](../../architecture/domain/decisions-and-operational-history.md#decisions-and-referrals).
The first four authorise nothing. "Retrieving a ticket does not authorise
its execution" (commission).*

*Inference.* The first four are ordinary capability of the contributor
and the tools it has. The fifth is an authorised decision that Wayfinder
already places (X-02; [who may decide](../../architecture/domain/organisational-domain.md#decision-authority)).
The sixth is a small record. Only the last needs anything continuing.

### 6.2 What already retrieves

*Evidence (E-10).* Every system examined offers a read API and an
authentication model that a contributor can hold in their own name.
GitHub, Jira (Atlassian), Linear and Monday publish or support MCP
servers that let an agent search and read items; GitHub has `gh`, Jira has
Atlassian's CLI, Beads is a CLI over a repository-local store. Workday has
no public, general work-intake surface; access is tenant-specific and
administrator-granted. Beads has its own GitHub synchronisation. Markdown
in the repository needs nothing. *Limit:* much of this is from search
extracts of vendor pages the session could not open (E-10).

*Evidence (E-9).* Core has no command that fetches an issue; its intake
reads plan documents. Skills that start a Mission from a GitHub issue exist
in the harness layer outside Core's repository.

### 6.3 Three kinds of contributor

| Contributor | Can retrieve? | Can establish? | What it needs from Open Kitty |
|---|---|---|---|
| A person | Yes, in the tracker's own interface | Within their authority | A way to say "this pursues PROJ-123" and have it kept |
| A capable agent with tools (MCP, CLI, network) | Yes, with credentials it is given | Only within delegated authority; otherwise refers | The same, plus guidance on when to refer (Charter's to state) |
| A constrained harness (no network, no tools) | No | Only within delegation | The ticket's content brought to it: pasted, or a Markdown snapshot in the repository, with its provenance |

*Inference.* A dedicated intake subsystem in Open Kitty is not needed by
any of the three. What all three need is the same small thing: an origin
recorded as provenance, with the retrieval time, so that "the ticket said
X when we started" stays intelligible after the ticket changes (S-9).

### 6.4 The provenance record that is half-built

*Evidence.* Events has `MissionOriginBound`: provider, id, key, URL,
title; "a correlation hint, not an authority for mission state" (E-3).
Core has `origin_ticket` in `meta.json`, fed only by a pending-origin
consumer that nothing registers (E-9), and free-form `tracker_refs` on
Work Packages (E-9). Three representations of one need, none connected.

*Inference.* `MissionOriginBound`'s own wording is the right semantics for
R-6: a reference, attributed, not authoritative. It lacks the retrieval
time and a relation kind (origin, contributes to, supersedes; see
section 7), and it is one-to-one.

## 7. Stream C: correspondence and change

### 7.1 Seven things kept apart

| Thing | What it is | In S-1 |
|---|---|---|
| **Identity** | What makes this the same undertaking later | The Mission's id. Not the Jira key |
| **External reference** | A pointer to something in another system | `PROJ-123`, with its URL |
| **Correspondence** | A stated relation between an internal and an external thing, with a kind | "Mission M pursues PROJ-123" |
| **Provenance** | Where the work came from, as it was then | "Established from PROJ-123 as read at 09:12" |
| **Authority** | Who may decide about each side | The product owner for the ticket; the Mission's accountable party for the Mission |
| **Field ownership** | Which side is authoritative for which shared field | Title and priority: Jira. Standing: the Mission |
| **Reconciliation** | Resolving a disagreement between two maintained representations | Only if both sides write the same field |

*Inference.* The first five suffice for S-1 to S-10. Only S-11 needs the
last two in full.

### 7.2 Cardinality needs a list, not a model

S-8's cases are a list of correspondences, each with a kind:

```mermaid
flowchart LR
    E1["Epic PROJ-100"] -- "decomposed into" --> M1["Mission A"]
    E1 -- "decomposed into" --> M2["Mission B"]
    E1 -- "decomposed into" --> M3["Mission C"]
    B1["Bug #41"] -- "addressed by" --> M4["Mission D"]
    B2["Bug #52"] -- "addressed by" --> M4
    B3["Bug #77"] -- "addressed by" --> M4
    M4 -- "reported to" --> J["Jira OPS-9"]
```

*No universal issue representation is needed to draw this. Each edge is a
reference with a kind and an author.*

### 7.3 External change after establishment (S-9)

| External change | Operational effect | Who decides |
|---|---|---|
| Ticket text or acceptance criteria edited | None by itself. It is new information, possibly material | The Undertaking's authorised actors decide whether to amend or establish another ([Objective and Undertaking](../../architecture/domain/undertakings-and-coordination.md#objective-and-undertaking)) |
| Priority lowered | None by itself | Strategic coordination (X-03) |
| Closed as "won't do" | None by itself. It is a *request* to end, or evidence the objective lapsed | Whoever may end the Undertaking; ending is a decision with a reason |
| Assignee changed | None | Allocation is an operational act; an external assignee is a suggestion |
| Status set to "Done" by hand | None. It is a claim in a derived representation | Fulfilment is judged by whoever answers for the Undertaking |

*Inference.* Every row is "information, then a decision by the authority
holder". None is an automatic state change. That is a direct application
of "a notification confers no decision authority" and of INV-03.

### 7.4 The incumbent's concepts against the need

*Evidence (E-8)*, from what Core uses: a canonical issue model, an
ownership policy with three modes (external authoritative, local
authoritative, split by field), sync with checkpoints, conflicts reported
for manual review. Core uses it with Beads and FP only, and connects it to
no Mission or Work Package state.

| Concept | Recurring need? | *Inference* |
|---|---|---|
| Canonical issue model | Only for S-11 | A universal representation exists to make N systems interchangeable for synchronisation. With references and one-way publication, each adapter maps directly from occurrences to its own system |
| External reference (`ExternalRef`) | **Yes**, every scenario | The part worth carrying forward, as R-6 |
| Ownership policy | **Yes, as a statement**; rarely as machinery | "Which side is authoritative for which field" is INV-03 applied per field. The default `external_authoritative` matches what the scenarios show: the request side owns the request; the work side owns operational standing |
| Conflict resolution | Only for S-11 | Conflicts arise only when both sides write the same field. Split ownership prevents most of them by construction |
| Sync engine with checkpoints | A cursor, yes; a bidirectional engine, rarely | The consumer cursor of 5.3 is the useful half |

These readings are offered to Operation Loose Ends as input; this research
did not read the tracker package itself.

## 8. Stream D: authority, information and governance

### 8.1 Permission is not authority

| Act | Technical permission | Decision authority it represents |
|---|---|---|
| Read a Jira issue | A token with read scope | None needed beyond being allowed to know |
| Disclose operational facts to Jira | A token with write scope | **Authority to disclose** the information: whose? |
| Establish an Undertaking from a ticket | None in the tracker | Authority to establish (X-02) |
| Close a ticket | Write scope | Authority over the *ticket*, which the requester or product owner holds, not the Mission |
| Comment "fixed in v2.3" | Write scope | Ordinary reporting, within the performer's remit, if disclosure is allowed |
| Amend scope because the ticket changed | None | The Undertaking's authority holder |

*Inference.* A bot holding a token with write scope can close any ticket.
Whether it should is a delegation question the
[organisational domain](../../architecture/domain/organisational-domain.md#decision-authority)
already frames: "technical permission … do[es] not" confer authority.

### 8.2 Disclosure

*Evidence.* Occurrences carry decisions, rationale, alternatives,
reviewer verdicts and paths (E-3). Events declares `data_tier` and filters
on nothing (E-6); its relay says narrow delivery "would require
service-side enforcement that does not exist" (E-5). The read service
redacts paths and emails and refuses secrets (E-6). Core strips PII
from envelopes, and gates tracker egress by one
committed project key that is all or nothing (E-9).

*Inference.* Three different decisions are tangled:

1. **May this repository's operational facts leave it at all?** Core's
   egress key answers this, for one destination class.
2. **Which facts, to which destination?** A decision's rationale may be
   fine in a private Jira and not on a public GitHub issue. Nothing
   answers this.
3. **Who decides 1 and 2?** Not stated. It is an organisational
   authority, and Charter may state an expectation about it; neither the
   adapter nor the ledger holds it.

The pull arrangement of 5.3 puts the disclosure decision at the adapter,
which is where the destination is known. It needs a stated policy to
apply. Where the repository is public, committed occurrences are already
disclosed to everyone; that is a placement fact worth stating.

### 8.3 Credentials and configuration

*Evidence.* Core keeps tracker credentials machine-global with mode 0600
and the binding committed in the project (E-8).

*Inference.* Credentials belong to whoever performs the external act: the
contributor for intake, the adapter's operator for publication. The
originating system never needs one (**Candidate**; where technical
permissions are allocated is
[left to solution design](../../architecture/domain/organisational-domain.md#boundaries)).
A project may say *which* systems it corresponds with (a committed,
non-secret binding) without holding a way into them.

### 8.4 Governance

*Inference.* Charter may state expectations: "every Mission names its
origin", "decision rationale is not disclosed outside the organisation",
"releases update their change ticket". It does not perform them, and does
not own the integration
([ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md);
[Charter domain](../../architecture/domain/charter-domain.md)). Whether
those expectations need anything Charter cannot already express was not
examined.

### 8.5 Historical evidence of external interactions

*Inference.* When R-7 publication is owed, the evidence that it happened
is a contribution like any other: the external record's reference and
what was written, kept in the ledger. When it is mere telling (R-2), the
adapter's own log is enough, and the ledger need not learn that Jira was
told: "told" is not "kept".

## 9. Stream E: architectural alternatives

| # | Alternative | Serves well | Serves badly | Independent utility | Coupling | Complexity |
|---|---|---|---|---|---|---|
| 1 | **Contributors use external tools directly** (vendor UI, CLI, MCP) | Intake (S-2, S-6, S-7); one-off updates; S-10 as performed work | Continuous outbound (S-1, S-3, S-5); constrained harnesses | Highest: nothing new | None | None in Open Kitty; per-contributor credential set-up |
| 2 | **Native harness integrations** (a skill: "start from an issue", "report back to the ticket") | Intake guidance; consistent provenance recording | Anything continuous; constrained harnesses | High if the skill stands without a Mission ([harness adaptation](../../architecture/logical-architecture.md#useful-without-a-mission)) | Low | Low; but at risk of the pattern Native Kitty found, a skill that only says "call the CLI" |
| 3 | **Independently useful connector capabilities** (a reader for Jira or GitHub that anyone can use) | Intake for constrained contexts; snapshots into Markdown | Duplicates what vendor MCP servers already do | Medium | Low | Medium per system, forever (APIs change) |
| 4 | **Event-consuming publication adapters** (read the ledger; write one destination) | S-1, S-3, S-4, S-5; failures isolated per adapter | Intake; S-11 alone | High: each is useful alone, and the ledger is useful without any | Producer to none; adapter to ledger format | Low to medium per adapter; needs the gaps of 5.4 closed |
| 5 | **A separately deployable interoperability system** (hub, mapping store, sync) | S-11 at scale; central credential custody for an organisation | Everything else: a second authority for state, a service to run | Low: valuable only when everything is connected | High | High |
| 6 | **Composition**: 1 and 2 inbound, 4 outbound, 5 only where an organisation asks for S-11 | All scenarios, each proportionately | Requires agreeing the small shared pieces: reference, provenance, disclosure | High | Low | Low until S-11 |

*Inference.* Inbound and outbound share nothing but the correspondence
record (R-6). They have different actors (a contributor deciding against
an adapter telling), different authority (establishment against
disclosure), different lifecycles (once against continuously) and
different failure handling. Nothing found argues for one component,
protocol or deployment carrying both.

**What external systems already provide**, which Open Kitty need not
reproduce: authenticated APIs and scopes; webhooks for their own changes;
search and query; MCP servers and CLIs for agents; issue links and remote
links, of which Jira's and Linear's update rather than duplicate (E-10).
What none provides, and so what any consumer of their changes must carry
itself: ordering, general idempotency keys and, for GitHub, retry of a
failed delivery.

**Candidate composition for a design session** (alternative 6):

- **Owed by the originating system:** keep occurrences (already done),
  and keep correspondence and provenance (to connect: section 6.4).
- **Owed by nobody by default:** telling outsiders. An adapter that wants
  to tell reads what was kept.
- **Owed by a performer when an undertaking says so:** publication (R-7).
- **Owed by contributors, with their own tools:** retrieval and the
  proposal to establish.
- **Owed by the authority holder:** establishing, amending, ending, and
  the disclosure policy.
- **Two-way synchronisation:** an undertaking or an organisation's choice,
  with field ownership stated, realised by whatever they choose.

## 10. Gaps and uncertainties

| # | Gap | Kind |
|---|---|---|
| G-1 | No wired place to record an external origin; three unconnected representations (`MissionOriginBound`, `origin_ticket`, `tracker_refs`) | Realisation, small |
| G-2 | The envelope lacks Mission id and actor; external correlation must read payloads | Contract, Events' to decide |
| G-3 | The only stream drops decisions, audits, origin and unknown types; it is a dashboard projection, not distribution | Realisation; whether a general read of the ledger is wanted is a question |
| G-4 | No order or replay across Missions or repositories (S-3) | Probably acceptable; stated for the dashboard case |
| G-5 | `data_tier` declared and unenforced; no per-destination disclosure decision; no stated holder of that decision | **Architecture** |
| G-6 | Core's issue-matrix gate hard-codes one GitHub repository | Realisation; an integration without independent utility |
| G-7 | Stale remnants of the hosted surface: a factory docstring, a missing `saas_client.py`, agent templates naming a SaaS flag | Realisation; Loose Ends' area |
| G-8 | Core produces no Mission-level ending or fulfilment occurrence: MissionStarted, MissionCompleted, MissionClosed and MissionOriginBound are not referenced in its `src` (a text search, E-7) | Realisation; what an external consumer can be told about fulfilment is open |
| G-9 | The harness skills that start Missions from issues were not read | Uncertainty |
| G-10 | Vendor capabilities are from documentation, not exercised | Uncertainty |

## 11. Questions requiring an architectural decision

Each is for the Architect. The research's leaning is given as a
**Candidate** and nothing more.

| # | Question | Candidate leaning |
|---|---|---|
| OC-Q1 | Adopt the dossier's "External tracker mappings do not define the domain model" as a stated principle? | Yes, with "a tracker is a realisation of strategic coordination and a holder of external representations" |
| OC-Q2 | Does the originating system owe *telling* to parties outside the ecosystem, or only *keeping* in a form others can read? | Keeping only; telling is a consumer's capability |
| OC-Q3 | Is "publication as owed work" (R-7) a recognised kind of obligation, discharged by a performer and judged at fulfilment, rather than an integration concern? | Yes |
| OC-Q4 | Where is an external origin and its correspondence kept, and is it attributable, timestamped and one-to-many? | In the operational record, as a fact with an author; `MissionOriginBound`'s semantics, extended |
| OC-Q5 | Who holds authority to disclose operational information outside the repository or organisation, and per destination? | An organisational authority, which Charter may state an expectation about; applied at the adapter |
| OC-Q6 | Is bidirectional synchronisation a supported arrangement, and if so does it require stated field ownership per field? | Optional, per undertaking or organisation; field ownership stated; INV-03 per field |
| OC-Q7 | Do external changes after establishment ever change operational state without an authorised decision? | No; they are information for the authority holder |
| OC-Q8 | Should the Events contract carry correlation an external consumer needs (Mission id, actor) in the envelope, or is the payload enough? | Events' own decision under ADR-0006; raise it when Events integration is taken up |
| OC-Q9 | Is the git-committed ledger an acknowledged distribution channel, with its placement consequences (public repositories disclose everything kept)? | Acknowledge it; state the consequence |
| OC-Q10 | Is a separately deployable interoperability system a candidate realisation at all before a scenario needs S-11 at organisational scale? | Not now |

## 12. Limits

- **Static reading.** Nothing was run in Core or Events; nothing was
  connected to any external system. Claims about what is produced are
  from code paths, not observed output.
- **The tracker package was not read**, only Core's use of it; its
  historical investigation is held by Operation Loose Ends and was not
  consulted here.
- **External capabilities are from vendor documentation** accessed on
  17 December 2026, gathered by a sub-reader; documentation can overstate.
- **Sub-readers were started and briefed by this session.** The claims the
  findings lean on were re-checked at source by the session (E-1, E-3,
  E-5, E-8, E-9); the rest are as reported.
- **The scenarios are constructed**, not observed in use. No user of
  Open Kitty was consulted about which matter.
- **The commission was relayed in condensed form** ([commission](./commission.md)).

## 13. Correspondence with Operation Loose Ends

Operation Loose Ends, which handles the incumbent tracker package, reached
its own scenarios and questions the same day
([scenarios and questions](../operation-loose-ends-2026-12/scenarios-and-questions.md);
relayed to this session by the dispatcher after these findings were
drafted). **Both operations were started by the same dispatching session
and are not independent corroboration of one another.**

| Loose Ends | This page | Agreement or difference |
|---|---|---|
| S1 External issue reference | R-6; OC-Q4 | Agree: a reference needs no credentials, adapter or mapping store |
| S2 Importing work | R-4, R-5; section 6 | Agree: the establishing act is the operator's, not the import's |
| S3 Publishing progress | R-2, R-3; section 5 | Agree on "told, not kept" and that consent is the piece S3 needs. **Differs in shape:** S3 is drawn "per event", a push; section 5.3 proposes a pull by the consumer, so that the work never waits on the destination. A design session should choose |
| S4 Bidirectional synchronisation | R-8; S-11; OC-Q6 | Agree: the hardest case, needing per-field ownership; possibly inherited from the hosted product rather than wanted |
| "An external tracker as the coordination arrangement itself" | Not drawn before; added as S-12 | *Inference:* this is not interoperability but a realisation of operational coordination by another tool. Wayfinder's Undertaking is independent of its arrangement, so nothing in the model forbids it; what it asks of execution (taking Work Packages defined elsewhere) is Loose Ends' question 6 |
| Not drawn | R-7, publication as owed work | This page's addition |
| Questions 1 to 7 | OC-Q1 to OC-Q10 | Loose Ends' 1, 2, 4 and 5 correspond to OC-Q6, OC-Q4, OC-Q5 and OC-Q6; its 3 (who owns the adapter) to section 9; its 7 (the smallest first increment is the reference alone) agrees with section 6.4 |

Loose Ends adds two facts this session did not establish: the origin seam
has been vestigial since Core pull request 6206, and the egress consent
gate is the one guarantee Core's tests actually assert (as relayed; see
its inventory).

Loose Ends in turn checked three inputs from this record against Core
([retirement, "Inputs from Operation Open Channel, checked"](../operation-loose-ends-2026-12/retirement.md#inputs-from-operation-open-channel-checked)).
It found the observation that Beads now stores its data in Dolt "not
confirmed as a defect"; it located the hosted-era remnants and confirmed the
hard-coded repository slug (G-6, G-7).
