---
okf_version: "0.2"
title: "Operation Front Door II, evidence: lens D, the opposed case"
description: "Lens D as returned (reviewer-renata): the case against reviving Pack Composer, an MCP adapter, Studio machinery, and the demand question."
doc_status: draft
updated: 2026-12-24T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door-ii]
related:
  - research/operation-front-door-ii-2026-12/evidence
---

*Research evidence, kept as returned. Paths under `/tmp/claude-0/...` and `/home/user/...` name the research session's working directories, which were not kept. Revisions: pack-composer `d40a8ba`, spec-kitty-charter `main` `f7401b2` and the rc.10 release pull request #874 head `6deb9453` (pre-release), open-packs `43bfc2c`, spec-kitty-events `d241dca`, Ocelle-HQ/studio `8b6969c`. The coordinating session's checks of these claims are in [the evidence index](./README.md#e-3-verification).*

## Delegate D (opposed lens, `reviewer-renata`): the case against Front Door II

Governance loaded: `spec-kitty agent profile show reviewer-renata` worked [OBSERVED-RUN]. `spec-kitty charter context --action review --profile reviewer-renata` was refused with "Charter file not found at `.kittify/charter/charter.yaml`" [OBSERVED-RUN], so no charter context was applied. I read DIRECTIVE_056 in full (`open-packs:packs/foundation/directives/056-purpose-before-proxy.directive.yaml`). Nothing was modified. The pack-composer clone is shallow (`git rev-parse --is-shallow-repository` = true), so I could not check its history [OBSERVED-RUN].

## Questions for the Operator / Architect (please put these through AskUserQuestion)

1. **Charter refuses every browser, and that guard cannot be switched off.** Any web frontend therefore needs either (a) a new backend-for-frontend (BFF) service that holds a Charter bearer token, or (b) an amendment to Charter ADR-0018 D9 / ADR-0087. Which one, if either, may the commission assume? This is an architectural decision, not something to design around.
   - Evidence: `spec-kitty-charter:service/packs/src/main/java/ai/speckitty/charter/packs/infra/api/WorktreeGuard.java:32,40,72,204-209`, which says "never a browser" and refuses with a 403 any request carrying `Origin`, `Sec-Fetch-Site` or `Sec-Fetch-Mode` [OBSERVED-SOURCE].
   - `docs/adr/0018-action-context-read-and-seam-access-surface.md:325` ("The browser checks are always on") and `docs/adr/0087-scoped-bearer-tokens-and-the-four-authorities.md:64` (that rule still stands) [OBSERVED-SOURCE].
2. **Is there a named human consumer?** I found none (section 5). Should the commission continue without one, or close as "no demonstrated need"?

## 1. Against reviving Pack Composer

**It is not a frontend over Charter. It is a second governance system.**
- Its Go/PocketBase server keeps its own `packs`, `pack_artifacts`, `pack_version_history`, `charters` and `charter_items` collections (`pack-composer:server/collections/bootstrap.go:17-41`) [OBSERVED-SOURCE].
- It serves its own activation API: `/api/charters/{id}/activate`, `/items/{id}/toggle` and `/grid` (`server/handlers/register.go:13-43`) [OBSERVED-SOURCE].
- It reimplements three things Charter owns:
  - pack ancestor resolution (`server/pack/resolve.go:1-40`);
  - conflict detection (`server/charter/conflict.go:37-41`), whose rule is "2+ items share (type,id) but differ in PackName" [OBSERVED-SOURCE];
  - Core's bundle schema, hand-mirrored (`server/charter/bundle.go:14-17,171,215-218`): "mirrors spec-kitty's src/charter/schemas.py" and "this project has no source of truth for spec-kitty's own project-governance concepts" [OBSERVED-SOURCE].
- The conflict rule disagrees with Charter's. Charter judges sibling conflicts with settlement entries and builds-on order (`spec-kitty-charter:contracts/charter/paths/offering.yaml:26-30`, ADR-0095) [OBSERVED-SOURCE]. Pack Composer's grouping is coarser, so it would report conflicts that Charter settles [INFERENCE].
- It has no authentication (`pack-composer:README.md` Notes; `bootstrap.go:14`, "no auth this mission") [OBSERVED-SOURCE].
- About 6,200 non-test Go lines would have to be discarded or rewritten [OBSERVED-RUN, `wc`].

**What can be salvaged is the web-ui, not "Pack Composer".**
- Stack: Angular `^22.1.0`, spartan-ng, Tailwind 4, and `pocketbase` as the data client (`web-ui/package.json:17,23,31,45`) [OBSERVED-SOURCE].
- About 11,000 non-test TS lines and 61 spec files [OBSERVED-RUN].
- Every data-access service is bound to PocketBase (`web-ui/src/app/features/packs/data-access/packs-read.service.ts:2-6`; `charters-api.service.ts:4,39`) [OBSERVED-SOURCE].
- The renderers for each artifact kind (`features/packs/artifact-detail/*-content.ts`) are the only Charter-shaped asset [INFERENCE: their field shapes were derived from Core's pre-service schema and need re-checking against Charter's DTOs].

**The cheapest options that keep the guarantee, in order:**
- **(a) No UI.** The RC9 CLI already has `charter activate`, `deactivate`, `pack`, `org add/remove`, `consistency-check` and `list` [OBSERVED-RUN, `spec-kitty charter --help`]. Whether these call the hosted service rather than local files is [UNVERIFIED].
- **(b) Charter's docs site** for browsing. `site/` is Astro (`spec-kitty-charter:site/astro.config.mjs`) [OBSERVED-SOURCE]. Live governance is not rendered there [UNVERIFIED].
- **(c) A fresh, small read-mostly UI** behind a thin BFF, reusing the kind renderers.

Where the case fails: the renderers and the signal store are reasonable, current Angular work. Keeping them costs less than writing them again, if a UI is wanted at all [INFERENCE].

## 2. Against an MCP adapter

- Charter's own accepted ADR defers MCP: "MCP is deferred … would be one more thin adapter over the shared use-case seam" (`spec-kitty-charter:docs/adr/0007-rest-hateoas-contract-of-record.md:81-83`; status `Accepted`, front matter) [OBSERVED-SOURCE]. Its invariant is "REST and MCP may never implement charter resolution independently" (`:86`).
- An adapter that lives outside Charter is therefore the riskier option, and an adapter inside Charter is Charter's decision, not this commission's [INFERENCE].
- Agents already have:
  - a contract that serves itself (`GET /openapi.yaml`, `contracts/charter/openapi.yaml:152`) [OBSERVED-SOURCE];
  - a guide to generating a client (`docs/guides/generate-a-client.md:2-3`) and a generated Java client (`client-java/`) [OBSERVED-SOURCE];
  - `pack-doctor`, which checks packs with no service and gives "the same codes and words" as registration (`docs/guides/check-packs.md`, `charter.pack-doctor-jar.gradle.kts:32`; ADR-0083) [OBSERVED-SOURCE].
- curl with a scoped bearer token works, because CLI and agent requests send none of the browser headers [INFERENCE from the guard].
- The cheapest arrangement is a toolguide or skill that teaches the operations and scopes (ADR-0087's five scopes) over curl or the generated client [INFERENCE].

Where the case fails: HATEOAS plus 70-odd paths is a lot to load into an agent's context. An MCP surface that is curated *by Charter* could earn its place once agent trials show real friction. No such trial evidence exists [UNVERIFIED].

## 3. Against Atomic Design, Storybook, Web Components, federation and "Kitty Studio"

- The web-ui already vendors a component library: 411 files of spartan "helm" primitives under `web-ui/libs/ui/` [OBSERVED-RUN]. A second formal component layer would duplicate it [INFERENCE].
- There is one prospective frontend.
- The "Studio" precedent is not encouraging. `Ocelle-HQ/studio` has one import commit, private `0.0.0` packages and empty host placeholders, and calls itself `kitty-mission-ui` with Lit web components (`wayfinder:docs/research/operation-clockwork-2026-12/external-systems.md:392-402`) [OBSERVED-SOURCE, delegate-verified there].
- Core removed its bundled dashboard (#5530), and Wayfinder records that removal as simplification (`wayfinder:docs/research/architectural-coherence/a-historical-correlation.md:151`) [OBSERVED-SOURCE].
- Module federation pays off with several independently deployed teams. None is evidenced here [INFERENCE].

**Smallest arrangement that does not foreclose later composition:** one Angular app, with:
- route-level feature folders (already present: `features/charters`, `features/packs`);
- one typed data-access layer generated from Charter's OpenAPI;
- no globally shared mutable state beyond what Charter returns.

Later composition needs a stable contract (Charter's OpenAPI) more than a module runtime [INFERENCE].

## 4. RxJS versus signals: the question is moot

- Pack Composer is already signal-first: 48 files use `signal(`/`computed(`, while 10 files import RxJS and none use `BehaviorSubject`, `switchMap` or `combineLatest` [OBSERVED-RUN, grep over `web-ui/src`].
- `ActiveCharterStore` is a plain signal store with an async `refresh()` (`web-ui/src/app/features/charters/shared/active-charter.store.ts:1-50`) [OBSERVED-SOURCE].
- Charter offers no push channel (no SSE or WebSocket path in `contracts/charter/openapi.yaml:148-290`) [OBSERVED-SOURCE]. Request/response plus signals is therefore enough, and RxJS-heavy streams would model events that do not exist [INFERENCE].
- A lighter framework is not justified either, given the existing Angular asset [INFERENCE].

## 5. Demonstrated human need: none found

- Front Door I was about how agents orient themselves, not about a UI (`wayfinder:docs/research/operation-front-door-2026-12/README.md:1-5`) [OBSERVED-SOURCE].
- Searching Wayfinder's architecture, ADRs and context for frontend, UI or human-administrator needs found nothing that requires a Charter admin UI [OBSERVED-RUN]. The Open Reach PR notes were not found by name [UNVERIFIED].
- The Architect's rule applies: "The absence of a demonstrated need is a legitimate outcome" (`wayfinder:docs/context/architect-answers-2026-12-18-front-door.md:81`) [OBSERVED-SOURCE].
- Fair counter-evidence:
  - Charter's docs name a human `governance-lead` audience (`spec-kitty-charter:docs/guides/check-packs.md` front matter; `enforce-org-presets.md:16`) [OBSERVED-SOURCE].
  - Wayfinder calls an adopter's connecting of material "a first-class composition use case" (`wayfinder:docs/architecture/domain/knowledge-establishment-and-guidance.md:324-328`) [OBSERVED-SOURCE].
  - Both establish a *role* and a *use case*. Neither establishes that a *graphical* surface is needed [INFERENCE].

## 6. Where boundaries would break

1. **The BFF becomes a governance service.** The browser guard (Q1) forces a server-side holder of the token. Charter defers per-activation authorisation: "a token that holds `activation:read` reads every activation" (`docs/adr/0087…:151-155`, decision 7) [OBSERVED-SOURCE]. A multi-user UI would be pressed to add its own per-user or per-activation authorisation, which means re-deciding ADR-0087's four authorities outside Charter [INFERENCE].
2. **The UI keeps registration state.** Registration status can only be read by id (`contracts/charter/paths/pack-registrations_registrationId.yaml:1-16`), and there is no list operation [OBSERVED-SOURCE]. `GET /packs` was removed (`contracts/charter/CHANGELOG.md:4688-4691`) [OBSERVED-SOURCE]. A "see failed registrations" screen would have to persist registration ids itself, which is the start of a local store of governance history [INFERENCE].
3. **The UI computes "effective" governance.** The offering says "Merging is not applied yet (#10, #11): the offering lists the packs, not a merged result" (`contracts/charter/paths/offering.yaml:13-14`) [OBSERVED-SOURCE]. A UI asked to "inspect effective governance" across packs could start merging on the client, as Pack Composer's grid and conflict code already does. Charter does serve `/activations/{id}/artifacts`, `/context`, `/tensions`, `/skipped`, `/graph` and the offering's `refusedClosures` (`openapi.yaml:234-280`; `offering.yaml:26-34`) [OBSERVED-SOURCE]. A UI that renders only those keeps a single authority. Here the case against fails: for activations, Charter's API is rich enough that no reimplementation is forced.
4. **Mission Status would reproduce Core's state machine.** Mission-level derived states (`active, stale, abandoned…`, thresholds of 14 and 30 days) live only in Core code, `status/lifecycle.py::_classify_state` (`wayfinder:docs/research/operation-clockwork-2026-12/execution-traces.md:620`) [OBSERVED-SOURCE, via Wayfinder]. No events or API projection exposes them, so a Studio view would recompute them [INFERENCE]. Defer it until Core or Events publish that projection.

## Bottom line

Pack Composer should not be revived as such. Its server is a competing governance model built on a pre-service schema [OBSERVED-SOURCE], although its web-ui code is worth keeping if a UI is ever wanted.

If no human consumer can be named, the cheapest option that keeps the guarantee is the CLI, plus a Charter toolguide over curl or the generated client, plus `pack-doctor`.

If one can be named and the Architect resolves Q1, the next option is a single Angular app with signals and generated DTOs, behind a BFF that holds the token and decides nothing.

Defer MCP, Storybook, Atomic Design, federation, Studio and Mission Status. Each lacks a consumer, or depends on a projection that does not yet exist.

Delegated-review limitation (DIRECTIVE_056): this is one opposed reading of source by one session. It is not an independent review. I built or ran nothing beyond grep, wc and `--help`.
