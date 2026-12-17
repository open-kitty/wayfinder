---
okf_version: "0.2"
title: "Operation Open Channel: evidence register"
description: "What Events, Core and seven external systems realise for telling, intake, correspondence and disclosure, at pinned revisions. Evidence, not architecture."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, events, core, trackers, interoperability, open-channel]
related:
  - research/operation-open-channel-2026-12
  - research/operation-open-channel-2026-12/findings
---

# Operation Open Channel: evidence register

*Evidence, not intended architecture. Read 17 December 2026. Nothing was
run, changed or pushed in any repository named here.*

## How this was gathered

| Source | Revision | Read by |
|---|---|---|
| `open-kitty/spec-kitty-events` (Events) | `fa612e6e617446ee171dd0c1844168a077b38158`, 2026-12-16; package 12.0.0, envelope 3.0.0 | A sub-reader started by the research session; the claims in E-1, E-3, E-5, E-8 and E-9 that the findings lean on were re-checked at source by the research session; the rest are as reported |
| `open-kitty/spec-kitty` (Core) | `7e5758778cf831b7a218c6a55375a527bf4a8a65`, 2026-12-17 | As above |
| External systems | Public documentation, accessed 2026-12-17 | A sub-reader with web access; no sign-in, no credentialed call |

The sub-readers were briefed by the research session and are not
independent of it. `spec-kitty-tracker` itself was **not** read: Core pins
it from PyPI (`pyproject.toml:81`, `uv.lock:2344-2345`, 0.5.2) and it is
not vendored, and its retirement belongs to Operation Loose Ends. What is
said of it below is what Core's imports show.

Labels: **Realised** (code exists and is wired), **Declared** (types,
contracts or documentation with no working path), **Absent**.

Paths are relative to the repository named in the section heading. A link
to a file is pinned to the revision above.

## E-1 Events: what the package says it is

- **Realised (documentation).** The "event contracts of Spec Kitty": the
  envelope, payload schemas, pure reducers, conformance fixtures and the
  compatibility policy. Any system, "a dashboard, an analytics job, … a
  SaaS ingress", is to be able to validate, order and reduce events
  independently (`README.md:7-18`).
- **It does not own transport.** "No transport or network. The package
  defines shapes and folds; producing and shipping events is the CLI's and
  the host's job." And "No team routing … private-versus-team routing,
  sharing and approval are host-product policy"
  ([`docs/architecture/overview.md:88-96`](https://github.com/open-kitty/spec-kitty-events/blob/fa612e6e617446ee171dd0c1844168a077b38158/docs/architecture/overview.md)).
- Versioning: a change is major when it flips accept or reject for any
  producer or consumer (`contracts/versioning-and-compatibility.md:27-29`).
  12.0.0 renamed every CloudEvents type to `org.open-kitty.<name>.v<N>`
  with no alias (`COMPATIBILITY.md:27-59`).

## E-2 Events: the envelope

**Realised.** `Event` (`src/spec_kitty_events/models.py:59-178`):
`event_id` (ULID or UUID), required `correlation_id`, optional
`causation_id`, `event_type`, `aggregate_id`, opaque `payload`, producer
`timestamp` (occurrence time, "not used for ordering"), `build_id`,
`node_id`, optional `lamport_clock`, `project_uuid`, `project_slug`,
`schema_version`, `data_tier` (0 to 4).

- The envelope carries **no Mission identifier and no actor**; those are
  in payloads (for example `status.py:473-489`).
- A CloudEvents 1.0 form is accepted by the package's ADR 0001 and is
  **Declared** as normative only from a later cutover: the upcaster calls
  itself "non-normative until the ADR 0001 cutover release"
  (`cloudevents/__init__.py:10-11`). Its read profile adds `missionid`,
  `missionslug` and `actor` (`producer_contract/envelope.read.schema.json`).

## E-3 Events: the occurrences that exist as types

All **Realised as types and reducers**; whether a producer emits each is
in E-7.

| Family | Types | Where |
|---|---|---|
| Mission lifecycle | MissionCreated, MissionStarted, MissionCompleted, MissionClosed, MissionCancelled, MissionReopened, PhaseEntered, ReviewRollback, FollowUpRecorded, MissionOriginBound | `lifecycle.py:27-44` |
| Project and phase | ProjectInitialized; Specify, Plan, Tasks Started and Completed; WPCreated, WPAssigned, HistoryAdded, ErrorLogged, DependencyResolved, ReviewerSelfApproval | `project_lifecycle.py:65-81` |
| Work Package standing | WPStatusChanged, with lanes from `planned` to `done`, `blocked`, `canceled` | `status.py:236-256`, `:344` |
| Verification and acceptance evidence | `DoneEvidence`: repositories, `VerificationEntry` (command and result), `ReviewVerdict` | `status.py:408-455` |
| Decisions | DecisionPoint Opened, Widened, Discussing, Resolved, Overridden; DecisionInputRequested and Answered; SignificanceEvaluated; DecisionCaptured | `decisionpoint.py:77-81`, `mission_next.py:19-27`, `decision_significance.py:31-32`, `collaboration.py:31` |
| Audit and retrospective | MissionAudit Requested to Failed; Retrospective Completed, Skipped | `mission_audit.py:25-29`, `retrospective.py:27-28` |
| CI gates (inbound from GitHub) | GatePassed, GateFailed, built from a GitHub `check_run`, with its `delivery_id` "used as idempotency key" | `gates.py:1,40-56,106-107` |
| Connector lifecycle | ConnectorProvisioned, HealthChecked, Degraded, Revoked, Reconnected; UserConnected, Disconnected; payload has provider, endpoint and a `credentials_ref` | `connector.py:28-34`, `:157-174` |

**The one external-reference type.** `MissionOriginBound` records that a
Mission is bound to an external tracker issue: provider, issue id, display
key, URL and title. Its docstring: "Observational telemetry: the binding
is a correlation hint, not an authority for mission state"
([`lifecycle.py:243-267`](https://github.com/open-kitty/spec-kitty-events/blob/fa612e6e617446ee171dd0c1844168a077b38158/src/spec_kitty_events/lifecycle.py)).
The diary row also carries additive `tracker_refs` and
`tracker_refs_replace` (`diary.py:702-731`).

**Absent.** Nothing maps an occurrence to an external representation.

## E-4 Events: keeping

- **Realised.** Local append-only JSONL: `append_event` validates
  fail-closed, writes with one `O_APPEND` and refuses a torn tail
  (`persistence.py:1-33,207-225`).
- **Declared only.** An `EventStore` interface with idempotent save by
  `event_id`; the only implementation is in memory (`storage.py:9-56,139`).
  No cursor or offset API.
- **Realised.** A loopback write service (Java, `command-cli`) answers each
  POST with an acknowledgement after an fsynced append; a replay that is
  byte-equal is accepted again, a different one is refused with 409, so
  retries are safe (`service/command-cli/README.md:9-19,194-205`).

## E-5 Events: telling

- **Realised: one read stream, on loopback.** The `mission-status-api`
  service reads each Mission's `status.events.jsonl` and serves
  `GET /api/v1/events` as Server-Sent Events.
  - Filter by Mission; resume with a cursor (byte offset plus SHA-256 of
    the last line) or `Last-Event-ID`; at most 128 connections; a 30 s
    heartbeat (`EventsController.java:42-120`, `StreamCursor.java:10-14`).
  - **A projection, not the ledger.** Only status transitions and seven
    lifecycle types are forwarded. "Annotation rows, decision-point rows,
    retrospective rows, reviewer self-approval rows, work package creation
    rows and every unknown row are dropped, never forwarded"; a type added
    upstream later is dropped
    ([`contracts/mission-status/paths/events.yaml:27-33`](https://github.com/open-kitty/spec-kitty-events/blob/fa612e6e617446ee171dd0c1844168a077b38158/contracts/mission-status/paths/events.yaml);
    enforced in `Change.java:8-19`).
  - **Order and replay are per Mission.** "Without [a Mission] the stream
    carries every Mission, live only: it never replays and no cursor can
    be used." There is no order across Missions (`events.yaml:35-41`).
  - Drift: the same contract still says no emitter or transport exists
    yet (`events.yaml:58-70`).
- **Realised: ordering and duplicates, as consumer tools.** Lamport clock
  (`clock.py:6`); a canonical order key (`ordering.py:39-53`); a total
  order that collapses a duplicate `(source, id)` (`total_order.py:1-27`);
  `dedup_events` keeps the first by `event_id` (`status.py:771-780`).
- **Declared.** A volatile relay and a durable SaaS journal are described
  (`docs/context/system-context.md:67-76`;
  `docs/architecture/durability-and-relay.md:20-36`); in code there is a
  codec and a strict journal gate, no client, and no Python module imports
  a network library. For the relay: "acceptance is not delivery"; a
  dropped moment "is lost by design"; consumers deduplicate on
  `(scope, message_id)`; narrow delivery "would require service-side
  enforcement that does not exist"
  ([`coordination_message.py:55-84`](https://github.com/open-kitty/spec-kitty-events/blob/fa612e6e617446ee171dd0c1844168a077b38158/src/spec_kitty_events/coordination_message.py)).
- **Absent.** Pub/sub, webhook emission, an outbox, a retry queue, a
  subscription or sink interface, a connector or plugin registry.

## E-6 Events: disclosure

- **Declared.** `data_tier` 0 to 4 is required by the strict profile
  (`strict.py:98`); nothing filters on it.
- **Realised.** The read service redacts: paths become `[path]`, emails
  `[email]`; secret patterns cause refusal (`Projector.java:9-20`,
  `LeakClasses.java:9-22`). PII fields are stripped before rows are
  written (`status_log.py:42-52`). Forbidden keys cover secrets, file
  contents and private reasoning (`work_observation.py:44-46`).

## E-7 Core: what is produced and kept

- **Absent.** A text search of Core's `src` finds no reference to
  MissionStarted, MissionCompleted, MissionClosed or MissionOriginBound.
  Core records no Mission-level ending or external origin as an Events
  occurrence.
- **Realised.** Core does produce MissionCreated, the Specify, Plan and
  Tasks phase events and MissionReopened
  ([`src/specify_cli/status/lifecycle_events.py:637-656,714-740,976-990`](https://github.com/open-kitty/spec-kitty/blob/7e5758778cf831b7a218c6a55375a527bf4a8a65/src/specify_cli/status/lifecycle_events.py)).
- **Realised.** Core imports its lifecycle, decision and status types from
  Events rather than redeclaring them
  (`src/specify_cli/status/lifecycle_events.py:86-148`;
  `status/wire_payload.py:1-35`).
- **Realised, all local and mostly committed to git:**
  `kitty-specs/<mission>/status.events.jsonl` (`status/store.py:50`), a
  project `canonical-events.jsonl` (`lifecycle_events.py:121`),
  `mission-events.jsonl`, `decisions.events.jsonl`, `run.events.jsonl`, a
  glossary log and `kitty-ops/lifecycle.jsonl`.
- **No transport.** "Open-core binds none … nothing here has a transport";
  the default adapter appends locally, and a client of the Java write
  service is a later adapter behind the same port
  ([`src/runtime/next/event_bridge.py:15-19`](https://github.com/open-kitty/spec-kitty/blob/7e5758778cf831b7a218c6a55375a527bf4a8a65/src/runtime/next/event_bridge.py)).
- **Consumers are local.** The reducer folds the status log and
  deduplicates by `event_id` (`status/reducer.py:104-108`);
  `spec-kitty events tail` polls seven local logs with "no daemon, no
  socket/SSE endpoint, no network listener" (`cli/commands/events.py:1-20`).
- **The former SaaS transport is gone.** The state contract lists the
  clock, offline queue and sync daemon as historical, "deleted in #114"
  (`state/contract.py:875-882,897-955`); `websockets` is a retired
  dependency (`pyproject.toml:2216`); dossier events are validated and
  then dropped because "nothing consumes" them (`dossier/events.py:55-73`).
  Operation Native Kitty counted the removal of "the service
  synchronisation transport" as a counterexample to growth
  ([findings, section 6](../operation-native-kitty-2026-12/README.md)).

## E-8 Core: the tracker integration that remains

- **Realised. Two local providers only.** `LOCAL_PROVIDERS = {"beads",
  "fp"}`; Jira, Linear, GitHub, GitLab and Azure DevOps are refused as
  "removed from open-core together with the hosted tracker surface (#6164)"
  ([`src/specify_cli/tracker/config.py:17-28`](https://github.com/open-kitty/spec-kitty/blob/7e5758778cf831b7a218c6a55375a527bf4a8a65/src/specify_cli/tracker/config.py);
  `service.py:60-66`). The connectors run the `bd` and `fp` executables
  (`factory.py:37-60`). A stale docstring still says the hosted providers
  "are handled by the SaaS control plane" (`factory.py:3-4`).
- **Corroborated, not independently.** Operation Loose Ends, started by
  the same dispatching session, found at the same Core commit the
  reference to a missing `saas_client.py` (`tracker/local_service.py:73`)
  and the SaaS flag `SPEC_KITTY_ENABLE_SAAS_SYNC` in agent material, a
  skill's text
  ([retirement](../operation-loose-ends-2026-12/retirement.md#inputs-from-operation-open-channel-checked)).
- **Commands.** `spec-kitty tracker providers | bind | status | unbind |
  map add | map list | sync pull | sync push | sync run`
  (`cli/commands/tracker.py`).
- **Concepts used from the package.** `CanonicalIssue`, `CanonicalStatus`,
  `CanonicalLink`, `ExternalRef`, `SyncCheckpoint`, cached in SQLite under
  `~/.spec-kitty/trackers/` (`tracker/store.py:36-44,287-327`);
  `OwnershipPolicy.external_authoritative()`, `.local_authoritative()`,
  `.split(field_owners)` (`local_service.py:381-392`, default
  `external_authoritative`, `config.py:142`); a `SyncEngine` with pull,
  push and checkpoints (`local_service.py:222-283,394`); conflicts are
  *reported* with field, strategy and `manual_review_required`
  (`local_service.py:430-437`).
- **What it does not connect.** No code turns Mission or Work Package
  state into a `CanonicalIssue`, or writes pulled issues into Work
  Packages. `tracker map add` stores an `ExternalRef` against a Work
  Package id in the SQLite cache only (`local_service.py:290-313`).
- **Credentials.** Machine-global, mode 0600, at `~/.spec-kitty/credentials`
  (`tracker/credentials.py:26-50,109-132`); classed as a secret in the
  state contract (`state/contract.py:863-871`). The project binding is
  committed in `.kittify/config.yaml`.
- **Gating.** Every `bd` call passes a deny-by-default allow-list (`list`,
  `show`, `create`, `update`, `dep add`, `comments add`)
  (`tracker/gateway.py:145-154`); FP is not gated
  (`local_service.py:363-375`).

## E-9 Core: external references, intake and disclosure

- **Realised. Free-form references on Work Packages.** `tracker_refs`,
  "External tracker issue references (e.g., '#1298', 'JIRA-123')"
  (`status/wp_metadata.py:237-240`), set with `--tracker-ref` and now kept
  as `InnerStateChanged` deltas (`agent/tasks_map_requirements.py:532-576`).
  Not linked to the tracker cache's mappings.
- **Declared. An origin ticket on a Mission.** `meta.json` may hold
  `origin_ticket` with provider, ids, key, URL and title
  (`mission_metadata.py:1227-1258`); its only feeder is a pending-origin
  consumer (`core/adapters.py:85-140`), and **no consumer is registered**
  anywhere in `src` (the function is only re-exported from
  `core/__init__.py`).
- **Realised. GitHub issue references as a gate.** Core finds `#NNNN` and
  same-repository issue URLs in Mission artefacts and builds an
  `issue-matrix.json` that gates approval and merge
  (`tasks/issue_reference_discovery.py:1-55`); the repository slug is
  hard-coded to `spec-kitty/spec-kitty` (`tasks/issue_matrix.py:189-192`).
- **Absent. Intake of external work.** `spec-kitty intake` reads plan
  documents only (`cli/commands/intake.py:1`); no command fetches an
  issue. Skills that start a Mission from an issue exist outside Core's
  repository (this session was offered `spk-mission-from-issue` and
  `spk-issue-triage` as harness skills); they were not read.
- **Realised. Consent to egress.** `tracker_egress_verdict` reads the
  committed `tracker.egress` key; absent or malformed refuses, because
  "inability to determine consent is never consent"
  ([`tracker/egress_verdict.py`](https://github.com/open-kitty/spec-kitty/blob/7e5758778cf831b7a218c6a55375a527bf4a8a65/src/specify_cli/tracker/egress_verdict.py));
  checked first in every sync (`local_service.py:223-270`). It is all or
  nothing: no field-level choice of what an issue discloses.
- **Realised.** PII stripped from envelopes before git-committed writes
  (`events/sanitizer.py:1-32`).

## E-10 External systems: what they already provide

*External capability, from public documentation accessed 17 December
2026.* **Limit:** the session's network refused most vendor documentation
hosts. Read directly: GitHub's documentation source on github.com, the
README files of the GitHub, Atlassian and monday MCP servers and of Beads,
and the `gh` 2.89.0 help. The rest is from search-engine extracts of the
official pages named; items marked **[3P]** are from third-party guides,
and **[unverified]** could not be confirmed. Re-check before relying on
any single row.

| Capability | Jira Cloud | GitHub Issues and Projects | Linear | monday.com | Workday | Beads | Markdown in repository |
|---|---|---|---|---|---|---|---|
| Read and query | REST v3, JQL | REST, GraphQL, search | GraphQL, filters | GraphQL `items_page` | Tenant REST and SOAP | `bd ... --json`, `bd query` | git and a parser |
| Write; custom fields | Yes; `customfield_*` | Yes; Projects fields | Yes; labels, no general custom fields [unverified] | Yes; columns | Tenant-scoped; Help cases | Yes; fixed schema | Yes; per-project frontmatter |
| External-link primitive | Remote links; a POST with an existing `globalId` updates | Sub-issues, dependencies, cross-references | Attachments; same URL on the same issue updates | Link and connect columns | Not found | Dependencies; `bd github sync` | Links in text |
| Change notification | Webhooks, JQL-filtered, up to 5 retries, stable `X-Atlassian-Webhook-Identifier` | Webhooks, HMAC-signed; **no automatic retry**, manual redelivery within 3 days; stable `X-GitHub-Delivery` | Webhooks, HMAC with timestamp; retry schedule [unverified] | Webhooks, retried each minute for 30 minutes | Not confirmed | None; git or Dolt pulls | The host's push webhook |
| Ordering of notifications stated | No | No | No | No | n/a | n/a | n/a |
| Official CLI | ACLI | `gh` | None found | Apps CLI only | None | `bd` | git |
| Vendor MCP server | Atlassian Remote MCP, GA; delete and admin tools off by default | GitHub MCP server, hosted or local | Linear remote MCP, OAuth 2.1 (catalogue source) | Hosted and local, with a read-only mode | Agent Gateway; an MCP server reported by a secondary source | `beads-mcp` | n/a |
| Auth | OAuth 2.0, API tokens, apps | PAT, OAuth app, GitHub App | API keys, OAuth 2 | Tokens, OAuth | Tenant API client mapped to an integration system user | Local | The git host's |
| Rate limits | Hourly points, burst, per-issue write | 5,000 an hour and secondary limits | 2,500 to 5,000 an hour plus complexity | Complexity and requests per minute | Not found | n/a | The host's |
| Idempotency keys for writes | No (an RFC covers bulk async only) | No [unverified absence] | Attachment URL upsert only | No | Not found | No | n/a |
| Concurrency control | No (feature request open) | ETags on reads | None found | None found | Not found | Atomic `--claim`; Dolt cell merge | Non-fast-forward push refused |

Sources, as given by the sub-reader:
[Jira webhooks](https://developer.atlassian.com/cloud/jira/platform/webhooks/),
[Jira remote links](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issue-remote-links/),
[Jira rate limiting](https://developer.atlassian.com/cloud/jira/platform/rate-limiting),
[ACLI](https://developer.atlassian.com/cloud/acli/reference/commands/),
[Atlassian MCP server](https://github.com/atlassian/atlassian-mcp-server),
[GitHub failed deliveries](https://github.com/github/docs/blob/main/content/webhooks/using-webhooks/handling-failed-webhook-deliveries.md),
[GitHub REST rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api),
[GitHub MCP server](https://github.com/github/github-mcp-server),
[Linear webhooks](https://linear.app/developers/webhooks),
[Linear attachments](https://linear.app/developers/attachments),
[Linear rate limiting](https://linear.app/developers/rate-limiting),
[monday webhooks](https://developer.monday.com/api-reference/docs/webhooks),
[monday MCP](https://github.com/mondaycom/mcp),
[Workday API clients](https://developer.workday.com/doc/vle1524593542839.md),
[Workday Agent Gateway](https://doc.workday.com/admin-guide/en-us/workday-ai/agents/workday-agent-gateway-for-partner-agents.html),
[Beads](https://github.com/steveyegge/beads),
[third-party webhook guides](https://hookdeck.com/webhooks/jira/guide-duplicates-ordering-retries-timeouts) [3P].

Five observations, each *inference*:

- **Retrieval is already provided** by every commercial system examined,
  through a vendor CLI or a vendor MCP server, with credentials a
  contributor holds in their own name.
- **No system promises ordering, and none offers general idempotency
  keys.** GitHub does not retry a failed delivery at all. Whoever consumes
  their changes must deduplicate, tolerate disorder and be able to
  re-read; a cursor over their API or a periodic read is as dependable as
  a webhook.
- **The strongest idempotent primitive is the remote link**: Jira's
  `globalId` and Linear's attachment URL update rather than duplicate.
  That suits one-way publication of a correspondence (section 7 of the
  findings).
- **Workday has no public, general work-intake surface.** Access is
  tenant-specific and administrator-granted; intake from it is a
  person's or an organisation's integration, not something an open
  ecosystem can presume.
- **Beads has changed.** Its store is now Dolt, with `.beads/issues.jsonl`
  "an export for viewers and interchange, not the source of truth", and it
  has its own GitHub synchronisation. Whether Core's Beads connector
  assumes the older store was not checked; it is passed to Operation
  Loose Ends.
