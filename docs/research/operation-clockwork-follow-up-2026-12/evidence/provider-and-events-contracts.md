---
okf_version: "0.2"
title: "Clockwork follow-up, evidence: the provider's and Events' contract state"
description: "A delegate's reading of Charter, Open Packs and the Events library and services at pinned revisions, and of Core's pins. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, clockwork, charter, events, open-packs, contracts]
related:
  - research/operation-clockwork-follow-up-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Clockwork follow-up research session: a recovery reader (a general-purpose delegate; read-only git, nothing built or run), 22 December 2026. Its text is unchanged
> unless this note says otherwise; the front matter and this note are added. The delegate was
> started by the session's lead with a written brief. It shares the lead's harness, model
> family and brief, not its context or conclusions. It is not independent corroboration,
> and nothing in it is decided.
>
> Changed on publication: a personal name and an informal designation, each inside a quotation of another repository's text, are replaced by the role in Wayfinder's form.
>
> Paths that begin `/tmp/claude-0/s/948274972839/scratchpad/` are the research session's
> scratch space, which no longer exists. What was kept from it is under
> [probes](../probes/README.txt): `trials/wp/` as `probes/journeys-work-packages/`,
> `trials/nw/` as `probes/journeys-without-work-packages/`, `trials/lead/` as
> `probes/lead/`, `trials/composition/` as `probes/composition/`, `phase2/l3-probes/` as
> `probes/events/`, `phase2/census/` as `probes/census/`; transcripts and outputs are in
> an archive there. The `recovery/` digests of existing Wayfinder pages were not kept:
> the pages themselves are the record. Paths that begin `/home/user/` are the session's
> read-only checkouts of the repositories, at the revisions each record names.

# R5 — What the governance provider (Charter), Open Packs and Events actually supply today

Read-only analysis, 2026-12-22 (UTC). Git only; `gh` API not used. Nothing was built or run.

Legend: **[OBS]** = observed in a file at the cited commit. **[DOC]** = documented intent/plan (a repo's own
ADR, plan, guide or changelog says so; not independently verified in code). **[UNVERIFIED]** = could not be checked.

Clones and refs used (all under `/home/user/open-kitty/`):

| Repo | Ref | Commit |
|---|---|---|
| spec-kitty-charter | `main` | `203b78a4` (2026-12-21 20:23 UTC) |
| spec-kitty-charter | tags `service-v0.1.0-rc.7` = `contract-charter-v0.2.0-rc.7` = `contract-packs-v0.1.0-rc.4` | `40c66b7e` (2026-12-21 06:56 UTC); ancestor of main, 62 commits behind |
| spec-kitty-charter | PR #845 head (`origin/pr-845`, = remote branch `kitty/mission-lifecycle-provision-01MAE74A`) | `2caef3fc`; merge-base with main = `203b78a4` (main HEAD); 48 commits ahead |
| spec-kitty-charter | remote branch `wp04/lifecycle-reads` (NOT the PR head; fetched by me as `origin/wp04-lifecycle-reads`) | `4cca5df5` (2026-12-22 15:51 UTC) |
| spec-kitty-charter | remote branch `wip/lifecycle-provision-wp04-contract` (`origin/wip-wp04-contract`) | `42a9bcf7` |
| spec-kitty-charter | S2 Mission branch `kitty/mission-composition-without-levels-01MACFJ0` (`origin/s2-mission`) | `a8240f96` (2026-12-22 14:45 UTC) |
| spec-kitty-events | local `main` | `2cc55e8e` |
| spec-kitty-events | `origin/main` after my fetch | `d241dca7` (4 commits ahead; they touch only `kitty-ops/` Op records — no `src/`, `contracts/`, `service/`, `java/`, `pyproject.toml` change, verified by `git diff --quiet`) |
| spec-kitty-events | tag `v12.0.0` (latest package tag) | `fa612e6e` (2026-12-16/17) |
| spec-kitty-events | PR #331 head (`origin/pr-331`) | `d6d47305` |
| open-packs | `main` | `c29d6da3` |
| open-packs | tag `v0.3.0` (latest) | `6b7b0b1b`; ancestor of main, 14 commits behind |
| spec-kitty (Core) | `main` | `fc3e5231`, package version `4.0.0rc10` (`pyproject.toml:3`) |

Side effects of this analysis: bounded-depth `git fetch` in the three provider clones (new remote-tracking refs and
tags only; no working tree, branch or remote was changed; nothing pushed). The Events clone's local `main` is now
"behind 4" of `origin/main`.

Corrections to the briefing: (1) Events' latest package tag is **v12.0.0**, not v9.1.6 (`git ls-remote --tags`
sorted by version: … v11.5.0, v12.0.0; v9.1.6 only sorts last lexically). (2) PR #845's merge ref
`refs/pull/845/merge` exists (`e1840631`), so it is open; whether it is a *draft* is **[UNVERIFIED]** by git (its own
`tasks.md` T021 says "draft PR").

---

## 0. Answer in brief

1. **Lifecycle contract from a released Charter artefact: not obtainable over the API.** At `service-v0.1.0-rc.7`
   (contract `0.2.0-rc.7`) and on `main`, no operation serves a lifecycle, a guard, a transition, an entry state or a
   terminal state. The mission-type reads answer steps (ids/titles/role/prompt/guidelines/expected artifacts/substeps),
   requirement kinds and skeletons only. Lifecycle and guard *files* exist as pack kinds (packs contract
   `0.1.0-rc.4`: `lifecycle.schema.json`, `guard.schema.json`) and are validated at load, but nothing binds a mission
   type to a lifecycle and nothing reads them back.
2. **PR #845 head (`2caef3fc`): the authoring/validation half only.** It adds the *pack* schema fields
   (`work_package_lifecycle`, `add_guards`, step `transitions`, `work_package_moves`, `completes_when`, enhancement
   `add_lifecycle_guards`, terminal-state `outcome`), the closure and cross-pack checks, and an *unwired* resolver class
   (`ResolvedDefinition`). It changes **no file under `contracts/charter/`** — there is still no HTTP read at the PR
   head. The mission's own status has WP04 (the reads), WP05 part 2 and WP06 not done.
3. **The read exists only on an unmerged work branch**, `wp04/lifecycle-reads` (`4cca5df5`), which has the PR head
   as an ancestor plus merged S2 lanes: nine new OpenAPI schemas, the resolver wired into the pack and activation
   mission-type/step reads, `ETag`/`If-None-Match`/304 on the three effective mission reads (#821). Contract version
   there is still `0.2.0-SNAPSHOT`; it requires pack descriptors `schema_version: "2.0"` (S2), which Open Packs
   v0.3.0 packs (`'1.0'`) do not carry.
4. **Open Packs v0.3.0 == main for `packs/`** (byte-identical). It ships one lifecycle
   (`foundation/lifecycles/work-package.lifecycle.yaml`, 9 states, 27 expanded edges, 5 builtin guards) but **no
   mission type references it**, no step declares transitions/moves/completion, no state declares an outcome.
5. **Events library hard-codes** the 10-lane `Lane` enum, a 30-pair `_ALLOWED_TRANSITIONS` matrix ("read-side
   mirror" of Core's lane machine), `validate_transition` (edges + force/review_ref/reason/evidence rules) and
   reducers that *drop* rows failing those rules. `13.0.0` on main (PR #331, landed by rebase, **untagged**) removed
   one lifecycle ranking from the diary fold and says the rest "is a remnant due for retirement"; the released
   `12.0.0` that Core pins still has the stricter rules.
6. **Pins in Core main (`fc3e5231`)**: `spec-kitty-events>=12.0.0,<13` (lock `12.0.0`);
   `openkitty-charter-client==0.2.0rc7` (optional extra `charter`); `pins/charter-service.source.yaml` →
   `service-v0.1.0-rc.7` @ `40c66b7e`; `pins/read-service.source.yaml` → events `service-v0.1.0-rc.5` @ `c4ae9879`.

---

## A. Charter (`spec-kitty-charter`)

### A1. ADR-0089 and ADR-0050

**ADR-0089 "The mission type references its work-package lifecycle"** —
`docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md` @ `203b78a4` (also present at rc.7).

- **[OBS] Status:** `decision_status: Accepted`, `decision_date: 2026-12-18`; decider the Operator.
  Proposed 2026-12-17 on charter PR #798. Open questions 1, 2, 6 ruled at recommended defaults; 3, 4, 5 stay open;
  7 resolved by operator direction (guards attach to transitions).
- **[OBS] What it supersedes/amends:** supersedes in part ADR-0050 decisions 18 and 21; amends decision 10; qualifies
  1 and 19; replaces ADR-0053 d19; moves ADR-0054 d10; amends ADR-0044 d3; restates ADR-0066's
  `add_lifecycle_guards` target.
- **[OBS] Decisions (numbered in the ADR):**
  1. A mission type *may* reference **one** work-package lifecycle: top-level
     `work_package_lifecycle: {lifecycle: <ref>, add_guards?}`; ref is a bare id or `<pack>::lifecycle:<id>`.
  2. **Absent means no work-package lifecycle; Charter defines no default.** A client's built-in machine is "an interim
     arrangement of that client … not a contract default".
  3. Work Package progression is its own progression beside the Mission-level `steps`; one instance per Work Package,
     from creation to a terminal state; "A step does not hold, start or end them."
  4. A step declares the moves it performs: `work_package_moves: [{transition: {from, to}}]`; single states; covers
     every lifecycle edge from→to whatever its event; carries no guards; "does not make the move legal".
  5. `completes_when: {work_packages_in: [state,…]}`: step may be left only while every WP is in a listed state; holds
     while the Mission has no WP; states need not be terminal.
  6. **Guards attach to transitions.** `work_package_lifecycle.add_guards: [{transition:{from,to}, guard:[{ref,
     config?, blocking?}]}]`, add-only, per mission type. "The definition supplies the guards; operational coordination
     evaluates them when it decides a transition (ADR-0050 decision 2); Events records the outcome and never evaluates
     a guard or adjudicates a transition."
  7. `submachine` replaced outright (no alias, no reader); list of refusals.
  8. The work-package lifecycle governs rework (a further attempt at the same WP), not a Mission-level back-edge.
  9. **No shared lane vocabulary:** "A lifecycle's state ids and event names are the authored definition's own. The
     charter ties them to no events provider's vocabulary and checks them against none."
  10. Lifecycle and guard references may cross packs, resolved through the *referring* artifact's `depends_on` closure.
  11. **The read:** "The charter serves the complete definition a governed executor interprets" on the pack and
      activation mission-type reads — steps with Mission-level transitions/guards/**actions**, moves, `completes_when`;
      resolved lifecycle (states, transitions, guards and **actions**) with `add_guards`; each guard with its
      implementation; on the activation read, step-enhancement additions in force. "Embedding or linking is the
      contract work's choice." "Whether the executor can run a guard is the executor's check … and fails closed there".
  12. No universal liveness rule; favoured direction is that each terminal state **declares its outcome**; field and
      vocabulary waited for a ruling (open question 3).
- **[OBS] "Not decided here":** progression facts and how they reference the definition used, override
  representations (`force` is not declared), continuity, projection contracts.
- **Note on "guards but no actions":** decision 11's text on `main` still lists actions. The "no actions" scope is a
  later Operator ruling (22 Dec, Q1: "Build them, guards but no actions") recorded **only on the PR #845 branch**
  (`kitty-specs/lifecycle-provision-01MAE74A/spec.md` C-002; `plan.md` "Not done here") — **[DOC]**, relayed, not on
  main.
- **[OBS, PR #845 only] "Amendment 2026-12-22: built"** added to ADR-0089 at `2caef3fc`: decisions 1–7 and 10 built;
  "Decision 11, the read, is in progress there"; decision 12/open question 3 answered by the Architect's ruling of
  22 Dec ("Lifecycle definitions may declare optional, author-defined terminal outcome identifiers. No universal
  outcome vocabulary is mandated."), field `outcome` on a terminal state; cites Wayfinder
  `docs/context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md` at `a2c93a2`
  (**[UNVERIFIED]** here — Wayfinder not read for this digest).

**ADR-0050 "Mission types and lifecycles as declared state machines"** —
`docs/adr/0050-mission-types-and-lifecycles-as-declared-state-machines.md` @ `203b78a4`.

- **[OBS] Status:** Accepted 2026-11-02, with amendments 2026-11-02 (ADR-0053; d14 superseded by ADR-0054),
  2026-11-05 (ADR-0064), 2026-11-07 (d6 built), 2026-11-08 (ADR-0066), 2026-11-13 (ADR-0077), **2026-12-17
  (ADR-0089: d18 and d21 superseded, d10 amended)**.
- **[OBS] Relevant decisions:**
  - d1 Charter is "the single source of truth for intent and declarations" (amended: for governed operation).
  - d2 "Running, wiring and enforcing the machine is the client's concern … The charter service does not run a machine
    and does not check that a client follows it."
  - d8–d11 step `transitions: [{to, event?, guard?, on_transition?}]`; absent = next step in list, last to `end`;
    `end` reserved; `on_demand_steps` declare none. (Key renamed `on`→`event`, YAML 1.1 words refused.)
  - d12 guard entry `guard: [{ref, config?, blocking?}]` (as amended by ADR-0054 d2); d13 blocking expected
    input/output artifacts are built-in guards on entering/leaving a step.
  - d15–d16 three action points (`on_enter`, `on_exit`, `on_transition`), "an action only emits"
    (amended: may name a code asset behind trust). **Not built anywhere** (see A2/A3).
  - d17 `lifecycle` kind: `schema_version, id, title, description, initial, states[{id,title,description?,terminal?}],
    transitions[{from(state|list|"*"), to, event?, guard?}]`; refused when no terminal state, a state unreachable
    from `initial`, or one state+event → two targets.
  - d19 storage and reads are separate; a read may aggregate. d20 forcing stays the client's mechanism.
  - d21 (lane names shared with the events provider) — **superseded** by ADR-0089 d9.

### A2. What the service API offers for definitions on `main` and at rc.7

Contract source of record: `contracts/charter/openapi.yaml` (OpenAPI 3.1; `info.version: 0.2.0-SNAPSHOT` on main;
`servers: /api/v1`; bearer `charterToken`). README @ `203b78a4`: "81 operations on 72 paths; latest pre-release
`contract-charter-v0.2.0-rc.7`".

**rc.7 vs main for definition reads: no difference.** `git diff service-v0.1.0-rc.7 main -- contracts/charter
contracts/packs` touches only pack-registration/level/notice files (`OfferingPack`, `PackRegistration`,
`PackContentRemoved`, `Artifact` +6 lines, refusal codes) and `contracts/packs/CHANGELOG.md`. `MissionType.yaml`,
`MissionStep.yaml`, `MissionStepSummary.yaml`, `RequirementKind.yaml`, `lifecycle.schema.json`, `guard.schema.json`,
`mission-type.schema.json` are identical at both. Main = rc.7 + Keystone S0 (ADR-0093, `registrationState`) + S1
(ADR-0094, level no longer decides access).

**Endpoints a lifecycle-executing consumer would touch** (files under `contracts/charter/paths/`, all `GET`,
`application/json`):

| operationId | Path | Notes |
|---|---|---|
| `getServiceInfo` | `/info` | `serviceVersion`, `contractVersion`, `packsContractVersion`, `packSchemaVersions`, `sourceFingerprint` |
| `getApiRoot` | `/` | links `info`, `offering`, `kinds`, `artifacts`, `activations`, `service-desc` |
| `getOpenApiDocument` | `/openapi.yaml` | the bundled contract |
| `getActivation` | `/activations/{activationId}` | `revision`, `config`; `ETag` = activation revision (`headers/ActivationETag.yaml`: `"sha256:<64 hex>"` over the JCS-serialised `ActivationConfig`) |
| `getPackMissionType` | `/packs/{packId}/artifacts/mission_type/{missionTypeId}` | `Artifact` envelope with `missionType`; `ETag` = pack revision (`headers/PackRevisionETag.yaml`), **takes no `If-None-Match`** |
| `getPackMissionStep` | `…/mission_type/{missionTypeId}/steps/{stepId}` | `MissionStep` |
| `getPackMissionSkeleton` | `…/mission_type/{missionTypeId}/skeletons/{skeletonName}` | template file |
| `getEffectiveMissionType` | `/activations/{activationId}/artifacts/mission_type/{missionTypeId}` | layer-merge winner; **"No ETag."** (path file line ~17); carries `Charter-Source-Fingerprint` |
| `getEffectiveMissionStep` | `…/steps/{stepId}` | **"No ETag."**; adds `_links.profile-selection` |
| `getEffectiveMissionSkeleton` | `…/skeletons/{skeletonName}` | **"No ETag."** |
| `getEffectiveActionContext` | `/activations/{id}/mission-types/{missionType}/actions/{action}/context` | governance in force for a step; `ETag` = `EffectiveETag`, honours `If-None-Match` → 304 |
| `getEffectiveStepPrompt` | `…/actions/{action}/prompt` | composed prompt with enhancement fragments; `EffectiveETag` |
| `selectAgentProfileForStep` | `…/actions/{action}/profile-selection` | `EffectiveETag` |

**JSON shapes on main/rc.7** (`contracts/charter/schemas/`, all closed `additionalProperties: false`):

- `MissionType.yaml` — required `id, schemaVersion, title, description, requiresSubstantiveSpec,
  expectedOutputArtifacts, requirementKinds, steps, skeletons`; optional `content`, `pathConventions`. `steps` is a
  list of `MissionStepSummary` = `{id, title, onDemand, _links}` (steps in stored order, then on-demand steps).
  **No `workPackageLifecycle`, no `guards`, no `transitions`.**
- `MissionStep.yaml` — required `id, title, onDemand, expectedInputArtifacts, expectedOutputArtifacts, substeps,
  _links`; optional `description, role, modelTier, prompt, guidelines`. **No transitions/moves/completion.**
- `RequirementKind.yaml` — `{prefix ^[A-Z]{1,8}$, term, coverage: gated|reported|untracked}` (ADR-0092; in rc.7).
  "empty when it declares none, which means its Missions have no requirement IDs, never a default set."
- Order semantics available to a consumer today: only the **list order of `steps`** (ADR-0044 d4 / ADR-0050 d9
  default) — an implicit linear machine; the read does not state transitions.

**Activation** (`contracts/offering/schemas/ActivationConfig.schema.json`; corpus example
`contracts/offering/corpus/ActivationConfig/valid/02-every-member.json`): `{schemaVersion: 2, packs:[{packId,
version?}], selected:{<kind>:[ids]}, deactivated:{<kind>:[ids]}, environment:{facts:[{facet, values}]}}`; kinds include
`mission_type` and `step_enhancement`. Absent selection key = none (ADR-0050 amendment 2026-11-07).
`PUT /activations/{id}` with `If-None-Match: *` creates; `PUT …/presets/{presetId}` with `If-Match` applies a preset.

**Revision identity / ETag (#821).**
- **[OBS] main/rc.7:** three identities exist — activation revision (`ActivationETag`), pack revision
  (`PackRevisionETag`), and `EffectiveETag` ("opaque digest that changes when the activation's revision or a pack of its
  closure changes … and, for the effective reads, with the query"; recipe "today v4"). `EffectiveETag`'s list of
  covered reads does **not** include the three effective mission reads; their path files say "No ETag."
  `Charter-Source-Fingerprint` is sent on verified reads' 200s. `#821` is not mentioned anywhere under `docs/` or
  `contracts/` on main.
- **[DOC] PR #845 plan** (`plan.md` § "Revision identity on the effective mission reads (#821, added 22 Dec)"):
  Operator on #821, relayed: "(b) Add the ETag in this RC" — joins WP04. **[OBS]** built only on
  `wp04/lifecycle-reads` (see A3).

**Lifecycle/guard as kinds on main/rc.7.** `contracts/charter/schemas/TaxonomyKind.yaml` lists `guard` and `lifecycle`
"beside" the node kinds; `KindRow.yaml`: they "are in force with their pack", may be neither graph node nor edge
target; `ArtifactKindToken.yaml` (served kinds) is `tactic, directive, styleguide, paradigm, toolguide, procedure,
asset, skill, glossary, agent_profile, mission_type, routing_catalog` — **guard and lifecycle are not served**; a
`{kind}` slug that names no served kind is `404 kind_not_found`. ADR-0089 Context L-6 says the same: "The service
serves no read of a lifecycle, a guard or a mission type with its lifecycle".

**Pack schemas on main/rc.7** (`contracts/packs/schemas/`, JSON Schema 2020-12, packs contract `0.1.0-rc.4`):

- `lifecycle.schema.json` — required `schema_version("1.0"), id, title, initial, states[≥1], transitions[≥1]`;
  `State {id, title, description?, terminal?}`; `Transition {from: StateId | "*" | [StateId…], to, event?, guard?:
  [GuardEntry]}`; `GuardEntry {ref, config?, blocking?}`; `StateId ^[a-z][a-z0-9]*([_-][a-z0-9]+)*$`. One `initial`
  (single entry state). **No action points, no `outcome`.** Description still says "A mission step runs it as a
  submachine".
- `guard.schema.json` — required `schema_version, id, title, interface("guard/1"), implemented_by`; optional
  `description, config_schema, limits{timeout_seconds, network}, on_indeterminate(block|pass)`. `implemented_by` is
  `asset:<id>` | `<pack>::asset:<id>` | `builtin:<id>` with a **closed builtin list**:
  `transition-context-complete | dependency-ready | implementation-ready | review-approved | review-ref |
  spec-kitty-pre-review`. Interface: "one JSON object on stdin; exit 0 pass, 1 fail, 2 could not evaluate".
- `mission-type.schema.json` — no `transitions`, `submachine`, `work_package_lifecycle`, `add_guards` (ADR-0089
  Context: "Nothing of the step-held shape is built").

**Composition levels: S1 vs S2.** Defined in
`docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md` §15 "Sequence" (Operation Keystone
follow-up S0–S4):

- **S0** = Mission C `pack-modified-since-registered` (ADR-0093) + records pass. On main.
- **S1** = "retire #818's ReadOnlyLevel together with ADR-0065 D3" — **[OBS] done on main** ("Done 2026-12-21, Mission
  `built-in-pack-registers-ordinarily-01MACS5A`", ADR-0094 Accepted). The level no longer decides access; but ADR-0094
  itself says "until S2 a replace keeps its level (DC4) and composition refuses `pack_level_violation`", i.e. **levels
  still order composition on main** (project over org over built-in layer merge). **S1 is NOT in rc.7** (ADR-0094
  absent at `40c66b7e`); rc.7 refuses registering a `pack_level: built-in` pack (`409 registration_conflict`, per
  `docs/guides/run-the-service.md`).
- **S2** = "A + B + a1 + a5, one breaking change (the descriptor breaks once)": remove level ordering, retire
  `LEVEL_VIOLATION`, compose by `depends_on`, explicit `overrides` with authored-against version, descriptor
  `schema_version: "2.0"`, `PackLevel` leaves the contract (ADR-0095). **[OBS] not on main** (no ADR-0095, no
  `2026-12-22-composition-without-levels.md` fragment on main). In progress on branch
  `kitty/mission-composition-without-levels-01MACFJ0` (`a8240f96`, WP04 review-cycle-2 approved at 14:44 UTC 22 Dec)
  with lane branches `-lane-a..d`. No S2 PR merge ref was visible (`refs/pull/*/merge` lists only 506 and 845) —
  whether an S2 PR exists is **[UNVERIFIED]**.
- **S3** = upstream-revision notice (after S2). **S4** = "Open Packs aligns" after S2 is released.
- **[DOC]** PR #845 spec: Operator Q3 "Same RC as S1+S2 if ready"; C-006 "rebase onto S2 before" the read work.

### A3. PR #845 "lifecycle provision" (`origin/pr-845` = `2caef3fc`)

Mission dir `kitty-specs/lifecycle-provision-01MAE74A/` (mission id `01MAE74APAM54KS8XSX613MTKP`,
`mission_base_sha 203b78a4`, target `main`). `git diff main...origin/pr-845 --stat`: 99 files, +7523/−171.

**What the diff contains [OBS]:**

- `contracts/packs/schemas/mission-type.schema.json` (+337), `lifecycle.schema.json` (+12),
  `step-enhancement.schema.json` (+112), `contracts/packs/CHANGELOG.md` (+20, `### Added` under the unreleased
  `0.1.0-SNAPSHOT`).
- Domain (`service/missions/…/domain/`): `LifecycleReference`, `StateEdge`, `AddedGuards`, `WorkPackageLifecycle`,
  `StepTransition`, `StepProgression`; `MissionType`/`MissionStep`/`LifecycleState` extended.
- Packs: `LifecycleBindingRule`, `LifecycleCompose`, `LifecycleFacts`, `ReferenceClosure` (+131),
  storage `MissionTypeYaml`/`LifecycleYaml`/`StepEnhancementYaml` etc., tests and example-pack fixtures.
- `service/missions-edge/…/application/ResolvedDefinition.java` (+377) and `GuardDefinition.java` — the resolver for
  decision 11. **Not wired**: at `2caef3fc` no other file under any `service/*/src/main` references
  `ResolvedDefinition` (git grep).
- **No change under `contracts/charter/`** (OpenAPI, paths, schemas, examples, scenarios, `changes/`). No change to
  any controller.
- Docs: ADR-0089/0050/0066 amendments, `docs/architecture/descriptor-schemas.md`, two diagrams,
  `docs/changelog/…-references-its-work-package-lifecycle-built.md`.

**Authoring contract added (pack YAML, `2caef3fc`):**

```yaml
# mission-type.schema.json — top level
work_package_lifecycle:                 # optional; absent = no WP lifecycle, no default
  lifecycle: work-package               # ^([a-z0-9-]+::lifecycle:)?<kebab id>$  (bare = same pack)
  add_guards:                           # optional, add-only, minItems 1
  - transition: {from: <StateId>, to: <StateId>}     # StateEdge: single states, never "*"
    guard: [{ref: <id | pack::guard:id>, config?: {...}, blocking?: bool}]
# on a step of `steps`
transitions:                            # optional; minItems 1; absent = next step, last -> end
- {to: <step id | end>, event?: <^[a-z][a-z0-9_-]*$>, guard?: [GuardEntry]}   # "It carries no action."
work_package_moves:                     # optional; needs work_package_lifecycle
- transition: {from, to}
completes_when: {work_packages_in: [<StateId>, …]}   # optional; minItems 1, unique
# on_demand_steps use a separate OnDemandStep def: Step minus `transitions` (may declare moves / completes_when)
# step id may not be "end"
# step-enhancement.schema.json
add_lifecycle_guards: [{transition: {from, to}, guard: [GuardEntry]}]
# lifecycle.schema.json — State gains
outcome: <^[a-z][a-z0-9]*([_-][a-z0-9]+)*$, ≤64>     # only on a terminal state (rule in LifecycleYaml + domain)
```

Lifecycle graph elements, mapped to the briefing's vocabulary:

| Element | Where | Shape |
|---|---|---|
| states | `lifecycle.states[]` | `{id, title, description?, terminal?, outcome?}` |
| entry state | `lifecycle.initial` | exactly one state id (no multi-entry) |
| terminal states | `states[].terminal: true` | ≥1 required; "no transition leaves it" |
| transitions | `lifecycle.transitions[]` | `{from: state \| [states] \| "*", to, event?, guard?}`; `"*"` = every non-terminal state other than the target; absent event counts as `next` |
| guard references | `transitions[].guard[]`, `work_package_lifecycle.add_guards[].guard[]`, step `transitions[].guard[]`, enhancement `add_lifecycle_guards[].guard[]` | `{ref, config?, blocking?}`; `blocking` absent = true |
| outcome identifiers | `states[].outcome` | optional, author-defined, terminal states only; "no universal vocabulary applies, and it establishes no fulfilment" |
| actions / emits | — | **none** (spec C-002) |

**Example in Charter's own fixture pack** (`service/packs/src/testFixtures/resources/example-packs/built-in/`,
`2caef3fc`): `software-dev` references `work-package`, adds guards on `for_review→done` and `in_progress→blocked`,
declares step transitions incl. a back-edge `{to: plan, event: replan}`, moves on implement/review, and
`completes_when: {work_packages_in: [done, canceled]}`; the lifecycle declares `outcome: complete` (done) and
`outcome: abandoned` (canceled).

**How a consumer reads it — at the PR head: it cannot over HTTP.** The planned read is in
`kitty-specs/lifecycle-provision-01MAE74A/data-model.md` ("Draft … written before the rebase onto Keystone S2") and
`plan.md` item 5 — **[DOC]**. It is **[OBS] implemented on `wp04/lifecycle-reads` (`4cca5df5`)**, which contains the
PR head as an ancestor (260 commits visible; includes "merge: S2 lanes (WP01, WP02, WP04) as the base for the reads"
`8a7da5a8` and "merge: S2 lane-c (WP03)" `a2cf2c13`):

- Fragment `contracts/charter/changes/2026-12-22-the-mission-type-reads-carry-the-resolved-definition.md`
  (`### Breaking`).
- Same endpoints and media type (`application/json`) as A2; **embedded, not linked**.
- `MissionType` gains optional `workPackageLifecycle` and **required** `guards` (`[]` when none) →
  "a client generated from the previous contract fails to read it".
- New schemas (`contracts/charter/schemas/` @ `4cca5df5`):
  - `MissionWorkPackageLifecycle` — required `ref, pack, id, title, initial, states, transitions`; optional
    `description`.
  - `MissionLifecycleState` — required `id, title, terminal`; optional `description`, `outcome`.
  - `MissionLifecycleTransition` — required `from, to, event, guards`; **expanded** to single `from` states
    (`"*"` and lists expanded, authored order); `event` = authored or `next`.
  - `MissionGuardEntry` — required `guard, pack, blocking, source`; optional `config`. "Every entry of a transition
    applies, and any failing blocking entry blocks it; the order of the entries carries no meaning. Charter evaluates
    no guard".
  - `MissionGuardSource` — `{kind: lifecycle | missionType | stepEnhancement, pack, id}`.
  - `MissionGuard` (in `MissionType.guards`) — required `id, pack, title, interface, implementedBy, _links`;
    optional `description, configSchema, limits{timeoutSeconds, network}, onIndeterminate`. `implementedBy` is a
    **string** `builtin:<id>` or `asset:<id>` (the draft data model had an object; the branch chose the string).
  - `MissionStepTransition` — required `to, event, guards, implicit`; a step that authors none gets exactly one
    `{to: <next|end>, event: next, guards: [], implicit: true}`; absent on on-demand steps.
  - `MissionWorkPackageMove` `{from, to}`; `MissionCompletesWhen` `{workPackagesIn: [string]}`.
  - `MissionStepSummary` and `MissionStep` each gain `transitions`, `workPackageMoves?`, `completesWhen?`.
- ETag: `getEffectiveMissionType`/`…Step`/`…Skeleton` gain `ETag: EffectiveETag` + `If-None-Match` → `304`
  ("Every refusal comes before the ETag is compared"). Pack-scoped mission reads still "take no If-None-Match"
  (commit `4cca5df5`).
- Activation read adds step-enhancement `add_lifecycle_guards` in force (`source.kind: stepEnhancement`); pack read
  does not. A reference that no longer resolves at read time → `500 pack_unreadable`, "no partial definition is
  served".
- Resolver wired there: `ResolvedDefinition` referenced from `MissionTypeView`, `StepView`, `MissionBodies`,
  `PacksMissionTypes`, `ActivationsMissionTypes`, `EnhancementInForce`, `MissionTypeHolding` (missions-edge main).
- Commit subjects are `wip(reads)…`, `wip(contract)…`; `openapi.yaml` `info.version` still `0.2.0-SNAPSHOT`.
  Whether `verifyAll` passes there is **[UNVERIFIED]** (nothing was built).
- Descriptor schema on that branch: `pack-descriptor.schema.json` `schema_version` `const: "2.0"` — "A descriptor of
  another version, or none, is refused" (S2, ADR-0095).

**Implemented vs TODO per the mission's own records (`2caef3fc`):**

| WP | Scope | State at PR head |
|---|---|---|
| WP01 shape | schemas, domain, storage, example pack, round trip | **done** — subtasks T001–T006 `done`; lane shows `in_progress` in `status.json` (bookkeeping lag; note "WP01–03 implemented together in lane-a; merged at a36a95d71") |
| WP02 closure | same-pack consistency, refusal fixtures | **done** — T007–T008 `done` (lane `planned`) |
| WP03 across packs | `<pack>::lifecycle:`/`::guard:` through `depends_on`; compose-time checks | **done** — T009–T012 `done` (lane `planned`) |
| WP04 the reads | rebase onto S2 (T013), contract components + reads (T014), resolution service (T015), tests/examples/changelog (T016); + #821 ETag | **not done at PR head**; resolver class only (`ea19919`). Work in flight on `wp04/lifecycle-reads` |
| WP05 qualification | contract scenarios; three definitions through the running jar + generated client | **part 1 only**: `qualification/README.md` — three Crossroads definitions (`software-delivery`, `architectural-research`, `retirement`) validate and compose through the branch's **pack-doctor** (0 violations), three planted twins refused. "Part 2 (registration, activation and the reads through the running service and the generated client) follows WP04." |
| WP06 closeout | docs, ADR "built" notes, pre-PR review, `verifyAll` | **partly** (docs + ADR amendments committed); review/verifyAll **[UNVERIFIED]** |

Explicitly **not** in the mission (`plan.md` "Not done here", `spec.md` Out of Scope, `qualification/README.md`
"Left out"): action points/emits (G10), `when` conditions over unit states on Mission-level transitions (G3),
decomposition (G11), performer constraints (G12), undertaking outcomes/completion (G7, G8), step-enhancement
`add_guards` on Mission-level transitions, Open Packs authoring (open-packs#470), Core's receiving side.

**Pack content it needs.** None of Open Packs' current content uses the new fields. **[DOC]**
`kitty-specs/lifecycle-provision-01MAE74A/open-packs-470-draft.md`: proposes each foundation type that divides work
into WPs reference `work-package`; notes "The shipped `work-package` lifecycle: X-A found it omits five guarded edges
Core checks"; sequencing "after the Charter release that carries this (the S1+S2 RC if ready, else the next one) and
after S4 (#459), which moves descriptors to schema 2.0." The qualification packs (`xbase`, `xdefs`) are generated by
`qualification/build_packs.py` from Wayfinder's Crossroads probes (Wayfinder PR #136) and are **not committed** in the
Charter branch (only the script and `pack-doctor-full-report.json` are).

### A4. Runtime, distribution, and how Core reaches Charter (documented; not run)

- **[OBS] Language/runtime:** "Hexagonal Java 25 / Spring Boot 4 service" (README); Gradle build
  (`./gradlew verifyAll`; "needs Java 25 and the full Git history"); toolchains not auto-downloaded
  (`gradle.properties`). Service version on main `0.1.0-SNAPSHOT`.
- **[OBS] Distribution:** ADR-0090 (Accepted 2026-12-18) "The service is distributed as a jar; GraalVM native-image is
  retired". From `service-v0.1.0-rc.6` on: jar only, "needs Java 25 or later (qualified on Temurin 25)"; "no native
  executable and no published container image" (`docs/guides/run-the-service.md`). Each `service-v<version>` GitHub
  Release attaches `spec-kitty-charter-service-<version>.jar`, `SHA256SUMS`, per-asset `.sha256`, and a
  `pack-doctor-<version>.jar`. rc.7 jar SHA-256 `c0bb0870…0f1a` (same digest in Core's pin and Open Packs' lock).
- **[OBS] Start (guide):**
  `CHARTER_TOKEN="$(cat token)" java -jar spec-kitty-charter-service-0.1.0-rc.7.jar --configRootLocation="$PWD/charter" --server.port=18080`.
  Binds `127.0.0.1` only; without `--server.port` takes a free port. Token ≥32 chars, env `CHARTER_TOKEN`
  (`charter.token`). Config root default `~/.spec-kitty/charter` (`charter.config-root` / `CHARTER_CONFIGROOT`);
  packs at `<root>/packs/<pack-id>/pack.yaml`, listed on every read. "The service jar holds no packs."
  Host needs git ≥ 2.43.0 only for git-source registration; registration is off by default
  (`charter.registration.enabled`).
- **[OBS] Qualification stated by Charter:** Linux x64 walk-through of rc.7 with **Open Packs v0.2.1** placed in the
  config root (guide table). "No Open Packs release is written for packs contract `0.1.0-rc.4`" in that guide — but
  Open Packs v0.3.0's changelog and `charter.lock.yaml` say it *is* proven against rc.7 / packs `0.1.0-rc.4`
  (the Charter guide predates or was not updated for v0.3.0 — discrepancy noted, not resolved).
- **[OBS] Clients:** `contract-charter-v*` releases carry `charter-client-<version>.jar` (Java 21) and
  `openkitty_charter_client-<version>-py3-none-any.whl` (distribution `openkitty-charter-client`, not on PyPI)
  (`docs/guides/generate-a-client.md`).
- **[OBS] How Core reaches it** (Core `docs/guides/how-to/governance/connect-to-a-charter-service.md` @ `fc3e5231`):
  env `SPEC_KITTY_CHARTER_URL` (base URL **without** `/api/v1`, example `http://127.0.0.1:8080`) and
  `SPEC_KITTY_CHARTER_TOKEN_FILE`; project file `.kittify/charter/charter-service.json`
  `{activation_id, revision, on_unavailable: refuse|report}`. Core never launches or fetches the Charter service
  ("a governed project runs its own Charter service", `pins/README.md`). Core "reads only that exact contract
  version: a service on any other contract version is refused with `CHARTER_CONTRACT_MISMATCH`" (so a
  `0.2.0-SNAPSHOT` build from #845 or `wp04/lifecycle-reads` would be refused by Core main's client pin).
  Journey "qualified with Charter `service-v0.1.0-rc.7` … with packs from Open Packs v0.3.0 … on linux-x64 with
  Java 25".
- **Stale statement [OBS]:** Charter README @ `203b78a4` says "Core's CLI still runs its own Python charter … and
  does not call this service yet". Core main documents an optional connection (above). The two disagree; Core's guide
  is the newer record.

---

## B. Open Packs (`open-packs`)

### B5. Mission Type definitions, lifecycle content, versions

- **[OBS] v0.3.0 vs main:** `git diff --quiet v0.3.0 main -- packs` → identical. The 14 commits since the tag change
  release tooling (`scripts/release/publish_packages.py`, OCI publish to ghcr.io), docs site, agent/tool config and
  mission records only.
- **[OBS] Mission type files** (format: `*.mission-type.yaml`, `schema_version: '1.0'`, under
  `packs/<pack>/missions/<type>/`, with `steps/<step>.prompt.md`, `.guidelines.md`, `templates/`):

  | Mission type | File | steps | on-demand | requirement kinds |
  |---|---|---|---|---|
  | `software-dev` | `packs/foundation/missions/software-dev/software-dev.mission-type.yaml` | discovery, specify, plan, tasks, analyze, implement, review, accept | charter, tasks-finalize, tasks-outline, tasks-packages, retrospect | FR gated, NFR untracked, C untracked, SC reported |
  | `research` | `packs/foundation/missions/research/research.mission-type.yaml` | scoping, methodology, gathering, synthesis, output, accept | retrospect | DR, AR, QR gated |
  | `plan` | `packs/foundation/missions/plan/plan.mission-type.yaml` | specify, research, plan, review | — | none declared |
  | `documentation` | `packs/writing/missions/documentation/documentation.mission-type.yaml` | discover, audit, design, generate, validate, publish, accept | retrospect | FR, SC untracked |
  | `qa` | `packs/qa/missions/qa/qa.mission-type.yaml` | discovery, specify, plan, tasks, implement, review, accept | — | FR gated |
  | `cave-dev` | `packs/cave-kitty/missions/cave-dev/cave-dev.mission-type.yaml` | discovery, specify, plan, tasks, analyze, implement, review, accept | — | FR gated, NFR, C untracked, SC reported |

- **[OBS] What a step carries:** `id, title, description?, role?, prompt_path, guidelines_path,
  expected_input_artifacts[{artifact_key, path_pattern, blocking}], expected_output_artifacts, substeps[{id,
  description, command? | delegates_to{kind, candidates}, guidance?}]`. Example: `software-dev` `implement` ends with
  substep `status-transition` whose `command` is the literal Core CLI call
  `spec-kitty agent tasks move-task {wp_id} --to for_review --mission {mission_slug}` — the lane name is embedded in
  prose/commands, not in a declared move.
- **[OBS] No lifecycle binding anywhere:** grep for `work_package_lifecycle|submachine|work_package_moves|
  completes_when` and top-level `transitions:` in `packs/` hits only the lifecycle file itself (and one unrelated
  tactic). No mission type has step `transitions`; order is list order only. No branch carrying lifecycle authoring
  was found among remote branch names (**[UNVERIFIED]** beyond names; no open-PR merge refs exist on the remote).
- **[OBS] Lifecycle shipped:** `packs/foundation/lifecycles/work-package.lifecycle.yaml` (`schema_version: '1.0'`,
  `id: work-package`, `initial: planned`):
  - states: `planned, claimed, in_progress, for_review, in_review, approved, blocked, done(terminal),
    canceled(terminal)` — 9 states, **no `genesis`**, no `outcome`.
  - transitions (events): `claim` planned→claimed [dependency-ready]; `start` claimed→in_progress [dependency-ready],
    blocked→in_progress; (no event) in_progress→for_review [implementation-ready, spec-kitty-pre-review];
    `start_review` for_review→in_review; `approve` {in_progress,in_review}→approved [review-approved]; `complete`
    {in_review,approved}→done [review-approved]; `changes_requested` {in_review,approved}→in_progress [review-ref];
    `reset` in_progress→planned, in_review→planned, approved→planned [review-ref]; `block` six states→blocked;
    `cancel` seven states→canceled.
  - Expanded: 27 (from,to) pairs. **My comparison:** this set equals Events' `_ALLOWED_TRANSITIONS` minus its three
    non-authorable pairs `(None,planned)`, `(genesis,planned)`, `(genesis,canceled)` (see C6).
  - Its own description: it "does not declare" the actor/workspace/reason checks (`transition-context-complete`),
    and "the moves out of in_review other than approve and complete name no review-result check".
- **[OBS] Guards:** `packs/foundation/guards/{dependency-ready, implementation-ready, review-approved, review-ref,
  spec-kitty-pre-review}.guard.yaml`, each `interface: guard/1`, `implemented_by: builtin:<same id>` (i.e. the
  client's own code; no asset-backed guard in foundation).
- **[OBS] Step enhancements:** `packs/spdd/missions/software-dev/enhancements/spdd-{specify,plan,tasks,implement,
  review}.step-enhancement.yaml` (prompt fragments; no guards).
- **[OBS] Version scheme:** repository releases `vX.Y.Z` (SemVer, Keep a Changelog); each pack has its own
  `pack_id` (ULID) and `pack_version` in `pack.yaml` (e.g. `foundation` 3.14.0, `built-in` 5.14.0 with
  `depends_on` six member packs at `==3.14.0`), `pack_level: built-in`, descriptor `schema_version: '1.0'`;
  `pack-manifest.yaml` per pack (derived); per-pack `<pack>.source.yaml`. A release publishes
  `<pack>-vX.Y.Z.tar.gz` + `.sha256` and `registration-index-vX.Y.Z.json`; from v0.3.0 also OCI artifacts on ghcr.io
  (`ghcr.io/open-kitty/open-packs/<pack>:X.Y.Z`).
- **[OBS] Charter pin:** `charter.lock.yaml` → `commit: 40c66b7e…`, `release_tag: service-v0.1.0-rc.7`, service jar
  and pack-doctor digests. Changelog `[0.3.0] - 2026-12-21`: "proven against charter service `0.1.0-rc.7` and packs
  contract `0.1.0-rc.4`"; "The mission types declare their requirement kinds (charter ADR-0092). Core reads the
  declaration once it adopts it; until then, Core keeps its own kinds."
- **Consequence [OBS+inference]:** Open Packs v0.3.0 is valid input for Charter rc.7 and main. It is **not** valid for
  an S2-based build (descriptor `"2.0"` required) until S4.

---

## C. Events (`spec-kitty-events`)

### C6. Library contract for WP status/lane events and mission lifecycle events

All paths under `src/spec_kitty_events/` at `2cc55e8e` (= `d241dca7` for these files). Package version on main
`13.0.0` (`pyproject.toml:3`, `__init__.py:74`); envelope `schema_version` `3.0.0`.

**Lane vocabulary — closed, hard-coded.**

- `status.py:248` `class Lane(str, Enum)`: `genesis, planned, claimed, in_progress, for_review, in_review, approved,
  done, blocked, canceled` (10). `TERMINAL_LANES = {DONE, CANCELED}` (`:348`); `NON_DISPLAY_LANES = {GENESIS}`;
  `LANE_ALIASES = {"doing": IN_PROGRESS}`; `SyncLaneV1/V2` projections.
- `diary.py:157` a second `Lane` enum with an extra read sentinel `uninitialized` (11); `StatusEvent.from_dict`
  coerces with `Lane(value)` (`diary.py:~607`) → an unknown lane string cannot be decoded.
- JSON Schemas: `schemas/lane.schema.json` (enum of the 10), `schemas/status_transition_payload.schema.json`;
  producer contract `producer_contract/data/lane.transitioned.v1.schema.json` (`to_lane` enum of the same 10,
  `additionalProperties: false`).
- `contracts/lane-vocabulary.md` ("durable"): "There is exactly one canonical **wire/event** lane vocabulary. This
  contract package owns that vocabulary." "Adding or removing a canonical lane is a breaking contract change and
  requires a major package-version bump." Unknown lane → `ValidationError(code="UNKNOWN_LANE")`
  (`validation_errors.py:70`, `strict.py:736`). Gate: `tests/test_lane_vocabulary.py`
  (`EXPECTED_CANONICAL_LANES`).
  **This directly contradicts Charter ADR-0089 d9 / Event Horizon D-4 ("Neither Charter, Core nor Events owns a
  mandatory universal lane vocabulary").** The contract document has not been amended for that direction.

**Transition matrix and validator — the library does decide legality.**

- `status.py:617`:

  ```python
  # Unforced edge graph. Mirrors core's lane machine: ``allowed_targets()`` per
  # state in ``src/specify_cli/status/wp_state.py`` of spec-kitty at pin
  # 512567eee71e31bb39f580c4f7acf8b865e9d1b2, plus the package-only initial edge
  # ``(None, planned)`` (core has no ``None`` lane). Core's write service is the
  # write authority; this table is a read-side mirror, so edges are listed
  # explicitly per state (blocked/canceled included) rather than derived.
  _ALLOWED_TRANSITIONS: FrozenSet[Tuple[Optional[Lane], Lane]] = frozenset({ ... })   # 30 pairs
  ```

- `status.py:704` `validate_transition(payload) -> TransitionValidationResult` (never raises): terminal-lane exit
  needs `force`; review-rejection family member not on a core edge (`for_review -> planned`) needs `force`; unforced
  pair must be in `_ALLOWED_TRANSITIONS` (`"Transition {from} -> {to} is not allowed"`); `review_ref` required for
  `_REVIEW_REF_GATED_REWINDS` and unforced review-lane→planned; `in_progress -> planned` requires `reason`.
- `StatusTransitionPayload` (`status.py:480`, `extra="forbid"`, frozen) model validator: `force=True requires a
  non-empty reason`; `to_lane in {'approved','done'} requires evidence`.
- Reducer `reduce_status_events` (`status.py:857`): filter→sort→dedup→reduce; **a row whose `from_lane` does not
  match the state, or that fails `validate_transition`, is recorded as a `TransitionAnomaly` and not applied**
  (forced rows bypass the from_lane mismatch).
- Diary reducer `diary.reduce` / `reduce_parsed` (`diary.py:2215`, `:2098`) — the
  `status.events.jsonl -> kanban state` fold Core uses (`from spec_kitty_events.status import reduce as
  reduce_shared_state`, `from spec_kitty_events.diary import State, reduce_parsed`). On main (13.0.0) arbitration is
  `_arbitrate_event` (`diary.py:1506`):

  ```python
  if (
      current_setter is not None
      and not new_event.force
      and str(new_event.from_lane) != current_lane
      and not _continuity_exempt(new_event, current_setter)
  ):
      ...
      return _Arbitration.LOST_ON_CONTINUITY
  # Default: apply the event (later in sort order wins)
  return _Arbitration.APPLY
  ```

  i.e. **record continuity only** ("Record-level continuity, independent of the lane vocabulary"), with two
  exceptions (`force=True` never dropped; `migration:` reconstruction seeds). Module docstring: "This is an interim
  arrangement, not a ruling that Events holds the authority over Mission transitions: Events records, and keeps the
  record consistent."
- Conformance: `conformance/validators.py` (`validate_event("WPStatusChanged", …)` goes through
  `validate_transition`), fixtures under `conformance/fixtures/`, replay goldens
  (`test_status_diary_reducer_replay.py`), and the **status-transition parity corpus**
  `conformance/status_transition_parity/` (`cases/*.json`, `oracle: core` cases "generated by running core at
  `512567ee…`"; areas include `lane_machine`, `guard`, `force`, `done_evidence`, `unknown_lane`, `dependency`,
  `claim`, …).

**Verdict for C6.** *Observed:* the library fixes the lane names, fixes the legal (from,to) pairs, and both of its
reducers refuse to apply rows that break its rules. On main the *diary* fold has been reduced to continuity
(shape/record integrity), but `validate_transition`, `reduce_status_events`, the conformance validator, the closed
`Lane` enums and the JSON schemas still encode transition legality and a universal vocabulary. *Documented intent:*
`COMPATIBILITY.md` § 13.0.0: "Events records outcomes and keeps the record consistent; it does not decide which
Mission transitions are legitimate. … The transition validation still held here is a remnant due for retirement,
which a separate undertaking addresses." and "`validate_transition` still decides transition legality (edges, guards,
the review-rejection family), and the fold still orders a real `approved -> X` after its approval by lane name. Both
are part of the retirement undertaking."

**Mission lifecycle events** (`lifecycle.py`): event types `MissionCreated, MissionStarted, MissionCompleted,
MissionCancelled, MissionClosed, MissionOriginBound, PhaseEntered, ReviewRollback, MissionReopened,
FollowUpRecorded` (+ Specify/Plan/Tasks started/completed in `project_lifecycle.py`). `MissionStatus` enum closed:
`active, completed, cancelled, reopened` (`:63`). `mission_type: str` and `PhaseEnteredPayload.phase_name: str` /
`previous_phase` are **free strings** — no step/phase vocabulary and no phase-order check. `reduce_lifecycle_events`
(`:651`) flags `LifecycleAnomaly` for record-order problems only ("Event before MissionStarted", "Duplicate
MissionStarted", "Event after terminal state", "MissionReopened before completion") and merges WP anomalies from
`reduce_status_events`. So Mission-level progression is recorded without legality rules; WP-level is not.

### C7. PR #331, version state, "reconciliation event"

- **[OBS] PR #331 head `d6d47305`** — 17 commits on base `7193f17` (2026-12-13…18), 64 files, +1425/−758:
  `src/spec_kitty_events/diary.py` (−/+366), `status.py` (156), conformance fixtures/goldens, tests,
  `COMPATIBILITY.md`, Java folds, `pyproject` version `13.0.0`.
- **[OBS] Landed on main by rebase:** `d6d47305` is not an ancestor of main, but `git cherry origin/main
  origin/pr-331 7193f17` marks **all 17 commits `-`** (patch-equivalent commits exist on main: `3459c2d` …
  `298158e`, 2026-12-13…18). No `refs/pull/331/merge` → closed. Conclusion: merged (rebase-landed), content on main.
- **[OBS] What it changed** (COMPATIBILITY.md § `13.0.0`, "spec-kitty#8177, spec-kitty-events#331"):
  - Accept boundary widened: `in_progress -> planned` (with `reason`), `in_review -> planned`, `approved -> planned`
    (each with `review_ref`) valid **without** `force`; `for_review -> planned` still needs `force`.
  - Fold boundary: "No kind of move is exempt from `from_lane` continuity"; the pre-13 ranking of a review rejection
    above a forward move (#69) "is lifecycle semantics and is gone"; a reconstruction seed "has no lifecycle
    authority"; a dropped real event is logged as `WARNING` (Python fold only; both Java folds drop silently).
  - Both Java ports (`StatusReducer` in `service/event-log`, `TransitionFold` in `service/command-cli`) made the same
    removal; `PORTED_EVENTS_VERSION` → 13.0.0.
  - First-draft lifecycle rules ("only `force` leaves `done` or `canceled`", a force condition on
    `for_review -> planned` rollback) "were withdrawn before release, in favour of removing the ranking they
    compensated for."
  - "Unaffected: the envelope and its `schema_version` (`3.0.0`), the payload fields, the edge table, the `Lane`
    values, `reduce_status_events`' strict `from_lane` check".
- **[OBS] Version on main vs latest tag:** main declares **`13.0.0`** (pyproject, `__version__`, README,
  COMPATIBILITY); **latest tag is `v12.0.0`** (`fa612e6e`); no `v13.0.0` tag on the remote. `CHANGELOG.md` has an
  empty `## [Unreleased]` directly above `## [12.0.0] - 2026-12-16`. `git diff v12.0.0 origin/main --
  src/spec_kitty_events` = `diary.py`, `status.py` and fixtures only, i.e. exactly #331's library content.
  So **13.0.0 is unreleased**; consumers on the release index get 12.0.0. From 12.0.0 the package is "a GitHub
  release only" (not PyPI).
- **[OBS] What 12.0.0 (Core's pin) still does:** `validate_transition` at `v12.0.0` requires `force` for *every*
  review-rejection family member ("review-rejection rollback … requires force=True"); `diary.py` at `v12.0.0` has
  `_is_rollback_event`, `_REJECTION_ROLLBACK_TARGETS`, `_Arbitration.LOST_TO_ROLLBACK` ("Rollback beats forward").
- **[DOC] Migration notes for Core in COMPATIBILITY.md:** "Core keeps forcing rejections for now ([the Architect],
  2026-12-18)"; adopting 13.0.0 needs "a pin across the second major (`>=13.0.0,<14`)"; measured 16 Core test
  failures if Core stopped forcing (reviewer's delegate; not re-run here). The text "Core `main` pins
  `spec-kitty-events>=11.5.0,<12`; core #8319 (open) moves it to `>=12.0.0,<13`" is **stale** — Core main already
  pins `>=12.0.0,<13`.
- **"Reconciliation event" contract: none found in the library.** Searches for
  `reconciliation (event|record|fact)`, `ReconciliationDiagnostic`, `ReconciliationReasonCode` hit:
  (a) `project_lifecycle.py:42` docstring — consumers that see a `WPStatusChanged` for an unknown WP "synthesize a
  *reconciliation diagnostic*, never silently create the WP from status alone" (prose expectation, no type);
  (b) planning artifacts of an older mission `kitty-specs/wpstatuschanged-backward-transition-contract-01KRV7SC/`
  (WP01 planned a `ReconciliationDiagnostic` model + `reconciliation_diagnostic.schema.json`) — **not present** in
  `src/` or `schemas/`;
  (c) `docs/architecture/lifecycle-reconciliation.md` — a record reconciling four payload modules with Core's use
  (11.1.0), not an event;
  (d) `coordination_message.py` / `forbidden_keys.py` mentions (unrelated wording).
  COMPATIBILITY § 13.0.0 "Remaining limitations": "A surfaced inconsistency report is left to the separate
  undertaking." So an override/reconciliation *fact type* is intent at most; **no contract exists**. (If the
  briefing meant a proposal in another repo — e.g. Wayfinder or Core — it was not in scope here: **[UNVERIFIED]**.)

### C8. Library/contracts package vs Events services

| Thing | Where | What it is | Who consumes |
|---|---|---|---|
| **Python package `spec-kitty-events`** | `src/spec_kitty_events/`, `pyproject.toml`; tags `v*` (latest `v12.0.0`); wheel+sdist on GitHub Releases, served via Core's release index | Pydantic payload models, enums (`Lane`, `MissionStatus`), `validate_transition`, reducers (`reduce_status_events`, `diary.reduce`, `reduce_lifecycle_events`), JSON schemas, producer contract (`producer_contract/`: CloudEvents envelope + `*.v1.schema.json` data schemas, `registry.json`), conformance suite and fixtures | **Core imports this** (`spec_kitty_events.status`, `.diary`, `.lifecycle`, `.project_lifecycle`, `.mission_next`, `.decisionpoint`, `.decision_moment`, `.conformance`, top-level `validate_transition`, …) |
| Java binding of the package | `java/` (Gradle), released on the package line (CHANGELOG: "`v*`, released as GitHub releases, with the Java binding") | Java types for the contract | JVM consumers |
| Contract docs | `contracts/*.md` (`lane-vocabulary.md`, `versioning-and-compatibility.md`, `total-order.md`, …) | prose contracts | all |
| **Read service "Mission status API"** | `service/` (modules `domain-model`, `event-log`), OpenAPI `contracts/mission-status/`; tags `service-v*` (latest `service-v0.1.0-rc.5`); assets `mission-status-api-<v>.jar` + natives | Read-only loopback HTTP: `GET /api/v1/project`, `/missions`, `/events` (SSE), artifact reads. Java port of the fold: `StatusReducer` | Core pins it "for CI conformance only: the CLI never launches it" (`pins/README.md`) |
| **Write service `command-cli`** | `service/command-cli/`, OpenAPI `contracts/mission-write/`; `service-v*` line | "the canonical event writer": durable status writer + **lane authority** (`domain/authority/LaneMachine.java` "The 11-lane, 29-edge machine ported from core's WPState.check_transition", `Guards.java`, `TransitionFold.java`) | "The write service is not pinned yet: it waits for a release that carries it" (Core `pins/README.md`) |
| CI peer pin | `service/core-pin.json` → `open-kitty/spec-kitty` `512567ee…` | oracle commit for parity/lock-interop tests | events CI only |

The write service is a *third* hard-coded copy of the lane machine (Core `wp_state.py` → Python
`_ALLOWED_TRANSITIONS` → Java `LaneMachine`). No Events PR is open (no `refs/pull/*/merge` on the remote).

---

## D. Version pins in Core `main` (`fc3e5231`, `spec-kitty-cli` `4.0.0rc10`)

| What | Where | Exact pin |
|---|---|---|
| Events package (requirement) | `pyproject.toml:81` | `"spec-kitty-events>=12.0.0,<13"` |
| Events package (lock) | `uv.lock:2327` | `12.0.0`, registry `https://open-kitty.github.io/spec-kitty/simple/`; wheel `…/spec-kitty-events/releases/download/v12.0.0/spec_kitty_events-12.0.0-py3-none-any.whl` sha256 `b7740cb0…e47d`; sdist sha256 `7824816e…94bf` |
| Charter client (requirement) | `pyproject.toml:115`, optional extra `charter` | `"openkitty-charter-client==0.2.0rc7"` ("Core imports it lazily; without it an established Charter reports CHARTER_CLIENT_MISSING") |
| Charter client (lock) | `uv.lock:1332` | `0.2.0rc7`; wheel `…/spec-kitty-charter/releases/download/contract-charter-v0.2.0-rc.7/openkitty_charter_client-0.2.0rc7-py3-none-any.whl` sha256 `56947fdd…e5ba` |
| Charter service | `pins/charter-service.source.yaml` | `tag: service-v0.1.0-rc.7`, `commit: 40c66b7e1f1e4668276b15462c84c90f44e14f52`, `protocol_versions: [1]`, `requires_core: '>=4.0.0rc10,<5'`, asset `spec-kitty-charter-service-0.1.0-rc.7.jar` sha256 `c0bb0870…0f1a`. "The CLI never launches, fetches or requires it" |
| Events read service | `pins/read-service.source.yaml` | `tag: service-v0.1.0-rc.5`, `commit: c4ae9879fb032518153be8c32b33fa591d7a1772`, `requires_core: '>=4.0.0rc8,<5'`; jvm + 4 native assets; extras `contract-tools`, `contract-bundles`, `conformance-fixtures` `0.1.0-rc.5` |
| Events write service | `pins/README.md` | not pinned |
| Open Packs | Core guide `connect-to-a-charter-service.md:45` | prose only: "with packs from Open Packs v0.3.0" (no machine-readable pin found in `pins/` or `pyproject.toml`) |
| Contract match rule | same guide | exact contract version match, prerelease included: contract `0.2.0-rc.7` ↔ client `0.2.0rc7`; else `CHARTER_CONTRACT_MISMATCH` |

Cross-check: Charter rc.7's `/info` answers `serviceVersion 0.1.0-rc.7`, `contractVersion 0.2.0-rc.7`,
`packsContractVersion 0.1.0-rc.4` (**[DOC]** `run-the-service.md`; not run). Open Packs `charter.lock.yaml` pins the
same commit and the same service-jar digest as Core's pin (**[OBS]** — the three repos agree on rc.7).

---

## E. What this implies for live trials (inference from the facts above)

| Trial | Artefacts | Possible today? | Limits |
|---|---|---|---|
| T1. Governed mission on released parts | Charter `service-v0.1.0-rc.7` jar (Java 25) + Open Packs v0.3.0 placed in config root + Core main with `[charter]` extra | **Yes** (this is the journey both guides say is qualified, linux-x64) | Charter supplies step list, prompts, expected artifacts, requirement kinds, governance context. **No lifecycle, transitions, guards or terminal states** reach Core; WP lanes come from Core's built-in machine and Events 12.0.0's table |
| T2. Author + validate a lifecycle-bound definition | Build PR #845 (`2caef3fc`) from source: `./gradlew :pack-doctor:packDoctorJar`, then `pack-doctor validate --pack … --round-trip --full` | **Yes, offline** (per `qualification/README.md`; needs Java 25 + Gradle toolchain; not run here) | Validation/composition only; descriptors `schema_version "1.0"` + `pack_level`; no HTTP read; test packs must be generated (`build_packs.py` + Wayfinder Crossroads probes) |
| T3. Read a resolved lifecycle over HTTP | Build `wp04/lifecycle-reads` (`4cca5df5`) from source | **Only from an unmerged WIP branch**; build/health **[UNVERIFIED]** | Needs descriptor `"2.0"` packs (Open Packs v0.3.0 refused); contract `0.2.0-SNAPSHOT`, so Core main's client (`==0.2.0rc7`) refuses it — a consumer must generate a client from that branch's OpenAPI or call HTTP directly |
| T4. Core executes a Charter-supplied lifecycle end to end | — | **No** | No released contract; Core's receiving side explicitly out of #845's scope; Events 12.0.0/13.0.0 reject lane names outside the 10-value enum (`UNKNOWN_LANE`, `Lane(value)`), so a definition with other state names cannot be recorded through the library as it stands |
| T5. Events 13.0.0 continuity-only fold | Events main installed from git/`PYTHONPATH` | **Yes, unreleased** | Core pin `<13` excludes it; 16 Core test failures reported in COMPATIBILITY if Core stops forcing (not re-verified) |

## F. Not verified / caveats

- No service, jar, Gradle task or test was run; every "works"/"qualified" statement is the repos' own (**[DOC]**).
- PR state via git only: #845 open (merge ref present), draft flag unknown; #331 judged merged by patch-equivalence.
- Shallow clones: ADR file histories show a single visible commit (`f433d38`, 2026-12-19) — per-file commit
  provenance beyond the cited tree commits is not established.
- `wp04/lifecycle-reads`, `wip/lifecycle-provision-wp04-contract` and the S2 branch are moving targets (commits a
  few hours old at time of reading); shapes there may change before they reach the PR.
- Wayfinder records cited by the Charter documents (Event Horizon dispositions, ADR-0007/0008, the 22 Dec outcome
  ruling at `a2c93a2`, Crossroads PR #136) were not opened for this digest.
- The Operator/Architect rulings quoted in the PR branch are described there as "relayed by the Custodian Lab
  dispatcher"; they are records of relayed rulings, not first-hand statements seen here.
- Core's own handling (its lane machine, `charter_provider.py`, how it records the definition) is out of scope for
  this digest and was only touched for the pins and the connection guide.
