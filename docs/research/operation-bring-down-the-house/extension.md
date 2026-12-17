---
okf_version: "0.2"
title: "Operation Bring Down the House: the Charter-enabled extension"
description: "Reduced Core against a live Charter service and Open Packs, agent profiles, the reassessment after the correction to D-1, and the revised sequence and recommendation."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Context
kind: Reference
tags: [research, core, charter, open-packs, integration, removal, harness, release, bring-down-the-house]
audience:
  - profile: architect
    guidance_text: Read the short answer, sections 5 to 7 and section 10. Sections 5 and 6 replace the initial findings' D-1, target arrangement and sequence.
  - profile: kitty-maintainer
    guidance_text: Sections 1 to 4 and 8 hold the commands, versions, observations and failures.
related:
  - research/operation-bring-down-the-house
  - research/operation-bring-down-the-house/findings
  - context/architect-direction-2026-12-16-bring-down-the-house-extension
  - context/architect-correction-2026-12-16-bring-down-the-house-d1
  - context/architect-closeout-2026-12-16-bring-down-the-house
  - context/architect-direction-2026-12-16-saving-grace-sg6
  - adr/0007-core-executes-work-and-consumes-established-governance
  - research/unencumbered-kitty/findings
  - research/operation-native-kitty-2026-12
---

# Operation Bring Down the House: the Charter-enabled extension

Evidence and advice from the same laboratory session, 16 December 2026,
after two further instructions: the operator's
[experimental extension](../../context/architect-direction-2026-12-16-bring-down-the-house-extension.md)
the Architect's
[correction to D-1](../../context/architect-correction-2026-12-16-bring-down-the-house-d1.md),
and the
[research closeout](../../context/architect-closeout-2026-12-16-bring-down-the-house.md),
in which [the Architect] and [the Architect's delegate] accept the
research as "a valuable foundation for Operation Saving Grace",
names the agreed direction and corrects one further reading (section
10a). Nothing here is architecture or a decision. Every experiment ran in
throwaway local copies; nothing was pushed to Core, Charter or Open Packs.

The [initial findings](./findings.md) stand as first written, as the record
of the removal experiment. **Sections 5 and 6 of this page replace three
things in them: decision D-1, the first responsibility of the target
arrangement (section 1.2), and the sequence (section 6).** The measurements
are unchanged.

Each statement below is one of three kinds, and says which where it is not
obvious: **demonstrated** (run here, with the command or request named),
**inferred** (a consequence drawn from what was demonstrated or read), or
**proposed** (design, not run).

## Short answer

- **Governed work runs on reduced Core.** With Core's governance machinery
  deleted, First Contact's adapter (Core PR #8257) and about 100 lines of
  experimental integration, a Mission ran from `init` to a consolidated
  change with Charter's answer in the prompts: 159 applicable items for
  `implement`, named with their enforcement and reference, in a 14 KB
  prompt. *Demonstrated, against a source build of Charter.*
- **The three situations of D-3 are distinguishable in practice.** No
  provider, provider answering, and provider established but unreachable
  each produced a different, intelligible outcome. Refusal touched only the
  two commands that hand work to a performer.
- **There is no Charter release that can serve today's packs.** The latest,
  `service-v0.1.0-rc.3`, cannot read current Open Packs or Core's own
  pinned pack. Everything governed in this operation ran on a build of
  Charter `main`. *Demonstrated.* This is the main obstacle to the 4.0.0
  direction, and it is a release matter, not a design one.
- **The missing agent profiles are an unresolved delivery and establishment
  responsibility, not lost material.** All 25 profiles Core projects are in
  Open Packs, richer than Core's projection. Establishing a mission type
  with a full cascade puts 2 of them in force. Nothing delivers an
  established profile to a harness.
- **The retained "process definition" slice is mostly not Core's.** Open
  Packs has already re-authored Mission Types in a format Core cannot
  read, and Charter serves them. Of the 26 modules, about 3,900 lines do
  offering, acquisition and composition work, and about 1,400 do
  establishment. Roughly 1,100 are executor input and operational context.
  The initial D-1 mistook "disentangles cleanly" for "belongs to Core".
- **Recommendation:** proceed with the capability replacement on the
  evolving line, as a direction for 4.0.0, **conditional on three things**
  that do not exist yet (section 10). Do not commit the release to it
  before the first of them does.

## 0. What was used, and limits

| Component | Revision | Role |
|---|---|---|
| Core | `8d34df67` (`main`, `4.0.0rc9` line) | Reduced tree of the initial findings, plus PR #8257's files |
| Core PR #8257 | tip `81edbe85` | Adapter, journey, presentation, generator script, 16 tests: all run here |
| Charter, release | `service-v0.1.0-rc.3`, commit `cb9b154`, 20 November 2026 | Installed and run as instructed; could not serve current packs |
| Charter, **source build** | `main` at `7c0ff2f`, `./gradlew :deployable:bootJar`, jar `deployable-0.1.0-SNAPSHOT.jar`, sha256 `52cff072…69fe7c` | Everything governed below. **Not a release** |
| Open Packs | `69df85c` | 19 packs; 18 used |
| Java | Temurin 25.0.5 | |

Limits:

- **One fresh project, one work package, two topologies in the ungoverned
  runs and one (`single_branch`) in the governed runs**, Linux.
- **No harness consumed anything.** Prompts and files were produced and
  inspected; no agent worked under them here. Unencumbered Kitty's trial
  agent is the only evidence that a performer can act on Charter's
  guidance, and it worked from the API directly.
- **The engine was not fed from Charter.** Core still read its mission
  definitions from its pinned pack. Section 5 says why that matters.
- **Existing governed project:** Core's own activation ledger was
  translated into a Charter activation and consulted. No Mission was run in
  Core's own repository under it.
- **Tests:** four lifecycle directories of Core's suite were run on both
  trees. Not the whole suite.
- One session. The integration code is experimental scaffolding; it shows
  the shape and size of the work and is not proposed as written.

## 1. The latest Charter release

*All demonstrated.*

**Which release.** The newest `service-v*` tag of
`open-kitty/spec-kitty-charter` is `service-v0.1.0-rc.3`. The GitHub API
for that repository was not available to the session, so the tag list came
from `git ls-remote --tags` and the asset from the public release URL.

| | |
|---|---|
| Asset | `spec-kitty-charter-service-0.1.0-rc.3.jar`, 31,763,155 bytes |
| sha256 | `763536af1c56cc29d3e08720461546ac63f9ddab4989c6db89c3b7b7e2aaf42c`, matching the release's `.sha256` file and `SHA256SUMS` |
| Method | `java -jar`, `--configRootLocation=<dir> --server.port=18080` |
| Start | 4.9 seconds |

**What happened.**

| Step | Result |
|---|---|
| Start with `CHARTER_TOKEN`, as the current run guide says | Refused: "charter.worktree-token is required: set CHARTER_WORKTREE_TOKEN" |
| Start with `CHARTER_WORKTREE_TOKEN` | Starts |
| `GET /offering` with six Open Packs packs placed | `500 pack_unreadable`: "the file tactics/analysis/safe-to-fail-experiment.tactic.yaml of foundation cannot be read: unknown key 'considerations'" |
| `GET /offering` with Core's pinned `packs/built-in` (Open Packs `a79c363`) placed | `500 pack_unreadable`: "a graph document of built-in cannot be read" |
| `GET /offering` with the example packs of its own tag | Lists `built-in` and `org-base` |
| Consultation context (Charter ADR-0088) | Not in its contract: 71 path files against 72 on `main` |
| `GET /info` | `contractVersion: 0.2.0-SNAPSHOT`. The source build of `main` answers the same string |

**Readings.**

- The release is 26 days old and no pack content that exists today, in
  Open Packs or in Core, can be read by it.
- The contract version does not move with the contract. First Contact's
  handshake refuses a service on another `major.minor`; both services
  report the same one, so the handshake would have accepted the release
  and failed on the first read. *Inferred from the two `/info` answers and
  the adapter's code.*
- The current documentation describes `main`, not the release.

## 2. Charter with Open Packs

*Demonstrated on the source build.*

**Packs.** Six built-in-level packs (`foundation`, `architecture`,
`planning-analysis`, `refactoring`, `testing`, `writing`) were placed in
`<root>/packs/`, because registration writes org and project packs only
(Charter ADR-0065 D3). Eight org-level packs were registered as archives
with `PUT /packs/{packId}` (`application/gzip`), each answering `202` and
then `succeeded`; four more were added later for the transition probe of
section 8. Registration is off by default: the first attempt
answered `503 pack_source_unavailable` with the setting to change
(`--charter.registration.enabled=true`), which is a good refusal. The
offering listed 14 packs for the runs of sections 2 to 4, 18 at the end,
and no refused closure at any point.

**Establishing.** An activation was created with
`PUT /activations/bdth-all` (`If-None-Match: *`) naming the packs, and
selections were made with
`PUT /activations/bdth-all/selections/{kind}/{id}` (`If-Match` on the
revision).

| State of the activation | Artefacts in force | Agent profiles in force |
|---|---|---|
| Created, nothing selected | 1 of 568 | 1: `generic-agent` (required, locked) |
| `mission_type/software-dev` selected with `{"cascade": ["all"]}` | 213 | 2: `generic-agent`, `retrospective-facilitator` |
| Plus `implementer-ivan`, `reviewer-renata` | 215 | 4 |
| Plus the other profiles Core projects | 236 | 25 |

**What a consultation answers**, for `software-dev` / `implement` under
the last state:

| Read | Items | Size |
|---|---|---|
| `GET …/context?missionType=software-dev&action=implement` | 159 (86 tactics, 37 procedures, 28 directives, 3 paradigms, 3 styleguides, 2 toolguides) | 69 KB |
| The same with `include=body` | 159 | 650 KB |
| The same with `agentProfile=implementer-ivan` | 159, four of them through the profile | 70 KB |
| `GET …/context?agentProfile=implementer-ivan`, no mission | 123 (33 through the profile, 90 project-wide) | 54 KB |

Each answer carries `revision` and `governanceFingerprint`, and each item
says what it applies through (`action`, `project`, `profile`). The
no-mission read is Open Door working as decided.

## 3. Agent profiles

The initial findings recorded that reduced Core creates 74 tool surfaces
where unmodified Core creates 124: the 50 missing are projected agent
profiles, 25 for each of two harnesses. The extension asks what those 50
represent. The four distinctions it asks for:

| | Observed |
|---|---|
| **Intellectual material available through registered packs** | 33 profiles on offer in 14 packs. All 25 that Core projects are among them, spread over 11 packs (`foundation` 4, `writing` 7, `planning-analysis` 3, `javascript` 3, `architecture` 2, and one each in `drupal`, `java`, `pack-authoring`, `python`, `refactoring`, `testing`). Open Packs carries 8 that Core does not project. *Demonstrated* |
| **Established and applicable profiles** | 1 by default. 2 after establishing the mission type with a full cascade. The mission type does not reach `implementer-ivan` or `reviewer-renata`; they are in force only when selected. Once selected, `GET …/actions/implement/profile-selection` answers `implementer-ivan` with fit `primary`, and `review` answers `reviewer-renata`. Before that both answer `generic-agent`, fit `fallback`. *Demonstrated* |
| **Material consumable by actors or harnesses** | None, natively. Charter serves a profile as structured data (`GET …/artifacts/agent_profile/{id}`) and renders nothing. No skill is served either: Open Packs authors none outside its internal pack. A harness gets a profile only if something writes it into the harness's own surface. *Demonstrated* |
| **Differences in representation** | Core's projection of the 25 is 39,416 bytes in all: name, a one-line description, purpose, primary focus, avoidance boundary. Charter's answer for the same 25 is 152,223 bytes of structured data: role, capabilities, collaboration, mode defaults, self-review protocol, and the governance the profile reaches (33 items for `implementer-ivan`). The purpose and primary focus Core projects were found verbatim in Charter's answer for 24 of 25. *Demonstrated* |

**Which of the three is it?**

- **Not lost capability in the material.** Everything Core projected is
  available, and more is available than Core projected.
- **Partly redundant material.** Unmodified Core projects all 25 into
  every harness whatever the project has established, on a fresh project
  whose activation names no profile at all. That is the implicit adoption
  the closeout of 14 December said not to reproduce. Under an established
  charter that selects two profiles, 23 of the 25 files would state
  something the project never adopted. *Inferred.*
- **An unresolved delivery responsibility for the rest.** For a profile
  that *is* established, nothing turns Charter's answer into a native
  agent definition. Core's per-harness renderers exist and are in the
  retained delivery code; their input today is Core's own profile model,
  which went with the governance package. *Demonstrated that the gap
  exists; proposed how to close it, below.*
- **And an unresolved establishment responsibility.** Nothing selects the
  profiles a way of working needs. Open Packs has no preset that adopts
  them with the mission type (open-packs #406 records the same from the
  other side). That is content, in Open Packs, not Core's to compensate.

No infrastructure was built to reproduce the file layout or the count. One
profile was rendered once, by 20 lines outside Core, to see the
representation
([`probes/sample-native-profile.txt`](probes/sample-native-profile.txt)):
1.8 KB, naming the 33 items the profile works under and the activation
they come from, with no bodies. Native Kitty's elaboration asks that "a
native form names the answer it was derived from"; that is cheap to do.

*Proposed.* Core's delivery code renders, for each harness, the profiles
the established charter puts in force, from Charter's answer, with the
reference. With no provider there are none, and with a provider there are
exactly the established ones. The count follows the charter.

## 4. The governed Mission journey

*Demonstrated on the source build.*

**What was added to reduced Core.**

- PR #8257's package `specify_cli.charter_service` unchanged (adapter,
  journey, presentation, lock) and its generator script.
- Its client, regenerated from the contract the running service serves
  (`GET /api/v1/openapi.yaml`), with the lock's digest updated. The
  script and the pinned generator (sha1 matched the lock) worked as
  written.
- One experimental module of about 100 lines
  ([`probes/governance_provider.py`](probes/governance_provider.py)) that
  asks the one question through the consultation context and renders a
  proportionate answer.
- The three guidance hand-offs pointed at it
  ([`probes/provider_answers.py`](probes/provider_answers.py)).

**Four variants of the same journey**
([`probes/lifecycle-results-governed.txt`](probes/lifecycle-results-governed.txt)):

| Situation | Pointer file | Service | Journey | What the performer received |
|---|---|---|---|---|
| No provider established | absent | — | 16 of 19 | One line: no governance provider is established |
| Established, responds | present | up | 16 of 19 | 159 items for `implement`, 154 for `review`: id, enforcement (`required`, `lenient-adherence`), what it applies through, the activation's revision and fingerprint, and where a body is read. 14 KB prompt |
| Established, unavailable, project says `refuse` | present | unreachable | 14 of 19 | `implement` and `review` refuse, naming `CHARTER_NO_ANSWER` and the activation. `create`, `next`, planning, status, acceptance and consolidation unaffected |
| Established, unavailable, project says `report` | present | unreachable | 16 of 19 | The prompt states UNAVAILABLE, the activation it should have asked, and that obligations may apply that it does not show |

The three steps that fail in every variant are the removed surfaces
(`charter context`, `dispatch`, `upgrade --dry-run`), as in the initial
findings.

**What this establishes about D-3.**

- **The three situations are distinguishable by one tracked file.** The
  pointer says the project is governed through Charter. Its absence is
  "no provider established"; its presence with no answer is "unavailable".
- **Unrelated operations are untouched** without any special handling:
  they never ask.
- **How the obligation can be represented without duplicating Charter.**
  When the provider cannot be asked, Core knows nothing about which
  obligations apply, by construction. Two representations were considered.
  A remembered summary of the last answer would tell Core how much was
  binding, and it is a cached answer, which Charter ADR-0011 rules out.
  The one tried is a single statement on the pointer, made when the
  project adopts the provider: what to do when it cannot be asked. It
  duplicates nothing and makes the continuation depend on the project's
  own declared obligation and on the operation. *Demonstrated in both
  values.* Whether one statement per project is fine-grained enough, or
  whether it should vary by operation, is open (D-3a, section 7).

**Three things the run exposed.**

- **A late refusal leaves state behind.** In the `refuse` variant,
  `agent action implement` had already claimed the work package when the
  prompt builder refused. The claim stood. The question has to be asked
  before the transition, as a precondition of the hand-off, not while the
  prompt is assembled. *Demonstrated.*
- **Today's hand-offs swallow failures.** `render_charter_context_text`
  catches every `Exception` and prints it as a soft line. To make a
  refusal stop the command, the experiment had to raise something that is
  not an `Exception`. The real change is at those call sites.
- **#8257's rendering is complete and not deliverable.** Its
  `render_for_agent` produced 127,044 bytes for one `implement` prompt
  (159 items with bodies) and 122,011 for `review`. First Contact saw 76
  KB with fewer packs. The proportionate form tried here names every item
  and gives none of the bodies. It is not silent about anything, and it
  leaves the performer 159 things to look up, which is its own problem
  (section 8).

**On the four departures from #8257 proposed in the initial findings.**

| Departure | After running it |
|---|---|
| 1. "Not configured" is an ordinary state | **Confirmed, and sharpened.** The discriminator is the project's pointer, not the environment. A pointer with no endpoint configured is "unavailable", not "none" |
| 2. Consult through the consultation context | **Confirmed.** One read took mission type, action and profile together, and the no-mission read works. #8257's check that the mission type is in force would have refused a project whose executor runs a mission type its charter does not select |
| 3. Adopt, do not establish | **Qualified.** Core should not own establishment. But *nothing* owns a usable one: a fresh activation has one artefact in force, and the path from there to the charter used here was a create, a mission-type selection and one further selection for each profile. Someone has to offer a prepared arrangement (section 7, D-4) |
| 4. Presentation must become proportionate | **Confirmed as the largest unbuilt piece.** 127 KB complete, 14 KB as a list of names. Neither is yet what a performer should receive |

A fifth point the run added, **as corrected** (section 10a, correction
2): the client is generated from Charter's OpenAPI contract, 237 files and
53,279 lines, of which Core uses about five reads. It generated in six
seconds from the running service's contract and worked first time. It is
build output, not application logic anyone maintains, so its line count
says nothing about implementation complexity and is not comparable with
the handwritten governance code the experiment removed. What it does cost
is real and smaller: two direct dependencies (`python-dateutil`,
`urllib3`), a generator and a pinned contract in the build, and a decision
about whether the output is committed, packaged or generated at build
time, which PR #8257 leaves open.

## 5. What Core retains, reassessed

The [correction](../../context/architect-correction-2026-12-16-bring-down-the-house-d1.md)
says the experiment shows the process-definition machinery can be
disentangled from the incumbent governance implementation, and does not
show that Core is its owner. It names five responsibilities. The retained
set was reassessed against them.

### 5.1 Evidence gathered for the reassessment

*Demonstrated.*

- **Open Packs has already re-authored Mission Types as pack material.**
  At `69df85c`, `foundation/missions/software-dev/` holds
  `software-dev.mission-type.yaml`, per-step `*.prompt.md` and
  `*.guidelines.md`, and templates. The pack also authors
  `lifecycles/work-package.lifecycle.yaml`, described as "the lanes a work
  package moves through, as core's status model names them", and five
  `guards/`. The `built-in` pack is now a composition of other packs and
  presets, with no missions of its own.
- **Core cannot read that material.** With `SPEC_KITTY_PACKS_ROOT` pointed
  at Open Packs `69df85c`, `agent mission create` fails on both trees:
  "Built-in pack root … has no 'missions' directory". Core reads the
  layout of its pin (`a79c363`): `mission.yaml`, `mission-runtime.yaml`,
  `mission_types/`, `mission-steps/`, `built_in_step_contracts/`.
- **Charter reads it and serves it.**
  `GET …/artifacts/mission_type/software-dev` answers the ordered steps
  with `onDemand`, expected output artefacts with `blocking`, path
  conventions, four skeletons and `requiresSubstantiveSpec`. Each step
  answers its prompt, guidelines, substeps, expected input artefacts and
  `role`. A mission type is an ordinary selected kind of the activation;
  none is in force by default.
- **Lifecycles and guards** are authored in Open Packs and were not
  listable as artefact kinds through Charter. Core's source has no reader
  for them: its state machine is its own code. Two representations of the
  same lanes exist, one executed and one described.
- **The retained assets are mostly not in Open Packs.** Of 52 template
  files kept in Core, two share a file name with anything in Open Packs.
  Pack artefacts refer to several of them by name (the bounded-context
  canvas, the AMMERSE analysis, C4 diagrams). Charter serves no skills.
  *File-name and text search; not a content comparison.*

### 5.2 The 26 modules

| Responsibility | Modules | Lines | Reading |
|---|---|---|---|
| **Operational interpretation and execution** (Core's) | `invocation_context.py` (183), `mission_type_key.py` (75), `expected_artifact_manifest.py` (72), `step_projection.py` (137), `missions/models.py` (272), part of `manifest_loader.py` (348) | about 1,100 | What the executor needs to hold: who is acting, the recorded mission type of a Mission, the ordered steps and what each expects. The *shape* is Core's requirement on its input. The *schema* of the authored file is the packs contract's, which Charter publishes |
| **Offering, discovery, distribution** (not Core's) | `pack_paths.py` (246), `resolver.py` (343), `template_catalog.py` (233), `missions/repository.py` (443), `mission_type_repository.py` (659), `mission_step_repository.py` (501), `base.py` (422), `discovery_recursion.py` (48), `yaml_utils.py` (64) | about 2,960 | Finding packs on disk, scanning and indexing them, six tiers of override, three-source layering. This is Charter's offering and its merge, done again in Python. Without Charter it is acquisition of a distribution, which is provisioning |
| **Establishment, selection, applicability** (not Core's) | `mission_type_profiles.py` (1,404 after the patch), `requirement_kinds.py` (37), `shared/scoping.py` (93), `shared/language_catalog.py` (163) | about 1,700 | Which mission types exist *for this project*, layered rosters, the governance slot, language applicability. Charter's activation and environment facts |
| **Knowledge about particular authored material, held in code** | `capabilities.py` (37), `step_contracts.py` (280, self-described "Legacy") | about 320 | A table of what specific built-in mission types can do, and a superseded contract model. Residual coupling: the definition should say it |
| **Imported only because the above import them** | `artifact_kinds.py` (489), `drg/models.py` (496) | about 985 | Go with their importers |
| **Utilities** | `resolution.py` (125), `hasher.py` (68), `encoding_recovery.py` (225) | 418 | Relocate. None is governance or process |

Roughly: of about 7,500 retained lines, **15% is executor input and
operational context, 62% is offering, acquisition, composition and
establishment done by Core, and the rest is baggage and utilities.** The
split is judgement applied to whole files; several files mix two rows.

### 5.3 The 153 assets

| Responsibility | Assets | Count | Reading |
|---|---|---|---|
| **Native delivery of how to operate Core** (Core's) | Skills `spec-kitty-*`, `spk-run-*`, `spk-gate-*`, `spk-admin-*`, `spk-start-*`, `spk-integrate-*`; scaffold templates (`AGENTS.md`, `agent-file-template.md`, `claudeignore-template`, `structure/`) | 29 of 45 skill directories; about 10 template files | Instructions for driving the CLI and files that set a project up. Native Kitty D1: a skill may be a native delivery asset |
| **Independently useful intellectual material** (authored; belongs in a pack) | Skills `adversarial-squad`, `spk-practice-*`, `spk-meta-*`, `spk-mission-*`, `spk-charter-*`; templates under `architecture/`, `diagrams/`, `guides/`, `triage/`, `mission-tracer-files/` | 16 skill directories; about 45 template files | Ways of working and reusable artefacts. Useful to a contributor with no Core. Not in Open Packs today: an incomplete responsibility transfer |
| **Offering schemas** (the packs contract's) | `directive`, `tactic`, `styleguide`, `toolguide`, `paradigm`, `procedure`, `agent-profile`, `skill`, `mission`, `activation-preset` and two more | 12 of 13 schemas | Core's copies of what Charter's packs contract defines. Eliminate |
| **Core's own** | `occurrence-map.schema.yaml` | 1 | Bulk-edit input |

### 5.4 D-1, revised

**Core's responsibility is the operational interpretation, execution and
coordination of work.** It owns the executor and what the executor
requires of a Mission Type it is asked to run: an order of steps, what
each expects and produces, which step iterates over work packages, who
performs it. It owns the work-package lifecycle it executes, lanes,
review bookkeeping, acceptance and consolidation. It owns native delivery
of material to actors and harnesses.

**Core does not own Mission Type definitions.** They are authored
material: Open Packs' to author and publish, Charter's to offer, to
establish for a context and to resolve. Nor does Core own finding,
fetching, layering or selecting them.

**What the removal experiment does and does not show.** It shows that
Core's executor runs with nothing but a readable definition in front of
it, and no governance. It does not show where that definition should come
from, and the reader it used is bound to a format its author has left.

**The consequence the experiment forces.** "Core must remain independently
useful without Charter" and "Mission Types are not Core's" are both
agreed. Together they leave one question that no record answers: *with no
provider established, what does Core execute?* Three answers are
possible. They were put to the Architect as D-1a; the
[closeout](../../context/architect-closeout-2026-12-16-bring-down-the-house.md)
names D-1a as agreed, first recorded here as (a) and since replaced by [the Architect]'s
wording (section 7; section 10a, row 3):

| | With no provider, Core runs… | Cost |
|---|---|---|
| (a) | Pack material present in the installation or project, read directly in the packs contract's format, with no layering and no selection: what is present is what is available | Core keeps a small single-source reader (hundreds of lines, not thousands). Which packs are present is product composition, outside Core |
| (b) | Nothing: coordinating a Mission requires an established Mission Type, so it requires a provider. Core's independent use is its work-package, lane, review and consolidation machinery on work described by hand | Smallest Core. "Independently useful" becomes narrower than today's `init` then `specify` |
| (c) | One minimal workflow that is Core's own operational default, not a Mission Type offering | A second representation of process, however small |

The evidence favours (a): the executor demonstrably needs only a readable
definition, and a single-source read is input parsing, not offering. It
was written as a recommendation and is now recorded as the agreed
direction, with the caveat of section 7 on its wording.

## 6. Target arrangement and sequence, revised

### 6.1 Arrangement

| Responsibility | Holder | With no provider established | With a provider established |
|---|---|---|---|
| Authoring Mission Types and reusable process material | Open Packs | — | — |
| Offering, discovery, distribution | Charter's offering; acquisition by whatever composes the product | Material present locally, per D-1a | Charter |
| Establishment, selection, applicability | Charter | None: what is present is available | The activation |
| Operational interpretation and execution | Core | Core | Core, on the Mission Type the provider puts in force |
| Native delivery | Core | Core's own operating skills and scaffold | The same, plus established guidance, profiles and pack skills, each naming the answer it came from |
| The one question, three situations | Core asks; Charter answers | "No provider established" | Answer, or named unavailability |

Three things change from the initial findings' section 1.2:

1. **Process definition is no longer listed as Core's data.** Core has an
   input port for a Mission Type. Its source is the provider when one is
   established and local pack material otherwise (subject to D-1a).
2. **The executor's adapter is the critical path again.** Unencumbered
   Kitty said so; the initial findings here argued it away by keeping the
   incumbent reader. The reader cannot read what is authored today, so the
   adapter has to be written whichever source feeds it. *Not written, in
   either operation.*
3. **Core's retained delivery assets shrink** to those that explain Core.
   The rest are intellectual material awaiting a pack.

### 6.2 Sequence

Ordinary topic branches against the evolving line. Sizes are rough.

| Step | Content | Depends on | Size |
|---|---|---|---|
| **0. A Charter release that reads current packs** | With a contract version that moves when the contract does | Charter | Charter's work. **Gates steps 4 to 7** |
| **1. Move the utilities; free the test start-up and the wheel build** | Repository root, hashing, encoding recovery, constants. Pin guard, reset fixtures and build hook stop importing the governance package | Nothing | Days. No behaviour change |
| **2. The executor's input port** | State what the executor needs of a Mission Type, as Core's requirement. Write the adapter from the packs contract's mission-type shape to it. Retire `mission.yaml`, `mission-runtime.yaml` and step contracts as inputs | D-1a; Open Packs' current format | The real work. One to two weeks. Replaces about 4,900 lines of repositories and resolution |
| **3. Preflight before hand-off** | The one question asked before the transition, in `next`, `implement`, `review`, `dispatch`. Hand-offs stop swallowing failures | D-3a | Days |
| **4. The provider** | #8257's adapter behind step 3. Pointer file; adopt command; thin `charter context` | Step 0; D-5 | A week, with step 5 |
| **5. Proportionate presentation** | What a performer receives for one attempt, between 14 KB of names and 127 KB of everything | Step 4; a trial with a real performer | Unknown. Needs an experiment with an agent, not a design |
| **6. Native delivery of established material** | Profiles and pack skills rendered per harness from the provider's answer | Step 4 | Days; the renderers exist |
| **7. Take Core's own repository across** | Establish, adopt, run a Mission, compare what the performer receives with today's 40 KB | Steps 2 to 6; project-pack registration (section 8) | The qualification step. Gates 8 |
| **8. Demolition** | The governance package, its ring, their tests and gates | Step 7 | Mostly deletion |
| **In Open Packs, alongside** | A preset or arrangement that establishes a usable way of working including its profiles; the intellectual skills and templates as pack material | — | Open Packs' work |

Steps 1 to 3 do not integrate a service and need no Charter release. Step
2 is the one that changed most from the initial sequence: it was "move
the slice", and it is now "replace the slice's reader".

## 7. Decisions

**Agreed direction**, by three source records of 16 December: the
[extension](../../context/architect-direction-2026-12-16-bring-down-the-house-extension.md)
(relayed), the
[correction](../../context/architect-correction-2026-12-16-bring-down-the-house-d1.md)
and the
[closeout](../../context/architect-closeout-2026-12-16-bring-down-the-house.md)
(both typed to the session). The closeout names the four below as "the
agreed D-1, D-1a, D-3 and D-10 direction". No record has been marked
Accepted on their strength: that act is the Architect's, and no source
instructs it.

| | Direction | Wording from |
|---|---|---|
| D-1 | Core owns operational interpretation, execution and coordination. Mission Types are not intrinsically Core's. Five responsibilities are distinguished and allocated on their merits | The correction, verbatim |
| D-1a | ~~With no provider established, Core executes pack material present locally, read directly in the packs contract's format, with no layering and no selection: what is present is what is available. Which packs are present is product composition, outside Core~~ *Since given:* "An ungoverned project can explicitly supply executable Mission Type definitions. A definition that is present and valid is available. Duplicate identifiers must produce an intelligible refusal rather than implicit precedence. No organisational layering, project-over-installation overrides, or embedded offering-resolution machinery. A governed project obtains its applicable definition through Charter. It must not silently fall back to local definitions." | [The Architect]'s wording, as relayed in the [SG-6 record](../../context/architect-direction-2026-12-16-saving-grace-sg6.md), section 3. It replaces this page's own wording (section 10a, row 3) |
| D-3 | Three situations stay distinguishable. Unavailability is never read as absence. Unrelated operations are not blocked. No shadow resolver, no fallback engine, no compulsory provider | The extension, verbatim |
| D-10 | One evolving line, topic branches, capability replacement, no long-lived successor branch | The extension, verbatim |

**Outstanding, and not settled by the above:**

- **Release.** Whether Charter integration is part of stable 4.0.0. The
  extension calls it a prospective direction whose "final release decision
  remains with [the Architect]".
- **Implementation.** None is authorised by any of the three records.
  Operation Saving Grace takes the findings forward.

**Open, for the Architect:**

| | Decision | Evidence | Recommendation |
|---|---|---|---|
| **D-1b** | Is the work-package lifecycle Core's code, or authored material Core executes? | Open Packs authors a lifecycle and guards "as core's status model names them"; Core does not read them | ~~Core's code, for now. The authored copy is a description; say so, or remove it. Not on the critical path~~ **Direction since given** ([rulings of 17 December 2026](../../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md), as relayed and confirmed): the lifecycle is executable authored material that operational coordination interprets. The recommendation is kept as written and is superseded on this point |
| **D-3a** | Is "what to do when the provider cannot be asked" one statement per project, or per operation? | One statement worked in both values | Per project, defaulting to refuse on hand-offs. Revisit if a project needs both |
| **D-2** | Where the pack material a distribution carries comes from | ~~Superseded in part by D-1a;~~ the wheel build hook still imports the governance package | ~~Product composition decides; Core's wheel should need no hook~~ **Direction since given** (SG-6 record, section 4, the dispatcher's summary): the intended 4.0.0 arrangement is that Core no longer bundles the incumbent governance pack. Recorded in ADR-0007 as an implementation decision |
| **D-4** | Who offers a prepared arrangement | A fresh activation has 1 of 568 artefacts in force; a full cascade leaves 23 of 25 profiles out | Open Packs, as a preset. Core adopts; it does not establish |
| **D-5** | How the client reaches Core's distribution | The generated client works unchanged against current Charter and needs two new dependencies and a generator in the build. PR #8257 does not commit or package its output, so CI cannot import it. Its size is not a cost (section 10a, correction 2) | A maintainer's choice between packaging the generated client and a small typed reader checked against the pinned contract. The first recommendation here leaned on line count and is withdrawn; decide on build, packaging and dependency grounds. Keep #8257's handshake, refusal codes and write rule either way |
| **D-6** | Establishment by interview and synthesis | Unchanged from the initial findings | Not in Core |
| **D-7** | Old migrations | Unchanged | A version floor |
| **D-8** | Pack instructions naming `spec-kitty charter …` | The served `implement` step still begins with `spec-kitty charter context --action implement --json` | Keep the one thin command |
| **D-9** | Profiles with no provider | Section 3 | None. With a provider, exactly the established ones |
| **D-11** | Charter's contract version | Section 1 | Charter's decision; raised here because Core's handshake depends on it |

## 8. Transition, installation and release

**Existing governed projects.** *Demonstrated on Core's own state, to the
point of a consultation; no Mission run under it.*

- Core's `activation.yaml` holds 259 entries in eight lists.
- Translated mechanically into selections on a Charter activation over 18
  packs: 217 applied as written. All 37 directives were refused
  (`artifact_not_found`), because the ledger names them by file stem
  (`001-architectural-integrity-standard`) and Charter by declared id
  (`DIRECTIVE_001`). With that mapping 32 more applied. Ten did not: five
  directives whose stems carry no number, four paradigms and one
  procedure that current Open Packs does not hold under those ids.
- **249 of 259 (96%) carried across**, in 518 requests and about a
  minute, because each selection is conditional on the revision before it.
- The resulting consultation for `implement` lists 144 items and names 37
  requirements of those items that the activation does not adopt.
- **Core's project-local pack does not register.**
  `.kittify/charter-packs` was refused with 13 faults: no `pack_version`,
  and `unknown key 'procedures'` in its synthesized directives. The
  project's own governance, the part no pack carries, has no route into
  Charter today.

So a governed project's *selections* move almost mechanically, and its
*own material* does not move at all. A transition tool is small for the
first and blocked for the second.

**Installation and distribution.** *Inferred.*

- A governed Core needs a running Charter service and Java 25, or a
  native binary; the release ships both forms. Who starts it is the
  deployer's (Charter ADR-0086). Core has a service launcher and a pin
  mechanism for the Events services, and no Charter pin.
- Built-in-level packs are placed by hand in the service's directory.
  That is a provisioning step nobody owns yet.
- An ungoverned Core needs none of this, and after step 2 its wheel needs
  no build hook.

**Verification of reduced Core.** *Demonstrated on four directories.*

| `tests/status`, `tests/lanes`, `tests/next`, `tests/missions` | Unmodified | Reduced |
|---|---|---|
| Passed | 4,842 | 4,552 |
| Failed or errored | 0 | 290 |
| Skipped | 9 | 9 |

The 290, attributed against the baseline:

| Cause | Tests | Reading |
|---|---|---|
| Construct `CharterPreflightResult` | 180 | Tests of the bundle-staleness gate, or fixtures that build its result. Retire with the gate |
| A subprocess of the test environment failed | 27 | ~~The test venv installs Core through the wheel hook, which imports the governance package.~~ *Corrected, section 10a row 4:* a child `spec-kitty` process started by the test cannot start, because the CLI imports governance at module level and the child does not carry the instrument. Harness and start-up coupling, not a lost guarantee |
| Package-default path lookups on `ActiveCharterService` | 30 | Locating shipped mission assets through the governance service. Replaced by step 2 |
| `compute_bundle_content_hash`, `clean_tree_digest`, pack pin | 27 | Bundle and pack identity. Retire |
| Assert the incumbent's prompt text ("Charter Context (Bootstrap):", "Template set: software-dev-default", an SPDD marker) | 3 | Assert incidental wording. Rewrite against the guarantee or retire |
| Other removed symbols and unexplained | 23 | To examine. *Since examined by a reproduction, section 10a row 4: all attributed, most to an artefact of the instrument* |

93.8% pass with no test changed, and the largest single cause is a gate
whose subject no longer exists. No failure was found that points at a
lost coordination guarantee. *Four directories of a suite of 4,781 files;
not a qualification.*

**Release qualification, for the 4.0.0 question.** What would have to be
true, none of which is true today:

1. A Charter release exists that reads the packs it is released with, and
   its contract version identifies its contract.
2. The governed and ungoverned journeys of this operation are tests in
   Core's suite, running against that release.
3. Core's own repository has been taken across and a Mission run under
   it, with the performer's guidance compared against today's.

## 9. Counterexamples and limits, added by the extension

- **Reduced Core still read mission definitions from its pinned pack.**
  The governed journey proves the guidance path, not the executor's
  independence from the incumbent format.
- **159 named items is not guidance.** It is complete, and a performer
  cannot hold it. Unencumbered Kitty's agent needed a helper to cut
  Charter's answer down. Proportionate delivery is asserted as a
  principle and has not been shown to work by anyone.
- **The full cascade is the only establishment tried.** Whether a smaller,
  deliberate arrangement yields a workable context is unknown. It is the
  cheaper fix for the item above and it is content work.
- **37 unadopted requirements** in the translation of Core's own ledger
  mean the activation is not coherent by Charter's own account. The
  incumbent never reported that.
- **~~The generated client contradicts the motive.~~** *Withdrawn; see
  section 10a, correction 2.* As first written this compared 78,000 lines
  of handwritten governance code with 53,000 lines of generated client.
  Generated output is not maintained logic and the comparison does not
  hold. The limit that stands is narrower: the client's packaging is
  unsolved in PR #8257, and it adds two dependencies.
- **Deletion volume proves nothing here.** The measurement that matters is
  the journey, and on the governed side it rests on a build nobody
  released.

## 10. Recommendation

**Proceed with the capability replacement on the evolving line, as the
direction for 4.0.0. Do not yet commit the release to it.**

For proceeding:

- Governed and ungoverned work both run on a Core without its governance
  machinery. The three situations of D-3 are real and cheap to keep
  apart.
- The incumbent delivers nothing on a fresh project and a budget-capped
  40 KB on Core's own, and fails soft where it should fail loud. There is
  little behaviour worth preserving and one guarantee worth adding.
- First Contact's adapter works against current Charter unchanged.
- An existing project's selections carry across at 96% with a mechanical
  translation.
- Steps 1 to 3 are worth doing whatever is decided about Charter.

Against committing now:

- **No Charter release can serve current packs.** A stable Core release
  cannot depend on a build of `main`.
- **The executor has not been fed from what Open Packs authors today.**
  That adapter is the critical path and nobody has written it.
- **Nobody has shown a performer working well under proportionately
  delivered guidance through Core.**
- A governed project's own material cannot enter Charter.

The three conditions that would turn "direction" into "commit": a Charter
release as in section 8; the executor's adapter written and the lifecycle
journey passing on Open Packs' current Mission Types; and Core's own
repository taken across with a Mission run under it. The first is
Charter's and can start today. The second is Core's and follows from D-1a. The
third needs the first two.

## 10a. Correction history

The research was corrected twice by the Architect. Both corrections are
kept visible; the text they replaced is still in the record.

| | What was claimed | By whom | The correction | Where the original stays |
|---|---|---|---|---|
| 1 | "Process definition, Core's": mission types and steps are Core's own data, to be moved out of the governance package and kept (initial findings, D-1, sections 1.2 and 2.2) | The research session, from the removal experiment | [Correction of 16 December](../../context/architect-correction-2026-12-16-bring-down-the-house-d1.md): the experiment shows the machinery separates from governance, not that Core should own it. Reassessed in section 5 of this page | [Initial findings](./findings.md), unchanged and marked as replaced |
| 2 | The generated Charter client's 53,279 lines weigh against the replacement, being "two thirds the size of the governance code the experiment removed", and justify preferring a small handwritten reader | The research session, in sections 4, 7 (D-5) and 9 of this page | [Closeout of 16 December](../../context/architect-closeout-2026-12-16-bring-down-the-house.md), point 4: the client is generated from OpenAPI and is not actively maintained application logic; its source volume is not equivalent to handwritten implementation complexity | This row, and the struck bullet in section 9. The three passages now state the corrected reading |
| 3 | D-1a as "(a)": with no provider, Core executes pack material present in the installation or project, read directly, with no layering and no selection (sections 5.4 and 7, and ADR-0007 as first revised) | The research session, as a recommendation; recorded as agreed when the closeout named D-1a without restating it | Replaced by [the Architect]'s wording, relayed in the [SG-6 record](../../context/architect-direction-2026-12-16-saving-grace-sg6.md): supply is explicit, duplicates are refused, a governed project never falls back to local definitions. Not an error of fact, but the session's wording was silent on duplicates and fallback and its "installation or project" invited a precedence rule | Section 5.4, unchanged, and section 7's D-1a row, struck through |
| 4 | Test attribution on the reduced tree (section 8): 27 failures put down to the wheel build hook, and 23 left as "other removed symbols and unexplained" | The research session | **Correction of 16 December 2026 from SG-2 of Operation Saving Grace**, which reproduced section 8 on Core `150c5dc3` with the instrument from `probes/`, relayed by the dispatching session. See the note below this table | Section 8's table, with the two cells marked |

**Correction 4, as SG-2 reports it** (its reproduction, not re-run by the
research session except where said):

- **An artefact of the instrument.** The recorder treats a module as
  present only if `X.py` or `X/__init__.py` exists. `charter/offering/schemas/`
  and `templates/` are data directories, and where one has no
  `__init__.py` the recorder replaced it with an empty stand-in package,
  so `importlib.resources.files("charter.offering.schemas")` returned an
  orphan path and every schema load failed: about 51 tests in SG-2's
  reproduction. With the recorder also accepting directories, SG-2 counts
  308 failures against this record's 290, all attributed.
- **SG-2's attribution of the 308:** 180 construct `CharterPreflightResult`;
  48 are package-default path lookups through `ActiveCharterService`; 29
  are a CLI child process that cannot start; 27 are bundle hash and pack
  pin; 3 assert prompt text and 12 more are prompt-builder hand-off tests;
  4 are a gap in the retained slice around `MissionTypeProfileRepository`;
  1 `resolve_org_dirs`; 1 an artefact of `git add`; 1 a vacuous status
  self-check; 1 a concurrency test whose precondition fails, which is
  untested and not lost; and 2 where a corrupt `.kittify/config.yaml` no
  longer blocks `next`.
- **The 29 child-process failures are not the wheel hook.** The CLI
  imports governance at module level on start-up, so a child process the
  test starts fails before it runs. *Checked by the research session
  against its own run:* its failures of this kind are
  `python -m specify_cli consolidate --help` exiting 1 in a child that
  does not carry the instrument. SG-2 is right and this record's cause was
  wrong.
- **Two deviations SG-2 notes in reproducing.** It rebuilt
  `no_provider_answers.py` from a summary, and it had to give the slice's
  package `__init__` files a module `__getattr__` that defers to the
  instrument's lookup, a step this record's reproduction notes did not
  state. The research session's tree had those files; the omission was in
  the notes, and is now added to them.
- **What does not change.** SG-2's conclusion matches this record's: no
  failure points at a lost coordination guarantee. The two tests where a
  corrupt configuration no longer blocks `next` are the nearest thing to
  one and are worth a look by whoever takes the executor's input boundary.

The observation of section 8 (4,552 passed, 290 failed or errored, on four
directories at `8d34df67`) stands as observed. What is corrected is the
cause given for 27 of the failures and the 23 left unexplained.

What the first two errors have in common: a measurement that was true (the slice
closes cleanly; the client is 53,279 lines) was read as answering a
question it does not answer (who should own it; what it costs to
maintain).

## 11. Reproducing

```bash
# Charter release (cannot read current packs)
curl -fsSLO https://github.com/open-kitty/spec-kitty-charter/releases/download/service-v0.1.0-rc.3/spec-kitty-charter-service-0.1.0-rc.3.jar
CHARTER_WORKTREE_TOKEN="$(cat token)" java -jar spec-kitty-charter-service-0.1.0-rc.3.jar \
  --configRootLocation="$PWD/root" --server.port=18080

# Charter source build, at 7c0ff2f
./gradlew :deployable:bootJar
CHARTER_TOKEN="$(cat token)" java -jar service/deployable/build/libs/deployable-0.1.0-SNAPSHOT.jar \
  --configRootLocation="$PWD/root" --server.port=18080 --charter.registration.enabled=true

# Packs, Open Packs at 69df85c: built-in level placed, org level registered
cp -R open-packs/packs/{foundation,architecture,planning-analysis,refactoring,testing,writing} root/packs/
tar -czf python.tgz -C open-packs/packs/python . && curl -X PUT -H "$auth" -H "Content-Type: application/gzip" \
  --data-binary @python.tgz "$api/packs/python"

# Establish
curl -X PUT -H "$auth" -H 'If-None-Match: *' -H 'Content-Type: application/json' \
  -d '{"schemaVersion":2,"packs":[{"packId":"foundation"}, ...]}' "$api/activations/bdth-all"
curl -X PUT -H "$auth" -H "If-Match: \"$rev\"" -H 'Content-Type: application/json' \
  -d '{"cascade":["all"]}' "$api/activations/bdth-all/selections/mission_type/software-dev"

# Core: #8257's client from the running service's contract (lock digest updated to match)
curl -H "$auth" "$api/openapi.yaml" -o charter-openapi.yaml
python scripts/charter_service/generate_client.py --contract charter-openapi.yaml --generator openapi-generator-cli-7.26.0.jar

# Governed journey
SPEC_KITTY_CHARTER_URL=http://127.0.0.1:18080 SPEC_KITTY_CHARTER_TOKEN_FILE=token \
BDTH_POINTER='{"activation_id": "bdth-all", "on_unavailable": "refuse"}' \
BDTH_NEUTRAL=probes/provider_answers.py python probes/lifecycle_journey.py <copy>/src 1 <workdir>
```
