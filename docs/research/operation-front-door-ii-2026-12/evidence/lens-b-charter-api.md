---
okf_version: "0.2"
title: "Operation Front Door II, evidence: lens B, Charter API coverage"
description: "Lens B as returned (architect-alphonso): Charter contract coverage of the human journey at rc.9 and the rc.10 release head, auth, clients and agent material."
doc_status: draft
updated: 2026-12-24T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door-ii]
related:
  - research/operation-front-door-ii-2026-12/evidence
---

*Research evidence, kept as returned. Paths under `/tmp/claude-0/...` and `/home/user/...` name the research session's working directories, which were not kept. Revisions: pack-composer `d40a8ba`, spec-kitty-charter `main` `f7401b2` and the rc.10 release pull request #874 head `6deb9453` (pre-release), open-packs `43bfc2c`, spec-kitty-events `d241dca`, Ocelle-HQ/studio `8b6969c`. The coordinating session's checks of these claims are in [the evidence index](./README.md#e-3-verification).*

## Delegate B: Charter API coverage and agent administration (profile `architect-alphonso`)

Profile and governance loaded with `spec-kitty agent profile show architect-alphonso` and `charter context --action research --profile architect-alphonso`, run from /home/user/wayfinder [OBSERVED-RUN]. This was a read-only investigation (an Op-sized question). I opened no Op and modified no repo. I read the refs with `git show`. SC = `open-kitty/spec-kitty-charter`. Refs: `rc9` = tag `contract-charter-v0.2.0-rc.9` (f67edea6); `pr874` = 6deb9453.

## Questions for the Operator/Architect (please put them through AskUserQuestion)

1. **Browser access is refused by design.** Charter answers any request that carries `Origin`, `Sec-Fetch-Site` or `Sec-Fetch-Mode` with 403, "whatever it carries". The contract also says the browser checks "are always on" (SC:contracts/charter/openapi.yaml:311 @pr874; SC:docs/adr/0087-…:64). No CORS exists. The decision needed: should Pack Composer be a server-side backend-for-frontend that holds the token and talks to Charter? Or should Charter be asked for a browser or CORS mode? That second option would reopen ADR-0087 D9 and the anti-DNS-rebinding guard. [OBSERVED-SOURCE]
2. **Charter's own docs place "the pack composer" elsewhere.** They put it in Team Kitty as a reader of the *Mission Status Read API*, not of Charter (SC:docs/context/product.md:50; SC:docs/context/system-context.md:35,46,58 @pr874). Should Front Door II amend Charter's system context, through Charter's own practice, so the Composer becomes a Charter API consumer?

## Coverage table (rc9 vs pr874)

The path set and the operationIds are **identical** at rc9 and pr874: 81 operations, extracted and diffed [OBSERVED-RUN]. The only pr874 contract change is the new refusal `422 lifecycle_edge_missing` on registrations and activation writes. pr874 also bumps the contract version to 0.2.0-rc.10 (SC:contracts/charter/CHANGELOG.md, rc.10 section; SC:contracts/charter/schemas/CharterRefusalCode.yaml enum and x-refusal @pr874). Apart from the release assembly, `main` has the same contract (version 0.2.0-SNAPSHOT).

| Journey | Operations (method path → operationId) | Status |
|---|---|---|
| (a) Connect, health, version, capabilities | `GET /` getApiRoot (HATEOAS links); `GET /info` getServiceInfo; `GET /openapi.yaml` getOpenApiDocument. All three need a valid token, any scope. Every answer carries the `Charter-Contract-Version` header. Spring actuator exposes `health` only, with no details (SC:service/deployable/src/main/resources/application.yaml). No capabilities endpoint: unbuilt operations would carry `x-reserved` and answer 501, but none carry it now (git grep empty). `GET /offering/kinds` getKindTaxonomy lists the kinds served. | supported (health is unauthenticated actuator [INFERENCE: path `/actuator/health`, not checked]) |
| (b) Discover and register packs | `POST /packs` registerPackFromSource, with PackSource kind `https_archive`, `git` (https only, one ref; a branch ref needs If-Match or If-None-Match, else 428) or `filesystem`. `PUT /packs/{packId}` registerPackFromArchive (upload as gzip tar or zip). `?dryRun=true` judges without writing. Both answer 202 plus a Location to poll with `GET /pack-registrations/{registrationId}` getPackRegistration. Registration is off by default (`charter.registration.enabled`; 503 `pack_source_unavailable`). `DELETE /packs/{packId}` deletePack. *Discovering* Open Packs, i.e. a catalogue of what could be registered, is **not** in the API. | registration supported; discovery unavailable |
| (c) Browse packs, versions, artefacts, dependencies | `GET /offering` getOffering (packs in merge order, `dependsOn`, `registrationState`, `refusedClosures`). `GET /packs/{packId}` getPack. `GET /packs/{packId}/doc` getPackDocument. `GET /packs/{packId}/artifacts` listPackArtifacts. `GET …/artifacts/{kind}/{artifactId}` getPackArtifact. `…/references` listArtifactReferences. `GET …/presets`, `…/presets/{presetId}`. Plus typed reads (skill, asset (+payload), glossary, routing_catalog, agent_profile, mission_type, steps, skeletons). There is no `GET /packs` list: the offering is that list. | supported; version *history* listing not seen [UNVERIFIED] |
| (d) Governance definitions, profiles, skills, mission types, lifecycles | The pack-scoped reads above: getPackAgentProfile, listPackSkills/getPackSkill, getPackMissionType/Step/Skeleton, plus generic `{kind}` reads for directives and the like. Lifecycles come embedded in the mission type (schema `MissionWorkPackageLifecycle`); I found no separate lifecycle path. | supported (lifecycle partial) |
| (e) Failures and conflicts | Every error is `application/problem+json` (SC:contracts/_shared/responses/Problem.yaml). A closed enum `CharterRefusalCode` carries per-code `status` and `retryable` in `x-refusal`. Schema violations come back as JSON-Pointer `violations`. Composition conflicts arrive as `refusedClosures` in getOffering (still a 200), with codes such as pack_sibling_conflict and pack_dependency_cycle. `GET /activations/{id}/tensions` getActivationTensions; `GET …/skipped` getActivationSkippedReport; `GET …/graph` getEffectiveGraph. A `PackDoctorReport` schema exists, but I did not find which operation answers it. | supported |
| (f) Activations | `GET/POST /activations` listActivations, createActivation. `GET/PUT/DELETE /activations/{id}` get, replace, delete. `PUT/DELETE …/selections/{kind}/{id}` select, unselect. `PUT/DELETE …/exclusions/{kind}/{id}` deactivate, reactivate. `PUT …/presets/{presetId}` applyActivationPreset. `GET …/packs` listActivationPacks. | supported |
| (g) Effective definitions and provenance | `GET …/artifacts` listEffectiveArtifacts, `…/{kind}/{id}` getEffectiveArtifact. The read carries `packId`, `state`, `reason`, `satisfiedBy`, `conditionallyOverriddenBy`, `policy`, `revision` and `governanceFingerprint`. Also the effective profile, skill, asset, glossary, mission-type and routing reads; `…/context` getEffectiveConsultationContext; the action context, prompt and profile selection; model recommendation; vocabulary (terms, Contextive, taboos). | supported |
| (h) Authoring pack source | No git or source authoring. A *functional* write surface exists inside Charter's store: `POST/PUT` for directive, paradigm, styleguide and toolguide only (registerPackDirective/putPackDirective, …); `DELETE …/artifacts/{kind}/{id}` deletePackArtifact; `PUT/DELETE /packs/{packId}/relationships`. Other kinds (profiles, skills, mission types, procedures) can only be written by registering the whole pack. | partial (store writes for 4 kinds); source authoring unavailable |

All of the above is [OBSERVED-SOURCE] from SC:contracts/charter/paths/*.yaml and SC:contracts/charter/openapi.yaml:148-290, at both refs.

## 2. Authentication and authorisation

- **Scheme.** HTTP bearer `charterToken`, with five role-name scopes: `offering:read`, `offering:publish`, `activation:read`, `activation:compose`, `activation:modify`. Getting the wrong scope gives 403 `scope_missing` before any lookup (SC:contracts/charter/openapi.yaml:294-330; SC:docs/adr/0087-…md:108-120, Accepted 2026-12-12). [OBSERVED-SOURCE]
- **Modify vs compose.** `activation:modify` (select, apply preset) cannot undo established choices. Unselect and deactivate need `compose`. That is a ready-made UI permission tier. [OBSERVED-SOURCE]
- **Trust boundary.** Scopes are per operation, not per activation: any `activation:read` token reads every activation (SC:openapi.yaml:321). [OBSERVED-SOURCE]
- **Token issuance.** There is no issuer or login flow. The deployer configures tokens as `CHARTER_TOKEN` (all scopes) plus an optional `CHARTER_SCOPED_TOKENS` / `charter.scoped-tokens` (SC:docs/guides/run-in-a-container.md:68-69,97). The issuer-backed login stays open (SC:docs/adr/0087-…:71,350; ADR-0034 decision 5). [OBSERVED-SOURCE]
- **Bind address and Host check.**
  - Locally it binds 127.0.0.1 on a random port (SC:service/deployable/src/main/resources/application.yaml `server.address: 127.0.0.1`, `port: 0`).
  - The container profile binds 0.0.0.0:8080 (application-container.yaml); compose publishes it as `127.0.0.1:8080:8080` (SC:deploy/compose/compose.yaml).
  - A Host header outside localhost, 127.0.0.1 or [::1] is refused, unless it is on `charter.container.allowed-hosts` (run-in-a-container.md:49,70). [OBSERVED-SOURCE]
- **Browsers.** The guard always refuses them and there is no CORS (question 1). A browser client cannot call Charter directly. [OBSERVED-SOURCE] A Composer therefore needs a server-side component that holds a scoped token [INFERENCE].
- **Deployment modes.** Local and hosted (ADR-0034, amended by ADR-0086 "the deployer decides"); one replica per deployment (ADR-0061); distributed as a jar, native image retired (ADR-0090). Titles only for the last three [OBSERVED-SOURCE: file names].

## 3. Client libraries

- **Java and Python.** Both are generated with openapi-generator 7.26.0 and published per contract release: `charter-client-<v>.jar` (also on GitHub Packages Maven) and the wheel `openkitty_charter_client` (from 0.2.0-rc.5). Sources: SC:.github/workflows/contract-release.yml:9-10,137-182; SC:.github/workflows/client-packages.yml; SC:docs/guides/generate-a-client.md:23-53. [OBSERVED-SOURCE]
- **TypeScript.** No TypeScript client exists or is planned. The guide says the steps for "other languages are the same except the generator name" (generate-a-client.md:24-25). [OBSERVED-SOURCE] A `typescript-fetch` client could be generated, but closed DTOs (`additionalProperties:false`) need the caveats that guide notes [INFERENCE].
- **rc.9 asset check failed.** Whether the rc.9 assets were actually published is [UNVERIFIED] (gh access refused). The changelog says `service-v0.1.0-rc.9` has **no release** and the last service release is 0.1.0-rc.8 (SC:contracts/charter/CHANGELOG.md, rc.10 section @pr874). [OBSERVED-SOURCE]

## 4. Agent-facing material

- **MCP: the brief's claim (PR #97) checks out.** ADR-0007 (Accepted 2026-10-18) decision 5 says "MCP is deferred". Any adapter would be a thin entry point that must never implement resolution (SC:docs/adr/0007-…md:81-87). The adapter does not ship until an authorisation decision. R4 (operator, 2026-12-01): "a minimal read-only agent script and real usage come before an MCP adapter" (SC:docs/architecture/service-lifecycle.md:212-215; SC:docs/plans/open-questions.md:41, Q7, owner Operator; SC:docs/plans/first-light.md:52,60). The agent skill and the MCP adapter are "M5 candidates" / "deferrable until usage asks" (SC:docs/plans/charter-delivery-2026-12-01.md:117-141,221,302). [OBSERVED-SOURCE]
- **The M2 read-only script is not in the tree.** I found no such script in SC @pr874 [OBSERVED-SOURCE: ls-tree search; absence, so moderate confidence].
- **Skills and toolguides in SC.** None for administering Charter. The docsite's `llms.txt` (SC:site/src/pages/llms.txt.ts) points at the generic `doc-kitty-mcp` *docs* server, not a Charter MCP (SC:docs/guides/docsite.md:85-86). The nearest agent how-to is SC:docs/guides/consult-a-charter-without-a-mission.md (curl recipes). [OBSERVED-SOURCE]
- **Open Packs @43bfc2c.** No skill or toolguide targets the Charter service. `pack-authoring/procedures/migrate-project-guidance-to-spec-kitty-charter.procedure.yaml:29,39,42` drives the **Core CLI** (`spec-kitty charter new/activate/generate`). `pack-authoring/styleguides/deployable-skill-authoring.styleguide.yaml` gives the rules for writing such a skill. [OBSERVED-SOURCE]
- **Core CLI 4.0.0rc9.** The shipped skills (`spk-start-here`, `spk-charter-governance`, `spk-admin-*` …) sit under /opt/spec-kitty-cli/lib/python3.13/site-packages/charter/offering/skills/. They describe the in-process Python `ActiveCharterService`. `charter/offering/service.py` reads pack directories on disk, with no HTTP. No guidance covers the Charter service. [OBSERVED-SOURCE]
- **Discovery before configuration.** An agent can find nothing until a deployer has started the service and handed over a token; there is no well-known port or discovery file (the port is random by default) [INFERENCE from application.yaml].
- **Errors an agent can rely on.** problem+json, a closed refusal-code enum with `retryable` flags, and `stale_input` as the documented retryable case. 401 comes before 404 on unknown paths, and every write accepts `dryRun`. [OBSERVED-SOURCE]

## 5. Pack Composer, UI, Kitty Studio

- "pack composer" appears only as a Team Kitty / Mission Status Read API consumer, and the hosted product "is not actively supported" (product.md:50; system-context.md:35,46,58; site/.contextive/definitions.yaml:599). [OBSERVED-SOURCE]
- "Kitty Studio" does not appear anywhere [OBSERVED-SOURCE: git grep].
- The Swagger UI was declined; the contract serves itself instead (docs/plans/triage-2026-11-02.md:365) [OBSERVED-SOURCE].

## Not checked

- GitHub release assets and actual availability of the rc.9 artefacts (gh REST refused for this repo).
- The exact actuator health path, and whether the guard exempts it.
- Which operation returns `PackDoctorReport`.
- Pack version-history reads (ADR-0081, ADR-0093) in detail.
- ADRs 0086, 0090, 0091 and 0094 read past their titles.
- The Wayfinder r5 note, which I did not re-read; my findings come from current source only.
- The service implementation, beyond config, versus the contract.
- Running the service.
