# Research report: Studio (Ocelle-HQ/studio) for Operation Clockwork

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Role: researcher-robbie (investigate and report; no decisions, no adoption recommendations).
Subject: github.com/Ocelle-HQ/studio at commit 485ba73b34498e73e75267f8af1f7afbaf262a93 (author date 2026-12-07), clone at /tmp/claude-0/s/050426965370/scratchpad/ext/studio. Paths below are relative to that clone. Nothing was installed, built or run; clone content was treated as data.

## 0. Headline findings (facts first)

- The repository is NOT named or described as "Studio" anywhere in its content. The word "studio" does not occur in any tracked file (grep over all tracked files returned nothing). The remote is `https://github.com/Ocelle-HQ/studio` (git remote -v), but README title, package names, charter and licence all call it `kitty-mission-ui`, authored by `MOES-Media` (README.md:1, package.json:2, `.kittify/charter/charter.md:1,75`). The only commit is "Import the existing code base" by `MOES-Media` on 2026-12-07 (git log, 1 commit).
- It is not a Mission-model-neutral component kit. It is UI for ONE data source: the spec-kitty "Mission Status" read-only HTTP/SSE contract, vendored from upstream spec-kitty, whose vocabulary (nine fixed status lanes, five fixed phases, five lifecycle statuses) comes from Spec Kitty's on-disk status model.
- The suggestion "presentation / host-owned data retrieval / emitted intents" is substantively TRUE as an architectural claim, and it is mechanically enforced by lint gates. But the data side is the Mission Status contract, not Charter definitions or an Events log API in our sense (see Q5).
- Hosts (Tauri desktop, loopback dashboard) are placeholders (`fn main() {}`). Packages are `private: true`, version `0.0.0`. Nothing is published.

## 1. What Studio is, in its own terms

### Facts
- Purpose: "Shared Spec Kitty mission screens (Lit web components) for the dashboard and Kitty Desktop. Storybook is the workbench and the visual source of truth. The package is `@moes-media/mission-ui`." (README.md:3-4)
- Charter purpose: "One set of Spec Kitty mission screens, shipped as `@moes-media/mission-ui` (Lit web components), and the host applications that render them: Kitty Desktop (Tauri 2, native window) and Kitty Dashboard (a loopback web server, browser). Both hosts share one Svelte 5 shell and one Rust core that read spec-kitty's `mission-status-api` service." (`.kittify/charter/charter.md:8-13`). "the screens implement the approved Kitty Desktop V2 interactive prototype" (charter.md:13-14).
- Intended user/host: Spec Kitty users viewing the status of Missions of one local project; hosts are Kitty Desktop and Kitty Dashboard.
- Layout (README.md:242-251 and `git ls-files`):
  - `packages/mission-ui`: `@moes-media/mission-ui`, Lit 3 custom elements (`sk-*`), built on `@spec-kitty/elements` (private GitHub Packages, `1.1.0-rc.10`, packages/mission-ui/package.json). 180 src files, 197 test files, `custom-elements.json` manifest.
  - `packages/mission-shell`: `@moes-media/mission-shell`, Svelte 5 shell: `MissionStatusClient` port, fixture adapter, routing, refresh policy, connection banners, intent table. "performs **no I/O**" (packages/mission-shell/README.md:3-6).
  - `crates/kitty-core`: Rust core that "finds, starts, supervises and talks to the Mission Status service for both hosts" (README.md:243-246 area).
  - `crates/kitty-stub`: loopback HTTP+SSE stand-in for the service, serving fixtures; `publish = false`.
  - `apps/desktop/src-tauri`, `apps/dashboard/server`: placeholders (`fn main() {}`; README.md:249-250 "compile-only binary crate").
  - `apps/storybook`: Storybook app and Playwright visual tests (347 files under tests, mostly PNG baselines).
  - `contracts/spec-kitty/`: vendored upstream OpenAPI contract + `PIN.json`; `contracts/fixtures/`: 5 generated/hand-authored JSON files.
  - `gates/`: self-tests, fixtures and "plants" (known violations) for each CI gate. `eslint-rules/`: 3 custom rule modules (index, markdown-renderer, svelte). `scripts/`: gate and contract tooling.
  - `kitty-specs/`: 11 Spec Kitty missions that built this repo (it is itself built with Spec Kitty; `.kittify/charter/`, `.kittify/doctrine/PROVENANCE.md`).
- Core vocabulary, defined from source:
  - Screen element: an `sk-*-screen` Lit element with a `status` view-state property: `loading`, `error`, `empty`, `ready` (plus `not-found`, `nothing-selected` on some) (README.md:57-58).
  - Pattern element: reusable widget below screens (e.g. `sk-phase-bar`, `sk-work-package-board`) (README.md "Add an element").
  - Intent: an `sk-*` CustomEvent out of an element (see Q2c).
  - Port: `MissionStatusClient`, one method per contract read plus `subscribe` and `connection` (mission-shell README "The port").
  - Host: the thing that mounts the shell and supplies a client (`mountShell(el, {client, mode:'desktop'|'dashboard', host})`).
  - Kitty core: Rust process supervisor/relay for the service.
  - Gate / plant: CI job id = gate id; plant = deliberate violation proving the gate can fail (README.md:544-560).
  - Views: Projects, Missions list, Pipeline (of a Mission), Work Package, Artifacts, Drift, Ops (routes table, mission-shell README "Routes").

### Interpretation
Studio (as the clone presents itself) is a read-only status viewer front-end for Spec Kitty's runtime status, not a general "Mission UI component kit". The name "Studio" is not evidenced in the content; the clone looks like an import/rename of MOES-Media's kitty-mission-ui (inference; see Q8).

## 2. The separation claim

### 2a Presentation: Facts
- Framework: Lit 3 web components (packages/mission-ui/package.json deps `lit 3.3.3`), custom elements registered only in `src/index.ts`; element modules "never self-register" (README.md "Add an element" step 3). Shell is Svelte 5 (`packages/mission-shell/package.json` peer `svelte 5.57.1`).
- Rendering is delegated to `@spec-kitty/elements`: "Every primitive `@spec-kitty/elements` provides ... is rendered with its `sk-*` element. No raw `<button>`... no `class=`, no inline `style=`" (README.md:66-68). Project CSS "layout only", `--sk-*` tokens, Stylelint rejects colour/font literals (README.md:70-71).
- Components render: projects list, missions list with search/filter, pipeline (phase bar + work-package board), WP detail (lane history, review cycles, dependencies, subtasks, owned files, workspace), artifact tree + Markdown viewer, drift findings, Ops invocation list (README.md:78-218).
- Markdown renderer is a closed allow-list over `markdown-it 15.0.2`, no raw HTML, no remote image, no script URL (README.md:176-178).

### 2b Data retrieval: Facts
- Stated rule: "No I/O: no fetch, XHR, WebSocket, Tauri API or browser storage. Hosts own fetching, routing and refresh." (README.md:61). Repeated at mission-shell level and: "I/O is allowed only under `apps/*` and `crates/*`, never under `packages/*`." (README.md:255).
- Enforcement: `eslint.no-io.config.mjs` (CI job `Gate: no-io`, `pnpm lint:no-io` + `pnpm test:no-io`). Sample verbatim rule messages: `'no-io: fetch is forbidden (network I/O)'` (eslint.no-io.config.mjs:30), `'no-io: __TAURI__ is forbidden (desktop bridge)'` (:49), `'no-io: bare window/globalThis/self is forbidden (global-object aliasing); only customElements may be reached through it'` (:65), plus bans on `XMLHttpRequest`, `WebSocket`, `EventSource`, `localStorage`, `sessionStorage`, `indexedDB`, `Worker`, `Image`, `location`, `document.cookie`, `navigator.sendBeacon`, `Function`/`eval`, dynamic `createElement` of resource tags. Header: "Inline eslint-disable comments are ignored (noInlineConfig), so there is no in-source escape hatch." (eslint.no-io.config.mjs:12).
- Independent check: grep for `fetch|XMLHttpRequest|EventSource|localStorage` over `packages/*/src` hits only `packages/mission-ui/src/contract/types.generated.ts` (generated contract types; matches are in schema text, not calls; I did not inspect each hit line beyond file level). No `eslint-disable` in `packages/*/src`.
- Data-driven gate (`eslint.data-driven.config.mjs`, `Gate: data-driven`): "no source outside the allow-list hard-codes a phase name, a status lane or one of the four other contract status words, so the later dynamic pipeline needs no screen change. The vocabulary lives only in src/defaults/" (eslint.data-driven.config.mjs:1-3). Vocabularies are read from vendored schemas at lint time (`PHASES`, `LANES`, lines ~77-80).
- Shell reads only through the port: "The shell does no I/O. It calls only the port, the `ShellHost` members and the scheduler." (mission-shell README "What a host can rely on"). Port reads: `getProject, listMissions, getMission, getWorkPackage, getWorkPackageDetail, listArtifacts, getArtifactContent, getDriftReport, listOpsInvocations` + `subscribe` (README "The port").
- Real I/O: `crates/kitty-core` (Rust) talks to `127.0.0.1` only, supervises `mission-status-api` (README.md "Kitty core"). The only adapter in the repo that performs I/O is the Rust stub/core; the TS-side production adapters (#20, #21) do not exist yet: "Real host behaviour arrives in `#18` to `#21`; the real service in `#22`." (README.md:224; `apps/desktop/src-tauri/src/main.rs`: `fn main() {}`).
- Documented limits of the gates (README.md:586-): "No lint gate is complete. These are documented, not gated; reviewers must catch them." Examples: `<img src=${url}>` in Lit templates not analysed; aliases through helper modules not followed; no data-flow analysis. Escape hatches are therefore: lint blind spots (documented), and exceptions to the CSS rule recorded by ID (E-04, E-08..E-16, E-35..E-43 etc., README.md:46-47, 202). No in-source disable is possible.

### 2c Intents: Facts
- Definition: "User intents out as `sk-*` CustomEvents with `bubbles` and `composed`, dispatched as `this.dispatchEvent(new CustomEvent('<string literal>', ...))` so the manifest can see them." (README.md:59-60). Every event must be declared in `packages/mission-ui/custom-elements.json`; `Gate: manifest` checks equality with fresh regeneration.
- Catalogue (from custom-elements.json, parsed): `sk-open-mission`, `sk-select-work-package`, `sk-open-missions`, `sk-view-artifacts`, `sk-search`, `sk-load-more`, `sk-filter-change`, `sk-select-artifact`, `sk-open-link`, `sk-open-artifact`, `sk-select-finding`, `sk-rescan-drift`, `sk-copy-command`, `sk-open-project`, `sk-request-open-project`, `sk-browse-folder`, `sk-confirm-open-project`, `sk-retry-load` (union keyed on `target`), shell chrome: `sk-navigate`, `sk-tree-toggle`, `sk-toggle-drawer`, `sk-toggle-flyout`, `sk-shell-retry`; sample: `sk-mission-retry`. `sk-phase-bar` emits none.
- Who acts: `packages/mission-shell/src/intents/table.ts` `INTENT_TABLE` maps each (tag, event) to a controller command, e.g. `'sk-open-mission': (c, d) => c.openMission(d)`, `'sk-rescan-drift': (c, d) => c.rescanDrift(d)`, `'sk-copy-command': (c, d) => c.copyCommand(d)`. Picker/dialog intents are `desktopOnly` (ignored in dashboard mode). The shell binds with `onsk-...` attributes and a typed coverage check ("every `sk-*` event maps to an intent or is explicitly ignored", README.md Gate: typecheck).
- Nature of intents: all catalogued intents are navigation, selection, pagination, retry, rescan-request, clipboard-request or open-link requests. The contract is "Read-only status" (openapi.yaml info.summary); only GET paths exist (grep of paths/*.yaml found no post/put/patch/delete). Mission-shell README: "Adapters (#20, #21), kitty-core (#19) and any write path are out of scope."
- Intents are not domain commands: there is no "approve WP", "move lane", "start mission" intent.
- Host obligations on intents with security weight: `openExternalLink(href)`: host "MUST re-validate the scheme", "MUST NOT navigate its own window" (mission-shell README "Host interface").

### Interpretation (Q2)
The three-way split exists and is mechanically enforced, with unusual rigour (lint + self-tests + planted-violation proofs). The "intents" are UI navigation/request events, deliberately not domain commands; they would not by themselves express Disposition or Contribution actions. Enforcement is bounded by static analysis (documented holes).

## 3. The data contract between host and components

### Facts
- Format: OpenAPI 3.1 (`contracts/spec-kitty/mission-status/openapi.yaml:1`), split into small YAML files (paths/, schemas/, parameters/, responses/, examples/), plus `_shared` (Problem, PageInfo, cursors). Closed schemas (`additionalProperties: false`, e.g. MissionPhase.yaml). TypeScript types are generated from it (`packages/mission-ui/src/contract/types.generated.ts`; `pnpm contract:generate`). Errors are `application/problem+json`.
- Versioning: `info.version: 1.0.0-SNAPSHOT` (openapi.yaml:3); CHANGELOG: "This version is not yet released: an unreleased contract version carries the `-SNAPSHOT` suffix" (CHANGELOG.md:7-9). Pin: `contracts/spec-kitty/PIN.json`: repo `spec-kitty/spec-kitty`, sha `805e122df79e862571839715d023920904891851`, committerDate 2026-10-08, provenance `main`. Paths pinned: `contracts/mission-status`, `contracts/_shared`.
- Endpoints (openapi.yaml): `/project`, `/missions`, `/missions/{missionId}`, `/missions/{missionId}/work-packages/{wpId}` (+`/detail`), `/missions/{missionId}/artifacts` (+`/content`), `/events` (SSE), `/drift`, `/ops/invocations`. Server base `/api/v1`.
- Entities present: Project, MissionOverview/Detail/Head (missionId ULID, slug, friendlyName, missionType, targetBranch, topology, statusLaneCounts, wpTotal, lifecycleStatus, timestamps, streamCursor, nextAction), MissionPhase, WorkPackage/Summary/Detail, Subtask, DependencyRef, Review/ReviewCycle/ReviewVerdict/ReviewOverride, Workspace, OwnedFile, ArtifactEntry/Content/Kind, DriftReport/Finding, OpsInvocation (profileId, action, actor, modeOfWork, outcome, closedBy, evidence), and three event types: `status-transition`, `mission-lifecycle`, `log-truncated`.
- Provenance of shapes: Spec Kitty's own on-disk/runtime model. Each property carries `x-source`/`x-derived` pointing to upstream Python, e.g. StatusLane `x-source: path: src/specify_cli/status/models.py symbol: Lane`; Project name from `.kittify/config.yaml project.slug`; mission identity from `meta.json`; MissionLifecycleEvent from `src/specify_cli/status/lifecycle_events.py`. The service derives from files (`status.events.jsonl`, `status.json`, `meta.json`, Ops directory records) but components never see files.
- Fixed vocabularies in the contract (verbatim):
  - StatusLane: "Exactly nine values": planned, claimed, in_progress, for_review, in_review, approved, done, blocked, canceled; "the contract never groups these values into board columns" (StatusLane.yaml:3,6-7).
  - MissionPhase.name enum: specify, plan, tasks, implement, review; "The five phases always appear in this order." (MissionPhase.yaml). Phase status: pending/in_progress/complete; basis: artifact | lifecycle_event | derived_from_status_lanes. Implement and review "rest on the status lanes of the work packages".
  - LifecycleStatus: active, planned, done, draft, discarded (derived, "never stored").
  - Topology: lanes, single_branch, coord, lanes_with_coord, unknown.
  - ReviewVerdict: approved, changes_requested.
  - MissionLifecycleEvent.eventType: seven values (MissionCreated, Specify/Plan/Tasks Started/Completed); "a type added upstream later is dropped, not forwarded."
  - `missionType` is an open string: "(new kinds may appear without a contract change)" (MissionHead.yaml:76-82).
  - `StatusLaneCounts` requires all nine keys.
- Host assumptions (what a host/adapter must satisfy): implement `MissionStatusClient` (nine reads + subscribe + five-valued `connection.state`), serve data valid against the closed contract, never reject reads (`Result` union), honour cursor rules, supply `now`, `labels` hooks, own clipboard/links/routing/refresh, load `@spec-kitty/tokens` CSS and set `data-theme`, compile Svelte for `./shell`, and have access to the private `@spec-kitty` GitHub Packages registry (README.md:16-41).

### Interpretation
The contract is Spec Kitty-specific and closed. It embeds a fixed lane set, fixed five-phase workflow, and a lifecycle derived by upstream rule. It is a derived read model, not a neutral domain model.

## 4. Spec Kitty version/artefacts targeted; drift handling

### Facts
- Targets spec-kitty `main` Mission Status contract pinned at `805e122d...` (2026-10-08), contract `1.0.0-SNAPSHOT` (PIN.json). The repo's own `.kittify/doctrine/PROVENANCE.md` and `kitty-specs/` show it was built using Spec Kitty's CLI (not a measure of runtime version targeted; no CLI version string found for the CLI itself in my reading).
- Underlying artefacts the contract is derived from (via `x-source`): `status.events.jsonl`, `status.json`, `meta.json` of each Mission directory, `tasks/WP*.md`, `.kittify/config.yaml`, review cycle files, Ops invocation records. The contract itself says "The two root status records of a Mission directory, `status.events.jsonl` and `status.json`, are not artifacts: they are not listed and are answered 404." (CHANGELOG.md).
- Studio's own code does NOT read these files. Charter: "Hosts read spec-kitty state only through published contracts and documented `--json` CLI verbs, never by parsing `kitty-specs/`, `.kittify/`, worktrees or event logs." (`.kittify/charter/charter.md:35`). Grep of `crates/` and `apps/` `.rs` files for `kitty-specs|status.events|.kittify` found nothing. (The `--json` CLI verbs route is stated in the charter; I did not find code using it.)
- The service `mission-status-api` is NOT in this repo: "Neither bundles spec-kitty or its `mission-status-api` service; both discover the installed service." (charter.md:77-78); real service is "#22" (README.md:224). Kitty core locates it by configured path, `KITTY_MISSION_STATUS_SERVICE`, or PATH search (README "Find the service").
- Drift handling, three layers:
  1. Contract digest check: Kitty core compares the service's served contract with the pin; "A service that serves a different contract than the pin is never read from ... `ContractMismatch`" (README "Kitty core"). Connection state `degraded: contract-mismatch`.
  2. Daily upstream alert: `.github/workflows/contract-drift.yml` (cron `17 5 * * *`) runs `scripts/contract/drift.mjs` comparing sha256 of pinned files with upstream `main`; "It is not a gate and never runs on pull requests" (README "Upstream drift alert").
  3. Spec Kitty-side "Drift" screen: shows upstream-reported disagreements between status.json snapshot and event log (contract DriftKind: `snapshot_disagrees_with_event_log`, `snapshot_or_event_log_missing`, `lane_branch_missing`). This is Spec Kitty's own state drift, not UI/contract drift.
- Unknown-value tolerance: screens "draw ... neutrally with its raw word" for an unknown drift kind etc. (README Drift section); artifact kind unknown renders "as given, with the neutral icon and the raw value" (artifact-viewer spec.md:487). Closed contract schemas are however strictly validated in fixtures.

### Interpretation
Drift is handled by pin+hash+digest, with graceful rendering of unknown words, but a closed schema means a Spec Kitty vocabulary change needs a new pin/contract version.

## 5. Does anything consume Charter-like definitions or Events-like records?

### Facts
- Charter-like definitions: NOT consumed. In the repo, "charter" means this project's own `.kittify/charter/` (governance of building the UI). In source, "charter" appears only in comments meaning that project charter (`packages/mission-ui/src/elements/sk-work-package-screen/sk-work-package-screen.ts:74,96`: "the four of the charter"). No Charter service client, no mission-type definition fetch, no lifecycle-definition retrieval exists. `missionType` is carried as an open string on missions, shown and searchable (missions-and-pipeline spec FR-002/FR-004), but not resolved to any definition.
- Planned/intended: a "FUTURE CONSTRAINT (operator, binding). A later Mission will adjust the pipeline dynamically based on the charter and the doctrine packs loaded. The phase bar renders `phases` in array order and count from data (never hard-coding the five names, count or order)." (`kitty-specs/missions-and-pipeline-screens-01M40SKZ/spec.md:405-407`). Same text: "The contract's `MissionPhase.name` is a closed five-value enum today; a dynamic pipeline needs a contract major version later (out of scope; to be raised on spec-kitty#5528 when designed)." (spec.md:409-411). Artifact viewer spec: "A later dynamic pipeline (artifacts following the charter and doctrine packs) must need no change to this element, only different props." (artifact-viewer-screen-01M47VP5/spec.md:487).
- Implemented part of that constraint: `sk-phase-bar` "Renders the phases it receives, in array order and in whatever number" (`packages/mission-ui/src/elements/sk-phase-bar/sk-phase-bar.ts:16`); board lanes/groups come in as a prop (spec.md:408). Defaults still hard-code the nine lanes and five default groups in `src/defaults/lanes.ts:5-11` (DEFAULT_LANE_GROUPS: planned+blocked / claimed+in_progress / for_review+in_review / approved / done+canceled) and five phase labels in `defaults/phases.ts`.
- Events-like records: The change stream `GET /events` (SSE) delivers three event kinds (status-transition, mission-lifecycle, log-truncated). It is a derived change feed from Spec Kitty's event logs, with "Raw log rows are never forwarded" (CHANGELOG.md). The shell uses events only as invalidation triggers ("A change re-reads only the displayed resources it affects, coalesced in 100 ms windows", mission-shell README "Refresh policy"). No component renders an event log; `status.events.jsonl` is not exposed. Ops screen shows "invocation records" (Ops) from the contract (read-only list).
- So: everything shown is derived from the Mission Status service's view of files (events, snapshot, meta, tasks), not from a Charter service and not from an Events service.

### Interpretation
No Charter or Events service integration exists. The only forward-looking hook is the data-driven discipline plus a documented, unbuilt "dynamic pipeline" ambition tied to Spec Kitty's charter/doctrine packs and requiring an upstream contract major version.

## 6. Hosts

### Facts
- In repo: `apps/desktop/src-tauri` (Kitty Desktop, Tauri 2 intended; "there is no Tauri dependency yet (#20)", README.md:~236), `apps/dashboard/server` (axum loopback server, #21). Both are `fn main() {}`. A runnable host does not exist in this commit. The only code actually exercising mount is `mountShell` in tests/stories and the Storybook app.
- Third-party host must implement: a `MissionStatusClient` adapter (or reuse `kitty-core` over loopback), optional `ShellHost` members (`copyText`, `openExternalLink`, `listRecentProjects`, `openProject`, `listFolders`, `onWindowRefocus`, `routeChanged`), load tokens CSS, `data-theme`, a Svelte-capable bundler (mission-shell README "Host prerequisites"). For the Lit elements alone a host could bind properties and listen to `sk-*` events directly (README.md:105-163 snippets show this).
- Packaging: both packages `"private": true`, `"version": "0.0.0"`, `"main": "src/index.ts"` (TypeScript source entry, no build output) (packages/*/package.json). `@spec-kitty/*` dependencies come from a private GitHub Packages registry requiring a `read:packages` token for every install (README.md:16-41). README says public repo but "the Spec Kitty design library it builds on is not [public]" (README.md:18). Charter plans distribution of installers and a dashboard binary "attached to GitHub Releases" (charter.md:75-78); no releases evidenced in the clone.

### Interpretation
"Components published as a package": not so. Anyone outside the org's private registry access cannot install the dependencies.

## 7. gates/ and quality tooling

### Facts
- One workflow `.github/workflows/ci.yml`; "the job ids are the gate ids and the check names are `Gate: <id>`" (README.md:463-464). Gates: preflight, typecheck, eslint, stylelint, no-io, manifest, hygiene, contract, data-driven, storybook-build, unit-tests, visual, rust, plus `proof (<gate>)` legs, `proof`, `all` (README.md:467-483).
- Compulsory?: "The operator marks `Gate: preflight` and `Gate: all` as required checks." (README.md:486). `Gate: all` "fails unless every job above succeeded; skipped or cancelled counts as failed". Compulsion is therefore a GitHub branch-protection setting by the operator, outside the repo; the charter says "Pull requests into `main`; the operator merges, agents never merge." (charter.md:~70). The repo cannot itself prove branch protection is on.
- `gates/` content: `*.selftest.ts` (no-io, data-driven, markdown-lint), `fixtures/data-driven` (91 files), `fixtures/no-io` (69 files), `plants/<gate>/` (violations per gate). Principle: "A gate that never fails proves nothing. Each gate has a plant" (README.md:546); `pnpm gate-proof` runs each gate clean, applies plant, expects failure (README.md:544-565).
- Additional gates: `terminology` ("the word 'feature' never appears in `packages/*/src` ... the canonical term is 'mission'", README.md "Gate: hygiene" row), hygiene (no tokens, absolute paths, usernames, scratchpad paths in tracked files), 341 visual story baselines compared inside a digest-pinned Playwright container.
- Stated limits: README.md:584-615 "Known limitations".

### Interpretation
Heavy, self-testing governance of the UI repo's own quality. Compulsory status is asserted by the operator's branch-protection and cannot be confirmed from source.

## 8. Relationships, maintainers, licence

### Facts
- Ocelle-HQ/muster: no mention. Grep (case-insensitive) for `muster|[the Operator's name, two terms]|Ocelle` across all tracked files returned nothing. Relationship not found in the clone.
- [the Operator's account]/kitty-mission-ui / other mission UI: not mentioned. The repo's own name is `kitty-mission-ui` (README.md:1), owned by `MOES-Media` (package scope `@moes-media`, charter "Public repository in the MOES-Media org", charter.md:75). Whether the Ocelle-HQ/studio repo is a fork/transfer/rename of MOES-Media/kitty-mission-ui is not stated in the files; the single commit message "Import the existing code base" is consistent with an import (git log).
- Spec Kitty upstream: depends on `spec-kitty/spec-kitty` (contract pin, `PIN.json`), `spec-kitty/spec-kitty-design` (exceptions sunset on issues like `spec-kitty/spec-kitty-design#530`, README.md:202), and private `@spec-kitty/*` npm packages `1.1.0-rc.10`. Issues referenced: spec-kitty#5528, #5533.
- Maintainers: the commit author is `MOES-Media` only; named individuals: not found. "operator" is the human role in the repo's governance.
- Licence: CONFLICTING signals. README.md:637-645 and charter.md:75 say AGPL-3.0-or-later (`SPDX: AGPL-3.0-or-later`), "The full text is in LICENSE". But `LICENSE` is the Apache License 2.0 text (first lines "Apache License Version 2.0, January 2004"), root `package.json:4` `"license": "Apache-2.0"`, packages' package.json `Apache-2.0`, `Cargo.toml` `license = "Apache-2.0"`. The conflict is unresolved in the tree. The design library is "MIT-licensed" (README.md:645).

## 9. Evidence quality and maturity

### Facts
- Last (only) commit 2026-12-07; 1,749 tracked files; 1 commit so history/velocity cannot be assessed.
- Versions: packages `0.0.0` private; contract `1.0.0-SNAPSHOT` pinned to an upstream commit; toolchain Node 22.22.2, pnpm 11.18.0, Rust 1.98.1.
- Built and evidenced: 15 custom elements declared in manifest (6 screens + shell chrome + patterns); 341 stories each with a committed visual baseline PNG (README.md:477,482; 341 `.png` under apps/storybook/tests, confirmed by count); 197 files under packages/mission-ui/test and 43 under mission-shell/test; Rust crates with tests (kitty-core src 17 files/2,758 lines in `src/*.rs`, tests 14 files; stub tests 9 files); gate self-tests and plants. I did not run any of these, so passing status is unverified; CI results not available in the clone.
- Specified but not built: Kitty Desktop and Kitty Dashboard hosts (#20, #21), the real `mission-status-api` (#22; lives upstream), dynamic pipeline from charter/doctrine, any write path, published packages, Windows/macOS parity (README "Platform limits").
- Spec/documentation volume is large (11 kitty-specs missions with spec/plan/tasks/acceptance matrices); the README itself states provisional timeouts and "Known limitations".
- Counts inside README drift from each other (e.g. "four stories" of the sample in README.md:49 vs 341 stories later; "the 330 stories of the merged set" vs 341); README warns "do not trust a count written anywhere else" (README.md:464).
- README references `packages/mission-ui/CHANGELOG.md` and a root `CHANGELOG.md` (README.md "Add an element" step 5); neither file exists in the tree.

## Model assumptions a consumer would inherit

1. Lanes: exactly nine fixed status lanes; `StatusLaneCounts` requires all nine keys (StatusLane.yaml; StatusLaneCounts.yaml). A work package with no events has a null lane. The contract says it never groups lanes, but `packages/mission-ui/src/defaults/lanes.ts:5-11` defines five default board groups (kanban-style columns) with `planned`+`blocked`, `claimed`+`in_progress`, `for_review`+`in_review`, `approved`, `done`+`canceled`; the grouping can be overridden by prop per spec, defaults remain.
2. Lane words and badge words ("queued", "coding", "reviewing") are English defaults in `defaults/lanes.ts` (`STATE_BADGES`); overridable via `labels` hooks.
3. Phases: five fixed contract phases (specify, plan, tasks, implement, review), in fixed order, with status pending/in_progress/complete; implement/review are derived from WP lane counts (MissionPhase.yaml). The phase-bar element itself accepts any number/names (sk-phase-bar.ts:16) but the contract and defaults (`defaults/phases.ts`) are the five.
4. Mission lifecycle: five derived values active/planned/done/draft/discarded; timestamps accepted/merged/discarded (MissionHead.yaml).
5. Mission = a directory of planning artifacts + WPs with a ULID `missionId`, `slug`, `targetBranch`, topology (lanes/single_branch/coord/lanes_with_coord/unknown). Mission is the single top-level unit; there is no Objective, Undertaking, Contribution or Disposition concept (grep for undertaking/disposition/contribution found only an unrelated test and the LICENSE text).
6. Work Package: id pattern `WP<digits>`-style files (`tasks/WP[0-9]{2,}-*.md`, CHANGELOG), subtasks, owned files with change state (changed/unchanged/unknown), dependencies, workspace, review cycles; review verdicts only approved/changes_requested; review overrides.
7. "Step": there is no step entity; the closest are the five phases and subtasks. "Execution attempt" is not modelled except Ops invocations (profileId, action, mode of work, outcome).
8. Events: three kinds only (status-transition, mission-lifecycle with seven fixed types, log-truncated); other upstream lifecycle types are dropped by contract.
9. View state: four fixed (`loading|error|empty|ready`) plus `not-found`, `nothing-selected`; unknown collapses to `empty` (README.md:57-58; sk-work-package-screen.ts:74-96).
10. Connection state: five fixed values (`connecting`, `connected`, `reconnecting`, `degraded: service-missing`, `degraded: contract-mismatch`) (port.ts:55).
11. Navigation model: routes `/missions`, `/missions/{id}`, `/missions/{id}/work-packages/{wp}`, `/missions/{id}/artifacts[/path]`, `/drift`, `/ops`, `/projects` (mission-shell README "Routes"); one project at a time; "Project" is a repository directory.
12. Artifact model: twelve fixed ArtifactKind values (review_cycle, work_package_prompt, spec, plan, tasks, data_model, quickstart, analysis_report, research, contract, checklist, other) reflecting Spec Kitty's planning file layout.
13. Ops model: Op = governed invocation of an agent profile on an action, with open/closed states, outcome, closedBy, evidence kinds (OpsInvocation.yaml).
14. Terminology gate forces "mission" and bans "feature" in `packages/*/src` (README Gate: hygiene).
15. Read-only: no commands, so no assumption about how work is dispatched or dispositions are recorded.
16. Locality: single local project, loopback service on 127.0.0.1, `Host`/`Origin`/`Forwarded` header rules (README stub section); not a multi-tenant or remote service model.

## Things a comparative reader could get wrong about Studio

- Assuming "Studio" is the project's own name: nothing in its tree says so; self-identity is kitty-mission-ui from MOES-Media.
- Assuming it is a published, installable component library: packages are private 0.0.0 and need a private registry token.
- Assuming it has working hosts: both are empty placeholders.
- Assuming the "no I/O" rule means the stack is I/O-free: I/O lives in Rust `kitty-core` and the stub; the TS side is I/O-free by lint.
- Assuming "intents" are domain commands: they are UI requests (open, select, retry, load-more, rescan, copy); no write path exists.
- Assuming it consumes Charter or an event-log API: it consumes a derived read API (Mission Status) over Spec Kitty files; Charter/doctrine integration is only a documented future constraint requiring an upstream contract major version.
- Assuming the components are vocabulary-neutral: the data-driven gate keeps vocabulary in `src/defaults/` and `labels` props, and unknown values render raw, but defaults, contract enums, and fixtures are all Spec Kitty's. Neutrality is a lint-enforced discipline plus a behavioural "foreign-vocabulary" test (README.md:594), not a different model.
- Taking README counts at face value (they disagree with themselves).
- Taking the licence from the README: LICENSE text and manifests say Apache-2.0; README/charter say AGPL-3.0-or-later.
- Treating "gates are compulsory": the repo declares gates; mandatory enforcement depends on GitHub branch protection set by the operator (unverifiable here).

## Not found / not verified

- Any occurrence of the name "Studio" in content; any link to Ocelle-HQ/muster, [the Operator's account]/kitty-mission-ui; any named maintainer; any CI run result; any published package or release.
- A Charter-service client, mission-type definition fetch, or lifecycle definition retrieval (none present).
- Any code reading `kitty-specs/`, `.kittify/` or event logs directly (none found in crates/apps; charter forbids it). The `--json` CLI verb route in the charter was not found implemented.
- The Spec Kitty CLI version Studio targets at runtime (only a contract pin commit and date; the repo's own `kitty-specs` were produced by a Spec Kitty CLI whose version I did not extract).
- Whether tests pass, gates are green, or visual baselines match (nothing was run).
- Whether the `@spec-kitty/elements` package and the upstream `mission-status-api` service exist as described (private/external; not inspected). From memory, unverified: nothing relied on.
- Line-level audit of every `fetch` token hit in `types.generated.ts` (file-level only).
- Whether the Ocelle-HQ/studio repository diverges from MOES-Media/kitty-mission-ui after the import (single commit only).
