---
okf_version: "0.2"
title: "Operation Front Door II, evidence: lens C, Events and composition"
description: "Lens C as returned (researcher-robbie): the Events Mission Status read API, its lane assumptions, Ocelle Studio's composition and options."
doc_status: draft
updated: 2026-12-24T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door-ii]
related:
  - research/operation-front-door-ii-2026-12/evidence
---

*Research evidence, kept as returned. Paths under `/tmp/claude-0/...` and `/home/user/...` name the research session's working directories, which were not kept. Revisions: pack-composer `d40a8ba`, spec-kitty-charter `main` `f7401b2` and the rc.10 release pull request #874 head `6deb9453` (pre-release), open-packs `43bfc2c`, spec-kitty-events `d241dca`, Ocelle-HQ/studio `8b6969c`. The coordinating session's checks of these claims are in [the evidence index](./README.md#e-3-verification).*

## Delegate C report: Events Mission Status consumption and frontend composition (researcher-robbie)

**A decision for the coordinating session to put to the Operator or Architect with AskUserQuestion. I am not guessing it:**
Q1. The Events read contract hard-codes Core's work-package lanes and Mission phases (finding 2). Before any Studio "Mission Status" module is built, should it (a) consume the current lane-bound contract behind an adapter as a stopgap, accepting that a rework follows, or (b) wait for, or ask for, a lifecycle-agnostic presentation contract from Events that is joined to Charter definitions? Wayfinder's candidate text rules out (a) as the intended end state (`wayfinder:docs/architecture/logical-architecture.md:226-231`). Whether (a) is acceptable as a temporary step is not mine to decide.

Governance loaded: `spec-kitty agent profile show researcher-robbie` and `charter context --action research` both succeeded [OBSERVED-RUN]. Nothing was modified. I opened no Op: this is read-only squad work under the coordinator's unit.

## Findings first

- The Events **Mission Status read API exists and runs**, but only on loopback, unauthenticated, with a strict Host/Origin guard, and it is **unreleased** (pre-release `service-v*` rc only). [OBSERVED-SOURCE]
- Its projection is **closed over Core's incumbent vocabulary**: 9 `StatusLane` values, 5 fixed `MissionPhase` names, 7 lifecycle event types, and a `lifecycleStatus` derived from lane counts. It is **not lifecycle-agnostic**. [OBSERVED-SOURCE]
- Charter **does** publish what a generic UI needs: author-defined lifecycle states (id, title, description, terminal, outcome) and transitions, per mission type. **No Events record links to that definition.** The only link is an open `missionType` string. [OBSERVED-SOURCE]
- Ocelle Studio is a useful **pattern** source: Lit web components, data in as properties, intents out as events, no I/O in the presentation layer, a transport-free client port, and a native host proxy. Its data model is not transferable, because it bakes in the lanes. [OBSERVED-SOURCE]

## 1. Events read API inventory and readiness

**Contract.** OpenAPI 3.1, `info.version 1.0.0-SNAPSHOT`, server `/api/v1` (`spec-kitty-events:contracts/mission-status/openapi.yaml:1-11`). It declares 10 paths: project, missions, the mission itself, work-packages/{wpId} and its `/detail`, artifacts and their content, `/events`, `/drift` and `/ops/invocations` (`openapi.yaml:23-43`). [OBSERVED-SOURCE]

**What the service serves today:**
- `GET /project`, `/missions` (paged), `/events` (SSE), `/missions/{id}/artifacts`, `/missions/{id}/artifacts/content` and `/openapi.yaml`. Every other path returns 404 (`docs/guides/running-the-service.md:146-161`).
- The services hub confirms that a single Mission, a Work Package, its detail, `/drift` and `/ops/invocations` are "in the contract but answer `404`" (`docs/api/services.md:60-63`). [OBSERVED-SOURCE]
- `EventsController` implements the SSE route with `SseEmitter` (`service/src/main/java/org/speckitty/missionstatus/adapter/in/http/EventsController.java:26,90-91`). [OBSERVED-SOURCE]
- The contract's own events path still says "No emitter, server or transport exists yet" (`contracts/mission-status/paths/events.yaml:66`). That text is **stale**. The framing, cursor text form and refusal statuses are marked `x-provisional`, open on #5528 (`events.yaml:62-73`). [OBSERVED-SOURCE]

**Transport.** REST JSON plus SSE. The SSE stream carries three event names: `status-transition`, `mission-lifecycle` and `log-truncated`. Resume is per Mission via `streamCursor` or `Last-Event-ID`, and the unscoped stream is live-only (`events.yaml:9-25,34-54`). There is no websocket. [OBSERVED-SOURCE]

**Auth and exposure.** There is no auth scheme.
- The service binds to 127.0.0.1 only, enforced by BindGuard (`running-the-service.md:133-135`).
- Every request must carry `Host` 127.0.0.1/localhost:<port>. A request with an `Origin` header must name the same host and port. `Sec-Fetch-Site: cross-site` is refused with 403. "There is no allowed-origin configuration" (`adapter/in/http/HostOriginFilter.java:16-27`).
- Static serving is off (`running-the-service.md:142`).

[INFERENCE] Taken together, a browser SPA served from any other origin, including an `ng serve` dev server, cannot call the service directly. It needs a same-origin reverse proxy or a native host. Ocelle's `kitty-core` exists for exactly this: it rewrites `Host` and forwards only `Accept` (`ocelle-hq/studio:crates/kitty-core/src/forward.rs:1-21`). [OBSERVED-SOURCE]

**Data source and Core integration.**
- The service reads a project directory's on-disk files: `meta.json`, `lanes.json`, `status.events.jsonl` and `.kittify` YAML (`running-the-service.md:24,144-145`). It is not a central ledger.
- "No spec-kitty command starts it". External UIs start it, and Core pins it only for CI (`running-the-service.md:165-171`; `service/core-pin.json`). [OBSERVED-SOURCE]
- Release: the guide names `service-v0.1.0-rc.3` (`running-the-service.md:19`). Ocelle pins `service-v0.1.0-rc.5` at `c4ae987` (`studio:contracts/spec-kitty/PIN.json:1-11`). The references stay "unreleased" until a final tag (`docs/api/services.md:65-69`). The local clone has no tags, so I could not confirm either rc. [UNVERIFIED]

**What a frontend can consume:**
- **Today:** the project header, the mission overview list (lane counts, progress, lifecycleStatus), artifacts, and the live SSE stream, all through a local proxy. Contract-typed fixtures are possible for every route.
- **After backend work:** single-Mission detail, the WP detail and history, drift, and ops. Also any non-loopback, authenticated or multi-project deployment, and any lifecycle-agnostic shape (finding 2). [INFERENCE from the sources above]

## 2. Lane and work-package assumptions; what an agnostic visualisation needs

**Embedded assumptions** [OBSERVED-SOURCE]:
- `StatusLane` is a closed enum of 9 values, sourced from Core's `specify_cli/status/models.py: Lane` (`contracts/mission-status/schemas/StatusLane.yaml:8-21`).
- `StatusLaneCounts` requires all 9 keys (`StatusLaneCounts.yaml:7-8`).
- `MissionPhase.name` is a fixed list of specify, plan, tasks, implement and review. Implement and review are "derived_from_status_lanes" (`MissionPhase.yaml:15-25,47-56`).
- `MissionLifecycleEvent.eventType` is a closed list of 7 values. Upstream additions are dropped (`MissionLifecycleEvent.yaml:33-46`).
- `LifecycleStatus` (active, planned, done, draft, discarded) is computed from lane counts using hard-coded lane names (`LifecycleStatus.yaml:7-12`; `MissionHead.yaml:136-157`).
- `MissionProgress` is lane-weighted (`MissionProgress.yaml:2-16`).
- `StatusTransitionEvent` is WP-scoped, using `wpId` and from/to `StatusLane` (`StatusTransitionEvent.yaml:14-57`).
- The Python package makes `Lane` the "single source of truth" wire vocabulary (`contracts/lane-vocabulary.md:16-27`).

The only open element is `missionType`, which is an open string (`MissionHead.yaml:76-80`).

[INFERENCE] A UI built on this contract necessarily encodes the incumbent lanes. Ocelle confines them to one file (`studio:packages/mission-ui/src/defaults/lanes.ts:1-37`) and makes the column groups an overridable property (`sk-work-package-board.ts:107`). That limits the damage, but the closed enums still bound it.

**What Charter offers** [OBSERVED-SOURCE]:
- `MissionType` carries `workPackageLifecycle` (`spec-kitty-charter:contracts/charter/schemas/MissionType.yaml:8-10,81-82`).
- The resolved lifecycle carries `ref`, `pack`, `id`, `title`, `initial`, `states` and `transitions` (`MissionWorkPackageLifecycle.yaml:3-8,46,54`).
- Each state has `id`, `title`, `description`, `terminal` and `outcome`, and "no universal vocabulary applies" (`MissionLifecycleState.yaml:2-39`).
- Each transition has `from`, `to`, `event` and `guards` (`MissionLifecycleTransition.yaml:8-35`).
- Reads go by pack or by activation (`contracts/charter/openapi.yaml:212-217,258-259`). The API uses bearer auth with scopes (`openapi.yaml:13,293-299`). The contract version is `0.2.0-SNAPSHOT` (`openapi.yaml:4`).
- Note: Charter's lifecycle is still per Work Package as the unit, although its states are authored.

**What an agnostic visualisation needs** [INFERENCE]:
- **From Events:** each status fact carries the subject (an opaque unit id, not `wpId`-only), the from/to **state ids as open strings**, and a **definition reference**: pack, mission type, lifecycle ref and version or activation. That lets the UI fetch the matching definition. Counts should be keyed by state id from the definition, not fixed keys. No derived phase or lifecycleStatus should be applied as a rule for every lifecycle. Unknown values must be tolerated, not dropped.
- **From Charter:** resolution of that reference to states (titles, descriptions, terminal and outcome), initial state, transitions and ordering hints, and possibly display hints. The UI then lays out columns from the definition and never adjudicates legality. This matches the candidate direction (`wayfinder:docs/architecture/logical-architecture.md:222-246`).
- **The gap:** Events cannot answer "which definition governs this record" today.

## 3. Ocelle Studio composition mechanisms (patterns only)

These describe `ocelle-hq/studio@8b6969c`, which names itself `kitty-mission-ui` (`README.md:1-4`). [OBSERVED-SOURCE]
- **Composition is at build time, as pnpm workspace packages.** There is no module federation (`pnpm-workspace.yaml:1-8`). Packages are `private`, version `0.0.0` (`packages/mission-shell/package.json:2-5`). Presentation is Lit web components with a generated `custom-elements.json` manifest (`README.md:3,58-66`).
- **Screen contract:** data in as properties plus a `status` view state, intents out as bubbling and composed `sk-*` CustomEvents, and **no I/O** in elements. ESLint gates enforce this (`README.md:61-66`; `package.json` scripts `lint:no-io` and `lint:data-driven`).
- **Shell:** a Svelte 5 mountable shell (`mountShell`) owns routing, layout, refresh and connection banners (`README.md:252`). It defines a transport-free `MissionStatusClient` port with typed `Result` and `Refusal` types, a closed `ConnectionState`, and a `subscribe` change channel (`packages/mission-shell/src/client/port.ts:1-70`). A single `INTENT_TABLE` maps element intents to commands (`src/intents/table.ts:1-45`).
- **Contract discipline:** the upstream contract is vendored with sha256 values (`contracts/spec-kitty/PIN.json`). Types and fixtures are generated from it, and a gate fails when they are stale (`README.md:262-273`).
- **Hosts and transport:** the Rust `kitty-core` supervises the loopback service and proxies it (`crates/kitty-core/src/facade.rs:1-6`, `forward.rs:1`). `kitty-stub` is a fake HTTP and SSE stand-in for the service (`README.md:254`). The dashboard and desktop (Tauri) are still `fn main() {}` placeholders (`apps/dashboard/server/src/main.rs:1-3`; `README.md:255-256`).
- **Auth:** none, because everything is loopback.

**Portable patterns** [INFERENCE]:
- the no-I/O presentation and intents-out contract;
- a feature-state adapter behind a transport-free port, with fixture, HTTP and native adapters;
- vendored, digest-pinned OpenAPI with generated types and fixtures;
- a stub server for the contract;
- a host-owned proxy for the loopback guard.

**Not portable:** the closed lane and phase vocabulary, and the presentation-only `lanes.ts` defaults. Prior Wayfinder research reached the same conclusion (`wayfinder:docs/research/operation-clockwork-2026-12/debrief.md:84`).

## 4. Composition options and recommendation

All of this section is [INFERENCE] from general knowledge, not verified here.

| Option | Justified when |
|---|---|
| Shared packages or Angular libraries in one monorepo, composed at build time into a host | One team or a few teams, one release train, one framework. Cheapest option, with full type sharing and tree-shaking. Each module can still ship as its own standalone app with a thin app shell. |
| Web Components (Angular Elements or Lit) | A module must render inside hosts built on *different* frameworks (Ocelle's Svelte shell, Tauri, a docs site), or third parties must embed it. Costs: bundle size (Angular Elements), shadow-DOM styling and theming, and weaker typing across the boundary. |
| Runtime module federation (Native Federation) | Modules are **deployed and released independently** by different owners and must load into a running host without rebuilding it, or a plugin marketplace is wanted. Costs: shared-dependency version skew, remote manifest and version governance, and harder testing and security review. |

**Recommendation for now:**
- **Arrangement:** one monorepo with independently buildable feature libraries, one per module (Pack Composer / Charter admin; Mission Status). Each library holds its own reactive feature state, for example signals or a store, behind a transport-free client port that is generated from the pinned Charter or Events OpenAPI. Each library has a standalone app. An optional "Kitty Studio" host imports the libraries and adds nothing but navigation and auth context.
- **Boundary rules:** take Ocelle's no-I/O-in-presentation and intents-out rules, and its digest-pinned contracts.
- **Proxy:** add a same-origin dev proxy for the Events service's loopback guard.
- **Lane layer:** keep any lane-bound Events data behind an adapter, so that a lifecycle-agnostic contract can replace it.

**Triggers for the next step up:**
- Go to **Web Components** when a second, non-Angular host (desktop or Tauri, or Ocelle's shell) must embed the same module.
- Go to **runtime federation** only when a module gets its own release cadence or owner that the host must not rebuild for, or when externally authored plugins are required.

## Could not check

- Whether the `service-v0.1.0-rc.3` and `rc.5` tags and their artefacts exist (no tags in the local clone).
- I did not run the services.
- Charter service routes and their implementation status beyond the contract.
- Whether any Events or Core work toward a lifecycle-agnostic projection or a definition reference is planned. I searched contracts only, not issues.
- The full git history of Ocelle (there is one commit locally).
- Ocelle's `defaults/lifecycle.ts` and the shell controller internals: I skimmed only.
- All framework claims in section 4 are unverified.