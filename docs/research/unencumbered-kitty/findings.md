---
okf_version: "0.2"
title: "Operation Unencumbered Kitty: findings"
description: "What happened when Core's governance code was deleted in a laboratory clone, what the Charter service already answers when used directly, and the smallest replacement tried. Evidence and advice, 15 December 2026."
doc_status: draft
updated: 2026-12-15T00:00:00Z
type: Context
kind: Reference
tags: [research, core, charter, open-packs, integration, removal, unencumbered-kitty]
audience:
  - profile: architect
    guidance_text: Read the short answer and section 9. Nothing here is decided, and no canonical page is changed.
  - profile: kitty-maintainer
    guidance_text: Sections 2 to 4 and 8 hold the measurements and the proposed next step, as evidence and recommendation, not assignment.
related:
  - research/unencumbered-kitty
  - research/unencumbered-kitty/commission
  - plans/roadmap
  - plans/charter-integration-dependencies
  - context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout
---

# Operation Unencumbered Kitty: findings

Evidence and advice from one laboratory session on 15 December 2026. Nothing
here is architecture or a decision. Everything was done in local clones and a
scratch branch; nothing was pushed to Core, Charter or Open Packs.

## Short answer

Wholesale removal is feasible, and it is cheaper than keeping parts.

- **Removed:** 120,509 lines in 507 files of Core's `src/`, about a fifth of
  its Python. With the deleted names kept importable by a recording
  instrument, 8,650 of 11,851 focused lifecycle tests still pass.
- **Really lost:** four things. Core's workflow engine cannot read its own
  mission types and steps. `init` no longer installs the agent tool surface.
  Agents cannot ask what applies to an action. Nobody can establish a
  project's governance.
- **Already answered by Charter:** three of the four, for a fresh project on
  Open Packs content, over HTTP, in 0.1 to 0.3 seconds per read. The fourth,
  the tool surface, is Core's own asset and was only stored in the deleted
  package. A 102-line client in Core replaced the `spec-kitty charter
  context` surface.
- **Charter's answer is not yet consumable as it comes.** A fresh agent got
  real guidance and worked under it, but the full context for one action is
  600 KB or more, and the served prompts assume the Spec Kitty CLI.
- **The real obstacle is not Charter.** It is that Core's workflow engine
  takes its process definition (mission types, steps, expected artefacts,
  templates) through the governance code. That is one adapter to write, not
  a compatibility layer.
- **Keeping parts is the expensive option.** Retaining only the
  mission-definition modules drags back 67% to 86% of the deleted package
  through its imports.

The comparison with Core's own behaviour was made on a fresh project only,
where both Core and Charter put almost nothing in force by default. Richer
governance (org packs with directives, project material) was exercised
directly against Charter but not through Core.

## 1. What was examined

| Repository | Revision | Used for |
|---|---|---|
| `open-kitty/spec-kitty` (Core) | `f4201272` (`4.0.0rc9`) | Removal experiment, scratch branch `scratch/unencumbered-removal`, local only |
| `open-kitty/spec-kitty-charter` | `6ce345d` | Service built from source (`./gradlew :deployable:bootJar`, jar `0.1.0-SNAPSHOT`), run on loopback |
| `open-kitty/open-packs` | `ce51f84` | Nine packs placed in the service's configuration root |
| Wayfinder | `a004370` | Reference for intended responsibilities |

Limits, stated once:

- The service ran from `main`, not from a release. Results may not hold for
  the published `service-v0.1.0-rc.3`.
- Tests were run in twelve lifecycle directories of Core (`next`, `runtime`,
  `missions`, `init`, `tasks`, `review`, `retrospective`, `dossier`, `agent`,
  `cli`, `status`, `lanes`), not the whole suite. No baseline run of the same
  directories was made on the unmodified tree, so the 193 failures not traced
  to governance are not attributed.
- Only a fresh project was tried. No existing project was migrated.
- The direct-consumption trial (section 6) was one agent, one scenario,
  started by this session. Its report is relayed, not re-verified.
- The sibling squad (Operation Bike Shed) was not consulted.

## 2. What was removed

Two cuts, each committed on the scratch branch.

| Cut | Paths | Files | Lines deleted |
|---|---|---|---|
| 1 | `src/charter/` (activation, offering, facades) | 425 | 97,085 |
| 2 | `specify_cli/cli/commands/charter/`, `charter_bundle.py`, `charter_runtime/`, `charter_packs/`, `charter_pack_synthesizer/`, `charter_activate.py`, `drg_writers/`, `_charter_pack_collect.py`, `_charter_pack_health.py` | 77 | 23,685 |

Against `main`, `git diff --stat -- src` reads
`507 files changed, 108 insertions(+), 120509 deletions(-)`: 96,817 lines
under `src/charter` (77,678 of them Python) and 23,692 elsewhere.

Tests written for the removed code were counted, not run:

| Tests | Files | Lines |
|---|---|---|
| `tests/charter`, `tests/charter_offering`, `tests/charter_pack_synthesizer` | 636 | 153,354 |
| All test files that import a removed module | 997 of 4,782 | 313,463 of 1,415,136 (22%) |

## 3. What broke

### 3.1 At import

After cut 1, with nothing else changed:

- The CLI does not start (`ModuleNotFoundError: No module named 'charter'`
  from `runtime/next/decision.py`).
- 660 of 1,132 modules fail to import. 655 fail on the missing package; 138
  files import it directly, the rest inherit the failure.
- 5 fail for a different reason: `specify_cli.bulk_edit` reads its
  occurrence-map schema from `src/charter/offering/schemas/`. That schema is
  not governance; it was only stored there.

Import failure says who mentions the package, not who needs it. To separate
the two, a recording instrument was put in place of the package
([`probes/tripwire_charter_init.py`](probes/tripwire_charter_init.py)): every
removed name imports, and every actual use is logged and refused. It is an
instrument and was not treated as a replacement.

With the instrument and both cuts: 1,050 of 1,055 remaining modules import,
and `spec-kitty --help` works. 102 source files still import removed names.

### 3.2 On the main journey

Compared on a fresh git repository, unmodified Core beside the cut tree.

| Step | Unmodified | Cut tree |
|---|---|---|
| `spec-kitty init --ai claude --non-interactive` | Commits 199 project files | First run stops in `provision_mission_type_activations`. With that one call skipped: exits 0 and commits 6 files. Skills, slash commands, agent profiles, mission templates and `.kittify/charter/activation.yaml` are absent ("Could not run tool surface repair") |
| Any command in the initialised project | Works | Every command fails at start-up: the per-invocation refresh of agent commands calls `apply_spdd_blocks_for_project`. Works once that call is dropped at three call sites |
| `spec-kitty specify "temperature converter" --json` | Creates the mission | Refused: `existing_mission_types()` was called |
| Test start-up (`tests/conftest.py`) | Works | Refused: the pack-tree pin guard calls `load_pack_pin`; then a session fixture calls `resolve_canonical_repo_root.cache_clear()` |

### 3.3 In focused tests

`pytest` on the twelve directories, cut tree, instrument in place, the two
harness couplings above neutralised:

| Outcome | Tests |
|---|---|
| Passed | 8,650 |
| Failed or errored | 3,165 |
| Skipped | 36 |

2,869 of the 3,165 name a removed symbol directly. 73 distinct symbols
account for all of them:

| What the failing tests reached for | Tests | Symbols | Reading |
|---|---|---|---|
| A test-only reset hook of the charter preflight warning, and a cache reset | 1,532 | 2 | Test scaffolding. One fixture accounts for every error in `tests/agent` (1,478) |
| Mission-type, step and expected-artefact definitions (`read_mission_type`, `load_manifest`, `existing_mission_types`, `builtin_missions_root`, …) | 711 | 21 | Genuine operational capability, but it is Core's workflow engine reading its own process definition |
| Path, tier and template resolution, content hashing (`asset_tier_candidates`, `hash_content`, `resolve_canonical_repo_root`, …) | 214 | 8 | General utilities housed in the governance package |
| The charter preflight gate in `next` and `implement` | 193 | 3 | Consumer of an implementation detail (staleness of Core's own compiled bundle) |
| The `charter` command group and the activation impact scan | 124 | 17 | Tests of the removed surface |
| Governance context, active charter, activation ledger | 40 | 10 | Genuine governance consumption |
| SPDD block substitution in rendered prompts | 37 | 1 | Presentation; Charter's served prompt already carries the block markers |
| Pack fetch, pin and digest | 14 | 5 | Distribution and provisioning |
| Other | 8 | 6 | — |

Of the rest, 103 mention governance indirectly (for example the constant
`charter.bundle.CHARTER_YAML`), and 193 do not.

Set the scaffolding row aside and roughly 1,630 tests in these directories
fail for a reason connected to the removal, about 14% of those run.

## 4. The five kinds the commission asked to distinguish

**Genuine operational capabilities that become unavailable**

- Reading mission types, steps, expected artefacts and templates. `specify`,
  `next`, `dossier` and `retrospective` all stop here. This is the largest
  real loss and it is not governance in Wayfinder's sense: it is the
  coordinator's process definition, delivered as pack content.
- Installing the agent tool surface at `init` and refreshing it on every
  command: 193 of 199 files.
- Asking what applies to an action (`charter context`), choosing an agent
  profile, model routing.
- Establishing governance: interview, generate, synthesize, activate, pack
  management.

**Consumers coupled to obsolete implementation details**

- 102 remaining files import removed names; the test run shows most never
  call them on these paths.
- The charter preflight gate checks whether Core's own compiled bundle is
  stale. With no local bundle there is nothing to be stale.
- The SPDD substitution runs inside every prompt render, including at CLI
  start-up, whether or not the project uses SPDD.
- Eight general utilities (repository root, hashing, tier candidates) and
  one schema live in the governance package for historical reasons. They
  need a new home, not a replacement.

**Tests protecting behaviour we intend to abandon**

- 636 dedicated test files, 153,354 lines.
- 1,478 errors from one reset fixture.
- Pack-pin and repository-root guards in the shared `conftest.py`.

**Distribution and provisioning that belongs elsewhere**

- The wheel build hook (`hatch_build.py`) fetches and verifies
  `packs/built-in` through `charter.offering.packs`.
- Core finds its shipped mission prompts by walking up from the *install
  location of the `charter` package* (`runtime/agent_commands.py`). Deleting
  the package made `init --help` fail with "doctrine offering package has no
  search location".
- `charter_packs/` (2,859 lines) fetches packs over https and git. The
  Charter service has its own registration sources.

**Historical compatibility machinery**

- 11 upgrade migrations and 3 migration modules import the removed package.
- The activation ledger and its predecessors (Evolutionary Bridge counted
  four activation homes).

## 5. What Charter already answers

Exercised directly with `curl`, no Spec Kitty CLI, on the nine Open Packs
packs. The agent trial is reported in section 6.

| Need | Request | Observed |
|---|---|---|
| Know what is on offer | `GET /offering` | 200. Lists packs with levels. A pack whose dependencies are absent is reported under `refusedClosures` with one violation per missing pack; adding the three missing packs was picked up on the next read without a restart |
| Establish a project's way of working | `POST /activations`, then `PUT /activations/{id}/presets/default` with `If-Match` | 201, then 200. The preset added four mission types and the routing catalogue. Before the preset, nothing was in force: `mission_type_not_in_force` |
| What applies to an action, with a reference | `GET …/mission-types/software-dev/actions/implement/context` | 200, about 1.3 KB, 0.08 to 0.11 s. Carries `revision` and `governanceFingerprint` |
| The rendered step prompt | `GET …/actions/{action}/prompt` | 200. specify 51 KB, plan 23 KB, implement 19 KB, review 18 KB; 0.22 to 0.28 s |
| The mission type as data | `GET …/artifacts/mission_type/software-dev` | 200, 5 KB: 13 steps, path conventions, expected output artefacts, three skeletons (`spec-template.md`, `plan-template.md`, `task-prompt-template.md`) |
| One step as data | `GET …/mission_type/software-dev/steps/implement` | 200, 25 KB: expected inputs, substeps, delegations to tactics, paradigms and tool guides |
| Which profile to adopt | `GET …/actions/implement/profile-selection` | 200: `generic-agent`, fit `fallback` |
| Refusals | unknown action; no `If-Match`; missing parameter | 404 `action_not_found`, 428, 400, each with a sentence that says what to do |

Two observations that are not gaps but matter:

- **A new activation establishes nothing.** This matches the closeout of
  14 December ("registering it establishes nothing"). It also means a thin
  consumer must create the activation and apply a preset as an explicit act.
- **On a fresh project Core's own machinery also serves almost nothing.**
  Unmodified `spec-kitty charter context --action implement --json` returns
  26 KB of envelope whose `directives`, `tactics`, `styleguides` and
  `toolguides` are empty and whose context text is 154 characters. Parity on
  the default journey is a low bar.

## 6. The direct-consumption trial

A fresh agent was given the service's address, a token and two sentences
about packs and activations. It was told not to use the Spec Kitty CLI, the
repositories or the contract file on disk, and to carry a small Python work
package through `implement` and a self-review. Its command log is
[`probes/trial-b-agent-log.txt`](probes/trial-b-agent-log.txt). About 75
requests in all. What follows is its report, condensed; the squad did not
re-run it.

| Goal | Outcome | Evidence |
|---|---|---|
| Establish the project's way of working | Achieved, with friction | 3 calls to an activation with the default preset, then 7 more before it was useful. The preset put 6 artefacts in force and left 435 inactive, though its description says "Every built-in artifact is effective" |
| Find mission types and get guidance per action | Achieved, with friction | After selecting the mission type with `{"cascade":["all"]}` (193 artefacts added): 136 to 168 artefacts per action. With bodies the context is 616 KB to 761 KB; references only, 57 to 72 KB |
| Profile, model, skills, templates | Achieved, with friction | `python-pedro` for implement only after the environment fact `language=python` was set; `reviewer-renata` for review. Model recommendation needs `agentProfile`. Four skeletons. **Skills: none served** |
| Do the work under the guidance | Achieved | 12 tests pass, `mypy --strict` and `ruff` clean. The agent names the served items that changed what it did (test first with a recorded red run, separate quality gates, Python conventions, a format check that caught a file) |
| A reference to what it worked under | Achieved, with friction | `revision`, `governanceFingerprint` and an ETag on every read; 304 on a conditional read; re-sending the saved configuration reproduced a byte-identical context |
| Change and observe | Achieved | Excluding one directive changed the revision and the ETag. **`governanceFingerprint` did not change** |
| Refusals | Mostly intelligible | Coded 404s and 422s with pointers. One bare 400 |
| Latency (median of 8) | — | Context 80 ms; with bodies 287 ms; prompt 201 ms; profile selection 759 ms |

Gaps it hit, as distinct from friction:

- **No guidance sized for an action.** 600 KB and more cannot be read whole.
  The closeout's "Never silently truncate governance" puts presentation on
  the consumer, so this is where a consumer has work to do.
- **No prompt usable without the Spec Kitty CLI.** The served `implement`
  prompt mentions `spec-kitty` 21 times. Everything tied to lanes, work
  package files, status transitions and commits could not be acted on.
- **No read of a past revision or fingerprint.** `?revision=` is ignored.
  The agent could only keep its own copy of the configuration.
- **No skills.** Checked afterwards by the squad: the Open Packs packs carry
  none. Core's 45 skill directories lived in `src/charter/offering/skills`
  and were deleted with it. They are Core's own distribution asset, not
  governance content, and need a home in Core.
- **Pack guidance for the language does not reach the action by default.**
  No python-pack artefact at depth 0; `depth=1` brings three.

The unchanged fingerprint after an exclusion was investigated afterwards and
is by design, not a defect. The two values digest different things:

- `revision` digests the activation document: packs, selections,
  exclusions.
- `governanceFingerprint` digests the *content* of the packs in the
  activation's closure. The contract says so
  (`contracts/charter/schemas/EffectiveActionContext.yaml`: "the configured
  id and level of each closure pack and the files of those packs … With
  revision, it ties the answer to both the document and the packs of its
  closure").

Reproduced on a second instance of the service, reading the `implement`
context after each step:

| Step | `revision` | `governanceFingerprint` | Artefacts |
|---|---|---|---|
| Baseline | `71ec094c9392` | `0071a303f8bc` | 159 |
| Exclude `DIRECTIVE_025` | `c2c0f673051a` | unchanged | 157 |
| Edit a file in a pack inside the closure (`foundation`) | unchanged | `9c7b81ef56a0` | 157 |
| Edit a file in a pack outside the closure (`python`) | unchanged | unchanged | 157 |

So neither value identifies the governance on its own; the pair does. A
work record that cites what applied (K-7) has to carry both. That is a
consumer rule, not a change to ask of Charter.

The helper the agent asked for is about 30 lines: `setup` (activation,
preset, cascade selection, role profiles, environment facts, save the
reference), `guide <action>` (profile, then only the items that apply
through the action or the profile, titles and rules only) and
`pin`/`restore`.

## 7. The smallest replacement tried

A Core-side consumer in two files, 102 lines
([`probes/thin_consumer_client.py`](probes/thin_consumer_client.py),
[`probes/thin_consumer_cli.py`](probes/thin_consumer_cli.py)):

- The project records a pointer, `.kittify/charter/service.yaml`: service
  URL, activation id, token file.
- Core holds no governance model. It asks, and passes on the answer with its
  `revision` and `governanceFingerprint`.
- There is no fallback. If the service cannot be asked, the command says so
  and exits 2. It does not read that as "nothing applies" (guidance
  collaborations, K-7).

Run in the cut tree against the live service:

| Command | Result |
|---|---|
| `spec-kitty charter context --action implement --json` | The service's answer with fingerprint, 1.8 s wall-clock (unmodified Core: 3.5 s for its own) |
| `spec-kitty charter prompt --action review` | The rendered review prompt |
| `spec-kitty charter profile --action implement` | The profile selection |
| `… --action bogus` | `GOVERNANCE_UNAVAILABLE … 404 action_not_found: the closure holds no action 'bogus' of the mission type 'software-dev'` |
| Service unreachable | `GOVERNANCE_UNAVAILABLE … could not ask the governance provider at http://127.0.0.1:18999: Connection refused` |

The command name was kept on purpose. Open Packs content names it: 99
occurrences of `spec-kitty charter context` in the packs, and the step
definition Charter itself serves for `implement` begins with the substep
`spec-kitty charter context --action implement --json`.

One recovery was then attempted on the main journey. `specify` asks which
mission types are in force. Replacing that one call with a five-line read of
the activation's `mission_type` artefacts worked. The next call,
`resolve_mission_type_context`, returns a rich Python object (its module is
1,626 lines) that template resolution and the runtime then consume. That is
where a real adapter is needed, and the session stopped there. The data the
adapter needs is in Charter's mission-type answer (steps, path conventions,
expected artefacts, skeletons); the adapter itself was not written.

The edits made to consumers, seven files, are in
[`probes/consumer-edits.patch`](probes/consumer-edits.patch).

## 8. The seven questions

**1. How much can actually be removed?**
All of it: 120,509 source lines and, with them, at least 153,354 lines of
dedicated tests. What cannot simply be deleted is the reach into it: 102
files still import removed names, and 73 symbols are really called on the
lifecycle paths tested.

**2. Which meaningful capabilities are lost?**
Four: the process definition the workflow engine runs on; provisioning of
the agent tool surface; action guidance with profile and routing; and
establishment of a project's governance.

**3. Which can Charter already fulfil?**
On a fresh project with Open Packs content, three of the four have an
answer in the service today: mission types and steps as data, action
context and rendered prompts with a reference, activations and presets.
Sections 5 and 6 have the requests. The tool surface does not: the service
served no skills, because the packs carry none.

**4. Which need a thin consumer or more tooling?**

- A client and a project pointer (tried: 102 lines).
- A mission-type adapter, so the runtime takes steps, expected artefacts and
  templates from the service's answer. Not written. It is the one piece of
  real work, and it replaces 21 symbols and 711 of the failing tests.
- A home in Core for its 45 skill directories and its command templates,
  and an installer that reads them from there. Not tried.
- Presentation: cutting 600 KB of resolved guidance down to what one
  performer can use for one attempt, without dropping any silently. Not
  tried; the trial agent's `guide` helper is a sketch of it.
- Something that starts the service and gives it packs. Core already has
  `spec-kitty service` and a pin mechanism; no Charter pin exists yet.
- Recording the fingerprint on the work package and the attempt (K-7). Not
  tried.

**5. Which requirements disappear?**

- The preflight gate, the bundle freshness checks and the compiler: there is
  no local compiled bundle to keep fresh.
- The activation ledger and its seeding at `init`: the activation lives in
  the service.
- Pack fetch, pin, digest, tier resolution and the wheel build hook, as
  Core's business.
- SPDD substitution inside Core's renderers.
- The DRG model and loaders in Python (11,085 lines).
- The synthesizer, interview and context renderers (about 15,000 lines), as
  Python in Core. Whether establishment by interview is wanted at all, and
  where, is a decision (section 9); Charter is deterministic and will not
  do it.
- Eleven migrations that exist to carry earlier charter layouts forward, if
  fresh projects go first.

**6. What genuine obstacles are there?**

- **The process definition travels as governance.** Until the runtime takes
  mission types from an adapter, nothing after `init` works. This is the
  critical path.
- **Selective retention does not work as a shortcut.** Measured on `main`:
  keeping the mission-definition modules pulls in 169 modules and 52,220
  lines at import (67% of the package), 86% counting lazy imports. Keeping
  only the three utility modules still pulls in 20%.
- **Open Packs content addresses Core's CLI.** 84 of 1,043 pack files name
  `spec-kitty charter …`; 150 name some `spec-kitty` command. Removing a
  command breaks instructions the service will keep serving.
- **Every command would need a running service.** Today Core works offline
  from tracked files that are reviewable in a pull request (Parallax, §12).
  The JVM service started in 3.8 s here. Who starts it, and what a command
  does when it is not there, are not settled.
- **No release of the service carries what was used.** The trial used `main`.
- **The reference cannot be read back.** `revision` and
  `governanceFingerprint` together identify what applied (section 6), but
  there is no read by a past pair; a consumer must keep its own copy.
- **Existing projects.** Not examined. Their `.kittify/charter` state has no
  path into an activation that this session saw.

None of these makes wholesale replacement impractical. The first is work;
the others are decisions.

**7. The most economical next intervention**

One vertical slice on a fresh project, in a branch that deletes instead of
wraps:

1. Write the mission-type adapter over Charter's `mission_type` and `steps`
   answers and point the 21 symbols' callers at it.
2. Put the 102-line client behind `next` and `implement` so the prompt and
   the fingerprint come from the service, and record the fingerprint on the
   work package.
3. Move the eight utilities, the one schema, the skills and the command
   templates out of `src/charter` into Core's own distribution.
4. Delete `src/charter` and the ring for real, and delete their tests.

The instrument used here makes step 1's progress measurable: the count of
tripped symbols on the same twelve directories starts at 73.

This agrees with the closeout's first increment ("Establishing project
governance in Charter, consulting it from Charter and delivering the
resulting guidance to actual operational consumers") and with R-3
("Transfer the responsibility and its callers. Retire superseded
mechanisms").

### Wholesale, selective or incremental

| Approach | What the evidence says |
|---|---|
| Wholesale removal, minimal replacement | Feasible for a fresh project. Cost is one adapter, one client, a tool-surface feed and service provisioning. Leaves existing projects without a path until a migration is decided |
| Selective retention | Measured as the worst of the three: the package is too interconnected to keep a part. If anything is kept it should be the pack *data* (mission YAML), not the Python |
| Incremental transfer | Justified for existing projects' migration and for the order of work. Not justified as a seam: `charter.offering.api` has no CLI callers (Parallax), and the instrument shows the real call surface is 73 symbols, small enough to move whole |

Against the destructive reading: the passing 73% is partly an artefact.
Many tests never reach governance because they mock it or stop early, and
the journey test shows that nothing after `init` works. Against the
conservative reading: on the default journey Core's governance output is
nearly empty, so there is little historical behaviour to preserve.

## 9. Decisions this puts to the Architect

1. **Are mission types and steps governance or process definition?** Today
   Charter serves them and Core's engine depends on them. If they are the
   coordinator's own, Core could read the pack data directly and need
   Charter only for guidance. This bears on R-5 (ownership) and decides the
   shape of the adapter.
2. **May a Core command require a running Charter service?** And if the
   service is absent: refuse, or proceed and say so.
3. **Is governance establishment by interview and synthesis to be replaced,
   and where?** Not in Charter (deterministic). A skill is the obvious
   candidate; this session did not try one.
4. **Do pack instructions keep naming `spec-kitty charter …`?** Keeping the
   names makes them a consumer contract; changing them is an Open Packs
   change across 84 files.
5. **What does a work record cite?** The pair of revision and fingerprint
   identifies what applied but cannot be read back later; is the pair
   enough, or must the consumer also keep the configuration or the content?
6. **Fresh projects first?** The closeout allows it. This evidence supports
   it and says nothing about migrating existing ones.

## 10. Reproducing

```bash
# Core, scratch branch from f4201272
git rm -r src/charter
git rm -r src/specify_cli/cli/commands/charter src/specify_cli/cli/commands/charter_bundle.py \
  src/specify_cli/charter_runtime src/specify_cli/charter_packs src/specify_cli/charter_pack_synthesizer \
  src/specify_cli/charter_activate.py src/specify_cli/drg_writers \
  src/specify_cli/cli/commands/_charter_pack_collect.py src/specify_cli/cli/commands/_charter_pack_health.py
mkdir -p src/charter && cp probes/tripwire_charter_init.py src/charter/__init__.py
git apply probes/consumer-edits.patch
python probes/import_walk.py
pytest tests/next tests/runtime tests/missions tests/init tests/tasks tests/review tests/retrospective \
  tests/dossier tests/agent tests/cli tests/status tests/lanes -n 3 --timeout 90 -o addopts="" --junitxml=junit.xml

# Charter, from 6ce345d
./gradlew :deployable:bootJar
CHARTER_TOKEN=… java -jar service/deployable/build/libs/deployable-0.1.0-SNAPSHOT.jar \
  --configRootLocation=<root with open-packs packs under packs/> --server.port=18080
```

The instrument writes each refused use to the file named by
`CHARTER_TRIPWIRE_LOG`. The paths in the probe files are those of the
laboratory container and need changing.
