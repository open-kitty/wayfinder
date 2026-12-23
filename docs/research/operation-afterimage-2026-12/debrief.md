---
okf_version: "0.2"
title: "Operation Afterimage: the debrief"
description: "The remaining governance and provisioning mechanisms in Core at f4038660: reachability, ownership, retain, transfer or retire, R1 to R5 with guarantees, and limits."
doc_status: draft
updated: 2026-12-23T00:00:00Z
type: Context
kind: Reference
tags: [research, afterimage, core, governance, provisioning, mission-type, retirement, saving-grace]
related:
  - research/operation-afterimage-2026-12
  - research/operation-afterimage-2026-12/commission
  - research/operation-afterimage-2026-12/evidence
  - adr/0007-core-executes-work-and-consumes-established-governance
  - context/architect-direction-2026-12-22-charter-supplies-the-definition
  - plans/open-decisions
  - research/operation-ancestral-debt-2026-12
  - research/operation-crossroads-2026-12
audience:
  - profile: architect
    guidance_text: An inventory of what Core still holds in the place of Charter or of the operator, judged against ADR-0007 and the direction of 22 December 2026, with the questions it leaves to you. Nothing here decides them.
  - profile: kitty-maintainer
    guidance_text: Where each remaining mechanism lives, who reaches it, and an ordered retirement proposal with the behaviour each step must keep. It authorises no implementation.
---

# Operation Afterimage: the debrief

*Research evidence and advice, 23 December 2026. Not architecture, not
guidance and not a decision. One research session, working as a governed
Op (`01MAH1K2B5VRBSBWS149BVTWBC`, profile `researcher-robbie`) on the
released Spec Kitty 4.0.0rc9, commissioned by the Operator as relayed by
the Root Dispatcher ([the commission](./commission.md)). Six delegates it
started read and ran Core. They were separate from it but not independent
of it: same commission, same harness, same model family. Nothing in Core
was changed.*

Evidence from Core is cited at the baseline commit
[`f40386603b26`](https://github.com/open-kitty/spec-kitty/tree/f40386603b26ee389f828eeb54391cec5fbcff89)
of `open-kitty/spec-kitty` and is evidence, not intended architecture.
Paths without a repository are under that commit's `src/`. Finding
identifiers (A-03, C-09, …) refer to the delegates' tables in the
[evidence](./evidence/README.md). Throughout, **observed** marks what was
read or run, **reading** marks this session's interpretation, and
**unverified** marks what was not checked.

## 1. Baseline and scope

**Baseline.** `open-kitty/spec-kitty` `main` at
`f40386603b26ee389f828eeb54391cec5fbcff89`, the last commit of pull request
#8478 (Charter interim rc.8 adoption), merged on 23 December 2026 at 08:14
UTC. The commission required the investigation to start only after that
merge. The product under test reports `4.0.0rc10`.

**The question.** "Which responsibilities, mechanisms and artefacts
associated with incumbent governance or Charter-owned provisioning remain in
Core, and which of them still serve a legitimate architectural purpose?"

**What was examined.** Five lenses, and an opposed lens arguing for
retention:

| Lens | Profile | Scope |
|---|---|---|
| A | researcher-robbie | Provision, discovery, selection and validation of Mission Type definitions |
| B | architect-alphonso | Bundled content and native delivery: command shells, skills, templates, `AGENTS.md` |
| C | debugger-debbie | Local governance decisions, policy resolution, competing sources of authority, the provider seam |
| D | researcher-robbie | Fresh installation, bootstrap, upgrade, migrations and the built wheel |
| E | reviewer-renata | Dormant entry points, indirect dependencies, tests and agent-governing text |
| F | architect-alphonso | **Opposed**: the strongest case for retaining every item A to E called superseded, and a challenge to what they called legitimate |

**How it was run.** Lens D built the wheel at the baseline, installed it in
a clean virtual environment with an isolated `HOME`, and ran a fresh `init`
and an upgrade of a project made by the released rc9. Lenses A, B, C and E
ran the checkout's `.venv` (rc10) in throwaway projects with an isolated
`HOME`. The coordinator re-ran or re-read the findings this debrief rests
on (§7 lists which).

**Settled reference points, tested rather than re-opened.**

- ADR-0007 D-1, D-1a, D-3, I-1 to I-3.
- The Architect's direction of 22 December 2026: "the core's copy needs to
  be removed, the charter is to supply the definition"
  ([source record](../../context/architect-direction-2026-12-22-charter-supplies-the-definition.md)).
  The Operator's clarification, as relayed: "Core's copy" means Core's own
  maintained catalogue and provision of definitions, not the definition an
  undertaking recorded.
- Core #8458: the ungoverned path is an explicitly supplied definition,
  never an implicit fallback.
- Core #8470 stays an open Undertaking II question.
- Pack content comes from Open Packs; Core holds only pins.

**Reused rather than redone**, on the input of the lab of [the Architect's delegate], as relayed:
Operation Saving Grace's record; the research of
[Operation Ancestral Debt](../operation-ancestral-debt-2026-12/README.md),
the [Clockwork follow-up](../operation-clockwork-follow-up-2026-12/README.md)
and [Operation Crossroads](../operation-crossroads-2026-12/README.md); and
Core issues #8446, #8447, #8462, #8463, #8464, #8470 and #8481. Test-gate
retirement belongs to Operation Shattered Glass (Core #8399, merged #8459,
its open pull requests) and is not re-proposed.

## 2. Headline

**The large liability the commission feared does not exist at the
baseline.** Observed:

- the built wheel ships CLI code, Core's own skills and `_pins/`; it ships
  no Mission Type, profile, doctrine, glossary or pack (D-09);
- a fresh `init` supplies no Mission Type and writes no
  `mission_type_activations` (D, run J1);
- `agent mission create` with nothing supplied refuses
  `MISSION_DEFINITION_NOT_FOUND` and writes nothing (A, run R1), so #8458's
  "never an implicit fallback" holds;
- the rc9 → rc10 upgrade removes rc9's 52 profile copies and the retired
  charter skills, and prints the incumbent-paths notice (D, run J2);
- the provider seam keeps absent, responding and unavailable apart, and only
  `.kittify/charter/charter-service.json` decides "governed" (C-01);
- the invocation router, the profile catalogue, `charter_packs` and the
  overrides tier (except `workflows/`) no longer exist (C-06, C-23).

**What remains is small, concrete and mostly dormant**, in five groups
(§3): Core still selecting a Mission Type itself; local definition surfaces
reachable in governed projects; dependence on rc9's catalogue layout;
shipped text that presents incumbent or this repository's own governance as
live; and dead mechanisms with no reader.

## 3. The remaining mechanisms

Each row gives the item, where it is, who reaches it, its architectural
owner under ADR-0007 D-1's five responsibilities (1 authoring, 2 offering
and distribution, 3 establishment, selection and applicability, 4
operational interpretation and execution, 5 native delivery), and the
recommendation: **retain**, **transfer** (the responsibility belongs
elsewhere and its realisation should move there) or **retire** (the
purpose has gone).

### 3.1 Core selects a Mission Type on the operator's behalf

| ID | Item | Where | Reached by | Owner | Recommendation |
|---|---|---|---|---|---|
| A-03 | `mission or "software-dev"`: create without `--mission-type` selects `software-dev` | `core/mission_creation.py:703`, `core/mission_creation_meta.py:165` | Every `agent mission create`, `specify` and `orchestrator-api specify` without a type. Observed: A R2 created a software-dev Mission with no type named; A R1's refusal named a type the operator never chose | 3 (Charter), or the operator's explicit choice | **Retire**, subject to Q1 |
| B-14 | `MISSION_CHOICES`, `DEFAULT_MISSION_KEY = "software-dev"` | `core/config.py:38-43`; read at `cli/commands/research.py:297` | `spec-kitty research` display | none (a type-id table) | **Retire** |
| A-17 | Every Decision Moment event stamped `mission_type="software-dev"`, whatever the Mission's type | `decisions/emit.py:66`, payload `:234-241` | Every interview, including `orchestrator-api interview-record` | 4 (recording), wrongly fed | **Retire the literal**: read the recorded type. Wrong recorded data, not only residue |
| A-17, B-15 | `_DEFAULT_MISSION_TYPE = "software-dev"` labels | `dossier/rebaseline.py:71`, `cli/commands/reconcile.py:77`, `core/mission_creation_decisions.py:68` | Dossier and reconcile labels (not hashed); duplicate-Mission check | none | **Retire**: recorded type or none |

Observed and contrary to Core #8447: the two `_DEFAULT_MISSION_TYPE`
constants that issue names (in `prompt_builder` and the second in
`agent/workflow_executor.py`) were removed by `1c79060f`, an ancestor of the
baseline. The three above are not listed there. The transitional type-id
keyings documented in code and in `upgrade-to-4-0.md` (documentation seed,
research deliverables and the like; A-18, B-16) are #8447's family and
Undertaking II's, and are not repeated here.

### 3.2 Local definition surfaces reachable in a governed project

| ID | Item | Where | Reached by | Owner | Recommendation |
|---|---|---|---|---|---|
| A-09 | `orchestrator-api design-context --mission-type X` reads the definition from `.kittify/mission-types/` before creation and never asks the provider | `design/context.py:116-134` | External orchestrators designing a Mission before it exists. In a governed project with a stale local copy, they design against a definition other than the one `create` records; with none, they are refused although Charter has the type in force | 3 (Charter) for the definition; 4 for the read | **Transfer** the governed arm to the provider; keep the ungoverned arm. Read only, not run |
| C-09 | `mission-type record` and `--amend-requirement-kinds` never consult the provider. Observed (C run R10): in a governed project with `on_unavailable: refuse` and an unreachable provider, `record` wrote a local definition into an in-flight Mission, exit 0 | `cli/commands/mission_type_record.py` (no provider reference; re-checked) | Salvaging a Mission created before 4.0.0 in a governed project | 3 (Charter) in a governed project | **Transfer** to the provider or refuse, subject to Q6. #8446 covers the command; the governed bypass is new |
| A-08, B-01 | `mission-type list`, `show` and `add` offer only the local store. Observed (F): in a governed project `list` shows nothing, so the `specify` command shell stops the agent and tells the user to `mission-type add`; `create` then ignores what was added | `cli/commands/mission_type.py:185-210`; `assets/commands/specify.md:28-31` | Every governed project at its first Mission | 2 (Charter) for offering | **Transfer** the governed answer to the provider; keep the ungoverned store, subject to Q6 |

**Distinguishing three things (the dispatcher's instruction for R2).** The
governed seam has three situations that must not be confused, and a fourth
thing that is not a situation of the seam at all:

1. **Governed definition consumption.** The pointer names an activation and
   the provider answers. The definition comes from Charter and is recorded
   at creation (I-1). Observed: `create` does this, re-laying the served
   definition into a scratch directory, validating it closed-world and
   freezing it with provenance, with no cache (A-06).
2. **Governed, provider unavailable.** The pointer names an activation and
   the provider cannot answer. Core reports it, and continues or refuses
   according to the obligation and the operation (D-3); `on_unavailable:
   report` is the transitional 4.0.0 arrangement (Core #8462, Wayfinder
   #83). **Unavailability does not turn a governed project into an
   ungoverned one.** A local definition is never the answer in this
   situation: `create` already says "A local definition is not used in its
   place" (`core/governance_provider.py:313-318`).
3. **Ungoverned.** No pointer. The operator supplies definitions explicitly
   (D-1a), and Core runs them as standalone execution.
4. **Standalone execution of an explicitly supplied definition** is the
   ungoverned project's route, situation 3. It is legitimate there and
   nowhere else.

**Reading.** The items in 3.2 are local definition surfaces that keep
working when the project is governed, whether or not the provider is
available. Provider availability must not legitimise a competing local
source of governance authority, and these surfaces currently need no
availability at all. In a governed project each should either obtain its
answer through the provider (situation 1) or refuse or report as the seam
does (situation 2). The ungoverned store and its commands stay (situation
3).

### 3.3 Dependence on rc9's catalogue layout

| ID | Item | Where | Reached by | Owner | Recommendation |
|---|---|---|---|---|---|
| B-11, D-01, E-02 | `_has_global_runtime()` probes `~/.kittify/missions/`, which only rc9 and earlier wrote. Observed (D, J6 against J1): with an rc9 home, rc10 `init` skips writing `.kittify/AGENTS.md`. Its docstring still cites the "4-tier resolver" | `cli/commands/init.py:435-456, 460-468, 1469, 1789` | Every package-mode `init` on a machine that once ran rc9 | none | **Retire** |
| A-15, D-14 | `activate_mission`: a deprecated no-op passed into `init` and never used | `src/specify_cli/__init__.py:66-86, 241`; `init.py:1968` | `init` | none | **Retire** (touches `__init__.py`: version bump and changelog fragment) |
| A-13 | `FileManifest` and `verify-setup` file integrity read `.kittify/missions/<type>/`; vacuous on 4.0 projects. Observed (A R7): `total_expected: 0` | `manifest.py:22-58`, `verify_enhanced.py:89`, `diagnostics/project.py:110` | `verify-setup` | 4, built on the retired layout | **Retire**, or derive from the recorded definition |
| A-14, D-15 | `agent config` branch copying `.kittify/missions/software-dev/command-templates/`. Observed: unreachable for every known agent key | `cli/commands/agent/config.py:323-346, 438` | none | none | **Retire** |
| B-12 | `agent status doctor` flags the `.kittify/AGENTS.md` that a fresh init has just written as a stale shared asset (false positive; the help text is #8464) | `runtime/doctor.py:29-52` | `agent status doctor` on any project | none | **Retire** the check |

### 3.4 Shipped text that presents incumbent or this repository's governance as live

| ID | Item | Where | Reached by | Owner | Recommendation |
|---|---|---|---|---|---|
| B-08, C-10, D-03, E-03 | The `AGENTS.md` scaffold tells agents to commit `.kittify/missions/` ("Mission definitions") and `.kittify/charter/charter.md` ("Project charter"), and carries the `spec-kitty-saas` Docker policy | `assets/templates/AGENTS.md:145-147, 192-193` (re-checked) | Every fresh `init` | 5 (native delivery), carrying text of 1 | **Retire** those passages, subject to Q10 |
| C-11 | "Authority references: project glossary `docs/context/`; architecture ADRs `docs/adr/`" in every implement and review prompt: this repository's own layout, offered to every project as authority | `src/runtime/next/prompt_builder.py:152` (re-checked) | Every work-package prompt from `next` | 5, carrying a competing claim of authority | **Retire** |
| B-06 | The `spec-kitty-mission-review` skill ships this repository's own release gates (`cd <spec-kitty-repo>`, the EXPERIMENTAL end-to-end repository) | `assets/skills/spec-kitty-mission-review/SKILL.md:524-690` (re-checked) | Every project with the skill installed | This repository's governance (1, 3) | **Transfer** to this repository's own governance, after #8410 gives it a Charter route, or to a repository-local skill first |
| B-10 | Local-mode `init` copies this repository's `.kittify/memory/` (7 files, byte-identical) into the user's project | `template/manager.py:130-137` (re-checked) | `init` from a checkout | none | **Retire** the copy; keep the backup at `:136` |
| B-03, B-04, B-05, B-07, C-07, C-18, C-20, E-20 | Stale skill and help text: "Built-In Types", research guidance keyed on type ids, `packs/built-in` paths, a `.kittify/missions` retrospective path, "profile resolved through a registry", "repo_root still owns governance" | listed in B and C | Agents reading the skills | 5 | **Retire** (edit text) |

### 3.5 Dead mechanisms

| ID | Item | Where | Recommendation |
|---|---|---|---|
| B-13 | `prepare_command_templates`, `generate_agent_assets`: a Mission-Type command-template overlay with no caller | `template/asset_generator.py:37-116`; re-exported in `template/__init__.py` | **Retire** (version bump: `__init__.py`) |
| B-09 | A divergent duplicate `src/specify_cli/templates/`; only two slow packaging tests read it | `src/specify_cli/templates/` | **Retire**; the tests are Shattered Glass's |
| B-20 | `mission-tracer-files` templates, never delivered | `assets/templates/mission-tracer-files/` | **Retire** |
| C-19, E-11, D-08 | `SPEC_KITTY_PACKS_ROOT` still in the asset-source fingerprint; `doctor env-file` still lists `SPEC_KITTY_ORG_TOKEN` and `_AUTH_HEADER`. The shipped migration `m_3_2_8_provision_kitty_env` is not edited (DIRECTIVE_044). Already recorded as Evolutionary Bridge F2 | `runtime/asset_preparation.py:133` (re-checked); `cli/commands/_env_file_doctor.py:41, 67, 172` | **Retire** outside the shipped migration |
| E-04, E-05, C-12 | Retrospective permission and precedence flags read nowhere; `PolicyResolutionError` caught but no longer raisable; its deprecation link points to a missing page | `retrospective/policy.py:41, 74-78, 165-200`; catch at `runtime_bridge_retrospective.py:203` | **Retire** the flags and the dead path; keep the schema literals (§4) |
| C-17, E-06 | `agent decision open --flow charter` still accepted as input | `decisions/models.py:40`; `cli/commands/decision.py:453` | **Retire** as input; keep as a readable value |
| E-10 | `runs_first`, `structural_detect` and `reselect_when_recorded` hooks: no implementer among 28 migrations | `upgrade/migrations/base.py:105-116, 212-242`; `registry.py` | **Retire** the ClassVar and reselection |
| E-13 | `toml`, `tomli-w`, `cryptography`: no import anywhere in `src/` (re-checked) | `pyproject.toml:82-83, 87` | **Retire** |
| E-12, D-10 | The wheel ships `specify_cli/.contextive/*.yml`, including a `governance.yml` of removed terms; no runtime reader | wheel listing (D) | **Retire** from the wheel; the contributor tooling stays |
| E-08 | State-surface rows owned by deleted modules (`charter_lint_report`, `charter/_io`) | `state/contract.py:259-275` | **Retain as `legacy`**, as the sync row already is (F) |
| A-07, A-24, D-12, D-13, E-18, E-19, B-23, C-14 | Comments and docstrings citing deleted code as live; Core's `AGENTS.md` (= `CLAUDE.md`) still names Charter rc.7 and client 0.2.0rc7 where the baseline pins rc.8 | listed in A, D and E | Text; Forward Bearings C4 owns the rewrite |

## 4. What is legitimate, and why

| Capability | Where | Justification |
|---|---|---|
| Closed-world definition reader (A-01) | `runtime/next/mission_definition.py:95-130, 347-355, 445-481` | **Admissibility, not a validation authority.** It refuses only what the executor cannot act on (FR-013; observed: A R4 refused `work_package_lifecycle`), and checks file containment. It judges no authoring quality, cross-pack reference or applicability. Removing it would let unexecuted fields pass silently. Borderline: the requirement-kind check (A-02) restates Charter ADR-0092's vocabulary, a coupling for the contract owner |
| The operator-supplied store `.kittify/mission-types/`, `init --mission-type`, `mission-type add`, the duplicate refusal (A-04, A-05) | `mission_definition.py:491-499, 808-861` | D-1a explicit supply. Filled only from sources the operator names; nothing shipped or fetched into it; no layering; a duplicate identifier refused (observed: A R3). Not a Core-maintained catalogue. Its governed-mode exposure is §3.2 |
| The recorded definition with provenance; the Charter-served definition re-laid out at creation (A-06) | `core/charter_provider.py:323-376, 459-510`; `core/mission_creation.py:283-301` | I-1. A scratch directory only, no cache, no reuse; a non-answer refuses. A sub-point is open (Q5) |
| The provider seam and thin reads (C-01 to C-05, C-22) | `core/governance_provider.py:172-287`; `cli/commands/charter.py:80-105`; `cli/commands/agent/profile.py:84-105`; `cli/commands/session_start.py` | D-3; one consultation per operation; nothing local returned |
| Record-only `dispatch`, a stated profile recorded as unverified (C-06) | `invocation/` | Saving Grace R-7, FR-015 |
| The interim pre-review gate (C-14) | `review/gate_bindings.py` | Saving Grace FR-016 under R-1, interim |
| The `policy:` configuration (C-16) | `policy/config.py:125-190` | Execution admissibility (responsibility 4). **Unverified** whether Charter has a counterpart |
| `project.path_conventions` precedence (A-12, C-15) | `config/path_conventions.py` | A recorded transitional exception (Operator, 21 December 2026). The name `_layered_…` is stale |
| `mission run`, `kernel.mission_type_key` (A-22, A-25) | `mission_loader/command.py:58-108` | Run the recorded copy only; no discovery tiers; no default |
| Migrations: removal of pack-rendered copies (D-06), the incumbent-paths notice (FR-008), the in-flight stop (FR-009), the ledger seed (D-12), `backfill-mission-type` (A-23) | `upgrade/` | Demonstrably necessary migration behaviour. Two defects in it (§6) |
| The `missions` and `memory` members of `_OPERATOR_AUTHORED_SUBTREES`; the memory backup | `cli/commands/init.py:477, 524-577`; `template/manager.py:136` | **Kept on the opposed lens's case (strong):** they back up hand-written content that `init` deleted before rc5 (Core #4759). Keep them when the probe goes |
| The retrospective schema's kind literals (doctrine, DRG, glossary) | `retrospective/schema.py` | **Kept on the opposed lens's case (strong):** the models are `extra="forbid"` and validated strictly (`retrospective/reader.py:423`), so narrowing them breaks reading rc8 and rc9 records |
| The `origin="pack"` reader in the skill manifest (E-09) | `skills/manifest.py:21, 43-45` | Reading older manifests (opposed lens, strong) |
| Core's own skills and command shells (B-01, B-17, B-19, B-21) | `assets/` | Saving Grace FR-011 and FR-018; responsibility 5. Observed and contrary to suspicion: the skill catalogue no longer projects pack skills |
| Service pins (D-11) | `pins/charter-service.source.yaml`, `pins/read-service.source.yaml` | "Core holds only pins". The pins README's "never fetches" is inaccurate: `spec-kitty service fetch --service charter-service` downloads the jar |
| The test pin of Open Packs definitions (E-22) | `tests/_support/mission_definition.py` | A test fact; no reader in `src/` |

## 5. The proposed retirement sequence

Five slices, ordered from the most consequential to the least effort. None
needs a compatibility layer, replacement abstraction or new assurance
gate; none touches Shattered Glass's territory. Each check is behavioural,
at the public entry point.

| Slice | Contents | Depends on | Consequence | Guarantees that must survive | Check |
|---|---|---|---|---|---|
| **R1** Core stops selecting a Mission Type | §3.1: the `or "software-dev"` defaults, `MISSION_CHOICES` and `DEFAULT_MISSION_KEY`, the `_DEFAULT_MISSION_TYPE` labels; `decisions/emit` reads the recorded type; the shells and skills that omit `--mission-type` updated | **Q1** | A CLI contract change: create without a type refuses. Changelog fragment; a version bump where `__init__.py` is touched | Explicit supply works unchanged (D-1a). Nothing is written on refusal. A governed project's type comes from Charter. Recorded data is truthful | `agent mission create x --json` without a type refuses with a selection-specific code, ungoverned and with a provider stub, and writes nothing; a research Mission's interview events carry `mission_type: research`; `reconcile` output unchanged |
| **R2** Local definition surfaces in governed projects | §3.2: `design-context` obtains through the provider or refuses; `mission-type record` and `--amend-requirement-kinds` obtain through the provider or refuse with a `CHARTER_*` code; `list`, `show` and `add` say the project is governed and stop presenting the local store as its source; the `specify` shell stops telling governed users to `add` | **Q6**; with #8446 and #8463 | Narrows a silent local route in governed mode. No governed users exist outside #8410's qualification today, so it is cheaper now than after 4.0.0 | The three situations stay apart (§3.2). Ungoverned explicit supply and standalone execution are unchanged. One consultation per operation (NFR-002). Unavailability is reported, never read as absence | A governed stub with a divergent local copy: the `design-context` digest equals the digest `create` records; C's run R10 is refused and nothing is recorded; `mission-type list` in a governed fixture names the provider |
| **R3** Drop dependence on rc9's layout | §3.3: the probe and its branches, `activate_mission`, `FileManifest`'s `.kittify/missions` read, the dead `agent config` branch, the false positive in `doctor`; **in the same change**, add `.kittify/missions/` to the incumbent-paths notice | none | `init` no longer behaves differently on a machine that ran rc9. A-13 and B-12 are today the only surfaces that mention `.kittify/missions/`, hence the paired notice | The `missions` and `memory` backups in `init`. Incumbent files are reported, never rewritten (FR-008). Shipped migrations untouched (DIRECTIVE_044) | `init` with a planted rc9 `~/.kittify/missions/` gives the same tree as a clean init; `verify-setup --json` reports no `.kittify/missions` path; `upgrade` on a fixture holding `.kittify/missions/` lists it and leaves it byte-identical; `agent status doctor` on a fresh init reports no stale assets |
| **R4** Stop exporting incumbent and repository governance text | §3.4: the scaffold's passages (or the file, by Q10); the "Authority references" line; the local-mode memory copy; stale skill and help text; the mission-review skill's repository gates, after #8410 or into a repository-local skill | **Q10** for the scaffold; #8410 for B-06 | New projects stop being told to keep incumbent governance; prompts stop asserting this repository's authority | Native delivery of Core's own skills and shells (responsibility 5). Operator-authored memory and content preserved. This repository keeps its own review gates somewhere it can reach | The fresh-init tree names no `.kittify/charter/` or `.kittify/missions/` as live; a work-package prompt has no `docs/adr/` authority line; local-mode `init` leaves `.kittify/memory/` empty or the operator's content intact; the shipped mission-review skill contains no `<spec-kitty-repo>` |
| **R5** Remove dead mechanisms | §3.5 | none | No reachable behaviour changes except `decision open --flow charter` refusing | Old rc8 and rc9 retrospective and decision records still read. The `# runs-first:` annotation stays in the order manifest. The shipped `.kitty.env` migration is unchanged | CLI command tree unchanged except that refusal; old records read; the wheel has no `.contextive/`; the lock resolves without the three dependencies; the dead-module gate stays green |

**Not proposed.** `spec-kitty workflow`: Saving Grace's round-8 ruling keeps
it until the Mission Type revision (Core
`kitty-specs/core-consumes-only-01MA3P9W/spec.md:361`). A fact for that
decision, observed: nothing executes a `*.workflow.yaml` (the
`workflow` command is the registry's only consumer), and the claim in
`tests/architectural/test_no_dead_modules.py:353-356` that `planner.py`
uses the registry is false. Also not proposed: everything under Q2 to Q11
until ruled, and the rewrite of Core's agent-governing text (Forward
Bearings C4).

## 6. Questions left

They are recorded in the worklist,
[open decisions, raised on 23 December 2026](../../plans/open-decisions.md#questions-left-by-operation-afterimage),
which is their one home. In short:

- **Q1** Whether Core may hold a default Mission Type at creation, with four
  cases kept apart: a default hard-coded in Core; one chosen explicitly by
  the user or project; one supplied through Charter's governing context;
  and standalone execution of an explicitly supplied definition.
- **Q2** The step-named command vocabulary, the `spk-mission-*` skills and
  Core-authored interview questions. Open Packs step prompts call
  `/spec-kitty.analyze` (17 times) and `/spec-kitty.specify` (10 times);
  Open Packs also still references `/spec-kitty.charter`, which Core no
  longer ships.
- **Q3** Review independence when profiles are self-stated and unverified
  (`status/models.py:466-482`).
- **Q4** The recorded copy's digest is never checked on reading (A R6: an
  edited copy runs).
- **Q5** A Charter-served field outside `_write_definition`'s fixed list is
  dropped silently, where the same field supplied is refused.
- **Q6** How the explicit-supply commands behave in a governed project.
- **Q7** The rc9 leftovers in the user's home directory.
- **Q8** A sunset for `agent_profiles_manifest.json` and its 52 `.gitignore`
  lines.
- **Q9** Core's default retrospective policy in governed projects.
- **Q10** Whether `init` should write `.kittify/AGENTS.md` at all.
- **Core #8470** Listed, not decided.

Two defects in retained migration behaviour are not questions: the upgrade's
in-flight stop misses a default Mission with an issued step when run from
`main`, and `upgrade --dry-run --json` omits the incumbent notice. They are
reported to Core (Core issue, linked from the [hub](./README.md)).

## 7. Contrary findings, uncertainties and unverified assumptions

**Contrary findings.** No bundled Mission Type, fallback or catalogue in the
wheel. No reader of `pack.yaml`, `packs/` or `.kittify/charter-packs` for
definitions. No overrides tier other than `workflows/`. No invocation
router, profile catalogue or `charter_packs`. No discovery tiers in
`mission run`. No governance vocabulary in `mission_v1/events.py`,
`contracts/`, the schemas, error codes or registered migrations. #8447 is
partly stale (§3.1). The pins README's "never fetches" is wrong (§4).
The standing orientation's statement that `dispatch` is refused on `main`
does not hold for rc9 or rc10 in a fresh project (observed by the
coordinator: Ops `01MAH2DACY25R4T46BA4147Q9G` and
`01MAH2DCYMDZTK3PKQ3JMDM4D4` in a scratch project).

**Re-verified by the coordinator at the baseline.** A-03, A-17, A-09 (by
reading), B-06, B-10, B-11, B-14, C-08, C-09 (by reading), C-11, D-04 (the
probe and the refusal after upgrade), D-05 (the dry-run payload), D-08,
E-01, E-13 and the `AGENTS.md` scaffold.

**Unverified.**

- No Charter service or stub was run. A-03's governed arm, A-06, A-08,
  A-09 and A-12(b) rest on reading the code; C-09 was run against an
  unreachable provider only.
- No upgrade from the 3.2.7 floor; no in-flight Mission with claimed or
  in-progress work packages; no salvage choice exercised.
- Package-mode `init` was simulated by lenses B and E (a patched function,
  an unzipped wheel); lens D's installed-wheel runs corroborate B-11.
- No full import graph; lens E's scan for dead helpers stopped partway. The
  three skills over 1,000 lines were searched, not read whole.
- C-08 was not run end to end through `accept` or `consolidate`.
- Whether Charter has a counterpart to the `policy:` configuration (C-16).

**Assumptions.** "Core's copy" in the Architect's direction is read as the
Operator's clarification relays it (Core's own catalogue and provision, not
the recorded definition). The ownership column of §3 applies ADR-0007 D-1's
five responsibilities; where a mechanism serves two, the stricter owner is
named.

**Side effects of the research.** Lens D's `service fetch` created
`/root/.cache/spec-kitty/` under the real home directory, which it reports
deleting. The released rc9, through this environment's session hooks or
`dispatch`, reinstalled the retired `spk-charter-*` skills into the user's
agent skills directory during the Op (E-21; attribution unverified). Agents
in such an environment are offered both.

**Independence.** The delegates and the opposed lens are not independent of
this session: same commission, harness and model family. The opposed lens
is an adversarial reading of the same evidence. This is not a security
review.
