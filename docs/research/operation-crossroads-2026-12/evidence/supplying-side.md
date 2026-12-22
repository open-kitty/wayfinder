---
okf_version: "0.2"
title: "Operation Crossroads, evidence: the supplying side and the Events seam"
description: "A delegate's record on what Charter's contract and Open Packs can express, three experiment definitions, and experiment X-C on Events. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, crossroads, charter, open-packs, events, definitions]
related:
  - research/operation-crossroads-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Crossroads research session, on the supplying side of commission sections 5A and 5C, and experiment X-C (profile `python-pedro`; the same model as the lead), 21 December 2026. Its text is unchanged; only the front matter and this note are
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

# 04 — The supplying side of definition-driven execution, and the Events seam

Delegate report to the Operation Crossroads lead. Commission §5A and §5C, the parts that do
not depend on the Core baseline. 21 December 2026.

- **Profile applied:** `python-pedro` (built-in; implementer). Wayfinder has no project
  charter, so the profile and the pack guidance are advice read at source, not governance in
  force. The profile's avoidance boundary ("architectural decisions") is respected: nothing
  below is a decision, and recommendations are labelled as mine.
- **Independence:** I share the lead's harness and common brief, not the lead's context or
  conclusions.
- **Labels:** *Observation* = what a source says or what a run printed. *Interpretation* =
  my conclusion. *Hypothesis* = unsourced. "Read, not run" is said where it applies.

Revisions read:

| Repository | Revision | Versions found there |
|---|---|---|
| `open-kitty/spec-kitty-charter` | `e36af03` | charter contract `0.2.0-SNAPSHOT` (after `0.2.0-rc.7`); packs contract `0.1.0-SNAPSHOT` (after `0.1.0-rc.4`) |
| `open-kitty/open-packs` | `d62f6a7` | foundation pack `3.14.0`; pinned to charter `service-v0.1.0-rc.7` |
| `open-kitty/spec-kitty-events` | `174aec1` | package `13.0.0` in `pyproject.toml` (not released, see 3.4); service line `[Unreleased]` after `service-v0.1.0-rc.4` |
| Core `main` / Saving Grace branch / RC9 | `eacde182` / `47def1b9` / `5876f31f` | pins and imports only; Core's implementation is not assessed here |
| Wayfinder | `d01c443` | D8 (Decided), ADR-0008 (Proposed) |

Outputs beside this file:
`/tmp/claude-0/s/766853066813/scratchpad/crossroads/definitions/` (the three definitions,
their README, the validator report, the probe log) and
`/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-c/` (the X-C scripts, logs, hypothesis).

---

## Headlines

1. **Charter can hold a lifecycle and its guards today, and validates them well, but it
   cannot say which mission type uses which lifecycle, and it serves neither to a consumer.**
   The released pack contract (`contract-packs-v0.1.0-rc.4`) has `lifecycle` and `guard`
   kinds with real checks. The mission-type schema is closed and has no field for a lifecycle
   reference, a branch, a back-edge, a work-unit move, a completion condition, a terminal
   outcome or an action. The API serves no read of a lifecycle or a guard.
2. **The missing fields are mostly decided, not undecided.** Charter ADR-0089 (accepted
   18 December 2026) and ADR-0050 (accepted 2 November 2026) name `work_package_lifecycle`,
   `work_package_moves`, `completes_when`, step `transitions`, `on_enter`/`on_exit`, and the
   aggregate read. None is in the schema at `e36af03`; the released validator refuses each
   as `unknown key`.
3. **Clockwork's "a lifecycle file that nothing reads" needs a small correction.** Charter's
   service does read and validate `*.lifecycle.yaml` and `*.guard.yaml` at pack load. Nothing
   *consumes* them: no Charter read serves them, no mission type can reference them, and none
   of the three Core checkouts contains a reader for either file kind.
4. **Every shipped Mission Type is a linear list of steps with artefact pre- and
   postconditions and prompts.** None names a lifecycle, a guard, a requirement kind, a
   branch or a completion condition. Three of the six have steps called `implement` and
   `review`, a fourth (`plan`) reuses `specify`, `plan` and `review`, and five end in `accept`.
5. **Three materially different definitions now exist and pass Charter's own released
   validator** (`pack-doctor 0.1.0-rc.7`, exit 0, 0 violations) as far as the contract
   reaches. Fifteen contract gaps are listed, each tied to a refusal or an absent read.
6. **X-C: partly confirmed, and the refusal is exactly where Event Horizon said it would be.**
   Released Events `12.0.0` refuses every non-incumbent state name on every state-carrying
   entry point (payload model, conformance validator, ledger append, both reducers). It
   accepts step-level facts with free-string step ids (`NextStepIssued`, `PhaseEntered`)
   and folds them. Its generic envelope and ordering primitives are lifecycle-neutral, but
   its one durable write path refuses any event type outside a closed registry (94 entries in
   `12.0.0`).
   Record-level continuity exists only inside the lane-typed fold.
7. **Events holds the lane vocabulary in at least seven places and an edge table in two,
   plus a full port of Core's guards in Java** (this confirms Event Horizon's duplication
   table at a later revision; see 3.0). The Python status diary fold, the one Core
   reduces with, does not consult the edge table at all: it is closed on *names* and neutral
   on *moves*.
8. **Events `13.0.0` is not released.** The checkout says `13.0.0` and its README gives a
   release URL; that URL answers 404 and `v12.0.0` answers 200. Core `main` and the Saving
   Grace branch both lock `12.0.0`.

---

## Part 1 — What a supplied definition can express today

### 1.1 Charter: the contract

**Two contracts, versioned apart** (observation; `spec-kitty-charter` `e36af03`):

- The *packs contract*, `contracts/packs/`: `file-kinds.yaml` and 29 JSON Schemas for pack
  files. Top changelog heading `0.1.0-SNAPSHOT`, after `0.1.0-rc.4`
  (`contracts/packs/CHANGELOG.md`). This is what an author writes against.
- The *charter contract*, `contracts/charter/`: the OpenAPI document and its scenarios.
  `info.version: 0.2.0-SNAPSHOT`, after `0.2.0-rc.7` (`contracts/charter/openapi.yaml`,
  `CHANGELOG.md`). This is what a consumer reads through.

**What is released and what Core pins** (observation):

| Consumer | Charter service | Charter client | Source |
|---|---|---|---|
| Open Packs `d62f6a7` | `service-v0.1.0-rc.7` at `40c66b7e…`, with `contract-packs-v0.1.0-rc.4` and `contract-charter-v0.2.0-rc.7` | — | `charter.lock.yaml`; `CHANGELOG.md` "pinned to charter release `service-v0.1.0-rc.7`" |
| Core `main` `eacde182` | `service-v0.1.0-rc.6` at `956ec718…`, `requires_core: '>=4.0.0rc10,<5'` | `openkitty-charter-client==0.2.0rc6` (extra `charter`; locked `0.2.0rc6`) | `pins/charter-service.source.yaml`; `pyproject.toml`; `uv.lock` |
| Core Saving Grace `47def1b9` | identical pin file to `main` | `0.2.0rc6` | same paths |
| Core RC9 `5876f31f` | no `charter-service` pin file | none | `pins/` holds `read-service` only |

The Charter checkout has no tags (a single-commit clone), so tag-to-commit mapping is taken
from the consumers' pin files, not verified against Charter's history. Charter's changelog
says of rc.7: "a client generated from `0.2.0-rc.6` cannot parse the agent profiles and
mission types this release answers" and "Core 4.0.0 stays qualified against service
`0.1.0-rc.6` with client `0.2.0rc6` only" (`contracts/charter/CHANGELOG.md`, section
`0.2.0-rc.7`). *Interpretation:* Open Packs and Core are one Charter release apart today;
the difference (requirement kinds, skill `expands_to`, profile `excluding`) does not touch
lifecycles or guards.

**The mission-type file** (`contracts/packs/schemas/mission-type.schema.json`; closed at
every level, `"additionalProperties": false`):

| Field | What it carries |
|---|---|
| `id`, `title`, `description`, `content` | Identity and "Standing context for the agent of every step" |
| `steps` | "The sequence: the list order is the run order." (line 424) |
| `on_demand_steps` | "Steps invoked by an explicit command, outside the sequence" |
| `requires_substantive_spec` | `const: true` or absent |
| `requirement_kinds` | Each `{prefix, term, coverage: gated|reported|untracked}` (ADR-0092, accepted 20 December 2026) |
| `path_conventions` | Five fixed directory names: `workspace, tests, deliverables, documentation, data` |
| `expected_output_artifacts` | "The mission's own postconditions, not tied to a step" |
| Step: `id`, `title`, `description`, `role`, `model_tier` | `role` is an open token; `model_tier` one of four |
| Step: `prompt_path`, `guidelines_path` | Markdown companions |
| Step: `expected_input_artifacts` / `expected_output_artifacts` | "The step's preconditions" / "postconditions": `{artifact_key, path_pattern, blocking?}`, outputs also `artifact_class` (`input, output, evidence, workflow, runtime`) and `template_path` |
| Step: `substeps` | Flat list: `{id, description, command?, inputs?, delegates_to?, guidance?}`; `delegates_to.kind` is one of six guidance kinds |

There is no `transitions`, `depends_on`, `work_package_lifecycle`, `work_package_moves`,
`completes_when`, `submachine`, `on_enter`, `on_exit`, completion or outcome field. Checked
two ways: by reading the schema, and by running the released validator on a pack with each
field added (probes P01–P06, all refused `artifact_schema_error … unknown key`).

**The lifecycle file** (`contracts/packs/schemas/lifecycle.schema.json`): "A declared,
reusable state machine (ADR-0050 decision 17) … A mission step runs it as a submachine; the
client runs and enforces it." `{id, title, description?, initial, states[], transitions[]}`;
a state is `{id, title, description?, terminal?}`; a transition is
`{from: state | [states] | "*", to, event?, guard?: [{ref, config?, blocking?}]}`. `event`
is "a free token the client interprets". State ids are free (`^[a-z][a-z0-9]*([_-][a-z0-9]+)*$`,
minus YAML 1.1 boolean words). No action, no outcome, no per-state metadata.

**The guard file** (`contracts/packs/schemas/guard.schema.json`): "An enforced check a
transition names (ADR-0054) … failing closed." `{id, title, description?, interface: "guard/1",
implemented_by, config_schema?, limits?: {timeout_seconds, network}, on_indeterminate?}`.
`implemented_by` is `asset:<id>` or one of six `builtin:` ids in the schema's own pattern:
`transition-context-complete, dependency-ready, implementation-ready, review-approved,
review-ref, spec-kitty-pre-review`. An asset implements a guard only with an `executable`
block; its `runtime` allowlist is `["python"]` (`asset.schema.json`, `$defs.Executable`).

**What is validated** (observation; `service/missions/src/main/java/ai/speckitty/charter/missions/domain/Lifecycle.java`,
`RULES` and `requireWellFormedMachine`, and the 25 probes in
`definitions/contract-probes.log`, run on the released `pack-doctor 0.1.0-rc.7`):

| Rule | Evidence |
|---|---|
| Unknown keys refused everywhere | P01–P06, P10–P12, P34 |
| At least one terminal state | P14: "A lifecycle declares at least one terminal state." |
| Every state reachable from `initial` | P13 |
| Deterministic: one target per state and event | P15: "'challenged' on 'sufficient' leads to both 'accepted' and 'rejected'" |
| Nothing leaves a terminal state | P16 |
| A named guard must exist in the pack | P18 |
| A guard entry's `config` must fit the guard's `config_schema` | P19: "minimum at /min_opposed" |
| A guard's asset must exist and declare `executable` | P31, P32 |
| `builtin:` ids and runtimes are closed lists | P30, P33 |
| Cross-pack guard reference | P20: refused, "a pack-qualified reference; it is refused until the pack…" |
| **Not** checked: liveness (a state that can reach no terminal state) | P17 accepted; ADR-0089 decision 12 says this is deliberate |
| **Not** checked: any tie to an events vocabulary | P21 accepted; ADR-0089 decision 9 |
| **Not** required: an `event` on a transition | P22 accepted |
| **Not** checked: that any mission type uses the lifecycle | the baseline pack passes with three unreferenced lifecycles |

**What is served to a consumer** (observation; `contracts/charter/paths/`):

- A mission type, in a pack and under an activation: `getPackMissionType`,
  `getEffectiveMissionType` (`…/artifacts/mission_type/{missionTypeId}`), with
  `requirementKinds`, `expectedOutputArtifacts`, and each step as a summary linked to
  `getEffectiveMissionStep` (`…/steps/{stepId}`: role, model tier, prompt, guidelines,
  expected inputs and outputs, substeps).
- Per step under an activation (`…/missionTypes/{missionType}/actions/{action}/…`):
  `getEffectiveStepPrompt`, `getEffectiveActionContext` (the governance in scope),
  `selectAgentProfileForStep`; and skeleton reads.
- **No read of a lifecycle or a guard.** The templated item read says "The kinds this read
  serves are tactic, directive, styleguide, paradigm, toolguide and procedure"
  (`packs_packId_artifacts_kind_artifactId.yaml`, line 17). `guard` and `lifecycle` appear
  only in the kind taxonomy, as kinds "in force with their pack" that no graph document may
  declare (`schemas/TaxonomyKind.yaml`, `schemas/KindRow.yaml`), and they are not in
  `ActivatableKind`. No file under `contracts/charter/paths` or `schemas` describes a
  lifecycle state, transition or guard entry.
- `client-java/` contains nothing mentioning a lifecycle. The Python client
  `openkitty-charter-client 0.2.0rc6` was not inspected (not installed here); it is generated
  from the same OpenAPI, so I expect the same absence. *Hypothesis until checked.*

**What Charter has decided and not built** (observation; ADR texts at `e36af03`):

- ADR-0050 (accepted 2026-11-02): step `transitions` `{to, on?, guard?, on_transition?}`
  (decision 8); absent means next in list (9); explicit entries add branches and back-edges
  (10); reserved `end` (11); blocking expected artefacts are "the simplest built-in guard"
  (13); `on_enter`/`on_exit`/`on_transition`, where "An action only emits" (15, 16).
- ADR-0089 (accepted 2026-12-18), which turns the Event Horizon direction into Charter
  decisions: `work_package_lifecycle: {lifecycle, add_guards?}` on the mission type (1);
  "Absent means the mission has no work-package lifecycle. It does not mean a default
  lifecycle" (2); `work_package_moves` (4); `completes_when: {work_packages_in: […]}` (5);
  "Guards attach to transitions" (6); cross-pack references (10); "The charter serves the
  complete definition a governed executor interprets" (11); "No universal liveness rule",
  terminal states to declare their outcome, "Its field and vocabulary wait for the ruling"
  (12). Its own context section records the gap: "L-1. A mission type cannot name a
  work-package lifecycle at all"; "L-6. The service serves no read of a lifecycle, a guard
  or a mission type with its lifecycle, so a governed executor cannot obtain the definition
  from Charter"; "Nothing of the step-held shape is built".
- ADR-0089, "Not decided here": "the progression facts an executor records and how they
  reference the definition used, override representations … continuity, and projection
  contracts."

### 1.2 Open Packs: what is authored

Observation, `open-packs` `d62f6a7`. Six mission-type files exist; the seventh path in my
brief, `packs/spdd/missions/software-dev`, holds five step enhancements (a prompt fragment
each for `specify, plan, tasks, implement, review`), not a mission type.

| Mission Type (pack) | Steps in run order | On-demand | Substeps | Role per step | Blocking artefacts | `requirement_kinds` | Lifecycle named | Guards bound |
|---|---|---|---|---|---|---|---|---|
| `software-dev` (foundation) | discovery, specify, plan, tasks, analyze, implement, review, accept | charter, tasks-finalize, tasks-outline, tasks-packages, retrospect | on 5 steps | only implement, review | yes | none | cannot | none |
| `research` (foundation) | scoping, methodology, gathering, synthesis, output, accept | retrospect | on 5 | researcher ×4, reviewer | yes | none | cannot | none |
| `plan` (foundation) | specify, research, plan, review | — | on all 4 | none | yes | none | cannot | none |
| `documentation` (writing) | discover, audit, design, generate, validate, publish, accept | retrospect | on all 7 | yes | yes (one non-blocking) | none | cannot | none |
| `qa` (qa) | discovery, specify, plan, tasks, implement, review, accept | — | on all 7 | yes | yes (one non-blocking) | none | cannot | none |
| `cave-dev` (cave-kitty) | discovery, specify, plan, tasks, analyze, implement, review, accept | — | none | yes | yes | none | cannot | none |

- **Ordering and dependencies.** List order only. The only dependency expression is the
  artefact chain: a step's blocking `expected_input_artifacts` are an earlier step's blocking
  outputs (for example `tasks` needs `input.spec.main` and `output.plan.main`).
- **Lifecycle.** One file, `packs/foundation/lifecycles/work-package.lifecycle.yaml`: nine
  states (`planned, claimed, in_progress, for_review, in_review, approved, blocked, done,
  canceled`), 13 transition entries, events `claim, start, start_review, approve, complete,
  changes_requested, reset, block, cancel` (one transition, `in_progress → for_review`, has
  none). Its description says it mirrors Core: "The lanes a work package moves through, as
  core's status model names them", and that it omits checks Core makes ("the actor,
  workspace and reason checks … which this lifecycle does not declare"; "Core also requires
  a structured review result on every move out of in_review, which no built-in guard
  checks"). *Interpretation:* the shipped lifecycle is a description of the incumbent
  machine, admitted by its own text to be incomplete, not a definition the machine runs from.
- **Guards.** Five files, all `builtin:`: `dependency-ready` (on `planned→claimed`,
  `claimed→in_progress`), `implementation-ready` and `spec-kitty-pre-review`
  (`in_progress→for_review`; the latter `on_indeterminate: pass`), `review-approved` (every
  move to `approved` and `done`), `review-ref` (rewinds to `in_progress`, and
  `approved→planned`). The sixth built-in id, `transition-context-complete`, has no guard
  file. No asset-backed guard is shipped anywhere.
- **Actions and prompts.** Each step has a prompt; most have substeps. A substep's `command`
  is a literal string, and those strings name the incumbent CLI: `spec-kitty charter context
  --action <step>` as the first substep of nearly every step, and `spec-kitty agent tasks
  move-task {wp_id} …` as the `status-transition` substep of `software-dev`'s `implement`
  and `review`, `spec-kitty agent mission finalize-tasks` in `tasks`. *Interpretation:* the
  shipped definitions invoke the transition through a named Core command inside prompt
  material; the definition does not state the move.
- **Completion.** Mission-level `expected_output_artifacts` exist on four types, none
  blocking. The last step is `accept` in five types.
- **Graph documents.** `mission_type.graph.yaml` gives each type a `requires` edge to each of
  its steps as an `action` node (the validator demands this: `mission_step_unlinked`
  otherwise) and `scope` edges to governance; `action.graph.yaml` scopes governance
  artefacts to each step (179 `scope` edges, 6 `instantiates`). "Action" in Charter's
  vocabulary is a step as a scope of governance, not D8's "what a step or transition
  entails".
- **Requirement kinds.** None declared: "No mission type declares `requirement_kinds` yet
  (#443)" (`CHANGELOG.md`).

**Does anything read the lifecycle file now?** Observation:

- Charter: yes, for validation. `file-kinds.yaml` classifies `**/*.lifecycle.yaml` and
  `**/*.guard.yaml`; `service/packs/…/infra/storage/LifecycleYaml.java`,
  `LifecycleBinding.java` and `service/missions/…/domain/Lifecycle.java` load and check
  them; `pack-doctor` refuses a malformed one (probes P13–P19). No, for serving: 1.1.
- Core: `grep -rl 'lifecycle\.yaml|\.guard\.yaml|work-package\.lifecycle'` over `src/` of
  the three Core checkouts returns nothing. Read by grep, not traced.
- Open Packs: no mission type can reference it (the field does not exist).

*Interpretation:* Clockwork's finding stands in substance (no executor or consumer reads the
file) and should be worded "validated by Charter, consumed by nothing".

### 1.3 The six D8 concerns

"Decided, not built" = an accepted Charter ADR names the field; the released schema lacks it.

| D8 concern | The Charter contract can carry (released) | Open Packs authors today | Missing for a generic loop |
|---|---|---|---|
| **Steps** | Ordered steps and on-demand steps with id, title, description, role, model tier, prompt, guidelines, substeps. Served. | Yes, fully, in six types. | Nothing structural. *Interpretation:* step identity leaks method: three of six types have `implement` and `review` steps, and Clockwork found Core keys behaviour on those names. |
| **Progression** | "The list order is the run order." Blocking input artefacts as implicit preconditions. | List order and artefact chains only. | Branches, back-edges, an end state (ADR-0050 d8–11: decided, not built). Conditions on a mission-level move over work-unit states: no decision found. No `depends_on`. |
| **Lifecycle** | A full `lifecycle` kind: states, initial, terminal flags, transitions with free event tokens. Validated. **Not served. Not referenceable from a mission type.** | One lifecycle, the incumbent nine lanes, self-described as a partial mirror of Core. | The reference from the mission type (ADR-0089 d1), the read (d11), cross-pack reuse (d10): decided, not built. Terminal outcomes: direction only (d12). How work units come to exist and depend on each other: no decision found. |
| **Guards** | A `guard` kind bound to lifecycle transitions by `{ref, config, blocking}`; asset-backed (Python, `guard/1`) or one of six built-ins; `config_schema` enforced. Validated. **Not served.** | Five built-in guards on the incumbent lifecycle. No asset-backed guard. | Guards on mission-level transitions (no place to put them: there are no such transitions). The `guard/1` input: ADR-0054 d4 lists it in prose ("the mission type, the step or lifecycle, `from`, `to`, `on`, the work-package id … the repository root, the changed files, and the entry's `config`"); no key names are published and a guard cannot declare the facts it needs (P34). `add_guards` per mission type (ADR-0089 d6): decided, not built. Whether the built-in list is part of the contract is open in Wayfinder (Keystone research Q11). |
| **Actions** | Prompt text, role, substeps with literal `command` strings and `delegates_to` guidance. Served (`getEffectiveStepPrompt`, `getEffectiveMissionStep`). | Yes; the commands name incumbent CLI verbs. | A declaration of what a step entails that an executor can act on without reading prose: kind of execution (agent, deterministic, human, external), per unit or per undertaking, needed capability. `on_enter`/`on_exit`/`on_transition`, emit only (ADR-0050 d15–16): decided, not built. Which step performs which move (ADR-0089 d4): decided, not built. |
| **Completion** | Blocking `expected_output_artifacts` per step and per mission. | Step-level blocking outputs; mission-level outputs none blocking; a final `accept` step. | Step completion over work-unit states (ADR-0089 d5): decided, not built. An undertaking completion condition and undertaking terminal outcomes: no decision found; Wayfinder holds the shared-outcome question open (Keystone research Q10). |

*Interpretation, mine:* at the released contract, a generic loop given only what Charter
serves could do one thing: walk a list of steps, checking blocking artefacts before and
after each. Everything that distinguishes the three definitions of Part 2 from one another
beyond step names (loops, a second state machine, guards, different endings) is either in a
pack file Charter validates but does not serve, or cannot be written at all.

*A point for the lead (interpretation):* D8 says "supplied configuration from Charter".
ADR-0089 d11 agrees ("the executor needs no source other than the charter"). Until that read
exists, an experiment that reads `*.lifecycle.yaml` from a pack directory is testing the
executor, not the Charter seam. X-A and X-B should say which they claim.

---

## Part 2 — The experiment inputs

In `/tmp/claude-0/s/766853066813/scratchpad/crossroads/definitions/`. Its `README.md` is the
per-definition account of what is contract-valid and what is extension; this is the summary.

| Definition | Steps | Work-unit lifecycle | Guards | Ending |
|---|---|---|---|---|
| `software-delivery` (control) | the shipped eight, copied from `software-dev` at `d62f6a7` | `work-package`, byte-for-byte copy: 9 states | the five shipped built-ins | `merged` / `cancelled` |
| `architectural-research` | `frame-question, investigate, challenge-findings, publish-findings`, with a back-edge | `research-inquiry`: `proposed → investigating → challenged → accepted | rejected`, loop `challenged → investigating` | `evidence-cited`, `opposed-review-recorded` (asset-backed, config-checked) | `published` / `inconclusive`; completes even if every line is rejected |
| `retirement` | `inventory, characterise-guarantees, remove, qualify-absence`, with a back-edge | `liability`: `identified → characterised → removed → absent`, plus `retained` and a `residue_found` return | `kept-guarantees-covered`, `absence-demonstrated` (asset-backed) | `liability-absent` / `partly-retained` / `abandoned`; fulfilment is an absence re-checked at completion |

**How validated.** Charter's released `pack-doctor 0.1.0-rc.7` (the jar Open Packs pins;
SHA-256 matches `charter.lock.yaml`), `validate --pack … --round-trip --full`, offline:
exit 0, checks `PACK, CLOSURE, REFERENCES, RELATIONS, ROUND_TRIP`, 0 violations, 0 warnings
(`definitions/pack-doctor-report.yaml`). The four guard scripts were run by hand against the
`guard/1` exit codes: pass 0, fail 1, unreadable request 2. Not done: registration with a
running Charter service, activation, an API read.

**Two layers.** The pack holds only what the contract accepts. Everything else is in
`extensions/<id>.d8-extension.yaml`, each key carrying a `standing` line naming the Charter
ADR that decides it, or "no Charter decision". `resolved/<id>.definition.json` joins the
two for an executor. The 15 gaps (G1–G15) are tabled in the README with the probe that
shows each refusal. Where an accepted ADR already names a field I mirrored its shape with a
neutral noun (`work_unit_moves` for `work_package_moves`), so the extension is as close to
the decided direction as I could keep it without pretending it is built.

**Choices the lead should know about** (mine):

- The control's id is `software-delivery`, not `software-dev`, so an executor that matches
  the shipped id is exposed.
- The control is trimmed of `guidelines_path`, `template_path` and substep `delegates_to`
  so the pack stands alone. Its steps, order, roles, artefact conditions, substep commands,
  lifecycle and guards are the shipped ones.
- The research and retirement definitions put rework in the lifecycle (as ADR-0089 d8
  directs) *and* have a mission-level back-edge, because the Architect's D8 research example
  draws one. An executor has to handle both.
- The extension's condition vocabulary is the minimum that writes these three cases. It is
  not a proposal.

---

## Part 3 — The Events side of the seam

### 3.0 Relation to Operation Event Horizon

I checked my Part 3 against Event Horizon's findings table after writing it
(`wayfinder` `d01c443`, `docs/research/operation-event-horizon/findings.md`, rows C-1 to C-8
and the duplication table; the rest of those pages I did not read in full). It read Events at
`a03a49ba` (package `12.0.0`, services `service-v0.1.0-rc.4`) and probed the installed
`11.5.0`. Most of 3.1 to 3.3 **confirms** it at a later revision; this is what differs:

| Event Horizon | Here |
|---|---|
| C-5 "Events is partly neutral already": unknown `event_type` tolerated "outside the strict profile", `diary.reduce` "applies no edge table". Marked *read from source* | **Run** on released `12.0.0` and on the `13.0.0` checkout (A9, D6, D9, B1–B5). Added: the strict profile is the one durable write path, `persistence.append_event`, and it refuses unregistered types (B3, B4) |
| C-4 "Mission-level FSMs are configurable today, with open-string phases in Events" | Confirmed by run through `PhaseEntered` and `NextStepIssued`, including a loop; added that neither carries continuity, a work-unit identity or an outcome (B10, B12, addendum) |
| C-2 "A pack cannot bind a lifecycle to a Mission Type, and Charter does not supply lifecycles" | Still true at Charter `e36af03` and the released rc.7 validator (P01), **after** ADR-0089 was accepted to change it |
| C-6 the mirror is declared; the Java `LaneMachine`, `Guards` | Same reading; not run by either of us |
| "`spec-kitty-events` issue 331 and a 13.0.0 are not present at the Events revision read" | Now present on Events `main` (`174aec1`), still unreleased; its fold changes nothing for a non-incumbent lifecycle |
| "the write port is unbound: 'Open-core binds none …'" (Core `src/runtime/next/event_bridge.py`) | Not re-checked; it bears on checklist item 13 |

New here, as far as I can tell: the record-level guarantee map (3.2), the reducer
classification (3.3), the `13.0.0` release status (3.4) and the smallest-surface table (3.5).

### 3.1 Where Events encodes state names and an edge table

Observation, `spec-kitty-events` `174aec1`. Line numbers are conveniences.

| # | Where | What | Enforcing? |
|---|---|---|---|
| 1 | `src/spec_kitty_events/status.py`, `class Lane` (l.248) | Ten lanes: `genesis` + nine | Type of `StatusTransitionPayload.from_lane/to_lane`: construction refuses other names |
| 2 | `status.py`, `_ALLOWED_TRANSITIONS` (l.617) | **Edge table**, 30 pairs incl. `(None, planned)`. Comment: "Mirrors core's lane machine: `allowed_targets()` per state in `src/specify_cli/status/wp_state.py` of spec-kitty at pin 512567ee… Core's write service is the write authority; this table is a read-side mirror" | Used by `validate_transition` |
| 3 | `status.py`, `_REVIEW_REJECTION_FAMILY`, `_REVIEW_REF_GATED_REWINDS`, `TERMINAL_LANES`, and the model rule "to_lane in {'approved', 'done'} requires evidence" | Guard-like rules keyed on lane names | `validate_transition`; the payload model |
| 4 | `src/spec_kitty_events/diary.py`, `class Lane` (l.157) | A second enum: the ten plus `uninitialized` | `StatusEvent._coerce_lane` (l.607): `Lane(value)` |
| 5 | `diary.py`, `_order_transitions` / `_approved_departure_sort_at` (l.1770–1870) | Ordering rules that name `Lane.APPROVED` | Inside the fold |
| 6 | `schemas/lane.schema.json`, `schemas/status_transition_payload.schema.json`, `producer_contract/data/lane.transitioned.v1.schema.json`, `wp.innerstate.changed.v1.schema.json`, `harness.observed.v1.schema.json` | JSON Schema enums of the lanes | Conformance validation; `contracts/lane-vocabulary.md` says a test pins them to `Lane` |
| 7 | `service/domain-model/…/model/Lane.java`; `service/command-cli/…/domain/authority/LaneMachine.java` | **Second edge table**: "The 11-lane, 29-edge machine ported from core's WPState.check_transition" | The JVM write service's `check` (read, not run) |
| 8 | `service/command-cli/…/domain/authority/Guards.java` | A Java port of Core's guards per source lane (dependencies, subtask completion, reviewer approval, review-result consistency) | Same (read, not run) |
| 9 | `service/event-log/…/readmodel/reducer/StatusReducer.java` | Java port of `diary.reduce_parsed`, with the `Lane.APPROVED` ordering | The read service Core pins (read, not run) |
| 10 | `contracts/tools/enum_pins.json`: `StatusLane`; `mission-write` `WriteOperation: ["transition", "start_implementation", "start_review"]` | Contract enums | OpenAPI contracts |

Events' own contract claims the vocabulary: "There is exactly one canonical **wire/event**
lane vocabulary. This contract package owns that vocabulary" (`contracts/lane-vocabulary.md`,
"Rule"). Core agrees from its side: "The `spec_kitty_events` package is the lane authority"
(`core-sg` `47def1b9`, `src/specify_cli/status_lanes.py`, module docstring, l.3).

*Interpretation:* Clockwork's "a second copy of its edge table in the Events package" is
right and understated. There are two edge tables in the Events repository (Python and Java),
each described in its own comment as a port of Core's, and the Java one brings Core's guards
with it. This sits squarely against ADR-0008 §3 and D8 ("Events validates record continuity,
not transition legality"); Events' own `COMPATIBILITY.md` (`13.0.0` section) calls what
remains "a remnant due for retirement, which a separate undertaking addresses".

**Which entry points enforce the edge table, and which do not** (observation; each row was
run on released `12.0.0`, see 3.5):

| Entry point | State names | Edge table |
|---|---|---|
| `status.StatusTransitionPayload(...)` | closed (enum) | no |
| `status.validate_transition(payload)` | closed | **yes**; `force=True` skips the edge check (A7, A8) |
| `conformance.validate_event(p, "WPStatusChanged")` → `validators.py` l.429 | closed | **yes** |
| `persistence.append_event(WPStatusChanged)` → `_validate` → `validate_event(strict=True)` | closed | **yes** (A10 refused: "Transition Lane.PLANNED -> Lane.IN_REVIEW is not allowed") |
| `status.reduce_status_events(envelopes)` | closed: a bad name becomes a `TransitionAnomaly`, the event is skipped (A5) | **yes**: l.1004 |
| `diary.reduce(rows)` / `diary.reduce_parsed` (the fold Core imports) | closed: `DiaryError` "'proposed' is not a valid Lane" (A4) | **no**: `claimed → done` and `claimed → approved`, neither an edge, both fold (A9, D6); leaving a terminal lane unforced folds too (D7) |
| `lifecycle.reduce_lifecycle_events` (`PhaseEntered`) | free string | no |
| `mission_next.reduce_mission_next_events` (`NextStepIssued`) | free string | no |
| `models.Event`, `storage.InMemoryEventStore`, `clock`, `ordering`, `topology`, `conflict`, `merge` | none | none |

### 3.2 Record-level guarantees, separate from legality

Observation unless marked. "Lane path" = `diary.py`; "generic" = the envelope modules.

| Guarantee | Implemented where | Lifecycle-neutral? | Observed |
|---|---|---|---|
| **Integrity of a written record** | `persistence.append_event`: validate fully, serialise canonically (`sort_keys`, ASCII, one LF), then one `O_APPEND` write; "a refused event never touches the file"; refuses a torn tail (`_refuse_torn_tail`, l.199). The docstring states its limits: "the torn-tail check is advisory under concurrent writers (it runs before the write, not under a lock)". No hash chain or signature anywhere in the package (grep). The JVM write service adds `fsync`, the Mission lock and rollback (`service/command-cli/README.md`; read, not run). | The mechanics are neutral; the gate in front is not: `build_record` l.176 refuses any `event_type` outside the registry | A3: refused, no file created. B3, B4: "unknown or unregistered event type" |
| **Attribution** | Envelope: `node_id`, `build_id`, `project_uuid`, `correlation_id`, `causation_id` (`models.py`, `class Event`). Lane rows: `actor` (string or `{role, profile, tool, model[, profile_source]}`, `diary.decode_actor`). | Envelope neutral; `actor` is on the lane payload | Not separately probed |
| **Ordering** | Generic: `LamportClock`, `ordering.canonical_order_key`, `total_order.order_rows` (CloudEvents rows, contract `contracts/total-order.md`), `topology.topological_sort` (by `causation_id`). Lane path: `(at, event_id)` with the `approved`-departure lift | Generic: yes. Lane path: names `Lane.APPROVED` | C1, C2 pass on research facts |
| **Continuity** | Lane path only: `_arbitrate_event` (l.1506): a transition applies "when its `from_lane` continues the lane in force", else `LOST_ON_CONTINUITY`. Its docstring: "Record-level continuity, independent of the lane vocabulary". Exemptions: `force=True`, and a real event against a `migration:` seed. | The rule is neutral in logic (string equality) but reachable only through rows already coerced to the closed `Lane` | D2: the discontinuous row is dropped. No continuity check exists for `PhaseEntered` (B10) or in any generic module |
| **Idempotence / duplicates** | Lane path: `_dedup_transitions` (first occurrence by `event_id`; seeds by canonical minimum). Generic: `status.dedup_events`; `EventStore.save_event` "idempotent - duplicate event_id overwrites". `append_event` itself does not deduplicate. `lifecycle.reduce_lifecycle_events` deduplicates (B11). | Generic helpers neutral | D1, C1, B2, B11 |
| **Missing predecessor** | Lane path: dropped by continuity (and, in the `13.0.0` checkout only, logged as a `WARNING`). Generic: `topological_sort` silently orders what it has | Lane only | D2; C3: sorted without complaint, the gap is not reported |
| **Competing writes** | Lane path: of two exits from one lane, "the one folded first applies and the other is dropped", independent of file order. Generic: `conflict.is_concurrent`, and `merge.state_machine_merge(events, priority_map)`, whose ranking the **caller** supplies | The generic merge is neutral and takes the lifecycle's priorities as data | D3 = D4 (`for_review` wins in both file orders). C4 true; C5 picks `rejected` from a caller-supplied map; C6 refuses a map lacking the states |
| **Exceptional records** | `force=True` rows are never dropped by the fold (D5). `COMPATIBILITY.md`: "Both exceptions wait on the semantics of exceptional records." | Open, per Events' own text and Wayfinder's worklist | D5 |

*Interpretation:* Events already contains, in `_arbitrate_event`, the record-level rule the
Event Horizon direction asks for, written to be independent of the vocabulary. What makes it
unusable for another lifecycle is not the rule but the typed row in front of it and the
`Lane.APPROVED` special case in the ordering beside it.

### 3.3 Reducers and projections

| Reducer | Compiles against the closed lane list? | Note |
|---|---|---|
| `diary.reduce` / `reduce_parsed` → `State` | Yes (`Lane` type; `Lane.APPROVED` ordering; claim and review-verdict slots are software-delivery concepts) | The one Core imports (`status/reducer.py`); ported twice to Java |
| `status.reduce_status_events` → `ReducedStatus` | Yes, and runs the edge table | Older envelope-based reducer |
| `lifecycle.reduce_lifecycle_events` → `ReducedMissionState` | Mission level: no (`current_phase`, `phases_entered` are strings). It delegates work-package state to `reduce_status_events`, so that half is closed | `MissionStatus` is its own closed enum |
| `mission_next.reduce_mission_next_events` → `ReducedMissionRunState` | No: `step_id` is a free string; `MissionRunStatus` is `running | completed` | Used by Core's runtime engine. `MissionRunCompleted` has no outcome field and refuses one (addendum run) |
| `project_lifecycle` event types | Not lanes, but **step names as event types**: `SpecifyStarted/Completed`, `PlanStarted/Completed`, `TasksStarted/Completed`, `WPCreated`, `ReviewerSelfApproval` | Core emits them from `status/lifecycle_events.py` |
| `decisionpoint`, `dossier`, `glossary`, `collaboration`, `mission_audit`, `retrospective` reducers | Not read in depth | Out of scope for the lane question |
| JVM `StatusReducer.java` (read service), `TransitionFold.java`, `StateProjections.java` (write service) | Yes | Read, not run |

### 3.4 Released versions and what Core pins

| Core checkout | `pyproject.toml` | `uv.lock` | `pins/read-service.source.yaml` |
|---|---|---|---|
| `main` `eacde182` | `spec-kitty-events>=12.0.0,<13` | `12.0.0` (index `open-kitty.github.io/spec-kitty/simple/`) | `service-v0.1.0-rc.5` at `c4ae9879…`, repository `open-kitty/spec-kitty-events` |
| Saving Grace `47def1b9` | `>=12.0.0,<13` | `12.0.0` | `service-v0.1.0-rc.5` at `c4ae9879…` |
| RC9 `5876f31f` | `>=11.5.0,<12` | `11.5.0` (PyPI) | `service-v0.1.0-rc.4` at `ed9355fc…`, repository `spec-kitty/spec-kitty-events` |

- **Package line.** `CHANGELOG.md` top released section: `[12.0.0] - 2026-12-16`, with
  `[Unreleased]` above it empty. `pyproject.toml`, `COMPATIBILITY.md` and `README.md` say
  `13.0.0`. The release asset
  `…/releases/download/v12.0.0/spec_kitty_events-12.0.0-py3-none-any.whl` answered HTTP 200;
  the `v13.0.0` URL the README prints answered 404 (checked 21 December 2026). *Interpretation:*
  `13.0.0`, the interim correction of Events #331, is on Events `main` and not released;
  Core's `<13` range would not take it in any case. `COMPATIBILITY.md` lists conditions "on
  core's move to `13.0.0`, for core to meet" (fork checks on every path that unions status
  logs).
- **Service line.** `service/CHANGELOG.md` at `174aec1` lists `service-v0.1.0-rc.4` as its
  newest release under an empty `[Unreleased]`, yet Core pins `service-v0.1.0-rc.5`. The
  Events checkout is a single-commit clone, so I could not see where rc.5 was cut from.
  **Unresolved discrepancy**, flagged for the lead.
- **Imports.** Core's consumption by module (counts of import statements in `src/`):
  `main` and RC9 identical (13 from the package root, 5 `decisionpoint`, 4 each `status`,
  `project_lifecycle`, `mission_next`, 3 `persistence`, 3 `lifecycle`, 2 `diary`,
  2 `decision_moment`, 1 `zeitgeist_attrs`, 1 `conformance`); the Saving Grace branch has
  7 from the root, 3 `mission_next` and **no** `persistence` import. This is a count, not a
  trace.

### 3.5 Experiment X-C (Events side)

Record per `open-packs` `packs/planning-analysis/procedures/spike-timebox-policy.procedure.yaml`.

**Hypothesis** (written to `x-c/HYPOTHESIS.md` before the first run): "Released Events can
record progression facts for a lifecycle whose states and moves are not the incumbent's,
with its record-level guarantees intact."

**Uncertainty it retires:** whether an executor running a non-incumbent lifecycle can use
released Events as its ledger, or whether the closed lane list and edge table refuse or
distort such facts.

**Budget:** 60 minutes, set by the lead; start 13:39 UTC, hard stop 14:39 UTC. **Spent:**
under 15 minutes by the sandbox clock (hypothesis 13:39, last run 13:47). Not extended.

**Exit criteria, fixed in advance:** *Confirmed* if every fact of a research work unit can,
through a public API of the released package, be (a) appended, (b) read back unchanged,
(c) folded to current state, and (d) duplicates, a missing predecessor and competing writes
are handled by Events' own code as for incumbent lanes. *Refuted* if every state-carrying
entry point refuses or rewrites the names and no neutral entry point carries a transition.
*Partial* if facts go through a neutral path but some record-level guarantee exists only in
the lane-typed path. *Inconclusive* if the budget ends first.

**Set-up (safe to fail):** two virtualenvs under `x-c/`, nothing installed over the
instrument. `venv12`: the released wheel `spec_kitty_events-12.0.0` from the GitHub release
asset, what Core `main` and the Saving Grace branch lock. `venv13` (secondary, labelled):
the unreleased checkout `174aec1` copied to `x-c/src13` and installed from the copy. Scripts
`xc_events.py`, `xc_steps.py`; logs `run-12.0.0.log`, `run-13.0.0-checkout.log`,
`run-12.0.0-steps.log`. **JVM parts skipped** (not built): the write service, the read
service and the Java binding were read only.

**Observations, released `12.0.0`** (probe ids as in the log):

*A. The lane-typed path, given the research states `proposed → investigating`:*

| Probe | Result | Refused by |
|---|---|---|
| A1 `StatusTransitionPayload(...)` | refused | `pydantic ValidationError`, enum on `from_lane` and `to_lane` |
| A2 `conformance.validate_event(…, "WPStatusChanged", strict=True)` | `valid=False` | model and schema violations on both fields |
| A3 `persistence.append_event(flat WPStatusChanged)` | refused; no ledger file created | `persistence.LedgerValidationError` |
| A4 `diary.reduce([row])` | refused | `diary.DiaryError: Invalid lane-transition row: 'proposed' is not a valid Lane` |
| A5 `status.reduce_status_events([envelope])` | returns; `wp_states={}`; one `TransitionAnomaly` "payload validation failed" | the event is skipped, not raised |

Controls with incumbent names behaved as documented (A6–A10): an unforced non-edge is
refused by `validate_transition` and by `append_event`; `force=True` passes; the diary fold
accepts a continuous non-edge.

*B. Neutral paths:*

| Probe | Result |
|---|---|
| B1/B2 five research facts as `models.Event` with an unregistered type `WorkUnitStateChanged`, saved to `InMemoryEventStore` with one duplicate | accepted; 5 loaded back, equal to what was saved, in canonical order; a three-line fold gives `accepted` |
| B3/B4 the same through `persistence.append_event` | **refused**: `LedgerValidationError: unknown or unregistered event type 'WorkUnitStateChanged'` |
| B5 `validate_event(envelope, "Event")` | valid (the envelope itself is neutral) |
| B6 `validate_event(payload, "WorkUnitStateChanged")` | refused: `ValueError: Unknown event type` |
| B7–B9 `MissionStarted` + five `PhaseEntered` with the research step names, appended, read back, reduced with `lifecycle.reduce_lifecycle_events` | all accepted; bytes stable; `current_phase=publish-findings`, the loop visible in `phases_entered`, no anomalies |
| B10 a `PhaseEntered` whose `previous_phase` was never entered | accepted, applied, no anomaly: **no continuity check on phases** |
| B11 a duplicate `PhaseEntered` | deduplicated |
| B12 a work-unit id on `PhaseEntered` | refused (`extra="forbid"`): the type is mission-level only |
| Addendum: `MissionRunStarted(mission_type="architectural-research")`, six `NextStepIssued` with the research step ids including the loop, `MissionRunCompleted` | all accepted and reduced: `COMPLETED`, `current_step=publish-findings`, no anomalies. `MissionRunCompleted` with an `outcome` key: refused |

*C. Generic record-level primitives on the research facts:* sort + dedup correct (C1);
`topological_sort` over the causation chain correct (C2); with a predecessor removed it
returns the remaining four in order and reports nothing (C3); two exits from `challenged`
at one clock on two nodes are `is_concurrent` (C4); `state_machine_merge` resolves them from
a caller-supplied priority map (C5) and refuses a map that lacks the states (C6). The
`Event` model is frozen but its `payload` dict is mutable in memory (C7).

*D. What the lane-typed fold guarantees, with incumbent names:* duplicate dropped (D1);
missing predecessor dropped (D2); competing exits resolved the same way in both file orders
(D3, D4); a forced discontinuous row applied (D5); a continuous non-edge applied (D6);
leaving a terminal lane unforced applied (D7); an unknown top-level key on a row tolerated
(D8); a non-status row sharing the file ignored in place (D9).

**Secondary run, unreleased `13.0.0` checkout:** every result identical. The only difference
in the log is that dropped events (D2, D3, D4) are now logged as `spec_kitty_events.diary
WARNING … its from_lane does not continue the lane in force`.

**Outcome: PARTIAL, by the criteria fixed in advance.** For *work-unit lifecycle* facts
with non-incumbent state names the hypothesis is **refuted** on the released package: every
durable, state-carrying path refuses the names, and the only path that accepts them
(`models.Event` in an in-memory store) has no durable writer and no continuity. For
*undertaking-level step progression* it is **confirmed in part**: free-string step facts
append, read back and fold through two released registered types, with deduplication, but
without continuity, without a work-unit identity, and without a terminal outcome.

**What is accepted and refused, in one place:**

- Refused, by name: `StatusTransitionPayload` (pydantic enum), `conformance.validate_event`
  for `WPStatusChanged`, `persistence.append_event` (`LedgerValidationError`),
  `diary.reduce` (`DiaryError`); skipped as an anomaly by `status.reduce_status_events`.
- Refused, by closed registry: `persistence.append_event` and `validate_event` for any
  event type not among the registered names (`persistence._known_event_types()` has 94
  entries in `12.0.0`).
- Accepted: the generic `Event` envelope and every primitive over it; `PhaseEntered`,
  `MissionStarted`, `MissionRunStarted`, `NextStepIssued`, `MissionRunCompleted` with
  arbitrary step and mission-type strings.

**The smallest surface an executor needs from Events** (interpretation, from the above;
"exists" means in released `12.0.0`):

| Need | Types and calls | Exists? |
|---|---|---|
| An envelope with identity, time, causation, attribution | `models.Event` (`event_id`, `event_type`, `aggregate_id`, `payload`, `timestamp`, `node_id`, `lamport_clock`, `causation_id`, `correlation_id`, `project_uuid`), `normalize_event_id` | yes, neutral |
| A fact type "unit U moved from state A to state B by event E under definition D", states as strings | a registered payload with `unit_id`, `from_state`, `to_state`, `event?`, `definition_ref`, `actor`, `force?`, `reason?` | **no**. `WPStatusChanged` is the only such type and is closed on names; `definition_ref` is what ADR-0089 defers ("how they reference the definition used") |
| A durable, atomic, fail-closed append | `persistence.append_event(event, path)` | yes for registered types only |
| Read back and order | JSON lines + `Event.from_dict`; `ordering.canonical_order_key` or `total_order.order_rows` | yes, neutral |
| Deduplicate | `status.dedup_events` (misplaced in the lane module but generic) | yes, neutral |
| Continuity fold: apply iff `from_state` equals the state in force; drop and report otherwise; deterministic under reordering | the logic of `diary._arbitrate_event` + `_dedup_transitions` + an `(at, event_id)` sort | the logic exists; it is private, typed to `Lane`, and entangled with the `approved` lift, seeds, claim and verdict slots |
| Competing writes surfaced, not adjudicated | `conflict.is_concurrent`; the fold's "first folded holds, other dropped and logged" | yes; `merge.state_machine_merge` goes further and *selects* by a caller's map, which under ADR-0008 is the coordinator's act, not the ledger's |
| Step progression of the undertaking | `MissionRunStarted`, `NextStepIssued`, `MissionRunCompleted`, `reduce_mission_next_events` (or `MissionStarted`/`PhaseEntered`) | yes; no outcome on completion, no continuity |
| Not needed from Events | `Lane`, `_ALLOWED_TRANSITIONS`, `validate_transition`, `SpecifyStarted`…`TasksCompleted`, the JVM `LaneMachine` and `Guards` | — |

*Interpretation:* the gap between released Events and what a definition-driven executor
needs is narrow and specific: one lifecycle-neutral transition fact type in the registry,
and the existing continuity fold exposed over string states. That is a statement about
Events' package surface, which the commission says to preserve as independently useful; it
is not a finding about Core.

**Residual uncertainty:**

- The JVM write service is "the canonical event writer" by its README and was not run.
  Event Horizon read Core's write port as unbound at its revision. If Core's surviving write
  path goes through the service, the refusal point for a non-incumbent
  lifecycle is `LaneMachine.check` and `Guards`, not the Python package. This is the largest
  untested item.
- The CloudEvents producer contract (`producer_contract/`, `lane.transitioned.v1`,
  `Upcaster`) was not exercised; it mirrors the lane enum by schema.
- Whether a registered type could be added by a consumer at run time (a plugin registry) was
  not investigated; I saw only static tables.
- `13.0.0` was tested from a copy of the checkout, not a released artefact.
- I did not test mapping research states onto incumbent lane names. That would "work" and
  would be the definition bent to the incumbent, which the task rules out.

**Recommended follow-up (mine):** for X-A and X-B, record work-unit facts in a JSONL ledger
of their own using the `Event` envelope and a continuity fold copied in spirit from
`_arbitrate_event`, and record step facts through `NextStepIssued`; then report the
difference from Events' surface as the seam finding, not as a Core finding. Do not alias
states onto lanes to get through `append_event`.

---

## Checklist for the post-merge Core tracers

What to look at on Core's side of both seams, once Saving Grace is on `main`. Items come
from what the supplying side does and does not provide; none is a finding about Core. File
names are from `core-sg` `47def1b9` and `main` `eacde182` and may move.

**Charter seam (definition in)**

1. Where the step sequence comes from at run time: the served `MissionType.steps` order, a
   pack file read directly, or a sequence in code. Trace one `next` call end to end.
2. Every literal step id in surviving code (`implement`, `review`, `specify`, `plan`,
   `tasks`, `accept`, `analyze`, `discovery`) and every literal mission-type id
   (`software-dev`, `research`, …), classified by what it triggers: routing, worktree
   creation, gates, prompts, event types. Run it with the control renamed
   `software-delivery`.
3. Whether Core treats blocking `expected_input_artifacts` / `expected_output_artifacts` as
   the step's guards (ADR-0050 d13) or has artefact checks of its own beside them.
4. Core's lane machine: `src/specify_cli/status/wp_state.py` (`allowed_targets`,
   `check_transition`), which Events' two edge tables say they mirror. Is it reachable as
   data, or only as classes per state?
5. The six `builtin:` guard ids: is there a registry in Core keyed by id that a lifecycle's
   `guard: [{ref}]` could call, or are the checks inlined in `check_transition`? The shipped
   lifecycle's description says Core makes checks no guard declares.
6. Any runner for an asset-backed guard (`guard/1`: stdin JSON, exit 0/1/2). I found no
   shipped asset-backed guard for it to run.
7. Any reader of `*.lifecycle.yaml` or `*.guard.yaml`: none found by grep in three
   checkouts; confirm on the merged revision.
8. What Core does with a mission type that has no work units, and with one whose units have
   another lifecycle: where does "work package" stop being optional?
9. The substep `command` strings Open Packs ships (`spec-kitty agent tasks move-task
   {wp_id} …`, `spec-kitty charter context --action …`, `spec-kitty agent mission
   finalize-tasks`): the definition calls Core by verb. Which of these verbs are the only way
   a transition happens?
10. Which Charter reads Core calls (`getEffectiveMissionType`, `getEffectiveMissionStep`,
    `getEffectiveStepPrompt`, `getEffectiveActionContext`, `selectAgentProfileForStep`), with
    client `0.2.0rc6` against service rc.6; and whether Core records which definition a
    Mission runs under (pack revision, ETag, source fingerprint) for D7/D8's
    "recorded-definition continuity".
11. `requirementKinds`: is there a consumer, or a built-in prefix set (ADR-0092 says an
    empty list is "never a cue to fall back to a built-in set")?

**Events seam (facts out, state back)**

12. Each `spec_kitty_events` import, classified: vocabulary (`status.Lane` via
    `status_lanes.PACKAGE_LANES`; note that Core's `status/models.py` also declares its own
    `class Lane(StrEnum)`, one more copy of the names, on Core's side), legality
    (`validate_transition` in `cli/commands/agent/tasks_transition_core.py`, whose docstring
    says the "emit decision must be governed by the wire contract"), fold
    (`diary.reduce_parsed` and `status.reduce` in `status/reducer.py`), step-named events
    (`status/lifecycle_events.py`: `SpecifyStarted` … `TasksCompleted`, `WPCreated`), neutral
    (`mission_next` in `runtime/next/_internal_runtime/`), decisions (`decisionpoint`).
13. Who writes `status.events.jsonl`: Core's own `status/store.py`, or the JVM write service
    (`specify_cli/services/resolution.py`, `_WRITE_SERVICE`). Event Horizon read the write
    port as unbound at its Core revision (`src/runtime/next/event_bridge.py`: "Open-core
    binds none"); confirm on the merged revision. If it is bound, the Java `LaneMachine` and
    `Guards` are a third place a transition is adjudicated.
14. Which fold Core's decisions read (the accept gate reads the folded lane, per Events'
    `COMPATIBILITY.md`): is any Core decision taken on Events' fold result rather than on
    Core's own state?
15. Where legality is decided twice for one move (Core's `check_transition`, then Events'
    `validate_transition`), and what happens when they disagree.
16. `force`: who sets it, on which moves, and whether review rejections are still forced
    (Wayfinder: "an interim implementation arrangement").
17. The log-union paths Events names as Core's conditions for `13.0.0`:
    `consolidation/drivers.py` (`detect_concurrent_fork`), `lanes/auto_rebase.py`,
    `consolidation/bookkeeping_projection.py` (`merge_event_log_texts`).
18. Every use of a lane constant as a concept (`NEVER_STARTED_LANES`, review lanes, board
    columns, progress weights, the `uninitialized` sentinel): the list of places a second
    lifecycle would have to be threaded through, or that a neutral executor would not have.
19. Whether the surviving runtime records step progression through `NextStepIssued` /
    `MissionRunCompleted` only, or also through the step-named types; and what reads them
    back.
20. Offline and continuity: what Core reconstructs from the ledger alone after a restart,
    and whether that reconstruction needs the definition.

---

## What I did not cover

- Core's implementation, by design (pins, imports and three quoted docstrings only).
- Charter: registration and activation against a running service; the Python client package;
  `step-enhancement` composition; ADR-0053, ADR-0066 and ADR-0077 beyond what ADR-0089 says
  of them; Charter issues and pull requests (not reachable; cited only as the ADRs cite them).
- Open Packs: the `built-in` and `internal` packs' mission material; step prompt bodies.
- Events: the JVM services and Java binding (read, not built or run); the CloudEvents
  producer contract; reducers outside status, lifecycle and mission-next; Events issues and
  pull requests (not reachable).
- Wayfinder: I read D8, ADR-0008 (status and notes), and the definition-driven-execution
  section. Of the Event Horizon research I read only the findings table (3.0), not
  `experiments.md`, `consequences.md`, `established-patterns.md` or the `architect-*event-horizon*`
  source records in full. The lead should check 3.2 and the smallest-surface table against
  those pages for anything they already establish or contradict.

## Bias check

- **Confirmation.** The brief stated Clockwork's findings and the D8 model; I went looking
  for a closed lane list and found one. Counter-measures: the hypothesis and exit criteria
  were written first; I recorded what cuts the other way (Charter does validate lifecycles;
  the diary fold is edge-neutral; `_arbitrate_event` is already written as a vocabulary-free
  rule; step facts already record freely; the gap in Events is small).
- **Novelty.** Authoring new definitions invites inventing a condition language. I kept the
  extension to what three cases needed and mirrored accepted ADR shapes where they exist.
  The risk remains that the extension reads as a design; it is an input.
- **Status quo / sunk cost.** The control is a faithful copy, which could make the incumbent
  look like the natural baseline shape. Its extension shows how much of even the shipped
  software-dev flow lives outside the contract.
- **Recency.** ADR-0089 and D8 are days old and I leaned on them as the decided direction.
  ADR-0008 is Proposed, not accepted; I cite it as such.
- **Direction of error.** "Decided, not built" could be read as "nearly done" (favouring
  Option A) or as "the contract Core must be built against does not exist yet" (favouring
  neither option: both experiments must read files, not Charter). I intend the second
  reading and no more.

## Open Packs artefacts used, and how they did

| Artefact (pack, version) | Used for | Verdict |
|---|---|---|
| `spike-timebox-policy` procedure (`planning-analysis` 3.14.0) | The X-C record | Useful and cheap. Writing the exit criteria first is what made "partial" a defined result, not a rationalised one. Shortcomings: its outcomes are confirmed / refuted / abandoned, with no place for a hypothesis that splits (mine split by level, work unit against undertaking); the step "Fix the time budget" has `role: operator`, which does not fit a delegate handed a budget; it asks for a record but gives no template, so each spike will be recorded differently. |
| `safe-to-fail-experiment` tactic (`foundation` 3.14.0) | Checked X-C's set-up against it | Overlaps the procedure almost entirely. It added nothing the procedure had not already asked for; "communicate intent to affected stakeholders" has no counterpart in a scratch experiment. A cross-reference between the two would help a reader choose. |
| `split-brain-authority-detection` tactic (`foundation` 3.14.0) | Part 3, read after most of the analysis was done | A good fit in hindsight: "name the exact fact … and its authority boundary", then "diff durable truth against every reported copy" is what tables 3.1 and 3.2 do, and probes D3/D4 are its "inject controlled disagreement". I applied it retrospectively, so I cannot claim it guided the work. Shortcoming for this use: it is written for runtime authority (leases, epochs, partitions); it has no step for *semantic* copies of a rule held in several codebases (an edge table mirrored by comment and pin), which is the split-brain Clockwork and Event Horizon actually found. |
| Charter `pack-doctor` (not an Open Packs artefact; the validator Open Packs pins) | Part 2 validation and the 25 probes | The most useful instrument of the task: offline, fast, precise refusals. Worth naming in any remediation practice as the way to learn a contract's real edge. |

No Open Packs artefact I found covers "characterise what a published contract can express by
mutation-probing its validator", which is what Part 1 needed most.
