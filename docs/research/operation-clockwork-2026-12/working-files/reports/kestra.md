# Kestra research report (Operation Clockwork) - researcher-robbie

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Role: investigate and report; no decisions, no adoption recommendations.
Sources: docs clone `/tmp/claude-0/s/050426965370/scratchpad/ext/kestra-docs` at pinned commit 78519d72 (2026-12-18). Paths below are relative to `src/contents/docs/` (abbreviated `D/`) unless prefixed `core:`.
Engine source (optional, ONE shallow clone) at `/tmp/claude-0/s/050426965370/scratchpad/ext/kestra-core`, HEAD cdbbec3574c01bee664cda3c48a3486f28e2219b (2026-12-18, develop head, NOT necessarily the commit the docs describe). Paths prefixed `core:` are relative to `core/src/main/java/io/kestra/core/`.
Docs describe Kestra 2.x (e.g. "ForEach and ForEachItem are removed in Kestra 2.0", `D/11.migration-guide/v2.0.0/foreach-loop/index.md:11`). Nothing was installed, built or run.

---------------------------------------------------------------------

## Q1. Kestra's own model

### Facts
- Flow = declarative YAML container. "A flow is a container for tasks and their orchestration logic." (`D/05.workflow-components/01.flow/index.md:10`). Required: `id`, `namespace`, `tasks` (same file, "A flow must have"). Optional: inputs, outputs, variables, triggers, labels, errors, finally, retries, sla, concurrency, descriptions, disabled, checks.
- Namespace: dot-separated hierarchy; "Namespaces are logical groupings of flows that control access to secrets, key-value pairs, and variables." (`D/05.workflow-components/02.namespace/index.md:10`); "no enforced depth limit" (:12); "Once you save a flow, its namespace cannot be changed." (:38). Flow identity is therefore (namespace, id) (+ tenant in EE).
- Task: two kinds. Flowable tasks "control orchestration behavior" and run in the Executor; runnable tasks do the work on Workers (`D/05.workflow-components/01.tasks/index.mdx`; `D/08.architecture/02.server-components/01.executor/index.md:19-23`). Type is a fully qualified Java class name (`D/05.workflow-components/01.tasks/01.runnable-tasks/index.md:13`).
- Execution: "An execution is a single run of a flow with a specific state." (`D/05.workflow-components/03.execution/index.md:10`). Contains task runs, "one per task in the flow" (:16); a task run may have several attempts (`D/05.workflow-components/01.tasks/02.taskruns/index.md`).
- Execution identity: `{{ execution.id }}` "Unique identifier generated for each execution."; `{{ execution.originalId }}` "The original execution ID, which never changes across replays." (`D/05.workflow-components/03.execution/index.md:78,80`). Source: Execution has `parentId`, `originalId`, `trigger`, `labels`, `state`, `variables` (`core:models/executions/Execution.java:130-150`). The API response also carries `flowRevision` and `state.histories` (list of state+date) (`D/15.how-to-guides/synchronous-executions-api/index.md`, JSON sample).
- Revisions: "Every time you save a flow, Kestra creates a new revision." (`D/06.concepts/03.revision/index.md:10`). Draft vs published revisions: "Triggers, other flows, and the Execute button only run published revisions" (:~20). Executions can pin a revision (`POST .../executions/company.team/hello_world?revision=2`, `D/05.workflow-components/03.execution/index.md:124`); Subflow has `revision` (default latest) (`D/05.workflow-components/10.subflows/index.md:85`).
- Inputs: typed, validated "when the execution is created; invalid or missing required inputs prevent the execution from being created and it will not appear in the executions list." (`D/05.workflow-components/05.inputs/index.md:15`). Types include STRING, INT, BOOL, DATETIME, SELECT, FILE, JSON, YAML, SECRET, ARRAY, FORM (:62-85); TABLE, REUSABLE_INPUTS, ASSET are Enterprise.
- Outputs: task outputs referenced by later tasks in the same execution; files go to internal storage and are addressed by `kestra://` URIs (`D/08.architecture/01.main-components/index.md:18-27`); flows can declare `outputs:` (`D/05.workflow-components/10.subflows/index.md:47-51`).
- Labels: "key-value pairs attached to flows and executions"; set on flow, at launch, or after execution (`D/05.workflow-components/08.labels/index.md:10,45-50`). For business-key lookup the docs point elsewhere: "To find executions by a business value, such as an order ID, use searchable inputs or searchable outputs instead." (:13). System labels such as `system.correlationId` are set by Kestra only (`D/06.concepts/system-labels/index.md:34`).
- Execution states (transient): CREATED, SUBMITTED, QUEUED, RUNNING, PAUSING, PAUSED, BREAKPOINT, RESTARTED, RETRYING, KILLING. Terminal: SUCCESS, WARNING, FAILED, RETRIED, RESUBMITTED, SKIPPED, CANCELLED, KILLED (`D/05.workflow-components/17.states/index.md:19-38`). Task runs have a similar but not identical set (:54-72). Lifecycle: created (API/UI/trigger/subflow) -> Executor admission (SLA monitors, quotas, concurrency) -> tasks dispatched -> terminal state; on end, Flow triggers fire, slots release, parent is notified (`D/08.architecture/02.server-components/01.executor/index.md:37-60,139-148`).
- "A single update can move an execution through several states at once" (executor :101).
- Only the Executor writes executions: "The Executor is the only component that creates or updates executions." (executor :31).

### Interpretation
Kestra's primary noun for a unit of work is "flow" (a definition, named by namespace+id, versioned by revision) and "execution" (one instance, with its own id and state history). There is a definition/instance split, an explicit state machine with ~18 states, and an in-engine distinction between governance-free orchestration vocabulary and metadata (labels, namespaces). No concept corresponding to "objective" or "disposition" was found.

---------------------------------------------------------------------

## Q2. Nesting and recursion  (hypothesis test)

Hypothesis: "Kestra allows nested workflows but forbids recursive references."
Result: SUPPORTED AS TO THE DEFINITION GRAPH, with qualifications. The documentation sentence is stronger than what the engine source enforces at save time.

### Facts - the documented prohibition
- Verbatim (docs): "Recursive flows are not supported. A flow cannot call itself directly or indirectly; any cycle makes the flow invalid and risks infinite loops and unbounded fan-out." Source: `D/05.workflow-components/10.subflows/index.md:26`. It is in a warning box under "How to declare a subflow"; the "Do instead" line says to "use Loop and branching flowable tasks ... to iterate or split work without creating cycles (e.g., LoopUntil)" (:28).
- The docs do NOT say, on that page, where the check happens (save vs runtime). Docs elsewhere: the dependency graph is rebuilt "Each time you save or delete a flow" (`D/06.concepts/flow-dependencies/index.md:12`), and a `Subflow` with a templated `namespace`/`flowId` "has no fixed target, so it doesn't appear in the graph" (:76).

### Facts - what the engine source does (clone head cdbbec3, from source, not docs)
1. Direct self-reference, per-flow validator at save: `core:validations/validator/FlowValidator.java:96` adds the violation message `"Recursive call to flow [" + namespace + "." + id + "]"` for any ExecutableTask whose `subflowId()` equals the flow itself (lines 91-96).
2. Cross-flow cycles, at save (and import): `core:services/FlowService.java:925-937` `throwOnCyclicDependency` rejects the save with 422 and message "Cyclic flow dependency detected: %s. Saving this flow would create an execution loop." It is called on create/update/import paths (lines 253, 612, 621, 694). The graph includes both Subflow tasks and Flow-trigger `dependsOn` edges (lines 947-975).
3. The static check is limited. Javadoc, `FlowService.java:882-890`: "Only edges that fire unconditionally are counted (no disabled/runIf on a Subflow task, no when/conditions on a Flow trigger or its dependsOn entries): a cycle gated by a condition may be intentional and terminating, and this cannot decide whether the condition ever goes false." Templated (`{{ }}`) namespace/flowId are skipped (:892-893; code :955-956). Draft flows are skipped (:906).
4. Runtime backstop: `kestra.execution.depth.max-depth`, default 100 (`core:runners/configuration/ExecutionDepthConfiguration.java:17-19`; javadoc line 11-12: "a backstop against a cross-flow execution cycle that save-time validation cannot see (e.g. a conditional Flow trigger loop), not the primary defense"). Documented: "Each `Subflow` task or Flow trigger in a chain adds one level of depth, up to `kestra.execution.depth.max-depth` (default `100`). Past the limit, a `Subflow` task fails with an error, and a Flow trigger is skipped with a warning in the upstream execution's logs. The limit stops chains that would otherwise trigger each other forever." (`D/08.architecture/02.server-components/01.executor/index.md:97`; config table :183). Runtime failure message: `core:runners/ExecutableUtils.java:214-218`.
5. Flow trigger self-exclusion at runtime: "A flow never triggers itself." (executor :99); source `FlowService.removeUnwanted` "we don't allow recursive" (`core:services/FlowService.java:1150-1153`).

### Facts - relationship parent/child execution instances
- "Executing a subflow creates a new flow execution from within another flow." (`D/05.workflow-components/10.subflows/index.md:9`). The child is a separate execution with its own id. Parent link: the child's `trigger` carries `{executionId, namespace, flowId, flowRevision, taskRunId, taskId}` of the parent (`core:runners/ExecutableUtils.java:233-253`); Execution also has `parentId` (`Execution.java:140`).
- Labels: `inheritLabels` default false (subflows :81); source: without it only system labels propagate (`ExecutableUtils.java:221`). `system.correlationId` "propagated to downstream executions created by Subflow or Loop tasks"; "Represents the ID of the first execution in a chain of executions, enabling tracking of execution lineage" (`D/06.concepts/system-labels/index.md:38-39`).
- Wait / outputs: `wait` default true; if false parent continues. Outputs include "the execution ID, extracted outputs, and the final state (if wait is true)" (subflows :23, :138). Executor: with `wait: false` the Subflow task "succeeds immediately and ignores the child's outcome" (executor :95).
- Failure propagation: `transmitFailed` default true: parent fails if child fails/is killed (subflows :87). Kill-child and cancelled-child semantics are tabulated (subflows :105-124). Retry on the Subflow task "does not restart a killed subflow execution" (:113).
- Kill cascade: kill parent kills running subflows by default (`isOnKillCascade=false` to opt out) (subflows :96-101); "A kill also stops the executions that the killed execution started: subflows, and running executions started by a Flow trigger that listens to it." (executor :114).
- Restart/replay: restarting a parent "now restart the existing failed subflow execution rather than creating a new one" via `restartBehavior` (default `RETRY_FAILED`, alt `NEW_EXECUTION`) (`D/11.migration-guide/v0.21.0/restarting-parent-flow/index.md:13,38`). Flow-level retries "also restart Subflows as new executions" (`D/05.workflow-components/12.retries/index.md:277`). Replay creates a new execution id with `originalId` retained and label `system.replay: true` (retries :292; replay guide).
- Depth limits elsewhere: Loop "can be nested to any depth" (`D/05.workflow-components/01.tasks/00.flowable-tasks/index.md:394`); namespaces have no depth limit; the 100 limit applies to Subflow/Flow-trigger chains only. A separate `kestra.pebble.subflow-function.max-depth` (default 3) guards the `subflow()` Pebble function (`D/configuration/04.plugins-and-execution/index.md:415,422`).
- ForEachItem/ForEach are removed in 2.0; `Loop` replaces them and "Each iteration runs as an isolated sub-execution" (`D/11.migration-guide/v2.0.0/foreach-loop/index.md:25`); `Loop + Subflow` replaces ForEachItem (:51). Nested Loops "multiply" (400 sub-executions for 20x20) (`D/14.best-practices/0.flows/index.md:45`).
- Flow triggers can form loops: docs warn for the asset trigger "Don't let a flow trigger itself. If the downstream flow writes an asset that matches its own trigger filters, each run starts another." (`D/15.how-to-guides/asset-event-triggers/index.md:149`). For Flow triggers, the guard is the save-time static check (unconditional cycles), self-exclusion, and the depth cap.
- Concurrency interplay: a parent keeps its slot while waiting on a subflow; namespace/tenant QUEUE limits "can deadlock" with no error or timeout (`D/05.workflow-components/14.concurrency/index.md:66`).

### Interpretation
- The prohibition is on the DEFINITION graph (flow A -> flow B -> flow A), and by its text it is about cycles of references between flow definitions. It is enforced statically only for literal, unconditional edges (self-reference always; cross-flow cycles when unconditional and non-templated). For everything the static check cannot see (conditional edges, expression-computed targets, flow triggers gated by `when`), the engine instead bounds EXECUTION instances by a depth counter (default 100). So the hypothesis as phrased ("forbids recursive references") is accurate for the documented intent, but the effective rule is "forbid statically-detectable cycles; bound the rest by depth".
- The documentation does not itself discuss execution instances in the prohibition sentence; the execution-instance bound appears in a different page (Executor). Conditional/bounded repetition is expected to be expressed with `Loop`/`LoopUntil`, i.e. iteration within one flow rather than self-invocation. (From source only.) The docs' own claim "any cycle makes the flow invalid" overstates the source: a conditionally-gated cross-flow cycle is saved and bounded at runtime.
- I found nothing in the docs about a per-flow instance cap for recursion (depth counts hops from root, not instance count).

---------------------------------------------------------------------

## Q3. Must a user adopt Kestra's workflow semantics as their domain model?

### Facts
- A unit of work in Kestra must be expressed as a flow with at least one task: "A flow must have: identifier (id), namespace, list of tasks" (`D/05.workflow-components/01.flow/index.md:~22-26`).
- Opaque external execution is supported: Script and Commands tasks for many languages, run by default in the Docker task runner (`D/16.scripts/01.commands-vs-scripts/index.md`; `D/16.scripts/03.task-runners/index.md:15`); Process task runner runs commands on the worker host (Process & Docker are OSS: `D/task-runners/04.types/01..02 editions: ["OSS","EE"]`). `io.kestra.plugin.core.http.Request` can call an HTTP endpoint (`D/05.workflow-components/01.tasks/01.runnable-tasks/index.md:20-31`). A flow with a single `Commands` task running an arbitrary command is within the documented examples (`D/05.workflow-components/14.concurrency/index.md` example, `sleep 10`).
- Data back from opaque code is by convention: outputs/metrics found by scanning stdout/stderr for `::{}::` JSON patterns (`D/16.scripts/06.outputs-metrics/index.md:~30`); files via `outputFiles`.
- Remote compute can be delegated: task runners for Kubernetes, AWS Batch, Google Batch/Cloud Run, Azure Batch etc. are Enterprise/Cloud (`D/task-runners/04.types/03..13` editions EE/Cloud).
- API-triggered: `POST /api/v1/main/executions/{namespace}/{flowId}` with form inputs, optional `revision`, `labels`, `scheduleDate`; default asynchronous returning execution id; `wait=true` makes it synchronous (`D/05.workflow-components/03.execution/index.md:96-218`; `D/15.how-to-guides/synchronous-executions-api/index.md`). Webhook trigger: URL with secret key, body in `trigger.body`, headers in `trigger.headers` (`D/05.workflow-components/07.triggers/03.webhook-trigger/index.md:10,34`; execution :90). Guidance: "Use the webhook trigger when you want to pass arbitrary metadata ...; Use an API call when you only need to pass typed inputs" (execution :254-255).
- Correlating external state: caller can set `system.correlationId` at creation (`...?labels=system.correlationId:payment-ORD-123`); "Immutable once the execution is created" (`D/15.how-to-guides/idempotency/index.md:~28-36`; note that guide is tagged `editions: ["EE","Cloud"]` while `system-labels` page is tagged `["OSS","EE"]` - an inconsistency between pages). Other correlation vehicles: execution id returned by API; labels; searchable inputs/outputs; the KV store ("Kestra's execution model is stateless by design: task runs are isolated and data moves between tasks via explicit outputs. The KV Store extends this ...", `D/06.concepts/05.kv-store/index.md:19`); API can search executions by label (idempotency guide's `executions/search?filters[labels]...`).
- "Dynamic flows": flows can be created programmatically ("To create a flow via API ... `/api/v1/main/flows` ... expects a YAML payload", `D/15.how-to-guides/api/index.md:44`) so the flow can be a thin generated wrapper.
- Kestra's flow semantics (retries, concurrency, SLA, timeouts) attach to its own constructs, not to the external system's model; Kestra's view of the external work is its task run state + attempt + logs + outputs.

### Interpretation
Nothing found requires the external work's own domain model to be expressed in Kestra YAML; a one-task flow that runs a container/command/HTTP call and records outputs is a documented usage. What Kestra does require is that whatever it supervises be wrapped in a flow+task, and that the "identity" of a unit of work in Kestra is (flow, execution id), with correlation to outside identifiers being by label/input/output/KV convention rather than a first-class external-id field. Fine-grained progress of the external work is not visible to Kestra beyond what the script emits via logs and `::{}::` outputs (docs silent on any status-polling contract for a long external job except `durable` checkpoints and certain cloud task runners' `resume`).

---------------------------------------------------------------------

## Q4. Human involvement, long-running, worker failure, durability, replay/restart

### Facts
- Pause task (OSS): `io.kestra.plugin.core.flow.Pause`; UI also has Pause/Resume on any running execution; resume via UI, API, bulk (`D/15.how-to-guides/pause-resume/index.md:22-59`). Values entered on resume appear as the Pause task's `inputs` output; "The `Pause` task records the identity of whoever resumed the execution in `outputs.<taskId>.resumed.by`" (:125-137). No `RESUMING` state: "resuming moves the execution from `PAUSED` back to `RUNNING`" (:145).
- Approval task (version >= 2.1.0; docs say it works "in every edition", `D/05.workflow-components/23.approvals/index.md:12`): pauses until approve/deny; outputs `decision`, `by`, `on`, `comment`, `inputs`, `due`; two decisions only; review via UI button or `POST .../actions/review`; `timeout` leads to `EXPIRED` and `expireBehavior`; "Without a `timeout`, the request waits until someone decides or cancels it. The waiting execution is stored in the database and survives restarts." (:141). Comparison table lists `HumanTask` as Enterprise (:~17-27). Enterprise adds `assignment` (restrict who may decide), approval cases/Approvals page, in-app notifications, Apps (`D/07.enterprise/02.governance/approvals/index.md:12-20`); in OSS "any user who can review executions in the namespace can decide" (approvals task page, "Enterprise properties" section) and EE-only properties "fail the task when it runs" in other editions.
- PAUSED executions keep their concurrency slot (`D/05.workflow-components/14.concurrency/index.md:13`).
- Long-running: no default task duration limit: "By default, Kestra does not limit task duration" (`D/14.best-practices/0.flows/index.md:73`). Timeout is per runnable task, ISO-8601, example `P6DT4H` shown (`D/05.workflow-components/13.timeout/index.md:20-26`); "There is no flow-level timeout" - use a `MAX_DURATION` SLA (:48). `Sleep` task and `LoopUntil` and scheduled executions (`scheduleDate`, reschedule action "Starting in 2.1") support delayed work (execution :204-227). Delays are "stored as a delay" and checked "about once per second" (executor :79).
- Durability: Repository persists "flows, executions, logs, and all other internal objects" (`D/08.architecture/01.main-components/index.md:12`); queue is DB-backed by default (:61); "Messages for the same execution are applied one at a time, in order ... A duplicate or outdated task result is ignored" (executor :25). With JDBC "each execution is locked while an Executor processes it" (executor :156).
- Worker failure: Worker Controller records each job in a worker job store before dispatch; "The Executor's liveness coordinator resubmits pending jobs from a worker that stopped to another worker, ensuring each job runs at least once." (`D/10.administrator-guide/server-lifecycle/index.md:44`); strategies `AFTER_TERMINATION_GRACE_PERIOD` (default), `IMMEDIATELY`, `NEVER` (:46-49). "Resubmitted task runs show multiple attempts" (:55). Therefore at-least-once task execution; the docs warn about duplicate execution only in the IMMEDIATELY discussion (:48).
- Script checkpoints (beta, >= 2.1.0): `durable: true` so a retried/restarted/resubmitted task resumes from saved key-values (`D/16.scripts/10.checkpoints/index.md:15-25`).
- Restart/replay: "Restart reruns only the failed tasks within the same execution, keeping the same execution ID"; "Replay starts a new execution from any task (successful or failed) and assigns it a new execution ID. Previous task outputs are reused" (`D/05.workflow-components/12.retries/index.md:290-292`). Replay on another revision is validity-checked (tasks before the replay point must be unchanged) (`D/15.how-to-guides/replay/index.md:~58-70`) and cannot guarantee determinism (secrets, files, external-calling expressions). Replay with modified inputs available from the start only (:~72-85).
- Manual state change: task-run state can be changed by users (executor :31; Gantt actions `D/09.ui/02.executions/index.md:79`). Breakpoints/Playground stop an execution before a task (`BREAKPOINT` state, states :27).
- Kill: KILLING -> KILLED; "A `PAUSED` execution is resumed and then killed"; only `afterExecution` tasks run after a kill, not `errors` and `finally` (executor :105-112).

### Interpretation
Mid-flow human judgement is a built-in, first-class state (PAUSED + resume inputs, or Approval with two-way decision). The human's decision is captured as task outputs of that task run (who, when, comment, inputs) inside the execution record, not as a separate decision entity. A long wait is modelled as an execution that stays PAUSED and holds a concurrency slot. Execution state is persisted in the repository database. Recovery semantics are task-level at-least-once.

---------------------------------------------------------------------

## Q5. Capacity and concurrency

### Facts
- Flow-level concurrency: `concurrency: {limit, behavior}` with behaviors QUEUE (default), CANCEL, FAIL (`D/05.workflow-components/14.concurrency/index.md:~35-60`; executor :60). Namespace and tenant concurrency limits and quotas are Enterprise: "Quotas, and namespace and tenant concurrency limits, are available in Enterprise Edition. In the open-source edition, concurrency limits apply per flow, and a flow that declares `quotas` is rejected when you save it." (executor :67). "Concurrency limits executions, not the number of tasks a worker runs." (concurrency :17). Concurrency uses database locks (:17). Unqueue/Force run skip admission (executor :62).
- Quotas: fixed UTC windows (executor :64; `D/05.workflow-components/21.quotas/index.md` tagged EE/Cloud).
- Workers: OSS has "a single implicit default pool"; Worker Groups/Queues, `workerSelector` with tags, fallbacks FAIL/WAIT/CANCEL/IGNORE are EE (`D/07.enterprise/04.scalability/worker-group/index.md:7,14,38-50`). Worker thread pools govern task parallelism (concurrency :17). `workerSelector` also exists on triggers (EE) (`D/05.workflow-components/07.triggers/index.mdx` common props).
- Task runners: where script code runs (Process/Docker OSS; Kubernetes, AWS/Azure/Google batch etc. EE/Cloud) (`D/task-runners/index.mdx:11`; per-runner editions above).
- Timeouts: per runnable task; no flow-level timeout (see Q4). Retries: task-level and flow-level (`retry` with `behavior: RETRY_FAILED_TASK` or `CREATE_NEW_EXECUTION`), types constant etc., `maxAttempts`, `maxDuration` (`D/05.workflow-components/12.retries/index.md:249`; executor :81-85). Retry policies "apply to runnable tasks and to Subflow" (executor :87).
- SLA: MAX_DURATION, AVG_DURATION, EXECUTION_ASSERTION; behaviors FAIL, CANCEL, NONE; MAX_DURATION counts from creation including QUEUED time (`D/05.workflow-components/18.sla/index.md:14-20,~25`; executor :70-75). "An SLA that can't be evaluated counts as violated" (executor :75). SLA violation kills the rest "including its children" (executor :75).
- Loop concurrency: `concurrencyLimit` default 0 = "every iteration starts at once" (`D/05.workflow-components/01.tasks/00.flowable-tasks/index.md`, breakWhen section; `D/14.best-practices/0.flows/index.md:42`).
- Executors: thread pools via `kestra.executor.thread-count` (executor :158). `kestra.task.outputs.limit` default -1 (:184).

### Interpretation
Capacity control is by execution count per flow (OSS) and worker pool; routing of tasks to particular worker pools and namespace/tenant-wide limits are EE. There is no documented per-performer (human or agent) capacity concept; the nearest are concurrency limits and worker selectors.

---------------------------------------------------------------------

## Q6. Triggers

### Facts
- "Kestra supports six core trigger types": Schedule (cron with calendar conditions), Flow, Webhook, Polling, Realtime, MCP Tool (`D/05.workflow-components/07.triggers/index.mdx:26-33`). Plugins add many more (S3, SQS, Kafka, JDBC query etc.) (:35).
- Common props: `id`, `type`, `description`, `disabled`, `allowConcurrent`, `workerSelector` (EE), `when` (Pebble guard) (:41-50). Trigger context variable `trigger._context.id/type` (:~65). Trigger variables only exist for trigger-created executions (:~85).
- Flow trigger: `dependsOn` upstream entries (flowId, namespace exact, states, labels, `when`), `mode` ALL/ANY/AT_LEAST, `window` (deadline/from-to/every/lookback), `waitForAllRetries` (>=2.1) (`D/05.workflow-components/07.triggers/02.flow-trigger/index.md:21-120,147-260,~300`). Default states: "all terminal states and PAUSED" (:68). Evaluated by the Executor against the latest revision, skipping disabled/draft/unparsable flows and test/playground executions (executor :99). In EE: a Flow trigger receives executions only from namespaces that allow its namespace (flow-trigger :19).
- Webhook: `key` embedded in URL, accepts GET, POST, PUT (webhook :10).
- Polling: interval-based; script-based polling triggers exist ("`ScriptTrigger` and `CommandsTrigger` variants", `D/05.workflow-components/07.triggers/04.polling-trigger/index.md:18`).
- Realtime: dedicated listener thread on one worker; on worker loss the Executor re-emits the trigger; graceful stop waits `terminationGracePeriod` (default `PT5M`) (`D/05.workflow-components/07.triggers/05.realtime-trigger/index.md:56-66`). Sources listed: Kafka, Pulsar, AMQP, MQTT, SQS, Pub/Sub, Event Hubs, NATS, Redis, Debezium (:~23-33).
- Schedule trigger starts next execution only after the trigger lock is released on end of the prior one (executor :147: "Releases the trigger lock, so a Schedule trigger can start its next execution"); backfill exists (replay guide :14).
- Enterprise asset trigger `io.kestra.plugin.ee.assets.EventTrigger` (asset-event-triggers guide).

### Interpretation
Triggers are definition-level (inside the flow YAML) event sources; event-mediated chaining between flows is a first-class trigger type (Flow trigger), distinct from explicit subflow calls. The docs describe Flow-trigger chaining as "event-driven patterns where flows are decoupled rather than explicitly calling each other as subflows" (`D/05.workflow-components/03.execution/index.md:88`).

---------------------------------------------------------------------

## Q7. Observation and intervention surfaces

### Facts
- UI execution page tabs: Overview (topology diagram with per-task state), Gantt, Logs, Input/Output, Metrics, Artifacts, Dependencies (`D/09.ui/02.executions/index.md:15,34,77,107,123,135,141,155`). Bulk actions: Restart, Kill, Pause, Force Run (:11). Dashboards exist (`D/09.ui/00.dashboard`), Playground for running a flow one task at a time (executor :46).
- Intervention on running executions: kill (with/without cascade), pause, resume, restart, replay, force run, unqueue, change task-run state, update labels/status (executor :31, :105-114; subflows :96-101). API: `DELETE .../executions/{id}/actions/kill`, `POST .../actions/review`, `.../resume/by-ids`, `.../replay`, `.../reschedule` (docs cited above). EE `kill switch` stops executions per tenant/namespace/flow/execution-ids for a time window (`D/07.enterprise/05.instance/kill-switch/index.md`; executor :116-128). EE maintenance mode pauses the Executor (executor :164-176).
- Flow topology and dependency graph from YAML: Flow Dependencies page, "Each time you save or delete a flow, Kestra reads its source" (`D/06.concepts/flow-dependencies/index.md:12`); EE adds assets lineage.
- Audit logs are Enterprise: "Audit Logs record every action taken in your Kestra instance by users and service accounts." with `editions: ["EE","Cloud"]` (`D/07.enterprise/02.governance/06.audit-logs/index.md:7,11`); "audit logs are immutable" (:~18).
- Execution history within a flow: state `histories` array on the execution (sync API sample). Metrics under `kestra.executor.*`; OpenTelemetry support (executor :189-191).
- Notifications/alerts: Flow trigger on FAILED/WARNING + Slack etc. (`flow-trigger` "Failure alerting pattern").
- RBAC, SSO, tenants, service accounts: EE (`D/07.enterprise/03.auth/rbac/index.md:7`, tenants :7). OSS auth: basic auth, "single user" (`D/09.ui/index.mdx:97,118`; `D/develop-with-ai/05.kestra-mcp-server/index.md:71`).

### Interpretation
Observation is rich at the execution/task-run level; intervention is mostly "act on an execution or task run". Who did what is recorded in label `system.username`, `resumed.by`, Approval `by`, and (EE only) audit logs. In OSS there is no multi-user identity model.

---------------------------------------------------------------------

## Q8. AI / agent features

### Facts
- LLM tasks vs agents: "Who decides the steps: You, in the flow definition [LLM task] / The model, at runtime [AI agent]" (`D/ai-orchestration/01.ai-agents/index.md:16-20`). Both are ordinary tasks (type `io.kestra.plugin.ai.agent.AIAgent`, `ChatCompletion`, provider plugin) inside a flow; provider block per task; `Fallback` provider (:25-70).
- "An `AIAgent` task gives a model a goal and a set of tools ... The model decides which tools to call and in what order ... Add `memory` to keep context across executions." (:191).
- Agent tools: Skill, KestraFlow ("Triggers a Kestra flow as a tool"), KestraTask, web search, CodeExecution, nested `AIAgent`, A2AClient, MCP clients (SSE, StreamableHttp, Stdio, Docker) (:299-408). Docker Agent task (`io.kestra.plugin.docker.cli.Agent`) runs a multi-agent team (:409).
- Config bound on tool round-trips: `max-sequential-tools-invocations` default 25 "Bounds runaway reasoning loops" (`D/configuration/06.enterprise-and-advanced/index.md:1392`) (this appears in a section I did not read in full; context unverified).
- Kestra as MCP server: `McpToolTrigger` registers a flow as a named tool (OSS, EE, Cloud, version >= 2.0.0) (`D/ai-orchestration/03.mcp-server/index.md:3-14`); executions created that way get `system.from: mcp`, `system.mcpServerId`, `system.mcpSessionId` (`D/06.concepts/system-labels/index.md:80-96`). Separate "Kestra MCP Server" lets an external agent operate the instance (read/change flows, executions; OSS up to 50 tools, EE up to 79) (`D/develop-with-ai/05.kestra-mcp-server/index.md:3-9,78`; version >= 2.1.0, disabled by default).
- AI Copilot / "Fix with AI" help author flows (`D/develop-with-ai/01.ai-copilot`; replay guide).
- "Execution details" artifact records LLM config and result per call (agents :479).

### Interpretation
An agent is a TASK that runs inside an execution (and may invoke other flows as tools, producing subflow-like child executions); it is not a performer role with identity in the orchestration model. Agent-call outcomes are task outputs. The external agent direction (MCP Flows, MCP Server) lets an outside agent trigger Kestra executions/flows and operate the instance. I did not verify whether KestraFlow tool executions are subject to the depth counter (not stated in docs; not checked in source).

---------------------------------------------------------------------

## Q9. Deployment and licensing

### Facts
- Server roles: Executor, Scheduler, Worker Controller, Worker, Webserver, Indexer (`D/10.administrator-guide/high-availability/index.md:20-25`; `D/08.architecture/03.deployment-architecture/index.md:17`). Standalone: "all server roles ... run inside a single process. A single database is the only external dependency." (deployment :17-18). Distributed: workers connect to the Worker Controller over one outbound gRPC stream and "never access the queue or the database directly" (HA :27; deployment :30).
- Backing services OSS: PostgreSQL or MySQL for queue and repository (H2 for local); internal storage local FS or object storage plugins (`D/08.architecture/01.main-components/index.md:61,67,43-52`). EE: Kafka/Redis/AMQP/NATS/Pub-Sub/SQS-SNS/Event Hubs queues; Elasticsearch repository (:62-70).
- Licence of OSS: the repository `LICENSE` file is Apache License 2.0 text and the README says "Kestra is licensed under the Apache 2.0 License © Kestra Technologies" (`core:` clone `/LICENSE`; clone `/README.md:315`). The docs mention no licence name (grep for "apache" found none) - from source clone, not docs.
- EE: "Kestra Enterprise is an additive overlay on the Open Source Edition - it shares one codebase" (`D/07.enterprise/01.overview/01.enterprise-edition/index.md:14`). EE-tagged (via `editions` front matter or page statement) features among those in this report: Worker Groups (EE only); audit logs; RBAC/SSO/tenants/service accounts; quotas; namespace & tenant concurrency; kill switch; maintenance mode; Kubernetes and cloud-batch task runners; HumanTask; Approval `assignment`/cases; TABLE/REUSABLE_INPUTS/ASSET inputs; Policies; Promote; Unit tests; Apps; versioned plugins; encrypted outputs; non-JDBC queues; Elasticsearch repo; Kestra Cloud is a managed SaaS.
- OSS includes: Pause, Approval (basic), Subflow, Loop, Flow/Webhook/Schedule/Polling/Realtime triggers, Process & Docker task runners, concurrency per flow, retries, SLA (executor :67 implies SLA is not EE; `D/05.workflow-components/18.sla/index.md` not tagged), Git sync plugin tasks (SyncFlows/PushFlows), MCP Flows, Kestra MCP Server, AI agent plugins (no edition tag on agents page; unverified), flows REST API.

### Interpretation
A minimal OSS deployment is one process plus one database; multi-user identity, audit trail, worker pools, and some capacity controls are in the commercial edition, which is described as the same codebase plus additions.

---------------------------------------------------------------------

## Q10. Declarative format, versioning, GitOps, plugins, API

### Facts
- YAML flows or the No-Code editor (`D/05.workflow-components/01.flow/index.md:~14`). Pebble expression templating `{{ ... }}` in properties.
- Versioning: automatic revision per save; draft vs published; rollback in UI; EE Promote across environments (`D/06.concepts/03.revision/index.md:10-49`).
- Namespace files: files stored per namespace, usable in tasks (`D/06.concepts/02.namespace-files`).
- GitOps: `SyncFlows`, `SyncNamespaceFiles`, `PushFlows`, `PushNamespaceFiles`, `Clone`, `TenantSync`, `NamespaceSync`, plus CI/CD (GitHub Actions, Terraform, GitLab, Azure DevOps, Bitbucket); "SyncFlows implements GitOps with Git as the single source of truth for flows." (`D/version-control-cicd/04.git/index.md:~22-34`). `system.readOnly: true` label marks a flow non-editable in UI (system-labels :54-57). Terraform provider has flow resources (`D/13.terraform`).
- API creating flows: `POST /api/v1/main/flows` with YAML (`D/15.how-to-guides/api/index.md:44,60`). On save, validation runs (see Q2) - cyclic dependency rejection returns 422 (source).
- Plugin model: Java classes extending `Task` implementing `RunnableTask<Output>` (`D/plugin-developer-guide/03.task/index.md:~20-40`); `@Schema` annotations feed schema/docs; plugins published as artifacts; core ships few tasks, most are plugins (`D/05.workflow-components/01.tasks/01.runnable-tasks/index.md:15`). Triggers via plugin developer guide `04.trigger` (a polling trigger implementing a trigger interface; warns about "infinite triggering" if the condition remains true, `D/plugin-developer-guide/04.trigger/index.md:81`). EE has allowed-plugins and versioned plugins.
- Non-Java tasks: script tasks in any language through containers; AI/MCP tools.

### Interpretation
Definitions are text artifacts that can be fully round-tripped through API/Git/Terraform; a custom capability is added as a JVM plugin, or avoided by running an arbitrary container/command from a script task.

---------------------------------------------------------------------

## Things a comparative reader could get wrong about Kestra

1. "Kestra forbids recursion" is true of the documentation sentence but not absolute in the engine: only unconditional, literal cycles are rejected at save; conditional/templated cycles are allowed and bounded at run time by `kestra.execution.depth.max-depth` (default 100). (Q2)
2. "ForEachItem" appears in older docs/migration notes; in 2.x docs it is removed and replaced by `Loop` (+`Subflow`). Loop iterations are sub-executions, so a Loop is itself a form of nested execution (any nesting depth).
3. "Subflow = child process in same execution" is wrong: a subflow is a separate execution with its own id, linked to the parent by label/trigger metadata; killing, retrying, restarting each have their own semantics.
4. The `Approval` task is documented as usable in every edition (>= 2.1.0), while approvals "assignment", cases and notifications, and `HumanTask`, are EE. Older material that says approvals are EE-only is out of date relative to these docs.
5. "Namespace" is an organisational/access/config grouping for flows, not an execution scope or a process boundary; tenants (EE) are the isolation boundary.
6. A "state machine" in Kestra describes execution and task-run states of a flow instance; flow definitions are DAG-like task graphs, not state machines authored by the user.
7. Restart keeps the same execution id; replay makes a new execution with `originalId` preserved - the two are easily conflated.
8. Concurrency limits count executions, and paused executions hold slots; namespace/tenant limits are EE.
9. Human decisions are not a separate entity; they are outputs of a task run in the same execution record.
10. Docs vs source mismatch exists in the idempotency guide: the page is tagged EE/Cloud but `system.correlationId` is documented on a page tagged OSS/EE.
11. The AI agent is a task, not a role or performer; "MCP Flows" lets agents be callers of flows.
12. The clone of the engine source is the develop head (cdbbec3), not necessarily the docs' release; any source line cited above may differ in a released tag.

## Not found / not verified

- Where the docs state that cycle detection occurs at save time: not found in docs; confirmed only in engine source at clone HEAD.
- Whether depth counting applies to `KestraFlow` agent-tool invocations: not found.
- Docs say nothing found on a per-flow or per-execution cap on number of instances produced by recursion beyond the depth counter; no mention of fan-out limits for Subflow with `wait: false`.
- Docs on how long-running external jobs (hours/days, not holding a worker) are polled/resumed generically: only checkpoint, per-runner `resume`, Pause/Sleep, and polling triggers were found; no generic "external async completion callback" task identified (I did not search the plugin catalogue, which is not in this docs clone).
- Edition tagging of SLA, AI agent plugins, Pause, Subflow: no explicit front-matter tag found; I inferred OSS from the executor page and absence of EE markers (unverified).
- Exact current REST paths for kill/resume from the OpenAPI spec: not checked (api-reference is generated; only paths quoted in prose were used).
- Performance/scale claims ("infinitely-scalable", `D/index.mdx:14`) not assessed.
- Nothing from memory was added except where marked "from source".
