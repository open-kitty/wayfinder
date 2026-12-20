---
okf_version: "0.2"
title: "Operation Clockwork: four external systems, from their public sources"
description: "Kestra, Garrison, Muster and Studio read at pinned revisions: what each is, how the addendum's description fares, and options under three alternative relationships. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, external-systems, kestra, garrison, muster, studio, evidence]
related:
  - research/operation-clockwork-2026-12
  - research/operation-clockwork-2026-12/commission
---

# Operation Clockwork: four external systems, from their public sources

*Research evidence, 20 December 2026. Evidence about other people's
software, not architecture and not a decision. Nothing was installed,
built, run or integrated: every finding comes from reading public
documentation and source at the revisions below. Part of
[Operation Clockwork](./README.md).*

*The original commission for Operation Clockwork was unavailable, and
the operation's question is a working reading
([the record's warning](./README.md#2-the-question-as-researched)). The
findings on this page do not depend on that reading.*

## How to read this page

**Pinned revisions.** All four were read from public Git repositories.

| System | Repository | Commit | Commit date |
|---|---|---|---|
| Kestra, documentation | `kestra-io/docs` | `78519d72a0a5a3cfdd6742048d1aac9ad3e9c896` | 2026-12-18 |
| Kestra, engine source | `kestra-io/kestra` | `cdbbec3574c01bee664cda3c48a3486f28e2219b` | 2026-12-18 (development head, not a release) |
| Garrison | `garrison-hq/garrison` | `6f21ab1bda6ef0e056f79ff12a6eefef5199b336` | 2026-06-13 |
| Muster | `Ocelle-HQ/muster` | `06df647a9b988ec0a511a1a9f0cf227b517ae3c2` | 2026-12-07 |
| Studio | `Ocelle-HQ/studio` | `485ba73b34498e73e75267f8af1f7afbaf262a93` | 2026-12-07 |
| Core, for one check of its tree | `open-kitty/spec-kitty` | `0a610f50efd39932ee4ed68ebb7310f99f021088` | 2026-12-20 |

`kestra.io` was not reachable from the research environment. Kestra's
documentation was read from the repository it is built from. Paths
below are relative to each repository; Kestra documentation paths are
under `src/contents/docs/`.

**Labels.**

| Label | Means |
|---|---|
| **[Verified]** | The coordinating session read the cited file at the pinned commit and found the statement there. |
| **[Delegate]** | Reported by the delegate that read that system, with the source it cites. Not re-read by the coordinating session. |
| **[Interpretation]** | A reading, the coordinating session's unless a delegate is named. |

**The three relationships** are the addendum's, and are alternatives,
not stages. This page reads them as follows (**[Interpretation]**; the
addendum gives only their names):

1. **Architectural reference.** The system is read for what it shows
   about a problem. Nothing of ours depends on it or is shaped to fit
   it.
2. **Supported external instrument.** Someone may use the system
   beside or beneath our ecosystem, and the ecosystem says how that
   works and what it does not promise. The system stays optional and
   replaceable, and its vocabulary stays its own.
3. **Future implementation.** A responsibility of ours would be
   realised by the system or by something derived from it: adopted as
   it is, adapted, or composed with other parts.

No relationship is recommended as a decision. Where the evidence makes
one relationship hard to sustain, the page says so and says why.

The framing fits two of the four systems better than the other two.
Kestra and Garrison are things we might use. Muster and Studio use
Spec Kitty's own artefacts, so for them the live question runs the
other way: what a consumer of ours may rely on. The option tables keep
the addendum's three rows for all four, and the
[record](./README.md#5-the-four-external-systems-in-short) says more on
the framing. Reading a system is also not an alternative to the other
two relationships: it is implied by both.

## Kestra

**What it is.** A workflow orchestration platform. A *flow* is a
declarative YAML definition, identified by namespace and id and
versioned by revision. An *execution* is one run of a flow, with its
own id and a history of states. **[Delegate]**
(`05.workflow-components/01.flow/index.md:10`,
`05.workflow-components/03.execution/index.md:10`,
`06.concepts/03.revision/index.md:10`.) The open-source edition is
Apache-2.0 **[Verified]** (`kestra-io/kestra`, `LICENSE`); an
Enterprise Edition adds features on the same codebase **[Delegate]**
(`07.enterprise/01.overview/01.enterprise-edition/index.md:14`).

### Nesting and recursion

The addendum says Kestra "allows nested workflows but forbids recursive
references". Kestra's documentation says the same, so the addendum
reports it accurately. The engine source is finer than the
documentation. It was read at a development head; whether the finer
behaviour is in any release was not established.

- **The documentation.** "Recursive flows are not supported. A flow
  cannot call itself directly or indirectly; any cycle makes the flow
  invalid and risks infinite loops and unbounded fan-out."
  **[Verified]** (`05.workflow-components/10.subflows/index.md:26`.)
- **What the engine rejects when a flow is saved.** A flow that calls
  itself is refused ("Recursive call to flow"). **[Verified]**
  (`core/src/main/java/io/kestra/core/validations/validator/FlowValidator.java:96`.)
  A cycle across flows is refused with "Cyclic flow dependency
  detected: %s. Saving this flow would create an execution loop."
  **[Verified]** (`core/src/main/java/io/kestra/core/services/FlowService.java:931`.)
- **What it lets through.** "Only edges that fire unconditionally are
  counted". A cycle behind a condition "may be intentional and
  terminating, and this cannot decide whether the condition ever goes
  false". Templated flow references and draft flows are not counted
  either. **[Verified]** (`FlowService.java:884-892`.)
- **What bounds the rest, at run time.** "Each `Subflow` task or Flow
  trigger in a chain adds one level of depth, up to
  `kestra.execution.depth.max-depth` (default `100`). Past the limit, a
  `Subflow` task fails with an error, and a Flow trigger is skipped
  with a warning". **[Verified]**
  (`08.architecture/02.server-components/01.executor/index.md:97`.)
- **A nested run is its own execution.** A subflow runs as a separate
  execution with its own id. Its trigger metadata names the parent
  execution, flow and task run. By default the parent waits for it and
  fails if it fails. **[Delegate]**
  (`core/.../ExecutableUtils.java:233-253`;
  `05.workflow-components/10.subflows/index.md`.)

**[Interpretation]** Kestra therefore has two separate guards. On the
*definition graph* its documentation forbids any cycle, and its
development source refuses the cycle it can prove unconditional. On
the *chain of execution instances* it counts depth and stops at a
limit. In Kestra a nested instance is always an invocation of a
definition, so the two are one act seen from two sides. What this
means for our own model is in
[the record](./README.md#42-recursion-what-the-reference-holds-and-what-kestra-adds).

### Using it without inheriting its workflow semantics

- **Kestra does not need to know the work.** A flow may hold one task
  that runs a command, a container or an HTTP call. Outputs come back
  by a convention on the task's standard output, and files by a
  declared list. **[Delegate]** (`16.scripts/06.outputs-metrics/index.md`;
  `05.workflow-components/14.concurrency/index.md`, example.)
- **Whatever it runs must be wrapped as a flow and a task**, and its
  identity inside Kestra is the flow and the execution id. There is no
  first-class field for an outside identifier. Correlation is by label,
  input, output or key-value store. **[Delegate]**
  (`05.workflow-components/01.flow/index.md`;
  `05.workflow-components/08.labels/index.md:13`;
  `15.how-to-guides/idempotency/index.md`.)
- **Its states are its own.** An execution moves through about eighteen
  named states (among them `CREATED`, `RUNNING`, `PAUSED`, `SUCCESS`,
  `FAILED`, `KILLED`), and "The Executor is the only component that
  creates or updates executions." **[Delegate]**
  (`05.workflow-components/17.states/index.md:19-38`;
  `08.architecture/02.server-components/01.executor/index.md:31`.)
- **A person's decision is a task output.** The `Pause` and `Approval`
  tasks hold an execution until someone resumes or decides. Who
  decided, when, the comment and any inputs are recorded as outputs of
  that task run, inside the execution record. "The waiting execution is
  stored in the database and survives restarts." A paused execution
  keeps its concurrency slot. **[Delegate]**
  (`05.workflow-components/23.approvals/index.md:141`;
  `15.how-to-guides/pause-resume/index.md:125-137`;
  `05.workflow-components/14.concurrency/index.md:13`.)
- **An agent is a task.** Kestra's `AIAgent` is an ordinary task that
  runs inside an execution and may call other flows as tools. Kestra
  can also expose a flow as an MCP tool, and be operated through an MCP
  server. **[Delegate]** (`ai-orchestration/01.ai-agents/index.md`;
  `ai-orchestration/03.mcp-server/index.md`.)
- **Recovery is per task, at least once.** If a worker stops, its
  pending jobs are resubmitted to another worker, "ensuring each job
  runs at least once". **[Delegate]**
  (`10.administrator-guide/server-lifecycle/index.md:44`.)
- **Some controls are commercial.** Per-flow concurrency limits,
  retries, timeouts and the basic `Approval` task are in the
  open-source edition. Worker groups, namespace and tenant limits,
  audit logs, access control and assigning who may approve are
  Enterprise. **[Delegate]**
  (`08.architecture/02.server-components/01.executor/index.md:67`;
  `07.enterprise/04.scalability/worker-group/index.md`;
  `07.enterprise/02.governance/approvals/index.md:12-20`.)

**[Interpretation]** The answer to "could our domain use it without
inheriting its workflow semantics" is *yes for timing and plumbing, no
for meaning*, and the line between them needs care:

- Kestra can start something on a schedule, a webhook or another run's
  completion, bound how many run at once, retry, wait for a person and
  show what ran. None of that requires our work to be described in
  Kestra's terms.
- **The plumbing is declared inside a flow.** Limits, retries,
  timeouts, waits and triggers are properties of a flow and its tasks.
  Kestra does not offer them apart from a definition of its own. Using
  it for plumbing alone means writing the smallest flow that will do
  (one task that calls an existing capability) and keeping our
  lifecycle out of it. That is a discipline someone maintains. The tool
  does not enforce it.
- **Some of the plumbing touches rules the reference has Decided.** An
  automatic retry, or a resubmission after a worker stops, repeats
  work; "Work that cannot be repeated needs enforceable exclusivity".
  A timeout that kills a run ends an attempt; "Ending someone else's
  attempt is an explicit, attributed decision by whoever allocated it,
  else the accountable party"
  ([silence, takeover and exclusivity](../../architecture/domain/work-packages-and-execution.md#silence-takeover-and-exclusivity)).
  Each would have to be a configured decision of whoever coordinates
  the work, not a default of the tool.
- The moment a Kestra flow is written with one task per Work Package
  and a branch per outcome, the flow *is* a lifecycle definition, and
  Kestra's executor is working out what follows each ending from it.
  The reference does not exclude an external tool from realising
  coordination. It does require that coordination interpret the
  authored definition, which Charter supplies in governed operation
  ([transition authority](../../architecture/domain/operational-coordination.md#transition-authority)).
  Kestra interprets only its own flows. So our lifecycle would exist
  twice, which is the "generated duplicate state machines" that the
  same record rules out, or it would be authored as a Kestra flow.
- Kestra's `SUCCESS` is a fact about a run. It is not a disposition and
  not fulfilment. A reader who took it for either would fuse a
  performer's report with a disposition, which the logical architecture
  lists among the things that must not be fused.

### Options

| Relationship | What it would mean | What speaks for it | What speaks against it, or what it would need |
|---|---|---|---|
| 1. Reference | Read for the distinction between a definition graph and a chain of instances, for a depth limit as a backstop, and for how a wait for a person is made durable. | The distinction is real, documented and tested in source. It costs nothing to keep. | None found. |
| 2. Supported external instrument | An environment's operator runs Kestra to *start and watch* our work: a flow whose task invokes an existing capability (a session, a command, a request to coordination) and reports what it returned. | It matches what Kestra is built for and needs no change in our components. It is the realisation choice ADR-0009 leaves open, made by one environment. | It needs a stated boundary: Kestra starts and observes, and decides no transition of ours. It needs an answer on correlation (which of our references a Kestra label carries). Agent work that takes hours and needs a person mid-way fits Kestra's pause, but holds a slot while it waits. None of this is commissioned. |
| 3. Future implementation | Operational coordination's "interpret and execute transitions" would be realised by Kestra, with our lifecycle definitions translated into flows. | A mature engine with durability, retries and an interface. | It would put a second executable definition beside the authored one, or make Kestra's YAML the authored one. The first is ruled out; the second moves the state vocabulary from "the authored lifecycle definition" to a vendor's format. The executor rulings of 17 December would have to be revisited first. |

## Garrison

**What it is.** In its own words, an "event-driven orchestrator for AI
agent subprocesses", built by one person for a solo operator, using
Claude Code only. Its model is a company with departments, roles and
Kanban tickets. A Go supervisor, PostgreSQL and a dashboard are the
core. **[Delegate]** (`README.md`; `ARCHITECTURE.md`.) The code is
AGPL-3.0 **[Verified]** (`LICENSE`); specifications and documents are
CC-BY-4.0 **[Delegate]** (`LICENSE-DOCS`). Its README says "Built
alongside other work by one person. Production use at your own risk."
**[Verified]** (`README.md:40-41`.) Its rationale says "The specs are
reusable; the code is not particularly abstracted for reuse."
**[Verified]** (`RATIONALE.md:250`.)

### The seven aspects the addendum names

Each exists in Garrison's source. How far each can be read apart from
Garrison's ticket model, its persistence and its supervisor differs.

| Aspect | What Garrison does | How bound to ticket, persistence or supervisor | Evidence in the repository |
|---|---|---|---|
| Event-triggered activation | A database trigger writes an outbox row and notifies in the same transaction; the supervisor listens, with a two-second poll as fallback. The agent is given a ticket id, a department and a column, and reads the rest itself. **[Verified]** for the trigger (`migrations/20260422000003_m2_1_claude_invocation.sql:111`); the rest **[Delegate]**. | Strong. Events arise from ticket rows; routing is in the supervisor. A later scheduled mode shows a path with no ticket. | Integration and fault-injection tests; early live runs. |
| Performer lifetimes | Every run is a fresh process with no session carried over. **[Verified]** (`supervisor/internal/spawn/spawn.go:1026`.) Identity across runs is a database row and a shared memory area. **[Delegate]** | Medium. | Strong for starting and ending a run. |
| Capacity and concurrency | A cap per department counts running rows. When it is full the event is left unprocessed and picked up by a later poll. Budgets per run, per day and per week. **[Delegate]** (`ARCHITECTURE.md`; `supervisor/internal/spawn`.) | Medium. Keyed by department and company rows. | Tests for the cap. No visible queue, and an accepted race of one. |
| Durable state and memory | Current state in PostgreSQL; a separate memory store written by the supervisor from what the agent submits on finishing. **[Delegate]** | Strong. What is written is shaped by the ticket. | The mechanism is exercised. The benefit is not: "thesis, not yet validated". **[Verified]** (`RATIONALE.md:68`.) |
| Scoped environments | A container per agent with network denied by default and an allow-list, secrets injected per run, and a fixed set of MCP servers. **[Delegate]** Inside it every run uses `--permission-mode bypassPermissions`. **[Verified]** (`spawn.go:1032`.) | Low to medium. Keyed by agent, not ticket. | Threat models and scripted acceptance. |
| MCP interaction | Agents get a read-only database server, the memory store, a tool to finish a ticket and a sealed set of mutation verbs, of which agents may call two. **[Delegate]** | Medium. The servers encode ticket verbs; the sealed-verb idea stands alone. | Tests; routing through a third-party proxy still outstanding in its own retrospective. |
| Operator observation and intervention | A dashboard over the database: board, activity, approvals for hires and external actions, a pause that stops new runs. **[Delegate]** No control that stops a run in flight was found. **[Delegate]** | Strong. Nearly every surface is a query on Garrison's schema. | Interface tests. Built for one operator. |

### What to add to the addendum's description

- **The resemblance holds for the dispatcher and its delegates, and
  not for the landers.** Garrison has a long-lived supervisor that
  starts short-lived agents, which keep nothing between runs and may
  not message one another: "FORBIDDEN by construction — agents are
  ephemeral and stateless; coordination happens through Postgres +
  MemPalace". **[Verified]** (`ARCHITECTURE.md:118-120`.) A Cloud Kitty
  dispatcher that starts delegates which end when they report has the
  same shape. The landers do not: each is a session that persists for
  a repository. And Cloud Kitty's sessions coordinate by direct
  messages and operator relays, where Garrison coordinates through a
  database
  ([Operation Living Blueprint](../operation-living-blueprint-2026-12/README.md)).
  Garrison shows what is gained by making every performer disposable
  (no stale context, recovery by re-running) and what that requires
  (all continuity held outside the performer).
- **The ideas are less separable from the persistence than the
  addendum assumes.** The guarantee that an event is never lost comes
  from writing the state change and the notification in one database
  transaction. Take the database away and the guarantee has to be
  re-earned. Garrison's own memory store shows the cost: it is written
  before the transaction commits and can be left with orphans.
  **[Delegate]** (`supervisor/internal/spawn/finalize.go:1-17`.)
- **Completion is the performer's own statement.** A ticket moves when
  the agent calls the finishing tool with a valid payload. Nothing
  assesses the work; a person's review is a column the ticket may be
  parked in. **[Delegate]** (`spawn.go:1156-1171`.) In our terms a
  report and a disposition are one act. That is the fusion the logical
  architecture excludes, so this part is a reference for what *not* to
  take, as the addendum says of the ticket model.
- **Some documents are ahead of the code.** The workflow engine
  described in `ARCHITECTURE.md` is not what the supervisor runs;
  routes and destination columns are hard-coded for the seeded roles.
  **[Delegate]**
- **Scale and nesting.** Tickets may have a parent and may depend on
  another ticket. A parent and child must be in one department, and no
  roll-up from children to parent was found. **[Delegate]**
  (`migrations`, M6 and M8.) Garrison has nothing to say about
  undertakings composed across scales.

### Options

| Relationship | What it would mean | What speaks for it | What speaks against it, or what it would need |
|---|---|---|---|
| 1. Reference | Read its rationale and specifications for worked answers to: how an event reaches a performer without being lost, what a performer needs to be given, how a cap defers work, what a scoped environment contains, what a sealed tool surface looks like. Read it also for what making every performer disposable gains and requires. | Its author names the specifications as the reusable part. Rejected alternatives are written down with reasons. | Its evidence is one person's system over about two months; the memory thesis is unvalidated by its own account. |
| 2. Supported external instrument | Someone would run Garrison to operate agents that do our work. | None found for our present arrangement. | It runs one harness, on one host, for one operator, with tickets as the unit of work. A ticket would stand beside a Work Package with no stated correspondence. Its agents run with permission checks bypassed inside the container. AGPL-3.0 applies to the code. |
| 3. Future implementation | A dispatching or landing responsibility would be realised by Garrison's supervisor, adopted or adapted. | A working outbox-and-listen dispatcher with tests. | The addendum excludes the ticket model, the persistence and the supervisory architecture, and the transactional guarantee rests on exactly those. ADR-0009 puts the question of a durable realisation after experience of the capability, which Living Blueprint has for about two days. |

## Muster

**What it is.** In its own words, "a conformance harness for the
agent-file stack". **[Verified]** (`README.md:10`.) It checks several
kinds of plain-text agent files, statically and, for some kinds, by
running scenarios against a model endpoint. It says "conformance";
"qualification" is the addendum's word, not Muster's. **[Delegate]**
It is Apache-2.0 **[Verified]** (`LICENSE`), has one named maintainer
and was itself built with Spec Kitty 3.2.5. **[Delegate]**
(`.kittify/metadata.yaml:6`.) Its package name is
`@garrison-hq/muster` **[Verified]** (`package.json:2`), which
suggests an origin shared with Garrison although the repository sits
under another organisation. The package registry was not checked.

### What it does with Spec Kitty profiles

The addendum's "static and behavioural qualification" is true of
Muster as a whole. For Spec Kitty profiles only the static half exists.

- **Static only.** The README lists Spec Kitty `*.agent.yaml` with
  "schema conformance against a SHA-pinned upstream schema;
  handoff-graph resolution and symmetry, doctrine-reference resolution,
  context-source integrity, profile-id filename legality,
  projection-drift verification (static-only)". **[Verified]**
  (`README.md:48`.) The behavioural half that other layers have does
  not exist for profiles. **[Delegate]**
- **The schema is pinned to two past commits, in code.** The adapter
  accepts a schema only if its commit and its SHA-256 are on a
  hard-coded list of two commits of an upstream Spec Kitty repository.
  **[Verified]** (`src/adapters/spec-kitty-profile/schema.ts:55,60`.)
  Anything else stops the run before any finding is reported; there is
  no setting that overrides it. **[Delegate]** (`schema.ts:70-74`.)
- **The schema it pins differs from the one RC9 ships.** The copy
  Muster carries defines a `context-sources` property and has its `$id`
  under `spec-kitty.dev`. The schema installed with Spec Kitty
  4.0.0rc9 has no `context-sources` and has its `$id` under
  `spec-kitty.ai`. **[Verified]** (Muster
  `examples/skprofile/agent-profile.schema.yaml:17,327`; the RC9 file
  as installed in the research environment, 7,946 bytes.) Which of the
  two is the older was not established. **[Interpretation]** From
  reading `schema.ts`, Muster at this commit would refuse the RC9
  schema until its list is edited. It was not run. The pin is
  deliberate and careful; what it lacks is a way to follow a change.
- **Most of its profile rules are its own.** Its rubric tags the rules
  on hand-offs, references and identifiers as Muster's own or as
  convention, not as upstream rules; one, a 64-character limit on
  identifiers, it says has no upstream basis. **[Delegate]**
  (`docs/rubric/spec-kitty-profile-taxonomy.md`.)
- **Each run needs a manifest written by hand**, and the reports are
  JSON, Markdown and JUnit. **[Delegate]**

### What it says about its own limits, and about gates

- It keeps a register of its own known weaknesses
  (`docs/rubric/recorded-gaps.md`), counts an errored run as a failed
  one, requires controls that must fail, and marks a replayed result as
  replayed so that it cannot pass for a live one. **[Delegate]**
- Its release note presents the static half as something to gate on
  and trust: "No network, no flakiness, same bytes every time".
  **[Verified]** (`blog/muster-1.0.0.md:35`.) No warning against using
  it as a gate was found. **[Delegate]** "Never a compulsory gate" is
  therefore a position we would hold about our own practice. It is not
  one Muster shares or enforces.

### The four efforts the addendum relates it to

| Effort | What bears on it | Strength |
|---|---|---|
| [Operation False Dawn](../operation-false-dawn-2026-12/README.md) (were the released instrument and Missions really the way of working) | Muster treats a check that passes for the wrong reason as a design problem of its own: failing controls, the replay marker, the gap register. **[Delegate]** Its schema pin is itself a small case of a pass whose meaning can drift. | Moderate, and by analogy. Muster checks files and model answers. False Dawn asked whether sessions *used* governance, which no file check shows. |
| [Operation Front Door](../operation-front-door-2026-12/README.md) (orientation on entering work) | It could check that the profiles and references an orientation points at exist and resolve. | Weak. Front Door found a problem of *reach*: guidance exists and does not arrive. Muster does not observe arrival. |
| Second Nature (Open Packs branch `ops/second-nature-recovered-practice`) | Not assessed. The branch was not read for this record, and the commission only names the effort. | — |
| The Agentic Learning Scaffold, as the addendum names it. Wayfinder records the pattern in [ADR-0009](../../adr/0009-discover-the-operational-capability-before-its-software-realisation.md), which uses the name Agentic Reasoning Scaffold | Comparing two versions of a skill against measured outcomes could inform step 5, refining guidance from experience. | Indirect. Nothing in Muster bears on step 7, the decision about a durable realisation. |

### Options

| Relationship | What it would mean | What speaks for it | What speaks against it, or what it would need |
|---|---|---|---|
| 1. Reference | Read for how a checking tool can guard against its own false assurance, and for a taxonomy of what can be checked in an agent definition without running it. | The gap register and the failing controls are directly on the theme of [purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md). | None found. |
| 2. Supported external instrument | A pack author or an operator may run Muster on agent profiles, by choice, and read its findings as findings. | It is read-only, runs offline for static checks, imports nothing of ours and reports in common formats. | Today it validates against a schema RC9 no longer ships, so "supported" would first need Muster to follow our schema, which is its maintainer's decision. Most of its profile rules are its own conventions and would need reading as such. Charter already validates packs with one module shared by its service and its doctor (Keystone, section 8); a second validator with different rules needs a stated relation to the first. |
| 3. Future implementation | A check of ours would be realised by Muster. | None found. | The addendum excludes a compulsory gate. Validation of what Charter accepts belongs with Charter's own acceptance; an external tool pinned to past revisions cannot be that. |

## Studio

**What it is.** The repository at `Ocelle-HQ/studio` holds one commit,
"Import the existing code base", and its contents never use the name
"Studio". **[Verified]** (`git log`; a case-insensitive search of the
tracked files.) They call the project `kitty-mission-ui`: "Shared Spec
Kitty mission screens (Lit web components) for the dashboard and Kitty
Desktop." **[Verified]** (`README.md:1-3`.) Its packages are private at
version `0.0.0` and depend on design packages in a private registry;
its two hosts are empty placeholders. **[Delegate]**
(`packages/*/package.json`; `apps/desktop/src-tauri/src/main.rs`.) Its
README says AGPL-3.0-or-later while its `LICENSE` file and manifests
say Apache-2.0. **[Verified]** (`README.md:640-642`; `LICENSE`;
`package.json:4`; `Cargo.toml:7`.) Whether it is an import of an
earlier repository of the same name was not established.

### The separation the addendum describes

It is there, and it is enforced by tooling.

- **Presentation.** Web components that take their data as properties
  and render it. **[Delegate]** (`README.md:57-71`.)
- **Host-owned retrieval.** "No I/O: no fetch, XHR, WebSocket, Tauri
  API or browser storage. Hosts own fetching, routing and refresh."
  **[Delegate]** (`README.md:61`.) A lint configuration forbids each of
  those, and "Inline eslint-disable comments are ignored
  (noInlineConfig), so there is no in-source escape hatch."
  **[Verified]** (`eslint.no-io.config.mjs:12,174`.) Each gate has a
  planted violation that proves the gate can fail, and the README lists
  what the gates cannot see. **[Delegate]** (`README.md:544-615`.)
- **Emitted intents.** Components emit named events; a table in the
  shell maps each to a command of its controller. **[Delegate]**
  (`packages/mission-shell/src/intents/table.ts`.)

Two things about it need saying.

- **The intents are requests of the interface, not of the domain.**
  They are: open, select, search, load more, retry, rescan, copy, open
  a link. The contract it reads is read-only, and "any write path" is
  out of its scope. **[Delegate]** Nothing in it asks for a transition,
  an acceptance or any other operational action. It therefore shows
  the pattern for the *reading* half of
  [an interface built on the record and Charter](../../architecture/logical-architecture.md#an-interface-built-on-the-record-and-charter),
  and has nothing yet on the half where "the UI allows users to
  initiate operational actions".
- **It consumes neither Charter nor Events today.** The addendum does
  not say it does; it says Studio is relevant to interfaces that do.
  Its data comes from one read-only "Mission Status" contract, whose
  shapes are derived from Spec Kitty's files. **[Delegate]** Its pin
  names the repository `spec-kitty/spec-kitty`, the path
  `contracts/mission-status`, a commit of 8 October 2026 and the
  version `1.0.0-SNAPSHOT`. **[Verified]**
  (`contracts/spec-kitty/PIN.json`.) At `open-kitty/spec-kitty` `main`,
  commit `0a610f50`, there is no `contracts/mission-status` directory,
  and no file named `StatusLane.yaml`, `MissionPhase.yaml` or
  `openapi*` anywhere in the tree. **[Verified]** Where that contract
  now lives, or whether it was withdrawn, was not established. No client of a Charter service and
  no reading of an event record exist. A specification in the
  repository records, as a constraint for later, a pipeline "based on
  the charter and the doctrine packs loaded", and notes that it needs a
  new major version of the upstream contract. **[Delegate]**
  (`kitty-specs/missions-and-pipeline-screens-01M40SKZ/spec.md:405-411`.)

### What model a consumer would inherit

The contract fixes, as closed lists: nine status lanes, five phases in
a fixed order (specify, plan, tasks, implement, review), five lifecycle
statuses and two review verdicts. The Mission is the top unit; there is
no Objective, Undertaking, Contribution or Disposition. **[Delegate]**
(`contracts/spec-kitty/mission-status/schemas/StatusLane.yaml`,
`MissionPhase.yaml`.)

The components are more open than the contract. A second lint gate
forbids lane and phase words outside one `defaults` directory, "so the
later dynamic pipeline needs no screen change", and the phase bar
renders whatever phases it is given, in whatever number. **[Delegate]**
(`eslint.data-driven.config.mjs:1-3`;
`packages/mission-ui/src/elements/sk-phase-bar/sk-phase-bar.ts:16`.)

**[Interpretation]** This bears directly on the addendum's caution that
Studio "must not dictate our undertaking model". The risk is not in the
components, which are built to be told their vocabulary. It is in the
contract beneath them, which is the incumbent's lane list as a closed
enumeration. Wayfinder has **Decided** that "Neither Charter, Core nor
Events owns a mandatory universal lane vocabulary" and that state
names are "open identifiers rather than a mandatory global lane enum"
([transition authority](../../architecture/domain/operational-coordination.md#transition-authority)).
An interface fed by that contract would show the incumbent's lanes for
every lifecycle, whatever the authored definition says. Since the
contract was not found on Core's main, whether this is a present
inconsistency or a past one was not established.

### Options

| Relationship | What it would mean | What speaks for it | What speaks against it, or what it would need |
|---|---|---|---|
| 1. Reference | Read for a worked, enforced separation of presentation from retrieval, and for the discipline of keeping vocabulary out of components. | It realises, for reading, what the direction of 18 December describes, and shows it can be checked mechanically. | It says nothing yet on operational actions. |
| 2. Supported external instrument | A community-built interface, as the direction of 18 December already allows: "A community-built UI may independently consume Charter and the event ledger." Its builder composes it; we say what it may read. | The direction exists. The components' openness to vocabulary fits it. | Studio does not consume Charter or the record today, only a status contract derived from files. "Supported" would depend on what feeds it, which is the read service and the definitions, not Studio. Its licence statements conflict and its packages are not published. |
| 3. Future implementation | Our *Awareness and presentation* responsibility would be realised by these components. | A large component set with tests exists. | The logical architecture's reading, a **Candidate**, is that an interface "is not a new responsibility"; the direction it reads is **Decided** and prescribes nothing between an interface and what it reads. Adopting one interface as the realisation would also adopt its contract's closed lane and phase lists until that contract changes. |

## What was not established

- Nothing was run. Whether any of the four behaves as its documents
  and source say was not tested.
- Kestra's engine source was read at a development head, which may
  differ from any release; its documentation does not say when cycle
  detection happens, and that finding rests on the source alone.
- Garrison's history, releases and issue tracker were not read (a
  shallow clone). Its container settings were read only in part.
- For Muster: the package registry, whether its planned CI action
  exists, and its behaviour on RC9's schema were not checked.
- For Studio: whether its tests pass, whether branch protection makes
  its gates compulsory, and its relation to any earlier repository.
- Edition boundaries in Kestra (which features are commercial) follow
  the documentation's own tags, which are inconsistent in at least one
  place.
- Second Nature was not read and is not assessed.
- Where the Mission Status contract that Studio pins now lives. Core's
  tree was listed at one commit for that path and those file names;
  nothing else of Core was read.
