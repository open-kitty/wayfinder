---
okf_version: "0.2"
title: "Clockwork follow-up: the receiving seam"
description: "What stands between Charter's lifecycle contract and Core's ability to receive, record and use it: intake, the loader, identity, guards. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, core, charter, definition-driven, lifecycle, provenance, guards, evidence]
related:
  - research/operation-clockwork-follow-up-2026-12
  - research/operation-crossroads-2026-12/supplying-side
  - research/operation-crossroads-2026-12/surviving-implementation
  - context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities
  - context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api
  - architecture/domain/operational-coordination
  - architecture/observed-implementation
audience:
  - profile: architect
    guidance_text: Where the supplied definition meets Core today, which obstacles are deliberate and which are not, and the two undecided points that the first consumption work will meet.
  - profile: kitty-maintainer
    guidance_text: The exact functions and fields at the seam, and what happens to each lifecycle member Charter is about to serve.
---

# Clockwork follow-up: the receiving seam

*Research evidence, 22 December 2026. Not architecture and not a decision.
Source reading by one delegate, with the decisive points re-read by the
research session and three of them run. The provider's side of this page rests
on an unmerged branch and will go stale; each such statement says so.*

Labels: **[Read]** delegate's source reading; **[Lead]** re-read or run by
the research session itself; **[Run]** executed on the composition of
[the journeys page](./journeys.md#1-composition); **[Prior]** recovered from
Crossroads. Code is cited as evidence. Paths are in `open-kitty/spec-kitty` at `fc3e5231`, under
`src/specify_cli/` unless they begin `runtime/` or `kernel/`, which are
under `src/`. The full revisions are on
[the hub](./README.md#4-composition-and-qualification).

## 1. The two sides, at pinned revisions

| Side | State on 22 December 2026 |
|---|---|
| Charter, released | `service-v0.1.0-rc.7` (`40c66b7e`), contract `0.2.0-rc.7`. The effective Mission Type read answers `id`, `schemaVersion`, `title`, `description`, `content`, `requiresSubstantiveSpec`, `pathConventions`, `expectedOutputArtifacts`, `requirementKinds`, `skeletons`, `steps`. No lifecycle, transition, guard, entry or terminal state [Lead: live read] |
| Charter, lifecycle provision | Pull request 845, head `2caef3fc`, open: the pack authoring schema and its checks (`work_package_lifecycle`, step `transitions`, `work_package_moves`, `completes_when`, terminal-state `outcome`). It changes no file of the service contract [Read] |
| Charter, the read | Only on the unmerged branch `wp04/lifecycle-reads` (`4cca5df5`): `workPackageLifecycle` with one `initial`, states with `terminal` and `outcome`, expanded transitions with guard entries, a required `guards` list, and an `ETag` on the effective reads. Contract `0.2.0-SNAPSHOT`; pack descriptors at schema `"2.0"` [Read] |
| Open Packs | `v0.3.0` (`packs/` identical on `main`, `c29d6da3`): one `work-package` lifecycle file that no Mission Type references [Read] [Lead] |
| Core | `main` at `fc3e5231`: client pinned `openkitty-charter-client==0.2.0rc7`; pull request 8446 open |

So a lifecycle cannot be obtained from any released Charter artefact today,
and the trials that need one wait for a release that carries it. What follows
is what that release will meet.

## 2. How a definition enters a Mission

Two call sites write a recorded definition: Mission create, and salvage
(`mission-type record`) [Read].

| Door | Source | Recorded as |
|---|---|---|
| Governed create | Charter, through the client: handshake, type in force, every read at one source fingerprint, a closing list read; then the same loader as below | `kitty-specs/<mission>/mission-type/` and `provenance.yaml`: `id`, `sha256`, `source: charter`, `activation`, `revision`, `governance_fingerprint`, `source_fingerprint`, `pack` [Lead: [run](./journeys.md#1-composition)] |
| Ungoverned create | `.kittify/mission-types/<id>/`, placed there by `init --mission-type` or `mission-type add` | the same directory, with `source: project` and a location; no pack, version or commit |
| Salvage | a path the operator gives | `source: supplied`, `recorded_after_creation: true`. It never asks the provider, in a governed project either |

With no type named, create asks for `software-dev` by a literal
(`core/mission_creation.py:703`) [Read].

## 3. The governed door is an allow-list, and the loader is closed-world

The *governed door* is the code that writes a definition received from
Charter into a Mission. The *loader* is the code that reads a recorded
definition before Core runs it. The door writes only the fields it names.
The loader refuses any field it does not execute. The two rules do not
agree.

**The loader refuses what it does not execute.** Its stated rule is
"available means executed": any key outside the accepted sets is refused
with `MISSION_DEFINITION_UNSUPPORTED_FIELD`, "never ignored". Its docstring
names the lifecycle keys: "`work_package_lifecycle`, `work_package_moves`,
`completes_when`: the lifecycle stays Core's one configured lifecycle,
C-005" (`runtime/next/mission_definition.py:20-26`, `:341-348`) [Lead].
C-005 is a constraint of the Saving Grace Mission.
*Class: deliberate transition accommodation.*

**The governed door writes a fixed list of fields.**
`core/charter_provider.py::_write_definition` and `_step` build the recorded
file from named members of the client's model. A member they do not name is
not written and nothing says so [Lead]. Today that already drops a step's
`modelTier`, every link and the skeletons' served digests [Read]. The
ungoverned door refuses `model_tier` by name. *Class: confirmed limitation.*

**Core reads exactly one contract version.**
`_contract_compatible` compares versions for equality, prerelease included,
and an unreadable version is never compatible (`:236-252`) [Lead]. Its
docstring cites an "operator ruling 2026-12-21"; that is Core's own account,
and no Wayfinder record of the ruling was found. Every other contract answers
`CHARTER_CONTRACT_MISMATCH` before any definition is read. *Class:
deliberate transition accommodation.*

What each lifecycle member of the branch read would meet, in three states of
Core [Read; depends on the moving branch]:

| Member | Core `main` as it is | Client pin moved, seam unchanged | Seam writes it, loader unchanged |
|---|---|---|---|
| `workPackageLifecycle` (states, `initial`, `terminal`, `outcome`, transitions) | never read: the handshake refuses | parsed and **dropped without notice** | create refused, `MISSION_DEFINITION_UNSUPPORTED_FIELD` |
| `guards` (required) and guard entries | never read | dropped | refused |
| step `transitions`, `workPackageMoves`, `completesWhen` | never read | dropped | refused at step level |
| `ETag` on the effective reads | never read | present on the response and not read; Core sends no conditional request | not a file key |

The middle column is a projection, not an observation: no released contract
carries the members, so nothing was run. **If Core's client pin moved and
the door stayed as it is, Core would record a lifecycle-bearing definition
without its lifecycle and run the Mission on its built-in machine, with a
valid record and no message.** Two things stand in the way of that
happening unnoticed. The exact-version rule makes every adoption a
deliberate change of Core. And at the one adoption so far, of rc.7, the new
member `requirement_kinds` was carried in the same change: named at the
door, accepted by the loader, recorded as served (`open-kitty/spec-kitty`
`eb876dbcb60e65818c7f7e138ac66016a0fdc9bf`, 13 files). Charter's change note
for the branch read marks it breaking and tells consumers to regenerate
their client. What the door lacks is anything that would notice an omission.
*Class: confirmed limitation for the fixed list and for the members it drops
today; its effect on a lifecycle is projected, not run.*

## 4. What the record holds, and what it cannot hold yet

- **Only files the definition names.** The record and its digest cover the
  definition file and each step's prompt, guidelines and named templates
  (`mission_definition.py:476-481`, `:509-513`) [Read]. A referenced
  lifecycle, its guards and their assets have no naming rule, no place in
  the record and no digest coverage. *Class: confirmed limitation.*
- **No decided recorded form for a resolved definition.** The branch read
  answers a resolved form: transitions expanded to one `from` state, guard
  entries with their source, pack names on lifecycle and guards. The packs
  contract has the authored form only: a Mission Type file that names a
  lifecycle by reference, a lifecycle file, guard files. Writing the answer
  back as authored files loses the resolution and re-creates a reference Core
  cannot resolve; writing the resolved form means the record is no longer the
  layout the ungoverned door supplies [Read]. *Class: design uncertainty.*
- **The ungoverned door takes one Mission Type directory.** In the packs
  layout lifecycles, guards and assets are siblings of the Mission Types, and
  a reference may cross packs. Nothing resolves one without Charter [Read].
  Crossroads' adaptation experiment had to invent a folder for it [Prior].
  *Class: design uncertainty.*
- **The pack file's `schema_version` stays `"1.0"` with the lifecycle keys
  added**, so the loader's schema check cannot tell a lifecycle-bearing
  definition from today's [Read]. *Class: design uncertainty.*

## 5. Identity, revision and continuity

| Question | Answer at `fc3e5231` |
|---|---|
| Is the recorded digest ever compared? | **No.** Written at create, never compared [Lead]; four kinds of edit passed unreported [Run]. Detail below the table |
| Does any recorded fact name the definition or its revision? | **No.** A status row's keys are `actor, at, event_id, evidence, execution_mode, force, from_lane, mission_id, mission_slug, policy_metadata, reason, review_ref, to_lane, wp_id`; `MissionCreated` carries the type id as a string; `meta.json` carries the id [Lead: [run](./journeys.md#3-a-work-package-software-undertaking-run-w)]. The one binding of execution state to a digest is a string in the git-ignored run snapshot [Read] |
| Can a Mission move to another definition? | No route: `MISSION_ALREADY_RECORDED`. None records an authorised move [Read]. *Deferred capability*: the ruling of 21 December defers the mechanism |
| What does `next` ask the provider? | The **live** activation, about the Mission's type and the recorded step id, once per advancing call (`runtime_bridge.py`, `_dn_governance_gate`) [Lead] |
| After run start, where do order and text come from? | Step order from the frozen copy in clone-local run state; prompt text from the recorded directory at issue time. A step deleted from the directory after run start is refused by name lookup [Run] |
| What does upgrade check? | That a record exists. Nothing re-validates in-flight records against a changed reader [Read] |

**The digest.** `provenance.yaml` `sha256` is written at create
(`runtime/next/mission_definition.py:514`) and `frozen_definition` re-reads
the directory without comparing (`:545-556`) [Lead]. An edited prompt, 22
flipped `blocking` flags, a deleted step and a zeroed digest all took effect
or passed unreported [Run]. No reader of any provenance field exists in
`src/` [Lead].

A second hash exists and is checked, and it does not cover this case. The
run engine compares a "live template" with the hash it froze when the run
started (`runtime/next/_internal_runtime/planner.py`,
`_check_template_drift`) and blocks on a difference. For a run started from
a recorded definition the path it holds is the definition's directory with
the digest appended, which names no file, so the check is skipped
(`_internal_runtime/engine.py`, `existing_template_path`) [Lead: source].
Crossroads read the same, and the integrity journey produced no drift
message for any edit. By Operation Ancestral Debt's tracing, that drift
check is the older one, in Core since April 2026, and the `sha256` in
`provenance.yaml` is a second, Mission-level record added on 20 December
beside it ([its answers](https://github.com/open-kitty/wayfinder/blob/d83b8598afb6b5074095091c0c13e854d705af9d/docs/research/operation-ancestral-debt-2026-12/evidence/boundary-questions.md)). No tracked fix was found in the tree. Wayfinder holds a
direction on how to handle it: row Q5 of the [dispositions of 22 December](../../context/architect-disposition-2026-12-22-crossroads.md), as relayed.

**Live consultation and recorded semantics share one key.** With the
recorded definition intact, removing the type from the activation's
selections made the next advancing `next` refuse with
`CHARTER_MISSION_TYPE_NOT_IN_FORCE`; `on_unavailable: report` did not apply,
because a provider refusal always refuses; re-selecting restored it [Lead:
one run, [journeys](./journeys.md#9-definition-integrity-and-governance-in-flight)].
This is what Core's guide says a refusal does, and the commands that move,
accept and consolidate ask the provider nothing. The Architect's [rulings of 21 December](../../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md)
say running work "ordinarily continues under the executable definition ...
recorded when established" and that live guidance and recorded execution
semantics are distinct
([work in flight keeps its recorded definition](../../architecture/domain/operational-coordination.md#work-in-flight-keeps-its-recorded-definition)).
The recorded semantics were not replaced here. Whether a live activation
that drops a type is meant to hold work in flight is not stated in any
record read. *Class: design uncertainty; it adds a case to the worklist
entry [whether work in flight keeps its definition](../../plans/open-decisions.md#whether-work-in-flight-keeps-its-definition)
([open points](./options-and-sequencing.md#7-open-points)).*

One further observation, whose meaning is Charter's to state: removing the
Mission Type selection changed the activation's `revision` and left its
`governanceFingerprint` unchanged. Core records both [Lead: run].

## 6. Guards and executable assets

What Core evaluates today, and what selects each check [Read; the two marked
rows re-read by the lead]:

| Check | Selected by |
|---|---|
| A step's declared blocking outputs exist | **the definition** (`blocking: true`) |
| A step's own guard: a fixed file exists, or a fixed condition holds | **the step's id**: 19 names in `STEP_GUARDS` (`runtime_bridge_cores.py:793-811`) [Lead] |
| Work-package checks of `implement` and `review` | the presence of a step named `implement` |
| Guards on a work package's move (actor, workspace, dependency, subtasks, evidence, review result, reason) | **the pair of lane names, in code** (`status/wp_state.py`); no definition input |
| The pre-review gate on `in_progress` to `for_review` | a constant binding, marked interim in its own source (`review/gate_bindings.py`) |
| The provider's refusal before a step is handed on | the provider's answer |

**Resolving a guard reference.** A registry that maps a name to a handler
exists in miniature: `GATE_REGISTRY` holds one id, `spec-kitty-pre-review`,
which is also one of the six built-in ids of Charter's guard schema. The
other five ids occur nowhere in Core; the logic they describe is inline in
the state classes and cannot be addressed by name [Read]. Nothing reads a
guard reference from a definition, because a definition cannot carry one.

**Pack-supplied executables.** Core calls no asset read of the client and
has no runner [Read]. Missing semantics, identified and not designed:

| Named in a record | State in Core and in the rc.7 contract |
|---|---|
| Sandbox, timeout, trust check and verdict enforced by the client (Charter ADR-0054, decision 4) | absent |
| Asset-backed guards run only from packs the project explicitly trusts (ADR-0054, decision 7) | absent in Core; the rc.7 contract has no member that carries the mark |
| "Registration, adoption, trust, authorisation and actual execution are conceptually distinct"; a guard that cannot run is reported "unavailable, unauthorised, failed" or "passed" (rulings of 21 December, linked above) | no vocabulary for the four outcomes; the one gate is fail-open |
| A digest of shipped scripts in the asset description | the rc.7 asset schema has no digest member |
| The executor's check, when it obtains the definition, that it can run each guard, failing closed (ADR-0089, decision 11) | absent; no place where it would run |
| Where the executable bytes live once a Mission has recorded its definition | not stated in any record read |

*Class: deferred capability.* The Architect's [ruling of 22 December](../../context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md), as relayed,
"does not broaden the current Mission into action execution, event emission
or Core redesign" and says "Recover these mechanisms before proposing new
ones". *Reading of this research:* on Core's side the existing mechanism
that could be recovered is the gate registry.

## 7. Software delivery stated as a definition, against the machine

Open Packs' `work-package` lifecycle against Core's machine and the Events
12.0.0 table [Read, by script; the file's states and guarded edges re-read by
the lead]:

- States: nine, with `initial: planned`. It has no `genesis`.
- Edges: Core has 29; the file has exactly the 27 that do not start at
  `genesis`; Events' table has Core's 29 and one more, from no state to
  `planned`.
- Guards: the file names guards on 10 edges. Core's machine checks 15. The
  five without a named guard are `in_progress` to `planned`, `for_review` to
  `in_review`, and `in_review` to `planned`, `blocked` and `canceled`.
- `review-ref` and `review-approved` each name different checks on different
  edges in Core.
- No Mission Type references the file.

*Class: confirmed limitation of the supplied material.* Crossroads found the
same from the other side: "Served from the pack's file, the incumbent fails
50 of its own status tests: 23 are gaps in the file, and for 23 more the
experiment's own binding is partly responsible"
([Crossroads](../operation-crossroads-2026-12/README.md#2-the-short-answer))
[Prior]. The edge and guard lists above say where the file and the machine
differ.

## 8. In order: what a lifecycle-bearing definition would meet

| Stage | Obstacle today | Class |
|---|---|---|
| Release | the read is on an unmerged branch with a snapshot contract and descriptor `"2.0"` | provider side |
| Handshake | one exact version | deliberate accommodation |
| Projection | fixed list; a member not named is dropped without notice | confirmed limitation (fixed list); its effect on a lifecycle is projected, not run |
| Representation | no decided recorded form for a resolved lifecycle and guards | design uncertainty |
| Explicit supply | one directory; no resolver without Charter | design uncertainty |
| Loader | lifecycle keys refused by name; schema version silent | deliberate accommodation; design uncertainty |
| Record | named files only; digest covers them only; no `ETag` or per-artefact revision in provenance | confirmed limitation |
| Guard implementations | one built-in id; no asset acquisition; no trust, integrity or authority semantics; no check at obtain time | deferred capability |
| Identity and continuity | digest unchecked; no reference on facts; no authorised move; live consultation keyed on the step id | confirmed limitation; deferred capability; design uncertainty |
| First read by the executor | the definition becomes a strict sequence of steps; there is no place for events, guards, back edges or an end | [responsibility map](./responsibility-map.md) |
| Work-package machine | takes no definition; its lane set is closed and shared with Events | [Events coupling](./events-coupling.md) |

## 9. Limits

- Source reading, except where marked. Nothing was built from the provider's
  branches.
- Every statement about `wp04/lifecycle-reads` may be stale within days. By
  the claims check's reading the branch had already moved, to `664e019e`,
  and its remote head was `78781a12` when the session last looked.
- Whether Charter's source fingerprint covers Mission Type, lifecycle and
  guard files was not verified.
- The delegate's full record, with file and line for every row, is
  [kept as returned](./evidence/receiving-seam.md); the provider and Events
  contract state it started from is
  [here](./evidence/provider-and-events-contracts.md).
