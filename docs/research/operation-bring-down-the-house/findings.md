---
okf_version: "0.2"
title: "Operation Bring Down the House: findings"
description: "The removal experiment: Core runs a whole Mission with its governance machinery deleted and no Charter service; inventory, measurements and first sequence. Evidence and advice."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Context
kind: Reference
tags: [research, core, charter, open-packs, integration, removal, harness, bring-down-the-house]
audience:
  - profile: architect
    guidance_text: Read the short answer, section 1 and section 7. Nothing here is decided, and no canonical page is changed.
  - profile: kitty-maintainer
    guidance_text: Sections 2, 3 and 6 hold the inventory, the measurements and the proposed order of work, as evidence and recommendation, not assignment.
related:
  - research/operation-bring-down-the-house
  - research/operation-bring-down-the-house/commission
  - research/operation-bring-down-the-house/extension
  - research/unencumbered-kitty/findings
  - research/operation-bike-shed-2026-12
  - context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout
  - plans/charter-integration-dependencies
---

# Operation Bring Down the House: findings

> [!IMPORTANT]
> **Read with the extension.** This page is the record of the removal
> experiment as first written, and its measurements stand. Three things in
> it were **replaced** on the same day by
> [the extension record](./extension.md), after the Architect's
> [correction to D-1](../../context/architect-correction-2026-12-16-bring-down-the-house-d1.md):
> decision D-1 (section 7), the first responsibility of the target
> arrangement (section 1.2, "Process definition is Core's own data"), and
> the sequence (section 6). The classification "Retain" in section 2.2 is
> reassessed in section 5 of the extension. The text below is kept as
> written so the reasoning that was corrected stays visible. The full
> correction history is in the extension, section 10a.

Evidence and advice from one laboratory session on 16 December 2026. Nothing
here is architecture or a decision. Every experiment ran in throwaway local
copies; nothing was pushed to Core, Charter or Open Packs.

## Short answer

- **Core coordinates a whole Mission with its governance machinery deleted
  and no Charter service.** In a local copy of Core `8d34df67`, with 94,208
  lines removed from `src/`, a Mission went from `init` to a consolidated
  change on the target branch, on two topologies. 16 of 19 journey steps
  pass; unmodified Core passes 19. The three that fail are the removed
  surfaces themselves.
- **The critical path is not Charter. It is that Core's process definition
  is stored inside the governance package.** A slice of 26 modules (about
  7,500 lines) and 153 asset files is process definition and Core's own
  distribution material. It has no real dependency on governance and it
  closes cleanly once moved.
- **On a fresh project the deleted machinery delivers nothing to the
  performer.** The implement prompt differs by three lines between the two
  trees, and the 183 files `init` commits for harnesses and missions are
  byte-identical. The only native delivery lost is the projected agent
  profiles.
- **Core's governance-related responsibility reduces to three things**: read
  its own process definition; deliver material natively to harnesses; and
  ask one question of a governance provider when a project names one.
- **First Contact's adapter (Core PR #8257) is the right raw material for
  that one question**, with four departures, the main one being that "no
  provider configured" is an ordinary state, not a refusal.
- **Most of the demolition does not wait for the adoption decision.** The
  untangling is behaviour-preserving and useful whatever is decided. Only
  the last step, taking guidance away from projects that are governed today,
  needs Charter consumption to exist first.

Where this departs from earlier work: Operation Unencumbered Kitty concluded
that keeping the mission-definition modules "drags back 67% to 86% of the
deleted package". That holds for keeping them in place. It does not hold for
moving them (section 3.2).

## 0. What was examined, and limits

| Repository | Revision | Used for |
|---|---|---|
| `open-kitty/spec-kitty` (Core) | `8d34df67` (`4.0.0rc9` line, `main`) | Inventory, removal experiments in local copies |
| Core PR #8257 | branch `claude/fc-baseline-client`, tip `81edbe85` | Read: adapter, journey, presentation, lock, tests. Not run |
| `open-kitty/spec-kitty-charter` | `7c0ff2f` | Read: contract, ADRs 0011, 0021, 0065, 0084 to 0088. Service not run |
| `open-kitty/open-packs` | `69df85c` | Read |
| Wayfinder | `ad0f628`, and PR #60 (Native Kitty) at `79fd94a`, merged since as `2808d67` | Prior research and decisions |

Limits, stated once:

- **No Charter service was run in this operation.** Everything said about
  Charter's answers rests on Bike Shed, Unencumbered Kitty and First Contact,
  which each ran it. The with-Charter journey in section 1 is a design
  built on their evidence, not a demonstration.
- **The cut tree is an instrument, not an implementation.** Removed names
  stay importable through a recording stand-in
  ([`probes/tombstone_sitecustomize.py`](probes/tombstone_sitecustomize.py));
  each call site that needed an answer got one from a table
  ([`probes/no_provider_answers.py`](probes/no_provider_answers.py)). The
  table is the measurement. It is not proposed code.
- **Journeys, not the test suite.** Core's tests were not run on the cut
  tree: the shared test start-up is itself coupled to the removed code
  (pack-pin guard, a build of the wheel through a hook that imports the
  package). Unencumbered Kitty measured the test fallout at rc9 and that
  measurement was not repeated.
- **One work package, fresh project, two harnesses** (`claude`, `codex`),
  Linux. No existing governed project was migrated.
- **Issue bodies in Charter and Open Packs could not be read** from this
  session; charter #773, #781 to #783 and open-packs #406, #407 are known
  through documents only.
- "Operation Saving Grace" and "[the delegate lab's] remediation and qualification
  findings" were not found as documents in any of the five repositories.
- One session, no independent review. A sub-reader produced the import
  inventory and another the digest of prior work; both were started by this
  session and are not independent of it.

## 1. Target arrangement and consumer journeys

### 1.1 The five journeys

Each row separates the capability from the incumbent convention that carries
it today.

| Journey | Required capability | Incumbent convention that is not required |
|---|---|---|
| **A. Core coordinates work without Charter** | Read mission types, steps, templates and expected artefacts. Install the harness surface. Run the status, lane, review and consolidation machinery. Say plainly that no governance provider is configured | An activation ledger gating which mission types exist. A compiled charter bundle and its freshness gate. Agent profiles as a precondition for `implement` |
| **B. Core coordinates work with Charter** | Ask what applies to this action for this performer. Deliver the answer proportionately with its reference. Never read "could not ask" as "nothing applies" | A second resolution of the same question in Python. A local copy of the activation that can disagree with the service |
| **C. Contributors consume Charter without Core** | Charter answers a consultation with no Mission (Charter ADR-0088, Accepted). A harness can be pointed at the service | Any Core command in the path. Served material that assumes the Spec Kitty CLI |
| **D. A native harness receives applicable governance** | Material lands in the harness's own surfaces (instruction file, native agents, skills). It names the answer it came from. Incompleteness is intelligible (Native Kitty D4) | Delivery of the whole applicable Charter. Pointers that route every question back through a Core command |
| **E. An existing project moves over** | The project has exactly one governance provider at any time. What was in force can be carried into Charter. Historical records stay readable | Running both resolutions side by side. Reproducing accidental defaults |

### 1.2 The arrangement

Core keeps three governance-related responsibilities and no governance model.

**(1) Process definition is Core's own data.** *(Replaced: see [extension](./extension.md), sections 5.4 and 6.1.)* Mission types, steps, step
contracts, expected artefacts and templates are what the coordinator runs
on. Core reads them as plain files: shipped with Core, overridable in the
project (`.kittify/missions`, `.kittify/overrides`). A mission type exists
when its definition is present. There is no activation step in front of it.
This is the answer the experiment supports to Unencumbered Kitty's first
open question; it is still the Architect's to give (section 7, D-1).

**(2) Native delivery stays, and takes its content from two sources.** The
delivery mechanism (17 harnesses, manifests, drift detection) is maintained
and worth keeping (Native Kitty). Core's own skills and command templates
are Core's distribution asset and move out of the governance package
unchanged. Governance material (agent profiles, pack skills, the guidance
for an action) comes from the provider when the project names one, and is
absent otherwise.

**(3) One question, three states.** A single small module in Core answers
"what applies to this action for this performer?":

| State | How Core knows | What Core does |
|---|---|---|
| No provider | The project has no pointer file | Proceeds. The prompt carries one line saying no governance provider is configured |
| Provider answers | Pointer file present, service answers | Delivers the answer proportionately, with `revision` and `governanceFingerprint` |
| Provider named, no answer | Pointer file present, no usable answer | Names the failure (`CHARTER_NO_ANSWER`, `CHARTER_CONTRACT_MISMATCH`, `CHARTER_REFUSED`). It is never rendered as empty guidance |

The pointer file is what separates "this project is not governed through
Charter" from "this project is, and Charter cannot be asked". Prior records
do not separate the two: Charter ADR-0011 D1 and guidance collaboration K-7
describe a configured Charter that cannot be reached, while Parallax records
"Core works offline" as a guarantee to weigh. A tracked pointer reconciles
them. Whether the third state refuses the command or proceeds with a loud
statement is a decision (D-3).

Only commands that hand work to a performer ask the question: `next`,
`agent action implement`, `agent action review`, `dispatch`. Status, lanes,
review bookkeeping, acceptance and consolidation never ask, so they never
depend on the service.

What the arrangement deliberately does not contain:

- No governance resolution in Core, and no fallback resolver.
- No copy of the activation in the project. The pointer names it; it does
  not restate it.
- No facade that keeps `charter.activation.api` or `charter.offering.api`
  alive under a new name.
- No requirement to establish a Charter. Journey A is complete on its own.
- Nothing for the Events or I/O redesign. Recording what applied (K-7) is
  limited to what existing records already carry (section 4).

### 1.3 Relation to First Contact (Core PR #8257)

Read, not run. Its own description says it is feasibility evidence, "neither
a completed responsibility transfer nor a product qualification", and no
existing module imports it.

| Asset in #8257 | Assessment | Use |
|---|---|---|
| `adapter.py`: endpoint from environment, handshake on contract `major.minor`, explicit timeouts, retries off, named refusal codes, token never in a message | Sound, and the part hardest to get right. The write rule (a write with no answer has an unknown outcome) has a negative test | Reuse directly as the provider side of the one question |
| `journey.py::consult` | Demonstrated live: 56 to 88 artefacts per action in one read of 0.2 to 0.35 s | Reuse, with departure 2 |
| `journey.py` pointer file `.kittify/charter/charter-service.json` | Right idea: a pointer, not a copy | Reuse; it becomes the state discriminator of section 1.2 |
| `presentation.py::render_for_agent` | Complete, with provenance and a count line. Renders everything: 76 KB for `implement` | Reuse the completeness guarantee. The proportionate form is unbuilt (departure 4) |
| `journey.py::establish`, the prepared arrangement | Works, and labelled "not a ratified default" | Do not put on Core's critical path (departure 3) |
| `client.lock.yaml`, `generate_client.py` | Reproducible and pinned. The generated client is not committed, so CI cannot import it and the 16 tests cannot run there | Keep the pin and the handshake. How the client reaches the wheel is open (D-5) |

Departures, each with its reason:

1. **"Not configured" is an ordinary state.** In #8257 a missing endpoint is
   `CHARTER_NOT_CONFIGURED`, a refusal. For explicit Charter commands that
   is right. At the one question it must be the first row of the table
   above, or Core is not independently useful.
2. **Consult through the consultation context, not only the action
   context.** #8257 first checks that the mission type is in force in the
   activation and refuses otherwise. If process definition is Core's (D-1),
   a Core mission type need not be a Charter selection at all, and
   `dispatch` has no mission. Charter's `getEffectiveConsultationContext`
   (`GET /activations/{id}/context`, optional `missionType`, `action`,
   `agentProfile`) exists for exactly this since ADR-0088. *Inferred from
   the contract; not run.*
3. **Establishment is not Core's journey.** The closeout says a prepared
   arrangement is "deliberately adopted" and that Core's historical implicit
   adoption is not to be reproduced. Core needs only to adopt an existing
   activation: handshake, then write the pointer. Whether a convenience
   that establishes from an arrangement lives in Core is D-4.
4. **Presentation has to become proportionate.** Rendering all 88 items is
   the honest first step and the wrong last one. Today's Core caps at 40 KB
   and, in its own repository, delivers exactly that (section 3.4). Native
   Kitty D4 asks for "proportionate delivery with authoritative access".
   This is the one piece of real design work in the integration, and no
   earlier operation did it.

## 2. Retention and demolition inventory

Sizes are non-blank Python lines at `8d34df67` unless marked. The import
facts come from an AST scan
([`probes/charter_imports.py`](probes/charter_imports.py)); the
classification is judgement.

### 2.1 The whole

| Body | Size |
|---|---|
| Core `src/`, all packages | 435,462 lines, 1,383 files |
| `src/charter/` | 65,309 lines, 250 files (15%), plus 175 non-Python files |
| The governance ring in `specify_cli` (the paths of Unencumbered Kitty's second cut) | 20,149 lines |
| Files outside `src/charter` that import it | 138 files, 601 import statements (211 top-level, 351 inside functions), reaching 93 distinct modules |
| What `src/charter` imports from outside itself | `kernel` only |
| Tests in `tests/charter`, `tests/charter_offering`, `tests/charter_pack_synthesizer` | 121,990 lines |
| Test files anywhere that import `charter` | 854 of 4,781 (212,081 lines, 19%) |

`src/charter` is a clean leaf above `kernel`. Deleting it breaks only its
importers. There is no narrow seam today: importers reach private names, and
`charter.offering.api` has no importer outside the package (Parallax found
the same).

### 2.2 Retain (move, do not rewrite)

*Reassessed in [extension](./extension.md), section 5: "retain" here meant "the journey needs it", which the correction separates from "Core owns it".*

| Asset | Size | Why it is not governance | Evidence |
|---|---|---|---|
| Mission definitions: `offering/missions/` repositories, models, step contracts, step projection, expected-artefact manifest | 2,890 | The coordinator's process definition. Reads pack files; no activation | Journey passes with these kept and everything around them gone |
| Tier and template resolution: `offering/resolver.py`, `template_catalog.py`, `pack_paths.py` | 822 | Filesystem walk over override, project and shipped tiers | Imports `kernel.paths` only |
| Supporting models these import: `artifact_kinds.py`, `base.py`, `drg/models.py`, `yaml_utils.py`, `shared/` | about 1,750 | Pulled in at import by the two rows above. Trimming them is follow-up, not a precondition | Closure measurement, section 3.2 |
| `activation/manifest_loader.py`, `mission_type_key.py` | 423 | Expected-artefact loading; a dictionary key helper used by ten non-governance callers | Two lazy escapes to org-layer overlays, both answered "none" |
| `activation/invocation_context.py` (`OperationalContext`) | 183 | Who is acting and on what. No imports at all | Kept whole in the cut tree |
| Misplaced utilities: `resolution.py` (repository root), `hasher.py`, `encoding_recovery.py` | 418 | General utilities. `resolution.py` wraps `kernel.git_topology` | Used by the upgrade runner, lane persistence, acceptance |
| Misplaced constants: lint `SEVERITY_ORDER`, the charter file path constants, the occurrence-map schema | small | `record-analysis` rejected every severity when the constant vanished | Section 3.3 |
| Core's skills and templates: `offering/skills/` (45 skill directories), `offering/templates/`, `offering/schemas/` | 153 files | Core's own distribution asset, stored in the package for historical reasons | `init` went from 8 committed files back to 199 when these were restored |
| Harness delivery: `specify_cli/tool_surface` (9,282), `specify_cli/skills` (5,472), command rendering, session presence | about 15,000 | The maintained mechanism Native Kitty found | 183 installed files byte-identical across trees |
| Migration ledger and runner | — | Records what ran; independent of what the migrations did | `migrate ledger` works on the cut tree |

### 2.3 Adapt

| Asset | What changes | Evidence |
|---|---|---|
| `activation/mission_type_profiles.py` (1,626 file lines) | Becomes a process-definition reader. A 27-line patch removed its governance dependencies and kept every process slot working: action sequence, template set, expected artefacts, step contracts, the two capability flags ([`probes/mission-type-context-without-governance.patch`](probes/mission-type-context-without-governance.patch)). A real rewrite is smaller than the file: the governance slot and its profile overlay are most of it | Run directly and through the journey |
| Three guidance hand-offs: `runtime/next/prompt_builder.py::_governance_context`, `agent/workflow_executor.py::render_charter_context_text`, `invocation/executor.py` | Route through the one question | These are the only places the journey reached for guidance |
| `tool_surface/profiles/projection.py` | Agent profiles come from the provider when there is one; none otherwise. The per-harness renderers stay | 50 projected files absent on the cut tree, nothing else |
| `skills/catalog.py`, pack skills | In-force pack skills come from the provider (`listEffectiveSkills`) or there are none | Four call sites answered "none" |
| `init`, `upgrade` | Stop provisioning and repairing an activation ledger | `init` passes with the call answered "nothing to do" |
| `hatch_build.py`, `scripts/sync_packs.py`, `lanes/lane_packs.py`, the pack pins | Depends on where mission definitions live (D-2). Today the wheel build imports the governance package to fetch them | Unencumbered Kitty; the cut tree cannot build a wheel |
| `tests/conftest.py` and `tests/_support` | Pin guard, reset fixtures | One line neutralised here; Unencumbered Kitty counted 1,478 errors from one fixture |
| `tests/architectural/test_layer_rules.py`, `test_pyproject_shape.py`, `pyproject.toml` package list, `.github/ci-module-registry.yml` (`module: charter`, five shards) | The enforced chain loses a layer | Read only |
| Core's `CLAUDE.md` and charter text | They describe a seam plan the closeout of 14 December lists as obsolete | Read only |

### 2.4 Replace through Charter consumption

| Capability | Incumbent | Charter today |
|---|---|---|
| What applies to an action | `build_charter_context`, context renderers (4,470), DRG resolution | `getEffectiveActionContext`, `getEffectiveConsultationContext`. Run by three earlier operations |
| Which profile, which model | `AgentProfileRepository`, model-task routing | `selectAgentProfile`, `selectAgentProfileForStep`, model recommendation. Run by Unencumbered Kitty |
| Establishing governance | Interview, generate, synthesize, activate, deactivate, cascade, presets (the `charter` command group, 10,437, and most of `activation/`) | Activations, selections, presets. Run by First Contact. Interview and synthesis have no Charter equivalent and Charter is deterministic by design (D-6) |
| Packs: fetch, pin, register, layer | `offering/packs` (4,550), `specify_cli/charter_packs` (2,426), `charter pack vendor` | `registerPackFromSource`, `registerPackFromArchive`, dry run. Built-in packs are placed, not registered |
| Pack and profile health | `doctor charter-packs` and helpers (about 2,300) | Dry-run registration reported a stale manifest that local checks missed (Bike Shed) |
| Step governance for gates | `review/gate_bindings.py`, `mission_step_contracts/executor.py` through the DRG | `getEffectiveMissionStep`. *Not examined here* |

### 2.5 Remove

| Asset | Size | Why nothing replaces it |
|---|---|---|
| Activation engine, ledger, cascade, compiler, kind vocabulary, identity index, org charter | most of `activation/`'s 25,500 flat lines | The activation lives in the service (Charter ADR-0084) |
| Synthesizer, interview, neutrality, evidence | about 8,900 | See D-6 for the capability; the Python goes either way |
| DRG model, loaders and merge in Python | 9,782 less the one model file kept | Charter resolves |
| `charter_runtime`: bundle freshness, lint, the preflight gates | 3,910 | They check whether Core's own compiled bundle is stale. With no bundle there is nothing to be stale. Three call sites answered "nothing to do" and the journey passed |
| `charter_bundle.py`, `drg_writers`, `charter_activate.py`, `calibration/walker.py`, `design/context.py` | about 1,800 | Tools of the removed model |
| SPDD block substitution inside Core's renderers | 530 | Called 208 times in one journey, on every command render. Answered with the text unchanged; the installed files came out byte-identical on a project that does not use SPDD. *Not tested on a project that does* |
| `kernel` modules that exist for the above: `activation_ledger_store.py`, `charter_pack_paths.py`, `pack_tiers.py` | about 420 | Orphaned once their callers go; check each |
| Tests of the removed code; 54 architectural test files and 4 baselines that pin its structure | at least 122,000 lines | They protect the implementation being retired |

### 2.6 Investigate further

| Item | Question |
|---|---|
| `dispatch`, `profile-invocation`, `invocations`, `ops`; `specify_cli/invocation` (4,116) | The Op trail is a real need (Bike Shed: "genuine need, weak realisation"). Its records are governance-neutral, its routing needs profiles. Does it survive as a thin recorder around the one question? |
| `src/glossary` (5,237) and the `glossary` command | Charter serves glossaries. Is the semantic-integrity pipeline Core's, Charter's, or neither's? |
| `retrospective/policy.py` | Reads a governance block from `charter.yaml`. Process setting or governance? |
| Dossier and expected-artefact org overlays | Two lazy escapes from the retained slice. Are org-layer process overrides wanted without Charter? |
| Migrations: 21 of 48 mention the removed package, 11 import it | Shipped migrations are immutable. Superseding entries, or a version floor below which a project upgrades through an older release first (D-7)? |
| Open Packs material naming Core commands | 148 of 1,043 pack files name a `spec-kitty` command, 84 of them `spec-kitty charter …`. Removing a command breaks instructions Charter keeps serving (D-8) |
| Core's own repository | It is the richest existing governed project: an 846-line charter, an internal pack, 40 KB delivered per action. It is the natural first migration and was not tried |

## 3. Experimental findings

### 3.1 Method

Three local copies of Core `8d34df67`:

- **Baseline**: unmodified.
- **Cut**: `src/charter` and the governance ring deleted (502 files,
  120,770 lines), with nothing kept. Used only to confirm the starting
  point. With `src/charter` alone gone the CLI does not start, and 180
  modules fail to import directly while whole packages (`status`, `lanes`,
  `consolidation`, `coordination`) become unreachable behind them.
  Unencumbered Kitty reported the same at rc9; not explored further.
- **Slice**: the cut, plus the retained slice of section 2.2 put back, the
  mission-type patch, and the `charter` command group unregistered. Net
  against `main`: `326 files changed, 50 insertions(+), 94208 deletions(-)`
  in `src/`; 77,975 non-blank Python lines, 17.9% of Core's source.

One scripted journey drove each tree through the CLI as an agent would
([`probes/lifecycle_journey.py`](probes/lifecycle_journey.py)): `init`,
`agent mission create`, `next`, planning files, `finalize-tasks`,
`record-analysis`, `agent action implement`, a commit, `mark-status`,
`move-task` to review, `agent action review`, approval by a second
identity, `acceptance-verdict`, `accept`, `consolidate`, then `doctor`,
`upgrade --dry-run`, `charter context` and `dispatch`. The script was first
made to pass 19 of 19 on the baseline, so a failure on the slice tree is
attributable. Results: [`probes/lifecycle-results.txt`](probes/lifecycle-results.txt).

### 3.2 The process-definition slice closes

Unencumbered Kitty measured that keeping the mission-definition modules
pulls in 169 modules and 52,220 lines, and concluded selective retention is
"the worst of the three". Measured again with package `__init__` files and
function-local imports separated out
([`probes/import_closure.py`](probes/import_closure.py)):

| Starting from the 14 process-definition and utility modules | Modules | Lines |
|---|---|---|
| Top-level imports, ignoring package `__init__` files | 23 | 5,839 |
| Top-level imports, running package `__init__` files | 86 | 14,252 |
| All imports including those inside functions | 202 | 54,356 |

The 23-module closure is real: of those modules, only two have a
function-local import that leaves it (`manifest_loader.py` and
`resolver.py`, both for org-layer overlays). The drag Unencumbered Kitty
measured comes from two sources, neither of them the definitions:

- package `__init__` files that import eagerly;
- one module, `activation/mission_type_profiles.py`, whose top-level
  closure alone is 60 modules and 20,661 lines, because it mixes the
  process slots with the governance slot.

So both statements are true. Kept in place, the slice drags the package
back. Moved out, it stands alone. "If anything is kept it should be the
pack data, not the Python" is too strong: about 5,800 lines of reader are
worth keeping, and rewriting them would be work without benefit.

### 3.3 What broke, and what each break means

Thirteen removed symbols needed an answer before both topologies passed,
besides the patched mission-type module and three constants. The table is
the measured integration surface.

| Call site reached for | Times in one journey | Answer supplied | Reading |
|---|---|---|---|
| `build_charter_context` (implement and review prompts) | 2 | A context whose text is one line: no provider configured | **Meaningful responsibility.** The hand-off of guidance to a performer |
| `_build_active_charter_service` (profile projection at `init`) | 2 | No profiles | **Meaningful responsibility.** Native delivery of governance material |
| `InForceSkills`, `pack_skills_matter` | 4 + 4 | None in force | **Meaningful**, small: native delivery of pack skills |
| `existing_mission_types`, `resolve_mission_type_context` (inside the patched module) | every command | Definitions present on disk | **Meaningful, but not governance.** `agent mission create` refused until this was answered |
| `builtin_missions_root` | 3 | The shipped missions directory | Incidental: a path lookup `kernel` already owns |
| `resolve_pack_chain` | 9 | No org packs | Incidental on this journey; an org-layer question (section 2.6) |
| `apply_spdd_blocks_for_project` | 208 | Text unchanged | Incidental coupling on every render |
| `provision_mission_type_activations` (`init`) | 1 | Nothing to do | Obsolete: seeds a ledger nothing then needs |
| `run_preflight_warn_only`, `emit_advisory_warnings` (`next`), `run_preflight_or_abort` (`implement`, lanes only) | 1 each | Nothing to do | Obsolete: staleness of a bundle that no longer exists |
| `resolve_ledger_source`, `resolve_charter_yaml_pointer` (command rendering) | 1 each | None | Obsolete: change detection for removed inputs |
| `SEVERITY_ORDER`, charter path constants | — | The literal values | Misplaced constants. Without the first, `record-analysis` rejects every finding count, then `implement` refuses for lack of an analysis report |

Still failing at the end, by design:

| Step | Cause | Reading |
|---|---|---|
| `charter context --action implement` | Command group removed | The surface that the one question replaces. Open Packs material calls it by name |
| `dispatch … --profile implementer-ivan` | `AgentProfileRepository` | Needs profiles from a provider, or a profile-less mode (section 2.6) |
| `upgrade --dry-run` | `prepare_mission_type_activations` in the upgrade assessment, then migrations that import the package | Transition work (section 5) |

### 3.4 What the incumbent delivers

Measured on unmodified Core.

| Project | `charter context --action implement` | In the prompt |
|---|---|---|
| Fresh, after `init` | 154 characters; no directive, tactic, styleguide or toolguide | "Charter file not found … Run `spec-kitty charter interview` then `spec-kitty charter generate`" |
| Fresh, after `charter activate mission-type software-dev --cascade all` | Identical: 154 characters | Unchanged. Activation alone delivers nothing |
| Fresh, after `charter interview --defaults` and `charter generate` | 2,979 characters: a bootstrap summary, the SPDD guidance, five references as paths to pack files | A compact summary with pointers |
| Core's own repository | 39,983 characters, against a 40,000 budget | A budget-capped rendering |

And on the slice tree, fresh project:

- The implement prompt is 6,593 bytes against 6,691. The whole difference
  is the three "Charter Context" lines against one "no governance provider"
  line.
- Of the files `init` commits, the 183 under `.claude`, `.agents` and
  `.kittify/missions` are byte-identical. Two files are absent:
  `.kittify/charter/activation.yaml` and
  `.kittify/agent_profiles_manifest.json`.
- 74 tool surfaces are created against 124. The 50 missing are the
  projected agent profiles, 25 per harness (39.5 KB for Claude Code).

### 3.5 Counterexamples and things that cut the other way

- **"Fail closed" is not a guarantee the incumbent holds on its prompt
  paths.** `render_charter_context_text` catches every exception and
  returns `Governance: unavailable (…)`; `_governance_context` catches
  every exception except three named ones and falls through to a compact
  rendering. A performer today can be handed work with governance silently
  degraded. The intended guarantee (K-7) would be new behaviour, not
  preserved behaviour.
- **Parity on a fresh project is a low bar, in both directions.** Removing
  the machinery loses nothing there, and consuming Charter with its default
  preset gains little: First Contact saw 6 artefacts in force by default
  and 56 to 88 only after a deliberate full cascade. The value of the
  integration shows only on a governed project, which no operation has yet
  taken through Core end to end.
- **The agent profiles are a real loss without Charter.** They are the one
  thing a fresh project's harness gets natively from governance today.
  Native Kitty calls them stubs; they are still 25 native agent definitions
  that disappear in journey A. Whether a Core with no provider should ship
  none is D-9.
- **The reviewable, offline record is lost and only partly restored.**
  Today what is in force is a tracked file, reviewable in a pull request
  and per branch (Parallax). A pointer file restores "which activation"
  and can carry the revision last used, but Charter cannot be read at a
  past revision or fingerprint, so a reviewer cannot see what changed.
- **Charter is not yet independently useful as content.** The served
  `implement` prompt names `spec-kitty` 21 times (Unencumbered Kitty), and
  with a minimal preset and nothing stated, "nothing applies" (Open Door).
  Journey C works as a mechanism and is thin as a product.
- **The journey is narrow.** One work package, no dependencies, no
  rejection cycle, no rebase, no resume, no Windows. It shows the main path
  survives. It does not show nothing else breaks.
- **96 files still import removed names** on the slice tree (411 imported
  symbols). The journey did not call them; other paths may.
- **Second-order dead code is not counted.** Once the callers of section
  2.5 go, more of `invocation`, `skills` and `kernel` is unreachable. The
  17.9% is a floor for this cut, not an estimate of the end state.

## 4. Meaningful guarantees and verification

Guarantees worth carrying across, each with where it holds today.

| Guarantee | Today | Verification proposed |
|---|---|---|
| A Mission runs from `init` to a consolidated change with no governance provider | Holds only because the machinery is always present | The lifecycle journey of this operation, as one end-to-end test through the CLI, on `single_branch` and `lanes_with_coord` |
| A mission type that is defined can be used; one that is not is refused by name | Holds, through the activation gate | Same journey, plus one negative case |
| What `init` installs for a harness is what the sources say | Holds; drift detection exists | Existing tool-surface tests, kept |
| "Could not ask" is never rendered as "nothing applies" | **Does not hold** on the prompt paths (section 3.5) | The #8257 adapter tests against a loopback stand-in, plus one journey step: pointer present, service absent |
| A write with no answer is not repeated blindly | Holds in #8257, with a negative test | Keep that test |
| Delivered guidance is complete or says it is not | Holds in #8257's rendering (count line); Core #7908 | Keep; extend to the proportionate form when it exists |
| The work names what it was done under | Does not hold | The provenance line in the prompt and the pointer's recorded revision. A durable record on the status event waits for the Events undertaking |
| Core never contacts a service unless the project names one | Holds trivially | One journey step: no pointer, no network |

What this deliberately does not ask for:

- No test suite for the retained slice beyond what already covers it. It is
  moved, not changed.
- No parity test between the Python resolution and Charter's. Charter is
  the authority (ADR-0084); the Python is being retired, and Unencumbered
  Kitty showed there is little default behaviour to match.
- No architectural gate for the new module. It has one caller set and one
  question; a boundary test would pin structure, not behaviour.
- The diff-cover and existing mandatory checks stay as they are.

One verification gap to close before the demolition step, not after: Core's
test start-up must stop depending on the removed package (pin guard, wheel
build hook), or the suite cannot say anything about the cut.

## 5. Transition and compatibility

**Installation.** The wheel today ships `src/charter` and force-includes
`packs/built-in` through a build hook that imports the governance package.
Both change. What replaces the hook depends on D-2. A wheel that ships its
mission definitions as ordinary package data needs no hook at all.

**Fresh projects.** Nothing to migrate. `init` simply writes two files
fewer. A fresh project that wants governance adopts an activation.

**Existing projects with no charter** (only the seeded
`activation.yaml`). Probed: a project initialised by unmodified Core was
operated by the slice tree. Status and mission commands work and the
leftover `activation.yaml` is ignored. *One project, a handful of commands.*

**Existing governed projects.** Not exercised. What can be said from
reading:

- The project's state is `.kittify/charter/` (charter, interview answers,
  activation ledger, synthesized artefacts, provenance) and
  `.kittify/charter-packs/` (project-local artefacts).
- The activation ledger is plain YAML with allow and deny lists per kind.
  Translating it into an activation document (packs, selections,
  exclusions) is mechanical in shape. *Not tried.*
- Project-local and synthesized artefacts have no route into Charter except
  as a project pack, which is open work (Core #452, #8018 per the #8257
  description).
- The closeout requires that "each project must have an unambiguous
  authoritative governance provider". The pointer file gives that a
  concrete form: a project with the pointer is governed by Charter; a
  project with a legacy charter and no pointer is on the incumbent until it
  moves; a release that no longer contains the incumbent must refuse to
  treat a legacy charter as "no governance" and say what to do instead.

**Upgrade.** `upgrade --dry-run` is the one journey step that fails for a
transition reason. 21 of 48 migration modules mention the removed package
and 11 import it. Shipped migrations may not be edited; the existing
supersession table lets a shipped migration become a recorded no-op. The
alternative is a version floor: projects older than the last release that
contains the incumbent upgrade through that release first. The floor is
simpler and removes more; the supersession route keeps single-step
upgrades (D-7).

**Historical evidence.** Mission records under `kitty-specs/`, status event
logs and the migration ledger do not depend on the removed code and stay
readable. Old `.kittify/charter` files are plain text and can stay in the
project as a record with nothing left that executes them.

**Command names.** `spec-kitty charter context` is named in Open Packs
material that Charter serves. A thin command of that name, backed by the
one question, keeps those instructions true. Every other `charter`
subcommand has no such caller that this operation found.

## 6. Recommended sequence

*Replaced by [extension](./extension.md), section 6.2. Kept as first written.*

Ordinary topic branches and pull requests against `main`. The first two
steps change no behaviour and do not integrate a service, so they do not
wait for the adoption decision, and Wayfinder ADR-0004 A4 ("no additional
service integration is to be introduced into Legacy") does not bear on
them. Whether they land before or after the 4.0.0 release is a release
question, not an architectural one.

| Step | Content | Depends on | Rough size |
|---|---|---|---|
| **1. Rehome what is not governance** | Move the retained slice, the utilities, the constants and Core's skills and templates out of `src/charter` into Core-owned homes. Repoint importers. No behaviour change | Nothing | About 7,500 lines moved, about 100 importing files touched. Mechanical. Days |
| **2. Free the test start-up and the wheel build** | Pin guard, reset fixtures, build hook stop importing the governance package | Step 1; D-2 for the hook | Small, but it unlocks measuring everything after |
| **3. Mission types without activation** | The mission-type context becomes a definition reader. `init` and `upgrade` stop provisioning a ledger. Preflight gates go | D-1 | The 27-line patch shows the shape; the honest version deletes most of a 1,626-line file. Days |
| **4. The one question** | The module of section 1.2 with its three states, built from #8257's adapter. The three hand-offs, profile projection and pack skills go through it. Thin `charter context`. Adopt-an-activation command | D-3, D-5, the adoption decision | #8257 is 1,142 lines with tests; the call-site work is small. The proportionate presentation is the unknown. One to two weeks, mostly presentation |
| **5. Take Core's own repository across** | Establish its governance in Charter, adopt it, compare what a performer receives | Step 4; project-pack route for local artefacts | Unknown. This is the experiment no operation has run, and it should gate step 6 |
| **6. Demolition** | Delete `src/charter`, the ring, their tests and architectural gates, the CI shards, the package entry. Migrations per D-7 | Steps 1 to 5 | About 78,000 source lines and at least 122,000 test lines. Mostly deletion; the review burden is in what is kept |
| **7. Second ring** | The items of section 2.6, each on its own | Step 6 | Not estimated |

Parallel work: within step 1 the three moves (utilities to `kernel`,
assets, process definition) are independent. Step 4's adapter and its
presentation can proceed beside steps 1 to 3. Charter-side deficiencies
(below) are independent of all of it.

Coexistence is confined to one place: between steps 4 and 6 the incumbent
and the question both exist in the source, and the pointer file decides per
project which one answers. That window should be one release, and step 5 is
what closes it.

**Charter deficiencies, separate from Core's needs.** None blocks steps 1
to 3.

- No read at a past revision or fingerprint, so a work record cannot be
  resolved later.
- Built-in packs are placed by hand; the closeout asks for registration
  without a second provisioning path (charter #773).
- Nothing is in force by default, and the default preset puts little in
  force.
- No skills are served, because Open Packs carries none outside its
  internal pack.
- Served material assumes the Spec Kitty CLI.
- No service release carries what the experiments used.
- Open Door's open items: charter #781 to #783, open-packs #406, #407.

## 7. Decisions for the Architect

| | Decision | What the evidence says | Recommendation |
|---|---|---|---|
| **D-1** *(not accepted as formulated; see [extension](./extension.md) 5.4)* | Are mission types and steps Core's process definition or governance? | Core cannot run without them and can run with nothing else. "Core must remain independently useful without Charter" cannot be met if they are only Charter's to serve | Process definition, Core's. Charter may also publish them for contributors who do not use Core |
| **D-2** | Where do Core's mission definitions live? | Today in Open Packs, fetched by pin through the governance package. Bike Shed found the step prompt is "a Core command page" | In Core's own tree, as package data. One representation, no build hook. Open Packs keeps what is tool-neutral |
| **D-3** | Provider named but unanswering: refuse, or proceed and say so? | The incumbent proceeds, silently degraded. K-7 and Native Kitty D4 forbid silence, not proceeding | Refuse on the four commands that hand work to a performer; never on the rest. An explicit per-invocation override is a smaller decision inside this one |
| **D-4** | Does Core establish governance, or only adopt an existing activation? | #8257 does both. The closeout warns against reproducing implicit adoption | Adopt only. Establishment is Charter's journey |
| **D-5** | Generated client in the wheel, or a small typed reader checked against the pinned contract? | #8257's client is not committed and cannot run in CI. Unencumbered Kitty's reads took 102 lines. Core needs about five operations of 81 | Maintainer's call once D-4 is settled. If adopt-only, the small reader with a conformance check is proportionate; keep the handshake and the lock either way |
| **D-6** | Is establishment by interview and synthesis wanted, and where? | About 8,900 lines in Core. Charter will not do it. Unencumbered Kitty asked the same question | Not in Core. If wanted at all, as a skill that writes to Charter. Removal need not wait for the answer |
| **D-7** | Old migrations: supersede individually, or set a version floor? | 11 migrations import the package | A floor at the last release containing the incumbent |
| **D-8** | Do Open Packs instructions keep naming `spec-kitty charter …`? | 84 files. Keeping `charter context` as a thin command honours them at low cost | Keep the one command now; neutral wording is an Open Packs matter on its own schedule |
| **D-9** | Does a Core with no provider ship any agent profiles? | 25 per harness vanish | No. They are governance material. Say so in the release note |
| **D-10** | Which line does this land on, and when is Charter adopted as a product dependency? | The closeout leaves adoption to a later decision; steps 1 to 3 do not need it | Authorise steps 1 to 3 now as ordinary work; tie steps 4 to 6 to the adoption decision |

## 8. Reproducing

```bash
# Core, local copy of 8d34df67, with packs synced (make sync-packs)
git rm -r src/charter
git rm -r src/specify_cli/cli/commands/charter src/specify_cli/cli/commands/charter_bundle.py \
  src/specify_cli/charter_runtime src/specify_cli/charter_packs src/specify_cli/charter_pack_synthesizer \
  src/specify_cli/charter_activate.py src/specify_cli/drg_writers \
  src/specify_cli/cli/commands/_charter_pack_collect.py src/specify_cli/cli/commands/_charter_pack_health.py

# Put the retained slice back from 8d34df67 (23 modules + 3), with package __init__ files that
# defer to the instrument; restore offering/skills, offering/templates, offering/schemas, offering/workflows.
# Each package __init__.py under the restored src/charter defines a module __getattr__ that calls
# sitecustomize.lookup(__name__, name). (Omitted from the first version of these notes; extension 10a.)
# Apply probes/mission-type-context-without-governance.patch and probes/consumer-edits.patch.

# Instrument: a directory holding probes/tombstone_sitecustomize.py as sitecustomize.py, first on PYTHONPATH
TOMB_SRC=<copy>/src TOMB_LOG=<log> TOMB_NEUTRAL=probes/no_provider_answers.py \
  PYTHONPATH=<instrument-dir>:<copy>/src python -m specify_cli --version

# Journey: <src> <instrument 0|1> <workdir> [topology]
python probes/lifecycle_journey.py <copy>/src 1 <workdir> single_branch
python probes/lifecycle_journey.py <copy>/src 1 <workdir> lanes_with_coord

# Closure
python probes/import_closure.py src top <module> [<module> ...]
```

The paths inside the probe files are those of the laboratory container and
need changing.
