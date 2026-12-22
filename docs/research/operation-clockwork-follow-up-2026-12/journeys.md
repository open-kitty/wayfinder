---
okf_version: "0.2"
title: "Clockwork follow-up: representative journeys on a real composition"
description: "Governed Missions on Core main, the released Charter service rc.7, Open Packs v0.3.0 and Events 12.0.0: composition, traces and limits. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, core, charter, journeys, governed, terminality, evidence]
related:
  - research/operation-clockwork-follow-up-2026-12
  - research/operation-crossroads-2026-12/experiments
  - research/operation-crossroads-2026-12/operational-viability
  - research/operation-crossroads-2026-12/needs-and-definition-semantics
  - architecture/domain/operational-coordination
  - plans/roadmap
audience:
  - profile: architect
    guidance_text: What the surviving executor did with real supplied definitions, including the cases the software-delivery journey hides. None of it is qualification evidence for Core issue 8410.
  - profile: kitty-maintainer
    guidance_text: Exact composition, the scripts and transcripts, and each observation with who ran it.
---

# Clockwork follow-up: representative journeys on a real composition

*Research evidence, 22 December 2026. Not architecture, not a decision and
**not a qualification of Core issue 8410**.*

## 1. Composition

| Part | Exactly |
|---|---|
| Core | a wheel built from `open-kitty/spec-kitty` `main` at `fc3e52318e202c16074e7ad3d464f53d13a21107`. It reports `4.0.0rc10`. **Unreleased** |
| Events library | `spec-kitty-events` 12.0.0 from Core's release index, the version Core's lock names |
| Charter client | `openkitty-charter-client` 0.2.0rc7 from the same index |
| Charter service | the released jar `spec-kitty-charter-service-0.1.0-rc.7.jar`, SHA-256 `c0bb0870…0f1a`, equal to Core's pin; it answers contract `0.2.0-rc.7`, packs contract `0.1.0-rc.4`; Eclipse Temurin 25.0.5 |
| Packs | the seven release archives of Open Packs `v0.3.0` (`built-in` and its six members), checked against their `.sha256` and placed in the service's configuration root, as Charter's guide directs |
| Platform | one linux-x64 cloud container; isolated home directories per runner; scratch repositories |

How it was stood up is in [`probes/composition/`](./probes/README.txt). A
governed create records `source: charter` with the activation, its
revision, the governance and source fingerprints and the pack.

**Why this does not count for Core issue 8410.** The Core build is not a
released artefact. Wayfinder records that the issue's qualifying composition
is a later Charter release candidate, not rc.7. The runs are single,
scripted and on one platform. The trials do show that the documented
governed journey can be driven end to end on these parts; they claim nothing
about a release.

**What could not be run.** rc.7 serves no lifecycle, guard or transition
([receiving seam](./receiving-seam.md#1-the-two-sides-at-pinned-revisions)).
Every trial in which Core receives a lifecycle from Charter waits for a
release that carries the read.

## 2. Method and limits

Two delegates of the research session drove the journeys with adapted copies
of [Crossroads' journey scripts](../operation-crossroads-2026-12/probes/journeys/README.txt);
the only adaptation is that a project is connected to Charter where the
originals supplied a definition locally. The session lead ran two further
probes and read the event logs, the Charter access log and the decisive
transcript lines. Labels: **[Run-W]** the work-package runner; **[Run-N]**
the runner for Missions without work packages; **[Lead]** run or re-read by
the lead.

- Single runs. Nothing was repeated to check stability.
- The performer is a script that writes fixed text. No model followed a
  prompt, so nothing here says whether the guidance works.
- Identities are strings asserted on the command line.
- The work-package runner put a logging pass-through in front of Charter to
  see which command asked what; the service has no access log.
- The Charter service was never stopped. "Unavailable" means the configured
  address refused connections, or answered 503.
- Registration of packs is switched off on the shared instance; the two
  journeys that register a pack ran against a second instance of the same
  jar started with registration enabled.
- The runners' own script errors are listed in their records and not
  repeated here.

## 3. A work-package software undertaking [Run-W]

| Journey | Outcome |
|---|---|
| G1: `software-dev`, one branch, two work packages, create to close | **Completed**: accepted, consolidated, closed |
| G2: lanes on an unprotected target; G2d: lanes with a coordination branch on an unprotected target | Completed. The event log lives on the coordination branch until consolidation |
| G2c: lanes with a coordination branch on protected `main` | Not established: the adapted script did not fit and `finalize-tasks` refused |
| G1n: the same type driven only by `next` | Does not carry the Mission: see below |

**When Charter is asked.** At create: the handshake, the in-force list, the
type, each step and skeleton, and a closing list read, 21 requests. Then only
at `agent action implement` and `agent action review`: the handshake and the
action's governance context, two requests each. Moves, acceptance,
consolidation and close ask nothing [Run-W] [Lead: access log]. Governance
reaches the performer's prompt; it does not reach a transition.

**What the record holds.** Step-named Mission facts (`MissionCreated`,
`SpecifyStarted`, `SpecifyCompleted`, `PlanStarted`, `TasksStarted`,
`WPCreated`, `TasksCompleted`), then one row per work-package move with the
keys listed on [the seam page](./receiving-seam.md#5-identity-revision-and-continuity),
and annotations. Acceptance and landing are fields of `meta.json`
(`accepted_at`, `accepted_by`, `merged_at`, `merged_commit`). No row and no
field names the definition's digest or revision [Lead].

**`next` and the work packages.** `next` claimed nothing and moved no lane in
any call. It issues prompts and records its own invocation. It stops at "no
actionable work package" until `finalize-tasks` is run, and it never runs
acceptance or consolidation. It answers `terminal` while both work packages
are `approved` and nothing is merged, and that call leaves the event log
uncommitted, so the next `consolidate` refused until it was committed by
hand [Run-W, one run]. The whole work-package phase of G1 ran without a run
existing at all. So for this type two mechanisms answer "where are we": the
board, read from the event log, for work-package steps, and the run for
definition steps.

## 4. Undertakings without work packages [Run-N]

Types from the released packs, each through its own activation:

| Type | `next` | Acceptance |
|---|---|---|
| `research` | terminal after 13 calls, **only with two hand-appended events** (three `source_documented`, one `gate_passed`): no command found writes them | refused: "The recorded runtime declares no review step" |
| `plan` (has a `review` step) | terminal after 7 calls, fixed-text files only | no review refusal |
| `documentation` | terminal after 13 calls | refused for the missing review step |

"Finished", for `research`, consists of a `terminal` line in the Mission's
event file, an uncommitted retrospective, and a completion event in
clone-local run state. The status log holds `MissionCreated`,
`SpecifyStarted` and the retrospective; the lifecycle view answers
`recoverable`, 0 %. No acceptance, terminal state or outcome is recorded.

**A fresh clone restarts.** Cloned mid-run, the Mission answered
`not_started` and issued its first step again, with the same home directory
and with another [Run-N]. The position is in git-ignored `.kittify/runtime`.
Crossroads' finding holds on this composition; the worklist entry on step
position already carries it.

## 5. Unfamiliar definitions through the real provider [Run-N]

**Crossroads' probe pack.** `architectural-research` and `retirement`, whose
lifecycles use no familiar state or step name. Charter's validator passed the
pack and registration succeeded. **Charter rc.7 accepts the lifecycle and
guard files and serves neither**: they are in no effective read. Core raised
no definition refusal and ran both types to `next` terminal on declared
blocking outputs alone. Acceptance then refused for the missing `review`
step.

**A minimal type, and the effect of names.** Four steps, `frame`,
`investigate`, `challenge` and a last step. Variants differ in one step name:

| Variant | Result |
|---|---|
| last step `publish` (the type as Crossroads wrote it) | stuck: "Required artifact missing: release.md", three calls, **after the file had been written**. The definition does not declare the file, so its presence is never looked at |
| last step `conclude`, no guarded name | terminal in 5 calls **with no work done and no file written** |
| second step `specify` | stuck at `specify` for `spec.md`, likewise with the file present |
| second step `implement` | `next` answers `blocked`, exit 1, "No action mapped for WP step 'implement'", issues no prompt, and **the run records the step completed**. Acceptance then asks for a status log and `lanes.json` |
| third step `review` | no effect on `next` |

**A pair that differs only in the name `review`**, each declaring one
blocking output: acceptance is refused without the name and **granted with
it** (`ok: true`, an accept commit, `accepted_at` written). The code is one
comparison: `if "review" not in facts.step_ids`
(`acceptance/non_wp_runtime.py:80-81`) [Lead].

**After that acceptance there is no way on.** `consolidate` refuses for a
missing `lanes.json`, with and without `--skip-lanes`; `mission close`
refuses because the Mission is not merged; `archive create` refuses because
it "is not terminal (must be merged or canceled)"; `next` keeps naming
`consolidate`; the lifecycle view says `recoverable`, 0 % [Run-N].

## 6. Refusal, failure, retry, cancellation [Run-W, Run-N]

| Case | Observed |
|---|---|
| Illegal move | refused; nothing recorded |
| Review rejection | one row, `force: true`; a feedback file is required even with `--force` |
| `blocked` and back | no reason required; the known walk-around of the dependency check through `blocked` (Core issue 8382) is unchanged |
| Cancel with no reason | recorded `reason_source: synthetic`; acceptance then demands "operator-authored cancellation provenance" and the unit cannot leave `canceled` |
| Cancel with a note | recorded `reason_source: operator` **whichever identity asserts it** |
| `next --result failed` or `blocked` at a work-package step | changes nothing |
| `next --result failed` at a definition step | the run is blocked, "manual intervention required"; a later `--result success` stays blocked; no command was found that clears it; the block is in clone-local state |
| Cancelling a Mission without work packages | no cancel or abandon command exists. `mission close --discard --force` deletes the Mission branch, keeps its tip under a local ref and records no event |

## 7. Completion, integration, acceptance, fulfilment, terminality

The journeys separate five things that Core's vocabulary holds in three lane
names and two `meta.json` fields.

| Situation | What Core said [Run-W unless marked] |
|---|---|
| A contribution is reviewed (`approved`) and not integrated | `next` says the Mission is `terminal`; acceptance is possible; `done` is written only by consolidation |
| One unit approved, one canceled with a note | accepted, merged, closed; `next` and the lifecycle view call it done; the post-merge review fails on the canceled unit |
| **Every unit canceled, with notes** | acceptance refuses ("delivered nothing"); no merge; no close. The lifecycle view says `recently_completed`; `next` says it awaits acceptance. The only records of an end are an untracked archive file (`terminal_state_at_archive: canceled`) or, after discard, a ref holding the deleted branch |
| A Mission without work packages, all steps complete | `next` says done; acceptance depends on a step name; nothing is terminal afterwards [Run-N] |
| Accepted with the provider unreachable | accepted, merged and closed; nothing in the record says so |

Three readers answer "is this undertaking over" from different rules:
acceptance asks whether something was delivered, the lifecycle view asks
whether every unit is in a terminal lane, and archiving asks for a merge or
a cancellation. They disagreed on the all-canceled Mission and on the
accepted Mission without work packages. Core records no completion or
closure event; "merged" is the only fulfilment it knows. The direction's
distinctions (terminality is not fulfilment; acceptance is the accountable
party's; an authored terminal state may carry an outcome) have no place to
be recorded today.

## 8. Interruption, resume, clone [Run-W]

Claims and lane state travel in the committed event log. A second session
sees the work in progress, and the same identity string re-claims it from
any checkout. The run does not travel; for a Mission in the work-package
phase, losing it changed no answer `next` gave. Derived views regenerate
identically from the log.

## 9. Definition integrity and governance in flight

- **The recorded digest is compared with nothing** [Run-W] [Lead: source].
  A line added to a step's prompt reached the issued prompt, before and after
  the run started. Removing a step before the run started made `next` skip
  it. A zeroed digest changed nothing. After the run started, order came from
  the frozen copy in run state and text from the recorded directory, and a
  mismatch was refused by name lookup. Flipping every `blocking` flag did not
  lift the `plan.md` guard, which belongs to the step's name.
- **A live change of the activation stops work in flight** [Lead]. With the
  recorded definition intact, removing the type from the activation's
  selections made the next advancing `next` refuse with
  `CHARTER_MISSION_TYPE_NOT_IN_FORCE`, under `on_unavailable: report` too;
  re-selecting restored it.

## 10. Provider unavailable [Run-W] [Lead]

Under `refuse`, with Charter unreachable: advancing `next`,
`agent action implement`, `agent action review`, `agent mission create` and
`charter context` refuse with `CHARTER_NO_ANSWER`. `move-task` (claim,
start, review, approve), `accept`, `consolidate` and close proceed: a work
package was approved and a Mission accepted, merged and closed with the
provider down. This is what Core's guide says ("every other command works
without asking Charter").

Under `report`: the performer's prompt states the gap. The guide also says
`next` prints a `Warning:` line. **It does at a definition step and does not
at a work-package step**: at step `specify` the line appeared on standard
error [Lead]; at `implement WP01` standard error was empty [Run-W, captured
separately]. The notice is produced only where the engine has a plan step
(`runtime/next/runtime_bridge.py`, `_dn_governance_gate`) [Lead: source].
`agent action implement` and `review` print it. The gap leaves no trace in
the status log or the Mission's event file.

## 11. The machine interface [Run-W]

`orchestrator-api` answers contract 2.0.0. `start-implementation` and
`start-review` did not ask Charter. An unknown lane given to `transition`
produced a Python traceback and no envelope, as on RC9. `accept-mission` has
no waiver for path conventions, so the fixture could not be accepted through
the interface.

## 12. Against Crossroads' runs on `e7ad884e` without a provider

The six findings the commission names all hold at `fc3e5231`
([delta](./evidence/delta-and-decision-points.md)). The differences seen in
the journeys: `next` finishes an unfamiliar type without a `review` step and
it is acceptance that refuses, so the finding is sharper than "cannot
finish"; a waiver alone no longer passes acceptance where Crossroads' run
passed it; `design`, for which Crossroads had no transcript, was reproduced
by the delta delegate. Governed and ungoverned runs behave the same after
create, because nothing after create depends on where the definition came
from.

## 13. Where the evidence is

- The runners' records, as returned:
  [work packages](./evidence/journeys-work-packages.md),
  [without work packages](./evidence/journeys-without-work-packages.md).
- Scripts, transcripts, event sequences and Charter exchanges:
  [`probes/`](./probes/README.txt). Transcripts are in one archive with an
  index, because this repository ignores `*.log` files and directories named
  `out`.
