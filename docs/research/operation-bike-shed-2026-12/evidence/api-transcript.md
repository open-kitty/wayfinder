---
okf_version: "0.2"
title: "Operation Bike Shed: the contributor's Charter API transcript"
description: "The Charter calls the experimental contributor recorded, kept as written. Evidence."
doc_status: draft
updated: 2026-12-15T00:00:00Z
type: Context
kind: Reference
tags: [research, charter, bike-shed]
related:
  - research
  - research/operation-bike-shed-2026-12
---

# Charter API transcript

Base `http://127.0.0.1:18080`, every call with `Authorization: Bearer <token>`. Times are UTC on 2026-12-15.
Calls are in the order made. Repeated calls of one shape are grouped and say so. Excerpts are shortened.

## 1. Finding my way (20:37–20:38)

| # | Request | Status | Excerpt / what it gave |
|---|---|---|---|
| 1 | `GET /api/v1/` | 200 | `_links`: `info`, `offering`, `kinds`, `artifacts` (template), `activations` (POST), `service-desc`. Headers `Charter-Contract-Version: 0.2.0-SNAPSHOT`. |
| 2 | `GET /api/v1/info` | 200 | `serviceVersion 0.1.0-SNAPSHOT`, `worktree 1879f4e922b6401b`. Not used further. |
| 3 | `GET /api/v1/offering` | 200 | Seven built-in packs: `foundation`, `testing`, `refactoring`, `writing`, `architecture`, `planning-analysis` at 3.13.0, `built-in` 5.13.0, depending on each other with `==3.13.0`. This exact-pin fact later decided what I left alone. |
| 4 | `GET /api/v1/offering/kinds` | 200 | The kind taxonomy. Read, not needed. |
| 5 | `GET /api/v1/openapi.yaml` | 200 | 22,288 lines. Used for the activation body, `PUT /packs/{id}` and `dryRun`. |
| 6 | `GET /api/v1/packs/{foundation,testing,refactoring,writing,architecture,planning-analysis,built-in}/artifacts` (+3 `pageCursor` pages for foundation) | 200 | Items are `{kind,id,title}` only. This listing is how I chose guidance: by title. `built-in` holds 0 artifacts. |
| 7 | `GET /api/v1/packs/<each>/presets` | 200 | Empty except `built-in`: `default`, `minimal`. |
| 8 | `GET /api/v1/packs/built-in/presets/default`, `/minimal` | 200 | `default` activates four mission types; `minimal` five directives for software-dev. Neither fits a re-homing edit; set aside. |

## 2. Registering org packs (20:38)

| # | Request | Status | Excerpt |
|---|---|---|---|
| 9 | `POST /api/v1/packs` `{"kind":"filesystem","packId":"pack-authoring","path":"pack-authoring"}` | 202 | `Location: /api/v1/pack-registrations/01M9XPTY9HSBB9N2WQZE883WD8` |
| 10 | `POST /api/v1/packs` `{"kind":"filesystem","packId":"internal","path":"internal"}` (the body the brief gives) | 202 | `Location: …/01M9XPTYB0HW4R61HTKXT6A575` |
| 11 | `GET /api/v1/pack-registrations/01M9XPTY9…` | 200 | `state: succeeded` |
| 12 | `GET /api/v1/pack-registrations/01M9XPTYB…` | 200 | **`state: refused`**, `422 pack_source_refused`, `name_mismatch: The name the pack declares is not the target pack id.` The problem does not say which name the pack declares. |
| 13 | `GET /api/v1/packs/internal/{artifacts,presets,doc}` | 404 ×3 | `pack_not_found`. Useless: issued before I had read #12. |
| 14 | `POST /api/v1/packs` `{"kind":"filesystem","packId":"spec-kitty-internal","path":"internal"}` (name read from disk, see report) | 202 → `succeeded` | |
| 15 | `GET /api/v1/packs/pack-authoring/{artifacts,presets,doc}`, `GET /api/v1/packs/pack-authoring` | 200 | 5 artifacts (2 styleguides, 2 procedures, `doctrine-daphne`); version 1.5.2, level org. |
| 16 | `GET /api/v1/packs/spec-kitty-internal/{artifacts,presets,doc}` | 200 | 51 artifacts about the core team's own process; preset `base` marks 3 directives, 7 procedures, 5 skills, 2 toolguides `mustHave: true`. Its `doc` says it governs "contributors, maintainers, and the core team of the Spec Kitty project itself". I kept it out of the activation. |

## 3. The activation (20:38–20:39)

| # | Request | Status | Excerpt |
|---|---|---|---|
| 17 | `POST /api/v1/activations` body: `schemaVersion 2`; `packs` `foundation`, `writing`, `pack-authoring`; `selected.directive` `DIRECTIVE_018, 024, 029, 030, 033, 035, 037, 044, 048, 049, 053, 056`; `selected.tactic` `avoid-gold-plating, canonical-source-unification, change-apply-smallest-viable-diff, occurrence-classification-workflow, stopping-conditions`; `selected.procedure` `agent-commit-signing, agent-self-declaration, bulk-edit-occurrence-mapping, doctrine-version-change, living-documentation-sync, targeted-staging`; `selected.styleguide` `doctrine-instruction-voice, research-citation-discipline`; `selected.agent_profile` `implementer-ivan` | 201 | `Location: /api/v1/activations/01M9XPVXH7X02QF7B616CX9TM0`, `revision sha256:0ea3b56c…` |
| 18 | `GET …/activations/01M9XPVXH7X02QF7B616CX9TM0/artifacts?state=in_force` | **400** | My guess at the state name was wrong. |
| 19 | `GET …/artifacts?state=active` | 200 | `summary: active 27, inactive 263, excluded 0, required 1, locked 1` |
| 20 | `GET …/tensions` | 200 | `tensions: []`, `findings: []` |
| 21 | `GET …/skipped` | 200 | every list empty |
| 22 | `GET …/artifacts/directive/DIRECTIVE_035`, `…/DIRECTIVE_056` | 200 | `state: active, reason: selected, enforcement: required`, no body; the `artifact` link points back to the pack. So the bodies below were read from the pack routes. |

## 4. Reading guidance (20:39)

All `GET /api/v1/packs/foundation/artifacts/<kind>/<id>`, all 200, unless noted.

| # | Artifact | What I took from it |
|---|---|---|
| 23 | `directive/DIRECTIVE_035` Bulk Edit Occurrence Classification | Classify occurrences by context before a bulk rename; categories may have different rules; `do_not_change` categories stay untouched. Scope is "missions marked `change_mode: bulk_edit`". |
| 24 | `tactic/occurrence-classification-workflow` | The eight standard categories, the four actions, exceptions by path with a reason (`CHANGELOG.md … historical record` is its own example). Last step is a CLI gate. |
| 25 | `procedure/bulk-edit-occurrence-mapping` | Same, as mission steps (`occurrence_map.yaml`, gate, review). |
| 26 | `directive/DIRECTIVE_056` Purpose Before Proxy | Recommendations are not obligations; no compliance artefacts for show; "State what verification establishes and what remains unverified"; "Escalate consequential ambiguity rather than inventing additional obligations". |
| 27 | `directive/DIRECTIVE_018` Doctrine Versioning | A pack change carries a version and a rationale, with a migration note where a consumer must act. |
| 28 | `procedure/doctrine-version-change` | "patch for a fix"; put the rationale in the pack's changelog; validation steps are CLI commands. |
| 29 | `directive/DIRECTIVE_048`, `DIRECTIVE_044`, `DIRECTIVE_037`, `DIRECTIVE_029`, `DIRECTIVE_049`, `DIRECTIVE_033`, `DIRECTIVE_053`, `DIRECTIVE_024` | Read. Used: 044 (no hand-rolled substitute for a canonical tool), 033 (no blanket staging), 024 (locality). See the report for the rest. |
| 30 | `GET /api/v1/packs/writing/artifacts/styleguide/research-citation-discipline` | Read; not decisive. |

## 5. Checking my change against the service (20:43–20:45)

Bodies are `tar.gz` archives of pack directories of my branch, `Content-Type: application/gzip`.

| # | Request | Status | Excerpt |
|---|---|---|---|
| 31 | `PUT /api/v1/packs/spec-kitty-internal?dryRun=true` (my edited `packs/internal`, version 5.0.1) | 202 → **refused** | `422 validation_failed`, 5 × `manifest_stale` at `pack-manifest.yaml#/constituents/{71,73,87,90,104}/content_hash`. The repository's own local checks had all passed. I reverted every edit to `packs/internal`. |
| 32 | `PUT /api/v1/packs/{go,rust,quality-assurance,event-driven}?dryRun=true` | 202 → `succeeded` ×4 | None of these was held by the service then, so this shows the trees register, not that the version rule is met. |
| 33 | `POST /api/v1/packs` `{"kind":"filesystem","packId":"go","path":"go"}` | 202 → `succeeded` | The service now holds `go` 2.0.0 from the source root. |
| 34 | `PUT /api/v1/packs/go?dryRun=true` (branch tree, `pack_version 2.0.1`) | 202 → `succeeded` | |
| 35 | `PUT /api/v1/packs/go?dryRun=true` (same tree, `pack_version` put back to 2.0.0) | 202 → **refused** | `409 pack_version_conflict`: "The pack go is stored at pack_version 2.0.0 with another revision; send a newer pack_version, or the content that is stored." A README-only change needs the bump. |
| 36 | `GET /api/v1/offering` | 200 | `go@2.0.0`, `pack-authoring@1.5.2`, `spec-kitty-internal@5.0.0` beside the built-ins: the dry runs stored nothing. |

## State I leave in the service

- Registered: `pack-authoring`, `spec-kitty-internal`, `go` (all from the source root, unmodified).
- One activation: `01M9XPVXH7X02QF7B616CX9TM0`.
- A registration status answer never says whether it was a dry run (`dryRun` is not a member); I inferred it from #36.
