---
okf_version: "0.2"
title: "Operation Front Door II, evidence: lens A, frontend reuse"
description: "Lens A as returned (frontend-freddy): Pack Composer's web UI inventory, build and tests, classification, Atomic Design fit, Ocelle Studio patterns, effort."
doc_status: draft
updated: 2026-12-24T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door-ii]
related:
  - research/operation-front-door-ii-2026-12/evidence
---

*Research evidence, kept as returned. Paths under `/tmp/claude-0/...` and `/home/user/...` name the research session's working directories, which were not kept. Revisions: pack-composer `d40a8ba`, spec-kitty-charter `main` `f7401b2` and the rc.10 release pull request #874 head `6deb9453` (pre-release), open-packs `43bfc2c`, spec-kitty-events `d241dca`, Ocelle-HQ/studio `8b6969c`. The coordinating session's checks of these claims are in [the evidence index](./README.md#e-3-verification).*

## Squad A: frontend reuse and component architecture (profile `frontend-freddy`)

The profile and governance loaded from /home/user/wayfinder: spec-kitty 4.0.0rc9, `frontend-freddy`, and `charter context --action research`, whose paradigms include atomic-design. **I have no questions that need the Operator.** One decision below belongs to the Architect or Operator, but it does not block this report: Q-A1, about Pack Composer's local "charter" concept. I opened no Op, because I was working as a read-only squad delegate.

## Headline findings

- **F1. The frontend builds, and the coupling is concentrated in one layer.** Angular 22 with signals, Spartan/helm on Tailwind 4, Vitest. There is a clean split between pages that hold services and presentational components. All PocketBase coupling sits in `features/*/data-access/` plus 9 page or container components. Rehabilitating it is feasible.
- **F2. Its domain is the wrong authority.** Pack Composer keeps its own `charters` and `charter_items` collections in PocketBase, and the browser reads and writes them directly. It composes charters client-side, with an "active charter" concept. Under the Operator's direction that Charter is authoritative, that whole model retires. Only the presentation survives.
- **F3. Ocelle Studio is the better pattern source.** It has presentational web components with no I/O, a `status` view state, `sk-*` intent events, a host port typed from a pinned OpenAPI contract, an intent table, and Storybook as the workbench. That maps almost one-to-one onto "feature state adapters plus intention events". Its own build is mid-migration: it still imports a design library that no longer exists.
- **F4. Recommendation [INFERENCE]: a small fresh frontend that takes selected parts of Pack Composer.** Use Ocelle's contract and port pattern as the shape. Lift Pack Composer's helm atoms, theme tokens, sanitised markdown renderer and the generic molecules from its `shared/` folder. Do not carry forward Pack Composer's data-access, pages or charter store.

## 1. Pack Composer inventory (`open-kitty/pack-composer@d40a8ba`)

- **Stack [OBSERVED-SOURCE]:**
  - Angular `^22.1.0`, `@angular/cdk 22.0.0`, `@spartan-ng/brain ^1.3.1`, Tailwind `^4.1.12`, `pocketbase ^0.27.1`, `rxjs ~7.8.0`, `marked ^18`, `dompurify ^3.4`, Vitest `^4.0.8` with jsdom, TypeScript `~6.0.2` (`web-ui/package.json:13-49`).
  - The builder is `@angular/build:application`. The initial budget is a 500 kB warning and a 1 MB error (`web-ui/angular.json:17,33-37`). Tests use `@angular/build:unit-test` (`angular.json:64-66`).
- **Routes [OBSERVED-SOURCE]:**
  - `AppShell` sits at the root, with `''` redirecting to `packs` (`src/app/app.routes.ts:5-21`).
  - Packs routes: overview, `:id`, `:id/agents/:profileId`, and 8 artifact-kind routes, all pointing at `ArtifactDetailPage` (`features/packs/packs.routes.ts:10-62`).
  - Charters routes: overview and `:id` grid (`features/charters/charters.routes.ts:9-18`).
- **Components [OBSERVED-SOURCE]:** 62 `app-*` selectors (inventory table built by grepping `selector:` and `inject(` over `src/app`).
  - **Containers** (they inject data services): `charter-detail.page`, `charter-overview.page`, `active-charter-switcher`, `agent-detail.page`, `artifact-detail.page`, `mission-step-contract-content`, `pack-artifact-table`, `pack-artifact-tabs`, `pack-detail.page`, `pack-profiles-tab`, `pack-overview.page`, `add-to-charter-control`, `app-shell` (it injects `ActiveCharterStore`).
  - **Presentational** (inputs and outputs only): everything else, for example `pack-table`, `charter-grid`, `charter-grid-card`, the dialogs, the content renderers, `breadcrumb`, `error-state` and `loading-indicator`.
- **Services:**
  - `PocketBaseClient` uses a default URL of `http://127.0.0.1:8090` (`data-access/pocketbase.client.ts:5,20-27`).
  - `PacksReadService` calls `pb.collection('packs'|'pack_version_history')` directly (`packs-read.service.ts:8-50`).
  - `ChartersReadService` reads `charters` (`charters-read.service.ts:9,46`).
  - `CharterMembershipService` queries `charter_items` directly (`charter-membership.service.ts:10,41-75`).
  - `PacksApiService` calls the Go routes `/api/packs/*` through `fetch` (`packs-api.service.ts:33-86`).
  - `ChartersApiService` calls `/api/charters/*` (`charters-api.service.ts:38-162`).
  - The server registers those routes at `server/handlers/register.go:13-43` [OBSERVED-SOURCE].
- **State [OBSERVED-SOURCE]:**
  - Signals: `ActiveCharterStore` holds `signal`/`computed` state and does an optimistic `setActiveCharterId` (`charters/shared/active-charter.store.ts:16-52`). Components use `input()`.
  - RxJS is used only for `Subject` plus `debounceTime` on filters (`pack-overview.page.ts:14`, `charter-overview.page.ts:14`).
  - Services are async and Promise-based, using Angular 22's `@Service()`.
- **Authentication [OBSERVED-SOURCE]:** none. Collections are open by design, under the comment "C-003: no auth this mission" (`server/collections/bootstrap.go:14-15`). CORS allows the Angular localhost origin (`server/main.go:42-44`).
- **Tests and CI:**
  - There are 61 spec files [OBSERVED-RUN].
  - CI builds and tests only `server/` (`.github/workflows/ci.yml:17-47`) [OBSERVED-SOURCE]. Nothing checks the web UI in CI.
- **Build and test run [OBSERVED-RUN]:** in a copy at `/tmp/claude-0/s/166032947287/scratchpad/squad-a/web-ui`, with Node 22.24.0 and npm 10.9.9. `package.json` pins `npm@11.16.0`, so this is not the pinned toolchain.
  - `npm ci`: OK, but npm reports 58 vulnerabilities, 5 of them critical.
  - `npm run build`: **succeeds**, with a warning that the initial bundle is 869.92 kB against the 500 kB budget.
  - `ng test --watch=false`: **2 of 498 tests fail**, in `charters-api.service.spec.ts:364,387`, with `TypeError: object.stream is not a function`. The failures are on `new Response(new Blob(...))`.
  - [INFERENCE] The cause is jsdom's Blob together with Node's Response, which is an environment problem, not a logic one.
  - Logs: `/tmp/claude-0/s/166032947287/scratchpad/squad-a/{npm-ci,build,test}.log`.
  - While these ran, the proxy refused connections to Playwright download hosts. I did not identify what made those requests [UNVERIFIED].

## 2. Classification

- **Reusable as-is (presentation only) [OBSERVED-SOURCE for what they inject; INFERENCE for the verdict]:**
  - `shared/` folder (`src/app/shared/`): `breadcrumb`, `confirm-dialog`, `error-state`, `loading-indicator`.
  - In `features/packs/detail/`: `chip-overflow-list`, `chip-overflow-toggle`, `pack-facet-filter`.
  - `layout/theme-selector` and `theme.service`.
  - `markdown-content`: a fresh `Marked` instance sanitised with DOMPurify before `[innerHTML]` (`artifact-detail/markdown-content.ts:2-3,111,156,186`).
  - The vendored helm library: 61 directories under `libs/ui`, 411 `.ts` files. The app uses 26 of them, mostly `button` (27 imports), `badge` (21), `input`, `field`, `tooltip`, `dialog` and `table` (grep count) [OBSERVED-RUN].
- **Adapt (presentation with domain assumptions):**
  - Pack tables and filters (`pack-table`, `pack-filters`). They assume `origin`, `validation_status`, `source_path`, and `project_key` read "from org-charter.yaml" (`packs/models/pack.models.ts:3-5,34-41`).
  - The per-kind renderers: directive, tactic, procedure, styleguide and toolguide content, and the agent tabs. They hard-code a fixed kind list that includes `mission_step_contract` (`packs/detail/artifact-types.ts:4-14`).
  - Charter grid, cards and dialogs. They assume a client-composed grid keyed by `ArtifactKind` (`charters/models/charter.models.ts:45-62`).
  - `in-charter-badge`.
- **Retire (service-coupled or obsolete):**
  - All of `data-access/`, including `pocketbase-filter.util` and `artifact-record-id.util` (PocketBase record IDs).
  - All pages.
  - `ActiveCharterStore`, `CharterMembershipService` and `add-to-charter-control`, which make the browser the composition authority.
  - `pack-import-dialog`, which asks for "an absolute filesystem path to a local doctrine pack directory" (`overview/pack-import-dialog.ts:39`).
  - Remove with `delete_files` (`packs-api.service.ts:47-50`).
  - Export validation through `X-*-Validation-*` headers produced by CLI validation (`packs-api.service.ts:76-84`; `charters-api.service.ts:128-136`).
  - `mission-step-contract-content`, which injects a service and renders a kind that no longer exists. The probe for the kind is in r5 §F8.4.
  - The server hard-codes core's `selected_<kind>` keys (`server/charter/bundle.go:44-47`). This confirms r5 U2 [OBSERVED-SOURCE].
- **Q-A1 (for the Architect or Operator; not blocking):** should the user-facing "active charter" or "charter draft" concept survive at all as a view of Charter's composition? If it does, its semantics and persistence belong to Charter. The frontend would keep only view state: a selection held before the intention is submitted.

## 3. Fit to Atomic Design

- **What exists today [OBSERVED-SOURCE]:**
  - **Tokens:** CSS custom properties for light and dark themes (`--background`, `--primary`, `--radius`, `--sidebar-*` and so on) in `src/styles.css:8-60`. They are shadcn-style "nova" tokens (`components.json:4`), not a Kitty token set.
  - **Atoms and molecules:** the helm `libs/ui` directives (button, badge, input, field).
  - **Organisms:** the presentational feature components (`pack-table`, `charter-grid`).
  - **Templates:** `app-shell` only.
  - **Pages:** `*.page.ts`.
- **Missing pieces:**
  - The layering is implicit: there is no `atoms`/`molecules` folder boundary and no lint rule.
  - The organisms are tied to Angular plus Pack Composer's models.
  - There is no Storybook or other workbench (`.storybook` is absent) [OBSERVED-RUN].
  - There is no axe or other accessibility test (grep finds none) [OBSERVED-RUN].
  - There are no feature-state adapters: pages call services and set local signals.
- **Verdict [INFERENCE]:** it is a reasonable starting point for the atoms, molecules and tokens of an Angular-only Studio. It is a weak base for a shared, cross-host library, because the helm directives are Angular-only.

## 4. Ocelle Studio (`ocelle-hq/studio@8b6969c`, external evidence, not intended architecture)

- **Stack [OBSERVED-SOURCE]:**
  - A pnpm monorepo: `packages/*`, `apps/*`, `vendor/ocelle/*` (`pnpm-workspace.yaml:1-6`).
  - `@moes-media/mission-ui` holds **Lit 3.3.3 web components** (`packages/mission-ui/package.json:8-13`).
  - `@moes-media/mission-shell` is a **Svelte 5** shell (`packages/mission-shell/package.json:15-19`).
  - The apps are `dashboard/server`, a Tauri desktop app (`apps/desktop/src-tauri`) and Storybook (`apps/`).
- **Component library and tokens:**
  - The vendored `@ocelle/tokens`, `@ocelle/styles` and `@ocelle/elements` (with a custom-elements manifest) are pinned by sha in `VENDOR.json` (`README.md:29-45`).
  - Project CSS is for layout only and uses `--sk-*` tokens. Stylelint rejects colour and font literals (`README.md:71-72`).
- **Composition:** npm workspace packages plus custom elements. There is no module federation [OBSERVED-SOURCE]. Each screen contract is:
  - data in as properties;
  - a `status` of `loading`, `error`, `empty` or `ready`;
  - **user intents out as bubbling, composed `sk-*` CustomEvents**;
  - **no I/O**;
  - every property and event declared in the custom-elements manifest.

  Sources: `README.md:55-62` and `src/view-state.ts:1-4`.
- **State and adapters:**
  - The `MissionStatusClient` port is transport-free. Its reads return `ok`, `refusal` or `unavailable` and never throw, and it reports connection states (`mission-shell/src/client/port.ts:1-66`).
  - Its types are generated with `openapi-typescript` from a pinned `contracts/spec-kitty` copy of `open-kitty/spec-kitty-events` `service-v0.1.0-rc.5` (`contracts/spec-kitty/PIN.json:2-7`).
  - An `INTENT_TABLE` maps each (tag, event) pair to a controller command (`mission-shell/src/intents/table.ts:1-50`).
  - The host capabilities are optional and each has a fallback (`core/host.ts:6-24`).
- **Preview:** Storybook 10 for web components, with visual tests through Playwright (`package.json:21-27,52-53`).
- **Accessibility:**
  - There are explicit focus-order, role and landmark tests, with "no axe" (`mission-ui/test/sk-artifact-screen.a11y.test.ts:1-4`) [OBSERVED-SOURCE].
  - An `a11y` review lens exists (`docs/development-workflow.md:66`).
- **Caveats:**
  - The README says the `@spec-kitty/*` library is gone, yet `mission-ui` still imports it, so Storybook, typecheck and tests are blocked (`README.md:8-11`). There are 28 such import lines [OBSERVED-RUN].
  - I did not run its build.
- **Portable as patterns [INFERENCE]:**
  1. A screen contract: properties in, `status` view state, intention events out, no I/O, enforced by lint.
  2. A port per domain, typed from the pinned published OpenAPI spec, with results that are never thrown. This is the "feature state adapter".
  3. One declarative table from intention to command.
  4. Tokens as a separate package, with styling literals linted out.
  5. A component manifest as the API record.
  6. Storybook stories per view state.
  7. Optional host capabilities, so one module runs in different hosts, which is how Kitty Studio could compose them.

## 5. Effort comparison [INFERENCE]

- **Selective rehabilitation:** keep the Angular app and replace `data-access` with a Charter REST client.
  - **Cost:** rewrite every page, because they all orchestrate PocketBase reads. Remove the charter store, membership, import, remove and export flows, which are the bulk of the feature logic. Re-map the models to Charter's DTOs. Remap the kind list. Add Storybook and accessibility tests. Fix the bundle budget and the 2 failing tests. Clear 58 audit findings.
  - **Reuse:** atoms, tokens and about 10 molecules.
  - **Risk:** the old composition-in-the-browser assumptions persist through the organisms' inputs.
- **Small fresh implementation** using Ocelle's contract and port pattern, against Charter's published OpenAPI:
  - **Cost:** scaffolding, a generated client, a few organisms (pack list, artifact view, composition view).
  - **Reuse:** it can still lift Pack Composer's tokens, helm atoms and markdown renderer (if it stays on Angular), and its UX layouts as reference.
- **Rough size:** the reusable share of Pack Composer's frontend is about 15–25%, by component count. The domain organisms and every page need rework either way. Fresh, but harvesting those parts, is roughly equal or lower effort, and it leaves no hidden competing authority.
- **Decision still open (Architect):** the framework. Angular with helm reuses Pack Composer's atoms. Lit web components are what make cross-host Studio composition natural. This should be settled before either path starts.

## Not checked

- The shape of the Charter service's REST API, and whether its DTOs can drive the organisms.
- Ocelle's build, Storybook or tests (not run).
- Pack Composer with the pinned npm 11.16, a browser smoke run or axe.
- The Go server build.
- Whether `@Service()` is stable Angular 22 API or experimental (the build accepted it).
