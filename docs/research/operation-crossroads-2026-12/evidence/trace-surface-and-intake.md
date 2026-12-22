---
okf_version: "0.2"
title: "Operation Crossroads, evidence: trace of the command surface and definition intake"
description: "A delegate's trace of Core after Saving Grace: commands, how a Mission Type definition gets in and is recorded, and Charter consumption. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, trace, core, saving-grace, definitions, charter]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the command surface, definition intake and Charter consumption of the merged Core (commission section 3) (profile `python-pedro`; a top-tier model
> of the lead's own model family), 21 December 2026. Its text is unchanged; only the front matter and this note are
> added. The delegate was started by the session's lead with a written brief. It shares
> the lead's harness and brief, not its context or conclusions. It is not independent
> corroboration, and nothing in it is decided.
>
> Paths that begin `/tmp/claude-0/s/766853066813/scratchpad/crossroads/` are the
> research session's scratch space, which no longer exists. What was kept from it is in
> this record: `prep/` and `u1/` records are the pages of this folder, and `definitions/`,
> `x-b/`, `x-c/`, `journeys/` and `u1/mining/` are under [probes](../probes/); transcripts,
> logs and files from directories named `out` are in an archive there, and the traces'
> scratch files in a second. Paths that
> begin `/home/user/` are the session's read-only checkouts of the repositories, at the
> revisions each record names.

# Lane 1 — interaction surface and definition intake, on B1

Delegate of the Crossroads research session; profile applied `python-pedro` (read-only use: tracing and running, no code written to Core), `analyst-annie` also read. 21 December 2026.
Subject: open-kitty/spec-kitty `e7ad884e` (B1), read at `/home/user/open-kitty/core-b1`, run from the `b1-build` CLI (`4.0.0rc10`). Paths below are under `src/` unless said otherwise. Labels: **[Run]** in a scratch repository, **[Read]** in code, **[Inferred]**. "RC9" is `5876f31f`.

Independence: briefed by the lead, same harness and model family. Not independent.

## 1. Headline findings

1. **Definitions get in through one strict, atomic, closed-world door, and nothing is built in.** Every one of the three experiment definitions and every type in Open Packs `d62f6a7` is accepted. Extra semantics are refused by name. This is a real guarantee (R10). [Run]
2. **Of six types shipped in Open Packs v0.3.0, B1 refuses five**; only `plan` loads. The single cause in all five is `requirement_kinds`. [Run] (section 3.2)
3. **"Runs only from its recorded copy" is enforced as to *where* Core reads, not as to *what* it reads.** The recorded `sha256` is never compared with the files again. Editing the recorded prompt, clearing `blocking`, or deleting a step takes effect with no notice. The engine still has a drift check, but it can never fire. [Run]
4. **The type-id coupling became step-id coupling.** Core no longer asks "is this `software-dev`?" for guards, but a table of 19 step names carries built-in artefact checks. A foreign definition that uses a name such as `design`, `audit` or `publish` inherits a check. If it does not declare that file, the Mission **deadlocks even when the file exists**. [Run]
5. **A Mission with no step named `review` cannot be accepted.** `architectural-research` runs to "All mission steps completed", and `next` then names `accept`, which refuses. Saving Grace's own qualifying type, `field-survey`, ends the same way. [Run] So on B1 one step name is mandatory for every undertaking without work packages. The domain prescribes no mandatory review stage (yardstick, "Guards", Specialised).
6. **Work-package iteration is triggered by the literal step id `implement`** (`kernel/mission_runtime_shape.py::step_ids_declare_wp_iteration`). That one string decides whether a Mission is "code-producing". [Read]
7. **An Op is never governed on B1.** `dispatch` consults no provider, even in a project whose pointer says `refuse`. Its help still says "Dispatch a request to a governed Op". [Run] On RC9 it loaded governance. [Read]
8. **Under `report`, the governance gap leaves no durable record.** It reaches the performer's prompt and stderr. No tracked file, run log or Op record mentions it. A successful consultation's fingerprint is not recorded either. [Run, with the provider seam doubled]
9. **Every decision event is stamped `mission_type: "software-dev"`**, whatever the Mission is. I opened a decision in a `retirement` Mission and the ledger says `software-dev`. Not in the pull request's list. [Run]
10. The `workflow` command group (`list`, `import`, `export`) is an orphan: it manages definition files nothing executes. [Read]

## 2. The command surface

### 2.1 Size and change

Counted by walking the Click tree of each build (`lane1-scratch/tree.py`), hidden commands included.

| | RC9 | B1 |
|---|---|---|
| Nodes (groups and commands) | 285 | 223 |
| Leaf commands | 245 | 193 |
| Hidden nodes | 15 | 10 |

`mission` is the same group as `mission-type` registered twice; without the alias and an internal marker, B1 has **181 distinct leaf commands**:

| Class | Count | What is in it |
|---|---|---|
| Generic: puts work, guidance or a definition before a performer, or records it | 35 | `next`, `dispatch`, `profile-invocation complete`, `init`, `mission-type *`, `agent mission create`, `agent decision *`, `charter context`, `agent profile show`, `agent config *`, `intake`, `events tail`, `safe-commit`, `plugin build` |
| Specialised to software delivery | 47 | `specify`, `plan`, `tasks`, `research`, `implement`, `review`, `accept`, `consolidate`, `agent action *`, `agent tasks *`, most of `agent mission *`, `agent release prep`, `retrospect *` |
| Maintenance and recovery | 54 | `doctor *` (20+), `migrate *`, `service *`, `upgrade`, `materialize`, `reconcile` |
| Machine interface | 36 | `orchestrator-api *`, merge drivers, hook entry points |
| Dead or stub | 9 | `workflow *`, `ops undo`, `mission-type switch`, `agent status migrate`/`reconcile`, `validate-tasks`, `agent check-prerequisites` |

The class is my judgement from help text and, for the main ones, code. Several "generic" commands have specialised insides: `agent decision open --flow` accepts only `charter`, `specify` or `plan`; `intake` writes "a mission brief for /spec-kitty.specify"; `orchestrator-api` verbs are mostly delivery verbs. `accept` and `mission-type close/reopen/follow-up` could be argued either way. Full table: section 9.

### 2.2 What Saving Grace removed and added, checked against both trees

- **Removed: 66 paths** (including group nodes): all of `charter` except `context`, `glossary`, `profiles`, `regen`, `tracker`, `agent profile get|list`, `agent retrospect synthesize`, `doctor charter-packs|mission-type|provenance`, `migrate activation-ledger|charter-encoding|rewrite-opposed-by`, `orchestrator-api answer-decision`.
- **Added: 4 paths**: `mission-type add`, `mission-type record`, and their `mission` aliases. Options added: `init --mission-type`, `upgrade --in-flight`.
- **The Mission's own account is accurate at command level.** `removed_commands.json` (47) plus `removed_commands_post_t001.json` (21) name 68 paths. The two not actually absent, `agent profile` and `agent profile show`, are in `added_commands.json` as re-added. No command is gone without a record; none appeared without one. [Run]
- **Option-level removals are not in those two lists:** `dispatch --brief/--dry-run`; `next --answer/--decision-id` and the same on `orchestrator-api next`; `charter context --include-all/--mark-loaded/--mission/--owned-checkout/--profile`; `agent profile show --all`. I did not check whether each is in the changelog.

## 3. How a definition gets in

### 3.1 The reader

`runtime/next/mission_definition.py`. `load_mission_definition` reads exactly one directory: "no discovery, no layering, no selection and no activation". `_Reader.definition` parses it, `_Reader.closed` refuses unknown keys, `_Reader._digest` hashes the definition file and the files it names. The accepted sets are four module constants: `DEFINITION_FIELDS` (l.90), `STEP_FIELDS`, `CARRIED_STEP_FIELDS` (`substeps` only) and `ARTIFACT_FIELDS`.

| Refused | Code | Checked |
|---|---|---|
| Unknown key, top level, step or artefact (`work_package_lifecycle`, `requirement_kinds`, `progression`, step `guards`) | `MISSION_DEFINITION_UNSUPPORTED_FIELD` | [Run] |
| Schema major other than 1 | `…_SCHEMA_UNSUPPORTED` | [Run] |
| Bad YAML; `steps` missing or empty; a step id twice; several definition files; wrong archive form | `…_MALFORMED` | [Run], several files [Read] |
| Named file missing or outside the directory (`../../etc/passwd`) | `…_REFERENCE_INVALID` | [Run] |
| Id differs from directory name | `…_ID_MISMATCH` | [Run] |
| Id already supplied, or supplied twice in one call | `…_DUPLICATE`, "nothing was overwritten" | [Run], twice in one call [Read] |
| No definition in the directory (spdd's `software-dev` overlay, a prompt-only directory) | `…_NOT_FOUND` | [Run] |
| Symlinks, devices, absolute or `..` archive members, symlinked `.kittify` | `…_SUPPLY_UNSAFE` | [Read] |

**What the reader accepts but nothing executes.** The docstring says "available means executed". By searching for readers of each attribute, that is not so for:

- **`role`**: validated nowhere (`role: [1, 2]` was accepted [Run]), read by no consumer, and not in the prompt. A step that says "reviewer" tells the performer nothing. S1 asks for "who performs it".
- **`content`**: no reader.
- **Blocking *input* artefacts**: used only to build the list of known file patterns. A step's `blocking: true` input is never checked before the step is issued.
- **`requires_substantive_spec`**: sets one flag in the `check-prerequisites` resume probe. It gates no step.
- **`substeps`**: documented as carried; not in the prompt either, so the performer never sees the authored substeps or their commands unless they open the recorded file.

### 3.2 What B1 accepts and refuses of real definitions [Run]

| Source | Definition | Result |
|---|---|---|
| Experiment pack | `software-delivery`, `architectural-research`, `retirement` | all accepted (contract layer only) |
| Open Packs `d62f6a7` | foundation `software-dev`, `research`, `plan`; writing `documentation`; qa `qa`; cave-kitty `cave-dev` | all accepted |
| Open Packs `d62f6a7` and v0.3.0 | spdd `software-dev` | `…_NOT_FOUND` (an overlay with no definition file) |
| Open Packs **v0.3.0** (`6b7b0b1`) | `software-dev`, `research`, `documentation`, `qa`, `cave-dev` | **`…_UNSUPPORTED_FIELD`: `requirement_kinds`** |
| Open Packs v0.3.0 | `plan` | accepted (declares no `requirement_kinds`) |

`requirement_kinds` is the only obstacle: with that key deleted from a scratch copy, all five load. The `software-dev` result reproduces the lead's. The extension fields D8 needs (transitions, lifecycle binding, guards) are refused the same way.

**What it would take to accept a declared field it does not execute** (description, not judgement):

- The check is one line, `self.closed(data, DEFINITION_FIELDS, …)`. Adding the key to `DEFINITION_FIELDS` would let the file load, and the value would then be dropped in memory because `MissionDefinition` has no attribute for it.
- The honest precedent is `CARRIED_STEP_FIELDS`: a named set "kept as authored and not interpreted". There is no top-level equivalent; one would need a constant, an attribute and a union in that line.
- The recorded copy would already keep the field, since `freeze_definition` copies the file's bytes.
- On the governed path `charter_provider._write_definition` builds the file from a fixed list of keys, so it would also have to be written there, and the client must be one that carries it.
- To *execute* it, the consumer is `specify_cli/requirement_mapping/grammar.py::_kinds_for`, which today keys on the id `research`.

### 3.3 Situation A: ungoverned, explicit supply [Run]

1. `init --mission-type <path>` or `mission-type add <path>` → `supply_definitions`: stage beside the destination, validate all, refuse duplicates, then rename into `.kittify/mission-types/<id>/`. All or nothing.
2. `agent mission create … --mission-type <id>` → `core/mission_creation.py::_require_supplied_definition` → `provided_definition` returns `None` (no pointer) → `supplied_definition`. Without a supplied type: `MISSION_DEFINITION_NOT_FOUND`, "Nothing was written". **With no `--mission-type` the id defaults to `software-dev`** (l.703, `mission or "software-dev"`).
3. `freeze_definition` copies the named files to `kitty-specs/<mission>/mission-type/` and writes `provenance.yaml`: `id`, `sha256`, `source: project`, `location`. The Mission's scaffold commit includes them.
4. First `next` → `runtime_bridge_io.py::_recorded_run_template` → `to_template()`: each step after the last. The engine writes a second frozen copy of the step order, `.kittify/runtime/runs/<id>/mission_template_frozen.yaml`, with its own hash in `state.json`.

The provenance names a path inside the project. It does not say where the operator got the definition: pack, version and commit are lost at `mission-type add`. [Run]

### 3.4 Situation B: governed through Charter

**No Charter service ran here.** The client path is [Read] plus Core's own tests: `test_charter_provider.py` and `test_governed_mission_create.py`, 44 passed. They need the client, absent from `b1-build`, so I put it on a scratch `PYTHONPATH`. `test_governance_provider.py`, `test_governed_seam.py` and `test_unfamiliar_mission_type.py`: 54 passed against `tests/core/provider_double.py`. The unavailable cases I also ran through the real CLI.

1. The pointer `.kittify/charter/charter-service.json` makes the project governed.
2. `provided_definition` → `charter_provider.obtain_definition` → a contract handshake that accepts exactly `0.2.0rc6` → `_write_definition`. It reads the in-force list, the type, each step and skeleton. Every answer must carry the same source fingerprint, and a closing read must find the activation unchanged; otherwise nothing is recorded.
3. The files land in a scratch directory, go through **the same reader**, and are frozen as in A. Provenance: `source: charter`, `activation`, `revision`, `governance_fingerprint`, `source_fingerprint`, `pack`. This is richer than situation A.
4. A definition is a required input: `on_unavailable: report` does not relax it, and a local definition is not used even when one is present. Both confirmed under `refuse` and under `report` (`CHARTER_CLIENT_MISSING`, "Nothing was changed"). [Run]

Two gaps beside it. `mission-type list`, `show` and `add` read and write the local directory in a governed project without saying it is not used for create. `orchestrator-api design-context --mission-type` reads only that directory, so before creation it answers `MISSION_DEFINITION_NOT_FOUND` for a governed project with no local copy. [Run]

### 3.5 Situation C: an older Mission, `mission-type record` [Run]

Simulated by deleting the record from a scratch Mission; I had no genuine RC9 Mission to salvage. Before: `next` is refused with `MISSION_DEFINITION_NOT_FOUND`. Recording a different type: `…_ID_MISMATCH`. Recording the right one writes `source: supplied`, the absolute path, `recorded_after_creation: true` and `recorded_at`. Again: `MISSION_ALREADY_RECORDED`, "never replaced". Other refusals [Read]: `MISSION_RECORD_INCOMPLETE`, `MISSION_META_UNREADABLE`, `SALVAGE_STEP_NOT_IN_DEFINITION`. The write is staged and renamed; the create path's freeze is not staged.

Limits: only the *issued* step is checked against the definition, not steps already completed. The absolute local path goes into a committed file. **There is no route to move running work to another definition** (E8, S21): the only tool refuses, and does not offer an authorised form.

### 3.6 What is re-read later, and drift [Run]

| Fact | Read from | Effect of an edit after creation |
|---|---|---|
| `.kittify/mission-types/<id>/` | not read again for that Mission | none (confirmed) |
| Step order | the run's own frozen template | none until the run directory is lost |
| Prompt, guidelines, blocking outputs, title | `kitty-specs/<m>/mission-type/`, every call | **takes effect at once, unannounced** |
| "Code-producing", path conventions, templates | same | same |
| Recorded `sha256` | nothing compares it | none |

What I did: appended text to a recorded prompt. The next prompt carried it and printed a new digest (`83cd9a45…`) while `provenance.yaml` still said `9cf68938…`. Clearing `blocking` let a step pass whose files were missing. Deleting a step the run still held gave a `blocked` answer with no error code, but **the run had already moved onto that step**, and the next `--result success` completed it without its prompt ever being issued.

Why the drift check is dead: `engine.py::existing_template_path` returns the path only if it exists, and `_recorded_run_template` now stores `…/mission-type#<digest>`, which is never a file. The run directory is ignored by git. When I moved it away, the Mission restarted at its first step.

An invalid edit (an unknown field) *is* refused, on every call, with its code. So validity is enforced continuously and identity is not.

## 4. The governance provider seam

`specify_cli/core/governance_provider.py`. Five results are kept apart: not established, answered, nothing applies, refused, unavailable (with five codes). An unreadable pointer is "unavailable", never "ungoverned".

| Operation | Consults? | When | Refused | Unavailable + `refuse` | Unavailable + `report` |
|---|---|---|---|---|---|
| `agent mission create` | for the definition | before any write | refuse | refuse | **refuse** |
| `next --result …` | for the step to be issued | before the run advances | `blocked`, run unmoved | `blocked`, run unmoved | step issued; stderr warning; gap in prompt |
| `agent action implement`, `review` | for that action | before the claim | exit 1 | exit 1 | claim proceeds, gap in prompt |
| `charter context`, `agent profile show` | yes | reading only | error | error | error |
| `orchestrator-api design-context` | yes | reading only | in payload | in payload | in payload |
| `dispatch` | **no** | | | | |
| `accept`, `consolidate`, `agent tasks move-task`, `orchestrator-api start-implementation`/`start-review` | **no** [Read: none references the provider] | | | | |

The `next` row is [Run] through the CLI with the seam doubled (`lane1-scratch/dbl.py`): one question per call, for the *next* step (`retirement/characterise-guarantees`). `action` rows are [Read] plus the seam tests.

- `on_unavailable: report` therefore means "issue the step and say so in the prompt". The Architect has decided this stays for 4.0, explicitly transitional; the governance guide (`docs/guides/how-to/governance/connect-to-a-charter-service.md`) and the changelog say so.
- An external Orchestrator that claims through `start-implementation` meets no governance check, where `agent action implement` does.
- **What an answer contains.** `charter_provider.render_complete` gives one line per item: kind, id, enforcement, pack. It lists *which* directives and tactics apply, never their text. The performer needs another route to read them. "Delivered complete" means the list is complete.

## 5. Literal Mission Type ids and step ids

Method: an AST walk of `src/` for whole-string constants, docstrings excluded (`lane1-scratch/literals.py`, output `lit-core-b1.json`), then read by hand. Raw hits include unrelated senses ("tasks" the directory, "review" the state). Type ids: B1 100 in 41 files. All tracked words: **B1 631 in 190 files; RC9 912 in 232.** The reduction is mostly deleted files. I classified the hits below, not every raw step hit.

### 5.1 Type ids

| Literal | Where | What it triggers | In the PR's list? |
|---|---|---|---|
| `research` | `requirement_mapping/grammar.py::_kinds_for` and four compares; `runtime_bridge_cores.py` l.241, l.391; `mission_finalize_validation.py` l.83 | DR, AR, QR requirement kinds | yes |
| `research` | `missions/_substantive.py::is_substantive`, `mission_setup_plan.py::_evaluate_spec_gate` | a different spec gate; every other type needs an `FR` row in `setup-plan` | yes |
| `research` | `mission.py::get_deliverables_path`, `workflow_executor.py::implement_resolve_mission_type`, `acceptance/summary_core.py::_path_prefix_for_mission` | default deliverables path | yes |
| `research` | `tasks_parsing_validation.py` l.426 | suggested commit message | yes |
| `documentation` | `mission_creation_meta.py::_write_create_meta`, `mission_create.py` l.832, `mission_setup_plan.py` l.1140, `doc_analysis/doc_state.py` | seeded state; gap analysis; generator detection | yes |
| `project.path_conventions` (not an id) | `config/path_conventions.py` | project setting outranks the recorded definition at acceptance | yes |
| `software-dev`, `research` | `core/config.py::MISSION_CHOICES`, used in `research.py` | display label | under "Deferred" |
| `software-dev` | `core/mission_creation.py` l.703; `mission_creation_meta.py` l.165; `_events.py`; `_duplicates.py` | **create with no type means `software-dev`** | **no** |
| `software-dev` | `decisions/emit.py::_MISSION_TYPE` | **every decision event records this type** (RC9 did too) | **no** |
| `software-dev` | about 30 default arguments in `requirement_mapping/`, `mission_finalize_validation.py`, `tasks_mapping_core.py`, `runtime_bridge_cores.py` | a caller that omits the type gets delivery's requirement kinds | no |
| `software-dev` | `prompt_builder.py`, `workflow_executor.py` l.2237, `reconcile.py`, `dossier/rebaseline.py`, `core/worktree_topology.py` | fallbacks; `reconcile` explains why its is harmless | no |
| `software-dev` | `agent/config.py` l.345, l.452 | looks for `.kittify/missions/software-dev/command-templates`, a layout nothing now writes | no |
| `software-dev` | `migration/mission_state.py` l.1568, `rewrite_shims.py` | typeless old Missions become this | no; legitimate for old records |

All listed limitations are where the PR says, each with a comment at the site. The list is not complete.

### 5.2 Step ids

| Literal | Where | What it triggers |
|---|---|---|
| `implement` | `kernel/mission_runtime_shape.py` | the whole work-package mode: iteration, worktrees, code gates, the acceptance path |
| `implement`, `review` | `runtime_bridge_decision_mapping.py::_WP_ITERATION_STEPS`; `decision.py::_state_to_action`; `prompt_builder.py::build_prompt`; `runtime_bridge_guards.py` | work-package dispatch; Core's **own** prompt replaces the definition's step prompt |
| `review` | `acceptance/non_wp_runtime.py` l.80 | **acceptance refused without it** |
| `accept` | `runtime_bridge.py`, `runtime_bridge_query.py`, `FINISHED_BOARD_STEPS` | finished-board handling |
| `tasks` | `runtime_bridge.py::_TASKS_STEP_ID` | which runs a finalised board may pre-empt |
| `analyze` | `runtime_bridge_cores.py::ANALYZE_STEP_ID`; `workflow_executor.py::_mission_declares_analysis` | report-currency guard; implementation waits for it |
| `specify, plan, research, tasks, tasks_*, scoping, methodology, gathering, synthesis, output, discover, audit, design, generate, validate, publish` (+ `analyze`) | `runtime_bridge_cores.py::STEP_GUARDS`, `GUARD_COVERS` | a fixed file must exist, whatever the definition says |
| eleven action names | `mission_runtime/resolution.py::ActionName` | closed set: `agent context resolve --action inventory` → `INVALID_ACTION` [Run] |
| `specify`, `plan`, … | `design/*`, `orchestrator_api/design_*`, `decisions/models.py::OriginFlow`, `invocation/record.py::TIER_3_ACTIONS` | the authoring API, the decision ledger and the Op evidence tiers speak only delivery's phases |
| thirteen command names | `shims/registry.py`, `skills/command_installer.py` | commands installed in every harness, whatever types the project has |

**The deadlock** [Run]. Type `collide` (steps `frame, design, audit, publish, wrap`, no declared artefacts) stops at `design`: "Required artifact missing: plan.md". I created and committed `plan.md`; the refusal did not change. `gather_artifact_presence` looks only for files the definition declares, while `STEP_GUARDS["design"]` demands `plan.md`. The same happened to a type with a `specify` step and no declared `spec.md`. The way out is a definition that declares the file, and a recorded definition has no supported edit route. Tests miss it because `field-survey`'s `design` step happens to declare `plan.md`.

RC9 comparison: guards were keyed by type id, so a custom type had none at all (the RC9 journeys record, J5). B1 checks the declared blocking outputs of any type. That is a real gain: `architectural-research` and `retirement` are held to theirs.

## 6. What reaches which agent harness [Run: `init` with 16 harness keys]

| Delivered | To | Content |
|---|---|---|
| 13 commands: `specify, plan, tasks, tasks-outline, tasks-packages, tasks-finalize, research, analyze, implement, review, accept, consolidate, status` | command files in the user's home directory for 11 harnesses; skills under `.agents/skills` for Codex, Vibe, Pi, Letta, Antigravity | 7 prompt shells, 6 CLI wrappers |
| 36 skills | `.claude/skills`, `.qwen/skills`, `.kilocode/skills`, shared `.agents/skills` | see below |
| Orientation section | `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `LLXPRT.md`, rule files | the Mission or Op choice |
| `SessionStart` and `Stop` hooks | **Claude Code only** | orientation; open-Ops reminder |
| Step prompt | a file whose path `next` prints | the definition's text, for any harness |

- **The prompt shells are now almost generic.** Each says "ask `next`, read the prompt file it names", and that the definition may order steps differently. The names are the residue: a `retirement` project gets `/spec-kitty.tasks-packages`.
- **The orientation is not generic.** It describes a full mission as "spec -> plan -> tasks -> implement -> review -> merge", in every harness, whatever types are supplied.
- **Skills are mostly delivery.** 20 of 36 mention `implement`. The largest, `spec-kitty-implement-review` (1,052 lines) and `spec-kitty-mission-review` (916), are the delivery script and hold much of the operating experience.
- **Two shipped skills are stale.** `spk-mission-types` still has a "Built-In Types" section listing four; B1 has none. `adversarial-squad` cites a `packs/built-in/…` path that B1 no longer has.
- **Prompt path.** `next` renders the definition's prompt for ordinary steps. For `implement` and `review` with a work package, `prompt_builder.py::_build_wp_prompt` writes Core's text, and the definition's own prompt for that step is not included. [Read]
- `next` writes an untracked `kitty-ops/lifecycle/*.json` per call. After running `next` in one Mission, creating another was refused with `WRITE_CHECKOUT_DIRTY … kitty-ops` until I committed them. [Run]

## 7. Cards

Import closure measured by importing each module in a fresh interpreter: first-party modules / lines loaded. Lazy imports are not counted, so real reach is larger.

### 7.1 The definition reader and supply (`mission_definition.py`, 827 lines)

| Field | |
|---|---|
| Purpose | Turn an authored description of an undertaking into something an executor can run, or refuse it by name |
| Guarantees | R10; the intake half of E8; S1; blocking outputs for S23 in part |
| Utility | Exercised in every run above; J1, J3, J5 of the journeys record need a definition. RC9 ignored unknown keys |
| Fit | **Fits after change.** ADR-0007 §2 fits as is. For D8 it can express a sequence of steps with files. It has no transitions (S3), lifecycle (S8), guards (S16), dependencies (S6) or completion |
| Coupling | 220 modules / 81,259 lines on import, through two small imports (`kernel.mission_runtime_shape`, the engine's schema); 35 files refer to it |
| Adaptation cost | Reader: one file. A new executed field also touches `charter_provider._write_definition`. Making the sequence non-linear means replacing `to_template` |
| Extraction | Not tried. The parser uses only YAML and those two imports, so the large closure is package layout, not logic [Inferred] |
| Retirement | Loses strict refusal, archive safety and all-or-nothing supply |

Candidate: **adapt**. Strongest argument against: the hard part (transitions, lifecycle) is absent, so a reconstruction would write its own reader and take only the refusal behaviour and its tests.

### 7.2 The recorded definition and salvage

| Field | |
|---|---|
| Purpose | An undertaking keeps the definition it was started with |
| Guarantees | E8, S21 |
| Utility | J5. Edits to the supplied copy do not reach a running Mission [Run]. No real salvage is on record |
| Fit | **Fits after change.** Recording and late marking fit. Identity is recorded and not enforced; no authorised move exists |
| Coupling | Files beside the Mission; about 20 call sites of `frozen_definition` |
| Adaptation cost | All reads pass through one function, `frozen_definition`, so a comparison has one place to live. An authorised move needs something new |
| Extraction | Not tried; plain files, readable without Core |
| Retirement | Work in flight would follow whatever the project's copy says now |

Candidate: **retain the record, adapt the reading**. Against: the files are in git, so history already shows an edit; a hash check would also refuse legitimate corrections.

### 7.3 The governance provider seam (`governance_provider.py` 371, `charter_provider.py` 498)

| Field | |
|---|---|
| Purpose | Ask whoever governs the project what applies, and never confuse silence with "nothing applies" |
| Guarantees | Section 7's truthful-resolution guarantee; R12; R14 (governance versus its provider's availability) |
| Utility | The five test files passed here (98 tests, a few not about this seam); the unavailable cases [Run]. No recorded use: new in 4.0 |
| Fit | **Fits** ADR-0007 §3. Departs from D7 under `report`, as decided |
| Coupling | Seam: 33 modules / 6,535 lines. Client: 222 / 82,128, by importing one constant from the reader |
| Adaptation cost | Small for the seam. Covering `dispatch`, `orchestrator-api` and the closing operations is one call each; a durable record of the gap needs a place to put it |
| Extraction | Not tried. The seam is the most separable asset in this lane |
| Retirement | Lapse of the five-way distinction. Easy to rewrite, easy to get wrong |

Candidate: **retain**. Against: it covers three operations, and its answer is an index, so its value to a performer is unproven.

### 7.4 `next` as the interaction loop

| Field | |
|---|---|
| Purpose | Tell any performer the next step, with a prompt and a reason when blocked |
| Guarantees | R1 in part; R12 (same prompt file for every harness) |
| Utility | Ran three unfamiliar types to the end [Run] |
| Fit | **Fits after change** for the outer loop; **contradicts** for the parts keyed on step names |
| Coupling | `runtime_bridge` 254 / 99,250; `prompt_builder` 285 / 107,763 |
| Adaptation cost | Lane 2 measures it. From here: `STEP_GUARDS`, `step_ids_declare_wp_iteration`, `_state_to_action`, `build_prompt`, the acceptance `review` test |
| Extraction | Not tried; discouraging closure |
| Retirement | The one harness-neutral way to put a step before an agent |

Candidate: **adapt**. Against: the generic part is small beside what surrounds it.

### 7.5 The Op (`dispatch`, `profile-invocation`, `invocation/` 2,722 lines)

| Field | |
|---|---|
| Purpose | Leave an attributable record of work that needs no definition |
| Guarantees | S0, E3; the committed "a dispatched request leaves a record" |
| Utility | 749 requested Ops: the most-used surface outside delivery |
| Fit | **Fits** S0. Does not fit its own name: it is not governed |
| Coupling | `invocation.executor` 76 / 23,992 |
| Adaptation cost | One consultation call. `TIER_3_ACTIONS` names delivery phases |
| Extraction | Not tried; plausible |
| Retirement | Every research and documentation undertaking on record loses its record |

Candidate: **retain**. Against: with routing and governance gone it is an append-only note with an id, which is cheap to rebuild; its value is the 4,439 existing records.

### 7.6 Harness delivery (`skills/`, `session_presence/`, `shims/`, about 8,000 lines, plus `tool_surface/`)

| Field | |
|---|---|
| Purpose | Put commands and guidance where each agent tool natively looks |
| Guarantees | R12, last clause (ADR-0007 responsibility 5) |
| Utility | Installed for 16 harnesses here [Run]. I did not start any harness to see them load |
| Fit | **Mechanism fits. Content is delivery's** |
| Coupling | `command_installer` 249 / 88,338; `session_presence.manager` 69 / 11,377 |
| Adaptation cost | Two registries of names plus the orientation text |
| Extraction | Not tried. The per-harness table (paths, file formats, argument syntax, skill classes) in `core/config.py` is domain knowledge that exists as data |
| Retirement | That table, and rules for not overwriting users' files, would have to be relearned |

Candidate: **retain or extract the mechanism; adapt the content**. Against: harness conventions change often, so the knowledge has a short life, and Charter or Open Packs may be the better home for guidance.

### 7.7 The external authoring API (`design/` + `decisions/` 4,683; `orchestrator_api/` 6,230)

Purpose: let a program drive a Mission without an agent CLI. Guarantee served: S22 (an unanswered question is recorded). Closed to the phases specify, plan and tasks. Its one consumer is outside this lane. I read only its intake points. Candidate: **adapt**, low confidence.

### 7.8 The `workflow` command group (356 lines behind it)

RC9's planner imported this registry; on B1 only the command does. Candidate: **retire**. Against: someone may hold authored workflow files. I found no evidence.

## 8. Checklists, silent choices, limits

**Supplying-side checklist**

| # | Result on B1 |
|---|---|
| 1 | Confirmed: order comes from the recorded definition's list, then the run's frozen template |
| 2 | Section 5. The renamed `software-delivery` loads and advances through `discovery` to `specify`; not run further |
| 3 | Changed: declared blocking *outputs* are checked for every step, beside the step-name table; inputs are not |
| 8 | "Work package" stops being optional when a step is called `implement`. Without it, acceptance needs a `review` step and at least one blocking output |
| 9 | Substep commands are carried and not run or shown. Which verbs are the only way to move a package: lane 2 |
| 10 | Client `0.2.0rc6`, exact match. Reads the type, steps, skeletons, action context, consultation context, agent profile; no per-step profile selection. Fingerprints are recorded at create |
| 11 | Requirement kinds are a built-in set; the declared list is refused |

**Prior-art checklist**: closed-world reader, confirmed. `_GUARD_TABLES` per type, changed to `STEP_GUARDS` per step. Type-id branches in `runtime_bridge`, gone. `software-dev` defaults, still there. Digest recorded and not checked, confirmed; "no Charter revision recorded", changed. Consultation before the advance, confirmed. Core doc claim of "no hardcoded per-type knowledge" (`docs/architecture/mission-type-resolution.md`), still there and still untrue.

**Direction relayed on 21 December.** Work in flight keeps its definition: recorded yes, protected no; authorised move, absent. Executable assets: B1 runs none from a definition, and refuses a `guards` key, so the four outcomes do not arise in this lane.

**Unresolved questions B1 answers silently**: U-1, the step position belongs to the undertaking (packages move only while it stands at `implement` or `review`). U-3, a step is finished when the performer says `success` and its files exist. U-7, guard meaning lives in Core, attached to step names. U-8, no decision can change a running definition.

**Not covered**: a running Charter service; opened harnesses; a real RC9 Mission salvaged; the `implement` prompt on a real package; `software-delivery` to the end; `upgrade --in-flight`; `plugin build`; option-level changelog entries; the design API beyond intake.

**Bias check.** The failures come from definitions I wrote to provoke them (novelty); the counterweight is that three unfamiliar definitions ran end to end and that B1 checks more than RC9 did. The large import closures flatter reconstruction: they measure package layout, not effort. Saving Grace is a day old, so absence of recorded use says nothing. The gaps in 5.1 are mostly older than Saving Grace.

**Open Packs note.** `split-brain-authority-detection` (foundation, tactics/analysis) was the useful one: "name the exact fact, then diff durable truth against reported truth" is what led me to test the recorded digest against the files. Its examples are all distributed systems, so its fit to a file and its copy has to be inferred. `legacy-codebase-triage` (planning-analysis) did not fit: it starts from churn, bug and ownership history and asks for a stakeholder review, and has no step for tracing a journey from entry point to disk. I found no artefact for tracing one input through code. I read only these two in full.

**Files**: scripts, both command trees and the literal census are in `post-merge/lane1-scratch/`.

## 9. Every B1 command

`mission` is an alias of `mission-type` and is left out.

| Command | Class | Help text |
|---|---|---|
| `accept` | software-delivery | Validate mission readiness before merging to main. |
| `agent acceptance-verdict` | software-delivery | Record an acceptance-criterion verdict, or register/execute a negative |
| `agent action implement` | software-delivery | Display work package prompt with implementation instructions. |
| `agent action review` | software-delivery | Display work package prompt with review instructions. |
| `agent check-prerequisites` (hidden) | dead/stub | Deprecated compatibility alias forwarding to agent mission check-prerequisites. |
| `agent config add` | generic | Add agents to the project. |
| `agent config list` | generic | List configured agents and their status. |
| `agent config remove` | generic | Remove agents from the project. |
| `agent config set` | generic | Set a project-level agent configuration value. |
| `agent config status` | generic | Show which agents are configured vs present on filesystem. |
| `agent config sync` | generic | Sync filesystem with config.yaml. |
| `agent context resolve` | software-delivery | Resolve canonical feature/work-package/action context for prompt execution. |
| `agent decision cancel` | generic | Cancel a decision (deemed no longer relevant). |
| `agent decision defer` | generic | Defer a decision for later resolution. |
| `agent decision list` | generic | List the mission's recorded decision moments (read-only). |
| `agent decision open` | generic | Open a new Decision Moment or return idempotently if one already exists. |
| `agent decision repair-runtime-lock` | maintenance | Stop tracking the exact decision lock in an explicitly owned mission. |
| `agent decision resolve` | generic | Resolve a decision with a concrete final answer. |
| `agent decision verify` | generic | Cross-check deferred decisions against inline sentinel markers. |
| `agent issue-verdict` | software-delivery | Set an issue-matrix row's verdict, routed via ``write_target(ISSUE_MATRIX)``. |
| `agent mission accept` | software-delivery | Perform mission acceptance workflow. |
| `agent mission acceptance-verdict` | software-delivery | Record an acceptance-criterion verdict, or register/execute a negative |
| `agent mission branch-context` | software-delivery | Return deterministic branch contract for planning-stage prompts. |
| `agent mission check-prerequisites` | software-delivery | Validate mission structure and prerequisites. |
| `agent mission consolidate` | software-delivery | Consolidate an accepted Mission into its target branch. |
| `agent mission create` | generic | Create new mission directory structure in the project root checkout. |
| `agent mission finalize-tasks` | software-delivery | Parse dependencies from tasks.md and update WP frontmatter, then commit to target branch. |
| `agent mission record-analysis` | software-delivery | Persist `/spec-kitty.analyze` output as `analysis-report.md`. |
| `agent mission repair` | maintenance | Detect and forward-only repair a pre-existing cross-partition content |
| `agent mission setup-plan` | software-delivery | Scaffold an implementation plan template in the repository root checkout or an owned check |
| `agent profile show` | generic | Show the agent profile PROFILE_ID in force under the project's Charter activation. |
| `agent release prep` | software-delivery | Prepare release artifacts (changelog draft, version bump, structured inputs). |
| `agent retrospect summary` | software-delivery | Cross-mission retrospective summary. |
| `agent status doctor` | maintenance | Run health checks for status hygiene and global runtime. |
| `agent status emit` | software-delivery | Emit a status transition event for a work package. |
| `agent status lifecycle` | software-delivery | Show the canonical lifecycle state for one mission. |
| `agent status materialize` | maintenance | Rebuild status.json from the canonical event log. |
| `agent status migrate` | dead/stub | [REMOVED] Frontmatter-to-event-log bootstrap migration has been removed. |
| `agent status reconcile` | dead/stub | [REMOVED] Cross-repo reconciliation has been removed. |
| `agent status validate` | maintenance | Validate canonical status model integrity. |
| `agent tasks add-history` | software-delivery | Record a history note in the WP status event log. |
| `agent tasks check-terminability` | software-delivery | Advisory scan for work packages that can only be terminated post-integration. |
| `agent tasks finalize-tasks` | software-delivery | Parse tasks.md and inject dependencies into WP frontmatter. |
| `agent tasks list-dependents` | software-delivery | Find all WPs that depend on a given WP (downstream dependents). |
| `agent tasks list-tasks` | software-delivery | List tasks with optional lane filtering. |
| `agent tasks map-requirements` | software-delivery | Register requirement-to-WP mappings with immediate validation. |
| `agent tasks mark-status` | software-delivery | Record subtask status for one or more tasks. |
| `agent tasks move-task` | software-delivery | Move task between lanes (planned → claimed → in_progress → for_review → in_review → approv |
| `agent tasks status` | software-delivery | Display kanban status board for all work packages in a mission. |
| `agent tasks validate-workflow` | maintenance | Validate task metadata structure and workflow consistency. |
| `agent tests stale-check` | software-delivery | Detect test assertions likely invalidated by source changes between two refs. |
| `agent tracer-append` | software-delivery | Append a dated, attributed finding to the mission's tracer surface. |
| `archive create` | software-delivery | Archive a terminal mission (AM-1..AM-5). |
| `archive list` | software-delivery | Enumerate archived missions (AM-3). |
| `archive reclaim` | maintenance | Remove the coordination worktree, branch and marker an archived Mission still holds. |
| `charter context` | generic | Show the governance the project's provider gives for an action. |
| `commit-guard-hook` (hidden) | machine | Run the commit guard and exit with its result code. |
| `config` | maintenance | Display project configuration and asset resolution information. |
| `consolidate` | software-delivery | Consolidate a lane-based mission into its target branch. |
| `context cleanup` | maintenance | Clean up orphaned workspace contexts. |
| `context info` | software-delivery | Show context information for current or specified workspace. |
| `context list` | software-delivery | List all workspace contexts. |
| `context mission-resolve` | software-delivery | Resolve and persist a MissionContext token. |
| `context mission-show` | software-delivery | Show all fields of a persisted MissionContext token. |
| `cutover-guard` | maintenance | Diff-scoped fail-closed cut-over gate (pre-merge required check). |
| `dispatch` | generic | Dispatch a request to a governed Op (canonical surface). |
| `docs query` | generic | Query the Common Docs retrieval index for pages matching TERM. |
| `doctor bytecode` | maintenance | Flag a corrupt installed-package .pyc before it bites (#4124, #4130). |
| `doctor channel` | maintenance | Report the active release channel (stable vs. prerelease-opt-in). |
| `doctor command-files` | maintenance | Check all agent command files for correctness. |
| `doctor contracts` | maintenance | Validate the Contract Registry for well-formedness. |
| `doctor coordination` | maintenance | Run the WP04 #1348 coordination + sparse-checkout health checks. |
| `doctor cutover` | maintenance | Audit every mission's cut-over status outside CI (FR-007). |
| `doctor decisions` | maintenance | Diagnose or repair divergence between ``decisions/index.json`` and the |
| `doctor env-file` | maintenance | Report ``.kitty.env`` operator env-file health (presence/tier/ignore). |
| `doctor event-logs` | maintenance | Preview, then prune, local run journals, event logs and caches past retention (#6610, #673 |
| `doctor identity` | maintenance | Report mission-identity health across kitty-specs/. |
| `doctor invocation-pairing` | maintenance | List orphan profile-invocation lifecycle records. |
| `doctor mission-state` | maintenance | Audit or repair mission-state shapes. |
| `doctor ops` | maintenance | List orphan Op records; --close-stale closes stale Ops and lifecycle records as abandoned. |
| `doctor review-cycle-reconcile` | maintenance | Find review-cycle / arbiter-override records stranded under a retired |
| `doctor run-index` | maintenance | Flag absolute run_dir paths in the run index that break on copy/move (#5390). |
| `doctor skills` | maintenance | Check command-skill manifest drift for Codex, Vibe, Pi, Letta, and Antigravity. |
| `doctor sparse-checkout` | maintenance | Detect and optionally remediate legacy sparse-checkout state. |
| `doctor state-roots` | maintenance | Show state roots, surface classification, and safety warnings. |
| `doctor tool-surfaces` | maintenance | Audit (and optionally repair) every configured tool surface. |
| `doctor topology` | maintenance | Report each mission's STORED topology across kitty-specs/. |
| `doctor workspaces` | maintenance | Report .worktrees/ husk directories and worktrees whose work has landed. |
| `events tail` | generic | Tail one of the mission's canonical event logs as lines on stdout. |
| `implement` | software-delivery | Internal — allocate or reuse the lane worktree for a work package. |
| `init` | generic | Initialize a new Spec Kitty project. |
| `intake` | generic | Ingest a plan document as a mission brief for /spec-kitty.specify. |
| `invocations list` | generic | List recent invocation records from the local audit log. |
| `issue-matrix migrate` | maintenance | Bulk-migrate legacy ``issue-matrix.md`` missions to ``issue-matrix.json`` (FR-013). |
| `lint` | software-delivery | Run ruff and mypy on a file and report errors. |
| `materialize` | maintenance | Regenerate all derived views from the canonical event log. |
| `merge-driver-acceptance-matrix` (hidden) | machine | Row-aware, 3-way merge of ``acceptance-matrix.json``; write result to ``ours`` (FR-008). |
| `merge-driver-decision-index` (hidden) | machine | Union ``decisions/index.json`` entries keyed by ``decision_id`` (FR-009b/#5023). |
| `merge-driver-event-log` (hidden) | machine | Merge ``status.events.jsonl`` conflict inputs using event-log semantics. |
| `merge-driver-issue-matrix` (hidden) | machine | Row-aware, 3-way merge of ``issue-matrix.json``; write result to ``ours`` (FR-008). |
| `merge-driver-meta` (hidden) | machine | Field-merge conflicting ``meta.json`` blobs; write result to ``ours``. |
| `merge-driver-review-cycle` (hidden) | machine | Reconcile a ``review-cycle-N.md`` collision, best-effort, non-aborting. |
| `merge-driver-traces` (hidden) | machine | Union conflicting ``traces/*.md`` documents; write result to ``ours`` (#4894). |
| `migrate backfill-identity` | maintenance | Write a ULID mission_id into any meta.json that lacks one. |
| `migrate backfill-merge-commit` | maintenance | Record a GitHub PR's real merge commit as a mission's review baseline (#4231). |
| `migrate backfill-mission-type` | maintenance | Mint a ``mission_type`` a recorded definition backs into legacy ``meta.json`` (rc3 M0). |
| `migrate backfill-provenance` | maintenance | FR-014: backfill provenance onto legacy acceptance-matrix.json invariants. |
| `migrate backfill-runtime-state` | maintenance | Seed legacy runtime state as events, verify fail-closed, and flip status_phase. |
| `migrate backfill-topology` | maintenance | Persist each legacy mission's MissionTopology into its meta.json. |
| `migrate backfill-verdict-provenance` | maintenance | Backfill stranded review verdicts into the event log (#8098). |
| `migrate backfill-wp-status` | maintenance | Seed the lane events a Mission's WP files lack, so the status snapshot counts every WP (#5 |
| `migrate ledger` | maintenance | Report the migration ledger: which setup steps have run, and their state. |
| `migrate normalize-lifecycle` | maintenance | Normalize legacy ``kitty-specs`` missions for the MVP lifecycle model. |
| `migrate rebaseline-dossier-hashes` | maintenance | One-time re-baseline of recorded dossier snapshot hashes (FR-009, WP05). |
| `migrate repin-hooks` | maintenance | Re-pin this repository's pre-commit hook to the current interpreter (#254). |
| `mission-type add` | generic | Supply Mission Type definitions to this project (copied into ``.kittify/mission-types/<id> |
| `mission-type close` | generic | Close a mission. Wraps FR-016 lifecycle teardown. |
| `mission-type current` | generic | Show currently active mission for a mission (auto-detects mission from cwd). |
| `mission-type follow-up` | generic | Record a follow-up commit or PR against a mission (FR-001). |
| `mission-type info` | generic | Show details for a specific mission without switching. |
| `mission-type list` | generic | List the Mission Types this project supplies (``.kittify/mission-types/<id>/``). |
| `mission-type record` | generic | Record a supplied Mission Type definition into an in-flight Mission (salvage after an upgr |
| `mission-type reopen` | generic | Re-open a merged/closed mission, returning it to an actionable state (FR-002). |
| `mission-type run` | generic | Start (or attach to) a Mission's run from the definition recorded in it at create. |
| `mission-type show` | generic | Show a Mission Type this project supplies: its steps, expected artifacts and path conventi |
| `mission-type switch` | dead/stub | [REMOVED] Switch active mission - this command was removed in v0.8.0. |
| `next` | generic | Decide and emit the next agent action for the current mission. |
| `ops log` | maintenance | Show operation history. |
| `ops undo` | dead/stub | Undo is not supported for git. |
| `orchestrator-api accept-mission` | machine | Accept a Mission once every WP is approved, done, or canceled with operator provenance. |
| `orchestrator-api append-history` | machine | Append a history entry via an ``InnerStateChanged`` ``note`` annotation. |
| `orchestrator-api artifact-read` | machine | Read bounded canonical content and its exact revision (absent is explicit). |
| `orchestrator-api artifact-submit` | machine | Submit design content through host placement, validators and commit authority. |
| `orchestrator-api cancel-decision` | machine | Cancel a decision (deemed no longer relevant) (FR-009). Wraps |
| `orchestrator-api check-prerequisites` | machine | Read-only mission-prerequisite context for ``/spec-kitty.analyze`` (FR-004). |
| `orchestrator-api consolidate-mission` | machine | Consolidate a lane-based mission into target. |
| `orchestrator-api contract-version` | machine | Return the current API contract version. |
| `orchestrator-api defer-decision` | machine | Defer a decision for later resolution (FR-008). Wraps |
| `orchestrator-api design-context` | machine | Read bounded resolved templates, governance and required interview slots. |
| `orchestrator-api design-status` | machine | Read-only design-phase status query (FR-010) -- mirrors ``list-ready``'s |
| `orchestrator-api design-validate` | machine | Check current canonical prerequisites without completing a lifecycle step. |
| `orchestrator-api interview-record` | machine | Record incremental interview answers through the existing decision service. |
| `orchestrator-api list-ready` | machine | List WPs that are ready to start (planned and all deps approved or done). |
| `orchestrator-api mission-state` | machine | Return the full state of a mission (all WPs, lanes, dependencies). |
| `orchestrator-api next` | machine | Query or advance exactly the same authority and lifecycle as native next. |
| `orchestrator-api open-decision` | machine | Open a new Decision Moment ledger entry, or return idempotently if one |
| `orchestrator-api plan` | machine | Scaffold plan.md for a mission -- an unenriched pass-through of ``setup_plan``. |
| `orchestrator-api record-analysis` | machine | Persist an ``/spec-kitty.analyze`` report, verified against disk (FR-005). |
| `orchestrator-api resolve-decision` | machine | Resolve a decision with a concrete final answer (FR-007). Wraps |
| `orchestrator-api resolve-workspace` | machine | Read-only: resolve a WP's lane workspace_path + prompt_path (+ lane fields). |
| `orchestrator-api specify` | machine | Create a mission scaffold, matching the host CLI's enriched ``specify --json`` contract. |
| `orchestrator-api start-implementation` | machine | Composite transition: planned->claimed->in_progress (idempotent). |
| `orchestrator-api start-review` | machine | Transition a WP from for_review to in_review (reviewer claims review). |
| `orchestrator-api tasks` | machine | Finalize WP task metadata -- an unenriched pass-through of ``finalize_tasks``. |
| `orchestrator-api transition` | machine | Emit a single lane transition for a WP. |
| `plan` | software-delivery | Scaffold plan.md for a Mission. |
| `plugin build` | generic | Build a Spec Kitty plugin bundle for a specific target harness. |
| `profile-invocation complete` | generic | Close an open invocation record. --invocation-id and --outcome are required. |
| `reconcile` | maintenance | Reconcile a mission dossier against its recorded snapshot (exit 0=parity, non-zero=diverge |
| `research` | software-delivery | Scaffold research artifacts from the mission type's shipped templates. |
| `retrospect backfill` | software-delivery | Author retrospective records for historical missions in bulk. |
| `retrospect create` | software-delivery | Author a retrospective for one completed mission. |
| `retrospect summary` | software-delivery | Cross-mission retrospective summary. |
| `review` | software-delivery | Validate a merged mission: WP lane check, dead-code scan, BLE001 audit. |
| `safe-commit` | generic | Commit only the requested files via Spec Kitty's safe-commit path. |
| `service fetch` | maintenance | Fetch and verify the pinned build of a service for this host into the cache. |
| `service status` | maintenance | Show the pin, the cache state and the running instance of a service (reads only: starts, w |
| `service stop` | maintenance | Stop this clone's running instance of a service. |
| `service vendor` | maintenance | Bump (or --check) pins/<service>.source.yaml from the service's own release; the only way  |
| `session-start` | machine | Emit spec-kitty orientation for the Claude Code SessionStart hook. |
| `session-stop` | machine | Emit the open-Ops reminder for the Claude Code Stop hook. |
| `spec-commit` | software-delivery | Commit spec artifacts to the mission's resolved placement. |
| `specify` | software-delivery | Create a Mission scaffold in kitty-specs/. |
| `tasks` | software-delivery | Finalize tasks metadata after task generation. |
| `upgrade` | maintenance | Upgrade a Spec Kitty project to the current version. |
| `validate-encoding` | maintenance | Validate and optionally fix file encoding in feature artifacts. |
| `validate-tasks` | dead/stub | LEGACY: Validate and repair directory/frontmatter lane mismatches. |
| `verify-setup` | maintenance | Verify that the current environment matches Spec Kitty expectations. |
| `workflow export` | dead/stub | Export a resolvable workflow YAML file. |
| `workflow import` | dead/stub | Import a workflow YAML into `.kittify/overrides/workflows`. |
| `workflow list` | dead/stub | List workflow ids available to a project. |
