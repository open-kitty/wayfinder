---
okf_version: "0.2"
title: "Clockwork follow-up, evidence: the receiving seam"
description: "A delegate's source reading of Core's intake of a definition against Charter's lifecycle contract, at pinned revisions. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, clockwork, core, charter, lifecycle, provenance]
related:
  - research/operation-clockwork-follow-up-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Clockwork follow-up research session: the receiving-seam lens (a general-purpose delegate; source reading only), 22 December 2026. Its text is unchanged
> unless this note says otherwise; the front matter and this note are added. The delegate was
> started by the session's lead with a written brief. It shares the lead's harness, model
> family and brief, not its context or conclusions. It is not independent corroboration,
> and nothing in it is decided.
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

# L1 — The receiving seam: what stands between Charter's lifecycle provision and Core's ability to receive, record and use it

Operation Clockwork — Follow-up, phase 2, lens "the receiving seam". Read-only analysis, 2026-12-22 (UTC).
Scope: acquisition → revision identity → recording → loading → the first point where an executor would read.
The executor's internals and the Events coupling are other lenses; here they are named as hand-off points only.

## 0. Method, refs, labels

**Method: source reading only.** Nothing was built, no service was started, no test was run, no repository was
modified. One helper script parsed three files to diff edge sets (it imports none of the packages it reads):
`/tmp/claude-0/s/948274972839/scratchpad/phase2/scripts/l1_edge_diff.py`. `packaging.version` was called once to
confirm how `_contract_compatible` evaluates example strings. `git ls-remote` was used once on the Charter remote to
see whether the moving branches had moved (they had not); no fetch was made.

| Repo | Ref | Commit |
|---|---|---|
| spec-kitty (Core) | `main` (checkout HEAD) | `fc3e5231` |
| spec-kitty | PR #8446 head `origin/pr-8446` | `f876d187`; merge-base with main `e854dca1` |
| spec-kitty | Crossroads' base "B1" | `e7ad884e` (ancestor; used only for "still true?" diffs) |
| spec-kitty-charter | `main` | `203b78a4` |
| spec-kitty-charter | tag `service-v0.1.0-rc.7` (contract `0.2.0-rc.7`) | `40c66b7e` |
| spec-kitty-charter | PR #845 head `origin/pr-845` | `2caef3fc` |
| spec-kitty-charter | `wp04/lifecycle-reads` (`origin/wp04-lifecycle-reads`) | `4cca5df5` — **moving, unmerged** |
| open-packs | `main` (= v0.3.0 for `packs/`) | `c29d6da3` |
| spec-kitty-events | installed wheel 12.0.0 | `…/trials/venv-core/lib/python3.13/site-packages/spec_kitty_events/` |
| openkitty-charter-client | installed wheel 0.2.0rc7 | `…/trials/venv-core/lib/python3.13/site-packages/openkitty_charter_client/` |
| wayfinder | checkout HEAD | `a2c93a2` |

Unless another ref is named, a Core path is at `fc3e5231`, a Charter path at the ref named in the sentence, an Open
Packs path at `c29d6da3`.

**Labels.** **[OBS]** observed in the cited file. **[EXPL]** candidate explanation (mine, not established).
**[IDEA]** remediation idea (not a design, not a recommendation). **[UNVERIFIED]** not established here.
**Classes:** *demonstrated defect* / *confirmed limitation* / *design uncertainty* / *deliberate transition
accommodation* / *deferred capability*. Every class below is assigned from source reading; none was demonstrated by
execution in this lens.

**Prior findings spot-checked and found accurate:** R5's statements that #845 changes no file under
`contracts/charter/` (`git diff --stat origin/main origin/pr-845 -- contracts/charter` is empty), that
`wp04/lifecycle-reads` makes `MissionType.guards` required (`contracts/charter/schemas/MissionType.yaml:13-23` at
`4cca5df5`), that the pack descriptor is `const "2.0"` there, and that Open Packs' 27 lifecycle edges equal Events'
30 minus three. Crossroads' intake trace (`e7ad884e`) was re-read against `fc3e5231`: between the two commits the
seam files changed only in `mission_definition.py` (+44) and `charter_provider.py` (+19), both from commit
`eb876dbc` (rc.7 adoption and `requirement_kinds`); `wp_state.py`, `runtime_bridge_cores.py`, `gate_bindings.py`,
`mission_runtime_shape.py`, `governance_provider.py` and `mission_creation.py` are byte-identical.

---

## 1. Material findings, classified

| # | Finding (one line) | Class | Where |
|---|---|---|---|
| F1 | Core reads exactly one Charter contract version; any other, and every `-SNAPSHOT`, is `CHARTER_CONTRACT_MISMATCH` before any definition read | deliberate transition accommodation | §3.1 |
| F2 | The governed seam is a fixed allow-list projection: a response field it does not name is dropped without notice. Present-day instance: `MissionStep.modelTier` (served at rc.7). The ungoverned door refuses the same key by name | confirmed limitation (asymmetry with the loader's own "refused, never ignored" rule) | §3.2 |
| F3 | After a client bump alone, every lifecycle field of the wp04 read (`workPackageLifecycle`, `guards`, step `transitions`/`workPackageMoves`/`completesWhen`, state `outcome`, `ETag`) would be parsed and then silently dropped; the Mission would run on the incumbent machine with no notice | confirmed limitation (projected from source; depends on wp04) | §3.3 |
| F4 | The loader refuses a definition that names a lifecycle, by key, with `MISSION_DEFINITION_UNSUPPORTED_FIELD`; verified at `fc3e5231` | deliberate transition accommodation ("C-005") | §4.2 |
| F5 | The pack file's `schema_version` stays `"1.0"` with the lifecycle keys added (#845, wp04), so Core's schema-major check cannot tell a lifecycle-bearing definition from today's | design uncertainty | §4.3 |
| F6 | The recorded definition's `sha256` is written at create and compared with nothing afterwards; still true at `fc3e5231`; no commissioned Core fix found | confirmed limitation | §5.2 |
| F7 | No status event, runtime event or `meta.json` field references the definition or its revision; the only binding of execution state to a definition digest is a string in the clone-local, git-ignored run snapshot | deferred capability (Charter ADR-0089 "Not decided here") | §5.1, §5.3 |
| F8 | No route moves a running Mission to another definition (`MISSION_ALREADY_RECORDED`); none records an authorised move | deferred capability (Architect ruling 21 Dec: mechanisms deferred) | §5.4 |
| F9 | `next` asks the *live* activation about the recorded step id; a type no longer in force, or a step id the live definition no longer has, is a provider refusal that blocks the in-flight Mission whatever `on_unavailable` says | design uncertainty | §5.5 |
| F10 | The record holds only files the definition *names*; a referenced lifecycle, its guards and their assets have no naming rule, no place in the record and no digest coverage | confirmed limitation | §2.3, §3.4 |
| F11 | Explicit (ungoverned) supply takes one mission-type directory; nothing resolves a `work_package_lifecycle` reference without Charter, and no file form of a *resolved* definition exists | design uncertainty | §2.2, §3.4 |
| F12 | Core has one name→handler registry (`GATE_REGISTRY`, one id, bound by a constant) and no mechanism that resolves a guard reference from a definition to a built-in or to a pack asset; Core calls no Charter asset read; no trust, integrity or authorisation check exists for pack-supplied executables | deferred capability | §7 |
| F13 | Step progression checks are selected by hard-coded step ids (19 keys in `STEP_GUARDS`; `implement` switches on work-package mode); declared blocking outputs are the one generic check | deliberate transition accommodation (Operator ruling "Key guards on step ids"; Crossroads Q3: "transitional") | §6, §7 |
| F14 | Open Packs' `work-package` lifecycle has Core's 27 non-genesis edges exactly; it names guards on 10 edges where Core checks 15, and no mission type references it | confirmed limitation of the supplied material | §8 |
| F15 | Salvage (`mission-type record`) and local supply never consult the provider; in a governed project salvage records a locally supplied definition | design uncertainty | §2.4 |
| F16 | Upgrade checks only that a record exists; nothing re-validates in-flight records against a changed reader, and rc10-era records carry no lifecycle (which Charter ADR-0089 d2 reads as "no work-package lifecycle") | design uncertainty | §5.6 |
| F17 | Fidelity details at the governed seam: served skeleton `sha256` not verified; an absent prompt is recorded as an empty file; substeps are recorded with wire-case keys (`delegatesTo`), unlike the authored file | confirmed limitation (minor) | §3.2 |
| F18 | PR #8446 is the first conversion of a *carried* definition field (`requirement_kinds`) into one Core acts on, read generically from the recorded copy; it changes no loader structure and nothing at the Charter seam | observation (precedent) | §4.4 |

No finding in this lens is a *demonstrated defect*: nothing was executed. F2 and F6 are the two where the code's own
stated rule ("refused, never ignored"; "identity, revision, provenance") and its behaviour differ.

---

## 2. Acquisition paths

The complete set of entry points was taken from the callers of the loader's public functions
(`git grep` over `src/` for `load_mission_definition`, `supplied_definition`, `read_supply`, `supply_definitions`,
`check_supply`, `provided_definition`, `freeze_definition`). **[OBS]** Only two call sites write a record:
`src/specify_cli/core/mission_creation_scaffold.py:262` (create) and
`src/specify_cli/cli/commands/mission_type_record.py:196` (salvage).

### 2.1 Table

| Path | Source | Validated by | Written where | Identity / provenance recorded |
|---|---|---|---|---|
| **A. Governed create** — `agent mission create` in a project with `.kittify/charter/charter-service.json` | Charter HTTP, through `openkitty-charter-client`: `core/governance_provider.py:290-318` `provided_definition` → `core/charter_provider.py:149-165` `obtain_definition` → `:322-372` `_write_definition` | (1) contract handshake `:189-198`; (2) type in force `:334-336`; (3) every read at one source fingerprint `:383-388`, closing list read `:344-346`; (4) file names inside the destination `:425-449`; (5) **then the same loader** as path B: `core/mission_creation.py:292` `load_mission_definition(recorded.directory)` | scratch dir (`tempfile.mkdtemp`, `governance_provider.py:306`), then `kitty-specs/<mission>/mission-type/` by `freeze_definition` (`runtime/next/mission_definition.py:503-517`) | `provenance.yaml`: `id`, `sha256` (`:514`), `source: charter`, `activation`, `revision`, `governance_fingerprint`, `source_fingerprint`, `pack` (`mission_creation.py:284-291`) |
| **B. Ungoverned create** — same command, no pointer | `.kittify/mission-types/<id>/` (`mission_definition.py:484-492` `supplied_definition`) | the loader; id must equal directory name (`:495-500`) | `kitty-specs/<mission>/mission-type/` | `id`, `sha256`, `source: project`, `location: .kittify/mission-types/<id>` (`mission_creation.py:301`). No pack, version or commit |
| **C. Explicit supply** — `init --mission-type <path>` (`cli/commands/init.py:1154,1166`), `mission-type add <path>` (`cli/commands/mission_type.py:1871`) | a directory, or a `.tar.gz` / `.zip` of mission-type directories (`mission_definition.py:606-627`) | staging, member safety (`:658-786`), the loader per definition, duplicate ids (`:801-812`, `:848-855`) | `.kittify/mission-types/<id>/` — the **whole** staged directory is renamed into place (`:858-869`) | none. `mission-type add --json` prints a `digest` (`mission_type.py:1878`); nothing stores it |
| **D. Salvage** — `mission-type record <mission> <path>` | a supply path, as C | as C, plus: exactly one definition, id equals `meta.json` `mission_type`, the issued step is declared (`mission_type_record.py:145-158`) | `kitty-specs/<mission>/mission-type/`, staged and renamed (`:182-197`) | `id`, `sha256`, `source: supplied`, `location: <path as typed>`, `recorded_after_creation: true`, `recorded_at` (`:159`) |
| **E. Test fixtures** | a vendored copy of Open Packs at `138e9173…` (`tests/_support/mission_definition.py:26-28`) | the loader | a test project's `.kittify/mission-types/` | n/a — "a test-fixture fact, not a Core runtime pin" (`:13-14`) |
| **F. Remnants** | `src/specify_cli/manifest.py:25,40` (`.kittify/missions/<type>/mission.yaml`, used by `diagnostics/project.py:105`), `cli/commands/agent/config.py:345,452` (`.kittify/missions/software-dev/command-templates`), `runtime/next/_internal_runtime/schema.py:345` `load_mission_template_file` | — | — | **[OBS]** none of these feeds the loader or a record; the last one reads only the run's own frozen template. No home-level (`~/.kittify`) definition source reaches a loader entry point |

**[OBS]** With no `--mission-type`, create asks for `software-dev`: `mission or "software-dev"`
(`core/mission_creation.py:703`). That default is a name, not a definition; path A or B must still supply it.

### 2.2 What the ungoverned door can carry

**[OBS]** `read_supply` accepts "one mission-type directory (its name is the id), or a `.tar.gz` / `.zip` archive whose
top-level directories are mission-type directories" (`mission_definition.py:609-611`). In the packs layout a lifecycle
is `packs/<pack>/lifecycles/<id>.lifecycle.yaml`, a guard `packs/<pack>/guards/<id>.guard.yaml`, an asset under
`packs/<pack>/assets/` — siblings of `missions/`, not members of a mission-type directory, and a reference may cross
packs (`<pack>::lifecycle:<id>`, Charter ADR-0089 d10). The supply door has no member for them and Core has no
resolver for such a reference. Crossroads' X-A had to invent a `work-unit/` folder beside the definition
(`/home/user/wayfinder/docs/research/operation-crossroads-2026-12/supplying-side.md:436-440` at `a2c93a2`).
*Class: design uncertainty.* The direction says ungoverned operation "supplies a definition explicitly, through the
same executor boundary" (D-1b, as digested in R3 §1.1.2); what is *supplied* when the definition spans three file
kinds and a reference closure is not stated anywhere read here.

### 2.3 What the record holds

**[OBS]** `freeze_definition` copies `definition.files` (`mission_definition.py:509-513`), and `files` is the set the
reader *named* while parsing: the definition file, each step's `prompt_path` and `guidelines_path`, and each
`template_path` (`_Reader.named`, `:336`, `:381`, `:472`). `_digest` hashes exactly that set (`:476-481`).
Consequences, by reading:

- A file present in the supply and not named is not recorded. Open Packs `software-dev` ships
  `templates/tasks-template.md` and `templates/task-prompt-template.md`; its definition names only
  `plan-template.md` and `spec-template.md`. `research` ships eight templates and names two; the `research` command
  looks up `templates/research-template.md`, `data-model-template.md` and two CSVs in the record
  (`cli/commands/research.py:38-43`, `:94`) and reports "not supplied by the Mission's recorded definition" (`:74`)
  when absent. **[UNVERIFIED]** by execution here.
- On path A the seam writes every skeleton Charter serves into the scratch directory (`charter_provider.py:368-369`);
  the freeze then keeps only those an artifact entry names.
- `provenance.yaml` is outside the digest (it is written after it) and is read tolerantly: an unreadable file becomes
  an empty mapping (`mission_definition.py:551-555`).

*Class: confirmed limitation.* It bears on lifecycle provision because a referenced lifecycle and its guards are
exactly "material the definition refers to but does not name by path".

### 2.4 Paths that do not ask the provider

**[OBS]** `mission_type_record.py` and the `add`/`list`/`show` commands contain no reference to
`governance_provider` (grep: no hit for `governance|provider|charter` in `mission_type_record.py`; in
`mission_type.py` only a stale docstring at `:5-6`). In a governed project salvage therefore records a locally
supplied definition, marked `source: supplied`. *Class: design uncertainty* — ADR-0007's "must not silently fall back
to local definitions" (R3 §1.1.13) is about create; salvage is an explicit operator act and is labelled, but no
governed salvage exists.

---

## 3. The projection at the governed seam

### 3.1 The handshake

**[OBS]** `charter_provider.py:236-252`:

```python
def _contract_compatible(client_contract: str, served_contract: str) -> bool:
    ...
    try:
        return Version(client_contract) == Version(served_contract)
    except InvalidVersion:
        return False
```

`client_contract` is `openkitty_charter_client.__version__` (`:191`; `"0.2.0rc7"` in the installed wheel,
`__init__.py:17`); `served_contract` is `ServiceInfo.contractVersion` from `GET /info` (`:190`). A mismatch raises
`UnavailableCode.CONTRACT_MISMATCH` (`:192-198`), and because a definition is a required input,
`provided_definition` refuses whatever `on_unavailable` says (`governance_provider.py:293-296`, `:313-318`).

Evaluated with `packaging` 's `Version`: `0.2.0rc7` vs `0.2.0-rc.7` → equal; vs `0.2.0-rc.8` → not; vs `0.2.0` → not;
vs `0.2.0-SNAPSHOT` → `InvalidVersion` → not compatible. Charter `main`, #845 and wp04 all declare
`info.version: 0.2.0-SNAPSHOT` (`contracts/charter/openapi.yaml:4` at `4cca5df5`).

**[OBS]** The docstring gives the reason and the ruling: "operator ruling 2026-12-21: land on rc.6, then adopt rc.7
… A major.minor match is not enough: a contract prerelease can add or retire fields … which a client of another
prerelease drops or fails on, so reading it could record incomplete definitions silently." *Class: deliberate
transition accommodation.* Consequence for trials: Core `main` cannot converse with any build of #845 or wp04, with
any client, without a source change — a SNAPSHOT version string is never compatible.

A second guard sits behind it: a response the client cannot type is `CONTRACT_MISMATCH` too
(`pydantic.ValidationError`, `:222-223`). **[OBS]** That guard does not catch *additional* fields: the generated
`MissionType.from_dict` builds its input from the eleven names it knows
(`openkitty_charter_client/models/mission_type.py:116-137`), and only three models in the client raise on additional
fields (`charter_refusal.py`, `pack_impact_problem.py`, `pack_registration_problem.py`). So the exact-version match is
the only thing that keeps an rc.7 client from reading a richer answer and discarding the surplus.

### 3.2 rc.7 response → recorded file, field by field

Reads made (`_write_definition`, `:333-346`): `listEffectiveArtifacts` (kind `mission_type`, state `active`),
`getEffectiveMissionType`, `getEffectiveMissionStep` per step summary, `getEffectiveMissionSkeleton` per skeleton
summary, and a closing `listEffectiveArtifacts`. The record is a fixed dict (`:349-367`) plus `_step` (`:492-509`)
and `_artifact` (`:462-468`).

| Charter rc.7 member | Carried as | Notes |
|---|---|---|
| **Envelope `Artifact`**: `packId` | `provenance.yaml` `pack` (`:372`) | |
| Envelope `kind`, `id`, `_links` (incl. `artifact`, the pack-scoped read) | dropped | |
| **`MissionType`**: `id`, `schemaVersion`, `title`, `description`, `requiresSubstantiveSpec` | `id`, `schema_version`, `title`, `description`, `requires_substantive_spec` | `schemaVersion` is the pack file's own version, written as served |
| `content` | `content` when truthy (`:364-365`) | |
| `pathConventions` | `path_conventions`, non-null members (`:366-367`) | |
| `expectedOutputArtifacts[]` | `artifact_key`, `path_pattern`, `blocking`; `artifact_class`, `template_path` when present | `_links` dropped |
| `requirementKinds[]` | `requirement_kinds` `{prefix, term, coverage}` when non-empty (`:362-363`) | the comment at `:359-361` ("Core's requirement IDs do not read it yet (#8389)") is not touched by #8446 and becomes stale when it lands |
| `steps[]` (`MissionStepSummary`: `id`, `title`, `onDemand`, `_links`) | ids only, to fetch each step | |
| `skeletons[]` (summaries) | paths only, to fetch each skeleton | |
| **`MissionStep`**: `id`, `title` | `id`, `title` | |
| `description`, `role` | carried when truthy | |
| **`modelTier`** | **dropped** | not named in `_step`; `model_tier` is a pack `Step` key at rc.7 (`contracts/packs/schemas/mission-type.schema.json`) and is not in Core's `STEP_FIELDS`, so the *same* key in an explicitly supplied file is refused by name. Open Packs v0.3.0 declares none (grep) |
| `onDemand` | decides `steps` vs `on_demand_steps` (`:356-357`) | |
| `prompt` | file `steps/<id>.prompt.md` (`:498-499`) | an absent prompt is written as an **empty file** (`(step.prompt or "")`) |
| `guidelines` | file `steps/<id>.guidelines.md` when not null | |
| `expectedInputArtifacts[]`, `expectedOutputArtifacts[]` | as above | |
| `substeps[]` | `s.to_dict()` (`:508`) | wire-case keys: `delegatesTo`, and `inputs` always present; the authored file writes `delegates_to`. The loader keeps substeps "as written" and only requires mappings (`mission_definition.py:436`), so nothing refuses; a governed and an ungoverned record of one pack are not byte-equal |
| `_links` (`self`, `profile-selection`, …) | dropped | |
| **`MissionSkeleton`**: `path`, `content`, `encoding` | file at `path` (`:368-369`) | |
| `sha256`, `size`, `name`, `missionTypeId`, `_links` | dropped | the served `sha256` is not compared with the bytes written |
| **Headers**: `Charter-Source-Fingerprint` | must equal on every read (`:383-388`); recorded as `source_fingerprint` | a read without it is `CONTRACT_MISMATCH` (`:418-422`) |
| List page `revision`, `governanceFingerprint` | `revision`, `governance_fingerprint` | the activation's revision, from the in-force list read (`:404-415`) |

**[OBS]** No test asserts that the projection is complete: `tests/core/` holds no reference to the client model's
`__properties` or `model_fields`, and `model_tier`/`modelTier` occurs nowhere in `src/` or `tests/`.

**[OBS] The asymmetry (F2).** The loader states "any other key, at the top level or on a step, is refused with
`MISSION_DEFINITION_UNSUPPORTED_FIELD` naming it, never ignored" (`mission_definition.py:20-22`). On path A the seam
decides first what to write, so a served field outside its list never reaches the loader. *Class: confirmed
limitation.* **[EXPL]** The projection was written to produce exactly the file the reader accepts, which is the
simplest way to "record this definition exactly as it records one a project supplies" (`charter_provider.py:152-153`);
the closed-world property was then guaranteed for files and not for answers.

Charter reads Core does **not** make, though the rc.7 client has them: `getEffectiveStepPrompt` (the composed prompt
with step-enhancement fragments — Core records the *stored* step prompt), `selectAgentProfileForStep`, every asset
read (`getEffectiveAsset`, `getEffectiveAssetPayload`), `getActivation`. Core's whole use of the client is
`ServiceApi.get_service_info`, `ActivationApi.{list_effective_artifacts, get_effective_action_context,
get_effective_consultation_context}`, the three `EffectiveMissionTypesApi` reads and
`EffectiveAgentProfilesApi.get_effective_agent_profile` (all in `charter_provider.py`).

### 3.3 The wp04 fields, and what happens to each (depends on a moving branch)

Shapes from `contracts/charter/schemas/*.yaml` at `4cca5df5`; they may change before they reach #845.

| New member (wp04) | Core `main` as it is (client rc7) | Client pin bumped, seam unchanged | Seam writes it as a pack-style key, loader unchanged |
|---|---|---|---|
| `MissionType.workPackageLifecycle` `{ref, pack, id, title, description?, initial, states[], transitions[]}` | never read: handshake refuses (§3.1) | parsed; **silently dropped** (not in the record dict, `:349-358`) | `MISSION_DEFINITION_UNSUPPORTED_FIELD` at `mission_creation.py:292`, create refused with a definition code, nothing written to the project |
| `MissionType.guards[]` `{id, pack, title, interface, implementedBy, configSchema?, limits?, onIndeterminate?, _links}` — **required** | never read | parsed; silently dropped | refused, as above |
| `MissionLifecycleState.outcome` | never read | dropped with the lifecycle | refused with the lifecycle |
| `MissionLifecycleTransition` `{from, to, event, guards[]}` (expanded, one `from`) | never read | dropped | refused |
| `MissionGuardEntry` `{guard, pack, config?, blocking, source{kind, pack, id}}` | never read | dropped | refused |
| step `transitions[]` `{to, event, guards[], implicit}` (on summary and step) | never read | parsed; silently dropped (`_step` names its keys) | refused at step level (`STEP_FIELDS`, `mission_definition.py:113-115`, `:425`) |
| step `workPackageMoves[]`, `completesWhen{workPackagesIn[]}` | never read | silently dropped | refused |
| `ETag` (`EffectiveETag`) + `If-None-Match`/304 on the three effective mission reads (#821) | never read | available on the `_with_http_info` response; **not read** — only `Charter-Source-Fingerprint` is looked up (`:418-422`); Core sends no `If-None-Match` | n/a (a header, not a file key) |
| S2 riding the same branch: `level` removed from `EffectiveArtifact`/`EffectiveContextArtifact`; descriptor `"2.0"` | never read | no effect on the definition record; `render_complete` reads `kind`, `artifact_id`, `enforcement`, `pack_id`, `applies_through` (`:294-315`), not `level` | — |

The middle column is F3: **a routine client bump is enough to make Core record a lifecycle-bearing definition
without its lifecycle and run it on the built-in machine, with a valid record and no message.** The docstring of
`_contract_compatible` names this class of failure for a *mismatched* client; the same loss occurs inside
`_write_definition` with a *matched* one. *Class: confirmed limitation (projected by source reading).*

### 3.4 Where code would have to change to carry them (observation, not design)

1. **Pins**: `pyproject.toml:115` (`openkitty-charter-client==0.2.0rc7`), `uv.lock`, `pins/charter-service.source.yaml`,
   the guide's qualified-version paragraph (`docs/guides/how-to/governance/connect-to-a-charter-service.md:44-49`).
2. **The projection**: the record dict and `_step` in `charter_provider.py:349-367`, `:492-509`.
3. **The recorded representation — undecided.** The record is "the packs-contract layout Core's executor reads"
   (`charter_provider.py:152`). The wp04 answer is a *resolved* form: transitions expanded to single `from` states,
   an explicit `event: next`, `implicit: true` step transitions, each guard entry with its `source`, pack *names*
   on lifecycle and guards. The packs contract has an *authored* form only (a mission-type file with
   `work_package_lifecycle.lifecycle: <ref>`, a separate lifecycle file with `from: "*"`/lists, separate guard
   files). Writing the answer back as authored files loses `source`, `implicit` and the expansion and re-creates a
   reference Core cannot resolve; writing the resolved form means the record is no longer the layout path B/C
   supply. Nothing read here decides which. *Class: design uncertainty.*
4. **The loader**: `DEFINITION_FIELDS` / `STEP_FIELDS` (or the carried sets), the `MissionDefinition` and
   `DefinitionStep` dataclasses, `_Reader.definition`/`step`, and — if the lifecycle is a separate file — the `named`
   set that drives both `files` and `digest`.
5. **The record's file set and digest** (`freeze_definition`, `_digest`): §2.3.
6. **Provenance**: no field for an `ETag`; none for a per-artifact revision (§5.1).
7. **The ungoverned door**: §2.2.
8. **Guard implementations**: a `MissionGuard.implementedBy` of `asset:<id>` points at an asset whose descriptor and
   payload are separate reads Core does not call (§7).
9. **An obtain-time check**: Charter ADR-0089 d11 puts one on the receiver — "Whether the executor can run a guard
   is the executor's check, made when it obtains the definition, and fails closed there; the charter cannot make it"
   (`docs/adr/0089-…md:214-215` at `203b78a4`). Core has no place where such a check would run; the nearest is
   between `obtain_definition` and `freeze_definition` in `_require_supplied_definition`
   (`mission_creation.py:274-301`).

---

## 4. The loader

### 4.1 Accepted schema of a definition (one directory, `runtime/next/mission_definition.py`)

| Level | Acted on | Carried |
|---|---|---|
| Top (`DEFINITION_FIELDS`, `:98-111`) | `schema_version` (major must be `1`, `:92`, `:440-444`), `id` (must equal file stem `:447-448` and, for a supplied or recorded directory, its name `:495-500`), `title`, `description`, `content`, `steps` (≥1, `:450-451`), `on_demand_steps`, `requires_substantive_spec` (bool), `path_conventions` (mapping), `expected_output_artifacts` | `requirement_kinds` (`CARRIED_DEFINITION_FIELDS`, `:119`): "carried and checked" — each exactly `{prefix, term, coverage}`, prefix `[A-Z]{1,8}` unique, coverage in `gated|reported|untracked` (`:406-420`) |
| Step (`STEP_FIELDS`, `:113-115`) | `id` (unique across both lists, `:453-457`), `title`, `description`, `prompt_path` (file must exist inside the directory), `guidelines_path`, `role` (any value; unvalidated, `:432`), `expected_input_artifacts`, `expected_output_artifacts` | `substeps` (`CARRIED_STEP_FIELDS`, `:117`): a list of mappings, "kept as authored and not interpreted" |
| Artifact entry (`ARTIFACT_FIELDS`, `:125`) | `artifact_key`, `path_pattern`, `blocking` (bool), `artifact_class`, `template_path` (file must exist) | — |

The loaded object (`MissionDefinition`, `:216-236`) adds `root`, `files`, `digest` and `provenance`.

### 4.2 Refusal codes

| Code (`error_code`) | Raised for | Where |
|---|---|---|
| `MISSION_DEFINITION_INVALID` | base class; "A definition with no directory cannot be frozen" | `:130-133`, `:506` |
| `MISSION_DEFINITION_NOT_FOUND` | no directory; no `*.mission-type.yaml`; no supply at the path; a Mission that recorded none | `:136-137`, `:310-313`, `:571-574`, `:624`, `:635` |
| `MISSION_DEFINITION_MALFORMED` | unreadable YAML; more than one definition file; wrong type of a value; `steps` empty; a step id twice; id ≠ file name; bad `requirement_kinds`; unreadable archive; a definition at an archive's top level | `:140-141`, `:316`, `:327`, `:338-339`, `:448-456`, `:626`, `:632`, `:710-712` |
| `MISSION_DEFINITION_SCHEMA_UNSUPPORTED` | `schema_version` major other than `1` | `:144-145`, `:440-444` |
| `MISSION_DEFINITION_REFERENCE_INVALID` | a named file absent or outside the directory | `:148-151`, `:375-382` |
| `MISSION_DEFINITION_ID_MISMATCH` | id ≠ directory name; salvage of another type | `:154-157`, `:499`; `mission_type_record.py:150` |
| `MISSION_DEFINITION_UNSUPPORTED_FIELD` | any key outside the accepted sets, at top, step, artifact or requirement-kind level | `:160-163`, `:341-348` |
| `MISSION_DEFINITION_DUPLICATE` | an id supplied twice in one request, or already supplied | `:166-169`, `:810`, `:852-855` |
| `MISSION_DEFINITION_SUPPLY_UNSAFE` | symlink/hard link/device/FIFO/absolute/`..` member; symlinked `.kittify` | `:172-181`, `:651-652`, `:838-846` |

**Lifecycle content — verified at `fc3e5231`.** The module docstring (`:20-26`):

> The reader is closed-world (FR-013): available means executed. A definition may carry only the fields below; any
> other key, at the top level or on a step, is refused with ``MISSION_DEFINITION_UNSUPPORTED_FIELD`` naming it, never
> ignored. That includes a declared work-package lifecycle (``work_package_lifecycle``, ``work_package_moves``,
> ``completes_when``: the lifecycle stays Core's one configured lifecycle, C-005) and the retired decision-input keys

The mechanism (`:341-348`, called at `:445` for the top level, `:425` for a step, `:391` for an artifact entry):

```python
def closed(self, data: Mapping[str, Any], accepted: frozenset[str], where: str) -> None:
    """Refuse every key of ``data`` outside ``accepted``, naming each (FR-013)."""
    unsupported = sorted(str(key) for key in data if key not in accepted)
    if unsupported:
        ...
        raise MissionDefinitionUnsupportedFieldError(
            f"{self.path.name}: {where}: {named} is not a field this Core executes; the accepted fields are ..."
```

and a test pins `work_package_lifecycle` at top, step and on-demand-step level
(`tests/next/test_mission_definition.py:246-266`). So today, by key:

| Content | Result |
|---|---|
| top-level `work_package_lifecycle` (with or without `add_guards`) | `…_UNSUPPORTED_FIELD`, "the definition" |
| step `transitions`, `work_package_moves`, `completes_when`, `model_tier`, `guards`, `guard` | `…_UNSUPPORTED_FIELD`, "step '<id>'" |
| a lifecycle or guard *file* beside the definition (`lifecycles/…`, `guards/…`) | not read, not refused: "Files in the directory that the definition does not name are not read" (`:48`); copied by explicit supply, dropped at freeze (§2.3) |
| terminal states, `initial`, `outcome`, guard definitions | no place to write them in a mission-type file Core accepts; inside `work_package_lifecycle` they are refused with it |
| any other unknown key | `…_UNSUPPORTED_FIELD` |
| the same content arriving through Charter | not refused — dropped before the loader (§3.3) |

*Class: deliberate transition accommodation* (the docstring cites constraint C-005 of Saving Grace). Wayfinder's
observed-implementation row "refuses a definition that names a lifecycle"
(`docs/architecture/observed-implementation.md:215` at `a2c93a2`) holds at `fc3e5231` for the explicit door and for a
recorded copy; it does not hold for the governed door, where the outcome is loss, not refusal.

The reader runs on **every** read of a record (`frozen_definition`, `:545-556`, calls `load_mission_definition`), so
an invalid edit of a recorded copy is refused on each call, while a valid edit takes effect (§5.2).

### 4.3 The schema version says nothing about lifecycle content

**[OBS]** `contracts/packs/schemas/mission-type.schema.json` has `schema_version: {const: "1.0"}` at rc.7, at
`2caef3fc` and at `4cca5df5`, while the top-level key set gains `work_package_lifecycle` and the `Step` definition
gains `transitions`, `work_package_moves`, `completes_when` (`OnDemandStep`: the last two). `lifecycle.schema.json`
is also `const "1.0"` at all three while `State` gains `outcome`. Core's gate is
`schema.split(".")[0] != SUPPORTED_SCHEMA_MAJOR` (`mission_definition.py:441`). *Class: design uncertainty.* Today
the closed-world rule refuses these files anyway; the version number would not distinguish a definition that needs
lifecycle execution from one that does not if that rule were ever relaxed for these keys, and it does not let a
record say which reader semantics it was written for.

### 4.4 What PR #8446 changes (`f876d187`, merge-base `e854dca1`)

**[OBS]** In the loader: a docstring and comment change and the move of the coverage vocabulary and prefix pattern to
`src/kernel/requirement_kind_vocabulary.py` (`git diff e854dca1 origin/pr-8446 -- src/runtime/next/mission_definition.py`,
13 lines). No accepted-field set, no refusal and no dataclass changes; `charter_provider.py` and
`governance_provider.py` are untouched.

In consumers: a new `specify_cli/requirement_mapping/kinds.py` whose `RequirementKinds.for_mission(feature_dir)`
reads `frozen_definition(feature_dir).requirement_kinds`; the grammar, `finalize-tasks`, `map-requirements`, the
substantive-spec check, the `next` readiness guard (`runtime_bridge_guards.py`, `mission_type=` replaced by
`kinds=`) and the retrospective generator take kinds from it. A type that declares none has none ("nothing in
spec.md is a requirement ID"), with a notice; an unreadable record raises and is never read as "no kinds".

Relevance to this lens: it is the first case of a definition field going from *carried* to *acted on*, and the
interpretation is generic — keyed on declared data, with no Mission Type id. It shows the shape such a conversion
takes in this codebase (reader unchanged; one small owner module; consumers switched from a name to the object) and
that it touched 27 source files for one list of three-key entries.

---

## 5. Revision identity and continuity

### 5.1 Where a Mission remembers its definition

| Place | Tracked in git? | What it holds | Read for anything? |
|---|---|---|---|
| `kitty-specs/<mission>/mission-type/*` | yes (in the scaffold commit, `mission_creation_scaffold.py:216`) | the definition file and the files it names | every consumer in §6 |
| `…/mission-type/provenance.yaml` | yes | §2.1 fields | **no reader in `src/`** uses `MissionDefinition.provenance` or any of its keys (grep for `.provenance`, `governance_fingerprint`, `source_fingerprint`, `recorded_after_creation`: only writers and CLI help text). `record_is_complete` checks that the file exists (`mission_definition.py:526-532`) |
| `meta.json` | yes | `mission_type` (the id) only (`core/mission_creation_meta.py:41`) | id checks, e.g. `mission_loader/command.py:63-89` |
| `.kittify/runtime/runs/<run>/state.json` | **no** (`.gitignore:64`) | `template_path = "<abs path>/mission-type#<digest>"` (`runtime_bridge_io.py:515`), `template_hash` = hash of the run's *own* frozen step list (`_internal_runtime/engine.py:117-134`), `mission_key` | `template_hash` is compared with the run's own frozen file at acceptance (`runtime_bridge_io.py:700-701`); the `#<digest>` suffix is compared with nothing |
| `.kittify/runtime/runs/<run>/mission_template_frozen.yaml` | no | a second copy of the step order (`id, title, description, prompt, depends_on`) | the engine plans from it (`engine.py:287`) |
| step prompt text | — | "definition `<digest[:12]>`", recomputed on each render (`mission_definition.py:586`) | shown to the performer; not stored |
| `status.events.jsonl` (`StatusEvent`) | yes | no definition field (`status/models.py:506-548`); `policy_metadata` carries `lane_head`, `wp_window`, attestations | — |
| run events (`MissionRunStartedPayload`) | run dir, untracked | `run_id`, `mission_type`, `actor`, `mission_id`, `mission_slug`; `extra="forbid"` (`spec_kitty_events/mission_next.py:98-117` in 12.0.0) | — |
| `.kittify/charter/charter-service.json` | yes | `activation_id`, `revision`, `on_unavailable` | `revision` is printed by `doctor` (`_default_run_doctor.py:181`) and compared with nothing |

Identities Charter gives at obtain time, rc.7: activation id, activation `revision`, `governanceFingerprint`,
`Charter-Source-Fingerprint`, `packId`. wp04 adds the `EffectiveETag` on the effective mission reads. **[OBS]** That
tag is activation-wide and versioned by recipe: "It is an opaque digest that changes when the activation's revision
or a pack of its closure changes … The recipe carries a version, bumped whenever a read answers another body for the
same inputs (today v4 …), so a tag from an earlier version never matches"
(`contracts/charter/headers/EffectiveETag.yaml` at `4cca5df5`). It answers "has anything this read depends on
changed?", not "which definition is this?". `MissionWorkPackageLifecycle` and `MissionGuard` carry the holding pack's
**name** (`pack`) and no version or revision. So "the undertaking definition and referenced work-package lifecycle
definitions" recorded "when established" (Architect, 21 Dec, R3 §1.7.2) have, in the wp04 answer, one shared
identity (the activation's) and none of their own. Core's own `sha256` is the only *content* identity of a
definition anywhere in the chain. **[UNVERIFIED]** whether `Charter-Source-Fingerprint`'s inputs include
mission-type, step, lifecycle and guard files: its header description lists tactic, directive, styleguide,
toolguide and paradigm files and the graph inputs (`contracts/charter/headers/CharterSourceFingerprint.yaml`); the
implementation was not read. If they are not covered, Core's one-fingerprint consistency check (§3.2) does not
protect the definition reads from a concurrent pack edit. For the provider analyst.

### 5.2 The digest is written and not checked (F6)

**[OBS]** `sha256` is computed at load (`mission_definition.py:473`, `:476-481`) and written once (`:514`). Its other
uses: the prompt header (`:586`), the `template_path` suffix (`runtime_bridge_io.py:515`), `definition_digest` in the
`orchestrator-api` design context (`design/context.py:159`), and the `mission-type add --json` row. No code reads
`provenance.yaml`'s `sha256` and compares it with a recomputed value. The engine's drift check cannot fire for a
recorded definition: `existing_template_path` returns the path only if it exists (`engine.py:254-259`), and
`"…/mission-type#<digest>"` is not a file, so `plan_next` gets `live_template_path=None` and skips
`_check_template_drift` (`planner.py:68-80`, `:107-108`).

Crossroads found this at `e7ad884e` by running it. The code is unchanged at `fc3e5231`. **Commissioned fix:** none
found — no changelog fragment under `docs/changelog/unreleased/` (81 files) mentions a comparison; no issue number
in `src/` near these lines refers to one (#8334 and #8389 are the only references in the two seam files). Wayfinder
carries it as a handling direction, not a commission: Crossroads Q5, "Address when recording and adopting supplied
definitions. Preserve truthful provenance and distinguish authorised change from accidental/silent mutation. Exact
guarantee and evolution mechanics remain to be established" (`docs/plans/open-decisions.md:957` at `a2c93a2`).
*Class: confirmed limitation.* **[EXPL]** Crossroads' own counter-argument stands: the files are in git, so history
shows an edit, and a hard refusal on mismatch would also refuse a legitimate correction.

### 5.3 What `next` re-reads, and from where

| Fact | Source on each `next` | Asked of Charter? |
|---|---|---|
| Whether the project is governed | the pointer file (`governance_provider.py:172-189`) | no |
| Step order | the run's frozen template; the recorded definition only at run start (`runtime_bridge_io.py:503-515`, `:565`) | no |
| Step prompt, guidelines, title, blocking outputs, `code_producing`, kinds, conventions, templates | the recorded copy, re-parsed each call (`frozen_definition`) | no |
| Governance for the step about to be issued | Charter `getEffectiveActionContext(activation, mission_type, action)`, after a `getServiceInfo` handshake (`charter_provider.py:111-124`, `:271-276`) | **yes — the only question** |

"One consultation per operation" is `one_consultation_per_operation` (`governance_provider.py:196-212`), a
`ContextVar` cache keyed on `(mission_type, action)` that `decide_next_via_runtime` opens
(`runtime/next/runtime_bridge.py:1757`): the gate before the advance (`_dn_governance_gate`, `:1530-1563`) and the
prompt's governance section (`prompt_builder.py:410`) share one answer. The answer's `revision` and
`governance_fingerprint` are rendered into the prompt (`governance_provider.py:358-359`) and stored nowhere;
nothing compares them with the record's.

### 5.4 What "work in flight keeps its recorded definition unless an authorised decision moves it" would need in order to be checkable

Stated as what is absent, not as a design:

1. *A comparison.* The identity exists (`sha256`) and nothing compares it; "kept" is therefore unobservable (§5.2).
2. *The identity on the facts.* No lane transition or run event says which definition it was decided under (§5.1).
   Charter ADR-0089 leaves "the progression facts an executor records and how they reference the definition used"
   to the definition-driven execution undertaking (`docs/adr/0089-…md:230-233`). The Events payloads that would
   carry it are closed (`extra="forbid"`): hand-off to the Events lens.
3. *An identity for the referenced lifecycle.* None of its own in the wp04 answer (§5.1).
4. *A record of an authorised move, and a route to make one.* The only tool that writes a record refuses when one
   exists: "a recorded definition is never replaced" (`mission_type_record.py:169-173`). `provenance.yaml` has
   `recorded_after_creation` for salvage and no member for "moved from X to Y, by whom, when".
5. *Durable step position.* The run's position and its frozen step list are clone-local (`.gitignore:64`); Wayfinder
   holds this as the deferred entry "Who owns step position" (`docs/changelog/2026-12-22-crossroads-worklist-homes.md`).
   A lifecycle-bearing record adds a second thing whose "current" must survive a fresh clone; for work packages that
   is the tracked status log, for Mission-level transitions it is this untracked run.

*Class: deferred capability* — the ruling itself defers "mechanisms, compatibility mapping, representation and
implementation of a definition change" (R3 §1.7.2).

### 5.5 Live consultation is keyed on the recorded step id (F9)

**[OBS]** `next` asks about `action or step_id` of `ctx.mission_type` under the project's **current** activation
(`runtime_bridge.py:1553-1560`). Two provider answers turn into refusals: a mission type the activation no longer
puts in force (`charter_provider.py:274-275`, `CHARTER_MISSION_TYPE_NOT_IN_FORCE`), and any 4xx
(`:217-218`) — the contract answers `404 mission_type_not_found` or `action_not_found` for "an unknown mission type
or action … judged against the merged closure of the activation's packs"
(`contracts/charter/paths/activations_activationId_missionTypes_missionType_actions_action_context.yaml` at
`40c66b7e`). A provider refusal always refuses (`governance_provider.py:280-284`); `on_unavailable: report` does not
apply.

So an in-flight Mission whose recorded definition declares step `X` is blocked at `X` when the live activation's
definition of that type has no `X`, or the type was deselected — although its recorded definition is intact and the
ruling says adoption of updated governance "does not silently replace those recorded execution semantics". The
recorded semantics are not replaced; the Mission cannot proceed under them either. **Not executed.**
*Class: design uncertainty.* It becomes sharper with lifecycle provision, because step-enhancement guards
(`add_lifecycle_guards`) are served per activation and "live applicable guidance and recorded execution semantics
are distinct" (same ruling) — Core today has one key, the step id, joining the two.

### 5.6 Upgrade and migration

**[OBS]** `src/specify_cli/upgrade/in_flight.py`: a writing `upgrade` that crosses 4.0.0rc10 (`stop_applies`,
`:100-108`) stops while an unfinished Mission has no complete record, and offers `--in-flight wait|salvage`
(`:20-28`). "Complete" is file presence: one definition file and `provenance.yaml` (`record_is_complete`;
`record_names_are_complete` for a Mission on its branch, `:247-265`). No migration under
`src/specify_cli/upgrade/migrations/` or `src/specify_cli/migration/` reads or rewrites a `mission-type/` directory
(grep); `migration/backfill_mission_type.py:85-105` only reads one to mint `meta.json` `mission_type`.

Consequences, by reading: (a) a project already at ≥ rc10 passes later upgrades without any look at its records, so
a later release whose reader accepts or requires different content meets old records on the first `next`, where the
per-call validation refuses or accepts them; (b) records written by rc10 carry no lifecycle. Charter ADR-0089 d2:
"Absent means the mission has no work-package lifecycle … A client's built-in machine is an interim arrangement of
that client … not a contract default" (`docs/adr/0089-…md:114-117`). Those Missions have work packages under Core's
machine today. Whether an executor that reads the lifecycle from the record keeps the built-in machine for records
without one is not decided anywhere read here. *Class: design uncertainty.* The salvage route cannot help: such a
Mission already has a record, and a record is never replaced.

---

## 6. First consumers of the recorded definition (hand-off table)

Every reader of `kitty-specs/<mission>/mission-type/` content in `src/` at `fc3e5231` (grep over the loader's
public names and `FROZEN_DEFINITION_DIRNAME`). "Generic" = interprets declared data whatever the ids are.
"Name-keyed" = behaviour selected by a literal step id or type id.

| Consumer | Reads | Generic or name-keyed |
|---|---|---|
| `runtime/next/runtime_bridge_io.py:503-515` `_recorded_run_template` → `MissionDefinition.to_template()` (`mission_definition.py:281-304`) | step list and order; `id, title, description, prompt`; each step `depends_on=[previous]` | **generic, linear only.** This is the first point an executor reads the definition. `PromptStep` has `depends_on` (a DAG; `_internal_runtime/schema.py:211-229`, planner `:46-54`) and no slot for an event, a target other than "next ready step", a back-edge, `end`, or a guard |
| `runtime_bridge_io.py:518-529` `recorded_definition`; `decision.py:569-611` `_state_to_action` | whether the definition declares the step | generic for ordinary steps; **name-keyed**: `"implement"` (`:586-587`), `"review"` (`:592-596`), `"done"` → `accept` (`:600-601`) |
| `prompt_builder.py:100-131` `_build_template_prompt` + `render_step_prompt` (`mission_definition.py:583-594`) | title, description, prompt, guidelines, digest prefix | generic. For `implement`/`review` with a work package Core's own prompt replaces it (`prompt_builder.py:66`, `if action in ("implement", "review") and wp_id`) — **name-keyed** |
| `runtime_bridge_io.py:1259-1273` `gather_artifact_presence` → `runtime_bridge_cores.py:862-891` | `blocking_outputs(step_id)` | **generic** (declared blocking outputs); additive to the name-keyed table below |
| `runtime_bridge_cores.py:793-811` `STEP_GUARDS`, `:823-841` `GUARD_COVERS` | the step id only | **name-keyed**: 19 keys — `analyze, specify, plan, research, tasks, tasks_outline, tasks_packages, tasks_finalize, scoping, methodology, gathering, synthesis, output, discover, audit, design, generate, validate, publish` (the three `tasks_*` ids come from `:553`); the same count Crossroads reported at `e7ad884e` |
| `kernel/mission_runtime_shape.py:14-19` via `MissionDefinition.code_producing()` (`:251-253`), `recorded_code_producing` (`:559-575`); callers `runtime_bridge.py:242-253`, `runtime_bridge_io.py:541-549`, `review/gate_bindings.py:62-71`, `cli/commands/agent/tasks_parsing_validation.py:1188-1206`, `acceptance/non_wp_runtime.py:23-35` | the set of step ids | **name-keyed**: `"implement" in step_ids` turns on work-package iteration, worktrees, the pre-review gate, the WP acceptance path |
| `runtime_bridge_decision_mapping.py:63-73` | step id | **name-keyed**: `{"implement", "review"}` |
| `runtime_bridge.py:548-575`, `runtime_bridge_query.py:65`, `runtime_bridge_cores.py:1125` | step id | **name-keyed**: `tasks`, `accept`, `analyze`, `{"accept","done"}` |
| `cli/commands/agent/workflow_executor.py:862-871` `_mission_declares_analysis` | `definition.step("analyze")` | **name-keyed**: `analyze` |
| `acceptance/non_wp_runtime.py:58-99` | run's step ids, completed steps, blocking outputs | mixed: blocking outputs generic; `if "review" not in facts.step_ids` (`:80`) **name-keyed** |
| `acceptance/recorded_conventions.py:56-91` | `path_conventions`, mission-level outputs (required = blocking), per-step blocking outputs | **generic** |
| `acceptance/__init__.py:483-505` | presence/readability of the record | generic (refuses with the definition's code) |
| `core/worktree.py:48-71` | `artifact_patterns()` (literal file/dir patterns) | **generic** |
| `dossier/manifest.py:122-131`; `dossier/indexer.py:190` | expected artifacts per step, blocking flags; the record directory itself | **generic** |
| `design/context.py:100-160` | step ids as `action_sequence`, templates of mission-level outputs, required artifacts, `digest` | generic; the surrounding design API is closed to `specify`/`plan`/`tasks` stages (outside this lens) |
| `design/authoring.py:110-116` | `artifact_name(artifact_key)` | generic lookup; the keys asked for (`_MANIFEST_KEYS`) are Core's own |
| `cli/commands/agent/mission_check_prerequisites.py:446-452` | `requires_substantive_spec` | **generic** (one flag) |
| `cli/commands/agent/mission_setup_plan.py:550-558`, `:939` | `output_template("plan.md")` | **name-keyed on an artifact path** (`plan.md`) |
| `missions/_substantive.py:132-150`; `mission_creation_scaffold.py:263-266` | `spec_template()` = `output_template("spec.md")` | **name-keyed on an artifact path** (`spec.md`); at `fc3e5231` also the type id `research` (`_substantive.py:147`, `:175`), which #8446 replaces by declared kinds |
| `cli/commands/research.py:86-95`, `:306` | `definition.root / "templates" / <fixed names>` | **name-keyed** on four template file names (`:38-43`) |
| `runtime/resolver.py:49-61`, `runtime/show_origin.py:47` | files under `mission-type/<subdir>/` | generic file lookup |
| `mission_loader/command.py:58-89`; `cli/commands/mission_type.py:167` | `id`, presence; details for display | generic |
| `migration/backfill_mission_type.py:98-105` | `id` | generic |
| `analysis_inputs.py:177` | the directory, as an input whose change stales the analysis report | generic |
| PR #8446 only: `requirement_mapping/kinds.py` `RequirementKinds.for_mission` | `requirement_kinds` | **generic** |

Declared and read by no consumer at `fc3e5231`: `role`, `content`, `substeps`, blocking `expected_input_artifacts`
(only in `artifact_patterns()`/`artifact_name()`), `artifact_class`, `provenance` — confirmed by grep; unchanged
from Crossroads' trace at `e7ad884e`.

Hand-off points named for the other lenses: the Mission-level executor reads at `to_template()` and plans in
`_internal_runtime/planner.py`; the work-package machine is `status/wp_state.py` (reached through
`status/transitions.py:126-132` and `status/transition_pipeline.py`), which takes no definition at all; the lane
vocabulary of a status event is a closed enum shared with Events (`StatusEvent.from_lane/to_lane: Lane`,
`status/models.py:522-523`).

---

## 7. Guards and executable assets today

| Guard-like check | Where | Selected by |
|---|---|---|
| Declared blocking outputs of the step | `runtime_bridge_cores.py:862-866`, `:876-891` | **the definition** (`blocking: true`) |
| Step's own guard (a fixed file must exist; analysis currency; tasks composition; research/documentation event counts) | `STEP_GUARDS`, `:793-811` | **step id** |
| Work-package guard of `implement`/`review` | `:869-871` (`snapshot.wp_driven`) | **step id** `implement` present, then step id |
| Requirement-mapping readiness | `runtime_bridge_guards.py:264-357` | step id (tasks family); kinds by type id today, by declared kinds after #8446 |
| Lane-transition guards (actor, workspace, dependency, subtasks, evidence, reviewer approval, review result, review_ref, reason) | `status/wp_state.py` `guard_for` per state class (`:424`, `:454`, `:489`, `:534`, `:568`, `:605`) | **the lane pair, in code**; no definition input |
| Pre-review gate on `in_progress→for_review` | `review/gate_bindings.py:44`, `:74-98`; handler `review/gate_registry.py:126-132`; dispatched from `cli/commands/agent/tasks_move_task_gates.py:1020`, `:1238` | **a constant binding** + `code_producing` (step id `implement`); fail-open |
| Governance refusal before a step is handed on | `governance_provider.py:270-287` | the provider's answer |
| Owned-file evidence, review independence, approval bound | consolidation/acceptance (CLAUDE.md sections) | lane and topology, in code |

**Is there a mechanism that resolves a guard reference?**

(a) *To a built-in primitive.* **[OBS]** One exists in miniature: `GATE_REGISTRY: dict[str, GateHandler]` with
`get_gate_handler(name)`, which raises naming the unknown key and the registered ones
(`review/gate_registry.py:126-148`); a `GateBinding(on_transition, handler)` names a lane edge and a handler id
(`gate_bindings.py:35-44`). It holds exactly one id, `spec-kitty-pre-review`, and the binding is a module constant:
"Core keeps exactly that binding as a constant … This retention is interim: the lifecycle transfer (R-1) removes it"
(`gate_bindings.py:8-12`). `spec-kitty-pre-review` is also one of Charter's six closed `builtin:` ids
(`contracts/packs/schemas/guard.schema.json` at `40c66b7e`). The other five ids (`transition-context-complete`,
`dependency-ready`, `implementation-ready`, `review-approved`, `review-ref`) occur nowhere in `src/`
(grep); the logic they describe is inline in `wp_state.py` and not addressable by name. Nothing reads a guard
reference from a definition, because a definition cannot carry one (§4.2).

(b) *To a pack-supplied asset.* **[OBS]** None. Core calls no asset read of the Charter client (§3.2); `guard/1`,
`implemented_by`/`implementedBy` and `builtin:` (as a guard prefix) occur nowhere in `src/`; there is no runner that
passes a JSON object on stdin and reads an exit code 0/1/2 (Charter ADR-0054 d4).

**Trust, integrity, authorisation for pack-supplied executables: none exist in Core.** What the records say the
receiver must hold, against what is absent (identification only — not a design):

| Semantics named in a record | Source | State in Core |
|---|---|---|
| "The client enforces: running the guard in a sandbox (a read-only repository and no network unless `limits.network`), the timeout, the trust check (decision 7) and the verdict" | Charter ADR-0054 d4 (`docs/adr/0054-…md:127-128` at `203b78a4`) | absent |
| "asset-backed guards run only from packs the project explicitly trusts, and the project's activation file names them … a guard from any other pack is refused at load" | ADR-0054 d7 and open question 3 (`:161-164`, `:283-286`) | absent in Core; and `trust` does not occur in rc.7's `ActivationConfig` schemas, `guard.schema.json`, `Asset.yaml` or `AssetExecutable.yaml` (grep), so the mark has no contract member to read. The contract's `scenarios/trust/source-trust.feature` is headed "Decided, not built" |
| A closed runtime allowlist (`python`), `entry` one argv element, no shell | `contracts/charter/schemas/AssetExecutable.yaml` at `40c66b7e` | absent (nothing spawns) |
| "Registration, adoption, trust, authorisation and actual execution are conceptually distinct"; "truthfully distinguish unavailable, unauthorised, failed and passed" | Architect, 21 Dec (R3 §1.3.1) | no vocabulary for the four outcomes; the pre-review gate is fail-open |
| Checksums of shipped scripts in asset descriptions | Operator addition, same record | the rc.7 `Asset` schema has `id, mime, path, title?, executable?` — no digest member; the payload read carries an ETag (pack revision) |
| Indeterminate handling: `on_indeterminate`, `blocking` | ADR-0054 d7–d8; wp04 `MissionGuard.onIndeterminate`, `MissionGuardEntry.blocking` | absent |
| The executor's obtain-time "can I run this guard" check, failing closed | ADR-0089 d11 | absent (§3.4 item 9) |
| Where the executable bytes live once a Mission has recorded its definition (in the record? fetched at each evaluation? pinned by digest?) | not stated in any record read here | undecided; bears directly on §5 continuity |

*Class: deferred capability.* The 22 Dec ruling keeps it out of the current Charter Mission ("does not broaden the
current Mission into action execution, event emission or Core redesign") and says where to look first: "Existing
template, asset and guard artefact kinds provide the means … Recover these mechanisms before proposing new ones"
(`/home/user/wayfinder/docs/context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md:66-71`).
On the Core side the recoverable mechanism is the gate registry above.

---

## 8. Open Packs as supplied today, against Core's machine and Events' table

`packs/foundation/lifecycles/work-package.lifecycle.yaml` at `c29d6da3`: 9 states (`planned, claimed, in_progress,
for_review, in_review, approved, blocked, done✝, canceled✝`), `initial: planned`, no `outcome`, 13 authored
transitions expanding to 27 `(from, to)` pairs, no pair declared twice. Five guard files, each
`implemented_by: builtin:<same id>`. **No mission type references it** (R5 B5), and its pack descriptor is
`schema_version: '1.0'`, which the S2-based wp04 build refuses.

### 8.1 States

| Set | Members | Difference |
|---|---|---|
| Open Packs lifecycle | the 9 above | — |
| Core `wp_state.py` `_STATE_MAP` (`:798-810`) | those 9 + `genesis` + `uninitialized` | `genesis` (pre-finalize seed, `:351-374`), `uninitialized` (read sentinel, no edges, `:377-411`) |
| Events 12.0.0 `Lane` (`status.py:236-256`) | those 9 + `genesis` | `genesis`; plus `None` as a `from_lane` |

### 8.2 Edges (script output; Core by AST of `allowed_targets()`, Events by the literal `_ALLOWED_TRANSITIONS`, `status.py:605`)

| Comparison | Result |
|---|---|
| Core (29) − Open Packs (27) | `genesis→planned`, `genesis→canceled` |
| Open Packs − Core | ∅ |
| Events (30) − Core | `None→planned` |
| Core − Events | ∅ |
| Events − Open Packs | `None→planned`, `genesis→planned`, `genesis→canceled` |
| Open Packs − Events | ∅ |

So the authored file states exactly Core's display-lane graph; the only edges it lacks are the ones out of a state
it cannot name. Whether an authored lifecycle should have a pre-initial state is the question underneath: the
contract has one `initial` and Charter ADR-0089 d3 has a Work Package's lifecycle run "from its creation"; Core
creates a work package in `genesis` and seeds it to `planned` at `finalize-tasks`. Core's force path adds edges no
table lists (`check_transition`, `wp_state.py:244-310`): with actor and reason, any target but `genesis`, including
out of `done`/`canceled`; `for_review→in_progress` exists only that way and is in `REVIEW_REF_REQUIRED_EDGES`
(`:61-67`). The lifecycle declares no force; Charter ADR-0050 d20 leaves forcing to the client.

### 8.3 Guards, edge by edge (unforced)

| Edge | Open Packs event → guards | Core `guard_for` at `fc3e5231` | Match? |
|---|---|---|---|
| planned→claimed | `claim` → `dependency-ready` | actor present; refuse only when `dependency_ready is False` (fail-open on `None`) (`:424-434`) | partly: actor check undeclared (the file says so: `transition-context-complete` not declared); polarity differs from the guard's prose ("When the declared dependencies cannot be read, the move is refused") |
| claimed→in_progress | `start` → `dependency-ready` | workspace context present; same dependency rule (`:454-461`) | partly (workspace undeclared) |
| blocked→in_progress | `start` → none | none | yes — and this is the route Clockwork reported bypasses the dependency refusal (Core #8382) |
| in_progress→for_review | (`next`) → `implementation-ready`, `spec-kitty-pre-review` | `subtasks_complete is True` and `implementation_evidence_present is True` (`:497-508`); the pre-review gate is separate, fail-open, code-producing Missions only (§7) | yes in intent; `spec-kitty-pre-review` declares `on_indeterminate: pass` |
| in_progress→approved | `approve` → `review-approved` | `_check_reviewer_approval` (evidence.review reviewer, reference, verdict `approved`) (`:509-510`, `:692-707`) | yes |
| in_progress→planned | `reset` → **none** | non-blank `reason` (`:511-514`) | **Core guards, file does not** |
| for_review→in_review | `start_review` → **none** | actor present (`:534-539`); the conflict check always allows (`:724-741`) | **Core guards, file does not** |
| in_review→approved, →done | `approve`/`complete` → `review-approved` | review result present and well-formed, approval, consistency (`:568-577`) | name matches, meaning differs from the in_progress/approved use |
| in_review→in_progress | `changes_requested` → `review-ref` | review result + consistency; `review_ref`, if given, must equal the result's reference (`:764-774`) | **different condition under the same name** |
| in_review→planned | `reset` → **none** | review result + consistency | **Core guards, file does not** |
| in_review→blocked, →canceled | `block`/`cancel` → **none** | review result + consistency ("ALL outbound transitions from in_review require ReviewResult", `:569`) | **Core guards, file does not** (2 edges) |
| approved→done | `complete` → `review-approved` | `_check_reviewer_approval` (`:605-607`) | yes |
| approved→in_progress, →planned | `changes_requested`/`reset` → `review-ref` | non-blank `review_ref` (`:608-611`) | yes |
| the other 11 edges to `blocked`/`canceled` | none | none | yes |

Totals: Core guards **15** of the 27 edges, the file **10**; the five the file omits are `in_progress→planned`,
`for_review→in_review`, and `in_review→{planned, blocked, canceled}`. This reproduces, at `fc3e5231`, what
Crossroads' X-A found on `e7ad884e` (`supplying-side.md:449-462`), including its point that one guard id means
different checks on different edges. The file's own description concedes the actor/workspace/reason and
review-result gaps.

**Guard ids named vs logic that exists.** Named by the file: `dependency-ready`, `implementation-ready`,
`review-approved`, `review-ref`, `spec-kitty-pre-review` (5 of Charter's closed 6; `transition-context-complete`
has no guard file and no use). In Core: the logic for all of them exists as inline branches of `guard_for`; only
`spec-kitty-pre-review` exists as a named, registered handler (§7). So "software delivery stated as a definition"
matches the incumbent machine's **edges** exactly and its **guards** only in part, and Core could not today look any
of the first four ids up.

---

## 9. In order: what stands between the contract and Core using it

Observed obstacles at this seam only, in the order a definition would meet them. None is a recommendation.

| Stage | Obstacle today | Class |
|---|---|---|
| Release | The read exists on an unmerged WIP branch on a `-SNAPSHOT` contract with S2's descriptor `"2.0"`; Open Packs v0.3.0 is descriptor `'1.0'` and references no lifecycle | (R5; provider side) |
| Handshake | exact version; SNAPSHOT never compatible (§3.1) | deliberate accommodation |
| Projection | fixed allow-list; silent loss after a client bump (§3.3) | confirmed limitation |
| Representation | no decided recorded form for a resolved lifecycle + guards (§3.4 item 3) | design uncertainty |
| Explicit supply | one mission-type directory; no resolver without Charter (§2.2) | design uncertainty |
| Loader | lifecycle keys refused by name (§4.2); schema version silent (§4.3) | deliberate accommodation; design uncertainty |
| Record | named files only; digest covers them only; provenance has no ETag or per-artifact revision (§2.3, §5.1) | confirmed limitation |
| Guard implementations | no built-in id lookup beyond one; no asset acquisition; no trust/integrity/authority semantics; no obtain-time runnable check (§7) | deferred capability |
| Identity & continuity | digest unchecked; no reference on facts; no authorised-move record; live consultation keyed on step id (§5) | confirmed limitation / deferred capability / design uncertainty |
| First read | `to_template()` projects a linear chain onto a DAG-of-`depends_on` engine; no slot for events, guards, back-edges, `end` (§6) | hand-off to the executor lens |
| WP machine | `wp_state.py` takes no definition; lane enum closed and shared with Events (§6, §8) | hand-off to the executor and Events lenses |
| In-flight | rc10 records have no lifecycle; upgrade does not look at records (§5.6) | design uncertainty |

**[IDEA]s, kept apart and deliberately thin** (each needs the Architect's or Operator's ruling before it is anything
more): a completeness assertion at the governed seam so that a served member the projection does not carry is a
named refusal, not a loss (the cheapest protection against F3, and independent of any lifecycle design); recording
the wp04 `ETag` beside the existing fingerprints; comparing the recorded `sha256` on read and *reporting* a
difference rather than refusing (meets Crossroads' objection); treating `GATE_REGISTRY` as the place a `builtin:`
id resolves. None of these was tried.

---

## 10. Staleness, limits, not verified

- **Depends on a moving branch (may be stale within days):** every statement about `workPackageLifecycle`,
  `guards`, step `transitions`/`workPackageMoves`/`completesWhen`, `MissionGuard*`, the `ETag` on the effective
  mission reads, and S2's removal of `level` — all read at `wp04/lifecycle-reads` `4cca5df5` (commit subjects are
  `wip(...)`; unchanged on the remote at the time of this report, by `git ls-remote`). §3.3, §3.4 item 3, §5.1's
  ETag and per-artifact-revision observations, and F3/F5 rest on it. The #845 head `2caef3fc` carries the pack
  schemas only.
- **Does not depend on it:** §2, §3.1, §3.2, §4.1–4.2, §5.2–5.6, §6, §7 (Core `fc3e5231`, Charter rc.7), §8.
- **PR #8446** is in review; §4.4 and the last row of §6 describe its head `f876d187`, whose merge-base is 55 commits
  behind `fc3e5231` (`git log e854dca1..fc3e5231`; 31 files under `src/` differ between the two).
- **Not executed:** everything. In particular F3 (silent loss after a client bump), F9 (a blocked in-flight Mission
  after an activation change), the unnamed-template consequence in §2.3 and the empty-prompt-file case in §3.2 are
  readings of code paths, not observations of behaviour.
- **Not established:** what `Charter-Source-Fingerprint` digests (§5.1); whether wp04 builds or passes its suite
  (R5); how the Charter client names its version for a SNAPSHOT build; the Events side of recording a non-incumbent
  state id (Events lens); the executor's interior (executor lens).
- **Not read:** Core's tests beyond the three files cited; `status/transition_pipeline.py` beyond its entry;
  `tasks_move_task_gates.py` beyond the two dispatch lines; Charter's service implementation.
- **Side effects of this analysis:** two new files under the session scratchpad (this report and the script, plus
  the script's extracted copy of `wp_state.py`); one `git ls-remote`. No repository, branch, working tree or remote
  was changed.
