---
okf_version: "0.2"
title: "Operation Front Door II: evidence"
description: "Index of the raw evidence of Front Door II: Charter walks at pre-release and on the released rc.10 jar, the proof of concept, an agent trial, four lens reports and verification."
doc_status: draft
updated: 2026-12-24T00:00:00Z
type: Context
kind: Hub
tags: [research, evidence, front-door-ii, charter, pack-composer]
related:
  - research/operation-front-door-ii-2026-12
  - research/operation-front-door-ii-2026-12/debrief
  - research/operation-front-door-ii-2026-12/evidence/lens-a-frontend
  - research/operation-front-door-ii-2026-12/evidence/lens-b-charter-api
  - research/operation-front-door-ii-2026-12/evidence/lens-c-events-composition
  - research/operation-front-door-ii-2026-12/evidence/lens-d-opposed
  - research/operation-front-door-ii-2026-12/evidence/agent-trial
---

# Operation Front Door II: evidence

*Research evidence, 24 December 2026. Paths under `/tmp/claude-0/...` and
`/home/user/...` name the research session's working directories. They were
not kept: the experiments were disposable by commission.*

| Page | Holds |
|---|---|
| This page | The pre-release Charter walk (E-1), the proof of concept (E-2), the method, and the coordinator's verification of the lenses (E-3) |
| This page, E-1b | The same walk against the released rc.10 jar |
| [Lens A, frontend reuse](./lens-a-frontend.md) | `frontend-freddy`: Pack Composer's web UI inventory, build and tests; Atomic Design fit; Ocelle Studio's patterns; effort |
| [Lens B, Charter API coverage](./lens-b-charter-api.md) | `architect-alphonso`: the contract against the human journey at rc.9 and at the rc.10 release head; auth; clients; agent material |
| [Lens C, Events and composition](./lens-c-events-composition.md) | `researcher-robbie`: the Events Mission Status read API and its lane assumptions; composition options |
| [Lens D, the opposed case](./lens-d-opposed.md) | `reviewer-renata`: the case against each direction, and the demand question |
| [An unguided agent against Charter](./agent-trial.md) | A fresh agent given only an endpoint and a read token |

**Revisions.**
- `open-kitty/pack-composer` at `d40a8ba`;
- `open-kitty/spec-kitty-charter` at `main` `f7401b2`, and the head of the rc.10 release pull request #874, `6deb9453`;
- `open-kitty/open-packs` at `43bfc2c`;
- `open-kitty/spec-kitty-events` at `d241dca`;
- `Ocelle-HQ/studio` at `8b6969c`;
- the released `spec-kitty-cli` 4.0.0rc9.

**Evidence tags used throughout.** These are the commission's five classes:
- *observed incumbent capability*;
- *demonstrated API consumption*;
- *experimental feasibility*;
- *architectural proposal*;
- *unresolved dependency*.

## Method

- **Unit of work.** A Spec Kitty RC9 Op, `01MAKJNFYW2AAZ5DFTK6ZFRYXP`
  (`researcher-robbie`), on the topic branch of this pull request.
- **Squad.** Four delegates under `procedure:adversarial-squad-deployment`,
  each told to load its profile with `spec-kitty agent profile show` and
  `spec-kitty charter context` first. Lens D, the opposed lens, reports that
  its `charter context` call was refused because the host project has no
  charter, so it worked from its profile and DIRECTIVE_056 alone. The
  delegates were read-only. They are separate from the coordinating session
  but not independent of it.
- **Verification.** The coordinating session re-read or re-ran the
  consequential claims itself (E-3) before relying on them.
- **Not done.** No independent review was arranged before presentation. No
  other repository was changed, and nothing was published or deployed.

## E-1. A disposable Charter instance, pre-release

**Pre-release.** Charter rc.10 was not released when this first ran: the latest tags
were `contract-charter-v0.2.0-rc.9` and `service-v0.1.0-rc.9`. As the
commission allowed, the service jar was built locally from the head of the
rc.10 release pull request #874 (`6deb9453`) with
`./gradlew :deployable:bootJar -x test`, on Temurin 25.0.5. Tests were
skipped, so the build proves only that it compiles and starts. It answered
`serviceVersion 0.1.0-rc.10`, `contractVersion 0.2.0-rc.10` and
`packsContractVersion 0.1.0-rc.5`.

**Configuration.** The service ran on loopback port 18080, on an empty
configuration root, with `--charter.registration.enabled=true`. It had two
tokens:
- `CHARTER_TOKEN`, which holds every scope;
- one scoped token, `reader`, holding `offering:read activation:read`
  (`CHARTER_SCOPED_TOKENS`, a SHA-256 digest only).

| # | Journey step | Request | Observed |
|---|---|---|---|
| 1 | Connect | `GET /api/v1/info`, `GET /api/v1/` | Versions and the `packSchemaVersions` table; the root links `activations, artifacts, info, kinds, offering, self, service-desc` |
| 2 | Register (refusal) | `PUT /packs/foundation?dryRun=true`: Open Packs `foundation` from `main` `43bfc2c`, as a tar.gz | `202`, then the registration status reads `refused`, `422 validation_failed`, one violation at `pack.yaml#/schema_version`: "'schema_version' has an unsupported value '1.0'". Machine-readable, pointer-addressed, nothing stored |
| 2 | Register | The same pack with only `schema_version` raised to `2.0`, in a scratch copy (**modified content, not Open Packs'**); dry run, then for real | `succeeded`, `registrationState registered`, with `file_not_held` diagnostics for author-aid Markdown |
| 3 | Browse | `GET /offering`, `GET /packs/foundation/artifacts` | One pack, no `dependsOn`, `refusedClosures: []`; 50 artefacts per page, each with `kind`, `id`, `title` and a link |
| 3 | Browse (gap) | `GET /packs/foundation/presets` | `items: []`: this pack declares no presets |
| 5 | Activate | `POST /activations` with `{"schemaVersion":2,"packs":[{"packId":"foundation"}]}` | `201`, a minted ULID, a `revision` |
| 6 | Effective | `GET /activations/{id}/artifacts`, `…/artifacts/directive/DIRECTIVE_001` | Per artefact: `packId`, `state`, `required`, `policy`, `reason` (`not_selected`, `locked`), `enforcement`, and the activation's `revision` and `governanceFingerprint` |
| 4 | Conflicts | `GET …/tensions`, `GET …/skipped` | Empty structured reports, thirteen named `skipped` buckets |
| 5 | Modify | `PUT …/selections/directive/DIRECTIVE_001`, `{}` | Without `If-Match`: `428`, "requires If-Match with its current revision". With the activation's `ETag`: `200`, `applied: [added]`, a new `revision`; the effective read now says `active, selected`. Reusing the old `ETag`: `412`, "not at the revision the request names; read it again" |
| — | Authority | An exclusion, `PUT …/exclusions/directive/DIRECTIVE_001`, with the `reader` token | `403 scope_missing`: "does not hold … activation:compose". *Corrected 24 December 2026:* an earlier version called this "the same write" as the selection above. It was an exclusion, which needs `activation:compose`; a selection needs `activation:modify` (E-1b; the [agent trial](./agent-trial.md)) |
| — | Removal | `DELETE /packs/foundation?dryRun=true` | `428`: a removal requires `If-Match` on the pack revision |
| — | Browser | A read with `Origin: http://127.0.0.1:4300`, or with `Sec-Fetch-Mode: cors` | `403` `{"title":"Forbidden","status":403}` with a valid token |

*Demonstrated API consumption*, at pre-release. It shows that journey steps 1,
2, 3, 5 and 6 work over the contract, and that step 4 is answered by
structured refusals and reports. The conflict case itself was not
exercised: only one pack was registered.

**A discrepancy.** Charter's `compose-packs` guide at `6deb9453` says "The
packs in spec-kitty-open-packs are migrated". At `43bfc2c`, Open Packs' `main`
still declares `schema_version: '1.0'`, which this build refuses. Charter's
`run-the-service` guide says that the move to 2.0 comes with a later Open
Packs release. *Unresolved dependency:* a fresh rc.10 installation has no
foundation content until that release exists.

## E-1b. The same walk against the released rc.10 jar

*Demonstrated API consumption of the released Charter service*, with
pre-release pack content. rc.10 was tagged later on 24 December 2026:
`service-v0.1.0-rc.10` and `contract-charter-v0.2.0-rc.10`, both at
`03579a6`. That commit differs from `6deb9453` only in
`contracts/charter/CHANGELOG.md`.

**Setup.**
- `spec-kitty-charter-service-0.1.0-rc.10.jar` was downloaded from the
  release, with its `SHA256SUMS`, and checked (`OK`, digest
  `753b8546…c429`). Attestation was not checked.
- It ran on a fresh configuration root, with the same two tokens and the same
  archives as E-1.

**The Open Packs content is still pre-release.** No Open Packs release at
pack schema 2.0 exists, so the registered pack is the same modified scratch
copy.

| # | Request | Observed on the released jar |
|---|---|---|
| 1 | `GET /info` | `serviceVersion 0.1.0-rc.10`, `contractVersion 0.2.0-rc.10`, `packsContractVersion 0.1.0-rc.5` |
| 2 | Open Packs `foundation` from `main` `43bfc2c`, dry run | `refused`, `validation_failed`, violation at `pack.yaml#/schema_version`: "'schema_version' has an unsupported value '1.0'" |
| 2 | The 2.0 scratch copy | `succeeded`; the offering lists it as `registered`, `refusedClosures: []` |
| 5 | `POST /activations` | Created |
| 6 | `GET …/artifacts?state=active` | `agent_profile/generic-agent`, `active`, `locked` |
| 5 | Selection without `If-Match`; with the `ETag`; with the stale `ETag` | `428`; `200`; `412` |
| — | Selection with the `reader` token | `403 scope_missing`: "… activation:modify" |
| — | Exclusion with the `reader` token | `403 scope_missing`: "… activation:compose" |
| — | A read with `Origin: http://127.0.0.1:4300`; with `Sec-Fetch-Mode: cors`; with `Sec-Fetch-Site: same-origin` | `403`, `403`, `403` |

The last row shows that Charter refuses even a same-origin `Sec-Fetch-Site`
value.

**Not repeated against the release:** the proof of concept (E-2) and the
agent trial.

## E-2. A disposable proof of concept

*Experimental feasibility.* A static page, and a host of about thirty lines of
Node with no dependencies. Neither was kept. Its shape is recorded here
because the shape is the finding.

- **The host** serves the page and forwards `GET /api/v1/*` to the loopback
  Charter. It adds the `reader` token and sends no browser header. It refuses
  every other method with `405`. It stores nothing and decides nothing.
- **The page** has three layers:
  - presentation functions that turn data into DOM and never fetch;
  - one read adapter that returns `ok`, `problem` or `unavailable` and never
    throws;
  - a composition that renders the offering, the activations and their
    effective artefacts, with `state` and `reason`.

Driven in Chromium through Playwright:

- **Through the host:** the page showed the service and contract versions,
  the `foundation` pack as `registered`, the one activation, and its effective
  artefacts (`agent_profile/generic-agent (active, locked)` among them).
- **A `fetch` from the page straight to Charter** failed ("Failed to fetch").
  Charter sends no CORS headers, and its guard refuses the `Origin` header.
- **A `DELETE` through the host** answered `405`.

**A finding the experiment found by accident.** The first version of the host
used Node's built-in `fetch`. Every request came back `403`. Node's `fetch`
(undici) adds `Sec-Fetch-Mode: cors` on its own, and Charter's guard refuses
that header. A `curl` with the same header reproduced the `403`, and the host
worked once it switched to `node:http`.

*Interpretation:* any JavaScript client, on a server as well as in a browser,
has to avoid the platform `fetch`, or remove that header. A TypeScript client
generated with `typescript-fetch` would meet the same refusal under Node. This
was checked only for Node 22.24.0.

## E-3. Verification

| Claim | Lens | Checked | Result |
|---|---|---|---|
| Charter refuses any request carrying `Origin`, `Sec-Fetch-Site` or `Sec-Fetch-Mode`, with no switch | B, D | `WorktreeGuard.java` and `WorktreeGuardTest.java:166-183,287-293` at `6deb9453`; ADR-0018 D9, line 325 ("The browser checks are always on"); ADR-0087 line 64, *Accepted* 2026-12-12; and E-1, run | Confirmed, observed and run |
| No `GET /packs` list; `/packs` is POST only | B, D | `contracts/charter/paths/packs.yaml` at `6deb9453` | Confirmed |
| The offering does not merge yet | D | `contracts/charter/paths/offering.yaml:12-15` ("Merging is not applied yet (#10, #11)") | Confirmed |
| MCP is deferred; adapter not before a read-only script and real usage | B, D | Charter ADR-0007 decision 5, lines 81-87, *Accepted*; `docs/plans/open-questions.md:41` (Q7, R4, owner Operator) | Confirmed |
| Charter's docs place "the pack composer" as a reader of the Mission Status Read API, in Team Kitty | B | `docs/context/product.md:50` | Confirmed |
| Pack Composer keeps its own `charters` and `charter_items` in PocketBase, and its own conflict rule | A, D | `server/collections/bootstrap.go` (collection names); `server/charter/conflict.go:35-41` | Confirmed |
| Pack Composer's web UI is signal-first; RxJS is marginal | A, D | Files using `signal(`/`computed(`: 48; files importing `rxjs`: 6 (`web-ui/src`) | Confirmed. Lens D counted 10 RxJS files with another pattern; the order of magnitude agrees |
| The Events Mission Status contract closes over Core's nine lanes | C | `contracts/mission-status/schemas/StatusLane.yaml:8-21`, `x-source: src/specify_cli/status/models.py Lane` | Confirmed |
| Events also refuses cross-site browsers, with no allowed-origin setting | C | `HostOriginFilter.java:25-26,72` | Confirmed |
| Pack Composer's web UI builds; 2 of 498 tests fail | A | Not re-run | *Relayed* from lens A |
| Ocelle Studio composes Lit packages with no I/O in elements, and a transport-free port | A, C | Not re-read | *Relayed* from two lenses that agree; Ocelle is an external comparative reference, not intended architecture |
| No TypeScript client exists | B | Not re-checked beyond the `generate-a-client` guide's list | *Relayed* |
| ADR-0007 "Accepted 2026-10-18" | B | ADR-0007's Status: accepted 2026-10-27, proposed 2026-10-18 | **Error in lens B**, kept as returned; corrected here (independent review, finding 11) |
| Events refuses cross-site browsers | C | The debrief first generalised this to "the same posture" as Charter; Events admits a same-origin page on its own port (`HostOriginFilter.java:24-28,72`) | Lens C was right; the debrief and the architecture page were corrected on 24 December 2026 (independent review, finding 1) |
