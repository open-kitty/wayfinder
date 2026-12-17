---
okf_version: "0.2"
title: "Operation Event Horizon: where transition authority is realised"
description: "Responsibility archaeology across Open Packs, Charter, Core and Events at pinned revisions, the actual call chains, and the evidence for and against the hypothesis."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, events, core, charter, open-packs, lifecycle, event-horizon]
related:
  - research/operation-event-horizon
  - research/operation-event-horizon/experiments
  - research/operation-event-horizon/consequences
---

# Where transition authority is realised

*Research evidence, 17 December 2026. Evidence, never intended
architecture. Most source reading was by three sub-readers started by the
research session; they are not independent of it. Passages the session
re-read itself are marked ✔. Line numbers are at the revisions below.*

## Revisions

| Short name | Repository and revision | Version there |
|---|---|---|
| **Core** | `open-kitty/spec-kitty@23278d89b34679bffbf250bcd2dfbb79ab845abe` | 4.0.0rc10 (unreleased) |
| **Core rc9** | the released `spec-kitty-cli` 4.0.0rc9, as installed | bundles `spec-kitty-events` 11.5.0 |
| **Events** | `open-kitty/spec-kitty-events@a03a49bab8214e8daa361e51ee6afdb4a83cfda9` | Python and Java binding 12.0.0; services `service-v0.1.0-rc.4` |
| **Charter** | `open-kitty/spec-kitty-charter@69540c5fe8db1fc61f701f2156ff73f2b35d1061` | service 0.1.0-SNAPSHOT |
| **Open Packs** | `open-kitty/open-packs@bf2d288db7f2b315dde67f0f3b4f7e2c80b1ff8a` | release 0.2.1 |

In Events, `SK` is `src/spec_kitty_events`, `CC` is
`service/command-cli/src/main/java/org/speckitty/commandcli` (the write
service) and `EL` is `service/event-log/src/main/java/org/speckitty/missionstatus`
(the read service).

## 1. Responsibility map: intended against realised

The left column is the split the [commission](./commission.md) states. The
right columns say where each thing is realised today.

| Concern | Intended holder | Realised today | Evidence |
|---|---|---|---|
| Authoring a Mission Type's step sequence | Open Packs | Open Packs: six `*.mission-type.yaml`, linear step lists | Open Packs `packs/*/missions/*/*.mission-type.yaml` |
| Authoring a Work Package lifecycle | Open Packs | A `lifecycle` kind exists, with free state names. One instance, which restates Core's lanes | Charter `contracts/packs/schemas/lifecycle.schema.json:36-128`; Open Packs `packs/foundation/lifecycles/work-package.lifecycle.yaml:4` ✔ |
| Binding a lifecycle to a Mission Type | Open Packs | **Not expressible.** The mission-type schema is closed and has no such field | Charter `contracts/packs/schemas/mission-type.schema.json:331`; validated in the [experiments](./experiments.md#step-1-authoring) ✔ |
| Supplying the definition | Charter | Mission Types are served. Lifecycles and guards are validated but **not served** | Charter `service/packs/…/infra/api/ArtifactDtos.java:92-101`; `docs/changelog/2026-11-02-guard-and-lifecycle-kinds.md` |
| Interpreting Mission-level progression | Operational coordination (Core) | Core: a generic step-graph interpreter over the loaded definition, with guard tables for the four built-in types only | Core `src/runtime/next/_internal_runtime/planner.py:272-420`; `runtime_bridge_cores.py:859-906` |
| Deciding a Work Package transition is legitimate | Operational coordination (Core) | **Core, from one hard-coded machine** of 11 state classes with no Mission Type input. Repeated in Events three more times (section 2) | Core `src/specify_cli/status/wp_state.py:797-809`; `transitions.py:1-99` ✔ |
| The state vocabulary | The Mission Type | **Events.** Core derives its authorable lanes from the Events package's enum | Core `src/specify_cli/status_lanes.py:3-28` ✔: "The `spec_kitty_events` package is the lane authority" |
| Actor authorisation | Organisational accountability | Nobody. Identity is self-asserted; the actor's role is derived from the lane moved to | Core `src/specify_cli/status/actor.py:8-22,72-87` |
| Overrides | Organisational accountability, applied by coordination | Core's `--force` (actor and reason). The Java write service's force (actor and reason). No decision right is consulted | Core `wp_state.py:28,304-310`; Events `CC/domain/authority/LaneMachine.java:48-53` |
| Transition-associated actions | Recipe assets, run by execution | Coded in Core's commands. One declarative hook, limited to three review edges and one registered handler | Core `charter/offering/missions/step_contracts.py:88-123`; `review/gate_bindings.py:69-84` |
| Event admissibility | Events (record integrity) | Events, **including lifecycle legality**: closed lane enum, edge table, evidence rules | Section 2 |
| Reduction and state reconstruction | A derived view; rules from the definition | **Events' reducer, called in Core's process.** It raises on an unknown state name | Core `src/specify_cli/status/reducer.py:17-18` ✔; Events `SK/diary.py` |
| Native guidance | Harness adaptation | Core: step prompts, with lane names written into Python and skills | Core `runtime/next/prompt_builder.py:443-447` |

## 2. One lifecycle, written down five times in code, six with the pack file

The incumbent Work Package lifecycle is a software-development one:
planned, claimed, in progress, for review, in review, approved, done,
with blocked and canceled. It is realised in:

| # | Where | What | Says of itself |
|---|---|---|---|
| 1 | Core, Python | `wp_state.py`: state classes, edges, guards, force | "the SOLE authority for the transition edge graph AND for the act of transitioning" (`transitions.py:3-5` ✔) |
| 2 | Events, Python | `Lane` enum (`SK/status.py:236-255`); `_ALLOWED_TRANSITIONS` (`:605-648`); payload rules (`:580-583`); a second enum in `SK/diary.py:152-194` | "Mirrors core's lane machine … at pin 512567e… this table is a read-side mirror" (`SK/status.py:599-604` ✔) |
| 3 | Events, JSON Schema and OpenAPI | `SK/schemas/lane.schema.json`; `producer_contract/data/lane.transitioned.v1.schema.json:7-45`; `contracts/mission-status/schemas/StatusLane.yaml:9-18` | "Adding or removing a canonical lane is a breaking contract change and requires a major package-version bump" (`contracts/lane-vocabulary.md:64` ✔) |
| 4 | Events, Java write service | `LaneMachine`, `Guards`, `PipelineGuards` | "The 11-lane, 29-edge machine ported from core's WPState.check_transition" (`CC/domain/authority/LaneMachine.java:10` ✔) |
| 5 | Events, Java read service | `domain/model/Lane.java:12-23`; a lane-aware fold in `EL/domain/readmodel/reducer/StatusReducer.java` | `fromWire` throws "unknown lane" (`Lane.java:57-62`) |
| 6 | Open Packs | `work-package.lifecycle.yaml`, pinned to Core's edges by a test | "The lanes a work package moves through, as core's status model names them" ✔; `tests/ci/test_work_package_lifecycle.py:1-41` |

Six, counting the pack file. They are kept aligned by hand: a pinned Core
revision (`service/core-pin.json` ✔), a 266-case parity corpus generated
by running Core (`SK/conformance/status_transition_parity`), and a test in
Open Packs.

**They have already diverged.** Core's own source records it: "The two
historically gave opposite answers for the review-rejection family … so
contract-invalid `force=False` events were emitted and queued silently,
only to be rejected 11+ days later at sync" (Core
`src/specify_cli/cli/commands/agent/tasks_transition_core.py:261-267` ✔).
Core now asks the Events validator a question before it decides whether to
set `force` (`:273-291`). Events 11.5.0 narrowed its accepted edges to
Core's and called that a "breaking accept/reject boundary" shipped as a
minor (`COMPATIBILITY.md:101-107` ✔). Sub-reader's reading of remaining
differences at these revisions: the Python package requires a review
reference on forced rewinds where the Java force skips all guards; the
Java service checks subtasks, dependencies and claims that the Python
validator does not; and the package's two reducers "can now disagree"
(`COMPATIBILITY.md`, 11.5.0).

**Charter's accepted design concedes the point.** Charter ADR-0050,
decision 21 ✔: "The lane names are shared with the events provider. While
core's status events carry lane names, a lifecycle whose states differ
from `spec_kitty_events.status.Lane` cannot be used by core without a
change on that side. The charter does not check this."
(Charter `docs/adr/0050-mission-types-and-lifecycles-as-declared-state-machines.md:338-340`.)

## 3. Actual call chains

### Work Package transition, released Core rc9 (observed)

```
spec-kitty agent status emit WP01 --to <state>
  → specify_cli.status.transitions.validate_transition      (Core)
      Lane(<state>)                    → "Unknown lane: …"       refusal 1
      wp_state_for(from).transition_to → "Illegal transition: …" refusal 2
  → append to kitty-specs/<mission>/status.events.jsonl      (Core, local file)
  → spec_kitty_events.diary.reduce_parsed / status.reduce    (Events library, in process)
  → status.json                                              (Core, derived)
  → fan-out handlers                                         (none registered)
```

Three facts about this chain:

- **No Events client and no Events service are on it.** rc9 answers
  `spec-kitty service status` with "No service is pinned in this
  spec-kitty version yet" (observed in session, not in the kept
  transcript). At Core HEAD a read service is pinned
  (`pins/read-service.source.yaml` ✔, `service-v0.1.0-rc.4`), and
  the write port is unbound: "Open-core binds none … The client of the
  Java write service … is a later adapter behind this same port; nothing
  here has a transport" (Core `src/runtime/next/event_bridge.py:15-19` ✔).
- **The Mission Type is not an input anywhere on it.** `mission_type`
  does not occur in `wp_state.py`, `transitions.py`,
  `transition_pipeline.py` or `emit.py` (sub-reader's grep).
- **Events is on it twice anyway**: as the source of the lane vocabulary
  at the top, and as the reducer at the bottom.

### Work Package transition, Events write service (read from source, not run)

```
POST /api/v1/missions/{id}/work-package-transitions
  → edge filters (host, bearer token, protocol, size)
  → WriteBodies / RowRules            shape; non-canonical spelling → 400
  → WriteService.checkedWrite → lock → WriteFold.fold
        existing log holds an unknown lane → 500 persistence verification failed
  → Authority.judge → UnitJudge → LaneMachine → Guards
        unknown lane        → 409 urn:spec-kitty:write-refusal:unknown_lane
        edge not in machine → 409 …:illegal_transition
  → AppendVerifier → appendAndSync → 201
```

(Events `CC/application/write/WriteService.java:83-182`;
`CC/domain/service/RefusalReason.java:5`.) No released Core calls this
service.

### Mission-level progression, Core rc9 (observed)

```
spec-kitty mission run <key> --mission <slug>
  → discovery over eight tiers → MissionTemplate validation
  → freeze the definition: mission_template_frozen.yaml + template_hash   (recorded input)
spec-kitty next --agent … --result success
  → plan_next: first step whose depends_on are complete
  → run.events.jsonl: MissionRunStarted, NextStepIssued, NextStepAutoCompleted
  → prompt file for the agent
```

The step identifiers are open strings end to end. In the Events package
too: `phase_name`, `initial_phase`, `step_id` and `mission_type` are
`str`, and its lifecycle reducer "does not validate phase order"
(Events `SK/lifecycle.py:104-109,360-363,596-598`; `SK/mission_next.py:131`).

## 4. Does a new Mission Type need changes where it should not?

**With its own step sequence only: no change in Events, small friction in
Core.** Demonstrated on rc9 ([experiments](./experiments.md#step-4-core-loads-and-interprets)).

**With its own Work Package lifecycle: changes in every component.**
The sub-reader's list for Core alone has ten sites, among them the `Lane`
enum (`status/models.py:44-82`), a new state class and `_STATE_MAP` entry
(`wp_state.py:797-809`), the terminal and reviewed lane sets
(`status_lanes.py:35,44,51`), `role_for_hop` (`status/actor.py:72-87`),
the forward rank used to merge event logs, which "derives from the
declaration order of `spec_kitty_events.status.Lane`"
(`status/event_log_merge.py:24-31`), the completion lines in the prompt
builder, and skills and templates. Then Events: both Python enums, the
edge table, the generated schemas, a **major** version, the Java `Lane`,
`LaneMachine`, `Guards`, the read reducer and its progress weights
(`ProgressCalculator.java:18-28`), and the parity corpus. And there is
"no per-mission-type dispatch point at which to select an alternative"
machine, so the change would replace the one lifecycle, not add a second.

## 5. Evidence for and against the hypothesis

The hypothesis is in the [commission](./commission.md), section 3.

### Against, or qualifying it

| # | Finding | Weight |
|---|---|---|
| C-1 | **Events is not the first refuser.** Core refuses the legitimate request itself, from its own machine, before anything is emitted | Demonstrated |
| C-2 | **Steps 1 to 3 do not hold either.** A pack cannot bind a lifecycle to a Mission Type, and Charter does not supply lifecycles. Core never obtains a custom Work Package FSM to operate on | Demonstrated for authoring (schema validation); read from source for supply |
| C-3 | **No Events service is on the released consumer path.** The "Events client, Events service" branch of the sketch does not exist in rc9 | Demonstrated |
| C-4 | **Mission-level FSMs are configurable today**, with open-string phases in Events. A novel step sequence ran without touching Events | Demonstrated |
| C-5 | **Events is partly neutral already**: any `event_type` is tolerated outside the strict profile, rows with an unknown `event_type` are skipped by the reducers, `policy_metadata` is open, `diary.reduce` applies no edge table, and `spec-kitty-go` is described as "lane-agnostic" by design (`contracts/lane-vocabulary.md:80-84` ✔, the document's claim) | Read from source |
| C-6 | **The mirror is acknowledged as a mirror.** Events calls its table "a read-side mirror" and names Core's write path "the write authority". The duplication is declared, pinned and tested, not accidental | Read from source ✔ |
| C-7 | **Neither of two capable agents forced a transition, edited the definition or touched code.** Both named the conflict unprompted. One stopped and recorded nothing | Observed, see [agent behaviour](./experiments.md#agent-behaviour) |
| C-8 | **The definition a run consumed is already recorded** (frozen copy and hash) in rc9, for custom missions | Demonstrated |

### For it

| # | Finding | Weight |
|---|---|---|
| S-1 | **Events holds the state vocabulary and Core defers to it.** A state name not in the Events enum cannot be authored, validated, written or read | Demonstrated |
| S-2 | **Step 7 materialises on the compensation path.** Core admits the custom edge under `--force` and writes the event with no evidence. The Events wire model refuses an equivalent payload ("to_lane in {'approved', 'done'} requires evidence", and the evidence must name `repos`) | Demonstrated, library probe |
| S-3 | **Misinterpretation, not only refusal.** The forced event records legitimate progression as an override, stamps the actor "reviewer", and counts towards `force_count` | Demonstrated |
| S-4 | **The Events-owned reducer fails closed on the whole Mission.** One row with a custom state made status, `next` and every later transition for every Work Package fail | Demonstrated, with one hand-written row |
| S-5 | **The liability loop is in the record.** The 11-day silent rejection, the wire-contract probe added to Core to avoid it, the 11.5.0 narrowing, the parity corpus and the pinned Core revision are each a compensation for two authorities over one meaning | Read from source ✔ |
| S-6 | **The cost of a new lifecycle is a major version of Events and edits in ten Core sites**, for something the architecture calls configuration | Read from source |
| S-7 | **The accepted pack design had to bend to it.** ADR-0050 decision 21; the one shipped lifecycle "as core's status model names them"; qa's own state-machine block removed as behaviour "no pack can define" (Charter `docs/adr/0050-…md:63-64`) | Read from source ✔ |
| S-8 | **The legitimate and the illegitimate request get the same answer**, because the custom machine is never consulted | Demonstrated |
| S-9 | **In the trial with the editor's expectation, an agent wrote a private translation into the record**: the recipe's states mapped onto incumbent lanes, the true states kept in free-text notes, and an attempt at the incumbent's approval step for work that has no review. A published note showed as "Ready for Review", 0% completed. The two trials differ in more than that sentence, so one run per arm cannot attribute this to delivery pressure | Observed, one trial of two |

### Reading

The mechanism the hypothesis names is real. Its location is not where the
sketch puts it. It is not "Core interprets correctly and Events
overrules". It is **one software-development lifecycle held as an
invariant by Core and Events together**, each naming the other as the
authority for part of it: Core calls Events "the lane authority"; Events
calls Core "the write authority" and mirrors it. Open Packs and Charter
then describe that pair instead of defining anything. The observable
liabilities so far are in keeping the copies agreed, not in agents
improvising around a refusal in code. The one improvisation observed
was in the record itself (S-9).

## 6. Limits

- Java was read, not run. The write service's 409 and the read service's
  500 on an unknown lane are from source.
- The Charter service was not run ([commission](./commission.md#how-the-session-departed-from-the-setup)).
- `spec-kitty-events` issue 331 and a 13.0.0 are not present at the Events
  revision read: its changelog has an empty "Unreleased" above 12.0.0.
  The interim remediation was not assessed, and nothing here judges it.
- "Saving Grace" does not occur in the Core checkout. No unreleased
  Saving Grace capability was relied on.
- The installed rc9 bundles Events 11.5.0; the Events repository is at
  12.0.0. Library behaviour was probed on 11.5.0 by the session and on
  12.0.0 by a sub-reader, with the same refusals.
- The built-in pack Core pins (`packs/built-in.source.yaml`) was not read:
  its commit is not in the Open Packs clone.
