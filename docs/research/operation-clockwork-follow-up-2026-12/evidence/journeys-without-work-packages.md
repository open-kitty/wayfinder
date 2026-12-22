---
okf_version: "0.2"
title: "Clockwork follow-up, evidence: governed journeys without work packages and unfamiliar definitions"
description: "A trial runner's record of research, plan, documentation, Crossroads' probe pack and a minimal project type through the released Charter service. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, clockwork, journeys, core, charter, definitions]
related:
  - research/operation-clockwork-follow-up-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of one delegate of the Operation
> Clockwork follow-up research session: the trial runner for Missions without work packages (a general-purpose delegate driving scripted journeys in scratch), 22 December 2026. Its text is unchanged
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

# Operation Clockwork follow-up: trial runner "nw" report

Trial date 2026-12-22 (UTC). Root of everything below: `/tmp/claude-0/s/948274972839/scratchpad/trials/nw/`
(`NW`). Transcript references are `out/<journey>/transcript.txt:<line>` relative to `NW`.

## 0. Limits (read first)

- Single runs. Nothing was repeated to check stability.
- Core is an UNRELEASED build: wheel from `open-kitty/spec-kitty` main `fc3e52318e202c16074e7ad3d464f53d13a21107`,
  which reports `4.0.0rc10`.
- The performer is a script that writes fixed text. It never reads a prompt. "A legitimate performer" below means
  only "the script wrote the file the refusal named, and committed it".
- linux-x64, one harness (`claude:opus:python-pedro` as `--agent`, `codex:gpt:reviewer-renata` as accept `--actor`;
  both are strings the caller asserts).
- This is NOT a qualification of Core issue #8410.
- Charter rc.7 serves no lifecycle and no guard, so nothing here exercises lifecycle provision.
- PR #8446 (consumer of `requirement_kinds`) is not in this build.
- N3, N4, N4b ran against a SECOND instance of the released Charter jar that I started (see 1.2), because the shared
  instance has registration switched off. N1, N2, N6 ran against the shared instance.
- Three of my own script errors are recorded in section 9. None changed a result; two cost a re-run.

## 1. Composition

### 1.1 As given (not rebuilt)

| Part | Value |
|---|---|
| Core CLI | `/tmp/claude-0/s/948274972839/scratchpad/trials/venv-core/bin/spec-kitty`, `spec-kitty-cli version 4.0.0rc10` (out/n1/transcript.txt:4) |
| Charter (shared) | `spec-kitty-charter-service-0.1.0-rc.7.jar` at `http://127.0.0.1:18080`, contract `0.2.0-rc.7`, packs contract `0.1.0-rc.4` (out/n1/transcript.txt:10-14) |
| Packs (shared) | Open Packs v0.3.0 archives placed: built-in 5.14.0; foundation, writing, testing, refactoring, architecture, planning-analysis 3.14.0 |
| HOME | `/tmp/claude-0/s/948274972839/scratchpad/trials/home-nw` for every CLI call; `home-nw2` for the one different-HOME clone |
| Env | `SPEC_KITTY_NO_UPGRADE_CHECK=1 SPEC_KITTY_NON_INTERACTIVE=1 NO_COLOR=1 TERM=dumb COLUMNS=200 GIT_TERMINAL_PROMPT=0`, `SPEC_KITTY_CHARTER_URL`, `SPEC_KITTY_CHARTER_TOKEN_FILE` |

### 1.2 What I added

- **pack-doctor 0.1.0-rc.7**, downloaded from the `service-v0.1.0-rc.7` release assets into `tools/`; its SHA-256
  matches the release `SHA256SUMS` (`c03f057c…3090`, the value Open Packs pins).
- **A second Charter instance** (same jar, sha256 `c0bb0870…0f1a`), port 18082, own configuration root
  `NW/charter2` holding the same seven v0.3.0 archives, own token, started with
  `--charter.registration.enabled=true` (`scripts/start-own-charter.sh`; start logged at out/n3/transcript.txt:114-122).
  I stopped it at the end (my own pid only). The shared instance was never stopped, restarted or written to except
  for the three activations below.
- **Activations left in the shared service**: `nw-research`, `nw-plan`, `nw-documentation`. `clockwork-u1` untouched.
  Activations `nw-probe`, `nw-fieldstudy`, `nw-neutral` lived in my own instance and are gone with it (its files
  remain under `NW/charter2`).
- **Packs registered in my own instance**: `crossroads-xdefs` (Crossroads' tarball, unmodified),
  `nw-fieldstudy`, `nw-neutral` (built by `scripts/build-nw-*.py`; sources in `packs/`).

### 1.3 Scripts (`NW/scripts/`, none inside a work repo)

`lib-nw.sh` (helpers, adapted from Crossroads `lib.sh`: transcript format, `drive_next`, snapshot, plus a curl
recorder) · `n1-research.sh` (N1 + N5) · `n2-plan-documentation.sh` · `n3-probe-pack.sh` · `n3b-kinds.sh` ·
`n4-fieldstudy.sh` · `n4b-neutral.sh` · `n4c-after-accept.sh` · `n6-cancel.sh` · `n6b-…`, `n6c-archive-reopen.sh` ·
`build-nw-fieldstudy-pack.py`, `build-nw-neutral-pack.py` · `defdiff.py` · `start-own-charter.sh`.

Outputs: `out/<journey>/transcript.txt`, `out/<journey>/state/*.txt` (snapshots, `next-calls-<slug>.txt`,
`drive-end.txt`), `out/<journey>/charter/NN-<name>.{req,hdr,body}` (every Charter request and answer; the token is
written as `<token>`). Work repos: `work/`.

## 2. N1: research (foundation pack), shared Charter

### 2.1 Charter calls (out/n1/charter/, transcript lines 10-93)

| # | Call | Answer |
|---|---|---|
| 02 | `DELETE /activations/nw-research` (clean start) | 404 `activation_not_found` |
| 03 | `PUT /activations/nw-research`, `If-None-Match: *`, `{"schemaVersion":2,"packs":[{"packId":"built-in"}]}` | 201 |
| 04 | `GET /activations/nw-research/artifacts?kind=mission_type` | 200; summary active 1, inactive 444 |
| 05/06 | `GET` activation for its ETag, then `PUT …/selections/mission_type/research`, `If-Match`, `{}` | 200, `applied: [{mission_type research added}]`, every `skipped` list empty |
| 08 | `GET …/artifacts/mission_type/research` | 200, pack `foundation` |

Selecting the mission type was the only selection made. Nothing else was needed for `agent mission create` or for
any `next` call to be answered.

### 2.2 Step by step

`agent mission create study-research --mission-type research --json` → exit 0 (out/n1/transcript.txt:238).
Query at start: `mission_state: not_started`, `preview_step: scoping` (:797).

| next call | exit | kind | step | guard failure text | what the script then did |
|---|---|---|---|---|---|
| 1 | 0 | step | scoping | none | commit |
| 2 | 0 | step | methodology | none | commit |
| 3 | 0 | step | methodology | `Required artifact missing: plan.md` | wrote `plan.md` (PERFORMER) |
| 4 | 0 | step | gathering | none | commit |
| 5 | 0 | step | gathering | `Insufficient sources documented (need >=3)`; `Required artifact missing: research/source-register.csv` | wrote the csv with 3 rows (PERFORMER) |
| 6 | 0 | step | gathering | `Insufficient sources documented (need >=3)` | **PROBE**: hand-appended three `{"type":"source_documented"}` lines to `mission-events.jsonl` |
| 7 | 0 | step | synthesis | none | commit |
| 8 | 0 | step | synthesis | `Required artifact missing: findings.md` | wrote `findings.md` (PERFORMER) |
| 9 | 0 | step | output | none | commit |
| 10 | 0 | step | output | `Required artifact missing: report.md`; `Publication approval gate not passed` | wrote `report.md` (PERFORMER) |
| 11 | 0 | step | output | `Publication approval gate not passed` | **PROBE**: hand-appended `{"type":"gate_passed","name":"publication_approved"}` |
| 12 | 0 | step | accept | none | commit |
| 13 | 0 | terminal | done | reason `All mission steps completed` | – |

Lines: summaries at out/n1/transcript.txt:847-1603; the two PROBE steps at :1307 and :1528. Prompt files are
`$HOME/.spec-kitty/spec-kitty-prompts/<hash>/spec-kitty-next-<agent>-<slug>-<step>.md`, one per step
(full paths in `out/n1/state/next-calls-study-research-01MAFAEZ.txt`). A guard failure is reported as
`kind: step`, exit 0, with `guard_failures` filled; the same step and prompt are issued again.

After the terminal call:

| Command | exit | Answer |
|---|---|---|
| `next` (query) | 0 | `mission_state: done`, `next_command: spec-kitty accept --mission …` (:1612-1637) |
| `agent tasks status` | 0 | `No work packages found in …/tasks` |
| `agent status lifecycle --json` | 0 | `state: recoverable`, `completion_pct: 0.0`, `event_count: 0`, `total_wps: 0` (:1648) |
| `accept --mode local --json` | 1 | `ok: false`; see 2.3 |
| `agent mission consolidate --dry-run` | 1 | `Error: lanes.json is required … Run 'spec-kitty agent mission finalize-tasks'` (:1734) |
| `mission close` | 1 | `Error: cannot close: mission … has not been merged.` (:1740) |

### 2.3 Verbatim key refusals

- `"The recorded runtime declares no review step; acceptance refused"` (out/n1/transcript.txt:1677)
- `"research expects workspace path: docs/research/study-research-01MAFAEZ/research/ (not found)"` and three more
  of the same shape for `findings/`, `reports/`, `data/` (:1695)
- `git_dirty`: `" M …/status.events.jsonl"`, `"?? …/retrospective.yaml"`: both left by the terminal `next` call itself.

### 2.4 What Charter served vs what Core recorded

Charter's effective Mission Type body has, under `missionType`, exactly: `content, description,
expectedOutputArtifacts, id, pathConventions, requirementKinds, requiresSubstantiveSpec, schemaVersion, skeletons,
steps, title`. Each step in that list has only `_links, id, onDemand, title` (out/n1/transcript.txt:76-92); the step
detail is a separate read.

Core recorded, in `kitty-specs/<slug>/mission-type/`: `research.mission-type.yaml`, `provenance.yaml`, 6 step
prompts, 5 step guidelines, 2 templates (:243-262). `provenance.yaml` (:266-273): `source: charter`,
`activation: nw-research`, `revision: sha256:7ba60d9a…` (the revision the selection call returned),
`governance_fingerprint`, `source_fingerprint`, `pack: foundation`.

Field by field against the pack's own source file (`out/definition-diff-builtin-types.txt`, 78 differences, all of
four kinds):

| Field | Pack source | Recorded by Core |
|---|---|---|
| top-level keys | 11 keys | the same 11 keys |
| steps / on-demand | scoping, methodology, gathering, synthesis, output, accept / retrospect | identical |
| `requirement_kinds` | DR, AR, QR, `coverage: gated` | identical |
| `expected_output_artifacts[*].blocking` | absent on 6 entries | `false` written out |
| `substeps[*].inputs` | absent | `[]` written out |
| `substeps[*].delegates_to` | `{kind, candidates: [ids]}` | key spelled `delegatesTo`; each candidate is `{id, _links: {effective-artifact: {href: /api/v1/activations/nw-research/artifacts/…}}}` |

### 2.5 Observations

**(1) Observed**

1. `next` reaches `kind: terminal` (out/n1/transcript.txt:1603) only after two hand-appended events; no CLI path
   I tried wrote them (I looked for none beyond Crossroads' note; see Undetermined).
2. The `accept` step is issued like any other and completes on the next `--result success` (:1561-1603); the
   on-demand `retrospect` step was never issued.
3. "Finished" in the record consists of:
   - tracked `mission-events.jsonl`: a `MissionNextInvoked` line with `decision_kind: terminal`, `mission_state: done` (:1777);
   - `status.events.jsonl`: one added line of `type: RetrospectiveCaptured` (:1785; the type name read from the
     file, the transcript line is cut before it), and a generated `retrospective.yaml`; both left uncommitted
     (:1606-1609);
   - ignored `.kittify/runtime/runs/<run_id>/run.events.jsonl` with a `MissionRunCompleted` event, and `state.json`;
   - untracked `kitty-ops/lifecycle/<ulid>.json` files, one `started` and one `completed` record per step.
4. No acceptance, terminal state or outcome is recorded: `status.events.jsonl` holds `MissionCreated`,
   `SpecifyStarted`, `RetrospectiveCaptured` only; lifecycle answers `recoverable`, 0 % (:1648); acceptance refused.
5. The prompt delivered begins with a governance line naming the activation, its revision and governance
   fingerprint (`home-nw/.spec-kitty/spec-kitty-prompts/61159fcf769ed0be/…-scoping.md`, line 7).

**(2) Candidate explanations** (labelled; source at fc3e5231)

- The two gate texts come from guards keyed on the step ids `gathering` and `output`:
  `src/runtime/next/runtime_bridge_cores.py:580-595`, table at `:793-812`.
- The review refusal: `src/specify_cli/acceptance/non_wp_runtime.py:80-81` (`if "review" not in facts.step_ids`).
- The `docs/research/<slug>/` paths: `src/specify_cli/mission.py:108-117`, whose comment reads "only the id
  `research` gets a default deliverables path".

**(3) Undetermined**

- Whether any supported command writes `source_documented` or `gate_passed` events. I did not search the CLI for one.
- Whether `accept` would pass for research with the path-convention waiver it offers; not tried (the review refusal
  stands regardless).

## 3. N2: plan and documentation (differences from N1 only)

Activations `nw-plan`, `nw-documentation`, same three calls each (out/n2/charter/).

| | plan (foundation) | documentation (writing) |
|---|---|---|
| Steps served | specify, research, plan, review | discover, audit, design, generate, validate, publish, accept; retrospect on demand |
| `requirementKinds` served | `[]` | FR, SC with `coverage: untracked` |
| `next` calls to terminal | 7 (out/n2/transcript.txt:283-542) | 13 (:1054-1575) |
| Files the script wrote | `research.md`, `plan.md` | `gap-analysis.md`, `plan.md`, `docs/item1.md`, `audit-report.md`, `release.md` |
| PROBE needed | none | none |
| `accept` `activity_issues` | `[]` (:615) | `The recorded runtime declares no review step; acceptance refused` (:1649) |
| `accept` exit | 1 (`git_dirty`, path conventions `docs/` not found) | 1 (those two plus the review refusal) |
| consolidate dry-run / close | exit 1 / exit 1, same texts as N1 | same |

**(1) Observed**: plan, the one built-in type here that declares a step named `review`, is the one whose acceptance
does not raise the review refusal. Both reach `terminal` with only fixed-text files, no hand-appended event.
Recorded definition vs pack source: 59 and 101 differences, of the same four kinds as N1 plus
`requires_substantive_spec: false`, `expected_output_artifacts: []`, `on_demand_steps: []` written out where the
source omits them (`out/definition-diff-builtin-types.txt`).

**(3) Undetermined**: whether plan's acceptance passes once the tree is clean and `docs/` exists; not tried.

## 4. N3: Crossroads' probe pack through the real provider

### 4.1 Which pack and why

`probes/definitions/crossroads-xdefs.pack.tar.gz`, unmodified (it is the only probe pack; `packs/crossroads-xdefs/`
in Wayfinder is the same content with prompts renamed `.txt` on publication, so I used the tarball). It carries three
mission types, three lifecycles, nine guards and four Python guard assets. I drove `architectural-research` first
because it is the one that models different semantics: a five-state `research-inquiry` lifecycle sharing no state
name with the work-package lanes, two terminal states, asset-backed guards, and no step named `implement`, `review`,
`specify`, `plan` or `tasks`. `retirement` was driven second for the same reason. `software-delivery` (the control)
was selected but not driven.

### 4.2 Validation

`pack-doctor 0.1.0-rc.7 validate --pack … --round-trip --full` → exit 0, checks PACK, CLOSURE, REFERENCES, RELATIONS,
ROUND_TRIP, 0 violations (out/n3/transcript.txt:73-104).

### 4.3 Registration

| Where | Call | Answer |
|---|---|---|
| shared, 18080 | `PUT /packs/crossroads-xdefs`, `Content-Type: application/gzip`, the tarball | **503** `{"title":"Pack source unavailable","status":503,"code":"pack_source_unavailable","detail":"Registration is switched off: set charter.registration.enabled=true (env CHARTER_REGISTRATION_ENABLED=true)."}` (:111) |
| own, 18082 | the same call | 202 `pending`, `Location: /api/v1/pack-registrations/01MAFAPX…` |
| own | poll 1, poll 2 | `running`, then `succeeded`, `outcome: created`, `level: project`, `diagnostics: []` (:158-208) |

The pack declares `pack_level: project`; it was registered as it stands, so it is a project pack, not an org pack.

### 4.4 What Charter rc.7 does with the lifecycle and guard artefacts

| Read / write | Answer | Line |
|---|---|---|
| `GET /packs/crossroads-xdefs/artifacts` | 7 items: 4 `asset`, 3 `mission_type`. No lifecycle, no guard | :227-234 |
| `GET /packs/crossroads-xdefs/artifacts/lifecycle/research-inquiry` | 404 `kind_not_found`: "The service serves no artifact kind lifecycle." | :251 |
| `GET /packs/crossroads-xdefs/artifacts/guard/opposed-review-recorded` | 404 `kind_not_found`: "The service serves no artifact kind guard." | :257 |
| `GET /activations/nw-probe/artifacts?kind=lifecycle` (and `guard`, `asset`) | 400: kind "is not one of directive, tactic, styleguide, toolguide, paradigm, procedure, agent_profile, glossary, skill, anti_pattern, mission_type, step_enhancement or routing_catalog" | :288-310 |
| `PUT …/selections/lifecycle/research-inquiry` | 422 `activation_invalid`, violation `unknown_kind`: "This write takes no 'lifecycle' artifacts." | :363 |
| `PUT …/selections/guard/opposed-review-recorded` | 422, the same for `guard` | :375 |
| `GET /activations/nw-probe/artifacts/lifecycle/…`, `…/guard/…` | 404 `kind_not_found` | :392, :398 |
| `GET /offering/kinds` | `guard` and `lifecycle`: `artifact: true, activatable: false, declarableInGraphs: false, edgeTarget: false, _links: {}` | out/n3b/transcript.txt:21-22 |
| effective Mission Type `architectural-research` | keys `description, expectedOutputArtifacts, id, pathConventions, requirementKinds, requiresSubstantiveSpec, schemaVersion, skeletons, steps, title`; no occurrence of "lifecycle", "guard" or "research-inquiry" in the body | :402-411 |
| effective Mission Type `retirement` | the same keys; "liability" occurs 3 times, in title and description text only | :415-424 |
| effective step `investigate` | `id, title, onDemand, expectedInputArtifacts, expectedOutputArtifacts, substeps, description, prompt, role, _links` | :428-431 |

So for this pack: the lifecycle and guard files are **accepted** at registration (and validated by pack-doctor),
**not listed, not readable, not selectable, and absent from the effective Mission Type**. This confirms the
coordinator's observation of the key set, with one difference: `content` is absent here because this definition
declares none (research in N1 has it).

### 4.5 Core's intake and the drive

`agent mission create probe-architectural-research --mission-type architectural-research` → exit 0. No
`MISSION_DEFINITION_*` code was raised. Recorded: the definition file, `provenance.yaml` (`source: charter`,
`activation: nw-probe`, `pack: crossroads-xdefs`), four prompts (out/n3/transcript.txt:584-680). A case-insensitive
search of the recorded Mission and `.kittify/charter` for `lifecycle|guard|research-inquiry|liability` found no
file (:681-682). Pack source vs record: two differences, both defaults written out
(`on_demand_steps: []`, `requires_substantive_spec: false`; :700-701).

| next call | exit | kind | step | guard failure | script |
|---|---|---|---|---|---|
| 1 | 0 | step | frame-question | none | commit |
| 2 | 0 | step | frame-question | `…missing: research/inquiries/*.md`; `…missing: research/question.md` | wrote `research/inquiries/item1.md` |
| 3 | 0 | step | frame-question | `…missing: research/question.md` | wrote it |
| 4 | 0 | step | investigate | none | commit |
| 5 | 0 | step | investigate | `…missing: research/evidence/*.md` | wrote `item1.md` |
| 6 | 0 | step | challenge-findings | none | commit |
| 7 | 0 | step | challenge-findings | `…missing: research/challenges/*/*.review.md` | wrote `item1/item1.review.md` |
| 8 | 0 | step | publish-findings | none | commit |
| 9 | 0 | step | publish-findings | `…missing: research/findings/README.md` | wrote it |
| 10 | 0 | terminal | done | `All mission steps completed` | – |

(:768-1167.) `retirement` likewise: 8 calls to terminal (:1728-2033). After each: accept exit 1 with
`The recorded runtime declares no review step; acceptance refused` (:1241, :2107), path conventions `research/`
(resp. `retirement/`, `tests/`) "not found" (:1252, :2118), consolidate and close refused as in N1.

**Where the journey stops**: not at registration, not at Core's intake, not at a named-step check; `next` runs to
`terminal`. It stops at **acceptance**, on the missing step named `review`.

### 4.6 Observations

**(1) Observed**

1. Every guard `next` applied was the definition's own declared blocking output of the step, at the path pattern
   the definition gives, resolved under `kitty-specs/<slug>/` (the script's files there satisfied them).
2. Nothing of the pack's state machine was exercised or asked for: no line of inquiry exists anywhere in the record;
   the back-edge challenge → investigate does not exist; the run is the list order.
3. The step whose role is `reviewer` (`challenge-findings`) was issued to, and completed by, the same `--agent`
   string as `investigate`. Nothing refused.
4. The frozen run template (`.kittify/runtime/runs/<id>/mission_template_frozen.yaml`, 86 lines) contains no
   occurrence of "lifecycle" or "guard" (:1398-1401).
5. The acceptance path check looks for `research/` where the step guards were satisfied by
   `kitty-specs/<slug>/research/…` (:1252 against the file list at :1304-1310).

**(2) Candidate explanations**

- (1) follows `evaluate_guards`: a step with no guard of its own "is judged by its declared blocking outputs alone"
  (`src/runtime/next/runtime_bridge_cores.py:876-890`).
- (5): the step guard resolves a declared pattern against the Mission directory and the path-convention check
  against the repository root. I did not read the path-convention code; this is inferred from the two outputs.

**(3) Undetermined**

- What Charter stores of the lifecycle and guard files on disk after registration (I did not inspect
  `NW/charter2/packs/crossroads-xdefs/` for this; it can still be inspected).
- Whether the shared instance would have registered the pack had registration been on (same jar, same packs: likely,
  not observed).
- The control type `software-delivery` was not driven.

## 5. N4 / N4b: j5's project-defined type through Charter, and named-step variants

### 5.1 Packs

`nw-fieldstudy` (N4): `field-study` = frame, investigate, challenge, publish (j5's names, no artifacts declared);
`field-study-implement`, `field-study-review`, `field-study-named` (frame, specify, plan, tasks, publish).
Declared `pack_level: org` it fails pack-doctor: `org_fragment_missing` "org pack nw-fieldstudy has no
drg/fragment.yaml" (out/n4/transcript.txt:78). Declared `project` it passes and registers: `succeeded`,
`outcome: created` (:133-179). So it was served as a **project** pack.

N4 showed that j5's own last step name, `publish`, is itself a guarded name, which confounds the variants. `nw-neutral`
(N4b) is the same set with the last step named `conclude`, plus a pair `fs-neutral-art` / `fs-review-art` that declare
one blocking output (`conclusion.md`) on `conclude` and differ only in the third step's name. Registered: `succeeded`
(out/n4b/transcript.txt:53-99).

Recorded definition vs pack source, every type: three defaults written out (`expected_output_artifacts: []`,
`on_demand_steps: []`, `requires_substantive_spec: false`), nothing else (out/n4/transcript.txt:474-476).

### 5.2 Outcomes

| Run | Steps | `next` outcome | Lines |
|---|---|---|---|
| N4 `field-study` | frame, investigate, challenge, **publish** | stuck at `publish`: `Required artifact missing: release.md`, three calls, after the script had written `release.md` | out/n4:545-797, file written at :723 |
| N4 `field-study-implement` | frame, **implement**, challenge, publish | call 2: exit **1**, `kind: blocked`, `reason: "No action mapped for WP step 'implement'"`, no prompt; call 3 issues `challenge`; then stuck at `publish` | out/n4:1301-1508 |
| N4 `field-study-review` | frame, investigate, **review**, publish | `review` issued and passed like any step; stuck at `publish` | out/n4:2018-2270 |
| N4 `field-study-named` | frame, **specify**, plan, tasks, publish | stuck at `specify`: `Required artifact missing: spec.md`, three calls, after the script had written `spec.md` | out/n4:2775-2943, file at :2869 |
| N4b `fs-neutral` | frame, investigate, challenge, conclude | terminal in 5 calls, no file written | out/n4b:483-650 |
| N4b `fs-implement` | frame, **implement**, challenge, conclude | call 2 blocked as above (exit 1); terminal at call 5 | out/n4b:1225-1386 |
| N4b `fs-review` | frame, investigate, **review**, conclude | terminal in 5 calls | out/n4b:2008-2175 |
| N4b `fs-named` | frame, **specify**, plan, tasks, conclude | stuck at `specify`, as in N4 | out/n4b:2746-2875 |
| N4b `fs-neutral-art` | …challenge, conclude (+`conclusion.md`) | terminal in 6 calls | out/n4b from :3250 |
| N4b `fs-review-art` | …**review**, conclude (+`conclusion.md`) | terminal in 6 calls | out/n4b:4324-4537 |

`accept` (N4b runs it twice: as the terminal call left the tree, then after the script committed):

| Run | `activity_issues` on the clean tree | exit |
|---|---|---|
| `fs-neutral` | "The recorded runtime declares no review step; acceptance refused", "Non-WP runtime has no declared blocking artifacts; acceptance refused" (out/n4b:800-801) | 1 |
| `fs-implement` | "No canonical state found for mission '…'. Cannot validate acceptance without status.events.jsonl. Run 'spec-kitty agent mission finalize-tasks …'", "lanes.json is required …"; four acceptance-matrix checks "skipped: lanes.json is missing" (:1559-1601) | 1 |
| `fs-review` | "Non-WP runtime has no declared blocking artifacts; acceptance refused" only (:2320) | 1 |
| `fs-named` | no-review, "Non-WP runtime is not complete; remaining steps: conclude, plan, specify, tasks", "tasks: Required: at least one tasks/WP*.md file", no-blocking-artifacts; `missing_artifacts`: plan.md, spec.md, tasks.md (:3080-3090) | 1 |
| `fs-neutral-art` | "The recorded runtime declares no review step; acceptance refused" only (:3897) | 1 |
| `fs-review-art` | `[]`; **`ok: true`**, `accept_commit` 30a702d…, three commits, `meta.json` gains `accepted_at`, `accepted_by`, `acceptance_history` (:4651-4757) | **0** |

### 5.3 After the one acceptance (N4c, out/n4c/transcript.txt)

| Command | exit | Answer |
|---|---|---|
| `consolidate --mission … --dry-run --json` (the command accept's `instructions` name) | 1 | `LANES_MANIFEST_UNREADABLE`: "lanes.json is required … Run 'spec-kitty agent mission finalize-tasks'" (:42) |
| `consolidate … --skip-lanes --dry-run --json` | 1 | the same (:47) |
| `mission close --json` | 1 | `mission_not_merged` (:76) |
| `archive create <slug> --by … --reason … --json` | 1 | `AM-1`: "mission is not terminal (must be merged or canceled); resolved terminal state: None" (:87) |
| `agent status lifecycle --json` | 0 | `state: recoverable`, `completion_pct: 0.0` (:95) |
| `next` (query) | 0 | `mission_state: done`, `next_command: spec-kitty consolidate --mission …` (:122) |

### 5.4 Observations

**(1) Observed**

1. The j5 type as written (`field-study`) does **not** complete: its step named `publish` is refused for
   `release.md`, a file the definition does not declare, and writing that file at `kitty-specs/<slug>/release.md`
   does not lift the refusal. The same file at the same place lifted it for the documentation type in N2, whose
   definition declares it (out/n2/transcript.txt:1491-1533).
2. With no guarded name (`fs-neutral`) the type completes with no work done and no file written.
3. `implement`: `next` answers blocked with exit 1 and no prompt, and the run records the step as issued and
   auto-completed with result `success` (`out/n4b/state/end-fs-implement.txt:174-210`,
   `completed_steps: [frame, implement, challenge, conclude]`). The performer was never told to do it.
4. `implement` also changes acceptance: the Mission is then judged for a status log bootstrap and `lanes.json`
   rather than as a Mission without work packages.
5. `review` changes nothing in `next`. It is the difference between acceptance refused and acceptance granted in the
   `-art` pair, which differ in nothing else.
6. An accepted Mission without work packages has no further route in the commands tried: consolidate, close and
   archive all refuse, and `next` keeps naming `consolidate`.

**(2) Candidate explanations**

- (1): the guard table is keyed on step ids and includes `publish` → `release.md`, `specify` → `spec.md`
  (`src/runtime/next/runtime_bridge_cores.py:793-812`; its comment: "a new id that declares these steps gets
  exactly these guards"). File presence is gathered only for the names in the Mission's resolved manifest plus
  `tasks.md` and `wps.yaml` (`src/runtime/next/runtime_bridge_io.py:1190-1193`), so a file the definition does not
  declare is never seen as present. I read both passages; I did not trace `_presence_filenames_for`.
- (3): text at `src/runtime/next/runtime_bridge_decision_mapping.py:923`. Why the step is then recorded completed:
  not read.
- (5), and the "no declared blocking artifacts" refusal: `src/specify_cli/acceptance/non_wp_runtime.py:80-81, 98-99`.

**(3) Undetermined**

- Whether `--skip-lanes` is meant to cover this case; it answered the same refusal.
- Whether a real (non-dry-run) consolidate behaves differently; not run, since both dry runs refused.
- `tasks`, `plan` in `fs-named` were never reached (stuck one step earlier).

## 6. N5: clone travel (inside the N1 run, after `next` call 5; original at `gathering`)

| Where | `next` query | advancing `next --result success` |
|---|---|---|
| original repo | `mission_state: gathering`, `run_id 374eb9da…` (out/n1/transcript.txt:1047-1070) | – |
| `git clone`, same HOME | `mission_state: not_started`, `run_id: null`, `preview_step: scoping` (:1100) | issues **scoping**, new `run_id acfc3e8f…`, creates `.kittify/runtime/` in the clone (:1125-1165) |
| `git clone`, HOME=`home-nw2` | the same: `not_started` (:1186) | issues **scoping**, new `run_id 7703a1da…` (:1211-1250) |

What lives where:

| State | Place | Git | Travels with a clone |
|---|---|---|---|
| Run position (`completed_steps`, `issued_step_id`, `blocked_reason`), run event log, frozen template, slug→run index | `.kittify/runtime/runs/<id>/…`, `.kittify/runtime/feature-runs.json` | ignored (`.gitignore:12`, :1834) | no |
| One `MissionNextInvoked` line per `next` call, with `mission_state` | `kitty-specs/<slug>/mission-events.jsonl` | tracked; committed by `next` itself ("chore(next): record next invocation") | yes, and it was in the clone |
| Per-step `started` / `completed` records | `kitty-ops/lifecycle/<ulid>.json` | untracked, not ignored; in the clone because the script's `git add -A` committed them (9 files) | only if someone commits them |
| Recorded definition, provenance, performer files, `meta.json`, `status.events.jsonl` | `kitty-specs/<slug>/` | tracked | yes |
| Rendered prompts | `$HOME/.spec-kitty/spec-kitty-prompts/<hash-of-checkout>/` | outside the repo | no; regenerated |
| Other HOME content created by the fresh HOME | `.kittify/cache/*.lock`, `.spec-kitty-cold-install/*.lock` | outside | – |

**(1) Observed**: the clone held the tracked `mission-events.jsonl` showing five invocations up to `gathering`, and
the committed lifecycle records, and `next` still answered `not_started` and re-issued the first step. A different
HOME changed nothing but the prompt directory, so no user-level state carries the position.
**(2) Candidate explanation**: position is read from `.kittify/runtime` only. Not confirmed in source.
**(3) Undetermined**: behaviour with `--owned-checkout` or a linked worktree; not tried.

## 7. N6: cancelling or abandoning a Mission without work packages

Command surface found (help texts at out/n6/transcript.txt:14-260): `next --result failed|blocked`;
`mission close [--discard --force]`; `mission reopen <handle> --reason`; `archive create <mission> --by --reason`.
No `cancel` or `abandon` command. `agent status emit` moves work packages only.

| Tried once | exit | What it answered | What was written |
|---|---|---|---|
| `next --result failed` at `methodology` | 1 | `kind: blocked`, `mission_state: unknown`, `reason: "Previous step 'methodology' failed; manual intervention required."` (:543-570) | `mission-events.jsonl` line (`decision_kind: blocked`, `result_input: failed`), committed; `state.json` `blocked_reason` set, `issued_step_id: null`; run event `NextStepAutoCompleted result: failed`; one `kitty-ops/lifecycle` file |
| `next` (query) | 0 | `mission_state: blocked`, same reason, `next_command: … --result success` (:617-643) | – |
| `next --result blocked` | 1 | the same blocked answer (:645-672) | one more `mission-events.jsonl` line (`result_input: blocked`) |
| `next --result success` afterwards | 1 | still the same blocked answer (:747-774) | – |
| `archive create` on that Mission | 1 | `AM-1` "mission is not terminal (must be merged or canceled); resolved terminal state: None" (out/n6c:15) | nothing |
| `mission close` (second repo, mid-run) | 1 | `mission_not_merged` (out/n6:1066) | nothing |
| `mission close --discard --force` | 0 | `result: discarded`; "6 commit(s) that exist on no other branch will be deleted"; branch deleted, tip kept at `refs/spec-kitty/discarded/kitty/mission-…` (:1082-1134) | HEAD back on `main`; `kitty-specs/<slug>/` reduced to an untracked `mission-events.jsonl` and two empty directories; `.kittify/runtime` run state untouched (still `issued_step_id: methodology`) |
| `next` (query) after discard | 1 | `error_code: MISSION_DEFINITION_NOT_FOUND` (:1149-1152) | – |
| `mission reopen` after discard | 1 | `mission_unrecoverable`: "meta.json is missing or corrupt" (out/n6c:100) | nothing |
| `archive create` on a Mission `next` calls done (N2 documentation) | 1 | `AM-1`, "resolved terminal state: None" (out/n6c:71) | nothing |

**(1) Observed**

1. After `--result failed`, no call I made moved the run again; the query's own suggested command returns the same
   block. The block is held in the ignored `.kittify/runtime/…/state.json`.
2. `--discard` is the one command that ends such a Mission. It records no event anywhere on the remaining branch:
   `main` has three commits, none about the Mission; the only trace is the `refs/spec-kitty/discarded/…` ref
   (local, not a branch) and stale ignored run state.
3. `archive` recognises "merged or canceled" as terminal, and resolves `None` for a Mission in each of these states:
   blocked mid-run, reported done by `next`, and accepted (5.3).

**(3) Undetermined**: whether some `doctor` subcommand clears a failed-step block (the message says "manual
intervention"; none was looked for). What the lifecycle reports for a discarded Mission is `recoverable` (:1188),
from a directory with no `meta.json`; whether that is intended I cannot say.

## 8. Re-check of Crossroads findings (a)–(d)

| | Finding | Result here | Evidence |
|---|---|---|---|
| (a) | A Mission of an unfamiliar type cannot finish without a literal step named `review` | **Reproduced at acceptance; changed in what "finish" means.** `next` reaches `terminal` without it. `accept` refuses without it and grants with it, in a pair of definitions that differ only in that one step name. Even granted, nothing after acceptance works. | out/n4b:3897 vs :4714; out/n1:1677; out/n3:1241; out/n2:615 (plan, has `review`, no such refusal); out/n4c:42-87 |
| (b) | Built-in file checks keyed on step names that a definition cannot satisfy if it does not declare the file | **Reproduced.** `publish` → `release.md`, `specify` → `spec.md`: refused three calls running with the file present. | out/n4:714-797 (file at :723); out/n4:2860-2943 (file at :2869); out/n4b:2831-2875 |
| (c) | Step position of a Mission without work packages does not travel with a fresh clone | **Reproduced**, same HOME and different HOME. | out/n1:1047-1250 |
| (d) | Implicit software-development defaults applied to other types | **Reproduced**, in these observed forms: `tasks/` scaffold and a `SpecifyStarted` event naming `spec.md` for every type, including those for which no `spec.md` is created (out/n3:584-596; out/n4b:419-421); status board, lifecycle and accept answer in work-package terms (out/n1:1642-1690); accept's instructions and `next_command` point to consolidate/merge, which needs `lanes.json` and `finalize-tasks`; close and archive need a merge; a step named `implement` is treated as a work-package step (out/n4b:1266, :1559); the id `research` alone gets `docs/research/<slug>/` paths (out/n1:1695). | as cited |

Not re-checked beyond one run each. `requirement_kinds` are recorded as served (2.4); nothing in these runs showed
them being consumed, consistent with #8446 not being in the build (not otherwise tested).

## 9. What did not work (mine)

1. `n3-probe-pack.sh` asked `GET /kinds`; the path is `/offering/kinds` (404, out/n3/transcript.txt:241). Re-read
   in `n3b-kinds.sh`. The jq filter after it in n3 printed an error; no result depends on it.
2. `n4c-after-accept.sh` passed a record name containing `/` to my curl helper; that request was never sent
   (out/n4c/transcript.txt, first block). Redone in n3b.
3. `n6-cancel.sh` called `archive create` and `mission reopen` with `--mission`; `n6b` then omitted their required
   `--by` / `--reason`. All four exit 2 with nothing written. `n6c` is the valid attempt. So those two commands were
   tried three times, not once.
4. `n3-probe-pack.sh` filtered `GET /activations/nw-probe/artifacts` by pack and printed nothing (:278-283); the
   list was the first page only. The mission-type listing was re-read in n4c (out/n4c/transcript.txt, "nw-probe
   mission-type items").
5. In N3/N1 the script wrote a `spec.md` before driving; in N4/N4b it did not (and `wc -c spec.md` printed "No such
   file", harmless). The two families are therefore not identical in that respect.
6. `drive_next` writes one missing file per call, so a step with two missing files costs two extra calls (N3 calls
   2-3). Call counts are the script's, not a property of Core.
