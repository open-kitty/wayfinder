---
okf_version: "0.2"
title: "Clockwork follow-up: the separate Orchestrator repository"
description: "The separate Orchestrator repository at 55df93b1: its journeys, what it coordinates or duplicates, and its collaboration with Core. Evidence."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, clockwork, orchestrator, coordination, interoperability, evidence]
related:
  - research/operation-clockwork-follow-up-2026-12
  - research/operation-crossroads-2026-12/orchestration
  - research/operation-clockwork-2026-12/implementation-archaeology
  - research/operation-clockwork-2026-12/candidate-relationships
  - architecture/domain/operational-coordination
  - plans/open-decisions
audience:
  - profile: architect
    guidance_text: What the Orchestrator does and does not do today, as evidence for the deferred question on how higher-level coordination is realised. Nothing here retains or retires it.
  - profile: kitty-maintainer
    guidance_text: The contract surface it uses, the places where it restates Core's rules, and what a trial would need.
---

# Clockwork follow-up: the separate Orchestrator repository

*Research evidence, 22 December 2026. Not architecture and not a decision.
It bears on the worklist entry
[how higher-level coordination is realised, and the Orchestrator](../../plans/open-decisions.md#how-higher-level-coordination-is-realised-and-the-orchestrator),
which is deferred, and answers none of it.*

Most of what this page says of the Orchestrator's contract surface is
Crossroads' and is marked prior. New here: its release state, findings O2
and O5, the reading against Core at `fc3e5231`, and the hazard note.

## 1. What was read, and what was already known

| What | State |
|---|---|
| Orchestrator | `open-kitty/spec-kitty-orchestrator` at `55df93b1` (declares 0.1.3), source and tests read in full by one delegate |
| Core | `open-kitty/spec-kitty` at `fc3e5231`; `src/specify_cli/orchestrator_api/` is byte-identical to `e7ad884e` (`git diff` empty) |
| Run in this follow-up | Nothing of the Orchestrator. `orchestrator-api` verbs were called directly in the governed journeys ([journeys](./journeys.md)) |
| Recovered, not repeated | [Crossroads' orchestration page](../operation-crossroads-2026-12/orchestration.md) read the same Orchestrator commit and ran it with fake agents against RC9 and `e7ad884e`: 139 unit and conformance tests pass, 9 of 10 end-to-end tests pass, acceptance refuses the Missions it drives |

Labels: **[Prior]** recovered from Crossroads or Clockwork; **[Read]** source
reading by the delegate in this follow-up; **[Lead]** re-read at source or
re-checked by the research session itself; **[Run]** executed in this
follow-up. Paths without a repository are in the Orchestrator at `55df93b1`,
under `src/spec_kitty_orchestrator/`.

Crossroads' corrections stand and are not repeated as findings: acceptance
refuses for one cause, a single identity recorded for implementer and
reviewer; the Orchestrator does not recover interrupted reviews.

## 2. What it is

A Python command-line program that drives **one already-planned Mission's
work packages through implementation and review** by starting agent
command-line tools and calling Core's `orchestrator-api` as a subprocess. It
imports neither Core nor the Events library [Read] [Lead]. It keeps its own
run state in `.kittify/orchestrator-run-state.json`, a lock, and logs.

It uses 8 of the 26 verbs Core registers: `contract-version`, `list-ready`,
`mission-state`, `start-implementation`, `append-history`, `transition`,
`start-review`, `resolve-workspace` [Read]. Its handshake has a floor of
contract 1.3.0 and no ceiling, so a later major version passes without notice
[Prior] [Lead: `host/client.py:37`, `:194`].

The journey ends with work packages in `done` and lanes unmerged. It never
calls `accept-mission` or `consolidate-mission`; the two client methods exist
and have no caller [Read] [Lead]. Its closing guidance prints
`spec-kitty merge`, a command Core does not have [Read].

## 3. Coordinates, executes, tracks or duplicates

The architectural reference separates coordination (allocation, delegation,
dependencies, monitoring, fulfilment) from executing an individual
transition. Read against that:

| It does | Kind | Note |
|---|---|---|
| Picks the next work package from Core's `list-ready`; assigns an agent by list order; caps parallel work; detects a stall; keeps attempt records | Coordinates, thinly | Core has no counterpart for assigning a performer or capping parallel work. Dependency order is wholly Core's |
| Starts and supervises eleven agent command-line tools, with timeout and exit code | Executes an attempt | Core starts no performer |
| Decides that implementation succeeded (exit code and at least one commit), decides the review verdict (exit code), decides to give up (a count) | Decides for itself | It then submits these to Core as an implementer's or a reviewer's evidence. Core decides the legality of each move |
| Fixes the order of moves in control flow; holds its own terminal set `{"done", "canceled", "blocked"}`; parses the subtask list; creates a missing worktree; commits to the lane branch | Duplicates Core | Core's terminal set is `{done, canceled}` and its acceptable endings are a separate rule (`status_lanes.py`). [Lead: `loop.py:806`] |
| Accepting, integrating, coordination between Missions or repositories, delegation links, steers and reports | Absent | |

Its hard-coded names are lanes, verdicts and roles. It names no Mission Type
and no step. Its software-delivery assumption is structural: a work package
must yield a commit, and a review passes or fails [Read].

## 4. Where the collaboration with Core succeeds and where it fails

**Succeeds.** No verb, option or field of the eight verbs mismatches at
`fc3e5231` [Read]. The lifecycle moves it asks for are legal moves of Core's
machine. One work package, serial, with fake agents, reaches `done` on RC9
and `e7ad884e` [Prior].

**Fails, under guarantees Core holds legitimately.**

| # | What happens | Whose | Class |
|---|---|---|---|
| O1 | Acceptance refuses the Mission with `REVIEW_NOT_INDEPENDENT`: the process records one `--actor` for both roles [Prior] | The Orchestrator's. Core's refusal is the guarantee working | Confirmed limitation |
| O2 | It writes `done` when a review passes. Core's meaning of `done` is integrated into the Mission's target; `approved` is review passed. A work package another actor moved to `approved` is neither finished nor resumable for it, and the run ends stalled [Read] | The Orchestrator's: its copy of the lane vocabulary is older than Core's | Confirmed limitation, by reading |
| O3 | The policy it declares to Core is a constant: `dangerous_flags=[]`, `sandbox_mode="workspace_write"`. Its Claude launcher passes a flag that turns the agent's permission checks off [Prior] [Lead: `cli/main.py:37-46`, `agents/claude.py:26`] | The Orchestrator's. The record Core keeps of it is untrue | Demonstrated defect (integrity of the record) |
| O4 | A restart with a work package in review stalls: recovery matches on `last_actor`, which Core's `mission-state` always returns empty [Prior] [Read: read once, written nowhere in Core] | Undetermined: the field is in the contract and unpopulated | Demonstrated defect |
| O5 | 9 of Core's 78 registered error codes are mapped; several call sites would not catch the rest [Read, not run] | The Orchestrator's | Unverified: source reading, not run |
| O6 | The handshake passes any contract at or above 1.3.0. Core `main` is at contract 2.0.0, and Core pull request 8446 raises it to 2.1.0 [Prior] [Lead: `orchestrator_api/envelope.py`] | Both: a floor without a ceiling | Confirmed limitation |

A demonstrated inability to finish a journey here does not make Core's
refusal defective. In O1 the refusal is correct, and Core's own guide says
that recording two identities would pass the check without making the review
real.

**The work-package verbs consult neither governance nor the definition.**
After Saving Grace only `accept-mission` and the design verbs read the
recorded definition, and the Orchestrator calls neither [Read]. In the
governed journey of this follow-up, `orchestrator-api` moves produced no
request to the Charter service [Run: [journeys](./journeys.md)]. The work
package loop behaves the same with or without a recorded definition [Prior].

## 5. What is released

**No release of 0.1.3 was found.** The remote's tags are `v0.1.0`, `v0.1.1`
and `v0.1.2` [Lead: `git ls-remote --tags`]. The public package index, as
the delegate read it, serves 0.1.0 to 0.1.2. The Orchestrator's README
points readers to its GitHub Releases page and says "0.1.3 and earlier
remain on PyPI". Core's guide names 0.1.3, with its commit, as the build
that was checked, beside an install command for the index, and says no
published version is verified as compatible. GitHub Release objects could
not be listed from this session. By the delegate's sampling, 0.1.2 differs
from 0.1.3 in at least two ways (contract floor 1.0.0, forced moves); it was
not read in full. *Class: a documentation statement contradicted by the tags
and the index, in the Orchestrator's README.*

Its standing is unchanged by this research: "not a 4.x commitment yet", as
relayed in Clockwork's record
([implementation archaeology](../operation-clockwork-2026-12/implementation-archaeology.md)),
and Core's guide calls it experimental and not a supported route for
4.0.0.

## 6. Reusable, restated, inert

| Kind | Parts |
|---|---|
| Holds no methodology and could be called by any coordinator | The launch table and supervision of agent tools; the concurrency cap; the one-coordinator lock; the subprocess client with typed envelopes; the stall report; the end-to-end harness (seed project, fake agents, real Core, read the status log) |
| Restates a rule Core owns | The lane vocabulary and order of moves; the terminal set and the completion test, both divergent; the subtask parser; worktree creation; lane commits |
| Declared and never used | The accept and merge client methods; `workspaces.py`; fallback strategies; timing fields; installed-agent detection; reviewer fallback |
| Is the higher-level decision itself | `loop.py::execute_and_advance` and the two review-verdict functions: the order of moves, the verdict and the decision to give up |

The last row is the part that performers working from guidance would do
themselves. Core already ships the guidance form of the same loop as a
skill
(`src/specify_cli/assets/skills/spec-kitty-implement-review/SKILL.md` at
`fc3e5231`), with a distinct identity per role. No run of that form was
observed in this follow-up or in the prior record, so nothing here compares
the two.

## 7. Trial feasibility, and a hazard

A credential-free trial from source is feasible: Core at `fc3e5231` in its
own environment, then the Orchestrator's end-to-end suite, which puts fake
agents on the path. It was not run: Crossroads ran the same suite against
identical `orchestrator_api` code, and the existing fixture exercises one
work package, serially.

**Hazard for anyone who runs it.** The product has no fake-agent mode;
`--dry-run` only performs the handshake. Where a real `claude` command-line
tool is installed, as in the cloud containers this research ran in, the
default configuration starts it with permission checks off. Run it only
through its own end-to-end harness, or with a fake first on the path.

## 8. External systems

Kestra, Garrison, Muster and Studio were not re-examined. Their standing is
the Architect's [ruling of 20 December](../../context/architect-rulings-2026-12-20-outstanding-decisions.md)
on Wayfinder pull request 109: architectural reference for all four, no
officially supported integration
([Clockwork's candidate relationships](../operation-clockwork-2026-12/candidate-relationships.md)).
That ruling covers the four systems and not the Orchestrator. On this page's
reading, and not as a ruling: the Orchestrator is the only one of the five
that depends on a Core contract; in form that is independent contractual
interoperability, with the limits of sections 4 and 5; and it is not an
officially supported integration.

## 9. What this adds to the deferred question

Evidence only. [The worklist](../../plans/open-decisions.md#how-higher-level-coordination-is-realised-and-the-orchestrator)
defers the question "until a concrete consumer
journey or contract shows a coordination need that performers working from
guidance do not meet, or until a decision is needed on whether the
incumbent's machine interface is a commitment of the 4.x line".

- The Orchestrator meets one coordination need that Core does not: assigning
  performers and bounding parallel attempts. It meets it for one Mission.
- Its central loop is the incumbent software-delivery order of moves, frozen
  into control flow. A definition-driven executor in Core would not change
  it, and it could not follow a lifecycle with other state names.
- Leaving it alone breaks nothing in Core: it shares no code with Core and
  Core imports nothing of it. As a documented route it carries findings O2,
  O3 and O6. Core keeps 6,230 lines of interface and a guide for it; that
  package is what a decision on the machine interface would bear on. Whether
  other clients use the 18 verbs the Orchestrator does not call was not
  established.
- Whether performers working from guidance meet the coordination needs was
  not observed: no run of the guidance form exists in this record or the
  prior one.

## 10. Limits

- Nothing of the Orchestrator was executed in this follow-up. Behaviour at
  `fc3e5231` is an expectation from identical code.
- Items O5 and the release comparison with 0.1.2 are source reading or
  sampling.
- GitHub Release objects could not be listed from this session; "no release
  found" rests on the tags and on the delegate's reading of the index.
- The delegate's full record, with file and line for every row, is
  [kept as returned](./evidence/orchestrator-source-reading.md).
