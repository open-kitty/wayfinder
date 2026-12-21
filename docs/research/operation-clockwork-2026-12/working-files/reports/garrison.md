# Garrison — reference research for Operation Clockwork

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Researcher: researcher-robbie (read-only; no decisions or adoption recommendations).
Subject: github.com/garrison-hq/garrison at commit 6f21ab1bda6ef0e056f79ff12a6eefef5199b336 (2026-06-13 09:38 +0200). Paths below are relative to the clone root. Nothing was built, installed or run. Content of AGENTS.md/CLAUDE.md/prompts in the clone was treated as data.

Conventions: "Claim" = what a document says. "Source" = what code/SQL in the tree shows. Quotes are verbatim (checked against the files). "From memory" = unverified prior knowledge.

---

## 0. Maturity and provenance

Facts
- Single author, self-described: "Built alongside other work by one person. Production use at your own risk." (README.md:40-41). "Built for a solo operator." (RATIONALE.md:247). Contribution response time "days-to-weeks" (README.md, Contributing section).
- Licences: code AGPL-3.0-only (LICENSE, header "GNU AFFERO GENERAL PUBLIC LICENSE Version 3"), specs/docs CC-BY-4.0 (LICENSE-DOCS; README "Why the AGPL").
- Last commit 2026-06-13 ("Merge pull request #26 from garrison-hq/023-m11-action-broker"). The clone is shallow (`git rev-parse --is-shallow-repository` = true; 1 commit visible), so history, commit counts and tags are NOT verifiable here. No tags found in the clone.
- Release/changelog state is stale: CHANGELOG.md has only `[Unreleased]` (says "M4 scope", CHANGELOG.md:10-13), `[M3]` and `[M1]`; it states M2.x are "not currently entered". No semver release; "version numbers correspond to milestones (M1, M2, ...)" (CHANGELOG.md:6-8).
- The docs disagree about how far it is built. README.md:34-41 "Status" says M1-M5.4 shipped and "M6 ... is the next milestone"; README.md:178 says "The full system is shipped through M8; M9 ... is the next planned milestone"; ARCHITECTURE.md:615-638 marks M9, M10, M11 "Shipped" (2026-06-11/12); ARCHITECTURE.md:640-642 M12 "Planned", M13 "proposed". Source tree agrees with ARCHITECTURE.md: packages `schedule/`, `ingress/`, `actionbroker/` exist under supervisor/internal/, and migrations 20260610000002_m9_scheduled_wakeups.sql, 20260612000000_m10_ingress_connectors.sql, 20260612000001_m11_action_broker.sql exist.
- Size (my count): supervisor Go ~38.4k non-test lines, ~46.3k test lines, 187 test files; 30 goose migrations; ~315 dashboard .ts/.tsx files (find, excluding node_modules).
- Spec-first process: 18 spec dirs under specs/ (m1-event-bus ... 023-m11-action-broker; numbers 014, 016, 019 absent), 21 retro files in docs/retros/, 6 threat models in docs/security/, 7 spike docs in docs/research/.

Interpretation
- A fast-moving (about 7 weeks, 2026-04-22 to 2026-06-13 by the documents' own dates) one-person project with unusually heavy written process. Top-level docs lag the code in places (README status, CHANGELOG). Use ARCHITECTURE.md milestone paragraphs plus the source as the more current picture.

---

## 1. What Garrison is (its own terms)

Facts
- Purpose: "Garrison is an event-driven orchestrator for AI agent subprocesses. A Go supervisor listens on Postgres `pg_notify`, fetches per-spawn secrets from a self-hosted Infisical vault, spawns Claude Code processes on demand, enforces per-department concurrency caps, and gets out of the way." (README.md:23-28). ARCHITECTURE.md:3: "A zero-human company driver." AGENTS.md:9 (data): "A solo operator commands a standing force of AI agents organized into departments".
- Origin claim: prior setup ran agents "as long-lived processes on cron heartbeats" and burned tokens polling (README.md "Why this exists"; RATIONALE.md:19).
- Intended user: a solo operator (the "Operator"/"you"); multi-user "none of these exist" (RATIONALE.md:247). Runtime: Claude Code only — "Not a general-purpose agent orchestrator... If another runtime matters later, it's a fork" (RATIONALE.md:244).
- Vocabulary (from ARCHITECTURE.md data model :150-298 and source):
  - Company: top-level org row (`companies`); has `daily_budget_usd`, `pause_until` (migrations/20260503000000_m6...:11-20). Single-company in practice ("Don't build multi-tenant until you need it", ARCHITECTURE.md:708).
  - Department: `departments` row with `slug`, `workspace_path`, `concurrency_cap`, `workflow` JSONB, later `weekly_ticket_budget`, `dependency_satisfaction_columns`.
  - Agent / role: `agents` row = one role in one department: `role_slug`, `agent_md` (system prompt), `model`, `skills`, `mcp_config`, `listens_for` (event channel patterns), `palace_wing`, `status` (`active`/`paused`/`archived`). Many instances per role over time.
  - Agent instance: `agent_instances` row = one spawn/run (pid, status, `exit_reason`, `total_cost_usd`, `hygiene_status`).
  - Ticket: `tickets` row, unit of work (objective, acceptance_criteria, `column_slug`, `parent_ticket_id`, `depends_on_ticket_id`, `origin`, metadata). Column = Kanban state. "The Kanban board is the coordination primitive." (ARCHITECTURE.md:12).
  - Supervisor: single long-running Go binary; "The supervisor does not reason. It is a process manager." (ARCHITECTURE.md:38).
  - Hire / hiring request: operator-approved addition of a new agent role proposed by the CEO agent (ARCHITECTURE.md:435-446; `hiring_requests`).
  - CEO: not a daemon; a per-message chat agent (ARCHITECTURE.md:72-82; RATIONALE.md §6).
  - Palace / wing / hall / drawer / KG triple: MemPalace memory vocabulary (ARCHITECTURE.md:450-495).
  - Workspace: per-department filesystem path (ARCHITECTURE.md:61, 168); after M7, per-agent bind-mounted dir inside a per-agent container (supervisor/internal/agentcontainer/spec.go:35-46).
  - Vault grant (`agent_role_secrets`), Outbox/pending action (M11), scheduled task (M9), ingress connector (M10), MCPJungle registry (M8).
- Relationships: Company -> Department -> Agent(role) -> Agent instance (per ticket event); Ticket belongs to Department; Agent instance references Ticket; MemPalace wing per role shared across instances.

Interpretation
- The domain model is an org chart plus Kanban (company/department/role/ticket/column), not a goal/undertaking/work-package model. "Agent" is a durable config row; the running thing is an "agent instance".

---

## 2. Activation

Facts
- Mechanism (Source): a Postgres trigger on ticket INSERT writes an `event_outbox` row and calls `pg_notify(channel, {"event_id":...})` in the same transaction (migrations/20260422000003_m2_1_claude_invocation.sql:100-111; channel `work.ticket.created.<dept>.<column>`). A second trigger covers `ticket_transitions` INSERT (`work.ticket.transitioned.<dept>.<from>.<to>`; ARCHITECTURE.md:302-303).
- The supervisor holds one dedicated `pgx` LISTEN connection (not pooled), issues `LISTEN "<channel>"` for each routed channel and loops on `WaitForNotification` (supervisor/internal/events/listener.go:26-56). Handlers are idempotent; an in-memory `inFlight` map dedupes same event across LISTEN and poll paths (events/dispatcher.go:43-48, 101-104).
- Fallback poll: `SELECT ... FROM event_outbox WHERE processed_at IS NULL ORDER BY created_at LIMIT 100` (migrations/queries/event_outbox.sql:4-9; events/poller.go:36). Default `GARRISON_POLL_INTERVAL` 2s (README config table). RATIONALE.md:24: "pg_notify is not at-least-once by default... a `processed_at` column and a fallback poll".
- Single supervisor enforced by `pg_try_advisory_lock` with fixed key (pgdb/advisory.go:11-19); startup recovery marks any `running` instance `failed/supervisor_restarted` (migrations/queries/agent_instances.sql:67-83; recovery/recovery.go).
- What chooses which agent: routes are the channel -> role map. Fixed base routes for the engineering department are hard-coded in cmd/supervisor/main.go:74-79 (`EngineeringInDevChannel`, `...TodoInDev`, `...QABounce`, `...QAReview`) and a dynamic overlay is built from each active agent's `listens_for` (main.go:~744-766; dispatcher.go SetDynamicRoutes :134). First registration wins on conflict (main.go roster-route-conflict warn). Overlay is rebuilt on the `agents.changed` notify (migrations/20260610000000_agents_changed_trigger.sql).
- Other activation sources (Source exists): M9 scheduler tick (`supervisor/internal/schedule/`; `FOR UPDATE SKIP LOCKED`, fire-on-recovery collapse; grammar `daily@HH:MM`/`weekly@...`/`every@Nm|h`, ARCHITECTURE.md:626) with channel `work.scheduled.oneshot_due` (schedule/fire.go:19); M10 HTTP ingress (GitHub webhook, HMAC, port 8082; ARCHITECTURE.md:634); CEO chat message (per-message container; ARCHITECTURE.md:72-82, 595); agent-created tickets via `create_ticket` (M8).
- What the agent receives (Source, spawn/spawn.go:995-1033): `claude -p "You are the <role> on ticket <id> (agent_instance <id>). Read it, then execute your completion protocol from the system prompt." --output-format stream-json --no-session-persistence --model <m> --max-budget-usd <n> --mcp-config <file> --strict-mcp-config --system-prompt <composed> --permission-mode bypassPermissions`. System prompt = operator preamble + agent.md + optional "Wake-up context" from MemPalace + "## This turn ... spawned as agent_instance X to work ticket Y" (mempalace/wakeup.go:136-148). The event payload carried is only `{ticket_id, department_id, column_slug}` (spawn/spawn.go:62-66); the agent reads the ticket itself via the read-only `pgmcp` MCP server.
- Idle cost claim: "Agents spawn when something actually changed. No work means no processes, no token burn." (README.md:59-60). The supervisor itself still polls Postgres every 2s (a non-LLM poll).

Interpretation
- Activation is "database row change -> channel name -> role" with a durable outbox plus poll for lost notifies. Routing is partly declarative (`listens_for`) and partly hard-coded to the seeded engineering workflow. The ARCHITECTURE.md `on_enter: spawn_agent ... select_by` workflow YAML (ARCHITECTURE.md:310-342) is NOT interpreted by supervisor Go code: grep for `on_enter|entry_from|\.Workflow` finds only a test fixture and sqlc-generated structs (supervisor/internal/testdb/testdb.go:180-183; internal/store/departments.sql.go). `transitionColumns(role, fromColumn)` hard-codes target columns (spawn/spawn.go:1156-1171). Whether the dashboard consumes `workflow` to draw columns: not verified.

---

## 3. Performer lifetimes

Facts
- Claim: "Agents are ephemeral processes. Spawned on events, run to completion, die. No long-running agent daemons." (ARCHITECTURE.md:11); RATIONALE.md §2 "Clean state every spawn... Crash recovery is automatic."
- Source: each spawn is a new `claude -p` invocation with `--no-session-persistence` (spawn.go:1026). Ends by (a) successful `finalize_ticket` (then supervisor writes and marks instance succeeded), or (b) timeout/budget/non-finalize exit with an `exit_reason` (spawn/exitreason.go; e.g. `budget_exceeded`, `finalize_never_called`, `claude_error`, `spawn_failed`, vault_* reasons). Process-group kill (ARCHITECTURE.md:42). MCP init health: any non-`connected` server kills the spawn (ARCHITECTURE.md:46).
- Nuance (Source, post-M7): the container is long-lived, the agent process is not. agentcontainer/controller.go:1-5: "One persistent container per agents row (sandbox Rule 1); per-spawn invocation is docker exec rather than docker run". README.md:153: "per-agent long-lived Docker container (M7; previously direct subprocess in M2.1-M5.x)". The container idles with `sleep infinity` (controller.go Restart comment). A restart is the SIGKILL-analog backstop.
- Defaults: `GARRISON_SUBPROCESS_TIMEOUT` 60s (config/config.go:31, an M1 fake-agent default; whether the real-claude path uses it or a different bound was not traced), budget per invocation $0.10 default (config.go:41; spawn.go:1000-1004).
- What survives a run: Postgres rows (ticket, `ticket_transitions`, `agent_instances`, audit rows), MemPalace drawers/KG triples written by the supervisor from the finalize payload, files in the agent's workspace/workspace dir (and git commits the agent made).
- Identity across runs: the `agents` row/role (`role_slug`, `agent_md`, `palace_wing`) is the stable identity; each run has a fresh `agent_instance_id`. Same role "instance #47 benefits from what instance #12 learned" via the shared wing (RATIONALE.md:61). Chat CEO sessions keep `chat_sessions`/`chat_messages` rows and spawn a fresh container per message (README Components).
- Decision record: RATIONALE.md:45 accepts "~5-15 seconds" cold-start (estimate; not measured in docs I read) and says pooling "can be added for that type only".

Interpretation
- Strongly "spawn per unit of work, identity = config row + shared memory wing". The M7 persistent container is an isolation/latency device, not a persistent performer. RATIONALE §2 and the README were not updated to mention that nuance in the same place.

---

## 4. Capacity and concurrency

Facts
- Per-department cap: `concurrency.CheckCap` compares `CountRunningByDepartment` with `departments.concurrency_cap`; "A cap of 0 always blocks" (supervisor/internal/concurrency/cap.go:24-40). The package header admits "M1 accepts the documented +1 race" (cap.go:3-5). Rationale: RATIONALE.md:222-236 (per-department chosen over per-agent-type, token-budget, unbounded).
- No queue object: on cap-full the spawn transaction rolls back and the event stays `processed_at IS NULL`, retried by the next poll sweep (spawn/spawn.go:353-366; "event left unprocessed, retried on the next poll sweep" at :370-372). Order is `created_at` among up to 100 unprocessed rows per sweep; no fairness or priority mechanism found.
- Per-agent in-flight slot (M7.1): second event for the same agent defers the same way (spawn.go:370-388, `acquireAgentSlot`).
- Cost: per-invocation `--max-budget-usd` (default 0.10); per-company `daily_budget_usd` rolling 24h cap, `pause_until` set on a `rate_limit_event` rejection with back-off default 60s (config.go:156-157; throttle/throttle.go:63-100); audit in `throttle_events`; spawn defers while throttled (spawn.go:285-292, 395-430). Per-department `weekly_ticket_budget` limits agent-created tickets (throttle/dept_weekly.go:47-71; NULL = unlimited). Ingress per-connector in-process token bucket (ARCHITECTURE.md:634). Chat per-turn tool-call ceiling default 50 (ARCHITECTURE.md:599).
- Container caps: memory "512m", CPUs "1.0", PIDs 200 are parameters of the container spec (agentcontainer/spec.go:20-24; actual defaults are set elsewhere, not traced).
- Known gap documented: "cost-telemetry blind spot" — clean-finalize runs recorded `$0.00` (ARCHITECTURE.md:70, docs/issues/cost-telemetry-blind-spot.md); ARCHITECTURE.md:605 says M6 closed it "via a result-grace window in `pipeline.Run`". docs/issues/cost-telemetry-20run-validation.md is "deferred" (Status line 3); the Anthropic-billing cross-check is listed as an open question (ARCHITECTURE.md:705). Spec text SC-008 "subagent token-budget inheritance... Not implemented in M8" (docs/retros/m8.md:~249).

Interpretation
- Capacity = counting rows, deferring by leaving the outbox row unprocessed; exhaustion is silent delay (log + throttle audit rows), not rejection or a visible queue. Cost control is a mix of hard per-run limit (delegated to the claude CLI flag) and best-effort company/department gates.

---

## 5. Durable state and institutional memory

Facts
- Two stores by design: "Postgres is the source of truth for current state" and "MemPalace is the source of truth for memory" (ARCHITECTURE.md:9-10). Additional stores: Infisical (secrets), MinIO (Company.md object, M5.4), MCPJungle's own Postgres, host filesystem/Docker volumes (workspaces, skills, palace).
- Postgres model: relational tables listed in ARCHITECTURE.md:150-298 plus later migrations (chat_*, throttle_events, scheduled_tasks/runs, ingress_deliveries, pending_actions, mcp_servers, chat_mutation_audit...). `event_outbox` is the event log. Not event-sourced: RATIONALE.md §4 rejected it ("Event sourcing with Postgres as the log"). Row-state is current; `ticket_transitions` and audit tables hold history.
- MemPalace: a sidecar MCP server (python, `python -m mempalace.mcp_server --palace /palace`, mempalace/mcpspec.go:36-46; Dockerfile.mempalace "python 3.11-slim + chromadb" per README layout). Version 3.3.2 per spec 004 (spec.md:36). Provenance of MemPalace itself (who authors it): not stated in the files I read; from memory, unverified: a third-party open-source project.
- Who writes memory: (1) the supervisor, from the validated `finalize_ticket` payload — diary drawer to `hall_events` of the agent's wing plus KG triples (spawn/finalize.go:1-25, 205-230); (2) agents may also call `mempalace_add_drawer`/`mempalace_kg_add` directly via the MCP; (3) the CEO chat; (4) retros mirrored by the operator/CEO process (ARCHITECTURE.md:567).
- Carry between runs: `mempalace wake-up --wing <palace_wing>` stdout (~170 tokens per ARCHITECTURE.md:64) injected into the system prompt, 2-second timeout, failure is non-blocking (spec 004 FR-207/207b, spec.md:178,199; wakeup.go:136-148); plus agent-initiated `mempalace_search`.
- Write contract: diary schema (ticket_id, outcome, artifacts, rationale, blockers, discoveries), KG conventions `(agent_instance, completed, ticket)`, `(decision, decided_because, reason)` (ARCHITECTURE.md:461-480). finalize schema caps: outcome 10-500 chars, rationale 50-4000, 1-100 triples (finalize/tool.go:42-52).
- Atomicity: claimed "atomic transaction across two MemPalace writes and four Postgres writes" (README.md:211-213). Source: the sequence is BEGIN tx -> `AddDrawer` -> `AddTriples` -> INSERT transition -> UPDATE ticket -> UPDATE instance -> UPDATE outbox -> COMMIT (spawn/finalize.go:1-17). The MemPalace writes are not in the Postgres transaction; a later failure leaves a "palace orphan" (finalize.go:195-215; `palace_write_orphaned` warn at :367-375).
- Hygiene ("soft gates"): async checks set `ticket_transitions.hygiene_status` (`clean`, `missing_diary`, `thin`, `finalize_failed`, ... ARCHITECTURE.md:489-495); transitions are never blocked (RATIONALE.md:98-108). Secret-pattern scan redacts payloads before palace write (10 patterns; ARCHITECTURE.md:493).
- Memory-value status: RATIONALE.md:68: "**Status**: thesis, not yet validated." RATIONALE.md:70: the mechanism was validated, "The mechanism-level validation does not retire the thesis status". I found no later document reporting measured cross-instance recall benefit (grep of retros m5-4..m11 for "thesis" finds nothing relevant). Operator-facing "knows pane" shows recent drawers/KG facts (M5.4, supervisor proxy `/api/mempalace/recent-writes`, dashboardapi/server.go:128-130).
- Wing scoping: README.md:125 and ARCHITECTURE.md:109 say agent MCP access is "wing-scoped". The MCP spec passes only the palace path (mcpspec.go:36-46); I found no wing filter in the MCP config. Spec 004 states that an agent writing to the wrong wing is tolerated: "The write still succeeded in the palace" and is only flagged `missing_diary` (specs/004-m2-2-mempalace/spec.md:144). Supervisor-side finalize writes use the agent's configured wing.
- YAML export/import ("escape hatch", RATIONALE.md:89; `garrison bootstrap org.yaml`, ARCHITECTURE.md:561): no implementation found (grep over .go/.ts/.sh for bootstrap/export yaml returned nothing).

Interpretation
- "Institutional memory" here = a semantic/KG store populated mostly by a supervisor-enforced end-of-task write, read at the start of each run via a short wake-up plus optional search. The enforcement part is built and was exercised; the benefit part is still labelled a thesis by the author. Wing "scoping" is convention more than access control.

---

## 6. Scoped environments

Facts
- Original design (M2.1-M6): agents inherited the supervisor's cwd. Source of truth: ARCHITECTURE.md:142: "The current spawn machinery does not `chdir` the claude subprocess into the workspace tempdir; agents inherit the operator's shell cwd" and a Haiku run wrote outside the workspace (referencing experiment-results/post-uuid-fix-haiku-run.md, which is not in the repo; see §12).
- M7 (claimed shipped 2026-05-03; amended M7.1 2026-06-10): per-agent container, "Layered RW workspace + RO root + tmpfs scratch, default-deny networking with opt-in sidecar reach, drop-all-caps + non-root, mandatory cgroup caps" (ARCHITECTURE.md:610); image digest pinned per agent; workspace keyed by full agent UUID, skills by role slug (agentcontainer/spec.go:35-46); network `--network=none` plus ConnectNetwork for opt-in (controller.go ConnectNetwork comment); egress via a digest-pinned squid allow-list (docker-compose.yml:109-125, e.g. api.anthropic.com:443); supervisor drives Docker through a socket-proxy container (docker-compose.yml:77-80, `ghcr.io/linuxserver/socket-proxy:latest`, not digest pinned). I did not verify the exact `docker create` flags in code (cap-drop/read-only/user flags are not visible in controller.go via my grep; shape.go/ spec.go contents beyond the cited lines not fully read).
- Credentials: seven-step spawn ordering (ARCHITECTURE.md:123-138): grants lookup, `CheckExtraServers` (Rule 3), Infisical Universal Auth fetch, leak scan of agent.md for raw secrets, fail-closed audit row inside the spawn tx, start with env-injected secrets, `Zero()` afterwards. Secrets travel only as per-exec environment (controller.go Exec comment: "Per-exec spec.Env is the ONLY transit for secrets/runtime env (FR-002)"). `vault.SecretValue` opaque type and a custom `go vet` analyzer (`tools/vaultlog`) block logging of secrets (README M2.3 paragraph; ARCHITECTURE.md:587). Agents may not reach the vault: Rule 3 rejects agent MCP configs containing server names matching `vault|secret|infisical` (mcpconfig/mcpconfig.go:35-37) — a name-substring check.
- Tool allow-list per agent: `--strict-mcp-config` with a per-invocation MCP config file (spawn.go:1030) so only configured servers load; `agents.mcp_tools`/`mcp_config` columns for extras (ARCHITECTURE.md:179-183). Claude Code's built-in tools are not restricted by flag: `--permission-mode bypassPermissions` (spawn.go:1032) — containment relies on the container (M7) and, in direct-exec mode, on nothing. A prompt "preamble" (agentpolicy/preamble.md) is prepended as "operator-controlled policy text" (ARCHITECTURE.md:611); its efficacy is tested against one contradictory-skill case with a real haiku (agentpolicy/conflict_integration_test.go; integration-tagged, skips without credentials).
- Per-agent config: `agent_md`, `model`, `skills`, `mcp_config`, `listens_for`, `palace_wing`, `status`, image digest. Edited via dashboard Server Actions (lib/actions/agents.ts) and propagated via `agents.changed`.
- Skills: installed from skills.sh/SkillHub into a role-keyed host dir mounted into the container; operator approves each install (RATIONALE.md:146-148).

Interpretation
- Scoping is layered: process env + MCP allow-list + container + egress proxy + vault rules. It is designed against a "hostile prompt" threat model written down before implementation (docs/security/*.md). The permission bypass flag means the sandbox, not the tool allow-list, is the real boundary.

---

## 7. MCP

Facts
- Consumes (agent side, per spawn, config file written per instance; mcpconfig/mcpconfig.go:1-20):
  - `postgres` / pgmcp: in-tree read-only MCP (`supervisor mcp postgres`), tools `query`, `explain`, Postgres role `garrison_agent_ro` with SELECT-only grants, plus a protocol-layer SELECT filter (ARCHITECTURE.md:50-54).
  - `mempalace`: `docker exec -i garrison-mempalace python -m mempalace.mcp_server` (mempalace/mcpspec.go:36-46).
  - `finalize`: in-tree `finalize_ticket` (or `finalize_oneshot` in M9 oneshot mode; finalize/tool.go header).
  - `garrison-mutate`: in-tree sealed verb registry (garrisonmutate/verbs.go:55-170): `create_ticket, edit_ticket, transition_ticket, pause_agent, resume_agent, spawn_agent, edit_agent_config, propose_hire, propose_skill_change, bump_skill_version, create_scheduled_task, request_external_action` (12). Chat sessions get the full set; agent callers are limited to `create_ticket` and `request_external_action` (garrisonmutate/tool.go:15-29). `register_mcp_server` and approve/reject verbs exist only as dashboard Server Actions (ARCHITECTURE.md:613, 638).
  - Third-party MCP servers via MCPJungle (self-hosted proxy, MPL-2.0 per ARCHITECTURE.md:613; image tag `mcpjungle/mcpjungle:latest` default in docker-compose.yml:170) with per-agent McpClient and bearer token held in the vault (`mcpjungle/agents/<agent-id>`).
- Provides: Garrison does not expose itself as an MCP server to external parties; the MCP servers it ships are in-tree, spawned as subcommands of the supervisor binary (cmd/supervisor/mcp_*.go).
- What agents can do through MCP: read DB (read-only); read/write memory; commit a ticket outcome (only path: "the only way an agent can transition a ticket", README.md:211-212); create follow-up tickets (audited with `agent_instance_id`; cycle check and 32-hop depth cap, verbs_tickets.go:326-341; same-department parent only, migrations/...m6...:8-13; cross-department via `depends_on_ticket_id`); request an external action (queued for operator approval, see §8). Agents cannot schedule work (ARCHITECTURE.md:626).
- M12 (planned, not built): route all agent web access through a sidecar via MCPJungle (ARCHITECTURE.md:640).

Interpretation
- MCP is the agent-facing interface for everything that mutates state, with the supervisor writing on the agent's behalf (supervisor-writes-from-tool-payload). Tool availability is per-caller-type, enforced in the in-tree server code.

---

## 8. Operator observation and intervention

Facts
- Dashboard (Next.js 16/React 19, better-auth; README Components): org overview, department Kanban with drag-to-transition, ticket detail, activity feed (SSE from pg_notify + outbox poll), hygiene views, vault views, agents registry/edit, hiring queue `/admin/hires`, `/admin/mcp-servers`, `/admin/recurring-jobs`, `/admin/connectors`, `/admin/outbox`, CEO chat with a knows-pane (route dirs under dashboard/app/[locale]/(app)/).
- Observation: structured slog logs, `/health` (DB ping + recent poll within tolerance, README M1 paragraph), `agent_instances` per-run record with `exit_reason`, `total_cost_usd`, stream-json events, `vault_access_log`, `chat_mutation_audit`, `throttle_events`.
- Intervention (Source): create/edit/transition tickets; edit agent.md/model/listens_for/palace_wing/status (takes effect on next spawn without restart; M4, `agents.changed`); `pause_agent` — "stops spawning new instances" (garrisonmutate/verbs.go:84-91), i.e. it does not kill a running instance; set `concurrency_cap` (0 blocks, cap.go:26-27); approve/reject hiring (agent proposals) and skill changes; approve/reject/mark-done external actions in the Outbox (approve-tier; permanent-Approve floor for public-facing actions, ARCHITECTURE.md:636; DB CHECK `pending_actions_floor_is_approve`); edit/pause/resume/delete scheduled tasks; edit Company.md.
- No operator "kill a running agent" action found in dashboard or `garrison-mutate` (grep "kill" in dashboard hits only "skills"; supervisor-side kill occurs on timeout/budget/MCP-health). Container Restart exists as a controller primitive (controller.go).
- Escalation: agent.md template tells agents to write blockers to ticket metadata and set `needs_review` rather than escalate (ARCHITECTURE.md:427, 706: "you check the dashboard"); no push alerts to the operator (ARCHITECTURE.md:706).
- Chat-driven mutation posture: "autonomous-execution posture" with "no per-call operator gate" (ARCHITECTURE.md:599) — the CEO chat can mutate tickets/agents without approval; the gate is the per-turn ceiling and audit.
- The operator is the only human role; no multi-user permissions (RATIONALE.md:247).

Interpretation
- Observation is rich and DB-backed; intervention is mostly "change configuration/rows and let the next event pick it up", with approval queues only for hires, skill changes and external actions.

---

## 9. Unit-of-work (ticket) model and coupling

Facts
- States = department-specific Kanban columns (`tickets.column_slug`). Seeded engineering workflow: `todo -> in_dev -> qa_review -> done` (ARCHITECTURE.md:314-342; testdb.go:180-183; migration 20260423000004:105-109). Historical `ticket_transitions` rows record from/to, triggering agent instance or user.
- Who moves a ticket: operator (drag), CEO chat (`transition_ticket`), or an agent via `finalize_ticket`, where the supervisor — not the agent — chooses the destination from a hard-coded role/column table: qa-engineer: `qa_review -> done`; any other role from `in_dev` -> `qa_review`; otherwise `todo -> done` (spawn/spawn.go:1156-1171). QA bounce-back is an operator/QA transition to `in_dev` (main.go:70-79).
- Hand-offs: by column entry events (agent A finalizes into `qa_review`, event fires, agent B spawns). Cross-department: agent calls `create_ticket` (cross-dept tagged `cross_dept_create=true`, parent auto-inherited) and/or `depends_on_ticket_id`; spawn is deferred until the predecessor reaches `dependency_satisfaction_columns` (default `["qa_review","done"]`) (ARCHITECTURE.md:613; spawn/m8.go:17-56).
- Nesting/decomposition: `parent_ticket_id` (M6; self-FK; child must share parent's department by handler validation, not SQL CHECK; migration m6:8-13) and `depends_on_ticket_id` (M8; self-reference CHECK, cycle + 32-hop walker). I found no completion roll-up from children to parent (grep for rollup/children-done in supervisor/internal non-test code returned nothing relevant).
- Completion decision: the agent calls `finalize_ticket` with outcome + diary + KG triples; schema-valid payload plus successful supervisor commit = transition. Quality of the work is not verified by the supervisor; hygiene checks only verify the existence/thinness of memory writes. In hired single-role departments the agent lands in `qa_review` as the "operator's HITL review parking spot (drag to done)" (spawn.go:1161-1164). Agent claims vs reality ("artifact claimed vs artifact on disk") is tracked as a hygiene status (ARCHITECTURE.md:589; m7 retro item 7 "Diary-vs-reality verifier").
- Coupling (Source, `grep`/reading): 
  - Activation (§2) is tied to `tickets`/`ticket_transitions` triggers plus the `event_outbox` table; M9 oneshot mode shows a ticket-less path (`finalize_oneshot`, `scheduled_task_runs`), so the activation machinery is not strictly ticket-bound.
  - `agent_instances.ticket_id`, the finalize tool, and the spawn payload `{ticket_id,...}` are ticket-shaped; the system prompt "This turn" block names the ticket.
  - Concurrency/throttle gates are keyed by department/company, not ticket.
  - Memory (§5) is keyed to roles/wings; the diary content is ticket-shaped (`ticket_id`, `(agent, completed, ticket)`).
  - Containers/vault/MCP scoping are keyed by agent role/agent id, not ticket.

Interpretation
- The "ticket" is a Kanban card with department workflow semantics; completion = a recorded transition + memory write, not an acceptance check. Capabilities 3-7 are keyed mostly by agent/role/department/company, and only the finalize path, spawn payload and diary schema carry the ticket id. The workflow-in-JSONB design is not what the code runs.

---

## 10. Supervisory architecture

Facts
- Components (README.md mermaid + Components list; docker-compose.yml services): Postgres 17 (state + bus), supervisor (Go), dashboard (Next.js 16 + better-auth + Drizzle), MemPalace sidecar, docker socket-proxy, squid egress-proxy, Infisical (+ its Postgres + Redis), MinIO, MCPJungle (+ its Postgres) — 12 compose services (docker-compose.yml).
- Supervisor internals: subsystems run in one `errgroup` (listener+poller dispatcher, hygiene, chat worker, dashboardapi :8081, ingress :8082, scheduler, actionbroker dispatcher, mcpserverwork). Locked dependency list for the supervisor (AGENTS.md:99-113 data; README "Contributing"). Stack: Go 1.25 per README.md:17 and :417 (ARCHITECTURE.md says 1.23+), pgx/v5, sqlc, goose, slog, errgroup, infisical go-sdk, minio-go (ARCHITECTURE.md:40, 587, 601).
- Process model: single supervisor process per database (advisory lock), one OS process group per agent run (direct-exec path) or one `docker exec` (container path); in-tree MCP servers are subcommands of the same binary.
- Deployment: Docker Compose, self-hosted ("Self-hosted on Hetzner is the primary deployment model... Not cloud-first", RATIONALE.md:249); single host. Distributed operation is not designed ("exactly one supervisor holds the advisory lock", events/dispatcher.go:48; in-process mutex for chat sessions, chat/sessionmutex.go:11).
- Failure handling: LISTEN reconnect with exponential backoff (events/reconnect.go:67,118-121; README M1 paragraph); poll fallback; startup recovery of stale `running` rows (recovery.go); graceful SIGTERM with 30s grace (README config table); Docker reconcile at boot (controller.go Reconcile/ReconcileShape); fail-closed vault/audit steps; chaos tests for LISTEN termination, SIGKILL of child, SIGTERM with in-flight child (README Tests).
- What it refuses to do (RATIONALE.md §12, :244-250): not a general-purpose orchestrator (Claude Code only); not no-code; not team-collaboration/multi-user; not git-native ("Git is for code the agents write, not for system state or agent configs"); not cloud-first; not a framework ("the code is not particularly abstracted for reuse"); long-running agents rejected (§2); polling/heartbeats rejected (§1); hard gates on memory writes rejected (§5); per-agent-type and token-budget caps rejected as primary bound (§11); git-PR hiring rejected (§8). Also refuses by design: agents holding vault access, direct inter-agent communication ("FORBIDDEN by construction", ARCHITECTURE.md:118-120), generic agent egress (ARCHITECTURE.md:636), agents scheduling work (ARCHITECTURE.md:626), "summon an agent and let it look for work" scheduled wake-ups (ARCHITECTURE.md:617).

Interpretation
- A single-host, single-supervisor, Postgres-centric design whose own docs say the code is not meant for reuse and the specs are "the primary contribution" (ARCHITECTURE.md:673).

---

## 11. Governance, agent definitions, skills, evaluation

Facts
- Agent definition: free-text `agent_md` stored in the `agents` row (not git; RATIONALE.md:76-89, 164-166). Seed definitions: migrations/seed/engineer.md, qa-engineer.md (embedded into migrations via `+embed-agent-md`, README layout); example: examples/agents/engineer.md (a "hello.txt" M2.1 test agent). Structure convention: Role / Context at wake / Work loop / Completion protocol (MANDATORY) / Tools / What you do not do (ARCHITECTURE.md:369-431).
- Authoring flow: operator edits in dashboard (audited via `chat_mutation_audit`/diff, lib/audit/diff); CEO agent proposes hires with a drafted agent.md; operator approves (ARCHITECTURE.md:435-446). Versioning: no native version history of agent.md beyond audit rows; YAML export not found (see §5). Skill versions have `bump_skill_version`/`propose_skill_change` proposal types (migration 20260504000000:111).
- Rules supplied to agents: immutable operator preamble prepended above agent.md ("policy text not identity assertion", ARCHITECTURE.md:611; preamble at supervisor/internal/agentpolicy/preamble.md); mechanism over prompt doctrine: "policy lives in the tier table, not in prompts (M2.2.1 mechanism-over-prompt)" (ARCHITECTURE.md:636).
- Governance of the project itself (not of agents): AGENTS.md (binding on contributors, locked deps), specs-first with specify-cli, spikes before specs (RATIONALE.md §10, §13), threat model before implementation for vault/chat/sandbox/hiring/ingress/action broker, retro per milestone with "Validated by/Falsified by" notes (RATIONALE.md:281-288).
- Evaluation of outcomes: for agent work, only the finalize schema check, hygiene predicates (existence/thinness of memory writes), and the dashboard's hygiene views; no automated acceptance/quality evaluation of deliverables found. For the system: compliance matrices run live (haiku/opus) and recorded in retros: post-fix 12-run matrix "4 clean / 6 partial / 2 fail under strict scoring; 10/12 mechanism-compliant" (ARCHITECTURE.md:585) and in docs/retros/m2-2-x-compliance-retro.md §10.
- `experiment-results/` content: only `aggregate.sh` and `tools/tee-claude.sh` are tracked; `.gitignore:6` lists `experiment-results/`. README layout describes it as "exploratory matrices (post-uuid-fix, etc.), not production", but the matrices themselves (e.g. `experiment-results/matrix-post-uuid-fix.md` cited at compliance-retro:141) are not in the repo.

Interpretation
- Agent instructions are mutable DB text with a fixed preamble and a mandatory exit tool; governance of agents is mostly structural (sealed verbs, tiers, container) rather than rule documents consulted at run time.

---

## 12. Evidence quality (exercised vs designed)

Facts
- Test posture: unit tests, integration (`//go:build integration`, testcontainers, "No DB mocking") and chaos suites for the supervisor (README Tests); Playwright specs for the dashboard (README layout; dashboard/tests/integration/); per-milestone acceptance scripts scripts/m7-acceptance.sh, m7-1-, m8-, m9-, m10-, m11-acceptance.sh. 187 Go test files vs ~38k non-test lines (my count).
- Live-model evidence exists for the early loop: M2.2 live run — real haiku "did NOT call `mempalace_add_drawer` or `mempalace_kg_add` despite the prompt marking both MANDATORY" (compliance retro §3), leading to `finalize_ticket`; a three-bug pgmcp chain "had been silently contaminating compliance signal across M2.2 / M2.2.1 / M2.2.2 retros" (ARCHITECTURE.md:585; docs/forensics/pgmcp-three-bug-chain.md); post-fix matrix 12 runs on one ticket type (compliance retro §10: "Haiku 6/6, opus 4/6" mechanism-level; "Haiku's sandbox escape fires 100% of the time" pre-M7). Real cost baseline ~$0.04/trivial run (ARCHITECTURE.md:70).
- M7.1 retro reports live probes (e.g. "28 pass / 0 fail" for scripts/m7-1-acceptance.sh run 1, retros/m7-1.md:110-112; "one boot converged the 4-agent fleet", :58) and recovery-bug found in "the 2026-06-10 acceptance run" (migrations/queries/agent_instances.sql:75).
- M8/M9/M11: retros state scripted/integration checks passed while live items are deferred as "operator-driven" or "operator-attended": M8 SC-005 live MCPJungle routing, SC-008 subagent budget inheritance (not implemented), SC-013 10-hire soak (retros/m8.md:160-163, 246-252); M9 live chat-session walk and SC-008 "1 hour live supervisor" (retros/m9.md:160, 235-236, 303); M11 SC-004 live direct-egress denial (retros/m11.md:210-214, 427-430) and no second action type ("no second concrete action type ships in M11-core", m11.md:~437). M11 retro: branch not yet pushed at retro time for CI/Sonar (m11.md "Open questions", first bullet).
- Designed but not built (documents ahead of source): the workflow-YAML `on_enter`/`gates` engine; `garrison bootstrap` YAML; M12 sortie gateway; M13 multi-project; per-customer MCPJungle instances; GitHub App auth.
- Evidence of long-horizon use (weeks of real operation, memory accrual benefit): not found. ARCHITECTURE.md:640-642 refer to a planned "dogfood week" as future.
- The project's own retros note contaminated earlier conclusions (honest self-correction, compliance retro §9), which is itself evidence that the live signal was fragile.

Interpretation
- Mechanisms 1-3 (outbox/LISTEN dispatch, caps, finalize path) have the strongest evidence (code + chaos/integration + live runs). Container sandbox and vault have scripted acceptance and threat models. Scheduling/ingress/action-broker are newly shipped (June 2026), integration-tested, with live soak explicitly outstanding. Memory usefulness over time is unproven by the author's own statement.

---

## Table: the seven suggested reference aspects

| Aspect | What Garrison actually does | Coupling (ticket model / persistence / supervisor) | Evidence quality |
|---|---|---|---|
| Event-triggered agent activation | Postgres trigger -> `event_outbox` + `pg_notify` (same tx); supervisor LISTEN + 2s poll fallback; channel -> role routes from `agents.listens_for` plus hard-coded engineering routes; also cron-like scheduler (M9) and webhook ingress (M10) | Strong: events originate from ticket/transition rows and outbox tables; routing in supervisor; M9 oneshot shows a ticket-less path using the same outbox | High (source + integration + chaos tests; M1 acceptance evidence at specs/m1-event-bus/acceptance-evidence.md); declarative workflow-YAML part is design only |
| Independent performer lifetimes | Per-run spawn (`claude -p`, no session persistence); identity = `agents` row + wing; M7 persistent container with `docker exec` per run | Medium: performer record (`agent_instances`) is ticket-bound; lifetime logic lives in spawn pipeline + Docker controller | High for spawn/exit paths; container part scripted-acceptance only |
| Capacity and concurrency | Per-department cap by counting `running` rows; defer by leaving outbox row unprocessed; per-agent in-flight slot; per-run `--max-budget-usd`; company daily budget + rate-limit pause; department weekly ticket budget | Medium: keyed by department/company rows in Postgres; deferral relies on outbox + poll; +1 race accepted | Medium-high for cap/defer; cost accounting had a blind spot, later "closed" by claim; live budget validation deferred |
| Durable state / institutional memory | Postgres rows (state, audit, outbox) + MemPalace (wing/hall drawers, KG) written by supervisor from `finalize_ticket` payload; wake-up injection at spawn | Strong to ticket (finalize payload and diary are ticket-shaped; hygiene keyed to transitions); memory store itself is an external MCP sidecar keyed by role wing | Mechanism: high (live matrices, retros). Benefit of accumulated memory: "thesis, not yet validated" (RATIONALE.md:68) |
| Scoped environments | Per-agent container (digest-pinned image, RW workspace, default-deny net + squid allow-list), per-spawn env-injected vault secrets, `--strict-mcp-config`, immutable preamble; `bypassPermissions` inside | Low-medium: keyed by agent id/role, not ticket; depends on Docker socket-proxy, Infisical, Postgres grants | Medium: threat models + scripted acceptance (28/0 for M7.1); exact container flags not verified by me; Rule 3 is name-substring based |
| MCP interaction | In-tree MCP servers (pgmcp read-only, finalize, garrison-mutate sealed verbs w/ caller-type allow-list); MemPalace via docker-exec stdio; MCPJungle proxy for third-party servers | Medium: servers read/write Postgres directly and encode ticket verbs; the sealed-registry pattern itself is separable | High for in-tree servers (tests; pgmcp bug history); MCPJungle live routing outstanding per M8 retro |
| Operator observation and intervention | Next.js dashboard over Postgres (Kanban, activity SSE, hygiene, vault, hires, outbox, recurring jobs, chat); config edits propagate on `agents.changed`; approval queues for hires and external actions; pause stops new spawns | Strong: nearly every surface is a SELECT/UPDATE on the Garrison schema; Server Actions write Postgres | Medium-high: Playwright specs exist; no kill-running-agent control found; solo-operator only |

---

## Evidence for and against the suggestion (as asked: test it)

Facts bearing on "useful reference for the seven aspects; do not take ticket model, persistence or supervisory architecture"
- Supports: each of the seven aspects has a concrete implementation with source and tests (table above); several are documented with explicit rationale and rejected alternatives (RATIONALE §1, 2, 3, 5, 11). The authors themselves say the specs and decisions are the reusable part: "the code is not particularly abstracted for reuse" (RATIONALE.md:250) and specs are "the primary contribution" (ARCHITECTURE.md:673).
- Cuts against (or complicates):
  1. Garrison's performer model is "ephemeral per event, identity = role row". Cloud Kitty's performers are long-lived sessions that coordinate by direct messages; Garrison explicitly rejects long-running agents and direct inter-agent messaging (RATIONALE §2; ARCHITECTURE.md:118-120). On "independent performer lifetimes" Garrison is an opposite design point, not a variant.
  2. Activation, caps, memory writes, completion, hygiene and dashboards all assume Postgres as bus + state in one transaction domain (RATIONALE §1, §4: "Postgres + pg_notify is the event bus already... zero marginal cost"). The persistence choice is the mechanism of the transactional-event guarantee, so the ideas are less separable than the suggestion assumes; the memory-write path already shows the cost (palace and Postgres are not one transaction; orphan warnings).
  3. Completion is decided by the agent invoking one tool; no review/disposition step by another party exists in the code (human review only as a parking column). Garrison has no separation between "contribution" and "disposition".
  4. Capacity exhaustion = silent deferral; no queue visibility, ordering policy or backpressure to the commissioner; +1 race documented.
  5. Memory benefit is unproven; wing scoping is by convention; MemPalace is an external component of unverified provenance (from memory, unverified: third-party).
  6. The workflow/transition engine described in ARCHITECTURE.md (`on_enter`, `gates`) is not what runs; routing and target columns are hard-coded for the seeded roles.
  7. Cloud-first and multi-operator are explicit non-goals (RATIONALE.md:247-249); the environment is single-host Compose with a Docker socket proxy.
  8. `bypassPermissions` for every agent run (spawn.go:1032).

---

## Things a comparative reader could get wrong about Garrison

1. "Agents are ephemeral" is true of the agent process, not of the agent container (M7+), nor of the agent identity (role row + shared wing persist).
2. The workflow YAML/`on_enter`/`gates` engine in ARCHITECTURE.md is a description, not the running mechanism; supervisor routing is `listens_for` + hard-coded engineering channels + hard-coded `transitionColumns`.
3. "Atomic" finalize is Postgres-atomic only; MemPalace writes precede the commit and can orphan.
4. "Wing-scoped" memory access is convention in the MCP wiring; the spec tolerates wrong-wing writes.
5. README status text and CHANGELOG are stale (M5.4 / M8 / M4); ARCHITECTURE.md and source reflect M9-M11. M12/M13 are not built.
6. "Concurrency cap" is a count of running rows with deferral by non-processing, not a queue; "budget" per run is delegated to the claude CLI flag.
7. `pause_agent` stops new spawns; there is no operator kill of an in-flight run found.
8. "Department" is a capacity and workflow boundary, "ticket" is a Kanban card; neither maps to goal/work-package/contribution/disposition. Parent/child tickets are linkage only (same department; no roll-up found).
9. The "CEO" is a chat agent that can mutate state autonomously, not a dispatcher process; agents cannot message each other.
10. The suggestion that experiment results back the claims: the raw matrices are gitignored and absent; only retros' summaries remain.
11. The repository describes itself as spec-first so specs may describe features beyond code; check each shipped claim against source (done above for the main ones, not exhaustively).
12. AGPL-3.0 code licence (network copyleft) vs CC-BY-4.0 for specs/docs; reuse terms differ by artifact type.

## Not found / not verified

- Shallow clone: commit history, authorship/contributor count, tags, release artefacts, issue/PR activity not examined.
- Whether the real-claude path honours `GARRISON_SUBPROCESS_TIMEOUT` (60s default) or another bound; the actual default container memory/CPU/pid values; exact `docker create` flags (cap-drop, read-only root, user, tmpfs) — only partially read (agentcontainer/shape.go, controller.go create path not fully inspected).
- Wake-up latency/"~5-15 seconds" cold-start figure: stated as an estimate in RATIONALE.md:45; no measurement located.
- Provenance and licence of MemPalace (the memory component) and of skills.sh/SkillHub use; MCPJungle licence stated as MPL-2.0 in ARCHITECTURE.md:613 only (not independently checked).
- Whether the dashboard derives Kanban columns from `departments.workflow` (not verified).
- Long-run operational evidence (weeks of unattended running, real operator workloads, cross-instance memory recall benefit): not found. "Dogfood week" is described as future (ARCHITECTURE.md:642).
- Completion roll-up of child tickets, an operator kill control for in-flight agents, YAML bootstrap/export, per-wing access enforcement: searched for, not found.
- Full contents of docs/security/*.md, spikes, runbook, M5/M6/M10 retros, dashboard auth and Server Action internals, `.specify/`, `.claude/skills/` and `skills-lock.json` (these are the builders' tooling): not read in depth.
- CI results, SonarCloud badge values, coverage numbers: not checked (badges are external).
